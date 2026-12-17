# -*- coding: utf-8 -*-
"""lab3 创作台三列布局：①拉高、②压矮（内容超出滚动）、③正常；宽屏三列/中屏两列/窄屏单列。
   幂等：只改 CSS 一行，不动 DOM（DOM 变形已由历史脚本完成）。"""
import os

BASE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(BASE)
HTML = os.path.join(REPO, 'lab3.html')
h = open(HTML, encoding='utf-8').read()

NEW_GRID = ('.grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;align-items:start;margin-top:18px}\n'
            '.grid>section:nth-child(1){min-height:560px}\n'
            '.grid>section:nth-child(2){max-height:420px;overflow-y:auto}\n'
            '@media(max-width:1280px){.grid{grid-template-columns:repeat(2,minmax(0,1fr))}'
            '.grid>section:nth-child(1){min-height:0}.grid>section:nth-child(2){max-height:none;overflow:visible}}\n'
            '@media(max-width:900px){.grid{grid-template-columns:1fr}}')

import re
h2, n = re.subn(r'\.grid\{display:grid;grid-template-columns:[^}]*\}\n(?:\.grid>section:nth-child\(1\)\{[^}]*\}\n)?(?:\.grid>section:nth-child\(2\)\{[^}]*\}\n)?@media\(max-width:1280px\)\{\.grid\{[^}]*\}\}\n@media\(max-width:900px\)\{\.grid\{[^}]*\}\}',
                lambda m: NEW_GRID, h, count=1)
if n == 0 and NEW_GRID not in h:
    raise SystemExit('找不到 .grid CSS 块')
open(HTML, 'w', encoding='utf-8').write(h2)
print('ok, replaced=%d' % n)
