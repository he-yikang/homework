# -*- coding: utf-8 -*-
"""放行地名主题进诗境推演台，并在 cfOptions / cfApply / cfRefine 三处保护地名句：
   地名主题下，含地名原字/古称的句子只能换成同样含地名的候选，且替换后全诗至少保留一句地名。"""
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


# 1) cfBuild：删掉硬拦截，记录 CF.place
apply('cfBuild放行地名',
      """  var PH=window.__PLACE__;
  if(PH&&typeof PH.placeOf==='function'&&PH.placeOf(theme)){cfStatus('地名主题由专用守卫处理，推演台暂不介入；换个非地名主题试试。');return false;}
  CF.poem=p;CF.base=p.lines.slice();CF.path=[];""",
      """  var PH=window.__PLACE__;
  CF.place=(PH&&typeof PH.placeOf==='function')?PH.placeOf(theme):null;
  CF.poem=p;CF.base=p.lines.slice();CF.path=[];""")

# 2) CF 状态加 place 字段
apply('CF.place字段',
      "var CF={on:false,poem:null,base:null,slots:[],path:[],sel:0,want:[],tw:[],tc:{},mood:'jing',lens:[],strict:true};",
      "var CF={on:false,poem:null,base:null,slots:[],path:[],sel:0,want:[],tw:[],tc:{},mood:'jing',lens:[],strict:true,place:null};")

# 3) cfOptions：地名主题下，含地名句的备选必须也含地名
apply('cfOptions保护地名',
      """  /* 用原 plScore 排序，取最高分若干 */
  var prev=i>0?CF.poem.lines[i-1]:null;""",
      """  /* 地名主题：含地名原字/古称的句子，只换给同样含地名的候选 */
  if(CF.place&&window.__PLACE__){
    var phc=window.__PLACE__;
    if(phc.hit(CF.place,cur)) found=found.filter(function(s){return phc.hit(CF.place,s);});
  }
  /* 用原 plScore 排序，取最高分若干 */
  var prev=i>0?CF.poem.lines[i-1]:null;""")

# 4) cfApply：替换后全诗必须仍至少一句含地名
apply('cfApply保护地名',
      """  if(CF.strict&&typeof dupBad==='function'&&dupBad(s,others).length){cfStatus('该备选会引入重字，未替换。');return;}
  var before=cfCurDims(i),from=CF.poem.lines[i];""",
      """  if(CF.strict&&typeof dupBad==='function'&&dupBad(s,others).length){cfStatus('该备选会引入重字，未替换。');return;}
  if(CF.place&&window.__PLACE__){
    var pha=window.__PLACE__,okp=pha.hit(CF.place,s);
    for(var pj=0;pj<CF.poem.lines.length&&!okp;pj++)if(pj!==i&&pha.hit(CF.place,CF.poem.lines[pj]))okp=true;
    if(!okp){cfStatus('地名主题下全诗须保留地名句，该备选不含地名，未替换。');return;}
  }
  var before=cfCurDims(i),from=CF.poem.lines[i];""")

# 5) cfRefine：同样保护地名
apply('cfRefine保护地名',
      """      if(CF.strict&&typeof dupBad==='function'&&dupBad(s,others).length)continue;
      var d=cfDims(s,prevOf(i),i===0,i===CF.lens.length-1);""",
      """      if(CF.strict&&typeof dupBad==='function'&&dupBad(s,others).length)continue;
      if(CF.place&&window.__PLACE__){
        var phr=window.__PLACE__,okr=phr.hit(CF.place,s);
        for(var pj2=0;pj2<CF.poem.lines.length&&!okr;pj2++)if(pj2!==i&&phr.hit(CF.place,CF.poem.lines[pj2]))okr=true;
        if(!okr)continue;
      }
      var d=cfDims(s,prevOf(i),i===0,i===CF.lens.length-1);""")

open(HTML, 'w', encoding='utf-8').write(h)
print('done')
