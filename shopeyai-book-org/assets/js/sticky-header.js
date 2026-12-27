(function(){'use strict';function init(){
 var actions=document.querySelector('.saas-header-actions');if(!actions)return;
 var btn=document.createElement('button');btn.type='button';btn.className='bo-sticky-burger';btn.setAttribute('aria-label','Menu');btn.textContent='☰';
 btn.style.cssText='background:#8E2A3C;color:#fff;border:2px solid #C9A227;border-radius:999px;padding:10px 18px;font-weight:800;cursor:pointer';
 actions.appendChild(btn);
 var panel=document.createElement('div');panel.className='bo-sticky-menu-panel';
 panel.style.cssText='display:none;position:fixed;top:104px;left:12px;right:12px;z-index:1003;background:#6E1F2E;padding:8px;border-radius:16px;box-shadow:0 16px 40px rgba(0,0,0,.25);max-height:70vh;overflow:auto';
 var seen={};
 document.querySelectorAll('.bo-menu-bar a,.saas-header-menu a').forEach(function(a){
  var t=(a.textContent||'').trim();if(!t||seen[t])return;seen[t]=1;
  var l=document.createElement('a');l.href=a.href;l.textContent=t;
  l.style.cssText='display:block;color:#fff;-webkit-text-fill-color:#fff;font-weight:700;padding:12px 14px;border-bottom:1px solid rgba(255,255,255,.15);text-decoration:none';
  panel.appendChild(l);
 });
 document.body.appendChild(panel);
 btn.addEventListener('click',function(){panel.style.display=panel.style.display==='none'?'block':'none';document.body.classList.toggle('bo-menu-open',panel.style.display==='block');});
 function onScroll(){var s=window.scrollY>180;document.body.classList.toggle('bo-sticky',s);btn.style.display=s?'inline-flex':'none';if(!s){panel.style.display='none';document.body.classList.remove('bo-menu-open');}}
 window.addEventListener('scroll',onScroll,{passive:true});onScroll();
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();})();
