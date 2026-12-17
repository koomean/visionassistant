// Copyright (C) 2026 Wachirawich Kripindakul. SPDX-License-Identifier: AGPL-3.0-or-later.
import assert from 'node:assert/strict';
import { existsSync, readFileSync, readdirSync } from 'node:fs';
import test from 'node:test';

const root = new URL('../', import.meta.url);
const pages = new Map(readdirSync(root).filter(name => name.endsWith('.html')).map(name => {
  const html = readFileSync(new URL(name, root), 'utf8');
  const ids = [...html.matchAll(/\sid="([^"]+)"/g)].map(match => match[1]);
  return [name, { html, ids }];
}));

test('every page has a bilingual header with demo and device access', () => {
  for (const [name, { html }] of pages) {
    const header = html.match(/<!-- site-header:start -->([\s\S]*?)<!-- site-header:end -->/)?.[1];
    assert.ok(header, name);
    for (const lang of ['th', 'en']) assert.ok(header.includes('data-language="' + lang + '"'), name);
    for (const page of ['demo', 'devices']) assert.ok(header.includes('href="/' + page + '.html"'), name);
  }
});

test('every footer credits ChatGPT for website assistance in both languages', () => {
  for (const [name, { html }] of pages) {
    const footer = html.match(/<footer\b[\s\S]*?<\/footer>/)?.[0] ?? '';
    const credits = footer.match(/data-en="[^"]*ChatGPT[^"]*">[^<]*ChatGPT[^<]*</g) ?? [];
    assert.equal(credits.length, 1, name);
  }
});

test('section jumps and controls reference unique IDs', () => {
  for (const [name, { html, ids }] of pages) {
    assert.equal(new Set(ids).size, ids.length, name);
    for (const [, controls] of html.matchAll(/aria-controls="([^"]+)"/g)) {
      for (const id of controls.split(/\s+/)) assert.ok(ids.includes(id), name + ' controls ' + id);
    }
  }
});

test('local links, assets and anchors resolve, including from a nested 404 URL', () => {
  for (const [name, { html }] of pages) {
    const base = new URL(name === '404.html' ? 'missing/nested/page' : name, 'https://example.test/');
    for (const [, href] of html.matchAll(/\s(?:href|src)="([^"]+)"/g)) {
      const url = new URL(href, base);
      if (url.origin !== base.origin) continue;
      const target = url.pathname === base.pathname ? name : url.pathname.slice(1) || 'index.html';
      assert.ok(existsSync(new URL(target, root)), name + ' links to ' + href);
      if (url.hash && pages.has(target)) {
        assert.ok(pages.get(target).ids.includes(decodeURIComponent(url.hash.slice(1))), name + ' links to ' + href);
      }
    }
  }
});
