/* CamBiologics — shared behaviour for every page. */
(function () {
  'use strict';
  var d = document;

  /* Navigation ----------------------------------------------------------- */
  var burger = d.querySelector('.menu-btn');
  var nav = d.getElementById('nav');
  var header = d.querySelector('.site-header');

  function solid() {
    if (!header) return;
    header.classList.toggle('solid', window.scrollY > 40 || (nav && nav.classList.contains('open')));
  }

  if (burger && nav) {
    burger.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      burger.setAttribute('aria-expanded', open);
      solid();
    });
  }

  d.querySelectorAll('.sub-toggle').forEach(function (t) {
    t.addEventListener('click', function () {
      var open = t.parentNode.classList.toggle('open');
      t.setAttribute('aria-expanded', open);
    });
  });

  window.addEventListener('scroll', solid, { passive: true });
  solid();

  d.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    d.querySelectorAll('.nav .open').forEach(function (x) { x.classList.remove('open'); });
    d.querySelectorAll('.sub-toggle[aria-expanded="true"]').forEach(function (x) { x.setAttribute('aria-expanded', 'false'); });
    if (nav) nav.classList.remove('open');
    if (burger) burger.setAttribute('aria-expanded', 'false');
  });

  /* Hero video: hold still for anyone who asked for less motion ----------- */
  var reduced = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var video = d.querySelector('.hero-video');
  if (video && reduced) { video.removeAttribute('autoplay'); video.pause(); }

  /* Reveal on scroll ----------------------------------------------------- */
  var targets = d.querySelectorAll('.reveal, .diagram');
  if (!('IntersectionObserver' in window) || reduced) {
    targets.forEach(function (el) { el.classList.add('in'); });
  } else {
    /* Give each drawn path its own length so the stroke animates cleanly. */
    d.querySelectorAll('.diagram .draw').forEach(function (p) {
      try { p.style.setProperty('--len', Math.ceil(p.getTotalLength()) + 'px'); } catch (e) { /* not a path */ }
    });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        entry.target.classList.add('in');
        io.unobserve(entry.target);
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    targets.forEach(function (el) { io.observe(el); });
    /* Anything already on screen at load should not wait for a scroll. */
    window.setTimeout(function () {
      targets.forEach(function (el) {
        if (el.getBoundingClientRect().top < window.innerHeight) el.classList.add('in');
      });
    }, 60);
  }

  /* In-page jump bar: mark the section being read ------------------------ */
  var jump = d.querySelector('.jump');
  if (jump && 'IntersectionObserver' in window) {
    var links = {};
    var watched = [];
    jump.querySelectorAll('a[href^="#"]').forEach(function (a) {
      var el = d.getElementById(a.getAttribute('href').slice(1));
      if (!el) return;
      links[el.id] = a;
      watched.push(el);
    });
    var spy = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        Object.keys(links).forEach(function (id) { links[id].classList.toggle('here', id === entry.target.id); });
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    watched.forEach(function (el) { spy.observe(el); });
  }
})();
