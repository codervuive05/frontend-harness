"""Capture bounded public source evidence. Does not import site HTML/CSS/JS.
Requires existing Playwright + Chrome. Run from repository root.
"""
from pathlib import Path
import json
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'evidence' / 'source'
OUT.mkdir(parents=True, exist_ok=True)
ASSETS = ROOT / 'site' / 'assets'
ASSETS.mkdir(parents=True, exist_ok=True)
ROUTES = {
    'home': '/',
    'travel': '/catalogue/category/books/travel_2/index.html',
    'detail': '/catalogue/its-only-the-himalayas_981/index.html',
}
SELECTORS = ['body', '.header', '.header .page_inner', '.header a', '.header small', '.page .page_inner', '.breadcrumb', '.row', '.side_categories', '.side_categories a', '.col-sm-8.col-md-9', '.page-header', 'h1', 'form.form-horizontal', '.alert', '.product_pod', '.image_container', '.product_pod img', '.star-rating', '.product_pod h3', '.product_pod h3 a', '.product_price', '.price_color', '.availability', '.btn', '.pager', '.product_main', '.product_main h1', '.item.active img', '#product_description', '#product_description + p', '.table']
EXTRACT = r"""() => ({
 title:document.title, heading:document.querySelector('h1').innerText,
 categories:[...document.querySelectorAll('.side_categories a')].map(a=>({text:a.textContent.trim(),url:a.href})),
 breadcrumbs:[...document.querySelectorAll('.breadcrumb li')].map(li=>({text:li.textContent.trim(),url:li.querySelector('a')?.href})),
 count:document.querySelector('form.form-horizontal')?.innerText.trim(),
 warning:document.querySelector('.alert')?.textContent.trim(),
 books:[...document.querySelectorAll('.product_pod')].map(e=>({title:e.querySelector('h3 a').title,label:e.querySelector('h3 a').textContent,url:e.querySelector('h3 a').href,image:e.querySelector('img').src,price:e.querySelector('.price_color').textContent,rating:e.querySelector('.star-rating').className,stock:e.querySelector('.availability').textContent.trim()})),
 detail:document.querySelector('.product_main') ? {image:document.querySelector('.item.active img').src,price:document.querySelector('.product_main .price_color').textContent,stock:document.querySelector('.product_main .availability').textContent.trim(),rating:document.querySelector('.product_main .star-rating').className,description:document.querySelector('#product_description + p').textContent,table:[...document.querySelectorAll('.table tr')].map(tr=>[tr.querySelector('th').textContent,tr.querySelector('td').textContent])}:null
})"""
data, metrics, manifest = {}, {}, {}
with sync_playwright() as p:
    browser = p.chromium.launch(channel='chrome', headless=True)
    page = browser.new_page(viewport={'width':1440,'height':1000}, device_scale_factor=1)
    for name, path in ROUTES.items():
        page.goto('https://books.toscrape.com' + path, wait_until='networkidle')
        data[name] = page.evaluate(EXTRACT)
        for width in (1440, 768, 390):
            page.set_viewport_size({'width':width,'height':1000})
            page.evaluate('document.fonts.ready')
            page.screenshot(path=str(OUT/f'{name}-{width}.png'), full_page=True)
            metrics[f'{name}-{width}'] = page.evaluate("""selectors => Object.fromEntries(selectors.map(s=>{let e=document.querySelector(s);if(!e)return[s,null];let c=getComputedStyle(e),r=e.getBoundingClientRect();return[s,{rect:{x:r.x,y:r.y,width:r.width,height:r.height},css:Object.fromEntries(['font','color','backgroundColor','padding','margin','border','borderRadius','boxShadow','display','position','width','height','maxWidth','maxHeight','lineHeight','textAlign','transition','opacity','float','overflow'].map(k=>[k,c[k]]))}]}))""",SELECTORS)
        for b in data[name]['books'] + ([data[name]['detail']] if data[name]['detail'] else []):
            url = b['image']
            if url not in manifest:
                response = page.request.get(url)
                assert response.ok, url
                filename = Path(urlparse(url).path).name
                payload = response.body()
                (ASSETS/filename).write_bytes(payload)
                manifest[url] = {'path':'assets/'+filename,'type':response.headers.get('content-type'),'bytes':len(payload),'usage':'local evaluation only; original book cover rights remain with owners'}
        if name == 'home':
            page.set_viewport_size({'width':1440,'height':1000})
            button = page.locator('.btn').first
            before = button.evaluate('(e)=>({color:getComputedStyle(e).backgroundColor,disabled:e.disabled,text:e.textContent.trim()})')
            button.hover()
            after = button.evaluate('(e)=>({color:getComputedStyle(e).backgroundColor,transition:getComputedStyle(e).transition})')
            url_before=page.url
            button.click()
            page.wait_for_timeout(500)
            data[name]['button_observation']={'before':before,'hover':after,'url_after':page.url,'same_url':url_before==page.url,'text_after':button.text_content().strip()}
    browser.close()
(OUT/'content.json').write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
(OUT/'metrics.json').write_text(json.dumps(metrics,ensure_ascii=False,indent=2),encoding='utf-8')
(OUT/'asset-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
print(f'Captured {len(ROUTES)} routes x 3 widths; {len(manifest)} images')
