"""Real input and time-sampled comparison of the cloned accordion."""
from pathlib import Path
import json
from PIL import Image,ImageChops,ImageStat
from playwright.sync_api import sync_playwright

ROOT=Path(__file__).resolve().parent
SOURCE=json.loads((ROOT/'evidence/motion-source/content.json').read_text(encoding='utf-8'))
OUT=ROOT/'evidence/motion-final'
OUT.mkdir(parents=True,exist_ok=True)
report={'source':SOURCE['source'],'scope':'accordionExample component, matched width; not whole Bootstrap docs','checks':[],'views':{}}
def check(ok,label):report['checks'].append({'check':label,'status':'passed' if ok else 'failed'})
def expanded(root):return root.locator('button').evaluate_all('(es)=>es.map(e=>e.getAttribute("aria-expanded"))')
with sync_playwright() as p:
    browser=p.chromium.launch(channel='chrome',headless=True)
    report['browser']=browser.version
    page=browser.new_page(device_scale_factor=1)
    errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    for width in (1440,768,390):
        page.set_viewport_size({'width':width,'height':1000})
        source=SOURCE['viewports'][str(width)]
        url='http://127.0.0.1:8766/motion.html?width='+str(source['rect']['width'])
        page.goto(url,wait_until='networkidle')
        root=page.locator('.accordion')
        check(expanded(root)==['true','false','false'],f'{width} first panel initially open')
        root.screenshot(path=str(OUT/f'initial-{width}.png'))
        page.evaluate("""() => {window.samples=[];document.querySelector('.accordion').addEventListener('click',()=>{let start=performance.now();function tick(t){let p=document.querySelector('#panel-1');window.samples.push({ms:t-start,height:p.getBoundingClientRect().height,transition:getComputedStyle(p).transition});if(t-start<600)requestAnimationFrame(tick)}requestAnimationFrame(tick)},{once:true})}""")
        root.get_by_role('button',name='Accordion Item #2').click()
        page.wait_for_timeout(120)
        page.screenshot(path=str(OUT/f'active-{width}.png'))
        page.wait_for_timeout(550)
        samples=page.evaluate('window.samples')
        final=samples[-1]['height']
        check(any(0<s['height']<final-1 for s in samples),f'{width} real intermediate height observed')
        check(all(b['height']>=a['height']-.1 for a,b in zip(samples,samples[1:])),f'{width} monotonic reveal')
        check(any('0.35s' in s['transition'] for s in samples) and any('0.35s' in s['transition'] for s in source['samples']),f'{width} matches observed 350ms transition')
        check(expanded(root)==source['expanded'],f'{width} source-matched single-open state')
        root.screenshot(path=str(OUT/f'opened-{width}.png'))
        pixels={}
        for state in ('initial','opened'):
            with Image.open(ROOT/f'evidence/motion-source/{state}-{width}.png') as a,Image.open(OUT/f'{state}-{width}.png') as b:
                check(abs(a.height-b.height)<=2,f'{width} {state} source/local height within 2px')
                w,h=min(a.width,b.width),min(a.height,b.height)
                diff=ImageChops.difference(a.convert('RGB').crop((0,0,w,h)),b.convert('RGB').crop((0,0,w,h)))
                pixels[state]={'source_size':list(a.size),'local_size':list(b.size),'overlap_rgb_mae_255':round(sum(ImageStat.Stat(diff).mean)/3,3)}
        report['views'][str(width)]={'samples':samples,'pixels':pixels}
        page.emulate_media(reduced_motion='reduce')
        third=root.get_by_role('button',name='Accordion Item #3')
        third.focus()
        page.keyboard.press('Enter')
        check(expanded(root)==source['reduced_expanded'],f'{width} keyboard reduced-motion state matches source')
        check(root.locator('button').first.evaluate('(e)=>getComputedStyle(e).transitionDuration')==source['reduced_transition'],f'{width} reduced transition duration matches source')
        check(page.locator('#panel-2').is_visible() and page.locator('#panel-0').is_hidden() and page.locator('#panel-1').is_hidden(),f'{width} only expanded content exposed')
        check(third.evaluate('(e)=>document.activeElement===e&&getComputedStyle(e).boxShadow!="none"'),f'{width} focus retained visibly')
        page.keyboard.press('Space')
        check(expanded(root)==['false','false','false'],f'{width} Space closes active panel')
        page.emulate_media(reduced_motion='no-preference')
        second=root.get_by_role('button',name='Accordion Item #2')
        second.click()
        second.click()
        second.click()
        page.wait_for_timeout(550)
        check(expanded(root).count('true')<=1 and page.locator('[data-moving]').count()==0,f'{width} rapid input settles without stuck transitions')
        page.set_viewport_size({'width':max(320,width-70),'height':700})
        check(page.evaluate('document.documentElement.scrollWidth<=innerWidth'),f'{width} resize no overflow')
        page.goto('http://127.0.0.1:8766/')
        page.go_back(wait_until='networkidle')
        check(page.locator('[data-moving]').count()==0,f'{width} back navigation has no stuck transition')
    check(not errors,'no accordion runtime errors')
    browser.close()
(OUT/'report.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
failed=[c for c in report['checks'] if c['status']=='failed']
print(json.dumps({'checks':len(report['checks']),'failed':failed,'pixels':{k:v['pixels'] for k,v in report['views'].items()}},indent=2))
raise SystemExit(bool(failed))
