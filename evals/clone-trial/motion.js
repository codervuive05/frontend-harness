// Original interaction code. Match observed single-open accordion behavior.
const root=document.querySelector('.accordion');
const requestedWidth=Number(new URLSearchParams(location.search).get('width'));
if(requestedWidth>0&&requestedWidth<=2000)root.style.setProperty('--comparison-width',`${requestedWidth}px`);
const buttons=[...root.querySelectorAll('button')];
const reduced=matchMedia('(prefers-reduced-motion: reduce)');
function change(button,open){
  const panel=document.getElementById(button.getAttribute('aria-controls'));
  button.setAttribute('aria-expanded',String(open));
  if(reduced.matches){panel.hidden=!open;panel.style.height='';return;}
  const start=panel.hidden?0:panel.getBoundingClientRect().height;
  panel.hidden=false;
  panel.style.height=`${start}px`;
  void panel.offsetHeight;
  panel.dataset.moving='true';
  panel.style.height=`${open?panel.scrollHeight:0}px`;
  let timer;
  function finish(event){
    if(event&&event.target!==panel)return;
    clearTimeout(timer);
    panel.removeEventListener('transitionend',finish);
    panel.hidden=!open;
    panel.style.height='';
    delete panel.dataset.moving;
  }
  panel.addEventListener('transitionend',finish);
  timer=setTimeout(finish,450);
}
buttons.forEach(button=>button.addEventListener('click',()=>{
  const panel=document.getElementById(button.getAttribute('aria-controls'));
  if(panel.dataset.moving)return;
  const open=button.getAttribute('aria-expanded')!=='true';
  if(open)buttons.forEach(other=>{if(other!==button&&other.getAttribute('aria-expanded')==='true')change(other,false);});
  change(button,open);
}));
