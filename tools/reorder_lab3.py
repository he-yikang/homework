# -*- coding: utf-8 -*-
"""删 ②「它怎么工作」，把「叙事情境诗会」移到左列输入区下方与①相邻；
   诗歌展示留右列为③；后面顺延；同步导航/文案/README/homework3。幂等。"""
import os, re

BASE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.join(os.path.dirname(BASE), 'homework_repo')
HTML = os.path.join(REPO, 'lab3.html')
h = open(HTML, encoding='utf-8').read()

# ---------- 1) 取出 party 整块（含注释） ----------
mb = re.search(r'  <!-- PAPER:HTML-BEGIN -->\n[\s\S]*?  <!-- PAPER:HTML-END -->\n', h)
if not mb:
    raise SystemExit('找不到 PAPER 区块')
party = mb.group(0)
h = h[:mb.start()] + h[mb.end():]

# 适配左列窄宽度：去掉 max-width、加 paper-inline 类触发单列 CSS
party = party.replace('<section class="panel" id="party" style="max-width:1440px">',
                      '<section class="panel paper-inline" id="party">', 1)
party = party.replace('<h2>④ 叙事情境诗会', '<h2>② 叙事情境诗会', 1)
# 内部子标题序号保留（①②设定/作品）没问题

# ---------- 2) 删除 ②「它怎么工作」 --------#
i = h.find('      <section class="panel" id="how">')
if i < 0:
    raise SystemExit('找不到 id=how 区块')
j = h.find('      </section>', i)
if j < 0:
    raise SystemExit('找不到 how 区块结尾')
h = h[:i] + h[j + len('      </section>\n'):]

# ---------- 3) 把 party 插入左列（输入区 section 之后、左列 </div> 之前） ----------
# 用正则匹配「①区块结束 + 若干空行 + 左列 </div> + 诗歌注释」
mleft = re.search(r'(      </section>\n)\s*(\n    </div>\n\n    <!-- 诗歌 -->)', h)
if not mleft:
    raise SystemExit('找不到左列结束标记')
h = h[:mleft.start(1)] + mleft.group(1) + '\n' + party + mleft.group(2) + h[mleft.end(2):]

# ---------- 4) 重编号：③ 诗歌保持；原⑤→④、原⑥→⑤、原⑦→⑥ ----------
# 文件里此刻还留着 ⑤来源/⑥推演/⑦诗集 的标题
for old, new in [('⑦', '⑥'), ('⑥', '⑤'), ('⑤', '④')]:
    h = h.replace('<h2>' + old + ' ', '<h2>' + new + ' ', 1)
# 一次性文案映射（避免连锁）
zone = {'③': '③', '④': '②', '⑤': '④', '⑥': '⑤', '⑦': '⑥'}
h = re.sub(r'第 ([④⑤⑥⑦]) 区', lambda m: '第 ' + zone[m.group(1)] + ' 区', h)

# ---------- 5) 导航删掉 #how「原理」 ----------
h = h.replace('<a href="#how">原理</a>', '', 1)

# ---------- 6) 加窄列单列 CSS ----------
if '.paper-inline .paper-grid' not in h:
    css_anchor = '.paper-grid{display:grid;grid-template-columns:1fr 1fr;gap:16px}'
    if css_anchor not in h:
        raise SystemExit('找不到 paper-grid CSS')
    h = h.replace(css_anchor, css_anchor + '\n.paper-inline .paper-grid{grid-template-columns:1fr;gap:10px}', 1)

# ---------- 7) 同步 homework3.html / README ----------
for name, pairs in [
    ('homework3.html', [('第 ④ 区', '第 ② 区')]),
    ('README.md', [
        ('（实验室 3 第 ④ 区，对照 EMNLP', '（实验室 3 第 ② 区，对照 EMNLP'),
        ('（实验室 3 第 ⑤ 区）', '（实验室 3 第 ④ 区）'),
        ('（实验室 3 第 ⑥ 区，**本作业的核心创新**）', '（实验室 3 第 ⑤ 区，**本作业的核心创新**）'),
        ('第 10 / 11 章（基于知识 / 基于学习）↔ 第 ② 区「它怎么工作」讲的硬规则与离线生成的语料统计',
         '第 10 / 11 章（基于知识 / 基于学习）↔ 第 ① 区创作台与语料统计做择优'),
    ]),
]:
    p = os.path.join(REPO, name)
    if os.path.exists(p):
        s = open(p, encoding='utf-8').read()
        for old, new in pairs:
            s = s.replace(old, new)
        open(p, 'w', encoding='utf-8').write(s)

open(HTML, 'w', encoding='utf-8').write(h)
print('lab3.html %d bytes' % len(h))
