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
