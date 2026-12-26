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
