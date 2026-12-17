# -*- coding: utf-8 -*-
"""把从 217.8 万句语料学出的四类词库（dims_library.js -> window.DIM4）接入 lab3.html：
   1) 引入脚本 dims_library.js
   2) 注入 ENH:DIM4 块：封装 emo/verbs/space/time 访问器；把学到的情感词并入 PROV_DIM.emo
   3) 改写 provAnalyze / provInsight / cfDims 里四处固定小词表为 DIM4 的访问器
   幂等。"""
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


# 1) 引入脚本
apply('script标签',
      '<script src="poem_lib.js"></script>\n<script src="theme_library.js"></script>',
      '<script src="poem_lib.js"></script>\n<script src="theme_library.js"></script>\n<script src="dims_library.js"></script>')

# 2) 注入 DIM4 块（放在 ENH:CF-END 之后、buildSelects 之前）
DIM4_BLOCK = r"""/* ENH:DIM4-BEGIN */
/* 四类词库（情感/动态/空间/时间）访问器：数据来自 tools/learn_dims.js 从 217.8 万句语料学出的 dims_library.js */
window.__DIM4__={
  emo:function(m){return (window.DIM4&&window.DIM4.emo&&window.DIM4.emo[m])||[];},
  space:function(){var s=(typeof SPACE!=='undefined'?SPACE.slice():[]);((window.DIM4&&window.DIM4.space)||[]).forEach(function(w){if(s.indexOf(w)<0)s.push(w);});return s;},
  time:function(){var s=(typeof TIME!=='undefined'?TIME.slice():[]);((window.DIM4&&window.DIM4.time)||[]).forEach(function(w){if(s.indexOf(w)<0)s.push(w);});return s;},
  verbs:function(){var D=window.DIM4||{};var s=(D.verbsWord||[]).concat((D.verbsChar||[]).map(function(c){return c;}));return s.length?s:((typeof V2!=='undefined')?V2:[]);}
};
if(window.DIM4&&window.DIM4.emoAll&&typeof PROV_DIM!=='undefined'&&PROV_DIM.emo){
  for(var __di=0;__di<window.DIM4.emoAll.length;__di++){
    var __dw=window.DIM4.emoAll[__di];
    if(PROV_DIM.emo.indexOf(__dw)<0)PROV_DIM.emo.push(__dw);
  }
}
/* ENH:DIM4-END */
"""
apply('DIM4块',
      "/* ENH:CF-END */\n\n\n\n\nbuildSelects();",
      "/* ENH:CF-END */\n" + DIM4_BLOCK + "\nbuildSelects();",
      marker='/* ENH:DIM4-BEGIN */')

# 3) provAnalyze 四处固定词表 -> 访问器
apply('provAnalyze情感词',
      "M.v.concat(M.a,M.t).forEach(function(w){if(line.indexOf(w)>=0)moodWords[w]=(moodWords[w]||0)+1;});",
      "(window.__DIM4__?window.__DIM4__.emo(mood):[]).concat(M.v,M.a,M.t).forEach(function(w){if(line.indexOf(w)>=0)moodWords[w]=(moodWords[w]||0)+1;});")
apply('provAnalyze动态词',
      "V2.forEach(function(w){if(line.indexOf(w)>=0)verbs[w]=(verbs[w]||0)+1;});",
      "(window.__DIM4__?window.__DIM4__.verbs():V2).forEach(function(w){if(line.indexOf(w)>=0)verbs[w]=(verbs[w]||0)+1;});")
apply('provAnalyze空间',
      "SPACE.forEach(function(w){if(line.indexOf(w)>=0)space.push(w);});",
      "(window.__DIM4__?window.__DIM4__.space():SPACE).forEach(function(w){if(line.indexOf(w)>=0)space.push(w);});")
apply('provAnalyze时间',
      "TIME.forEach(function(w){if(line.indexOf(w)>=0)time.push(w);});",
      "(window.__DIM4__?window.__DIM4__.time():TIME).forEach(function(w){if(line.indexOf(w)>=0)time.push(w);});")

# 4) provInsight 的起句时空判断
apply('provInsight空间',
      "var fSpace=SPACE.filter(function(w){return first.indexOf(w)>=0;});",
      "var fSpace=(window.__DIM4__?window.__DIM4__.space():SPACE).filter(function(w){return first.indexOf(w)>=0;});")
apply('provInsight时间',
      "var fTime=TIME.filter(function(w){return first.indexOf(w)>=0;});",
      "var fTime=(window.__DIM4__?window.__DIM4__.time():TIME).filter(function(w){return first.indexOf(w)>=0;});")

# 5) cfDims 章法维度的时空
apply('cfDims时空',
      "var st=0,SP=(typeof SPACE!=='undefined'?SPACE:[]),TM=(typeof TIME!=='undefined'?TIME:[]);",
      "var st=0,SP=((window.__DIM4__&&window.__DIM4__.space)||function(){return (typeof SPACE!=='undefined'?SPACE:[]);})(),TM=((window.__DIM4__&&window.__DIM4__.time)||function(){return (typeof TIME!=='undefined'?TIME:[]);})();")

open(HTML, 'w', encoding='utf-8').write(h)
print('done')
