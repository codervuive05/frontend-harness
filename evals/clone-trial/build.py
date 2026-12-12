"""Build editable static routes from observed content, without upstream bundles."""
from pathlib import Path
from html import escape as esc
from urllib.parse import urlparse
import json
import shutil

ROOT = Path(__file__).resolve().parent
SITE = ROOT/'site'
DATA = json.loads((ROOT/'evidence/source/content.json').read_text(encoding='utf-8'))
ROUTES = {'home':'/', 'travel':'/catalogue/category/books/travel_2/index.html', 'detail':'/catalogue/its-only-the-himalayas_981/index.html'}

def link(url):
    path=urlparse(url).path
    if path in ROUTES.values() or path=='/catalogue/category/books_1/index.html':
        return '/' if path=='/catalogue/category/books_1/index.html' else path
    return url

def image(url):
    return '/assets/'+Path(urlparse(url).path).name

def rating(value):
    n={'One':1,'Two':2,'Three':3,'Four':4,'Five':5}[value.split()[-1]]
    stars=''.join(f'<span class="{"filled" if i<n else ""}" aria-hidden="true">★</span>' for i in range(5))
    return f'<p class="stars" aria-label="{n} out of 5 stars">{stars}</p>'

def cards(books):
    rendered=[]
    for b in books:
        rendered.append(f'''<li><article class="book">
<div class="cover"><a href="{esc(link(b['url']))}"><img src="{image(b['image'])}" alt="{esc(b['title'])}"></a></div>
{rating(b['rating'])}<h3><a href="{esc(link(b['url']))}" title="{esc(b['title'])}">{esc(b['label'])}</a></h3>
<div class="buy"><p class="price">{esc(b['price'])}</p><p class="stock"><span aria-hidden="true">✔</span> {esc(b['stock'])}</p>
<form method="get"><button type="submit">Add to basket</button></form></div></article></li>''')
    return '<ol class="books">'+''.join(rendered)+'</ol>'

def warning(text):
    return '<div class="warning"><strong>Warning!</strong>'+esc(text.removeprefix('Warning!'))+'</div>'

def render(name):
    d=DATA[name]
    crumbs=''.join('<li>'+ (f'<a href="{esc(link(b["url"]))}">{esc(b["text"])}</a>' if b.get('url') else esc(b['text']))+'</li>' for b in d['breadcrumbs'])
    if name!='detail':
        categories=d['categories']
        children=''.join(f'<li><a {"aria-current=page" if c["text"]==d["heading"] else ""} href="{esc(link(c["url"]))}">{esc(c["text"])}</a></li>' for c in categories[1:])
        sidebar=f'<aside><nav aria-label="Book categories"><a class="books-root" href="/">Books</a><ul>{children}</ul></nav></aside>'
        count='<strong>1000</strong> results - showing <strong>1</strong> to <strong>20</strong>.' if name=='home' else '<strong>11</strong> results.'
        pager='<div class="pager">Page 1 of 50 <a href="https://books.toscrape.com/catalogue/page-2.html">next</a></div>' if name=='home' else ''
        body=f'<div class="catalog">{sidebar}<section class="listing"><header class="section-heading"><h1>{esc(d["heading"])}</h1></header><div class="result-count">{count}</div>{warning(d["warning"])}{cards(d["books"])}{pager}</section></div>'
    else:
        b=d['detail']
        table=''.join(f'<tr><th scope="row">{esc(k)}</th><td>{esc(v)}</td></tr>' for k,v in b['table'])
        body=f'''<div class="detail-top"><div class="large-cover"><div><img src="{image(b['image'])}" alt="{esc(d['heading'])}"></div></div><section class="summary"><h1>{esc(d['heading'])}</h1><p class="price">{esc(b['price'])}</p><p class="stock"><span aria-hidden="true">✔</span> {esc(b['stock'])}</p>{rating(b['rating'])}<hr>{warning(d['warning'])}</section></div>
<header class="subheading"><h2>Product Description</h2></header><p class="description">{esc(b['description'])}</p>
<header class="subheading"><h2>Product Information</h2></header><table>{table}</table>
<header class="subheading related-heading"><h2>Products you recently viewed</h2></header>{cards(d['books'])}'''
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><link rel="icon" href="data:,"><title>{esc(d['title'])}</title><link rel="stylesheet" href="/styles.css"></head><body>
<header class="masthead wrap"><div><a href="/">Books to Scrape</a> <small>We love being scraped!</small></div></header>
<main class="wrap"><div class="paper"><ol class="breadcrumbs">{crumbs}</ol>{body}</div></main></body></html>'''

for name,path in ROUTES.items():
    target=SITE/('index.html' if path=='/' else path.lstrip('/'))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(render(name),encoding='utf-8')
shutil.copyfile(ROOT/'styles.css',SITE/'styles.css')
for path in ROUTES.values():
    p=SITE/('index.html' if path=='/' else path.lstrip('/'))
    assert '<h1>' in p.read_text(encoding='utf-8'), p
assert len(list((SITE/'assets').glob('*.jpg')))==31
print('Built 3 routes; 31 local images; original HTML/CSS, no upstream JS/CSS bundle')
