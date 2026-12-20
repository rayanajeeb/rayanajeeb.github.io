/* Enhancement only: all content remains accessible without JavaScript. */
document.documentElement.classList.add('js');
document.addEventListener('DOMContentLoaded',()=>{
  const toggle=document.querySelector('[data-menu-toggle]');
  const links=document.querySelector('#primary-links');
  if(!toggle||!links)return;
  const close=()=>{toggle.setAttribute('aria-expanded','false');links.dataset.open='false';};
  toggle.addEventListener('click',()=>{
    const expanded=toggle.getAttribute('aria-expanded')==='true';
    toggle.setAttribute('aria-expanded',String(!expanded));
    links.dataset.open=String(!expanded);
  });
  document.addEventListener('keydown',e=>{if(e.key==='Escape'){close();toggle.focus();}});
  links.addEventListener('click',e=>{if(e.target.closest('a'))close();});
  const mq=window.matchMedia('(min-width: 761px)');
  const reset=()=>{if(mq.matches)close();};
  if(mq.addEventListener)mq.addEventListener('change',reset);
});
