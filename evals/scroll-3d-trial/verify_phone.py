from pathlib import Path
import json,subprocess,time
from playwright.sync_api import sync_playwright
out=Path('evals/scroll-3d-trial/evidence/phone-optimized');out.mkdir(exist_ok=True)
def adb(*a):return subprocess.run(['adb',*a],capture_output=True,text=True,check=True).stdout.strip()
rotation=adb('shell','settings','get','system','user_rotation')
auto=adb('shell','settings','get','system','accelerometer_rotation')
report={}
try:
 with sync_playwright() as p:
  b=p.chromium.connect_over_cdp('http://127.0.0.1:9223')
  page=next(t for c in b.contexts for t in c.pages if '8767' in t.url)
  for name,rot in [('portrait','0'),('landscape','1')]:
   adb('shell','settings','put','system','accelerometer_rotation','0')
   adb('shell','settings','put','system','user_rotation',rot)
   adb('shell','cmd','window','user-rotation','lock',rot)
   page.wait_for_function('landscape => landscape ? innerWidth > innerHeight : innerHeight > innerWidth',arg=name=='landscape',timeout=15000)
   start=time.monotonic();page.reload(wait_until='domcontentloaded')
   page.wait_for_function("document.querySelector('model-viewer').loaded",timeout=60000)
   ready=1000*(time.monotonic()-start)
   page.wait_for_timeout(1000)
   checks=[]
   page.evaluate("""() => {window.motionSamples=[];window.recordMotion=true;let last;function frame(t){if(last)motionSamples.push(t-last);last=t;if(recordMotion)requestAnimationFrame(frame)}requestAnimationFrame(frame)}""")
   for i in range(4):
    box=page.locator('.cards').bounding_box()
    c=page.context.new_cdp_session(page)
    x=box['x']+box['width']*.85;y=box['y']+box['height']*.65
    c.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y}]})
    for j in range(1,16):
     c.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x-box['width']*.7*j/15,'y':y}]})
     page.wait_for_timeout(25)
    c.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
    page.wait_for_timeout(900)
    page.wait_for_function('(i)=>document.querySelectorAll("model-viewer")[i].loaded',arg=i,timeout=60000)
    checks.append(page.locator('.cards').evaluate('(e,i)=>Math.abs(e.scrollLeft-(i+1)*e.children[0].getBoundingClientRect().width)<2',i))
    page.screenshot(path=out/f'{name}-{i}.png')
   layout=page.evaluate("""() => {let s=document.querySelector('.cards').getBoundingClientRect(),t=document.querySelector('.controls').getBoundingClientRect();return {width:innerWidth,height:innerHeight,noOverflow:document.documentElement.scrollWidth<=innerWidth,toolbarVisible:t.bottom<=innerHeight&&t.left>=0&&t.right<=innerWidth,noOverlap:s.bottom<=t.top}}""")
   samples=sorted(page.evaluate('(()=>{recordMotion=false;return motionSamples})()'))
   report[name]={'raf_median_ms':samples[len(samples)//2],'raf_p95_ms':samples[int(len(samples)*.95)],'first_model_ready_ms':round(ready),'swipes':checks,'layout':layout}
finally:
 adb('shell','cmd','window','user-rotation','lock',rotation)
 if auto=='1':adb('shell','cmd','window','user-rotation','free')
 adb('shell','settings','put','system','user_rotation',rotation)
 adb('shell','settings','put','system','accelerometer_rotation',auto)
(out/'report.json').write_text(json.dumps(report,indent=2))
print(json.dumps(report,indent=2))
