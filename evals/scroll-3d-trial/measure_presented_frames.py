from pathlib import Path
import json,subprocess,time,threading,re,statistics
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parent
def adb(*args):
 return subprocess.run(['adb',*args],capture_output=True,text=True,check=True).stdout
def measure(page):
 layers=adb('shell','dumpsys','SurfaceFlinger','--list')
 layer=re.search(r'com.android.chrome/ChromeChildSurface#\d+',layers).group()
 stamps=set();stop=threading.Event()
 def collect():
  while not stop.is_set():
   data=adb('shell','dumpsys','SurfaceFlinger','--latency',layer)
   for line in data.splitlines()[1:]:
    fields=line.split()
    if len(fields)==3 and fields[0]!='0' and 0<int(fields[1])<2**63-1:stamps.add(int(fields[1]))
   stop.wait(.25)
 adb('shell','dumpsys','SurfaceFlinger','--latency-clear',layer)
 worker=threading.Thread(target=collect);worker.start()
 try:
  adb('shell','input','swipe','950','1350','350','1350','3000')
 finally:stop.set();worker.join()
 ordered=sorted(stamps)
 gaps=[(b-a)/1e6 for a,b in zip(ordered,ordered[1:])]
 return {'layer':layer,'frames':len(ordered),'span_ms':(ordered[-1]-ordered[0])/1e6,'presented_fps':(len(ordered)-1)*1e9/(ordered[-1]-ordered[0]),'interval_p95_ms':sorted(gaps)[int(len(gaps)*.95)],'timestamps_ns':ordered}
with sync_playwright() as p:
 browser=p.chromium.connect_over_cdp('http://127.0.0.1:9223')
 page=next(t for c in browser.contexts for t in c.pages if '8767' in t.url)
 cdp=page.context.new_cdp_session(page)
 cdp.send('Network.enable');cdp.send('Network.setCacheDisabled',{'cacheDisabled':True})
 reports=[]
 try:
  for run in range(3):
   responses=[]
   cdp.on('Network.responseReceived',lambda e:responses.append({'url':e['response']['url'],'disk':e['response'].get('fromDiskCache',False),'worker':e['response'].get('fromServiceWorker',False)}))
   page.goto('about:blank')
   start=time.monotonic()
   page.goto('http://127.0.0.1:8767/?cold='+str(time.time_ns()),wait_until='domcontentloaded')
   page.wait_for_function("document.querySelector('model-viewer').loaded",timeout=60000)
   ready=(time.monotonic()-start)*1000
   page.locator('#next').click();page.wait_for_timeout(800)
   report=measure(page)
   report.update(first_model_ready_ms=ready,responses=responses)
   reports.append(report)
 finally:cdp.send('Network.setCacheDisabled',{'cacheDisabled':False})
 out=ROOT/'evidence/presented-fps';out.mkdir(exist_ok=True)
 import sys
 (out/(sys.argv[1]+'.json')).write_text(json.dumps(reports,indent=2))
 print(json.dumps([{k:v for k,v in r.items() if k not in ('timestamps_ns','responses')} for r in reports],indent=2))
