from pathlib import Path
from html import escape
import json
import shutil
ROOT=Path(__file__).resolve().parent
d=json.loads((ROOT/'evidence/motion-source/content.json').read_text(encoding='utf-8'))
items=[]
for i,item in enumerate(d['items']):
    items.append(f'''<section class="accordion-item"><h2><button id="trigger-{i}" aria-expanded="{'true' if i==0 else 'false'}" aria-controls="panel-{i}">{escape(item['heading'])}<span class="chevron" aria-hidden="true"></span></button></h2><div id="panel-{i}" role="region" aria-labelledby="trigger-{i}" class="panel" {'' if i==0 else 'hidden'}><div class="accordion-body">{item['body']}</div></div></section>''')
html='''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><link rel="icon" href="data:,"><title>Accordion fidelity trial</title><link rel="stylesheet" href="/motion.css"></head><body><main><div class="accordion">'''+''.join(items)+'''</div><p class="attribution">Original local reconstruction. Example text by the <a href="https://getbootstrap.com/docs/5.3/components/accordion/">Bootstrap team</a>, <a href="https://creativecommons.org/licenses/by/3.0/">CC BY 3.0</a>; layout and interaction reimplemented. Bootstrap code license: MIT.</p></main><script src="/motion.js"></script></body></html>'''
(ROOT/'site/motion.html').write_text(html,encoding='utf-8')
for filename in ('motion.css','motion.js'):
    shutil.copyfile(ROOT/filename,ROOT/'site'/filename)
print('Built motion component')
