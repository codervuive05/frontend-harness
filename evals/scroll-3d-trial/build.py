"""Build original page code using observed assets and a pinned renderer library."""
from pathlib import Path
from html import escape
import json
import shutil

ROOT=Path(__file__).resolve().parent
data=json.loads((ROOT/'evidence/source/capture.json').read_text(encoding='utf-8'))
cards=[]
for i,m in enumerate(data['models']):
    asset=data['assets'][m['src']]['path']
    cards.append(f'''<article class="card product" aria-labelledby="title-{i}" data-state="loading">
<model-viewer alt="{escape(m['title'])}" src="/{asset}" tabindex="-1" aria-hidden="true"></model-viewer>
<h2 id="title-{i}">{escape(m['title'])}</h2>
<p class="fallback" role="status">Loading 3D model…</p>
<footer>{m['credit']}</footer></article>''')
html='''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><link rel="icon" href="data:,"><title>3D Shoe Explorer — local reconstruction</title><link rel="stylesheet" href="/assets/fonts.css"><link rel="stylesheet" href="/scene.css"></head><body>
<main class="cards" tabindex="0" aria-label="Shoe gallery. Scroll horizontally or use arrow keys.">
<section class="card intro"><h1>3D Shoe Explorer</h1><footer><p>Scroll Me ↔</p></footer></section>'''+''.join(cards)+'''<section class="card end" aria-label="End of gallery">fin.</section></main>
<nav class="controls" aria-label="Gallery controls"><button id="previous" aria-label="Previous card">←</button><button id="next" aria-label="Next card">→</button><button id="motion" aria-pressed="false">Reduce motion</button><button id="about" aria-haspopup="dialog">About</button></nav>
<p id="announcement" class="sr-only" aria-live="polite"></p>
<dialog aria-labelledby="about-title"><h2 id="about-title">About this reconstruction</h2><p>Scroll-linked model rotation, heading reveal and credits. Use horizontal scrolling, arrow keys or the gallery buttons.</p><p>Original demo by <a href="https://scroll-driven-animations.style/demos/3d-shoe-explorer/css/">Bramus</a>. Page layout adapted from observed evidence; interaction code rewritten. Renderer: model-viewer 3.1.1. Model credits and license links remain on each card.</p><p>The Nike model is for non-commercial use. This is a local evaluation; models are not included in the published skill.</p><form method="dialog"><button>Close</button></form></dialog>
<script type="module" src="/scene.js"></script></body></html>'''
site=ROOT/'site';site.mkdir(exist_ok=True)
(site/'index.html').write_text(html,encoding='utf-8')
for f in ('scene.css','scene.js'):shutil.copyfile(ROOT/f,site/f)
assert all((site/a['path']).is_file() for a in data['assets'].values())
print('Built 4-model scroll scene with local renderer, fonts and assets')
