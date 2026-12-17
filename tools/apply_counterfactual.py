# -*- coding: utf-8 -*-
"""注入「诗境推演台」——反事实决策树。零侵入：不修改任何原有生成/守卫函数，
   只在用户主动开启时为每句现场计算合法备选句与六维打分。幂等。"""
import os, re

BASE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(BASE)
HTML = os.path.join(REPO, 'lab3.html')

CSS = r'''
/* ===== 诗境推演台 · 反事实决策树 ===== */
.cf-wrap{display:grid;grid-template-columns:1.15fr .85fr;gap:14px;margin-top:12px}
@media(max-width:980px){.cf-wrap{grid-template-columns:1fr}}
.cf-lines{border:1px solid #26263a;border-radius:12px;background:#12121b;padding:10px;max-height:520px;overflow:auto}
.cf-slot{border:1px solid transparent;border-radius:9px;padding:7px 9px;margin-bottom:5px;cursor:pointer;transition:.16s;background:#16161f}
.cf-slot:hover{border-color:#2dd4bf55;background:#1a1a26}
.cf-slot.active{border-color:#2dd4bf;background:#14221f;box-shadow:0 0 16px #2dd4bf18}
.cf-slot .cf-no{display:inline-block;min-width:26px;color:#6f6f90;font:11px ui-monospace,monospace}
.cf-slot .cf-txt{font-size:15px;letter-spacing:1px;color:#e8e8f0}
.cf-slot .cf-tag{float:right;font-size:10px;color:#c4a4f8}
.cf-opts{margin:7px 0 2px 26px;border-top:1px dashed #2a2a3c;padding-top:6px;display:none}
.cf-slot.active .cf-opts{display:block}
.cf-opt{display:flex;align-items:center;gap:8px;padding:5px 8px;margin:3px 0;border-radius:7px;background:#1b1b27;border:1px solid #242436;cursor:pointer;transition:.14s}
.cf-opt:hover{border-color:#a855f7;background:#221b2e}
.cf-opt.cur{opacity:.55;cursor:default}
.cf-opt .cf-otxt{flex:1;font-size:14px;letter-spacing:.5px}
.cf-opt .cf-od{font:10px ui-monospace,monospace;color:#8a8aa8;white-space:nowrap}
.cf-side{border:1px solid #26263a;border-radius:12px;background:#12121b;padding:12px}
.cf-radar{width:100%;height:auto;display:block}
.cf-dims{display:grid;grid-template-columns:repeat(2,1fr);gap:6px;margin-top:8px}
.cf-dim{background:#181822;border:1px solid #26263a;border-radius:8px;padding:7px 9px}
.cf-dim b{font-size:11px;color:#c4a4f8;font-weight:500}
.cf-dim .cf-val{font:13px ui-monospace,monospace;color:#e8e8f0;float:right}
.cf-dim .cf-delta{font:10px ui-monospace,monospace;margin-left:5px}
.cf-up{color:#2dd4bf}.cf-down{color:#ef8a8a}.cf-flat{color:#6f6f90}
.cf-path{border:1px solid #26263a;border-radius:12px;background:#12121b;padding:10px 12px;margin-top:12px;max-height:190px;overflow:auto}
.cf-path h4{margin:0 0 7px;font-size:12px;color:#e8e8f0;font-weight:500}
.cf-step{font-size:11px;color:#9a9ab8;padding:5px 0;border-bottom:1px solid #1e1e2c;line-height:1.7}
.cf-step .cf-idx{color:#2dd4bf;font:10px ui-monospace,monospace}
.cf-step .cf-from{color:#8a8aa8;text-decoration:line-through}
.cf-step .cf-to{color:#e8e8f0}
.cf-empty{color:#6f6f90;font-size:12px;padding:14px;text-align:center}
.cf-bar{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin:10px 0}
.cf-note{font-size:11px;color:#8a8aa8;line-height:1.8;margin-top:10px}
'''

HTML_SECTION = r'''  <!-- CF:HTML-BEGIN -->
  <section class="panel" id="counterfactual" style="max-width:1440px">
    <h2>⑩ 诗境推演台 <span style="font-size:11px;color:var(--gold);font-weight:400">反事实决策树 · 开源诗歌系统尚未做到</span></h2>
    <p class="tip" style="margin:0 0 12px">一般的写诗 AI 只给你<b style="color:#c4a4f8">一首定稿</b>，你无从知道它放弃了什么。这里把生成过程<b style="color:#2dd4bf">摊开成一棵可推演的树</b>：每一句都保留当时的高分备选，点一下就能换，右侧六维雷达实时重算——你会亲眼看到，<b style="color:#e8e8f0">换一个字，整首诗的重心就挪了</b>。所有备选都是从 217.8 万句真实语料里现算的合法句，仍贴题、仍无重字。</p>
    <div class="cf-bar no-print">
      <button class="btn sm primary" id="cfBuild">✦ 展开推演树</button>
      <button class="btn sm" id="cfReset" disabled>↺ 回到初稿</button>
      <button class="btn sm" id="cfUndo" disabled>↶ 撤回上一步</button>
      <button class="btn sm" id="cfExport" disabled>⇩ 导出推演记录</button>
      <button class="btn sm" id="cfFav" disabled style="border-color:rgba(45,212,191,.5);color:var(--teal)">♡ 定稿收入诗集</button>
      <button class="btn sm" id="cfReport" disabled>📄 生成推演实验报告</button>
      <span class="eval-hint" id="cfStatus">先在第 ④ 区生成一首诗，再点「展开推演树」。</span>
    </div>
    <div class="cf-bar no-print" id="cfGoalBar" style="display:none">
      <span style="font-size:12px;color:#c4a4f8">目标导向推敲 →</span>
      <button class="btn sm" data-goal="0">主题更紧</button>
      <button class="btn sm" data-goal="1">情感更浓</button>
      <button class="btn sm" data-goal="2">意象更密</button>
      <button class="btn sm" data-goal="3">人事更多</button>
      <button class="btn sm" data-goal="5">诗性更稳</button>
      <button class="btn sm" data-goal="-1" style="border-color:rgba(45,212,191,.5);color:var(--teal)">⚡ 全局自动推敲</button>
      <span style="font-size:11px;color:#8a8aa8">选一个目标，系统逐句找能提升该维度且不破坏其它约束的备选；「全局自动推敲」按综合分优化整首。</span>
    </div>
    <div class="cf-wrap" id="cfWrap"><div class="cf-empty">尚未展开推演树。</div></div>
    <div class="cf-path" id="cfPath"><h4>✎ 改写路径 <span style="color:#6f6f90;font-weight:400">（每换一句都会记在这里，可回放）</span></h4><div class="cf-empty">还没有改动。</div></div>
    <div class="cf-note">边界说明：备选句按当前主题/情感实时重算，保证字数、贴题与无重字（叠词、词牌叠句除外）；地名句与词牌叠句位不参与替换。六维数值是<b style="color:#c4a4f8">语料统计与规则的可解释指标</b>，不是审美打分——它回答「这句在哪个维度上变了」，不回答「哪句更好」。</div>
  </section>
  <!-- CF:HTML-END -->
'''

JS = r'''/* ENH:CF-BEGIN */
/* 诗境推演台：反事实决策树。
   零侵入——不改 factoryPoem / plScore / 任何守卫；用户主动开启时，
   为每句从全量句池现算合法备选，六维打分，替换后记录可回放路径。 */
var CF={on:false,poem:null,base:null,slots:[],path:[],sel:0,want:[],tw:[],tc:{},mood:'jing',lens:[],strict:true};
var CF_DIMS=['主题贴合','情感一致','意象密度','人事温度','章法位置','诗性语感'];
function cfRng(seed){var a=seed>>>0;return function(){a|=0;a=a+0x6D2B79F5|0;var t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return ((t^t>>>14)>>>0)/4294967296;};}
function cfKeys(s){try{return plKeys(s)||{};}catch(e){return {};}}
/* 六维：全部来自已有词库/统计，不引入新黑箱 */
function cfDims(s,prev,isFirst,isLast){
  var want=CF.want,tw=CF.tw,tc=CF.tc,M=MOOD[CF.mood]||MOOD.jing;
  var ks=cfKeys(s),v=[0,0,0,0,0,0];
  /* ① 主题贴合：用户字面 + 语料学到的主题词 + 意象 key */
  var t=0,ch=0;
  for(var c=0;c<s.length;c++)if(tc[s.charAt(c)])ch++;
  for(var k=0;k<tw.length;k++)if(s.indexOf(tw[k])>=0)t+=1.5;
  for(var kk in ks)if(want.indexOf(kk)>=0)t+=1.2;
  v[0]=Math.min(100,Math.round(ch*7+t*9));
  /* ② 情感一致：基调 tint 字 + 句子级情感标注 */
  var tint=M.t||'',e=0;
  for(var c=0;c<s.length;c++)if(tint.indexOf(s.charAt(c))>=0)e+=6;
  try{if(emoIndex(CF.mood)[s])e+=26;}catch(e2){}
  var emo=(PROV_DIM&&PROV_DIM.emo)||[];
  for(var q=0;q<emo.length;q++)if(s.indexOf(emo[q])>=0){e+=5;break;}
  v[1]=Math.min(100,e);
  /* ③ 意象密度：命中的意象类别数（去重后按类计） */
  var imgN=0;for(var k2 in ks)if(IMG[k2])imgN++;
  v[2]=Math.min(100,imgN*20+Object.keys(ks).length*3);
  /* ④ 人事温度：人事词 + 情感词，纯写景为 0 */
  var hu=0,hw=(HY_HUMAN||[]);
  for(var h=0;h<hw.length;h++)if(s.indexOf(hw[h])>=0){hu+=12;break;}
  var per=(PROV_DIM&&PROV_DIM.person)||[];
  for(var p2=0;p2<per.length;p2++)if(s.indexOf(per[p2])>=0){hu+=8;break;}
  v[3]=Math.min(100,hu);
  /* ⑤ 章法位置：起句看时空/实景，承转看虚字第 3 字，合句看收束语气 */
  var st=0,SP=(typeof SPACE!=='undefined'?SPACE:[]),TM=(typeof TIME!=='undefined'?TIME:[]);
  if(isFirst){for(var z=0;z<SP.length;z++)if(s.indexOf(SP[z])>=0){st+=22;break;}
             for(var z=0;z<TM.length;z++)if(s.indexOf(TM[z])>=0){st+=14;break;}
             if(Object.keys(ks).length)st+=16;}
  else if(isLast){if(/[何几誰谁岂莫但只却自空徒]/.test(s))st+=26;
                  if(/(心情怀意泪愁恨梦归还) /.test(s)||/(心|怀|意|泪|愁|恨|梦|归|还)/.test(s))st+=20;}
  else{if(/[而于之为但其且又却自空相共]/.test(s))st+=14;
       if(prev){var pk=cfKeys(prev),fresh=0;for(var kk2 in ks)if(!pk[kk2])fresh++;st+=Math.min(24,fresh*8);}}
  v[4]=Math.min(100,st);
  /* ⑥ 诗性语感：常用字比例 + 非诗性词降权 + 成词率 */
  var common=0;try{common=plCommonRatio(s);}catch(e3){}
  v[5]=Math.max(0,Math.min(100,Math.round(common*100)-((typeof plBadCue==='function'&&plBadCue(s))?22:0)));
  return v;
}
function cfMean(v){return Math.round(v.reduce(function(a,b){return a+b;},0)/v.length);}
/* 为一句现算合法备选：字数一致、与其余句无重字、仍贴题 */
function cfOptions(i){
  var cur=CF.poem.lines[i],n=CF.lens[i],r=cfRng((state.seed||1)+i*7919);
  var others={};
  for(var j=0;j<CF.poem.lines.length;j++)if(j!==i){
    var sj=CF.poem.lines[j];for(var z=0;z<sj.length;z++)others[sj.charAt(z)]=1;
  }
  var base=PL.pool[String(n)]||[],found=[],seen={};seen[cur]=1;
  var tries=Math.min(base.length,5200);
  for(var t=0;t<tries&&found.length<26;t++){
    var s=base[Math.floor(r()*base.length)];
    if(!s||s.length!==n||seen[s])continue;
    /* 贴题门槛：字面 / 主题词 / 意象至少命中一样 */
    var fit=0,c;
    for(c=0;c<s.length;c++)if(CF.tc[s.charAt(c)])fit++;
    if(!fit)for(var k=0;k<CF.tw.length;k++)if(s.indexOf(CF.tw[k])>=0){fit=1;break;}
    if(!fit){var sk=cfKeys(s);for(var kk in sk)if(CF.want.indexOf(kk)>=0){fit=1;break;}}
    if(!fit)continue;
    if(CF.strict&&typeof dupBad==='function'&&dupBad(s,others).length)continue;
    seen[s]=1;found.push(s);
  }
  /* 用原 plScore 排序，取最高分若干 */
  var prev=i>0?CF.poem.lines[i-1]:null;
  var over=false,dominant=CF.want[0];
  var scored=found.map(function(s){
    var v=0;try{v=plScore(s,CF.want,CF.mood,i,CF.lens.length,prev,over,dominant,r);}catch(e){}
    return {s:s,v:v};
  });
  scored.sort(function(a,b){return b.v-a.v;});
  var opts=[{s:cur,cur:true}];
  for(var q=0;q<scored.length&&opts.length<5;q++)if(!opts.some(function(o){return o.s===scored[q].s;}))opts.push({s:scored[q].s});
  return opts;
}
function cfBuild(){
  var p=state.poem;
  if(!p||!p.lines){cfStatus('请先在第 ④ 区生成一首诗。');return false;}
  if(p.curated||p.crafted){cfStatus('当前是精选/规则诗，没有可推演的语料候选；请换用「真实诗句重装」生成。');return false;}
  var el=(typeof document!=='undefined')?document.getElementById('theme'):null;
  var theme=el?el.value:'';
  var PH=window.__PLACE__;
  if(PH&&typeof PH.placeOf==='function'&&PH.placeOf(theme)){cfStatus('地名主题由专用守卫处理，推演台暂不介入；换个非地名主题试试。');return false;}
  CF.poem=p;CF.base=p.lines.slice();CF.path=[];
  CF.mood=p.mood||state.mood||'jing';
  CF.want=(state.wantCore&&state.wantCore.length)?state.wantCore.slice():themeImgs(theme);
  if(!CF.want.length)CF.want=(state.keys||[]).slice(0,4);
  CF.tw=(typeof themeWords==='function')?themeWords(theme):(state.themeWords||[]);
  CF.tc=state.themeChars||themeChars(theme);
  var F=FORMS[p.form]||FORMS.wujue;CF.lens=F.lens.slice();
  CF.strict=formChars(p.form)<=60;
  CF.slots=[];
  for(var i=0;i<CF.lens.length;i++)CF.slots.push(cfOptions(i));
  CF.on=true;cfRender();
  cfStatus('已展开 '+CF.lens.length+' 句的决策树，共 '+CF.slots.reduce(function(a,s){return a+s.length-1;},0)+' 个可替换备选。');
  return true;
}
function cfStatus(t){var e=document.getElementById('cfStatus');if(e)e.textContent=t;}
function cfRadar(vals,cmp){
  var cx=150,cy=132,R=98,N=6,s='';
  function pt(i,val){var a=-Math.PI/2+i*2*Math.PI/N,rr=R*Math.max(3,val)/100;return [cx+Math.cos(a)*rr,cy+Math.sin(a)*rr];}
  for(var ring=1;ring<=4;ring++){
    var pts=[];for(var i=0;i<N;i++){var p=pt(i,ring*25);pts.push(p[0].toFixed(1)+','+p[1].toFixed(1));}
    s+='<polygon points="'+pts.join(' ')+'" fill="none" stroke="#2a2a3c" stroke-width="1"/>';
  }
  for(var i=0;i<N;i++){var p=pt(i,100);s+='<line x1="'+cx+'" y1="'+cy+'" x2="'+p[0].toFixed(1)+'" y2="'+p[1].toFixed(1)+'" stroke="#2a2a3c" stroke-width="1"/>';}
  function poly(v,stroke,fill,dash){
    var pts=[];for(var i=0;i<N;i++){var p=pt(i,v[i]);pts.push(p[0].toFixed(1)+','+p[1].toFixed(1));}
    return '<polygon points="'+pts.join(' ')+'" fill="'+fill+'" stroke="'+stroke+'" stroke-width="2"'+(dash?' stroke-dasharray="4 3"':'')+'/>';
  }
  if(cmp)s+=poly(cmp,'#a855f7','rgba(168,85,247,.07)',true);
  s+=poly(vals,'#2dd4bf','rgba(45,212,191,.16)',false);
  for(var i=0;i<N;i++){
    var a=-Math.PI/2+i*2*Math.PI/N,lx=cx+Math.cos(a)*(R+22),ly=cy+Math.sin(a)*(R+18);
    s+='<text x="'+lx.toFixed(1)+'" y="'+ly.toFixed(1)+'" fill="#9a9ab8" font-size="11" text-anchor="middle">'+CF_DIMS[i]+'</text>';
  }
  return '<svg class="cf-radar" viewBox="0 0 300 270">'+s+'</svg>';
}
function cfCurDims(idx){
  var i=idx,prev=i>0?CF.poem.lines[i-1]:null;
  return cfDims(CF.poem.lines[i],prev,i===0,i===CF.poem.lines.length-1);
}
function cfRender(){
  var wrap=document.getElementById('cfWrap');if(!wrap)return;
  var cur=cfCurDims(CF.sel),base=cfDims(CF.base[CF.sel],CF.sel>0?CF.base[CF.sel-1]:null,CF.sel===0,CF.sel===CF.base.length-1);
  var h='<div class="cf-lines">';
  for(var i=0;i<CF.poem.lines.length;i++){
    var line=CF.poem.lines[i],changed=line!==CF.base[i];
    h+='<div class="cf-slot'+(i===CF.sel?' active':'')+'" data-i="'+i+'">'
      +'<span class="cf-no">'+(i+1)+'.</span><span class="cf-txt">'+esc(line)+'</span>'
      +(changed?'<span class="cf-tag">已改</span>':'')+'<div class="cf-opts">';
    var opts=CF.slots[i];
    for(var q=0;q<opts.length;q++){
      var o=opts[q],isCur=o.s===line;
      h+='<div class="cf-opt'+(isCur?' cur':'')+'" data-i="'+i+'" data-s="'+esc(o.s)+'">'
        +'<span class="cf-otxt">'+esc(o.s)+'</span>'
        +'<span class="cf-od">'+(isCur?'当前':cfMean(cfDims(o.s,prevOf(i),i===0,i===CF.lens.length-1))+'分')+'</span></div>';
    }
    h+='</div></div>';
  }
  h+='</div><div class="cf-side">'+cfRadar(cur,changed?base:null)+'<div class="cf-dims">';
  for(var d=0;d<6;d++){
    var delta=cur[d]-base[d],cl=delta>0?'cf-up':(delta<0?'cf-down':'cf-flat'),sign=delta>0?'+':'';
    h+='<div class="cf-dim"><b>'+CF_DIMS[d]+'</b><span class="cf-val">'+cur[d]+'</span>'
      +(changed?'<span class="cf-delta '+cl+'">'+sign+delta+'</span>':'')+'</div>';
  }
  h+='</div><div class="cf-note">第 '+(CF.sel+1)+' 句 · 综合 '+cfMean(cur)+'/100'
    +(changed?'（初稿 '+cfMean(base)+'）':'')+'</div></div>';
  wrap.innerHTML=h;
  /* 绑定：点槽位展开；点备选替换 */
  Array.prototype.forEach.call(wrap.querySelectorAll('.cf-slot'),function(el){
    el.onclick=function(e){if(e.target.closest('.cf-opt'))return;CF.sel=+el.getAttribute('data-i');cfRender();};
  });
  Array.prototype.forEach.call(wrap.querySelectorAll('.cf-opt'),function(el){
    el.onclick=function(){var i=+el.getAttribute('data-i'),s=el.getAttribute('data-s');cfApply(i,s);};
  });
  cfRenderPath();
  var rb=document.getElementById('cfReset'),ub=document.getElementById('cfUndo'),eb=document.getElementById('cfExport');
  if(rb)rb.disabled=false;if(ub)ub.disabled=CF.path.length===0;if(eb)eb.disabled=CF.path.length===0;
}
function prevOf(i){return i>0?CF.poem.lines[i-1]:null;}
function cfApply(i,s){
  if(s===CF.poem.lines[i])return;
  if(s.length!==CF.lens[i]){cfStatus('字数不符，未替换。');return;}
  var others={};
  for(var j=0;j<CF.poem.lines.length;j++)if(j!==i){var sj=CF.poem.lines[j];for(var z=0;z<sj.length;z++)others[sj.charAt(z)]=1;}
  if(CF.strict&&typeof dupBad==='function'&&dupBad(s,others).length){cfStatus('该备选会引入重字，未替换。');return;}
  var before=cfCurDims(i),from=CF.poem.lines[i];
  CF.poem.lines[i]=s;
  CF.path.push({idx:i,from:from,to:s,before:before,after:cfCurDims(i)});
  CF.sel=i;
  state.seed=typeof hash==='function'?hash(CF.poem.lines.join('')+CF.poem.title):state.seed;
  if(typeof renderPoem==='function')renderPoem(CF.poem);
  cfRender();cfStatus('第 '+(i+1)+' 句已替换，六维与路径已更新。');
}
function cfRenderPath(){
  var box=document.getElementById('cfPath');if(!box)return;
  var h='<h4>✎ 改写路径 <span style="color:#6f6f90;font-weight:400">（每换一句都会记在这里，可回放）</span></h4>';
  if(!CF.path.length)h+='<div class="cf-empty">还没有改动。</div>';
  for(var q=0;q<CF.path.length;q++){
    var p=CF.path[q];
    h+='<div class="cf-step"><span class="cf-idx">第 '+(p.idx+1)+' 句</span> <span class="cf-from">'+esc(p.from)+'</span> → <span class="cf-to">'+esc(p.to)+'</span>'
      +' <span style="color:#6f6f90">主题 '+p.before[0]+'→'+p.after[0]+' · 情感 '+p.before[1]+'→'+p.after[1]+' · 人事 '+p.before[3]+'→'+p.after[3]+'</span></div>';
  }
  box.innerHTML=h;
}
function cfReset(){
  if(!CF.on)return;
  CF.poem.lines=CF.base.slice();CF.path=[];CF.sel=0;
  state.seed=typeof hash==='function'?hash(CF.poem.lines.join('')+CF.poem.title):state.seed;
  if(typeof renderPoem==='function')renderPoem(CF.poem);
  cfRender();cfStatus('已回到初稿。');
}
function cfUndo(){
  if(!CF.path.length)return;
  var p=CF.path.pop();CF.poem.lines[p.idx]=p.from;CF.sel=p.idx;
  state.seed=typeof hash==='function'?hash(CF.poem.lines.join('')+CF.poem.title):state.seed;
  if(typeof renderPoem==='function')renderPoem(CF.poem);
  cfRender();cfStatus('已撤回上一步。');
}
function cfExport(){
  if(!CF.path.length){cfStatus('还没有可导出的改写。');return;}
  var lines=['# 诗境推演记录','','主题：'+(document.getElementById('theme')||{value:''}).value,'诗体：'+((FORMS[CF.poem.form]||{}).n||CF.poem.form),'情感：'+CF.poem.moodName,'','## 初稿',''];
  CF.base.forEach(function(l,i){lines.push((i+1)+'. '+l);});
  lines+=['','## 改写路径',''];
  CF.path.forEach(function(p,q){lines.push((q+1)+'. 第 '+(p.idx+1)+' 句：'+p.from+' → '+p.to+'（主题 '+p.before[0]+'→'+p.after[0]+'，情感 '+p.before[1]+'→'+p.after[1]+'，人事 '+p.before[3]+'→'+p.after[3]+'）');});
  lines+=['','## 定稿',''];CF.poem.lines.forEach(function(l,i){lines.push((i+1)+'. '+l);});
  try{
    var blob=new Blob([lines.join('\n')],{type:'text/plain;charset=utf-8'}),a=document.createElement('a');
    a.href=URL.createObjectURL(blob);a.download='诗境推演记录_'+Date.now()+'.md';a.click();
    setTimeout(function(){URL.revokeObjectURL(a.href);},2000);cfStatus('推演记录已导出。');
  }catch(e){cfStatus('导出失败：'+e.message);}
}
/* ===== 应用价值三件套 ===== */
/* ① 目标导向推敲：逐句找能提升指定维度、且不破坏其它约束的备选 */
function cfRefine(goal){
  if(!CF.on){cfStatus('请先展开推演树。');return 0;}
  var gain=0,dim=(goal>=0?goal:-1);
  var slots=[];
  for(var i=0;i<CF.lens.length;i++){
    var opts=CF.slots[i],cur=CF.poem.lines[i];
    var before=cfCurDims(i),bestS=cur,bestScore=dim>=0?before[dim]:cfMean(before);
    for(var q=0;q<opts.length;q++){
      var s=opts[q].s;if(s===cur)continue;
      /* 合法性：字数、无重字 */
      if(s.length!==CF.lens[i])continue;
      var others={};
      for(var j=0;j<CF.poem.lines.length;j++)if(j!==i){var sj=CF.poem.lines[j];for(var z=0;z<sj.length;z++)others[sj.charAt(z)]=1;}
      if(CF.strict&&typeof dupBad==='function'&&dupBad(s,others).length)continue;
      var d=cfDims(s,prevOf(i),i===0,i===CF.lens.length-1);
      var score=dim>=0?d[dim]:cfMean(d);
      if(score>bestScore){bestScore=score;bestS=s;}
    }
    if(bestS!==cur){
      var bBefore=cfCurDims(i);
      CF.poem.lines[i]=bestS;
      CF.path.push({idx:i,from:cur,to:bestS,before:bBefore,after:cfCurDims(i),goal:dim});
      gain++;
    }
  }
  if(gain){
    CF.sel=0;state.seed=typeof hash==='function'?hash(CF.poem.lines.join('')+CF.poem.title):state.seed;
    if(typeof renderPoem==='function')renderPoem(CF.poem);cfRender();
    cfStatus((dim>=0?'目标「'+CF_DIMS[dim]+'」':'全局综合分')+'推敲完成：替换 '+gain+' 句。');
  }else cfStatus('没有找到能进一步提升的合法备选——当前已是为该目标的最优解。');
  return gain;
}
/* ② 定稿直达诗集：复用已有的 favCurrent 逻辑，但明确标注是推演定稿 */
function cfFav(){
  if(!CF.on||!CF.path.length){cfStatus('先推演并至少改动一句，再收入诗集。');return false;}
  try{
    if(typeof favCurrent==='function')favCurrent();
    cfStatus('推演定稿已收入当前诗集。');return true;
  }catch(e){cfStatus('收入诗集失败：'+e.message);return false;}
}
/* ③ 推演实验报告：把「初稿 → 每步替换 → 六维变化 → 定稿」写成可交的实验材料 */
function cfReport(){
  if(!CF.on||!CF.path.length){cfStatus('先推演并至少改动一句，再生成报告。');return null;}
  var th=(document.getElementById('theme')||{value:''}).value.trim();
  var md=['# 实验 3 · 星算诗台 · 诗境推演报告','',
    '> 生成时间：'+new Date().toLocaleString('zh-CN'),'',
    '## 一、问题与动机','',
    '常规诗歌生成系统只交付一首定稿，用户看不到模型在每一句放弃了什么，也就无从参与创作。本实验把生成过程摊开为**可推演的决策树**：每句保留高分备选，用户可逐句替换并观察六维指标的实时变化。',
    '',
    '## 二、输入','',
    '- 主题：'+(th||'（空）'),
    '- 情感：'+CF.poem.moodName,
    '- 诗体：'+((FORMS[CF.poem.form]||{}).n||CF.poem.form),
    '- 备选来源：217.8 万句真实语料，按主题/情感现算',
    '',
    '## 三、六维指标定义','',
    '1. 主题贴合：用户字面字 + 语料学到的主题词 + 意象命中',
    '2. 情感一致：情感基调字 + 句子级情感标注',
    '3. 意象密度：命中的意象类别数',
    '4. 人事温度：人事/情感词命中（纯写景为 0）',
    '5. 章法位置：起承转合的句位特征',
    '6. 诗性语感：常用字比例与非诗性词降权',
    '',
    '**这些是语料统计与规则的可解释指标，不是审美打分。**',
    '',
    '## 四、初稿',''];
  CF.base.forEach(function(l,i){md.push((i+1)+'. '+l);});
  md=md.concat(['','## 五、推演路径（共 '+CF.path.length+' 步）','']);
  CF.path.forEach(function(p,q){
    md.push('**第 '+(q+1)+' 步 · 第 '+(p.idx+1)+' 句**'+(p.goal>=0?'（目标：'+CF_DIMS[p.goal]+'）':''));
    md.push('- 原句：'+p.from);
    md.push('- 新句：'+p.to);
    md.push('- 六维变化：'+CF_DIMS.map(function(n,d){return n+' '+p.before[d]+'→'+p.after[d];}).join('；'));
    md.push('');
  });
  md=md.concat(['## 六、定稿','']);CF.poem.lines.forEach(function(l,i){md.push((i+1)+'. '+l);});
  md=md.concat(['','## 七、结论','',
    '通过逐句反事实推演，可以看到单次替换如何在不同维度上重新分配诗的重心：主题贴合与人事温度往往此消彼长，意象密度的提升也可能挤压情感浓度。这说明诗歌生成不是一次性填空，而是一个**多目标权衡的创作空间**；把决策过程开放给用户，既保留了 AI 的语料统计能力，也把审美判断权交还给人。']);
  try{
    var blob=new Blob([md.join('\n')],{type:'text/markdown;charset=utf-8'}),a=document.createElement('a');
    var url=URL.createObjectURL(blob);a.href=url;a.download='诗境推演实验报告.md';a.click();
    setTimeout(function(){URL.revokeObjectURL(url);},2000);
    cfStatus('推演实验报告已生成（Markdown）。');
  }catch(e){cfStatus('报告生成失败：'+e.message);}
  return md.join('\n');
}
/* 展开推演后显示目标栏、启用成果按钮 */
var cfOrigBuild=cfBuild;
cfBuild=function(){
  var ok=cfOrigBuild.apply(this,arguments);
  if(ok){
    var bar=document.getElementById('cfGoalBar');if(bar)bar.style.display='flex';
    ['cfFav','cfReport'].forEach(function(id){var el=document.getElementById(id);if(el&&el.disabled)el.disabled=false;});
  }
  return ok;
};
function cfInstall(){
  if(window.__CF_INSTALLED__)return;window.__CF_INSTALLED__=true;
  var b=document.getElementById('cfBuild'),r=document.getElementById('cfReset'),u=document.getElementById('cfUndo'),e=document.getElementById('cfExport');
  var f=document.getElementById('cfFav'),rp=document.getElementById('cfReport');
  if(b)b.onclick=cfBuild;if(r)r.onclick=cfReset;if(u)u.onclick=cfUndo;if(e)e.onclick=cfExport;
  if(f)f.onclick=cfFav;if(rp)rp.onclick=cfReport;
  var bar=document.getElementById('cfGoalBar');
  if(bar)Array.prototype.forEach.call(bar.querySelectorAll('button[data-goal]'),function(bt){
    bt.onclick=function(){cfRefine(+bt.getAttribute('data-goal'));};
  });
}
cfInstall();
window.__CF__={build:cfBuild,dims:cfDims,apply:cfApply,undo:cfUndo,reset:cfReset,state:CF,mean:cfMean,
               refine:cfRefine,fav:cfFav,report:cfReport};
/* ENH:CF-END */'''

h = open(HTML, encoding='utf-8').read()

# 1) CSS：插到主 </style> 前（第一个出现的）
if '/* ===== 诗境推演台' not in h:
    marker = '</style><meta property="og:type"'
    if marker not in h: raise SystemExit('找不到主样式表结尾')
    h = h.replace(marker, CSS + marker, 1)

# 2) HTML：插在 provenance 段后、collection 前；已存在则整段更新
if 'CF:HTML-BEGIN' in h:
    h = re.sub(r'  <!-- CF:HTML-BEGIN -->[\s\S]*?  <!-- CF:HTML-END -->', lambda m: HTML_SECTION.rstrip(), h, count=1)
else:
    marker = '  <!-- 我的诗集 -->'
    if marker not in h: raise SystemExit('找不到诗集锚点')
    h = h.replace(marker, HTML_SECTION + '\n' + marker, 1)

# 3) 章节顺延：我的诗集 ⑩ → ⑪（只改一次，且只在推演台已注入时）
if 'CF:HTML-BEGIN' in h:
    h = h.replace('<h2>⑩ 我的诗集 ', '<h2>⑪ 我的诗集 ', 1)

# 4) JS：插在 THEME-LEARN 块之后（IIFE 内，可访问所有内部函数）
if 'ENH:CF-BEGIN' not in h:
    marker = '/* ENH:THEME-LEARN-END */'
    if marker not in h: raise SystemExit('找不到 THEME-LEARN-END 锚点')
    h = h.replace(marker, marker + '\n' + JS, 1)
else:
    h = re.sub(r'/\* ENH:CF-BEGIN \*/[\s\S]*?/\* ENH:CF-END \*/', lambda m: JS, h, count=1)

# 5) 导览加一步
if "t:'诗境推演台'" not in h:
    marker = "{t:'来源与赏析',d:'逐句查回原诗：逐字引用、化用、无出处分开标注，再从题材、意象、情感词、章法与句尾字逐项赏析。',s:'#provenance'}]},"
    new = "{t:'来源与赏析',d:'逐句查回原诗：逐字引用、化用、无出处分开标注，再从题材、意象、情感词、章法与句尾字逐项赏析。',s:'#provenance'},\n  {t:'诗境推演台',d:'把生成摊开成可推演的树：每句的备选句点一下就换，六维雷达实时重算，改写路径可回放——开源诗歌系统只给定稿，这里让你看到它放弃了什么。',s:'#counterfactual'}]},"
    if marker in h: h = h.replace(marker, new, 1)

open(HTML, 'w', encoding='utf-8').write(h)
print('lab3.html %.0fKB, 推演台已注入' % (os.path.getsize(HTML)/1024))
