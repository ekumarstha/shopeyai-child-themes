/* Category archive: hide big banner image, show name + little description. */
(function(){
'use strict';
function init(){
 if(!document.body.classList.contains('tax-product_cat')&&!/product-category/.test(location.pathname))return;
 var main=document.querySelector('main'); if(!main)return;
 main.querySelectorAll('a[href="#"]').forEach(function(a){if(!a.querySelector('img'))return;var el=a;while(el.parentElement&&el.parentElement!==main)el=el.parentElement;el.style.display='none';});
 if(main.querySelector('.bo-category-head'))return;
 var name=(document.title||'').split('|')[0].trim()||'Category';
 var head=document.createElement('div');head.className='bo-category-head';
 var h=document.createElement('h1');h.textContent=name;head.appendChild(h);
 var p=document.createElement('p');p.textContent='Books and eBooks in this category.';head.appendChild(p);
 main.insertBefore(head,main.firstChild);
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();
