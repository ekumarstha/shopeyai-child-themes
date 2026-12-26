/* Book Store Org hero slider enhancer: gallery/cover sliders rotate with dots/arrows. */
(function () {
  'use strict';
  function slidesOf(root) {
    var s = root.querySelectorAll(':scope > .wp-block-image, :scope > figure, :scope > .wp-block-cover, :scope > .bo-slide');
    if (s.length < 2) s = root.querySelectorAll('.wp-block-image, .wp-block-cover');
    return Array.prototype.slice.call(s);
  }
  function init(root) {
    if (root.dataset.boSlider) return;
    var slides = slidesOf(root);
    if (slides.length < 2) return;
    root.dataset.boSlider = '1';
    root.classList.add('bo-hero-slider');
    slides.forEach(function (el, i) {
      el.classList.add('bo-hero-slide');
      if (i === 0) el.classList.add('is-active');
    });
    var idx = 0, timer = null;
    var nav = document.createElement('div');
    nav.className = 'bo-hero-nav';
    var prev = document.createElement('button');
    prev.type = 'button'; prev.className = 'bo-hero-arrow'; prev.setAttribute('aria-label', 'Previous slide'); prev.textContent = '‹';
    var next = document.createElement('button');
    next.type = 'button'; next.className = 'bo-hero-arrow'; next.setAttribute('aria-label', 'Next slide'); next.textContent = '›';
    var dots = document.createElement('div');
    dots.className = 'bo-hero-dots';
    var dotBtns = slides.map(function (_, i) {
      var d = document.createElement('button');
      d.type = 'button'; d.className = 'bo-hero-dot' + (i === 0 ? ' is-active' : '');
      d.setAttribute('aria-label', 'Go to slide ' + (i + 1));
      d.addEventListener('click', function () { go(i); restart(); });
      dots.appendChild(d);
      return d;
    });
    function go(i) {
      idx = (i + slides.length) % slides.length;
      slides.forEach(function (el, j) { el.classList.toggle('is-active', j === idx); });
      dotBtns.forEach(function (d, j) { d.classList.toggle('is-active', j === idx); });
    }
    function restart() {
      if (timer) clearInterval(timer);
      if (!window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
        timer = setInterval(function () { go(idx + 1); }, 5000);
      }
    }
    prev.addEventListener('click', function () { go(idx - 1); restart(); });
    next.addEventListener('click', function () { go(idx + 1); restart(); });
    root.addEventListener('mouseenter', function () { if (timer) clearInterval(timer); });
    root.addEventListener('mouseleave', restart);
    root.addEventListener('touchstart', function () { if (timer) clearInterval(timer); }, { passive: true });
    nav.appendChild(prev); nav.appendChild(dots); nav.appendChild(next);
    root.appendChild(nav);
    restart();
  }
  function scan() {
    document.querySelectorAll(
      '.bo-hero-slider, .wp-block-gallery.is-style-slider, .wp-block-gallery.bo-slider, [class*="hero-slider"], [class*="banner-slider"], .wp-block-cover.has-slides'
    ).forEach(init);
    // Fallback: first homepage gallery with 2+ images near top.
    var g = document.querySelector('main .wp-block-gallery');
    if (g && g.querySelectorAll('.wp-block-image').length >= 2 && g.getBoundingClientRect().top < 1200) init(g);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', scan);
  else scan();
})();

/* 1.0.14 Latest-products hero: replace split text+banner hero with
   product-cover slides (cover + title + price + button, linked).
   Banner images remain fallback slides. No duplicate text panel. */
(function () {
  'use strict';
  function txt(el) { return el ? (el.textContent || '').replace(/\s+/g, ' ').trim() : ''; }
  function heroRoot() {
    var cands = document.querySelectorAll('main [class*="hero"], main .bo-hero, main [class*="layout-44"], main [class*="carousel"]');
    for (var i = 0; i < cands.length; i++) {
      if (cands[i].querySelector('img') && cands[i].getBoundingClientRect().top < 1400) return cands[i];
    }
    // Fallback: first main group/section with h1 + image near top.
    var secs = document.querySelectorAll('main > *, main section, main .wp-block-group');
    for (var j = 0; j < secs.length; j++) {
      if (secs[j].querySelector('h1') && secs[j].querySelector('img') && secs[j].getBoundingClientRect().top < 900) return secs[j];
    }
    return null;
  }
  function products() {
    var cards = document.querySelectorAll('main .saas-product-card, main .wc-block-product, main li.product');
    var out = [], seen = {};
    Array.prototype.forEach.call(cards, function (card) {
      if (out.length >= 8) return;
      var img = card.querySelector('img');
      var titleEl = card.querySelector('.saas-product-card__title a, .wc-block-components-product-title a, .woocommerce-loop-product__title, h2 a, h3 a, a[href*="/product/"]');
      var title = txt(titleEl);
      var link = titleEl && titleEl.href ? titleEl.href : (card.querySelector('a[href*="/product/"]') || {}).href;
      if (!img || !title || !link || seen[link]) return;
      seen[link] = 1;
      var price = txt(card.querySelector('.saas-product-card__price, .wc-block-components-product-price, .price'));
      var btn = card.querySelector('a.add_to_cart_button, a.button, .wp-block-button__link, a[href*="add-to-cart"]');
      out.push({ img: img.currentSrc || img.src, alt: img.alt || title, title: title, link: link, price: price,
        btnHref: btn && btn.href ? btn.href : link, btnText: txt(btn) || 'View book' });
    });
    return out;
  }
  function build(root, slidesData, isProduct) {
    if (root.dataset.boProductHero) return;
    root.dataset.boProductHero = '1';
    root.classList.add('bo-product-hero');
    var wrap = document.createElement('div');
    wrap.className = 'bo-ph-slider';
    slidesData.forEach(function (d, i) {
      var s = document.createElement('div');
      s.className = 'bo-ph-slide' + (i === 0 ? ' is-active' : '');
      var a = document.createElement('a');
      a.className = 'bo-ph-media'; a.href = d.link || '#';
      var im = document.createElement('img');
      im.src = d.img; im.alt = d.alt || ''; im.loading = i === 0 ? 'eager' : 'lazy';
      a.appendChild(im); s.appendChild(a);
      if (isProduct) {
        var body = document.createElement('div'); body.className = 'bo-ph-body';
        var h = document.createElement('h2'); h.className = 'bo-ph-title';
        var ha = document.createElement('a'); ha.href = d.link; ha.textContent = d.title; h.appendChild(ha);
        body.appendChild(h);
        if (d.price) { var p = document.createElement('p'); p.className = 'bo-ph-price'; p.textContent = d.price; body.appendChild(p); }
        var b = document.createElement('a'); b.className = 'bo-ph-btn'; b.href = d.btnHref;
        b.textContent = /view/i.test(d.btnText) ? 'Add to cart' : d.btnText;
        if (/add-to-cart/.test(d.btnHref)) b.className += ' add_to_cart_button ajax_add_to_cart';
        body.appendChild(b); s.appendChild(body);
      }
      wrap.appendChild(s);
    });
    if (slidesData.length > 1) {
      var nav = document.createElement('div'); nav.className = 'bo-hero-nav bo-ph-nav';
      var prev = document.createElement('button'); prev.type = 'button'; prev.className = 'bo-hero-arrow'; prev.setAttribute('aria-label', 'Previous slide'); prev.textContent = '‹';
      var next = document.createElement('button'); next.type = 'button'; next.className = 'bo-hero-arrow'; next.setAttribute('aria-label', 'Next slide'); next.textContent = '›';
      var dots = document.createElement('div'); dots.className = 'bo-hero-dots';
      var idx = 0, timer = null, slides = wrap.querySelectorAll('.bo-ph-slide');
      var dotBtns = slidesData.map(function (_, i) {
        var d = document.createElement('button'); d.type = 'button';
        d.className = 'bo-hero-dot' + (i === 0 ? ' is-active' : '');
        d.setAttribute('aria-label', 'Go to slide ' + (i + 1));
        d.addEventListener('click', function () { go(i); restart(); });
        dots.appendChild(d); return d;
      });
      function go(i) { idx = (i + slides.length) % slides.length;
        Array.prototype.forEach.call(slides, function (el, j) { el.classList.toggle('is-active', j === idx); });
        dotBtns.forEach(function (d, j) { d.classList.toggle('is-active', j === idx); }); }
      function restart() { if (timer) clearInterval(timer);
        if (!window.matchMedia('(prefers-reduced-motion: reduce)').matches)
          timer = setInterval(function () { go(idx + 1); }, 5000); }
      prev.addEventListener('click', function () { go(idx - 1); restart(); });
      next.addEventListener('click', function () { go(idx + 1); restart(); });
      wrap.addEventListener('mouseenter', function () { if (timer) clearInterval(timer); });
      wrap.addEventListener('mouseleave', restart);
      wrap.addEventListener('touchstart', function () { if (timer) clearInterval(timer); }, { passive: true });
      nav.appendChild(prev); nav.appendChild(dots); nav.appendChild(next);
      wrap.appendChild(nav); restart();
    }
    // Hide original split text panel + banner, show slider only.
    Array.prototype.forEach.call(root.children, function (c) { c.classList.add('bo-ph-hidden'); });
    root.appendChild(wrap);
  }
  function init() {
    if (!document.body.classList.contains('home') && !document.querySelector('main .saas-product-card, main li.product')) return;
    var root = heroRoot();
    if (!root) return;
    var prods = products();
    if (prods.length) { build(root, prods, true); return; }
    // Fallback: banner images full-width only.
    var imgs = [], seen = {};
    Array.prototype.forEach.call(root.querySelectorAll('img'), function (im) {
      var src = im.currentSrc || im.src;
      if (src && !seen[src]) { seen[src] = 1; imgs.push({ img: src, alt: im.alt || '', link: (im.closest('a') || {}).href || '#' }); }
    });
    if (imgs.length) build(root, imgs, false);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
