"""Capture a public, real scroll-driven WebGL scene and its licensed assets."""
from pathlib import Path
from urllib.parse import urlparse
import hashlib
import json
import re
from playwright.sync_api import sync_playwright

ROOT=Path(__file__).resolve().parent
OUT=ROOT/'evidence/source'
OUT.mkdir(parents=True,exist_ok=True)
ASSETS=ROOT/'site/assets'
ASSETS.mkdir(parents=True,exist_ok=True)
URL='https://scroll-driven-animations.style/demos/3d-shoe-explorer/css/'
STATE="""() => {let s=document.querySelector('.cards'),r=s.getBoundingClientRect();return {scroll:s.scrollLeft,client:s.clientWidth,total:s.scrollWidth,rect:r.toJSON(),cards:[...document.querySelectorAll('.card')].map(e=>{let m=e.querySelector('model-viewer'),h=e.querySelector('h2'),f=e.querySelector('footer');return {x:e.getBoundingClientRect().x,width:e.getBoundingClientRect().width,orientation:m?.orientation,loaded:m?.loaded,clip:h&&getComputedStyle(h).clipPath,opacity:f&&getComputedStyle(f).opacity}})}}"""
report={'url':URL,'views':{},'assets':{}}
with sync_playwright() as p:
    browser=p.chromium.launch(channel='chrome',headless=True)
    report['browser']=browser.version
    page=browser.new_page(viewport={'width':1440,'height':900},device_scale_factor=1)
    page.goto(URL,wait_until='networkidle')
    page.wait_for_function("!!customElements.get('model-viewer')")
    report['models']=page.locator('.card:has(model-viewer)').evaluate_all("""es=>es.map(e=>({title:e.querySelector('h2').textContent,src:new URL(e.querySelector('model-viewer').getAttribute('src'),location.href).href,credit:e.querySelector('footer').innerHTML.trim()}))""")
    for width,height in ((1440,900),(768,900),(390,844)):
        page.set_viewport_size({'width':width,'height':height})
        page.reload(wait_until='networkidle')
        page.evaluate('document.fonts.ready')
        states=[]
        box=page.locator('.cards').bounding_box()
        page.mouse.move(box['x']+box['width']/2,box['y']+box['height']/2)
        page.screenshot(path=str(OUT/f'{width}-intro.png'))
        states.append(page.evaluate(STATE))
        for i in range(4):
            step=page.locator('.cards').evaluate('(e)=>e.clientWidth')
            page.mouse.wheel(step,0)
            page.wait_for_timeout(700)
            page.wait_for_function('(i)=>document.querySelectorAll("model-viewer")[i].loaded',arg=i,timeout=60000)
            page.wait_for_timeout(500)
            page.screenshot(path=str(OUT/f'{width}-shoe-{i}.png'))
            states.append(page.evaluate(STATE))
        report['views'][str(width)]={'height':height,'states':states}
        # Controlled fractional probes supplement, not replace, the real wheel path.
        page.locator('.cards').evaluate('(e)=>e.style.scrollSnapType="none"')
        probes=[]
        for fraction in (.5,.8,1.,1.2,1.5):
            page.locator('.cards').evaluate('(e,f)=>e.scrollLeft=e.clientWidth*f',fraction)
            page.wait_for_timeout(250)
            probes.append(page.evaluate(STATE))
            page.screenshot(path=str(OUT/f'{width}-probe-{fraction}.png'))
        report['views'][str(width)]['probes']=probes
    # Same renderer version as the observed page; no upstream application bundle.
    urls=[m['src'] for m in report['models']]+['https://ajax.googleapis.com/ajax/libs/model-viewer/3.1.1/model-viewer.min.js']
    font_css=page.request.get('https://fonts.googleapis.com/css2?family=Exo+2:ital,wght@0,900;1,100&display=swap').text()
    urls+=list(dict.fromkeys(re.findall(r'url\((https[^)]+)\)',font_css)))
    for url in urls:
        response=page.request.get(url,timeout=60000)
        assert response.ok,url
        payload=response.body()
        assert len(payload)<25_000_000,(url,'unexpected asset size')
        name=Path(urlparse(url).path).name
        (ASSETS/name).write_bytes(payload)
        report['assets'][url]={'path':'assets/'+name,'bytes':len(payload),'sha256':hashlib.sha256(payload).hexdigest(),'type':response.headers.get('content-type')}
        font_css=font_css.replace(url,'/assets/'+name)
    (ASSETS/'fonts.css').write_text(font_css,encoding='utf-8')
    browser.close()
(OUT/'capture.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'models':len(report['models']),'asset_bytes':sum(a['bytes'] for a in report['assets'].values()),'states':sum(len(v['states'])+len(v['probes']) for v in report['views'].values())}))
