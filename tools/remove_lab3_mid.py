# -*- coding: utf-8 -*-
"""删除 lab3.html 的 ③⑤⑥⑦ 四个辅助面板，保留诗歌展示区，
   ④⑧⑨⑩⑪ 顺延为 ③④⑤⑥⑦；JS 加空值保护；同步全站引用。幂等。"""
import os, re

BASE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.join(os.path.dirname(BASE), 'homework_repo')
HTML = os.path.join(REPO, 'lab3.html')

h = open(HTML, encoding='utf-8').read()
orig = h

# ---------- 1) 删除四个 section（含前导注释） ----------
def cut(start_comment, end_marker):
    global h
    i = h.find(start_comment)
    if i < 0:
        return False
    j = h.find(end_marker, i)
    if j < 0:
        raise SystemExit('找不到区块结束标记: ' + end_marker)
    h = h[:i] + h[j + len(end_marker):]
    return True

cut('      <!-- 情感基调：按 MOOD 真实词库 -->', '      </section>\n')
cut('    <!-- 意象速查：点击填入主题 -->', '    </section>\n')
cut('    <!-- 格律速查：用真实 FORMS 数据列出各诗体句数字数 -->', '    </section>\n')
cut('    <!-- 教材对照 -->', '    </section>\n')

# ---------- 2) JS 空值保护 ----------
# 三个渲染函数：元素不存在直接 return
h = h.replace("function renderImgRef(){\n  $('imgRefGrid').innerHTML=",
              "function renderImgRef(){\n  if(!$('imgRefGrid'))return;\n  $('imgRefGrid').innerHTML=", 1)
h = h.replace("  $('meterGrid').innerHTML=html;",
              "  if(!$('meterGrid'))return;\n  $('meterGrid').innerHTML=html;", 1)
h = h.replace("function renderMoodAtlas(){\n  $('moodAtlasGrid').innerHTML=",
              "function renderMoodAtlas(){\n  if(!$('moodAtlasGrid'))return;\n  $('moodAtlasGrid').innerHTML=", 1)
# 三个事件绑定：用 with 元素判空包裹（用 IIFE 包装整条语句，逐条精确替换）
bindings = [
    ("$('meterGrid').addEventListener('click',function(e){\n  var c=e.target.closest('[data-fid]');if(c)applyForm(c.getAttribute('data-fid'));\n});",
     "(function(){var g=$('meterGrid');if(!g)return;g.addEventListener('click',function(e){\n  var c=e.target.closest('[data-fid]');if(c)applyForm(c.getAttribute('data-fid'));\n});})();"),
    ("$('meterGrid').addEventListener('keydown',function(e){\n  if(e.key==='Enter'||e.key===' '){var c=e.target.closest('[data-fid]');if(c){e.preventDefault();applyForm(c.getAttribute('data-fid'));}}\n});",
     "(function(){var g=$('meterGrid');if(!g)return;g.addEventListener('keydown',function(e){\n  if(e.key==='Enter'||e.key===' '){var c=e.target.closest('[data-fid]');if(c){e.preventDefault();applyForm(c.getAttribute('data-fid'));}}\n});})();"),
    ("$('moodAtlasGrid').addEventListener('click',function(e){\n  var b=e.target.closest('[data-mood]');if(b)applyMood(b.getAttribute('data-mood'));\n});",
     "(function(){var g=$('moodAtlasGrid');if(!g)return;g.addEventListener('click',function(e){\n  var b=e.target.closest('[data-mood]');if(b)applyMood(b.getAttribute('data-mood'));\n});})();"),
    ("$('imgRefGrid').addEventListener('click',function(e){\n  var b=e.target.closest('[data-im]');if(b)fillImagery(b.getAttribute('data-im'));\n});",
     "(function(){var g=$('imgRefGrid');if(!g)return;g.addEventListener('click',function(e){\n  var b=e.target.closest('[data-im]');if(b)fillImagery(b.getAttribute('data-im'));\n});})();"),
]
for old, new in bindings:
    if old not in h:
        print('  警告：事件绑定未匹配（可忽略，若已删除）:', old[:42])
    h = h.replace(old, new, 1)

# ---------- 3) 重编号 ----------
# 标题：从大到小替换避免连锁
# 一次性映射：原 ④→③、⑧→④、⑨→⑤、⑩→⑥、⑪→⑦（避免循环连锁）
_h2map = {'④':'③','⑧':'④','⑨':'⑤','⑩':'⑥','⑪':'⑦'}
def repl_h2(m):
    return '<h2>' + _h2map.get(m.group(1), m.group(1)) + ' '
h = re.sub(r'<h2>([④⑧⑨⑩⑪]) ', repl_h2, h)
# 文案「第 X 区」：一次性映射避免连锁（先占位）
mapping = {'④': '③', '⑧': '④', '⑨': '⑤', '⑩': '⑥', '⑪': '⑦'}
def repl_zone(m):
    return '第 ' + mapping.get(m.group(1), m.group(1)) + ' 区'
h = re.sub(r'第 ([④⑧⑨⑩⑪]) 区', repl_zone, h)

# ---------- 4) 同步 homework3.html ----------
hw3 = os.path.join(REPO, 'homework3.html')
if os.path.exists(hw3):
    s = open(hw3, encoding='utf-8').read()
    s2 = s.replace('第 ⑧ 区', '第 ④ 区')
    if s2 != s:
        open(hw3, 'w', encoding='utf-8').write(s2)

open(HTML, 'w', encoding='utf-8').write(h)
print('lab3.html %d -> %d bytes' % (len(orig), len(h)))
