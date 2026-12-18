# -*- coding: utf-8 -*-
"""取消「扩展能力」编号：面板条目去掉 A · / B · … 前缀；页面标签与 README 表同步去掉字母编号。"""
import os, re, glob

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = BASE
MLP = os.path.join(os.path.dirname(BASE), 'mlp_project')

PANEL_RE = re.compile(r'<b>([A-M]) · ')
LABEL_REPLS = [
    ('扩展能力 B + 课程坐标系 + M + H · ', '扩展能力 + 课程坐标系 · '),
    ('扩展能力 A · ', '扩展能力 · '),
    ('扩展能力 G · ', '扩展能力 · '),
    ('扩展能力 E + F', '扩展能力'),
    ('扩展能力 F', '扩展能力'),
    ('扩展能力 E', '扩展能力'),
    ('扩展能力 B', '扩展能力'),
    ('扩展能力 M', '扩展能力'),
    ('扩展能力 H', '扩展能力'),
]

def clean_html(s):
    s, n = PANEL_RE.subn('<b>', s)
    for a, b in LABEL_REPLS:
        s = s.replace(a, b)
    return s, n

# HTML 页面
for f in glob.glob(os.path.join(REPO, '*.html')):
    s = open(f, encoding='utf-8').read()
    o = s
    s, n = clean_html(s)
    if s != o:
        open(f, 'w', encoding='utf-8').write(s)
        print('html:', os.path.basename(f), 'panel items:', n)

# 生成源脚本（保持以后重新生成也不带编号）
for name in ['enh_assets.py', 'enh_atlas.py', 'enh_lab2.py', 'course_assets.py', 'verify_course.py']:
    p = os.path.join(MLP, name)
    s = open(p, encoding='utf-8').read()
    o = s
    s, n = clean_html(s)
    s = s.replace('（课程坐标系 + A–J、M；编号沿用站点面板，K / L 留空）', '（课程坐标系 + 其余十项交互）')
    s = s.replace('以下十二项能力', '以下各项能力')
    if s != o:
        open(p, 'w', encoding='utf-8').write(s)
        print('src:', name, 'panel items:', n)

# README：段落说明 + 去掉表格 # 列
p = os.path.join(REPO, 'README.md')
s = open(p, encoding='utf-8').read()
o = s
s = s.replace('（课程坐标系 + A–J、M；编号沿用站点面板，K / L 留空）', '（课程坐标系 + 其余十项交互）')
s = s.replace('以下十二项能力', '以下各项能力')
lines = s.split('\n')
out = []
in_enh_table = False
for ln in lines:
    if ln.startswith('| # | 能力 |'):
        in_enh_table = True
        out.append('| 能力 | 落在哪里 | 你能做什么 |')
        continue
    if in_enh_table:
        if ln.startswith('|:--|:--|:--|:--|'):
            out.append('|:--|:--|:--|')
            continue
        m = re.match(r'^\|\s*(?:📖|[A-M])\s*\|\s*', ln)
        if m:
            out.append('| ' + ln[m.end():])
            continue
        if not ln.startswith('|'):
            in_enh_table = False
    out.append(ln)
s = '\n'.join(out)
if s != o:
    open(p, 'w', encoding='utf-8').write(s)
    print('README updated')

# 校验：全站不应再有面板字母前缀或「扩展能力 X」
bad = []
for f in glob.glob(os.path.join(REPO, '*.html')) + [os.path.join(REPO, 'README.md')]:
    s = open(f, encoding='utf-8').read()
    if re.search(r'<b>[A-M] · ', s) or re.search(r'扩展能力\s+[A-Z]\b', s):
        bad.append(os.path.basename(f))
print('remaining numbered files:', bad)
