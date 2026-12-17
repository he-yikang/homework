# -*- coding: utf-8 -*-
"""lab3 三处调整（幂等）：
   1) 第③区标题「人工智能诗人」→「主诗台」（不动教材第30章名等其它引用）
   2) ②叙事情境诗会生成后自动送入③主诗台，删除「送入」按钮与事件绑定
   3) ①②③ 三列等高（stretch + 统一 min-height，取消②压矮滚动）
"""
import os

BASE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(BASE)
HTML = os.path.join(REPO, 'lab3.html')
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


# 1) 第③区标题改名
apply('标题改名',
      '<h2>③ 人工智能诗人 <span style="font-size:11px;color:var(--gold);font-weight:400" id="poemFormTag">— 生成的诗</span></h2>',
      '<h2>③ 主诗台 <span style="font-size:11px;color:var(--gold);font-weight:400" id="poemFormTag">— 生成的诗</span></h2>')

# 2a) ②生成后自动送入③（在 partyRender 末尾，基于旧的 partyMeta 行插入）
OLD_META = "  $('partyMeta').textContent=(mode==='ai'?'AI 结构化情境提示 · ':'离线真实语料重装 · ')+p.formName+' · '+p.moodName+' · 种子 '+PARTY_STATE.seed.toString(16).slice(0,6)+' · 已送入本区，可点「送入第 ③ 区主诗台」';\n}"
AUTOSEND = ("  /* ②生成后自动送入③主诗台，无需再点按钮 */\n"
            "  state.poem=p;state.keys=keys.slice();state.seed=PARTY_STATE.seed;state.mood=PARTY_STATE.mood;\n"
            "  renderPoem(p);\n"
            "  if(window.ENH)window.ENH.unlock('poet');\n")
apply('②自动送入', OLD_META, OLD_META[:-1] + AUTOSEND + '}',
      marker='/* ②生成后自动送入③主诗台')

# 2b) partyMeta 文案更新
apply('partyMeta文案',
      " · 已送入本区，可点「送入第 ③ 区主诗台」';",
      " · 已自动送入 ③ 主诗台';")

# 2c) 删除「送入」按钮（保留生成按钮并改文案）
apply('删除送入按钮',
      '''        <div class="row no-print" style="margin:0">
          <button class="btn sm primary" id="partyGen">✦ 按情境写诗</button>
          <button class="btn sm" id="partyToMain">↗ 送入第 ③ 区主诗台</button>
        </div>''',
      '''        <div class="row no-print" style="margin:0">
          <button class="btn sm primary" id="partyGen">✦ 按情境写诗并送入主诗台</button>
        </div>''')

# 2d) 删除 partyToMain 事件绑定
apply('删除送入事件',
      """$('partyToMain').addEventListener('click',function(){
  var p=PARTY_STATE.poem;if(!p){toast('请先在上方写一首情境诗');return;}
  state.poem=p;state.keys=PARTY_STATE.keys.slice();state.seed=PARTY_STATE.seed;state.mood=PARTY_STATE.mood;
  renderPoem(p);
  if(window.ENH)window.ENH.unlock('poet');
  toast('已送入第 ③ 区，可继续复制或收藏');
});
""", '')

# 2e) 占位文案顺带同步
apply('主诗台占位',
      '点击左侧「生成诗」<br>这里会出现一首为你而作的诗',
      '点击「生成诗」或「按情境写诗」<br>这里会出现一首为你而作的诗')
apply('情境输出提示',
      '<div class="paper-poem" id="partyOut"><em>先设定情境，再点「按情境写诗」。</em></div>',
      '<div class="paper-poem" id="partyOut"><em>先设定情境，再点「按情境写诗」，作品会自动出现在主诗台。</em></div>')

# 3) 三列等高
apply('等高CSS',
      """.grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;align-items:start;margin-top:18px}
.grid>section:nth-child(1){min-height:560px}
.grid>section:nth-child(2){max-height:420px;overflow-y:auto}
@media(max-width:1280px){.grid{grid-template-columns:repeat(2,minmax(0,1fr))}.grid>section:nth-child(1){min-height:0}.grid>section:nth-child(2){max-height:none;overflow:visible}}""",
      """.grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;align-items:stretch;margin-top:18px}
.grid>section{min-height:560px}
@media(max-width:1280px){.grid{grid-template-columns:repeat(2,minmax(0,1fr))}.grid>section{min-height:0}}""")

open(HTML, 'w', encoding='utf-8').write(h)
print('done')
