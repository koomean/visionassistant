#!/usr/bin/env python3
# Copyright (C) 2026 Wachirawich Kripindakul.
# SPDX-License-Identifier: AGPL-3.0-or-later. See ../LICENSE.
"""Render the repository's Markdown notices as static, readable website pages.

Run from any directory: python3 /path/to/website/scripts/render-docs.py
Uses only Python's standard library. Edit the Markdown originals, then rerun.
Also synchronises custom pages with partials/site-header.html.
The small escaped renderer supports this project's headings, paragraphs, lists,
links, code spans, bold text, and pipe tables; it never passes through raw HTML.
"""

from html import escape
from pathlib import Path
import re
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
TRANSITION_HEAD = (ROOT / 'partials' / 'page-transition-head.html').read_text().rstrip()
SITE_SHELL_VERSION = 'luna-20261214-sky'
PAGES = [
    ('PROJECT-STATUS.md', 'project-status.html', 'Project status', 'สถานะโครงการ',
     'Current LunaV version, test results, and how to read them.',
     'เวอร์ชันปัจจุบันของ LunaV ผลทดสอบ และคำอธิบายวิธีอ่านผล'),
    ('COMMERCIAL-LICENSE.md', 'licensing.html', 'Licensing', 'สิทธิการใช้งาน',
     'LunaV’s AGPL terms and how to ask for a separate commercial licence.',
     'เงื่อนไข AGPL ของ LunaV และวิธีสอบถามสิทธิเชิงพาณิชย์เพิ่มเติม'),
    ('ASSET-CREDITS.md', 'credits.html', 'Credits and sources', 'เครดิตและแหล่งที่มา',
     'Sources and licences for the models, images, and fonts used in LunaV.',
     'ที่มาและสิทธิการใช้งานของโมเดล ภาพ และฟอนต์ที่ LunaV ใช้'),
]
LINK_MAP = {page[0]: page[1] for page in PAGES}
LINK_MAP.update({'docs/th/' + page[0]: page[1] for page in PAGES})
TOKEN = re.compile(r'(`[^`\n]+`|\*\*.+?\*\*|\[[^\]\n]+\]\([^\s)]+\)|<https?://[^>\n]+>)')


def safe_url(value):
    """Allow ordinary web, anchor and relative links, never script protocols."""
    value = LINK_MAP.get(value, value)
    scheme = urlsplit(value).scheme.lower()
    if scheme not in ('', 'http', 'https', 'mailto'):
        return '#'
    return escape(value, quote=True)


def inline(text):
    pieces = []
    position = 0
    for match in TOKEN.finditer(text):
        pieces.append(escape(text[position:match.start()]))
        token = match.group()
        if token.startswith('`'):
            rendered = '<code>' + escape(token[1:-1]) + '</code>'
        elif token.startswith('**'):
            rendered = '<strong>' + inline(token[2:-2]) + '</strong>'
        elif token.startswith('['):
            label, href = token[1:].split('](', 1)
            rendered = '<a href="' + safe_url(href[:-1]) + '">' + inline(label) + '</a>'
        else:
            href = token[1:-1]
            rendered = '<a href="' + safe_url(href) + '">' + escape(href) + '</a>'
        pieces.append(rendered)
        position = match.end()
    pieces.append(escape(text[position:]))
    return ''.join(pieces)


def language(text):
    return ' lang="th"' if re.search(r'[\u0E00-\u0E7F]', text) else ''


def table_cells(line):
    return [cell.strip() for cell in line.strip().strip('|').split('|')]


def render_markdown(source, locale='en'):
    lines = source.splitlines()
    output = []
    index = 0
    current_heading = 'Document'
    while index < len(lines):
        line = lines[index].strip()
        if not line:
            index += 1
            continue
        heading = re.match(r'^(#{1,3})\s+(.+)$', line)
        if heading:
            level, text = len(heading[1]), heading[2]
            current_heading = text
            output.append(f'<h{level}{language(text)}>{inline(text)}</h{level}>')
            index += 1
            continue
        if line.startswith('|') and index + 1 < len(lines) and re.match(r'^\s*\|[\s:|\-]+\|\s*$', lines[index + 1]):
            headers = table_cells(line)
            # Narrow screens stack labelled cells. Keep explicit table roles for
            # browsers that would otherwise drop them after changing the layout.
            label = ('ตาราง ' if locale == 'th' else '') + current_heading
            output.append('<div class="document-table"><table role="table" aria-label="' +
                          escape(label, quote=True) + '"><thead role="rowgroup"><tr role="row">')
            output.extend('<th scope="col" role="columnheader">' + inline(cell) + '</th>' for cell in headers)
            output.append('</tr></thead><tbody role="rowgroup">')
            index += 2
            while index < len(lines) and lines[index].strip().startswith('|'):
                cells = table_cells(lines[index])
                if len(cells) != len(headers):
                    raise ValueError(f'Mismatched columns in {current_heading}')
                output.append('<tr role="row">')
                for heading, cell in zip(headers, cells):
                    output.append('<td role="cell"><span class="cell-heading" aria-hidden="true">' +
                                  inline(heading) + '</span>' + inline(cell) + '</td>')
                output.append('</tr>')
                index += 1
            output.append('</tbody></table></div>')
            continue
        if line.startswith('- '):
            output.append('<ul>')
            while index < len(lines) and lines[index].strip().startswith('- '):
                item = lines[index].strip()[2:]
                index += 1
                while index < len(lines) and lines[index].startswith('  ') and not lines[index].strip().startswith('- '):
                    item += ' ' + lines[index].strip()
                    index += 1
                output.append('<li' + language(item) + '>' + inline(item) + '</li>')
            output.append('</ul>')
            continue
        paragraph = line
        index += 1
        while index < len(lines) and lines[index].strip() and not re.match(r'^(#{1,3}\s|\||- )', lines[index].strip()):
            paragraph += ' ' + lines[index].strip()
            index += 1
        output.append('<p' + language(paragraph) + '>' + inline(paragraph) + '</p>')
    return '\n'.join(output)


def translated(th, en):
    return f'<span data-en="{escape(en, quote=True)}">{escape(th)}</span>'


def render_articles(source):
    """Pair bilingual sections so the two languages share one table of contents."""
    def split_document(markdown):
        blocks = re.split(r'^(?=## )', markdown, flags=re.M)
        anchors = []
        # Keep explicit Markdown anchors such as #test-results and #releases.
        for index, block in enumerate(blocks[:-1]):
            marker = re.search(r'<!-- section:([a-z][a-z0-9-]*) -->\s*$', block)
            anchors.append(marker[1] if marker else '')
            if marker:
                blocks[index] = block[:marker.start()]
        return blocks, anchors

    thai, markers = split_document((ROOT / 'docs' / 'th' / source).read_text())
    english, en_markers = split_document((ROOT / source).read_text())
    if markers != en_markers:
        raise ValueError(f'Check the number and order of translated sections in {source}')

    def localized(index):
        return ''.join(f'<div data-document-language="{locale}" lang="{locale}">\n'
                       f'{render_markdown(blocks[index], locale)}\n</div>'
                       for locale, blocks in [('th', thai), ('en', english)])

    contents = []
    articles = []
    ids = set()
    for index, marker in enumerate(markers, 1):
        th = thai[index].splitlines()[0][3:].strip()
        en = english[index].splitlines()[0][3:].strip()
        slug = marker or 'doc-' + re.sub(r'[^a-z0-9]+', '-', en.lower()).strip('-')
        if slug in ids:
            raise ValueError(f'Duplicate heading in {source}. Add a unique section marker.')
        ids.add(slug)
        contents.append(f'<a href="#{slug}">{translated(th, en)}</a>')
        articles.append(f'<section id="{slug}" tabindex="-1">{localized(index)}</section>')
    return localized(0), ''.join(contents), '\n'.join(articles)


def render_page(source, target, title_en, title_th, description_en, description_th):
    header = (ROOT / 'partials' / 'site-header.html').read_text().rstrip()
    introduction, contents, sections = render_articles(source)
    page_class = 'document-page reader-page ' + target.replace('project-', '').replace('.html', '-page')
    return f'''<!doctype html>
<!-- Generated by scripts/render-docs.py from {source} and docs/th/{source}. Edit the Markdown sources. -->
<!-- Copyright (C) 2026 Wachirawich Kripindakul. SPDX-License-Identifier: AGPL-3.0-or-later. See LICENSE. -->
<html lang="th">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <meta name="theme-color" content="#080f20">
  <meta name="description" content="{escape(description_th, quote=True)}" data-description-th="{escape(description_th, quote=True)}" data-description-en="{escape(description_en, quote=True)}">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{escape(title_th, quote=True)} — LunaV">
  <meta property="og:description" content="{escape(description_th, quote=True)}">
  <meta property="og:locale" content="th_TH">
  <meta property="og:url" content="https://lunavision.koomean.com/{target}">
  <link rel="canonical" href="https://lunavision.koomean.com/{target}">
  <link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
  <script>(()=>{{let saved;try{{saved=localStorage.getItem('lunav-language')}}catch{{}}const requested=new URLSearchParams(location.search).get('lang');document.documentElement.lang=(requested||saved)==='en'?'en':'th'}})();</script>
{TRANSITION_HEAD}
  <link rel="preload" href="assets/fonts/manrope.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="assets/fonts/noto-sans-thai.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="styles.css?v=luna-20261103-safari">
  <link rel="stylesheet" href="site-shell.css?v={SITE_SHELL_VERSION}">
  <link rel="stylesheet" href="docs.css?v=luna-20261214-sky">
  <script src="site-shell.js?v={SITE_SHELL_VERSION}" defer></script>
  <script src="docs-language.js?v=luna-20261214-sky" defer></script>
  <title data-title-th="{escape(title_th, quote=True)} — LunaV" data-title-en="{escape(title_en, quote=True)} — LunaV">{escape(title_th)} — LunaV</title>
</head>
<body class="{page_class}">
  <a href="#main" class="skip-link" data-en="Skip to content">ข้ามไปยังเนื้อหา</a>
  <!-- site-header:start -->
{header}
  <!-- site-header:end -->
  <main id="main" class="wrap document-main">
    <header class="reader-heading document">
      <div>
        <a class="document-back" href="resources.html"><svg class="ui-arrow" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 12H4m7-7-7 7 7 7"/></svg>{translated('ข้อมูลโครงการทั้งหมด', 'All resources')}</a>
        {introduction}
      </div>
      <div class="reader-orbit" aria-hidden="true">
        <svg viewBox="0 0 340 210" fill="none">
          <ellipse cx="170" cy="105" rx="169" ry="69" stroke="currentColor" opacity=".36" transform="rotate(-20 170 105)"/>
          <circle cx="170" cy="105" r="99" stroke="currentColor" stroke-dasharray="3 6" opacity=".4"/>
          <path d="M43 90l3 9 9 3-9 3-3 9-3-9-9-3 9-3zM280 131l2 6 6 2-6 2-2 6-2-6-6-2 6-2z" fill="currentColor"/>
          <circle cx="289" cy="27" r="4.5" fill="var(--gold)"/>
          <circle cx="93" cy="43" r="2.5" fill="var(--paper)"/>
        </svg>
        <img src="assets/moon.webp" alt="" width="1400" height="1400">
      </div>
    </header>
    <div class="reader-layout">
      <nav class="reader-nav" aria-label="สารบัญ" data-en-aria="On this page">
        <p>{translated('เนื้อหาในหน้านี้', 'On this page')}</p>
        <button class="reader-toggle" type="button" aria-expanded="false" aria-controls="reader-links">
          {translated('สารบัญ', 'Contents')}<span class="reader-location"></span>
          <svg class="ui-arrow" viewBox="0 0 24 24" aria-hidden="true"><path d="m5 9 7 7 7-7"/></svg>
        </button>
        <div id="reader-links">{contents}</div>
      </nav>
      <article class="document reader-body">
        {sections}
        <div class="document-source">
          <a href="docs/th/{source}" data-document-original="{source}" data-en="Read the English Markdown original">อ่านต้นฉบับ Markdown ภาษาไทย</a>
          <a href="https://github.com/koomean/visionassistant/blob/main/docs/th/{source}" data-document-github="{source}" data-en="View document source on GitHub">ดูซอร์สเอกสารบน GitHub</a>
          <a href="#main">{translated('กลับด้านบน', 'Back to top')}<svg class="ui-arrow" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 20V4m-7 7 7-7 7 7"/></svg></a>
        </div>
      </article>
    </div>
  </main>
  <footer class="document-footer">
    <div class="wrap document-footer-inner">
      <p>© 2026 Wachirawich Kripindakul</p>
      <nav aria-label="ท้ายหน้า" data-en-aria="Footer"><a href="https://github.com/koomean/visionassistant" data-en="Project on GitHub">โครงการบน GitHub</a><a href="LICENSE">AGPL-3.0-or-later</a><a href="project-status.html" data-en="Project status">สถานะโครงการ</a><a href="licensing.html" data-en="Licensing">การอนุญาตใช้สิทธิ</a><a href="credits.html" data-en="Credits">เครดิต</a></nav>
    </div>
  </footer>
</body>
</html>
'''


def sync_site_headers():
    header = (ROOT / 'partials' / 'site-header.html').read_text().rstrip()
    replacement = '  <!-- site-header:start -->\n' + header + '\n  <!-- site-header:end -->'
    custom_pages = ['index.html', 'demo.html', '404.html', 'contact.html', 'resources.html', 'lunavision-architecture.html', 'devices.html', 'lite.html']
    for name in custom_pages:
        path = ROOT / name
        source = path.read_text()
        updated, count = re.subn(r'  <!-- site-header:start -->.*?  <!-- site-header:end -->', lambda _: replacement, source, flags=re.S)
        if count != 1:
            raise ValueError(f'{name}: expected one shared header block, found {count}')
        updated = re.sub(r'site-shell\.(css|js)(?:\?v=[^"\s]*)?', lambda match: f'site-shell.{match[1]}?v={SITE_SHELL_VERSION}', updated)
        if name == 'contact.html':
            updated = updated.replace('<a href="/contact.html" data-en="Contact">', '<a href="/contact.html" aria-current="page" data-en="Contact">')
        if name == 'demo.html':
            updated = updated.replace('<a href="/demo.html" data-secondary-link data-en="Try demo">', '<a href="/demo.html" data-secondary-link aria-current="page" data-en="Try demo">')
        if name == 'devices.html':
            updated = updated.replace('<a class="nav-more-link" href="/devices.html" data-secondary-link>', '<a class="nav-more-link" href="/devices.html" data-secondary-link aria-current="page">')
        if name == 'lite.html':
            updated = updated.replace('class="lite-link" href="/lite.html" data-secondary-link ', 'class="lite-link" href="/lite.html" data-secondary-link aria-current="page" ')
        path.write_text(updated)

    for name in custom_pages:
        page = ROOT / name
        source = page.read_text()
        if '<!-- page-transition:start -->' in source:
            source = re.sub(r'  <!-- page-transition:start -->.*?  <!-- page-transition:end -->', lambda _: TRANSITION_HEAD, source, flags=re.S)
        else:
            source = source.replace('  <link rel="icon"', TRANSITION_HEAD + '\n  <link rel="icon"', 1)
        page.write_text(source)


def main():
    sync_site_headers()
    for page in PAGES:
        (ROOT / page[1]).write_text(render_page(*page))
        print(f'{page[0]} + docs/th/{page[0]} -> {page[1]}')


if __name__ == '__main__':
    main()
