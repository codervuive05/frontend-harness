// Original scroll-to-scene mapping. No copied upstream progress helper.
const scroller=document.querySelector('.cards');
const cards=[...scroller.children];
const products=cards.filter(c=>c.classList.contains('product'));
const models=products.map(c=>c.querySelector('model-viewer'));
const reducedQuery=matchMedia('(prefers-reduced-motion: reduce)');
const motionButton=document.querySelector('#motion');
let reduced=reducedQuery.matches,queued=false,current=-1,disposed=false;
let preloadTimer;
const headings=products.map(card=>card.querySelector('h2'));
const footers=products.map(card=>card.querySelector('footer'));
const lastProgress=products.map(()=>null);
const lastReduced=products.map(()=>null);
function preloadNext(){
  clearTimeout(preloadTimer);
  preloadTimer=setTimeout(()=>{
    if(disposed||document.hidden)return;
    const active=models[Math.max(0,current-1)];
    const next=models[Math.max(0,current)];
    if(active?.loaded&&next)next.loading='eager';
  },500);
}
const clamp=(v,min=0,max=1)=>Math.min(max,Math.max(min,v));
function update(){
  queued=false;if(disposed)return;
  const width=cards[0].getBoundingClientRect().width;
  const offset=scroller.scrollLeft;
  const index=Math.round(offset/width);
  products.forEach((card,i)=>{
    const progress=clamp((offset-i*width)/(2*width));
    const model=models[i];
    const angle=reduced?-225:-450*progress;
    const orientation=`0deg 0deg ${angle}deg`;
    // Let the renderer establish its source-matching camera/target from the
    // unrotated model first. Pre-load rotation changes auto-framing.
    const visible=Math.abs(offset-(i+1)*width)<width;
    if(model.loaded&&(visible||reduced)&&model.orientation!==orientation)model.orientation=orientation;
    const footer=footers[i];
    const opacity=reduced?1:clamp(1-Math.abs(progress-.5)*10);
    footer.inert=index!==i+1||(opacity<.99&&card.dataset.state!=='error');
    if(lastProgress[i]===progress&&lastReduced[i]===reduced)return;
    lastProgress[i]=progress;
    lastReduced[i]=reduced;
    card.dataset.progress=String(progress);
    const revealLeft=clamp((.5-progress)*4)*100;
    const revealRight=clamp((progress-.5)*4)*100;
    headings[i].style.clipPath=reduced?'none':`inset(0% ${revealRight}% 0% ${revealLeft}%)`;
    footer.style.opacity=String(opacity);
  });
  document.querySelector('#previous').disabled=index<=0;
  document.querySelector('#next').disabled=index>=cards.length-1;
  if(index!==current){current=index;document.querySelector('#announcement').textContent=`Card ${index+1} of ${cards.length}: ${cards[index]?.querySelector('h1,h2')?.textContent||'End of gallery'}`;}
}
function schedule(){if(!queued&&!disposed){queued=true;requestAnimationFrame(update);}}
function setReduced(value){reduced=value;motionButton.setAttribute('aria-pressed',String(value));schedule();}
function go(index){const width=cards[0].getBoundingClientRect().width;scroller.scrollTo({left:clamp(index,0,cards.length-1)*width,behavior:reduced?'instant':'smooth'});}
scroller.addEventListener('scroll',()=>{schedule();preloadNext();},{passive:true});
const resize=new ResizeObserver(schedule);resize.observe(scroller);
document.querySelector('#previous').addEventListener('click',()=>go(current-1));
document.querySelector('#next').addEventListener('click',()=>go(current+1));
scroller.addEventListener('keydown',e=>{
  if(e.target!==scroller)return;
  const actions={ArrowRight:current+1,ArrowLeft:current-1,Home:0,End:cards.length-1};
  if(e.key in actions){e.preventDefault();go(actions[e.key]);}
});
motionButton.addEventListener('click',()=>setReduced(!reduced));
reducedQuery.addEventListener('change',e=>setReduced(e.matches));
const dialog=document.querySelector('dialog');
document.querySelector('#about').addEventListener('click',()=>dialog.showModal());
dialog.addEventListener('close',()=>document.querySelector('#about').focus());
function failed(card,reason){card.dataset.state='error';card.querySelector('.fallback').textContent=`3D view unavailable (${reason}). The shoe name and credits remain available. Use the gallery controls to continue.`;schedule();}
models.forEach((model,i)=>{
  model.addEventListener('load',()=>{products[i].dataset.state='ready';schedule();preloadNext();});
  model.addEventListener('error',event=>failed(products[i],
    event.detail?.type==='webglcontextlost'?'graphics context lost':'model or graphics error'));
});
setReduced(reduced);
let supported=false;
try{const c=document.createElement('canvas'),gl=c.getContext('webgl2');supported=!!gl;gl?.getExtension('WEBGL_lose_context')?.loseContext();}catch{}
if(!supported){products.forEach(c=>failed(c,'WebGL unavailable'));}
else{
  try{await import('/assets/model-viewer.min.js');await customElements.whenDefined('model-viewer');models[0].loading='eager';schedule();}
  catch{products.forEach(c=>failed(c,'renderer unavailable'));}
}
window.addEventListener('pagehide',()=>{disposed=true;clearTimeout(preloadTimer);resize.disconnect();});
window.addEventListener('pageshow',()=>{disposed=false;resize.observe(scroller);schedule();});
