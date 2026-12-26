(function(){'use strict';function init(){
 var actions=document.querySelector('.saas-header-actions');if(!actions)return;
 var btn=document.createElement('button');btn.type='button';btn.className='bo-sticky-burger';btn.setAttribute('aria-label','Menu');btn.textContent='☰';
 btn.style.cssText='background:#8E2A3C;color:#fff;border:2px solid #C9A227;border-radius:999px;padding:10px 18px;font-weight:800;cursor:pointer';
 var prof=document.createElement('a');prof.href='/my-account/';prof.textContent='👤';prof.setAttribute('aria-label','My account');prof.style.cssText='font-size:22px;color:#6E1F2E;text-decoration:none;margin:0 6px';actions.appendChild(prof);actions.appendChild(btn);
 var panel=document.createElement('div');panel.className='bo-sticky-menu-panel';
 panel.style.cssText='display:none;position:fixed;top:190px;left:0;right:0;z-index:1003;background:#6E1F2E;padding:18px;text-align:center;box-shadow:0 16px 40px rgba(0,0,0,.25)';
 var nav=document.querySelector('.bo-menu-bar,.saas-header-menu,header nav,.saas-site-header nav');
 if(nav){var clone=nav.cloneNode(true);clone.querySelectorAll('a').forEach(function(a){a.style.cssText='color:#fff!important;-webkit-text-fill-color:#fff!important;font-weight:700;padding:10px 14px;display:inline-block;white-space:nowrap'});clone.style.display='block';clone.style.visibility='visible';panel.appendChild(clone);}
 document.body.appendChild(panel);
 btn.addEventListener('click',function(){panel.style.display=panel.style.display==='none'?'block':'none';document.body.classList.toggle('bo-menu-open');});
 function onScroll(){var s=window.scrollY>180;document.body.classList.toggle('bo-sticky',s);btn.style.display=s?'inline-flex':'none';if(!s)panel.style.display='none';}
 window.addEventListener('scroll',onScroll,{passive:true});onScroll();
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();})();
