(function(){'use strict';function set(el,p,v){el.style.setProperty(p,v,'important');}
function fix(){
 document.querySelectorAll('.saas-testimonials__arrow').forEach(function(e){set(e,'flex','0 0 44px');set(e,'width','44px');set(e,'height','44px');set(e,'border-radius','50%');});
 document.querySelectorAll('.saas-testimonials__label').forEach(function(e){set(e,'display','inline-flex');set(e,'width','auto');set(e,'flex','0 0 auto');});
 document.querySelectorAll('.saas-testimonials__items').forEach(function(e){set(e,'display','grid');set(e,'grid-template-columns',window.innerWidth<640?'1fr':'repeat(auto-fit,minmax(260px,1fr))');set(e,'transform','none');set(e,'overflow','visible');});
 document.querySelectorAll('.saas-testimonial-card').forEach(function(e){set(e,'flex','none');set(e,'width','auto');set(e,'max-width','none');set(e,'padding','24px');set(e,'transform','none');});
 document.querySelectorAll('.saas-testimonial-card__avatar').forEach(function(e){set(e,'flex','0 0 56px');set(e,'width','56px');set(e,'height','56px');set(e,'border-radius','50%');});
 /* hero arrows */
 var hero=document.querySelector('.saas-hero,.bo-hero,[class*="hero-slider"],[class*="hero-carousel"]');
 if(hero&&!hero.querySelector('.bo-hero-arrow')){
  set(hero,'position','relative');
  ['‹','›'].forEach(function(t,i){var b=document.createElement('button');b.className='bo-hero-arrow';b.textContent=t;b.setAttribute('aria-label',i?'Next slide':'Previous slide');
   b.style.cssText='position:absolute;top:50%;'+(i?'right:16px':'left:16px')+';transform:translateY(-50%);z-index:5;width:48px;height:48px;border-radius:50%;border:2px solid #C9A227;background:#8E2A3C;color:#fff;font-size:28px;cursor:pointer';
   b.onclick=function(){var dots=hero.querySelectorAll('[class*="dot"] button,[class*="dots"] button');if(dots.length){var cur=[].findIndex.call(dots,function(d){return d.classList.contains('is-active')||d.getAttribute('aria-current')});var n=(cur+(i?1:-1)+dots.length)%dots.length;dots[n].click();}};
   hero.appendChild(b);});
 }
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',fix);else fix();
window.addEventListener('resize',fix);setTimeout(fix,800);
})();
(function(){function fix2(){
 document.querySelectorAll('a,button').forEach(function(e){if(/donate/i.test(e.textContent)){e.style.setProperty('background','#C9A227','important');e.style.setProperty('color','#6E1F2E','important');e.style.setProperty('-webkit-text-fill-color','#6E1F2E','important');}});
 var hero=document.querySelector('main section,main .wp-block-cover,main .wp-block-group');
 if(hero&&!document.querySelector('.bo-hero-arrow2')){hero.style.position='relative';
  ['‹','›'].forEach(function(t,i){var b=document.createElement('button');b.className='bo-hero-arrow2';b.textContent=t;
   b.style.cssText='position:absolute;top:220px;'+(i?'right:16px':'left:16px')+';z-index:50;width:48px;height:48px;border-radius:50%;background:#8E2A3C;color:#fff;border:2px solid #C9A227;font-size:28px;cursor:pointer';
   b.onclick=function(){window.scrollBy({left:i?300:-300,behavior:'smooth'});};document.body.appendChild(b);});}
}
setTimeout(fix2,600);})();
(function(){function f(){
 document.querySelectorAll('.esm-testimonial-widget__card').forEach(function(c){
  c.style.setProperty('height','auto','important');c.style.setProperty('min-height','0','important');
  c.querySelectorAll('*').forEach(function(e){e.style.setProperty('flex-grow','0','important');e.style.setProperty('height','auto','important');});
  c.querySelectorAll('.esm-testimonial-widget__avatar').forEach(function(e){e.style.setProperty('width','56px','important');e.style.setProperty('height','56px','important');e.style.setProperty('border-radius','50%','important');});
 });
}
setTimeout(f,300);setTimeout(f,1200);})();
(function(){function f(){
 document.querySelectorAll('.esm-testimonial-widget__card,.esm-testimonial-widget__card *').forEach(function(e){
  e.style.setProperty('flex','0 0 auto','important');e.style.setProperty('height','auto','important');e.style.setProperty('min-height','0','important');});
 document.querySelectorAll('.esm-testimonial-widget__avatar').forEach(function(e){e.style.setProperty('width','56px','important');e.style.setProperty('height','56px','important');});
 document.querySelectorAll('.bo-hero-arrow2').forEach(function(e){e.style.setProperty('top','340px','important');e.style.setProperty('z-index','9999','important');});
}
setInterval(f,1000);f();})();
document.addEventListener('click',function(ev){
 var t=ev.target.closest('a,button');if(!t||!/add to cart/i.test(t.textContent))return;
 var d=document.createElement('div');d.textContent='✓ Added to cart';
 d.style.cssText='position:fixed;bottom:24px;right:24px;z-index:99999;background:#6E1F2E;color:#fff;padding:14px 20px;border-radius:12px;font-weight:700;box-shadow:0 12px 30px rgba(0,0,0,.25)';
 document.body.appendChild(d);setTimeout(function(){d.remove();},3000);
},true);
(function(){function f(){
 document.querySelectorAll('[class*="account-dropdown"],[class*="profile-dropdown"],[class*="account-menu"]').forEach(function(e){
  e.style.setProperty('position','fixed','important');e.style.setProperty('top','120px','important');
  e.style.setProperty('right','24px','important');e.style.setProperty('left','auto','important');
  e.style.setProperty('z-index','10005','important');});
}
setInterval(f,1000);f();})();
document.addEventListener('click',function(ev){
 var a=ev.target.closest('a[href*="my-account"]');if(!a)return;
 var p=document.querySelector('[class*="account-dropdown"],[class*="profile-dropdown"]');
 if(p){ev.preventDefault();p.style.setProperty('display',p.style.display==='block'?'none':'block','important');}
},true);
