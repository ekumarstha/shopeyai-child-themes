/* Homepage/grid Add to cart feedback: toast + cart badge update. */
(function(){
'use strict';
function badge(n){document.querySelectorAll('[class*="cart"] [class*="count"],[class*="cart-count"],.cart-contents-count').forEach(function(e){e.textContent=n;e.style.display=n?'':'none';});}
function toast(msg){var t=document.createElement('div');t.className='bo-cart-toast';t.textContent=msg;document.body.appendChild(t);requestAnimationFrame(function(){t.classList.add('is-show');});setTimeout(function(){t.classList.remove('is-show');setTimeout(function(){t.remove();},300);},2600);}
document.addEventListener('click',function(ev){
 var a=ev.target.closest('a[href*="add-to-cart="],a.add_to_cart_button,button.add_to_cart_button,[data-product_id].button,.saas-product-card a.button,.saas-product-card button');
 if(!a||a.closest('.single-product'))return;
 var m=(a.href||'').match(/add-to-cart=(\d+)/)||(a.dataset&&a.dataset.product_id?[null,a.dataset.product_id]:null);
 if(!m)return;
 ev.preventDefault(); if(a.dataset.boBusy)return; a.dataset.boBusy='1';
 var old=a.textContent; a.textContent='Adding…';
 fetch('/?add-to-cart='+m[1],{credentials:'same-origin',headers:{'X-Requested-With':'XMLHttpRequest'}})
 .then(function(r){return r.text();})
 .then(function(html){a.textContent='Added ✓';toast('Added to cart');
   var d=new DOMParser().parseFromString(html,'text/html');
   var c=d.querySelector('[class*="cart"] [class*="count"],[class*="cart-count"]');
   if(c)badge(c.textContent.trim());
   document.body.dispatchEvent(new CustomEvent('added_to_cart',{bubbles:true}));
   setTimeout(function(){a.textContent=old;delete a.dataset.boBusy;},1800);})
 .catch(function(){a.textContent=old;delete a.dataset.boBusy;window.location=a.href;});
},true);
})();
