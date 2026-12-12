"""Record a real moving scene and diagnostic rAF cadence, not GPU FPS."""
from pathlib import Path
import json
import statistics
from playwright.sync_api import sync_playwright

ROOT=Path(__file__).resolve().parent
OUT=ROOT/'evidence/profile-retest'
OUT.mkdir(parents=True,exist_ok=True)
report={'conditions':'Chrome headless, 768x900, DPR 1; no CPU throttle; snap disabled only for controlled incremental probes. rAF cadence is not rendered GPU FPS.','runs':{}}
with sync_playwright() as p:
    browser=p.chromium.launch(channel='chrome',headless=True)
    report['browser']=browser.version
    for name,url in [('source','https://scroll-driven-animations.style/demos/3d-shoe-explorer/css/'),('local','http://127.0.0.1:8767/')]:
        context=browser.new_context(viewport={'width':768,'height':900},device_scale_factor=1,record_video_dir=str(OUT/name),record_video_size={'width':768,'height':900})
        page=context.new_page();page.goto(url,wait_until='networkidle')
        page.mouse.move(384,450);page.mouse.wheel(691,0)
        page.wait_for_function('document.querySelector("model-viewer").loaded',timeout=60000);page.wait_for_timeout(600)
        page.locator('.cards').evaluate('(e)=>e.style.scrollSnapType="none"')
        page.evaluate("""() => {window.probe={frames:[],tasks:[],running:true};let previous;function frame(t){if(previous)probe.frames.push(t-previous);previous=t;if(probe.running)requestAnimationFrame(frame)}requestAnimationFrame(frame);new PerformanceObserver(l=>probe.tasks.push(...l.getEntries().map(e=>e.duration))).observe({type:'longtask'});} """)
        samples=[]
        for delta in [16]*20+[-16]*20:
            page.mouse.wheel(delta,0);page.wait_for_timeout(35)
            samples.append(page.evaluate("""() => {let s=document.querySelector('.cards'),c=s.children[0],m=document.querySelector('model-viewer');return {scroll:s.scrollLeft,width:c.getBoundingClientRect().width,angle:m.orientation}}"""))
        raw=page.evaluate('(()=>{probe.running=false;return probe})()')
        errors=[abs(float(s['angle'].split()[-1].replace('deg',''))+450*s['scroll']/(2*s['width'])) for s in samples]
        frames=sorted(raw['frames']);p95=frames[min(len(frames)-1,int(len(frames)*.95))]
        report['runs'][name]={'samples':samples,'mean_angle_error_deg':statistics.mean(errors),'max_angle_error_deg':max(errors),'raf_samples':len(frames),'raf_median_ms':statistics.median(frames),'raf_p95_ms':p95,'long_tasks_ms':raw['tasks']}
        page.locator('.cards').evaluate('(e)=>e.style.scrollSnapType=""')
        if name=='local':
            page.get_by_role('button',name='Reduce motion',exact=True).click()
            page.get_by_role('button',name='Next card',exact=True).click();page.wait_for_timeout(700)
        video=page.video
        context.close()
        report['runs'][name]['video']=str(Path(video.path()).relative_to(ROOT)).replace('\\','/')
    browser.close()
(OUT/'report.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print(json.dumps({k:{a:b for a,b in v.items() if a!='samples'} for k,v in report['runs'].items()},indent=2))
