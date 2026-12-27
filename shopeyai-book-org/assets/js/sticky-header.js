(function(){'use strict';function init(){
 var actions=document.querySelector('.saas-header-actions');if(!actions)return;
 var btn=document.createElement('button');btn.type='button';btn.className='bo-sticky-burger';btn.setAttribute('aria-label','Menu');btn.textContent='☰';
 btn.style.cssText='background:#8E2A3C;color:#fff;border:2px solid #C9A227;border-radius:999px;padding:10px 18px;font-weight:800;cursor:pointer';
 actions.appendChild(btn);
 if(!actions.querySelector('.bo-profile-icon')){
  var prof=document.createElement('a');prof.className='bo-profile-icon';prof.href='/my-account/';prof.setAttribute('aria-label','Account');prof.textContent='👤';
  prof.style.cssText='order:3;display:inline-flex;align-items:center;justify-content:center;width:44px;height:44px;min-width:44px;border-radius:50%;background:#8E2A3C;color:#fff;text-decoration:none;font-size:20px;line-height:1';
  var pmenu=document.createElement('div');pmenu.className='bo-profile-menu';pmenu.style.cssText='display:none;position:fixed;top:190px;right:12px;z-index:1004;background:#fff;border-radius:14px;box-shadow:0 16px 40px rgba(110,31,46,.22);padding:8px;width:230px';
  [['Dashboard','/my-account/'],['Orders','/my-account/orders/'],['Downloads','/my-account/downloads/'],['Addresses','/my-account/edit-address/'],['Account details','/my-account/edit-account/'],['Logout','/my-account/customer-logout/']].forEach(function(x){var a=document.createElement('a');a.href=x[1];a.textContent=x[0];a.style.cssText='display:block;padding:11px 14px;color:#6E1F2E;text-decoration:none;border-bottom:1px solid #F0E2E5;font-weight:600';pmenu.appendChild(a);});
  document.body.appendChild(pmenu);
  prof.addEventListener('click',function(e){e.preventDefault();var r=prof.getBoundingClientRect();pmenu.style.top=(r.bottom+8)+'px';pmenu.style.display=pmenu.style.display==='none'?'block':'none';});
  document.addEventListener('click',function(e){if(!pmenu.contains(e.target)&&e.target!==prof)pmenu.style.display='none';});
  var cart=actions.querySelector('[class*="cart"]');if(cart)actions.insertBefore(prof,cart);else actions.insertBefore(prof,btn);
 }
 var panel=document.createElement('div');panel.className='bo-sticky-menu-panel';
 panel.style.cssText='display:none;position:fixed;top:104px;left:12px;right:12px;z-index:1003;background:#6E1F2E;padding:8px;border-radius:16px;box-shadow:0 16px 40px rgba(0,0,0,.25);max-height:70vh;overflow:auto';
 var close=document.createElement('button');close.type='button';close.setAttribute('aria-label','Close menu');close.textContent='×';
 close.style.cssText='position:absolute;top:8px;right:8px;width:40px;height:40px;border-radius:50%;background:#fff;color:#6E1F2E;border:0;font-size:26px;line-height:1;cursor:pointer;z-index:2';
 panel.appendChild(close);
 var seen={};
 document.querySelectorAll('.bo-menu-bar a,.saas-header-menu a').forEach(function(a){
  var t=(a.textContent||'').trim();if(!t||seen[t])return;seen[t]=1;
  var l=document.createElement('a');l.href=a.href;l.textContent=t;
  l.style.cssText='display:block;color:#fff;-webkit-text-fill-color:#fff;font-weight:700;padding:12px 14px;border-bottom:1px solid rgba(255,255,255,.15);text-decoration:none';
  panel.appendChild(l);
 });
 document.body.appendChild(panel);
 function setMenu(open){panel.style.display=open?'block':'none';btn.textContent=open?'×':'☰';btn.setAttribute('aria-label',open?'Close menu':'Menu');document.body.classList.toggle('bo-menu-open',open);}
 btn.addEventListener('click',function(){setMenu(panel.style.display==='none');});
 close.addEventListener('click',function(){setMenu(false);});
 function onScroll(){var s=window.scrollY>180;document.body.classList.toggle('bo-sticky',s);btn.style.display=s?'inline-flex':'none';if(!s){panel.style.display='none';btn.textContent='☰';document.body.classList.remove('bo-menu-open');}}
 window.addEventListener('scroll',onScroll,{passive:true});onScroll();
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();})();
