# -*- coding: utf-8 -*-
"""删去作业 3 报告页的第五节「五、我的判断、走过的弯路与尚未解决的问题」整节，
   并清理指向 #think 的导航、目录、正文引用与全站导览条目。"""
import os, re, glob

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(REPO, 'homework3.html')
h = open(P, encoding='utf-8').read()

# 1) 删除整节（含 CTA 卡片）
start = h.find('    <section class="card" id="think">')
end = h.find('    <div class="footer" style="margin-top:26px;')
if start < 0 or end < 0 or end <= start:
    raise SystemExit('找不到第五节边界 start=%s end=%s' % (start, end))
h = h[:start] + h[end:]
print('removed section bytes:', end - start)

# 2) 顶部/页内导航
h = h.replace('<a href="#think">判断</a>', '')
h = re.sub(r'\n\s*<a href="#think">五、[^<]*</a>', '', h, count=1)

# 3) 正文里的「见第五节」引用
h = h.replace('AI 生成作品的版权归属也是真实争议——见第五节。', 'AI 生成作品的版权归属也是真实争议。')

open(P, 'w', encoding='utf-8').write(h)
print('homework3 cleaned; #think remaining:', h.count('#think'), 'id="think" remaining:', h.count('id="think"'))

# 4) 全站导览里属于作业 3 的那一步
for f in glob.glob(os.path.join(REPO, '*.html')):
    s = open(f, encoding='utf-8').read()
    o = s
    s = re.sub(r"\n\s*\{t:'判断、走过的弯路与未解决的问题',d:'[^']*',s:'#think'\},", '', s)
    if s != o:
        open(f, 'w', encoding='utf-8').write(s)
        print('tour cleaned:', os.path.basename(f))
