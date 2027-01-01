#!/usr/bin/env python3
"""Turns guide.md into index.html. Edit guide.md, then run: python3 build.py"""
import html, re, datetime
e = html.escape
def inline(s):
    out = []
    for i, p in enumerate(s.split('`')):
        if i % 2 == 0: out.append(e(p))
        elif re.match(r'/[a-z]', p): out.append(f'<button class="cmd" data-c="{e(p)}">{e(p)}</button>')
        else: out.append(f'<code>{e(p)}</code>')
    return ''.join(out)
slug = lambda s: re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')
def parse(md):
    for b in re.split(r'\n\s*\n', md.strip()):
        L = b.split('\n')
        if L[0].startswith('#'): n = len(L[0]) - len(L[0].lstrip('#')); yield 'h%d' % n, L[0][n:].strip()
        elif L[0].startswith('|'): rows = [[c.strip() for c in l.strip()[1:-1].split('|')] for l in L]; yield 'table', (rows[0], rows[2:])
        elif L[0].startswith('- '): yield 'ul', [l[2:] for l in L]
        elif re.match(r'1\. ', L[0]): yield 'ol', [l.split('. ', 1)[1] for l in L]
        else: yield 'p', ' '.join(L)
def table(head, rows):
    h = ''.join(f'<th>{e(c)}</th>' for c in head)
    r = ''.join('<tr>' + ''.join(f'<td data-l="{e(head[i])}">{inline(c)}</td>' for i, c in enumerate(row)) + '</tr>' for row in rows)
    return f'<table class="stack"><thead><tr>{h}</tr></thead><tbody>{r}</tbody></table>'
def tiers(rows):
    return '<ol class="ladder">' + ''.join(f'<li style="--s:{i}"><b>{e(t)}</b><span>{e(n)} Elo</span>{"<em>Tryout</em>" if y == "Yes" else ""}</li>' for i, (t, n, y) in enumerate(rows)) + '</ol>'
def modes(rows):
    return '<div class="modes">' + ''.join(f'<div class="mode"><h3>{e(n)}</h3><p>{e(d)}</p><button class="cmd" data-c="/queue {e(c[1:-1])}">/queue {e(c[1:-1])}</button>{"" if v == "Any" else f"<small>Java {e(v)}</small>"}</div>' for n, c, d, v in rows) + '</div>'
body, nav, sec = [], [], None
for kind, v in parse(open('guide.md', encoding='utf8').read()):
    if kind == 'h1': continue
    if kind == 'h2':
        if sec: body.append('</div></section>')
        sec = slug(v); nav.append(f'<a href="#{sec}">{e(v)}</a>'); body.append(f'<section id="{sec}"><div class="in"><h2>{e(v)}</h2>')
    elif kind == 'h3': body.append(f'<h3 id="{slug(v)}">{e(v)}</h3>')
    elif kind == 'table': body.append(tiers(v[1]) if v[0][0] == 'Tier' else modes(v[1]) if v[0][0] == 'Mode' else table(*v))
    elif kind in ('ul', 'ol'): body.append(f'<{kind}>' + ''.join(f'<li>{inline(x)}</li>' for x in v) + f'</{kind}>')
    else: body.append(f'<p>{inline(v)}</p>')
body.append('</div></section>')
d = datetime.date.today()
page = open('template.html', encoding='utf8').read().replace('{{nav}}', ''.join(nav)).replace('{{body}}', '\n'.join(body)).replace('{{date}}', f'{d.day} {d:%B %Y}')
open('index.html', 'w', encoding='utf8').write(page); print('index.html', len(page))
