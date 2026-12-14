/* Copyright (C) 2026 Wachirawich Kripindakul. SPDX-License-Identifier: AGPL-3.0-or-later. See LICENSE. */
(() => {
  'use strict';
  const root = document.documentElement;
  const labels = [...document.querySelectorAll('[data-en]')].map(el => ({ el, th: el.textContent, en: el.dataset.en }));
  const attributes = [...document.querySelectorAll('[data-en-aria]')].map(el => ({ el, th: el.getAttribute('aria-label'), en: el.dataset.enAria }));
  const title = document.querySelector('title');
  const description = document.querySelector('meta[name="description"]');
  function setLanguage(next, persist = false) {
    const language = next === 'en' ? 'en' : 'th';
    const bookmark = root.lang !== language && rememberSection();
    root.lang = language;
    labels.forEach(item => { item.el.textContent = item[language]; });
    attributes.forEach(item => { item.el.setAttribute('aria-label', item[language]); });
    document.querySelectorAll('[data-document-language]').forEach(article => { article.hidden = article.dataset.documentLanguage !== language; });
    document.querySelectorAll('[data-language]').forEach(button => { button.setAttribute('aria-pressed', String(button.dataset.language === language)); });
    document.title = title.getAttribute(`data-title-${language}`);
    description.content = description.getAttribute(`data-description-${language}`);
    document.querySelector('meta[property="og:title"]').content = document.title;
    document.querySelector('meta[property="og:description"]').content = description.content;
    document.querySelector('meta[property="og:locale"]').content = language === 'en' ? 'en_US' : 'th_TH';
    document.querySelectorAll('a[href]').forEach(link => {
      if (link.hasAttribute('data-document-original') || link.hasAttribute('data-document-github')) {
        const source = (language === 'th' ? 'docs/th/' : '') + (link.dataset.documentOriginal || link.dataset.documentGithub);
        link.href = link.hasAttribute('data-document-github') ? `https://github.com/koomean/visionassistant/blob/main/${source}` : source;
        return;
      }
      const url = new URL(link.href, location.href);
      if (url.origin === location.origin && (url.pathname.endsWith('.html') || url.pathname.endsWith('/')) && link.getAttribute('href')[0] !== '#') {
        url.searchParams.set('lang', language);
        link.href = url.href;
      }
    });
    if (persist) {
      try { localStorage.setItem('lunav-language', language); } catch { /* URL links also carry the chosen language. */ }
      const url = new URL(location.href);
      url.searchParams.set('lang', language);
      try { history.replaceState(history.state, '', url); } catch { /* Navigation links retain the chosen language if history access is denied. */ }
    }
    if (bookmark) bookmark();
    window.dispatchEvent(new CustomEvent('lunav:languagechange', { detail: { language } }));
  }
  document.querySelectorAll('[data-language]').forEach(button => button.addEventListener('click', () => setLanguage(button.dataset.language, true)));
  const requested = new URLSearchParams(location.search).get('lang');
  setLanguage(root.lang, requested === 'th' || requested === 'en');

  // Preserve the reading position when Thai and English wrap differently.
  function rememberSection() {
    const sections = [...document.querySelectorAll('.reader-body > section')];
    if (!sections.length || !scrollY) return;
    const edge = document.querySelector('.site-header').getBoundingClientRect().bottom
      + document.querySelector('.reader-toggle').offsetHeight + 18;
    const current = sections.reverse().find(section => section.getBoundingClientRect().top <= edge + 1);
    if (!current) return;
    const rect = current.getBoundingClientRect();
    const progress = (edge - rect.top) / rect.height;
    return () => {
      const target = current.getBoundingClientRect();
      window.scrollBy({ top: target.top + target.height * progress - edge, behavior: 'instant' });
    };
  }

  // Search both translations so switching languages keeps the same results.
  function initializeResourceSearch(form) {
    const field = form.querySelector('input');
    const clear = form.querySelector('button');
    const output = form.querySelector('output');
    const empty = document.querySelector('.resource-empty');
    const groups = [...document.querySelectorAll('#directory section')];
    const rows = [...document.querySelectorAll('#directory a')].map(link => {
      const words = labels.filter(({ el }) => link.contains(el)).flatMap(({ th, en }) => [th, en]);
      return { link, text: [link.textContent, link.dataset.keywords, ...words].join(' ').toLowerCase() };
    });
    function filter() {
      const isThai = root.lang === 'th';
      field.placeholder = isThai ? 'เช่น iPhone หรือผลทดสอบ' : 'Try iPhone or test results';
      const terms = field.value.toLowerCase().trim().split(/\s+/).filter(Boolean);
      let count = 0;
      rows.forEach(({ link, text }) => {
        link.hidden = !terms.every(term => text.includes(term));
        if (!link.hidden) ++count;
      });
      groups.forEach(section => { section.hidden = !section.querySelector('a:not([hidden])'); });
      empty.hidden = count > 0;
      clear.hidden = !field.value;
      output.textContent = !terms.length ? '' : isThai ? `พบ ${count} รายการ` : `${count} result${count === 1 ? '' : 's'}`;
    }
    function reset(event) {
      event.preventDefault();
      field.value = '';
      filter();
      field.focus();
    }
    form.hidden = false;
    form.addEventListener('reset', reset);
    form.addEventListener('submit', event => {
      event.preventDefault();
      const first = rows.find(row => !row.link.hidden);
      (first?.link || empty.querySelector('button')).focus();
    });
    empty.querySelector('button').addEventListener('click', reset);
    field.addEventListener('input', filter);
    window.addEventListener('lunav:languagechange', filter);
    window.addEventListener('pageshow', filter);
    filter();
  }
  const resourceSearch = document.querySelector('.resource-search');
  if (resourceSearch) initializeResourceSearch(resourceSearch);
})();

// Keep a single set of section anchors for both translations and expose the
// current section without repeating the document title in the mobile menu.
(() => {
  const nav = document.querySelector('.reader-nav');
  if (!nav) return;
  const toggle = nav.querySelector('.reader-toggle');
  const locationLabel = nav.querySelector('.reader-location');
  const links = [...nav.querySelectorAll('#reader-links a')];
  const sections = links.map(link => document.getElementById(link.hash.slice(1)));
  const header = document.querySelector('.site-header');
  const compact = matchMedia('(max-width: 920px)');

  function close() { toggle.setAttribute('aria-expanded', 'false'); }
  toggle.addEventListener('click', () => {
    toggle.setAttribute('aria-expanded', String(toggle.getAttribute('aria-expanded') === 'false'));
  });
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && toggle.getAttribute('aria-expanded') === 'true') {
      close();
      toggle.focus();
    }
  });
  document.addEventListener('click', event => {
    if (!nav.contains(event.target) || event.target.closest('a')) close();
  });
  nav.addEventListener('focusout', event => {
    if (event.relatedTarget && !nav.contains(event.relatedTarget)) close();
  });
  compact.addEventListener('change', close);
  nav.classList.add('interactive');

  let active;
  let frame;
  function updateLocation() {
    frame = 0;
    const edge = header.getBoundingClientRect().bottom + toggle.offsetHeight + 65;
    let current = 0;
    sections.forEach((section, index) => {
      if (section.getBoundingClientRect().top <= edge) current = index;
    });
    if (scrollY + innerHeight >= document.documentElement.scrollHeight - 2) {
      // Several short sections may share the last scroll position.
      const selected = links.findIndex(link => link.hash === location.hash);
      current = selected >= 0 && sections[selected].getBoundingClientRect().top >= edge - 65
        ? selected : links.length - 1;
    }
    if (active !== links[current]) {
      active?.removeAttribute('aria-current');
      active = links[current];
      active.setAttribute('aria-current', 'location');
    }
    if (locationLabel.textContent !== active.textContent) locationLabel.textContent = active.textContent;
  }
  function requestUpdate() {
    if (!frame) frame = requestAnimationFrame(updateLocation);
  }
  addEventListener('scroll', requestUpdate, { passive: true });
  addEventListener('resize', requestUpdate);
  addEventListener('hashchange', requestUpdate);
  addEventListener('lunav:languagechange', requestUpdate);
  document.fonts.ready.then(requestUpdate);
  updateLocation();
})();
