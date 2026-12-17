# -*- coding: utf-8 -*-
"""把 lab3 创作台的 ①②③ 改成三列水平并排：
   去掉两个包裹 div，让三个 section 直接做 grid 子元素；CSS 三等分。幂等。"""
import os, re

BASE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.join(os.path.dirname(BASE), 'homework_repo')
HTML = os.path.join(REPO, 'lab3.html')
h = open(HTML, encoding='utf-8').read()

# ---------- 1) CSS 两列 → 三列 ----------
old_css = '.grid{display:grid;grid-template-columns:320px minmax(320px,1fr);gap:16px;align-items:start;margin-top:18px}'
new_css = '.grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;align-items:start;margin-top:18px}'
if old_css in h:
    h = h.replace(old_css, new_css, 1)
elif new_css not in h:
    raise SystemExit('找不到 .grid CSS')

# 窄屏响应式：三列 → 两列 → 单列
old_mq = '@media(max-width:1200px){.grid{grid-template-columns:300px 1fr}}\n@media(max-width:860px){.grid{grid-template-columns:1fr}}'
new_mq = '@media(max-width:1280px){.grid{grid-template-columns:repeat(2,minmax(0,1fr))}}\n@media(max-width:900px){.grid{grid-template-columns:1fr}}'
if old_mq in h:
    h = h.replace(old_mq, new_mq, 1)

# 情境诗会已不需要「窄列单列」补丁？保留无害（grid-column 只有一列时本就是单列），
# 但 paper-grid 在三分之一列里必须单列——原 .paper-inline 规则正好生效，保留。

# ---------- 2) 去掉两个包裹 div ----------
# 左列包裹：<div class="grid" id="studio">\n    <!-- 控制面板 -->\n    <div>\n
h = h.replace('  <div class="grid" id="studio">\n    <!-- 控制面板 -->\n    <div>\n',
              '  <div class="grid" id="studio">\n    <!-- ① 说出你的需求 -->\n', 1)

# 左列结束 + 右列开始：
#   </section>\n\n  <!-- PAPER:HTML-BEGIN --> ... <!-- PAPER:HTML-END -->\n\n    </div>\n\n    <!-- 诗歌 -->\n    <div>\n    <section class="panel">
# 只需删掉 `    </div>\n\n    <!-- 诗歌 -->\n    <div>\n` 这一段（保留诗歌注释与 section）
mid = '  <!-- PAPER:HTML-END -->\n\n    </div>\n\n    <!-- 诗歌 -->\n    <div>\n'
if mid in h:
    h = h.replace(mid, '  <!-- PAPER:HTML-END -->\n\n    <!-- 诗歌 -->\n', 1)
else:
    # 容错：正则匹配两个 </div>
    m = re.search(r'(  <!-- PAPER:HTML-END -->\n)\s*</div>\s*(\n\s*<!-- 诗歌 -->\n)\s*<div>\n', h)
    if not m:
        raise SystemExit('找不到左右列交界')
    h = h[:m.start()] + m.group(1) + m.group(2) + h[m.end():]

# 右列结束：诗歌 section 后的 `    </div>\n\n  </div>` → `  </div>`
end = '    </div>\n\n  </div>\n\n  \n'
if end in h:
    h = h.replace(end, '  </div>\n\n', 1)
else:
    m = re.search(r'(</section>)\n\s*</div>\n\n  </div>', h)
    if not m:
        raise SystemExit('找不到右列结束 div')
    h = h[:m.end(1)] + '\n\n  </div>' + h[m.end():]

open(HTML, 'w', encoding='utf-8').write(h)
print('lab3.html %d bytes' % len(h))
