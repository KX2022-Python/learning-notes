#!/usr/bin/env python3
# 1) Remove production-stat furniture (homepage list header/count pill/caption denominator,
#    board factbar structure-progress cells, hero-en manufacturing clauses).
# 2) Retune the three dark themes (ocean/nebula/cocoa) + Buffett night theme to
#    desaturated gallery-night palettes. Light themes untouched.
import re, sys

BASE = '/home/hatch/workspace/deploy/learning-notes/public/'

def need(c, m):
    if not c:
        print('ABORT:', m); sys.exit(1)

def sub_once(s, old, new, tag):
    need(s.count(old) == 1, '%s: count=%d for %r' % (tag, s.count(old), old[:60]))
    return s.replace(old, new)

# ---------------- A. homepage ----------------
p = BASE + 'index.html'
s = open(p, encoding='utf-8').read()
s = sub_once(s, '<h2 class="list-title">学习笔记 — 全部 7 块展板</h2>', '<h2 class="list-title">全馆索引</h2>', 'list-title')
s = sub_once(s, '<p class="list-sub">ALL STUDY BOARDS · 点击任意封面飞入精读内容页</p>', '<p class="list-sub">点击封面进入精读</p>', 'list-sub')
m = re.search(r'\s*<span class="count-pill[^"]*"[^>]*>7 块学习板</span>', s)
need(m, 'count-pill span')
s = s[:m.start()] + s[m.end():]
need(s.count(' / 07 · ') == 3, 'caption denominators: %d' % s.count(' / 07 · '))
s = s.replace(' / 07 · ', ' · ')
need('块展板' not in s and '块学习板' not in s, 'homepage stat text remains')
open(p, 'w', encoding='utf-8').write(s)
print('A. homepage cleaned')

# ---------------- B. factbar cells + hero-en ----------------
CELLS = {
    'delta-neutral': '全页结构',
    'purple-cow': '全页结构',
    'dotcom-bubble': '复盘结构',
    'market-crash': '深挖进度',
    'witness-nichao': '深挖进度',
}
for slug, label in CELLS.items():
    p = BASE + 'notes/%s/index.html' % slug
    s = open(p, encoding='utf-8').read()
    pat = re.compile(r'<div><p class="k">%s</p><p class="v">.*?</p></div>' % label, re.S)
    s2, n = pat.subn('', s)
    need(n == 1, '%s factbar cell %s: %d' % (slug, label, n))
    # factbar grid 4 -> 3 columns (only inside the .factbar rule)
    fm = re.search(r'(\.factbar\s*\{[^}]*?)grid-template-columns: repeat\(4, 1fr\)', s2, re.S)
    need(fm, '%s factbar rule' % slug)
    s2 = s2[:fm.start()] + fm.group(1) + 'grid-template-columns: repeat(3, 1fr)' + s2[fm.end():]
    open(p, 'w', encoding='utf-8').write(s2)
    print('B. %s: cell %s removed, factbar -> 3 cols' % (slug, label))

p = BASE + 'notes/market-crash/index.html'
s = open(p, encoding='utf-8').read()
s = sub_once(s, 'Why Most People Can\'t Escape a Market Crash — NotebookLM 深挖两批十二问 · 文字总结',
             'Why Most People Can\'t Escape a Market Crash', 'crash hero-en')
open(p, 'w', encoding='utf-8').write(s)
p = BASE + 'notes/witness-nichao/index.html'
s = open(p, encoding='utf-8').read()
s = sub_once(s, '全书读书笔记 — 全球资产逻辑大变局的思考 · NotebookLM 深挖六篇 · 文字总结',
             '全书读书笔记 — 全球资产逻辑大变局的思考', 'witness hero-en')
open(p, 'w', encoding='utf-8').write(s)
print('B. hero-en clauses trimmed')

# ---------------- C. dark theme retune (unified boards) ----------------
SH = '--shadow:0 1px 2px rgba(0,0,0,.06),0 10px 28px -18px rgba(0,0,0,.35);'
SHU = '--shadow-up:0 4px 8px rgba(0,0,0,.07),0 14px 34px rgba(0,0,0,.12);'
NEW = {
    'ocean': ('color-scheme:dark;--bg:#22252A;--surface:#2C3036;--surface-2:#1B1E23;--ink:#E9EBE8;--ink-2:#B7BBB6;--ink-3:#8A8F8A;--line:#41464D;'
              '--red:#8FAF9D;--red-deep:#B5CDBE;--red-soft:#27312B;--taupe:#A39B8D;--taupe-soft:#26241F;--steel:#93A5B5;--steel-soft:#23282E;'
              '--good:#7FA98C;--good-soft:#26302A;--warn:#C2A356;--warn-soft:#35301F;--bad:#C0786B;--bad-soft:#382824;' + SH +
              '--card:#2C3036;--text:#E9EBE8;--muted:#969C96;--mint:#8FAF9D;--mint-soft:#C4D6C9;--deep:#B9C4CE;' + SHU + '--tp:#8FAF9D;--tp-ink:#1E2420;--btn:#46545A'),
    'nebula': ('color-scheme:dark;--bg:#262329;--surface:#332F36;--surface-2:#1D1A20;--ink:#EBE8E6;--ink-2:#BDB6B3;--ink-3:#91898E;--line:#48424B;'
               '--red:#ADA3BC;--red-deep:#C9C1D4;--red-soft:#2E2A33;--taupe:#A79C90;--taupe-soft:#27231F;--steel:#9AA9BC;--steel-soft:#252329;'
               '--good:#7FA98C;--good-soft:#28302A;--warn:#C2A356;--warn-soft:#35301F;--bad:#C0786B;--bad-soft:#382824;' + SH +
               '--card:#332F36;--text:#EBE8E6;--muted:#A29A9C;--mint:#ADA3BC;--mint-soft:#D5CEE0;--deep:#CFC8DA;' + SHU + '--tp:#ADA3BC;--tp-ink:#221E28;--btn:#554E63'),
    'cocoa': ('color-scheme:dark;--bg:#262019;--surface:#332B21;--surface-2:#1D1811;--ink:#EFE8DA;--ink-2:#C2B6A2;--ink-3:#948A76;--line:#4C4433;'
              '--red:#C9A06B;--red-deep:#DEC096;--red-soft:#33291A;--taupe:#B3A189;--taupe-soft:#2A2318;--steel:#9FB0BE;--steel-soft:#262019;'
              '--good:#7FA98C;--good-soft:#29302A;--warn:#C2A356;--warn-soft:#35301F;--bad:#C0786B;--bad-soft:#382824;' + SH +
              '--card:#332B21;--text:#EFE8DA;--muted:#B3A78F;--mint:#C9A06B;--mint-soft:#E3CDA3;--deep:#DEC096;' + SHU + '--tp:#C9A06B;--tp-ink:#2A2013;--btn:#6B5636'),
}
BOARDS = ['delta-neutral', 'vcp', 'purple-cow', 'market-crash', 'dotcom-bubble', 'witness-nichao']
for slug in BOARDS:
    p = BASE + 'notes/%s/index.html' % slug
    s = open(p, encoding='utf-8').read()
    for theme, body in NEW.items():
        pat = re.compile(r'(\[data-theme="%s"\]\s*\{)[^}]*(\})' % theme)
        s, n = pat.subn(lambda m: m.group(1) + body + m.group(2), s, count=1)
        need(n == 1, '%s theme %s' % (slug, theme))
    open(p, 'w', encoding='utf-8').write(s)
    print('C. %s dark themes retuned' % slug)

# ---------------- D. Buffett night theme ----------------
p = BASE + 'notes/buffett-letters/index.html'
s = open(p, encoding='utf-8').read()
NIGHT = ('color-scheme: dark;\n'
         '      --bg: #201D1A; --wall: #201D1A; --surface: #2A2622; --surface-2: #332E28; --mat: #35302A;\n'
         '      --ink: #F0EAE0; --ink-2: #BDB4A6; --ink-3: #8F877A; --line: rgba(240, 234, 224, 0.15);\n'
         '      --accent: #C9BBA3; --accent-deep: #E4D9C6; --accent-soft: rgba(201, 187, 163, 0.15); --on-accent: #221E19;\n'
         '      --lemon: #D9C586; --lemon-ink: #262019; --brown: #C4A87E; --warn: #D3B878; --warn-soft: rgba(211, 184, 120, 0.14);\n'
         '      --shadow: 0 2px 12px rgba(0, 0, 0, 0.42), 0 18px 40px -18px rgba(0, 0, 0, 0.72);\n    ')
pat = re.compile(r'(\[data-theme="night"\]\s*\{)[^}]*(\})')
s, n = pat.subn(lambda m: m.group(1) + '\n      ' + NIGHT + m.group(2), s, count=1)
need(n == 1, 'buffett night block')
open(p, 'w', encoding='utf-8').write(s)
print('D. buffett night theme retuned')
print('ALL DONE')
