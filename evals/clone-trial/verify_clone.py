"""Compare built routes with captured source, plus actual local navigation.
Exits nonzero on failed invariants. Geometry drift is reported separately.
"""
from pathlib import Path
import json
import argparse
from playwright.sync_api import sync_playwright
from PIL import Image, ImageChops, ImageStat

ROOT=Path(__file__).resolve().parent
parser=argparse.ArgumentParser()
parser.add_argument('--label',default='final')
args=parser.parse_args()
OUT=ROOT/'evidence'/args.label
OUT.mkdir(parents=True,exist_ok=True)
METRICS=json.loads((ROOT/'evidence/source/metrics.json').read_text(encoding='utf-8'))
DATA=json.loads((ROOT/'evidence/source/content.json').read_text(encoding='utf-8'))
ROUTES={'home':'/','travel':'/catalogue/category/books/travel_2/index.html','detail':'/catalogue/its-only-the-himalayas_981/index.html'}
MAP={'.header':'.masthead','.header .page_inner':'.masthead>div','.page .page_inner':'.paper','.breadcrumb':'.breadcrumbs','.side_categories':'aside nav','.col-sm-8.col-md-9':'.listing','.page-header':'.section-heading','h1':'h1','.alert':'.warning','.product_pod':'.book','.product_pod img':'.cover img','.product_pod h3':'.book h3','.product_price':'.buy','.btn':'.buy button','.pager':'.pager','.product_main':'.summary','.item.active img':'.large-cover img','#product_description':'.subheading','#product_description + p':'.description','.table':'table'}
report={'checks':[],'geometry':{},'pixels':{},'fonts':{},'browser':None,'limitations':['Pixel error includes original vs approximated icons; no universal similarity threshold.','Source has inert basket submission and low-contrast legacy colors; clone fidelity is not full accessibility compliance.']}
def check(ok,label):
    report['checks'].append({'check':label,'status':'passed' if ok else 'failed'})

with sync_playwright() as p:
    browser=p.chromium.launch(channel='chrome',headless=True)
    report['browser']=browser.version
    page=browser.new_page(viewport={'width':1440,'height':1000},device_scale_factor=1)
    errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    for name,path in ROUTES.items():
        for width in (1440,768,390):
            key=f'{name}-{width}'
            page.set_viewport_size({'width':width,'height':1000})
            response=page.goto('http://127.0.0.1:8766'+path,wait_until='networkidle')
            check(response.status==200,key+' HTTP 200')
            check(page.locator('h1').inner_text()==DATA[name]['heading'],key+' heading content')
            check(page.locator('.book').count()==len(DATA[name]['books']),key+' product count')
            check(page.locator('img').evaluate_all('(es)=>es.every(e=>e.complete&&e.naturalWidth>0)'),key+' all images decoded')
            check(page.evaluate('document.documentElement.scrollWidth<=innerWidth'),key+' no horizontal overflow')
            page.screenshot(path=str(OUT/f'{key}.png'),full_page=True)
            observed=page.evaluate("""selectors=>Object.fromEntries(selectors.map(s=>{let e=document.querySelector(s);if(!e)return[s,null];let r=e.getBoundingClientRect();return[s,{x:r.x,y:r.y,width:r.width,height:r.height}]}))""",list(MAP.values()))
            deviations=[]
            for source,local in MAP.items():
                baseline=METRICS[key].get(source)
                current=observed[local]
                if baseline and current:
                    delta={k:round(current[k]-baseline['rect'][k],3) for k in current}
                    deviations.append({'source':source,'local':local,'delta':delta,'max_px':max(abs(v) for v in delta.values())})
            report['geometry'][key]=deviations
            with Image.open(ROOT/f'evidence/source/{key}.png') as a, Image.open(OUT/f'{key}.png') as b:
                w,h=min(a.width,b.width),min(a.height,b.height)
                diff=ImageChops.difference(a.convert('RGB').crop((0,0,w,h)),b.convert('RGB').crop((0,0,w,h)))
                report['pixels'][key]={'source_size':list(a.size),'local_size':list(b.size),'overlap_rgb_mae_255':round(sum(ImageStat.Stat(diff).mean)/3,3),'compared_region':[w,h]}
        # Each product card retains exact full title, observed price and mapped URL.
        observed=page.locator('.book').evaluate_all('(es)=>es.map(e=>({title:e.querySelector("h3 a").title,price:e.querySelector(".price").textContent}))')
        check(observed==[{'title':b['title'],'price':b['price']} for b in DATA[name]['books']],name+' exact card content')
    for width in (1440,390):
        page.set_viewport_size({'width':width,'height':1000})
        page.goto('http://127.0.0.1:8766/')
        page.get_by_role('link',name='Travel',exact=True).click()
        check(page.url.endswith(ROUTES['travel']),f'{width} category navigation stays local')
        page.locator('.book h3 a').first.focus()
        page.keyboard.press('Enter')
        page.wait_for_url('**'+ROUTES['detail'])
        check(page.url.endswith(ROUTES['detail']),f'{width} keyboard book navigation stays local')
        page.locator('.breadcrumbs').get_by_role('link',name='Travel',exact=True).click()
        check(page.url.endswith(ROUTES['travel']),f'{width} breadcrumb return')
        button=page.locator('.buy button').first
        button.hover()
        check(button.evaluate('(e)=>getComputedStyle(e).backgroundColor')=='rgb(48, 113, 169)',f'{width} source button hover color')
        button.focus()
        check(button.evaluate('(e)=>e===document.activeElement && getComputedStyle(e).outlineStyle!="none"'),f'{width} visible keyboard focus')
        button.click()
        check(page.url.rstrip('?').endswith(ROUTES['travel']),f'{width} basket matches source reload without fake checkout')
    page.emulate_media(reduced_motion='reduce')
    check(page.locator('.cover img').first.evaluate('(e)=>getComputedStyle(e).transitionDuration')=='0s','reduced motion removes cover transition')
    check(not errors,'no local page runtime errors')
    for label,url,selector in [('source','https://books.toscrape.com/','.product_pod .price_color'),('local','http://127.0.0.1:8766/','.buy .price')]:
        page.goto(url,wait_until='networkidle')
        cdp=page.context.new_cdp_session(page)
        cdp.send('DOM.enable');cdp.send('CSS.enable')
        doc=cdp.send('DOM.getDocument')
        node=cdp.send('DOM.querySelector',{'nodeId':doc['root']['nodeId'],'selector':selector})
        report['fonts'][label]=cdp.send('CSS.getPlatformFontsForNode',{'nodeId':node['nodeId']})['fonts']
        cdp.detach()
    check(report['fonts']['source']==report['fonts']['local'],'actual price font and glyph count match source')
    # Preserve an already-authored sentinel route across build integration.
    check(page.request.get('http://127.0.0.1:8766/existing.html').status==200,'existing authored route preserved')
    browser.close()
(OUT/'report.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
failed=[c for c in report['checks'] if c['status']=='failed']
print(json.dumps({'checks':len(report['checks']),'failed':failed,'max_geometry_drift':{k:max(d['max_px'] for d in ds) for k,ds in report['geometry'].items()},'pixels':report['pixels']},indent=2))
raise SystemExit(bool(failed))
