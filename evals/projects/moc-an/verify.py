from playwright.sync_api import sync_playwright
from datetime import date, timedelta
import json
from pathlib import Path

root = Path(__file__).parent
results = []
with sync_playwright() as p:
    browser = p.chromium.launch(headless=True, channel='chrome')
    page = browser.new_page(viewport={"width":1440,"height":1000}, device_scale_factor=1)
    errors=[]
    page.on('pageerror',lambda error: errors.append(str(error)))
    page.goto((root/'index.html').as_uri())
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    results.append('PASS: desktop 1440px has no horizontal overflow')
    page.get_by_role('button',name='Chọn nhà vườn').click()
    assert page.locator('#room').input_value()=='vuon'
    assert page.locator('#arrival').evaluate('(el)=>el===document.activeElement')
    page.get_by_role('button',name='Tạo lời hỏi thử').click()
    assert page.locator('#arrival-error').inner_text()=='Vui lòng chọn ngày đến.'
    assert page.locator('#arrival').evaluate('(el)=>el===document.activeElement')
    results.append('PASS: room CTA selects garden room; empty submit focuses first invalid field')
    page.locator('#arrival').fill('2020-01-01')
    page.locator('#name').fill('Lan')
    page.locator('#email').fill('invalid')
    page.get_by_role('button',name='Tạo lời hỏi thử').click()
    assert page.locator('#arrival').get_attribute('aria-invalid')=='true'
    assert page.locator('#email').get_attribute('aria-invalid')=='true'
    results.append('PASS: past date and malformed email rejected')
    target=date.today()+timedelta(days=7)
    page.locator('#arrival').fill(target.isoformat())
    page.locator('#email').fill('lan@example.com')
    page.locator('#email').press('Enter')
    assert page.locator('#result').is_visible()
    assert 'Chưa gửi tới Mộc An' in page.locator('#result').inner_text()
    assert page.locator('#result').evaluate('(el)=>el===document.activeElement')
    results.append('PASS: keyboard Enter submits valid inquiry; explicit demo success receives focus')
    page.screenshot(path=str(root/'success.png'),full_page=True)
    page.locator('#name').fill('Mai')
    assert page.locator('#result').is_hidden()
    results.append('PASS: edits dismiss stale success')
    page.reload()
    assert page.locator('#name').input_value()==''
    page.keyboard.press('Tab')
    assert page.locator('.skip').evaluate('(el)=>el===document.activeElement')
    results.append('PASS: reload clears personal data; first Tab reaches skip link')
    page.set_viewport_size({'width':390,'height':844})
    page.goto((root/'index.html').as_uri())
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    page.get_by_role('button',name='Chọn nhà núi').click()
    page.locator('#arrival').fill(target.isoformat())
    page.locator('#name').fill('Mai')
    page.locator('#email').fill('mai@example.com')
    page.get_by_role('button',name='Tạo lời hỏi thử').click()
    assert page.locator('#result').is_visible()
    results.append('PASS: 390px has no horizontal overflow and inquiry succeeds')
    page.set_viewport_size({'width':320,'height':740})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    results.append('PASS: 320px has no horizontal overflow')
    assert errors==[]
    results.append('PASS: no JavaScript page errors')
    browser.close()
(root/'verification.json').write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding='utf-8')
print('\n'.join(results))
