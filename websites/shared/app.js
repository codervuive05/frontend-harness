import { cases, proofURL, repository } from './cases.js?v=en-2';
import { routes } from './routes.js?v=en';

const asset = name => new URL('./assets/' + name + '.webp', import.meta.url).href;
const qs = id => document.getElementById(id);
const localEvidence = ['localhost', '127.0.0.1', '[::1]'].includes(location.hostname);
const destinations = [
  ['01-overview', 'Overview'], ['02-gallery','Gallery'], ['03-compare','Compare'],
  ['04-catalog','Catalog'], ['05-workbench','Try a brief'], ['06-motion','Motion & 3D'], ['07-playbook','Playbook'],
];
const pageURL = id => new URL('../' + id + '/', import.meta.url).href;
const picture = (item, variant='', lazy=true) => `<img src="${asset(item.id+variant)}" alt="${item.title}, ${variant==='-mobile'?'mobile screenshot':variant==='-tablet'?'tablet screenshot':variant==='-before'?'before the changes':'desktop screenshot'}"${lazy?' loading="lazy"':''} decoding="async">`;
const pressedButtons = (items, enabled) => items.map(([value,label]) =>
  `<button type="button" class="chip" data-value="${value}" aria-pressed="${value===enabled}">${label}</button>`).join('');
function select(buttons, selectValue) {
  for (const button of buttons.querySelectorAll('button')) {
    button.setAttribute('aria-pressed', String(button.dataset.value===selectValue));
  }
}
function onChoices(element, callback) {
  element.addEventListener('click', event => {
    const button = event.target.closest('button[data-value]');
    if (!button || !element.contains(button)) return;
    select(element, button.dataset.value);
    callback(button.dataset.value);
  });
}

const headerLinks = document.querySelector('.nav-links');
if (headerLinks) {
  const path = location.pathname.replace(/index\.html$/, '');
  const links = destinations.map(([id,name]) => {
    const href = pageURL(id);
    const current = new URL(href).pathname === path ? ' aria-current="page"' : '';
    return `<a href="${href}"${current}>${name}</a>`;
  }).join('');
  headerLinks.innerHTML = links;
  headerLinks.classList.add('nav-links-full');
  headerLinks.insertAdjacentHTML('afterend', `<details class="nav-menu">
    <summary>Pages</summary><div class="nav-menu-panel">${links}</div>
  </details>`);
  const menu = document.querySelector('.nav-menu');
  menu.addEventListener('keydown', event => {
    if (event.key !== 'Escape' || !menu.open) return;
    menu.open = false;
    menu.querySelector('summary').focus();
  });
  document.addEventListener('click', event => {
    if (menu.open && !menu.contains(event.target)) menu.open = false;
  });
}

const footer = qs('footer');
if (footer) footer.innerHTML = `<div class="shell footer-layout"><a class="brand" href="${pageURL('01-overview')}"><span class="mark" aria-hidden="true">H</span> Frontend Harness</a>
<nav class="footer-links" aria-label="Frontend Harness pages">${destinations.map(([id,name])=>`<a href="${pageURL(id)}">${name}</a>`).join('')}<a href="${repository}">GitHub ↗</a></nav></div>`;

document.addEventListener('click', async event => {
  const button = event.target.closest('button[data-copy]');
  if (!button) return;
  const code = button.parentElement.querySelector('code');
  try {
    await navigator.clipboard.writeText(code.textContent);
    button.textContent = 'Copied';
  } catch {
    const range = document.createRange();
    range.selectNodeContents(code);
    window.getSelection()?.removeAllRanges();
    window.getSelection()?.addRange(range);
    button.textContent = 'Press Ctrl+C to copy';
  }
});


const hero = qs('hero-gallery');
if (hero) {
  const featured = ['moc','stock','ceramics','shoe'].map(id => cases.find(item => item.id===id));
  const choices = featured.map(item=>[item.id,item.id==='shoe'?'3D Explorer':item.title]);
  hero.innerHTML = `<div class="switcher" role="group" aria-label="Switch projects" id="hero-choices">${pressedButtons(choices,featured[0].id)}</div>
  <div class="stage-perspective"><div class="window"><div class="windowbar"><span class="traffic" aria-hidden="true"><i></i><i></i><i></i></span><span id="hero-label"></span><span>PROJECT PREVIEW</span></div>
  <a class="hero-shot" id="hero-shot"></a></div></div>`;
  const shot = qs('hero-shot');
  const reduceMotion = matchMedia('(prefers-reduced-motion: reduce)');
  let selection = 0;
  const show = async id => {
    const request = ++selection;
    const item = featured.find(caseItem=>caseItem.id===id);
    const template = document.createElement('template');
    template.innerHTML = picture(item,'',false);
    const image = template.content.firstElementChild;
    const previous = shot.querySelector('img:not(.stage-outgoing)');
    if (previous) {
      try { await image.decode(); } catch { /* Keep the destination accessible if the image fails. */ }
      if (request !== selection) return;
    }

    qs('hero-label').textContent = item.title;
    shot.href = pageURL('02-gallery') + '?case=' + item.id;
    shot.dataset.project = item.id;
    if (!previous || reduceMotion.matches) {
      shot.replaceChildren(image);
      return;
    }

    previous.classList.add('stage-outgoing');
    previous.setAttribute('aria-hidden','true');
    shot.replaceChildren(previous,image);
    image.classList.add('stage-incoming');
    image.addEventListener('animationend', () => previous.remove(), {once:true});
  };
  onChoices(qs('hero-choices'),show);
  show(featured[0].id);

  const frame = hero.querySelector('.stage-perspective');
  let scheduled = false;
  const positionFrame = () => {
    scheduled = false;
    const top = frame.getBoundingClientRect().top;
    const progress = Math.min(1,Math.max(0,(innerHeight*.9-top)/(innerHeight*.61)));
    frame.style.setProperty('--stage-angle', (reduceMotion.matches?0:13*(1-progress))+'deg');
  };
  const scheduleFrame = () => {
    if (scheduled) return;
    scheduled = true;
    requestAnimationFrame(positionFrame);
  };
  addEventListener('scroll',scheduleFrame,{passive:true});
  addEventListener('resize',scheduleFrame);
  reduceMotion.addEventListener('change',scheduleFrame);
  positionFrame();
}

const homeProof = qs('home-proof');
if (homeProof) {
  const moc = cases.find(item=>item.id==='moc');
  const stock = cases.find(item=>item.id==='stock');
  const runs = [
    ['desktop','1440 px',moc,'','Heading fonts','The Vietnamese heading mixed fonts. The final version uses Times New Roman consistently.'],
    ['tablet','768 px',stock,'-tablet','Filters and tables','The narrow layout switches from a table to records and preserves access to details.'],
    ['phone','390 px',moc,'-mobile','Date selection on mobile','Shorter date-picker labels fit on mobile. The two-night flow and demo confirmation still work.'],
  ];
  homeProof.innerHTML = `<div class="proof-picker"><div class="filters" id="proof-choices">${pressedButtons(runs.map(([id,label])=>[id,label]),'desktop')}</div><div id="proof-result" aria-live="polite"></div></div><div class="proof-display" id="proof-display"></div>`;
  const show = step => {
    const [,label,item,variant,title,description] = runs.find(([id])=>id===step);
    qs('proof-result').innerHTML = `<article class="proof-entry"><span>${item.title} · ${label}</span><h3>${title}</h3><p>${description}</p><a href="${proofURL(item)}">Read the test report ↗</a></article>`;
    const display = qs('proof-display');
    display.dataset.view=step;
    display.innerHTML=picture(item,variant);
  };
  onChoices(qs('proof-choices'),show);
  show('desktop');
}


const auditPlayback = qs('audit-playback');
if (auditPlayback) {
  const checks = [
    ['moc','The heading used two fonts in Chrome.','The heading now uses Times New Roman consistently.'],
    ['stock','The total combined different units.','The total now counts fully stocked SKUs.'],
    ['art','The opening resembled a lodging site and introduced classes too late.','Bold sans-serif type and earlier class listings make the purpose clear.'],
  ];
  const start = qs('audit-replay');
  const skip = qs('audit-skip');
  const report = qs('audit-round');
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  let timer;
  const show = count => {
    report.textContent = count === checks.length ? 'Round 2 · All three issues resolved' : 'Round 1 · Checking the fixes';
    auditPlayback.innerHTML = checks.map(([id,issue,change],index) => {
      const name = cases.find(item=>item.id===id).title;
      const resolved = index<count;
      return `<li data-resolved="${resolved}"><div><b>${name}</b><p>${resolved?change:issue}</p></div>
      <span class="audit-status">${resolved?'Fixed':'Needs a fix'}</span></li>`;
    }).join('');
  };
  const finish = () => {
    clearTimeout(timer);
    timer = undefined;
    show(checks.length);
    skip.hidden = true;
  };
  const play = () => {
    clearTimeout(timer);
    if (reduced.matches) {
      finish();
      return;
    }
    let count = 0;
    show(count);
    skip.hidden = false;
    const advance = () => {
      count++;
      if (count === checks.length) finish();
      else {
        show(count);
        timer = setTimeout(advance,620);
      }
    };
    timer = setTimeout(advance,720);
  };
  finish();

  const observer = new IntersectionObserver(entries => {
    if (!entries.some(entry=>entry.isIntersecting)) return;
    observer.disconnect();
    if (!reduced.matches && timer === undefined) play();
  },{threshold:.45});
  start.addEventListener('click', () => {
    observer.disconnect();
    play();
  });
  skip.addEventListener('click', () => {
    finish();
    start.focus();
  });
  observer.observe(auditPlayback);
}

const route = qs('route-workbench');
if (route) {
  route.innerHTML = `<div class="filters" id="route-choices" aria-label="Choose a brief">${pressedButtons(routes.map((r,i)=>[String(i),r.title]),'0')}</div><div id="route-result" aria-live="polite"></div>`;
  const modeNames = {plan:'Plan',design:'Design',redesign:'Redesign',build:'Build',clone:'Reconstruct UI',generate:'Generate assets',fix:'Fix',test:'Test',audit:'Audit'};
  const show = index => {
    const item = routes[Number(index)];
    qs('route-result').innerHTML = `<article class="route-panel"><blockquote>${item.brief}</blockquote>
    <div class="metadata">${item.modes.map(mode=>`<span class="tag">${modeNames[mode]}</span>`).join('')}</div>
    <p class="route-deliverable">Deliverable <code>${item.deliverable}</code></p>
    <p class="route-criteria">Verification criteria <code>${item.criteria.join(", ")}</code></p>
    <ul>${item.references.map(path=>`<li><a href="${repository}/blob/main/skills/frontend-harness/${path}"><code>${path.split('/').pop()}</code></a></li>`).join('')}</ul></article>`;
  };
  const routeChoices = qs('route-choices');
  onChoices(routeChoices,show);
  const shelf = qs('prompt-shelf');
  if (shelf) {
    shelf.innerHTML = `<div class="prompt-shelf-head"><h2>Pick a scenario</h2><p>These examples were run through the CLI.</p></div><div class="prompt-cards">${routes.map((item,index)=>`<button type="button" data-route="${index}">${item.brief}</button>`).join('')}</div>`;
    shelf.addEventListener('click',event => {
      const button = event.target.closest('[data-route]');
      if (!button) return;
      select(routeChoices,button.dataset.route);
      show(button.dataset.route);
      qs('route-result').scrollIntoView({block:'nearest'});
    });
  }
  show('0');
}

const gallery = qs('gallery');
if (gallery) {
  gallery.innerHTML = `<div class="filterbar"><div class="filters" aria-label="Filter projects" id="case-filter">${pressedButtons([['all','All'],...Array.from(new Set(cases.map(item=>item.area))).map(area=>[area,area])],'all')}</div>
    <p class="count" id="case-count" role="status"></p></div><div class="gallery-grid" id="case-grid"></div>
    <dialog id="case-dialog" aria-labelledby="case-title"><div class="dialog-head"><h2 id="case-title"></h2><button type="button" class="chip" id="case-close">Close <span aria-hidden="true">×</span></button></div><div class="dialog-content" id="case-content"></div></dialog>`;
  const grid = qs('case-grid');
  const index = qs('gallery-index');
  if (index) {
    index.innerHTML = cases.map(item=>`<a href="?case=${item.id}">${item.title}</a>`).join('');
  }
  const dialog = qs('case-dialog');
  const render = type => {
    const shown = cases.filter(item=>type==='all'||item.area===type);
    qs('case-count').textContent = `${shown.length} project${shown.length===1?'':'s'}`;
    grid.classList.toggle('case-exhibition',type==='all');
    grid.innerHTML = shown.map(item=>`<article class="case"><button class="case-shot" type="button" data-case="${item.id}" aria-label="Open project ${item.title}">${picture(item)}</button><div class="case-body"><span class="tag">${item.area}</span><h2>${item.title}</h2><p>${item.brief}</p><button type="button" class="text-button" data-case="${item.id}">View results →</button></div></article>`).join('');
  };
  let opener;
  function openCase(item, source) {
    opener=source;
    qs('case-title').textContent=item.title;
    qs('case-content').innerHTML=`<div class="dialog-details"><p><strong>Brief</strong>${item.brief}</p><p><strong>What we tested</strong>${item.evidence}</p></div>
    <div class="detail-after"><a href="${proofURL(item)}">Read the report ↗</a>${localEvidence&&item.local?`<a href="../..${'/' + item.local}" target="_blank" rel="noopener">Open demo ↗</a>`:''}${item.before?`<a href="${pageURL('03-compare')}?case=${item.id}">Compare before and after →</a>`:''}</div>
    <div class="filters" id="viewport-choice" aria-label="Screenshot size">${pressedButtons([['desktop','Desktop'],['mobile','Mobile']],'desktop')}</div><div id="case-image"></div>`;
    const show = value => {
      qs('case-image').innerHTML=picture(item,value==='mobile'?'-mobile':'',false);
      qs('case-image').firstElementChild.classList.toggle('mobile-preview',value==='mobile');
    };
    onChoices(qs('viewport-choice'),show);
    show('desktop');
    dialog.showModal();
    qs('case-close').focus();
  }
  grid.addEventListener('click', event => {
    const button=event.target.closest('button[data-case]');
    if (button) openCase(cases.find(item=>item.id===button.dataset.case),button);
  });
  dialog.addEventListener('close',()=>opener?.focus());
  qs('case-close').addEventListener('click',()=>dialog.close());
  onChoices(qs('case-filter'),render);
  render('all');
  const requested = new URLSearchParams(location.search).get('case');
  const item = cases.find(entry=>entry.id===requested);
  if (item) openCase(item,grid.querySelector(`button[data-case="${item.id}"]`));
}

const comparison = qs('comparison-stage');
if (comparison) {
  const examples = cases.filter(item=>item.before);
  const changes = {
    moc:'This revision focused on the Vietnamese heading font. The preview shows the change in the opening section.',
    art:'The revised page introduces the classes and age filters earlier in the flow.',
  };
  const choices = qs('compare-choices');
  const split = qs('comparison-split');
  const show = id => {
    const item = examples.find(entry=>entry.id===id);
    comparison.innerHTML = picture(item, '-before', false) + picture(item, '', false);
    comparison.lastElementChild.className = 'after';
    comparison.lastElementChild.alt = item.title + ', after the changes';
    qs('compare-brief').textContent = item.brief;
    qs('compare-change').textContent = changes[id];
    qs('compare-links').innerHTML = `<a href="${pageURL('02-gallery')}?case=${id}">Full screenshots →</a><a href="${proofURL(item)}">Report ↗</a>`;
  };
  const requested = new URLSearchParams(location.search).get('case');
  const first = examples.find(item=>item.id===requested)?.id ?? examples[0].id;
  const reel = qs('compare-reel');
  if (reel) {
    const views = cases.filter(item=>item.id!=='shoe');
    let offset = 0;
    const showReel = () => {
      const sequence = [0,1,2,3].map(position=>views[(position+offset)%views.length]);
      reel.innerHTML = sequence.map(item=>`<a href="${item.before?'?case='+item.id:pageURL('02-gallery')+'?case='+item.id}">${picture(item)}<span>${item.title}</span></a>`).join('');
    };
    qs('compare-next').addEventListener('click',()=>{
      offset = (offset+1)%views.length;
      showReel();
    });
    showReel();
  }
  choices.innerHTML = pressedButtons(examples.map(item=>[item.id,item.title]),first);
  const renderSplit = () => comparison.style.setProperty('--split',split.value+'%');
  split.addEventListener('input',renderSplit);
  const dragSplit = event => {
    const bounds = comparison.getBoundingClientRect();
    split.value = Math.round((event.clientX-bounds.left)/bounds.width*100);
    renderSplit();
  };
  comparison.addEventListener('pointerdown',event => {
    if (event.button !== 0 || !event.isPrimary) return;
    comparison.setPointerCapture(event.pointerId);
    dragSplit(event);
  });
  comparison.addEventListener('pointermove',event => {
    if (comparison.hasPointerCapture(event.pointerId)) dragSplit(event);
  });
  onChoices(choices,show);
  show(first);
}

const motion = qs('motion-frame');
if (motion) {
  const states = [['0.5','Between models 1 and 2'],['1.0','Model 2'],['1.5','Between models 2 and 3']];
  const choices = qs('motion-choices');
  choices.innerHTML = pressedButtons(states,'1.0');
  const show = stage => {
    const caption = states.find(([id])=>id===stage)[1];
    motion.innerHTML = `<img alt="3D Shoe Explorer, ${caption.toLowerCase()}" src="${asset('motion-'+stage)}" width="1120" height="672">`;
    qs('motion-caption').textContent = caption + ' · desktop capture';
  };
  onChoices(choices,show);
  show('1.0');
  const start = qs('launch-motion');
  const live = qs('live-motion');
  if (!localEvidence) {
    document.querySelector('[aria-labelledby="motion-heading"] .section-head p').textContent = 'Select a scroll position to inspect the recorded WebGL scene, then try the interactive CSS 3D study below.';
    document.querySelector('.motion-description').textContent = 'These are captured frames from the WebGL evaluation. Use the angle control below to explore CSS 3D perspective.';
    const studyLink = document.createElement('a');
    studyLink.className = start.className;
    studyLink.href = '#transform-title';
    studyLink.textContent = 'Try the interactive 3D study';
    start.replaceWith(studyLink);
  }
  start.addEventListener('click', async () => {
    if (!live.hidden) {
      live.hidden = true;
      live.replaceChildren();
      start.setAttribute('aria-expanded','false');
      start.textContent = 'Open WebGL demo';
      return;
    }
    const demo = new URL('../../evals/scroll-3d-trial/site/index.html',location.href);
    start.disabled = true;
    let available = false;
    try { available = (await fetch(demo, {method:'HEAD'})).ok; } catch {}
    live.innerHTML = available
      ? `<p><a href="${demo.href}" target="_blank" rel="noopener">Open WebGL in a separate tab ↗</a></p><iframe src="${demo.href}" title="3D Shoe Explorer WebGL demo" loading="lazy"></iframe>`
      : `<p>Build the WebGL demo in your local checkout. <a href="${repository}/blob/main/evals/scroll-3d-trial/README.md">Read the build instructions ↗</a></p>`;
    live.hidden = false;
    start.disabled = false;
    start.setAttribute('aria-expanded','true');
    start.textContent = 'Close WebGL demo';
    live.scrollIntoView({block:'start', behavior:'instant'});
    live.querySelector('a')?.focus({preventScroll:true});
  });
}

const guideGrid = qs('guide-grid');
if (guideGrid) {
  const groups = [['design','Design'],['build','Build'],['media','Media'],['test','Test']];
  const guides = [
    ['design','product-discovery','Analyze the brief','Identify the audience, main flow, and expected deliverables before designing.'],
    ['design','visual-direction','Visual direction','Choose typography, color, hierarchy, and layout rhythm.'],
    ['design','contextual-design','Contextual design','Adapt the visual language to the interface and its content.'],
    ['design','native-ui','Mobile UI','Follow platform conventions, touch target sizes, and safe areas.'],
    ['design','library-growth','Extend the catalog','Save and verify new design directions when the catalog lacks a suitable example.'],
    ['build','frontend-implementation','Frontend implementation','Build the structure, states, and responsive behavior.'],
    ['build','redesign-and-repair','Redesign and repair','Preserve the flow, identify what needs fixing, and compare the result with the earlier version.'],
    ['build','interface-cloning','Authorized reconstruction','Define the scope and establish which source materials you have permission to use.'],
    ['build','motion','Web motion','Choose motion, timing, and reduced-motion behavior.'],
    ['build','web-3d','Web 3D','Plan model loading, rendering budgets, and fallbacks.'],
    ['media','design-assets','Prepare design assets','Tie images, video, and graphics to the purpose of the screen.'],
    ['media','brand-assets','Logos and identity','Create brand marks and check sizing and monochrome variants.'],
    ['media','image-generation','Generate images','Prepare prompts, choose an option, and check the image in its layout.'],
    ['media','video-assets','Video and posters','Prepare posters, codecs, loading, and playback states.'],
    ['media','graphics-and-charts','Graphics and charts','Choose a data representation and make it readable with assistive technology.'],
    ['test','verification','Verify the result','Render the page, exercise the flow, capture evidence, and document the test scope.'],
    ['test','clone-inspection','Inspect the source interface','Confirm which sections, viewports, and states are available for comparison.'],
    ['test','clone-motion-inspection','Inspect source motion','Record motion cues and scroll states before comparing implementations.'],
  ];
  const outputs = {
    design:['Design direction','design-artifact'],
    build:['Working interface','frontend-change'],
    media:['Design assets','asset'],
    test:['Test evidence','evidence'],
  };
  const output = qs('guide-output');
  const order = qs('guide-order');
  const choices = qs('guide-choices');
  choices.innerHTML = pressedButtons([['all','All'],...groups],'all');
  const query = qs('guide-query');
  const fold = value => value.toLowerCase().normalize('NFD').replace(/\p{M}/gu,'').replace(/đ/g,'d').trim();
  let currentGroup = 'all';
  const render = () => {
    const term = fold(query.value);
    const shown = guides.filter(([id,...fields])=>(currentGroup==='all'||currentGroup===id)
      && (!output.value||outputs[id][1]===output.value) && fold(fields.join(' ')).includes(term));
    if (order.value==='name') shown.sort((left,right)=>left[2].localeCompare(right[2],'en'));
    qs('guide-count').textContent = shown.length + (shown.length===1?' playbook':' playbooks');
    guideGrid.innerHTML = shown.map(([group,path,title,description])=>`<article class="surface"><p class="tag">${outputs[group][0]}</p><h3><a href="${repository}/blob/main/skills/frontend-harness/references/${path}.md">${title} <span aria-hidden="true">↗</span></a></h3><p>${description}</p></article>`).join('');
  };
  onChoices(choices,group => {
    currentGroup = group;
    render();
  });
  query.addEventListener('input',render);
  output.addEventListener('change',render);
  order.addEventListener('change',render);
  render();
}

const catalog = qs('catalog-grid');
if (catalog) {
  const query = qs('catalog-query');
  const surface = qs('catalog-surface');
  const theme = qs('catalog-theme');
  theme?.addEventListener('click',()=>{
    const light = document.body.classList.toggle('catalog-light');
    theme.setAttribute('aria-pressed',String(light));
    theme.textContent = light?'Dark theme':'Light theme';
  });
  const surfaces = {'product-ui':'Business apps', marketing:'Marketing', 'data-ui':'Data', 'native-mobile':'Mobile apps', immersive:'Immersive experiences', reading:'Reading'};
  const colors = {canvas:'Canvas', surface:'Surface', text:'Primary text', muted:'Secondary text', action:'Action', action_text:'Button text'};
  const normalize = value => value.toLowerCase().normalize('NFD').replace(/\p{M}/gu,'').replace(/đ/g,'d').trim();
  async function loadDirections() {
    const response = await fetch(new URL('./catalog-data.json?v=en', import.meta.url));
    if (!response.ok) throw new Error('Could not open the catalog');
    const directions = await response.json();
    for (const kind of new Set(directions.map(item=>item.surface))) surface.add(new Option(surfaces[kind] ?? kind,kind));
    const render = () => {
      const phrase = normalize(query.value);
      const terms = phrase.split(/\s+/);
      const candidates = directions.filter(item=>!surface.value||item.surface===surface.value);
      const searchable = item => normalize([
        item.id.replace(/-/g,' '), item.context, ...Object.values(item.typography),
        ...Object.values(item.palette), item.distribution, item.layout,
      ].join(' '));
      const exact = candidates.filter(item=>searchable(item).includes(phrase));
      const results = exact.length ? exact : candidates.filter(item=>{
        const words = new Set(searchable(item).split(/[^\p{L}\p{N}#]+/u));
        return terms.every(term=>words.has(term));
      });
      qs('catalog-count').textContent = results.length + (results.length===1?' design direction':' design directions');
      catalog.innerHTML = results.map(item=>`<article class="surface design-card"><span class="tag">${surfaces[item.surface] ?? item.surface}</span>
        <h2>${item.context}</h2><div class="swatches" aria-hidden="true">${Object.values(item.palette).map(color=>`<span style="background:${color}"></span>`).join('')}</div>
        <dl class="type-list"><div><dt>Heading</dt><dd>${item.typography.heading}</dd></div><div><dt>Body</dt><dd>${item.typography.body}</dd></div>${item.typography.data ? `<div><dt>Data</dt><dd>${item.typography.data}</dd></div>` : ""}</dl>
        <details class="library-detail"><summary>Colors, distribution, and layout</summary><dl class="palette-list">${Object.entries(item.palette).map(([role,color])=>`<div><dt>${colors[role]}</dt><dd><code>${color}</code></dd></div>`).join('')}</dl>
        <div class="palette-example" style="--demo-bg:${item.palette.canvas};--demo-panel:${item.palette.surface};--demo-text:${item.palette.text};--demo-action:${item.palette.action};--demo-action-text:${item.palette.action_text}">
          <div><b>${item.context}</b><span>Primary action</span></div></div>
        <p><strong>Color distribution</strong> ${item.distribution}</p><p><strong>Layout</strong> ${item.layout}</p></details></article>`).join('');
      if (!results.length) catalog.innerHTML = '<p>Try another font name or broaden the interface filter.</p>';
    };
    query.addEventListener('input',render);
    surface.addEventListener('change',render);
    render();
  }
  loadDirections().catch(() => { qs('catalog-count').textContent = 'The catalog could not load. Try reloading the page.'; });
}

const angle = qs('transform-angle');
if (angle) {
  const turn = () => {
    qs('study-object').style.setProperty('--angle',angle.value+'deg');
    qs('angle-value').value = angle.value+'°';
  };
  angle.addEventListener('input',turn);
  turn();
}
