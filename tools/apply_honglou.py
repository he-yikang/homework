# -*- coding: utf-8 -*-
"""把已录入并学习的《红楼梦》诗词库接入 lab3：
   1) 引入 honglou_lib.js
   2) 注入 ENH:HONGLOU 块：用学到的意象/高频词更新 PARTY_PERSONAE（黛玉/宝玉/宝钗/探春/湘云）的 keys 与描述，并新增史湘云
   3) 下拉框加史湘云选项；诚实边界文案改为「已录入学习 76 首（674 句）…仍无蔡义江评点/论文 160 标注集」
   幂等。"""
import os, json

BASE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(BASE)
HTML = os.path.join(REPO, 'lab3.html')
h = open(HTML, encoding='utf-8').read()
HL = json.load(open(os.path.join(REPO, 'tools', 'honglou_poems.json'), encoding='utf-8'))
n_poems = len(HL['poems']); n_lines = sum(len(p['lines']) for p in HL['poems'])


def apply(label, old, new, marker=None):
    global h
    if marker and marker in h:
        print('already:', label); return
    if old in h:
        h = h.replace(old, new, 1); print('changed:', label); return
    if new in h:
        print('already(new):', label); return
    raise SystemExit('anchor not found: ' + label)


# 1) 引入脚本
apply('honglou脚本',
      '<script src="dims_library.js"></script>',
      '<script src="dims_library.js"></script>\n<script src="honglou_lib.js"></script>')

# 2) 下拉框加史湘云
apply('湘云选项',
      '          <option value="tanchun">探春 · 开阔明决，多用远帆、云天、疏星</option>',
      '          <option value="tanchun">探春 · 开阔明决，多用远帆、云天、疏星</option>\n          <option value="xiangyun">史湘云 · 豪爽阔大，多用秋光、霜月、菊篱</option>')

# 3) 注入 ENH:HONGLOU 块（接在 ENH:DIM4-END 后）
HONGLOU_BLOCK = r"""/* ENH:HONGLOU-BEGIN */
/* 从公开来源录入并学习的《红楼梦》诗词（honglou_lib.js -> window.HONGLOU）：
   用其统计出的意象与高频词覆盖叙事情境诗会的人物口吻（数据驱动，非手写关键词） */
(function(){
  var HL=window.HONGLOU;if(!HL||!HL.personas||typeof PARTY_PERSONAE==='undefined')return;
  var moodMap={daiyu:'bei',baoyu:'xi',baochai:'you',tanchun:'zhuang',xiangyun:'xi'};
  var label={daiyu:'林黛玉',baoyu:'贾宝玉',baochai:'薛宝钗',tanchun:'探春',xiangyun:'史湘云'};
  for(var k in HL.personas){
    var s=HL.personas[k];if(!s||!s.imgs||!s.imgs.length)continue;
    var keys=s.imgs.slice(0,5);
    var extra='';if(s.words&&s.words.length)extra='（据红楼梦 '+s.poems+' 首诗词：'+s.words.slice(0,5).join('、')+'）';
    if(PARTY_PERSONAE[k]){
      PARTY_PERSONAE[k].keys=keys;
      PARTY_PERSONAE[k].desc=label[k]+' · 依《红楼梦》'+s.poems+' 首诗词统计的意象与用词'+extra;
    }else{
      PARTY_PERSONAE[k]={n:label[k],keys:keys,v:'',mood:moodMap[k]||'jing',desc:label[k]+' · 依《红楼梦》'+s.poems+' 首诗词统计的意象与用词'+extra};
    }
  }
})();
/* ENH:HONGLOU-END */
"""
apply('HONGLOU块',
      "/* ENH:DIM4-END */\n",
      "/* ENH:DIM4-END */\n" + HONGLOU_BLOCK,
      marker='/* ENH:HONGLOU-BEGIN */')

# 4) 诚实边界文案更新
OLD_NOTE = '<div class="notice" style="margin-top:12px">诚实边界：本站<b style="color:#c4a4f8">没有《红楼梦》160 首原诗及专家评点语料</b>，人物口吻是关键词化的风格设定，不等于论文的人物角色条件；论文评测的 12 个模型、1920 首输出与 160 条情境均为原文数据，不代表本站实测。</div>'
NEW_NOTE = ('<div class="notice" style="margin-top:12px">已学习《红楼梦》诗词：本站从公开来源（人民日报客户端《〈红楼梦〉诗词合集》）逐字录入并学习了 '
            '<b style="color:#c4a4f8">%d 首 / %d 句</b>，人物口吻的意象与用词由这些原文统计得出（见 honglou_lib.js）。'
            '诚实边界：仍未获得论文 Honglou-Poem 的 160 首标注集与蔡义江专家评点语料，人物口吻不等于论文的人物角色条件；论文评测的 12 个模型、1920 首输出与 160 条情境均为原文数据，不代表本站实测。</div>') % (n_poems, n_lines)
apply('边界文案', OLD_NOTE, NEW_NOTE)

open(HTML, 'w', encoding='utf-8').write(h)
print('done')
