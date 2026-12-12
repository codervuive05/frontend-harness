"""Capture the real Bootstrap accordion example; isolated component scope."""
from pathlib import Path
import json
from playwright.sync_api import sync_playwright

ROOT=Path(__file__).resolve().parent
OUT=ROOT/'evidence/motion-source'
OUT.mkdir(parents=True,exist_ok=True)
URL='https://getbootstrap.com/docs/5.3/components/accordion/'
data={'source':URL,'viewports':{}}
with sync_playwright() as p:
    browser=p.chromium.launch(channel='chrome',headless=True)
    page=browser.new_page(viewport={'width':1440,'height':1000},device_scale_factor=1,color_scheme='light')
    page.goto(URL,wait_until='networkidle')
    data['items']=page.locator('#accordionExample .accordion-item').evaluate_all('(es)=>es.map(e=>({heading:e.querySelector("button").textContent.trim(),body:e.querySelector(".accordion-body").innerHTML.trim()}))')
    for width in (1440,768,390):
        page.set_viewport_size({'width':width,'height':1000})
        page.reload(wait_until='networkidle')
        root=page.locator('#accordionExample')
        root.scroll_into_view_if_needed()
        data['viewports'][str(width)]={'rect':root.bounding_box()}
        root.screenshot(path=str(OUT/f'initial-{width}.png'))
        page.evaluate("""() => {window.motionSamples=[];let root=document.querySelector('#accordionExample');root.addEventListener('click',()=>{let start=performance.now();function tick(t){let p=root.querySelector('#collapseTwo'),c=getComputedStyle(p);window.motionSamples.push({ms:t-start,height:p.getBoundingClientRect().height,transition:c.transition});if(t-start<600)requestAnimationFrame(tick)}requestAnimationFrame(tick)},{once:true});} """)
        root.get_by_role('button',name='Accordion Item #2').click()
        page.wait_for_timeout(700)
        data['viewports'][str(width)]['samples']=page.evaluate('window.motionSamples')
        data['viewports'][str(width)]['expanded']=root.locator('button').evaluate_all('(es)=>es.map(e=>e.getAttribute("aria-expanded"))')
        root.screenshot(path=str(OUT/f'opened-{width}.png'))
        page.emulate_media(reduced_motion='reduce')
        root.get_by_role('button',name='Accordion Item #3').focus()
        page.keyboard.press('Enter')
        page.wait_for_timeout(100)
        data['viewports'][str(width)]['reduced_expanded']=root.locator('button').evaluate_all('(es)=>es.map(e=>e.getAttribute("aria-expanded"))')
        data['viewports'][str(width)]['reduced_transition']=root.locator('button').first.evaluate('(e)=>getComputedStyle(e).transitionDuration')
        page.emulate_media(reduced_motion='no-preference')
    response=page.request.get('https://raw.githubusercontent.com/twbs/bootstrap/main/LICENSE')
    assert response.ok
    (ROOT/'BOOTSTRAP-LICENSE.txt').write_bytes(response.body())
    browser.close()
(OUT/'content.json').write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
print('Captured accordion at 3 widths, active transition samples, keyboard and reduced motion')
