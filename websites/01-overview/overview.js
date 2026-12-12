const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');

const setup = document.querySelector('#install-options');
if (setup) {
  const hosts = [
    ['CLI', 'Install from the checkout with Python 3.10 or later.', 'python -m pip install .'],
    ['Codex', 'Copy the entire skill folder into .agents/skills/ in your project, then call it in a new session.', '$frontend-harness Choose a design direction and test it on mobile'],
    ['Claude Code', 'Copy the entire skill folder into .claude/skills/ in your project, then call it in a new session.', '/frontend-harness'],
    ['Antigravity', 'Copy the entire skill folder into .agents/skills/ in your project, then call it in a new session.', '/frontend-harness'],
  ];
  setup.innerHTML = `<div class="filters setup-tabs" role="tablist" aria-label="Installation method">${hosts.map(([host],index)=>`<button type="button" id="install-tab-${index}" class="chip" role="tab" aria-selected="${index===0}" aria-controls="install-method" tabindex="${index===0?0:-1}">${host}</button>`).join('')}</div>
    <div id="install-method" role="tabpanel" tabindex="0"></div>`;
  const tabs = [...setup.querySelectorAll('[role="tab"]')];
  const panel = setup.querySelector('#install-method');
  const selectHost = index => {
    tabs.forEach((tab,i)=>{
      tab.setAttribute('aria-selected',String(i===index));
      tab.tabIndex = i===index?0:-1;
    });
    panel.setAttribute('aria-labelledby',tabs[index].id);
    const [,description,command] = hosts[index];
    panel.innerHTML = `<p>${description}</p><div class="codebar"><code>${command}</code><button type="button" data-copy>Copy</button></div>
      <a href="../07-playbook/#install-hosts">Read the full setup guide →</a>`;
  };
  tabs.forEach((tab,index)=>{
    tab.addEventListener('click',()=>selectHost(index));
    tab.addEventListener('keydown',event=>{
      const next = {ArrowLeft:(index+tabs.length-1)%tabs.length,ArrowRight:(index+1)%tabs.length,Home:0,End:tabs.length-1}[event.key];
      if (next===undefined) return;
      event.preventDefault();
      selectHost(next);
      tabs[next].focus();
    });
  });
  selectHost(0);
}

const players = document.querySelector('#revision-player');
if (players) {
  const revisions = [
    ['First draft','art-before.webp','The first draft used a split introduction and placed the class list further down.'],
    ['After review','art.webp','The revised design moves the age filters and class list closer to the opening.'],
  ];
  players.innerHTML = revisions.map(([title,image,description],index)=>`<article class="revision-card">
    <h3>${title}</h3>
    <div class="revision-viewport" tabindex="0" role="region" aria-label="${title} screenshot" id="revision-${index}">
      <div class="revision-capture"><img src="../shared/assets/${image}" alt="Little Dots — ${title.toLowerCase()}" loading="lazy"></div>
    </div>
    <div class="revision-info"><button type="button" class="chip" aria-controls="revision-${index}">Play ${title.toLowerCase()}</button><p>${description}</p></div>
  </article>`).join('');
  let pauseCurrent;
  for (const [index,card] of [...players.children].entries()) {
    const title = revisions[index][0].toLowerCase();
    const frame = card.querySelector('.revision-viewport');
    const button = card.querySelector('button');
    let frameRequest = 0;
    const maxScroll = () => frame.scrollHeight-frame.clientHeight;
    const pause = () => {
      cancelAnimationFrame(frameRequest);
      frameRequest = 0;
      button.textContent = 'Play '+title;
    };
    const finish = () => {
      pause();
      button.textContent = 'Replay '+title;
    };
    const play = async () => {
      if (frameRequest) {
        pause();
        return;
      }
      pauseCurrent?.();
      pauseCurrent = pause;
      await frame.querySelector('img').decode().catch(()=>{});
      if (pauseCurrent!==pause || frameRequest) return;
      const atEnd = frame.scrollTop>=maxScroll()-1;
      if (reducedMotion.matches) {
        frame.scrollTop = atEnd?0:maxScroll();
        button.textContent = atEnd?'Show end of '+title:'Show start of '+title;
        return;
      }
      if (atEnd) frame.scrollTop = 0;
      const origin = frame.scrollTop;
      const end = maxScroll();
      const duration = Math.max(700,4500*(end-origin)/Math.max(1,end));
      const start = performance.now();
      const tick = now => {
        const progress = Math.min(1,(now-start)/duration);
        frame.scrollTop = origin+(end-origin)*progress;
        if (progress===1) finish();
        else frameRequest = requestAnimationFrame(tick);
      };
      button.textContent = 'Pause '+title;
      frameRequest = requestAnimationFrame(tick);
    };
    button.addEventListener('click',play);
    frame.addEventListener('wheel',pause,{passive:true});
    frame.addEventListener('touchstart',pause,{passive:true});
    frame.addEventListener('keydown',pause);
  }
  reducedMotion.addEventListener('change',()=>pauseCurrent?.());
}

const session = document.querySelector('#session-replay');
if (session) {
  const steps = [
    ['Read the brief','Find a weekend art class by age and try the interest form.'],
    ['Review the initial design','The first draft resembled the retreat project and left class discovery below the main introduction.'],
    ['Revise the visual direction','Lift the age filters and class list, use stronger sans-serif type, and distinguish the project with lavender and cobalt.'],
    ['Retest the real flow','Check age filtering, form errors, keyboard submission, and mobile layout in the prototype.'],
  ];
  session.innerHTML = `<div class="session-card"><div class="session-top"><strong>Little Dots review</strong><button type="button" class="chip">Play review</button></div>
    <ol>${steps.map(([title,detail])=>`<li><b>${title}</b><p>${detail}</p></li>`).join('')}</ol>
    <p class="session-status" role="status">4 steps from the project report</p></div>`;
  const button = session.querySelector('button');
  const rows = [...session.querySelectorAll('li')];
  const status = session.querySelector('.session-status');
  let index = -1;
  let timer = 0;
  const advance = () => {
    index++;
    rows.forEach((row,i)=>{
      if (i===index) row.setAttribute('aria-current','step');
      else row.removeAttribute('aria-current');
    });
    if (index<steps.length) {
      status.textContent = (index+1)+' of '+steps.length+' · '+steps[index][0];
      timer = setTimeout(advance,1300);
    } else {
      timer = 0;
      status.textContent = 'Review complete';
      button.textContent = 'Replay review';
    }
  };
  button.addEventListener('click',()=>{
    if (timer) {
      clearTimeout(timer);
      timer = 0;
      button.textContent = 'Resume review';
      return;
    }
    if (reducedMotion.matches) {
      index = Math.min(index+1,steps.length);
      if (index>=steps.length) index = -1;
      if (index<0) {
        rows.forEach(row=>row.removeAttribute('aria-current'));
        status.textContent = 'Review complete';
        button.textContent = 'Replay review';
      } else {
        rows.forEach((row,i)=>i===index?row.setAttribute('aria-current','step'):row.removeAttribute('aria-current'));
        status.textContent = (index+1)+' of '+steps.length+' · '+steps[index][0];
        button.textContent = 'Next step';
      }
      return;
    }
    if (index>=steps.length) index = -1;
    button.textContent = 'Pause review';
    advance();
  });
}
