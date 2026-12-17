# -*- coding: utf-8 -*-
"""出处守卫注入（幂等）：
  1) 引入 prov_keys.js
  2) ④来源与赏析删掉「选第②区/第③区」下拉，provPoem 直接取 state.poem
  3) 在脚本末尾、buildSelects 之前注入/更新 ENH:PV-GUARD 块（内容读自 pv_block.js）
     每首离线诗满足：≥2 句「引用或化用」，且不得全是引用。"""
import os, re, shutil

BASE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(BASE)
HTML = os.path.join(REPO, 'lab3.html')
BLOCK = open(os.path.join(BASE, 'pv_block.js'), encoding='utf-8').read().rstrip('\n') + '\n'
h = open(HTML, encoding='utf-8').read()


def apply(label, old, new, marker=None):
    global h
    if marker and marker in h:
        print('already:', label); return
    if old in h:
        h = h.replace(old, new, 1); print('changed:', label); return
    if new in h:
        print('already(new):', label); return
    raise SystemExit('anchor not found: ' + label)


# 1) prov_keys.js
apply('prov_keys脚本',
      '<script src="honglou_lib.js"></script>',
      '<script src="honglou_lib.js"></script>\n<script src="prov_keys.js"></script>')

# 2) 删下拉
apply('删provPick下拉',
      '''      <select id="provPick" class="enh-in" style="width:auto;min-width:190px">
        <option value="main">第 ③ 区 · 主诗台的诗</option>
        <option value="party">第 ② 区 · 情境诗会的诗</option>
      </select>
''', '')

apply('provPoem简化',
      """function provPoem(){
  var w=$('provPick').value;
  if(w==='party')return PARTY_STATE.poem;
  if(w==='block')return BLOCK.poem||PARTY_STATE.poem;
  return state.poem||PARTY_STATE.poem||BLOCK.poem;
}""",
      """function provPoem(){
  /* ② 情境诗会生成后已自动进 ③ 主诗台，这里只看主诗台当前这首诗，不再分②/③ */
  return state.poem||null;
}""")

# 3) 注入/更新 PV 守卫块
pat = re.compile(r'/\* ENH:PV-GUARD-BEGIN \*/[\s\S]*?/\* ENH:PV-GUARD-END \*/')
if pat.search(h):
    h = pat.sub(lambda m: BLOCK.rstrip('\n'), h, count=1)
    print('updated: PV守卫块')
else:
    anchor = "/* ENH:HONGLOU-END */\n\nbuildSelects();"
    if anchor not in h:
        raise SystemExit('找不到 HONGLOU-END/buildSelects 锚点')
    h = h.replace(anchor, "/* ENH:HONGLOU-END */\n" + BLOCK + "\nbuildSelects();", 1)
    print('changed: PV守卫块')

open(HTML, 'w', encoding='utf-8').write(h)
print('done')
