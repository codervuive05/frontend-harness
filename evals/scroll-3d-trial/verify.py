"""Verify real scrolling/3D, source geometry, UX and failure paths in Chrome."""
from pathlib import Path
import json
import re
from playwright.sync_api import sync_playwright
from PIL import Image,ImageChops,ImageStat
from recheck_framing import CAMERA, OUT as FRAMING

ROOT=Path(__file__).resolve().parent
SOURCE=json.loads((ROOT/'evidence/source/capture.json').read_text(encoding='utf-8'))
OUT=ROOT/'evidence/local-retest'
OUT.mkdir(parents=True,exist_ok=True)
URL='http://127.0.0.1:8767/'
STATE="""() => {let s=document.querySelector('.cards');return {scroll:s.scrollLeft,client:s.clientWidth,total:s.scrollWidth,rect:s.getBoundingClientRect().toJSON(),cards:[...s.children].map(e=>{let m=e.querySelector('model-viewer'),h=e.querySelector('h2'),f=e.querySelector('footer');return {width:e.getBoundingClientRect().width,x:e.getBoundingClientRect().x,orientation:m?.orientation,loaded:m?.loaded,state:e.dataset.state,clip:h&&getComputedStyle(h).clipPath,opacity:f&&getComputedStyle(f).opacity}})}}"""
report={'checks':[],'views':{},'source_lag':[],'failures':{},'browser':None}
def check(condition,label):report['checks'].append({'check':label,'status':'passed' if condition else 'failed'})
def wait_loaded(page,i):
    page.wait_for_function('(i)=>document.querySelectorAll("model-viewer")[i].loaded',arg=i,timeout=60000)
    page.wait_for_timeout(450)
def angle(value):return float(value.split()[-1].removesuffix('deg'))
def pixel(a,b,scene_only=False):
    with Image.open(a) as x,Image.open(b) as y:
        w,h=min(x.width,y.width),min(x.height,y.height)
        crop=(round(.12*w),round(.28*h),round(.88*w),round(.79*h)) if scene_only else (0,0,w,h)
        diff=ImageChops.difference(x.convert('RGB').crop(crop),y.convert('RGB').crop(crop))
        return round(sum(ImageStat.Stat(diff).mean)/3,3)

def insets(value):
    values=[float(n) for n in re.findall(r'(-?[\d.]+)%', value)]
    if len(values)==1:
        return values*4
    if len(values)==2:
        return values*2
    if len(values)==3:
        return [*values,values[1]]
    return values

with sync_playwright() as p:
    browser=p.chromium.launch(channel='chrome',headless=True)
    report['browser']=browser.version
    for width,source in SOURCE['views'].items():
        width=int(width);height=source['height']
        context=browser.new_context(viewport={'width':width,'height':height},device_scale_factor=1)
        page=context.new_page();errors=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.goto(URL,wait_until='networkidle')
        page.wait_for_function("!!customElements.get('model-viewer')")
        page.evaluate('document.fonts.ready')
        check(page.locator('model-viewer').count()==4,f'{width} four real model components')
        box=page.locator('.cards').bounding_box()
        baseline=source['states'][0]['rect']
        check(max(abs(box[k]-baseline[k]) for k in ('x','y','width','height'))<1,f'{width} stage geometry within 1px')
        page.mouse.move(box['x']+box['width']/2,box['y']+box['height']/2)
        states=[]
        for i in range(4):
            step=page.locator('.cards').evaluate('(e)=>e.clientWidth')
            page.mouse.wheel(step,0)
            page.wait_for_timeout(600)
            wait_loaded(page,i)
            state=page.evaluate(STATE);states.append(state)
            expected=-450*max(0,min(1,(state['scroll']-i*state['cards'][0]['width'])/(2*state['cards'][0]['width'])))
            check(abs(angle(state['cards'][i+1]['orientation'])-expected)<.05,f'{width} model {i} angle follows current scroll')
            check(abs(state['scroll']-(i+1)*state['cards'][0]['width'])<1,f'{width} model {i} wheel settles at snap')
            check(state['cards'][i+1]['state']=='ready',f'{width} model {i} loaded without fallback')
            page.screenshot(path=str(OUT/f'{width}-shoe-{i}.png'))
            # Match observed source pose separately: this validates asset/camera
            # fidelity, not the source's delayed scroll update behavior.
            source_angle=source['states'][i+1]['cards'][i+1]['orientation']
            report['source_lag'].append({'width':width,'model':i,'source_angle':angle(source_angle),'current_progress_angle':expected})
            page.locator('model-viewer').nth(i).evaluate('(e,a)=>e.orientation=a',source_angle)
            page.wait_for_timeout(450)
            page.screenshot(path=str(OUT/f'{width}-matched-pose-{i}.png'))
            state['matched_pose_rgb_mae_255']=pixel(ROOT/f'evidence/source/{width}-shoe-{i}.png',OUT/f'{width}-matched-pose-{i}.png')
            if width==768 and i==2:
                state['historical_adidas_mae']=state['matched_pose_rgb_mae_255']
                state['fresh_adidas_scene_mae']=[]
                camera=page.locator('model-viewer').nth(i).evaluate(CAMERA)
                for attempt,reference in enumerate(json.loads((FRAMING/'source.json').read_text(encoding='utf-8')),1):
                    error=pixel(FRAMING/f'source-{attempt}.png',OUT/f'{width}-matched-pose-{i}.png',scene_only=True)
                    state['fresh_adidas_scene_mae'].append(error)
                    check(error<=1,f'768 Adidas central scene matches fresh source {attempt}')
                    check(max(abs(camera[k]-reference['camera'][k]) for k in camera)<=.001,f'768 Adidas camera matches fresh source {attempt}')
        # Return by real reverse wheel input.
        page.mouse.wheel(-step*3,0);page.wait_for_timeout(700)
        check(abs(page.locator('.cards').evaluate('(e)=>e.scrollLeft')-step)<2,f'{width} reverse wheel returns to first shoe')
        probes=[]
        page.locator('.cards').evaluate('(e)=>e.style.scrollSnapType="none"')
        for fraction in (.5,.8,1.,1.2,1.5):
            page.locator('.cards').evaluate('(e,f)=>e.scrollLeft=e.clientWidth*f',fraction)
            page.wait_for_timeout(350)
            state=page.evaluate(STATE);probes.append(state)
            expected=-450*state['scroll']/(2*state['cards'][0]['width'])
            check(abs(angle(state['cards'][1]['orientation'])-expected)<.05,f'{width} fractional {fraction} orientation current')
            baseline=source['probes'][len(probes)-1]
            check(abs(float(state['cards'][1]['opacity'])-float(baseline['cards'][1]['opacity']))<.01,f'{width} fractional {fraction} footer matches source')
            a,b=(insets(s['cards'][1]['clip']) for s in (state,baseline))
            check(len(a)==len(b)==4 and max(abs(x-y) for x,y in zip(a,b))<.5,f'{width} fractional {fraction} heading reveal matches source')
            page.screenshot(path=str(OUT/f'{width}-probe-{fraction}.png'))
        page.locator('.cards').evaluate('(e)=>e.style.scrollSnapType=""')
        page.locator('.cards').focus();page.keyboard.press('Home');page.wait_for_timeout(800)
        check(page.locator('.cards').evaluate('(e)=>e.scrollLeft')<1,f'{width} Home keyboard boundary')
        check(page.locator('#previous').is_disabled(),f'{width} previous disabled at first item')
        page.keyboard.press('ArrowRight');page.wait_for_timeout(800)
        check(abs(page.locator('.cards').evaluate('(e)=>e.scrollLeft')-step)<2,f'{width} arrow keyboard navigation')
        page.keyboard.press('End');page.wait_for_timeout(1000)
        check(page.locator('#next').is_disabled(),f'{width} End boundary next disabled')
        page.get_by_role('button',name='About',exact=True).click()
        check(page.locator('dialog').is_visible(),f'{width} dialog opens')
        page.keyboard.press('Escape')
        check(page.locator('dialog').is_hidden() and page.locator('#about').evaluate('(e)=>e===document.activeElement'),f'{width} Escape restores focus')
        page.set_viewport_size({'width':max(320,width-70),'height':height})
        page.wait_for_timeout(400)
        resized=page.evaluate(STATE)
        check(abs(resized['scroll']-5*resized['cards'][0]['width'])<2,f'{width} resize preserves end snap with new geometry')
        page.set_viewport_size({'width':width,'height':height});page.wait_for_timeout(400)
        page.emulate_media(reduced_motion='reduce');page.wait_for_timeout(100)
        page.locator('.cards').focus();page.keyboard.press('ArrowLeft');page.wait_for_timeout(200)
        a=page.locator('model-viewer').evaluate_all('(es)=>es.map(e=>e.orientation)')
        check(all(abs(angle(v)+225)<.01 for v in a),f'{width} reduced motion keeps static useful pose')
        check(page.locator('.product footer').evaluate_all('(es)=>es.every(e=>getComputedStyle(e).opacity==="1") && es.filter(e=>!e.inert).length===1 && !es.at(-1).inert'),f'{width} reduced motion exposes only visible credits to keyboard')
        check(page.evaluate('document.documentElement.scrollWidth<=innerWidth'),f'{width} no page horizontal overflow')
        check(not errors,f'{width} no page errors')
        report['views'][str(width)]={'states':states,'probes':probes,'errors':errors}
        context.close()
    # Touch input in Chromium emulation; not a claim about physical iOS/Android.
    context=browser.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,device_scale_factor=1)
    page=context.new_page();page.goto(URL,wait_until='networkidle')
    cdp=context.new_cdp_session(page)
    cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':325,'y':420}]})
    for x in (295,265,235,205,175,145,115,85):
        cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x,'y':420}]});page.wait_for_timeout(35)
    cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});page.wait_for_timeout(900)
    check(page.locator('.cards').evaluate('(e)=>e.scrollLeft')>100,'emulated touch swipes nested gallery')
    page.screenshot(path=str(OUT/'touch.png'));context.close()
    for width,height in [(320,568),(568,320),(844,390),(1024,500)]:
        page=browser.new_page(viewport={'width':width,'height':height},reduced_motion='reduce')
        page.goto(URL,wait_until='networkidle')
        page.locator('#next').click()
        wait_loaded(page,0)
        layout=page.evaluate("""() => {
          const stage=document.querySelector('.cards').getBoundingClientRect();
          const toolbar=document.querySelector('.controls').getBoundingClientRect();
          const footer=document.querySelector('.product footer');
          return {
            fits:stage.left>=0 && stage.right<=innerWidth && toolbar.left>=0 && toolbar.right<=innerWidth && toolbar.bottom<=innerHeight && stage.bottom<toolbar.top,
            targets:[...document.querySelectorAll('.controls button')].every(b=>b.offsetWidth>=44 && b.offsetHeight>=44),
            creditColors:[getComputedStyle(footer).color,getComputedStyle(footer).backgroundColor]
          };
        }""")
        check(layout['fits'],f'{width}x{height} gallery and toolbar fit without overlap')
        check(layout['targets'],f'{width}x{height} gallery targets are at least 44 CSS px')
        check(layout['creditColors']==['rgb(23, 23, 23)','rgb(255, 255, 255)'],f'{width}x{height} visible credits have 17.9:1 contrast')
        page.screenshot(path=str(OUT/f'layout-{width}x{height}.png'));page.close()
    # Real dependency/model failures, not a demo checkbox that pretends to fail.
    for kind,pattern in [('model','**/nike_air_max_90.glb'),('module','**/model-viewer.min.js'),('webgl',None)]:
        context=browser.new_context(viewport={'width':390,'height':844})
        if pattern:context.route(pattern,lambda route:route.abort())
        if kind=='webgl':context.add_init_script("const old=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(t,...a){return /webgl/.test(t)?null:old.call(this,t,...a)}")
        page=context.new_page();page.goto(URL,wait_until='networkidle')
        page.locator('#next').click();page.wait_for_timeout(700)
        page.wait_for_function('document.querySelector(".product").dataset.state==="error"',timeout=20000)
        check(page.locator('.product').first.locator('.fallback').is_visible(),kind+' failure shows useful fallback')
        check(page.locator('.product').first.locator('footer').evaluate('(e)=>!e.inert&&getComputedStyle(e).opacity==="1"'),kind+' failure retains credits')
        page.locator('#next').click();page.wait_for_timeout(800)
        check(page.locator('.cards').evaluate('(e)=>e.scrollLeft')>600,kind+' failure still permits navigation')
        page.screenshot(path=str(OUT/f'failure-{kind}.png'))
        report['failures'][kind]=page.locator('.product').first.locator('.fallback').inner_text()
        context.close()
    page=browser.new_page(viewport={'width':768,'height':900},reduced_motion='reduce')
    page.add_init_script("""(() => {
      const original=HTMLCanvasElement.prototype.getContext;
      window.testGraphicsContexts=new Set();
      HTMLCanvasElement.prototype.getContext=function(type,...args){
        const context=original.call(this,type,...args);
        if(context && /webgl/.test(type))window.testGraphicsContexts.add(context);
        return context;
      };
    })()""")
    page.goto(URL,wait_until='networkidle')
    page.locator('#next').click()
    wait_loaded(page,0)
    lost=page.evaluate("""() => {
      const active=[...window.testGraphicsContexts].filter(gl=>!gl.isContextLost());
      const extensions=active.map(gl=>gl.getExtension('WEBGL_lose_context')).filter(Boolean);
      extensions.forEach(ext=>ext.loseContext());
      return extensions.length;
    }""")
    check(lost>0,'real rendering context targeted after load')
    page.locator('.product').first.locator('.fallback').wait_for(state='visible')
    check('graphics context lost' in page.locator('.product').first.locator('.fallback').inner_text(),'context loss triggers readable fallback')
    page.locator('#next').click()
    check(page.locator('.cards').evaluate('e=>e.scrollLeft')>1300,'context loss preserves navigation')
    page.screenshot(path=str(OUT/'context-loss.png'));page.close()
    browser.close()
(OUT/'report.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
failed=[c for c in report['checks'] if c['status']=='failed']
print(json.dumps({'checks':len(report['checks']),'failed':failed,'matched_pose_rgb_mae':{k:[s['matched_pose_rgb_mae_255'] for s in v['states']] for k,v in report['views'].items()}},indent=2))
raise SystemExit(bool(failed))
