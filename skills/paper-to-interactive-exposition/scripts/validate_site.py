#!/usr/bin/env python3
"""Lightweight static HTML check; no external packages. Not a scientific/browser test."""
import argparse
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote

class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = []
        self.refs = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get('id'):
            self.ids.append(a['id'])
        if tag == 'a' and a.get('href'):
            self.refs.append((tag, a['href']))
        elif tag == 'link' and a.get('href') and 'stylesheet' in a.get('rel', '').lower().split():
            self.refs.append((tag, a['href']))
        elif tag in {'script', 'img', 'source', 'iframe', 'audio', 'video'} and a.get('src'):
            self.refs.append((tag, a['src']))
    handle_startendtag = handle_starttag

def validate(root):
    root = root.resolve()
    pages = {}
    errors = []
    for path in sorted(root.rglob('*.html')):
        page = Page()
        page.feed(path.read_text(encoding='utf-8'))
        pages[path.resolve()] = page
        for ident, count in Counter(page.ids).items():
            if count > 1:
                errors.append(f'{path.relative_to(root)}: duplicate id {ident!r}')
    if not pages:
        errors.append('No HTML files found')
    count = 0
    for path, page in pages.items():
        for tag, ref in page.refs:
            url = urlsplit(ref)
            if url.scheme or url.netloc:
                continue
            count += 1
            raw = unquote(url.path)
            target = (root / raw.lstrip('/') if raw.startswith('/') else path.parent / raw).resolve() if raw else path
            if not target.is_relative_to(root):
                errors.append(f'{path.relative_to(root)}: outside publish root: {ref}')
                continue
            if target.is_dir():
                target = target / 'index.html'
            if not target.is_file():
                errors.append(f'{path.relative_to(root)}: missing target: {ref}')
            elif url.fragment and target in pages and not url.fragment.startswith(':~:text='):
                if unquote(url.fragment) not in pages[target].ids:
                    errors.append(f'{path.relative_to(root)}: missing anchor: {ref}')
    return len(pages), count, errors

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('root', type=Path, help='Generated static website directory')
    args = p.parse_args()
    if not args.root.is_dir():
        p.error('root must be an existing directory')
    n, refs, errors = validate(args.root)
    print(f'HTML pages: {n}; local references checked: {refs}; errors: {len(errors)}')
    for error in errors:
        print(error)
    print('Scope: static HTML IDs and selected href/src references only; excludes JS-generated links, CSS urls, remote URLs, math and browser behavior.')
    return int(bool(errors))

if __name__ == '__main__':
    raise SystemExit(main())
