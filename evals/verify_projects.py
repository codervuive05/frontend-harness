"""Behavioral evaluation through standalone file entry points. Requires Playwright.
Run: python evals/verify_projects.py. Exits nonzero on any failed assertion.
"""
from pathlib import Path
from datetime import date, timedelta, datetime
import json
import argparse
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--browser', choices=('chrome', 'chromium', 'webkit'), default='chrome')
parser.add_argument('--output', type=Path, default=ROOT/'reports'/datetime.now().strftime('%Y-%m-%d_%H-%M-%S-%f'), help='Evidence directory; defaults to a unique timestamped run')
args = parser.parse_args()
OUT = args.output.resolve()
OUT.mkdir(parents=True, exist_ok=True)
report = {'generated': datetime.now().isoformat(), 'entry': 'file:// index.html',
          'browser': args.browser, 'checks': [], 'fonts': {}}

def require(condition, label):
    assert condition, label
    report['checks'].append({'check':label,'status':'passed'})

def focus(page, selector):
    return page.locator(selector).evaluate('(e)=>e===document.activeElement')

def moc(page, width):
    prefix=f'moc-an {width}: '
    page.locator('[data-room="vuon"]').click()
    require(page.locator('#room').input_value()=='vuon' and focus(page,'#arrival'),prefix+'room selection and date focus')
    page.locator('button[type=submit]').click()
    require(page.locator('#arrival-error').inner_text()!='' and focus(page,'#arrival'),prefix+'empty submit error and first-invalid focus')
    page.locator('#arrival').fill('2020-01-01')
    page.locator('#name').fill('Lan')
    page.locator('#email').fill('invalid')
    page.locator('button[type=submit]').click()
    require(page.locator('#arrival').get_attribute('aria-invalid')=='true' and page.locator('#email').get_attribute('aria-invalid')=='true',prefix+'past date and malformed email rejected')
    target=date.today()+timedelta(days=7)
    page.locator('#arrival').fill(target.isoformat())
    page.locator('#email').fill('lan@example.com')
    page.locator('#email').press('Enter')
    require(page.locator('#result').is_visible() and 'Chưa gửi tới Mộc An' in page.locator('#result').inner_text() and focus(page,'#result'),prefix+'keyboard submit with truthful demo success and focus')
    expected = page.evaluate("""([year, month, day]) =>
      new Date(year, month - 1, day).toLocaleDateString('vi-VN')""",
                             list((target + timedelta(days=2)).timetuple()[:3]))
    require(page.locator('#departure').input_value()==expected,prefix+'checkout exactly two calendar nights later')
    page.screenshot(path=str(OUT/f'moc-an-success-{width}.png'),full_page=True)
    page.locator('#name').fill('Mai')
    require(page.locator('#result').is_hidden(),prefix+'edit dismisses stale success')
    page.reload()
    require(page.locator('#name').input_value()=='',prefix+'reload removes personal input')

def cham(page,width):
    prefix=f'cham-nho {width}: '
    page.locator('.filter [data-age="7-9"]').click()
    require(page.locator('.class-card:visible').count()==1 and 'Thành phố tí hon' in page.locator('.class-card:visible').inner_text(),prefix+'age filter selects correct single class')
    page.locator('.class-card:visible .class-select').click()
    require(page.locator('#child-age').input_value()=='7-9' and page.locator('#chosen-class').input_value()=='Thành phố tí hon' and focus(page,'#parent'),prefix+'class choice prefills age and class and focuses name')
    page.locator('button[type=submit]').click()
    require(focus(page,'#parent') and page.locator('#parent-error').inner_text()!='',prefix+'empty name error and focus')
    page.locator('#parent').fill('Minh Anh')
    page.locator('#email').fill('invalid')
    page.locator('button[type=submit]').click()
    require(page.locator('#email').get_attribute('aria-invalid')=='true' and focus(page,'#email'),prefix+'invalid email rejected')
    page.locator('#child-age').select_option('4-6')
    require(page.locator('#chosen-class').input_value()=='' and page.locator('#chosen-class option[data-age="7-9"]').is_disabled(),prefix+'age change clears and disables incompatible course')
    page.locator('#chosen-class').select_option(label='Những chấm màu vui')
    page.locator('#email').fill('parent@example.com')
    page.locator('#email').press('Enter')
    require(page.locator('#success').is_visible() and 'chưa gửi thông tin' in page.locator('#success').inner_text() and focus(page,'#success'),prefix+'keyboard submit creates truthful local success and focus')
    page.screenshot(path=str(OUT/f'cham-nho-success-{width}.png'),full_page=True)
    page.locator('#parent').fill('Mai Anh')
    require(page.locator('#success').is_hidden(),prefix+'editing dismisses success')
    page.reload()
    require(page.locator('#parent').input_value()=='',prefix+'reload clears personal input')

def kho(page,width):
    prefix=f'kho-nhip {width}: '
    require(page.locator('#rows tr').count()==8,prefix+'eight initial stock rows')
    page.locator('#search').fill('gang tay')
    require(page.locator('#rows tr').count()==1 and 'BH-018' in page.locator('#rows').inner_text(),prefix+'accent-insensitive search')
    page.locator('#search').fill('unmatched item 12345')
    require(page.locator('#empty').is_visible() and page.locator('.table-wrap').is_hidden(),prefix+'empty state')
    page.locator('#empty-reset').click()
    require(page.locator('#rows tr').count()==8 and focus(page,'#search'),prefix+'empty reset restores eight rows and search focus')
    page.locator('#status').select_option('low')
    require(page.locator('#rows tr').count()==4,prefix+'low-stock filter includes exhausted stock')
    page.locator('#category').select_option(label='Đóng gói')
    require(page.locator('#rows tr').count()==2,prefix+'combined category/status filter')
    button=page.locator('[data-sku="DG-042"]')
    button.focus()
    page.keyboard.press('Enter')
    require(page.locator('#details').is_visible() and '100' in page.locator('#detail-content').inner_text(),prefix+'keyboard opens detail with replenishment value')
    page.screenshot(path=str(OUT/f'kho-nhip-dialog-{width}.png'),full_page=True)
    page.keyboard.press('Escape')
    page.locator('#details').wait_for(state='hidden')
    page.wait_for_function("document.activeElement.matches('[data-sku=DG-042]')")
    require(page.locator('#details').is_hidden() and focus(page,'[data-sku="DG-042"]'),prefix+'Escape closes modal and restores opener focus')
    button.press('Enter')
    page.locator('#done').click()
    page.wait_for_function("document.activeElement.matches('[data-sku=DG-042]')")
    require(page.locator('#details').is_hidden() and focus(page,'[data-sku="DG-042"]'),prefix+'done closes modal and restores focus')
    page.locator('#reset').click()
    require(page.locator('#rows tr').count()==8,prefix+'reset restores complete inventory')

def tu_sach(page, width):
    prefix = f'tu-sach {width}: '
    query = page.get_by_role('searchbox', name='Tìm tài liệu')
    clear = page.get_by_role('button', name='Xóa tìm kiếm')
    status = page.get_by_role('status')
    require(page.locator('article:visible').count() == 3 and clear.is_hidden(), prefix + 'three initial titles')
    query.fill('  CUỐI TUẦN  ')
    require(page.locator('article:visible').count() == 1 and 'Bản đồ' in page.locator('article:visible').inner_text(),
            prefix + 'search trims input and ignores case')
    query.fill('mang thẻ')
    require(page.locator('article:visible').count() == 1 and 'Hướng dẫn' in page.locator('article:visible').inner_text(),
            prefix + 'search includes document descriptions')
    query.fill('no matching title 123')
    require(page.locator('article:visible').count() == 0 and 'Không tìm thấy' in status.inner_text()
            and page.locator('#empty').is_visible(), prefix + 'empty results expose readable and live feedback')
    clear.press('Enter')
    require(query.input_value() == '' and focus(page, '#query') and page.locator('article:visible').count() == 3,
            prefix + 'keyboard reset restores content and focus')
    query.fill('trẻ')
    query.press('Escape')
    require(query.input_value() == '' and page.locator('article:visible').count() == 3, prefix + 'Escape clears search')


try:
    with sync_playwright() as p:
        engine = p.webkit if args.browser == 'webkit' else p.chromium
        browser = engine.launch(channel='chrome' if args.browser == 'chrome' else None)
        report['browser_version']=browser.version
        for project, workflow in [('cham-nho',cham),('moc-an',moc),('kho-nhip',kho),('tu-sach',tu_sach)]:
            for width in [320,390,768,1440]:
                context=browser.new_context(viewport={'width':width,'height':900},device_scale_factor=1,reduced_motion='reduce')
                page=context.new_page()
                errors=[]
                page.on('pageerror',lambda e: errors.append(str(e)))
                page.goto((ROOT/'projects'/project/'index.html').as_uri())
                require(page.evaluate('document.documentElement.scrollWidth <= innerWidth'),f'{project} {width}: no document horizontal overflow')
                page.screenshot(path=str(OUT/f'{project}-{width}.png'),full_page=True)
                if args.browser == 'webkit':
                    # Some WebKit configurations omit links from the default Tab order.
                    skip = page.locator('.skip')
                    target = skip.get_attribute('href')
                    skip.focus()
                    page.keyboard.press('Enter')
                    require(page.evaluate('location.hash') == target,
                            f'{project} {width}: focused skip link activates with Enter')
                else:
                    page.keyboard.press('Tab')
                    require(focus(page,'.skip'),f'{project} {width}: first Tab reaches skip link')
                if width==1440 and args.browser != 'webkit':
                    cdp=context.new_cdp_session(page)
                    cdp.send('DOM.enable');cdp.send('CSS.enable')
                    node=cdp.send('DOM.getDocument')['root']['nodeId']
                    heading=cdp.send('DOM.querySelector',{'nodeId':node,'selector':'h1'})['nodeId']
                    report['fonts'][project]=cdp.send('CSS.getPlatformFontsForNode',{'nodeId':heading})
                workflow(page,width)
                require(errors==[],f'{project} {width}: no page JavaScript errors')
                context.close()
        browser.close()
    report['status']='passed'
except Exception as error:
    report['status']='failed';report['failure']=str(error)
    raise
finally:
    (OUT/'verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({'status':report.get('status'),'checks':len(report['checks']),'failure':report.get('failure')},ensure_ascii=True))
