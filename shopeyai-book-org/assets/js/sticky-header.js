/* Sticky: slim logo row + hamburger near search/profile on scroll. */
(function(){
'use strict';
function init(){
 var header=document.querySelector('header'); if(!header)return;
 var actions=document.querySelector('.saas-header-actions');
 var btn=document.createElement('button');
 btn.type='button';btn.className='bo-sticky-burger';btn.setAttribute('aria-label','Menu');btn.textContent='☰';
 if(actions)actions.appendChild(btn);
 btn.addEventListener('click',function(){document.body.classList.toggle('bo-menu-open');});
 function onScroll(){document.body.classList.toggle('bo-sticky',window.scrollY>180);
   if(window.scrollY<=180)document.body.classList.remove('bo-menu-open');}
 window.addEventListener('scroll',onScroll,{passive:true});onScroll();
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();
