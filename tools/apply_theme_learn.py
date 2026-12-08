# -*- coding: utf-8 -*-
"""把自动学习到的主题词库接入 lab3.html（幂等）。
   数据源 theme_library.json 由 learn_themes.js 从 217.8 万句真实语料学出，
   这里不手写任何主题关键词。"""
import json, os, re

BASE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(BASE)
LIB = os.path.join(BASE, 'theme_library.json')
HTML = os.path.join(REPO, 'lab3.html')
JS = os.path.join(REPO, 'theme_library.js')

data = json.load(open(LIB, encoding='utf-8'))
compact = json.dumps(data, ensure_ascii=False, separators=(',', ':'))
with open(JS, 'w', encoding='utf-8') as f:
    f.write('window.THEME_LIB=' + compact + ';\n')
print('theme_library.js %.0fKB, themes=%d' % (os.path.getsize(JS) / 1024, len(data['themes'])))

h = open(HTML, encoding='utf-8').read()

# 0) 无损性能优化：HY_HUMAN 834 词全是二字词，把逐词 indexOf 改成句中二字切片查表。
#    语义完全等价（已核验词长分布），但避免每个候选句扫 834 次。
OLD_HUMAN = "function isHuman(x){ for(var w=0;w<HY_HUMAN.length;w++) if(x.indexOf(HY_HUMAN[w])>=0) return true; return false; }"
NEW_HUMAN = ("var HY_HUMAN_SET={};for(var w=0;w<HY_HUMAN.length;w++)HY_HUMAN_SET[HY_HUMAN[w]]=1;\n"
             "  function isHuman(x){ for(var j=0;j<x.length-1;j++) if(HY_HUMAN_SET[x.slice(j,j+2)]) return true; return false; }")
if OLD_HUMAN in h:
    h = h.replace(OLD_HUMAN, NEW_HUMAN, 1)

# 0b) 候选过滤只需要「有无重字」的布尔值，不必每次分配 bad 数组（语义等价）
OLD_OK = "  function ok(x){ return !use || dupBad(x, use).length===0; }"
NEW_OK = ("  function ok(x){ return !use || dupOk(x, use); }")
if OLD_OK in h and 'function dupOk(' not in h:
    h = h.replace(OLD_OK, NEW_OK, 1)
    marker = "function dupSlot(formId, idx){"
    dup_ok = ("function dupOk(s, used){\n"
              "  var seen={};\n"
              "  for(var i=0;i<s.length;i++){\n"
              "    var c=s.charAt(i);\n"
              "    if(i>0 && s.charAt(i-1)===c) continue;\n"
              "    if(seen[c]||used[c]) return false;\n"
              "    seen[c]=1;\n"
              "  }\n"
              "  return true;\n"
              "}\n")
    h = h.replace(marker, dup_ok + marker, 1)

# 1) 外部词库脚本：紧跟 poem_lib.js
if 'theme_library.js' not in h:
    h = h.replace('<script src="poem_lib.js"></script>',
                  '<script src="poem_lib.js"></script>\n<script src="theme_library.js"></script>', 1)

BLOCK = r'''/* ENH:THEME-LEARN-BEGIN */
/* 数据驱动主题学习：词库由 217.8 万句真实语料自动学出（1577 个主题），
   用户写词库外的新主题时，现场从全量语料再学，不再随机补意象。 */
var TL_LIB=(window.THEME_LIB&&window.THEME_LIB.themes)||{};
var TL_DF=(window.THEME_LIB&&window.THEME_LIB.df)||{};
var TL_CACHE={};
function tlAdd(out,seen,words,cap){
  for(var i=0;i<words.length&&out.length<cap;i++){
    var w=words[i];if(!w||w.length<2||seen[w])continue;seen[w]=1;out.push(w);
  }
}
/* 词库外输入：从全量语料现场统计含主题字的句子，取高频相关二字搭配 */
function tlDynamic(chars){
  var tf=Object.create(null),n=0,out=[],sets=window.PL_FULL||{};
  outer:
  for(var len in sets){
    var raw=sets[len],arr=Array.isArray(raw)?raw:String(raw).split('\n');
    for(var i=0;i<arr.length;i++){
      var s=arr[i],ok=false;
      for(var c=0;c<chars.length;c++)if(s.indexOf(chars[c])>=0){ok=true;break;}
      if(!ok)continue;
      var seen={};
      for(var j=0;j<s.length-1;j++){
        var w=s.slice(j,j+2);
        if(seen[w])continue;seen[w]=1;
        if(chars.indexOf(w.charAt(0))<0&&chars.indexOf(w.charAt(1))<0)continue;
        tf[w]=(tf[w]||0)+1;
      }
      if(++n>=5000)break outer;
    }
  }
  var rank=[];
  for(var w in tf)if(tf[w]>=20)rank.push([w,tf[w]]);
  rank.sort(function(a,b){return b[1]-a[1];});
  for(var i=0;i<rank.length&&out.length<24;i++)out.push(rank[i][0]);
  return out;
}
function themeWords(theme){
  var key=String(theme||'').trim();
  if(TL_CACHE[key])return TL_CACHE[key];
  var out=[],seen={},chars=[];
  for(var i=0;i<key.length;i++){
    var c=key.charAt(i);
    if(c!==' '&&c!==','&&c!=='，'&&c!=='、')chars.push(c);
  }
  /* ① 整串主题命中（"梅花""登高"等已收录的组合） */
  if(TL_LIB[key])tlAdd(out,seen,TL_LIB[key],40);
  /* ② 逐字主题：按语料频次自动降权泛字（"菊花"里"花"比"菊"泛 19 倍，
        若均分额度会把桃花/梅花混进来）；具体字优先，泛字只在无具体字时兜底 */
  var sorted=chars.slice().sort(function(a,b){return (TL_DF[a]||1e9)-(TL_DF[b]||1e9);});
  var baseDf=sorted.length?TL_DF[sorted[0]]:0;
  var use=sorted.filter(function(c){return !baseDf||!TL_DF[c]||TL_DF[c]<=baseDf*5;});
  if(!use.length)use=sorted;
  var per=use.length>1?Math.max(10,Math.floor(40/use.length)):40;
  for(var i=0;i<use.length;i++)if(TL_LIB[use[i]])tlAdd(out,seen,TL_LIB[use[i]],per);
  /* ③ 相邻二字片段：补"登高""怀古"这类组合词 */
  for(var i=0;i+1<chars.length;i++){
    var bg=chars[i]+chars[i+1];
    if(TL_LIB[bg])tlAdd(out,seen,TL_LIB[bg],20);
  }
  /* ④ 词库外兜底：现场从全量语料学 */
  if(out.length<8&&chars.length)tlAdd(out,seen,tlDynamic(chars),24);
  TL_CACHE[key]=out;
  return out;
}
/* 化用判定也要认语料主题词，否则会把刚学到的贴题词换掉 */
if(typeof hyOnTheme==='function'){
  var TL_ORIG_HYON=hyOnTheme;
  hyOnTheme=function(s){
    if(TL_ORIG_HYON.apply(this,arguments))return true;
    var tw=state.themeWords||[];
    for(var i=0;i<tw.length;i++)if(s.indexOf(tw[i])>=0)return true;
    return false;
  };
}
/* 收尾守卫：化用之后若整诗一个主题词都没落上，从全量句池补一句真实句。
   只看主题词（不看主题字），保证「没学过的主题」也确实写进诗里。 */
function tlGuardTheme(){
  var p=state.poem,tw=state.themeWords||[];
  if(!p||!p.lines||!tw.length)return;
  /* 地名主题由 ENH:PLACE 守卫负责；这里补句会冲掉地名意象，必须让开 */
  var tel=(typeof document!=='undefined')?document.getElementById('theme'):null;
  var th=tel?tel.value:'';
  var PH=window.__PLACE__;
  if(PH&&typeof PH.placeOf==='function'&&PH.placeOf(th))return;
  /* 只认主题词：主题字面命中太松（"菊花"诗里只有"花"也算），会把学到的词丢掉 */
  var hit=false;
  for(var i=0;i<p.lines.length&&!hit;i++)
    for(var k=0;k<tw.length;k++)if(p.lines[i].indexOf(tw[k])>=0){hit=true;break;}
  if(hit)return;
  var r=rng((state.seed||1)^0x5eed);
  for(var i=0;i<p.lines.length;i++){
    var n=p.lines[i].length,base=PL.pool[String(n)]||[],used={};
    for(var j=0;j<p.lines.length;j++)if(j!==i)
      for(var z=0;z<p.lines[j].length;z++)used[p.lines[j].charAt(z)]=1;
    var pick=null;
    for(var t=0;t<12000&&!pick;t++){
      var s=base[Math.floor(r()*base.length)];
      if(!s||s.length!==n)continue;
      var ok=true;
      for(var c in used)if(s.indexOf(c)>=0){ok=false;break;}
      if(!ok)continue;
      for(var k=0;k<tw.length;k++)if(s.indexOf(tw[k])>=0){pick=s;break;}
    }
    if(pick){
      /* 补进去的若是语料原句会拉高直接引用率；先尝试化用，仍须保留主题词 */
      if(typeof huayongLine==='function'){
        var hy=huayongLine(pick,r,state.wantCore||[],state.themeChars||{},used,false);
        var keep=false;
        for(var k=0;k<tw.length;k++)if(hy.indexOf(tw[k])>=0){keep=true;break;}
        if(keep)pick=hy;
      }
      p.lines[i]=pick;break;
    }
  }
  state.seed=hash(p.lines.join('')+p.title);
  if(typeof renderPoem==='function')renderPoem(p);
}
/* 生成前先把本主题的特征词算好：后面 plScore / 赏析 / 化用共用同一套 */
var TL_ORIG_GEN=generateOffline;
generateOffline=function(){
  var th=($('theme')&&$('theme').value)||'';
  var PH=window.__PLACE__;
  try{
    /* 地名已有专用守卫，主题词增强会挤掉地名意象句，地名主题让开 */
    state.themeWords=(PH&&typeof PH.placeOf==='function'&&PH.placeOf(th))?[]:themeWords(th);
  }catch(e){state.themeWords=[];}
  TL_ORIG_GEN.apply(this,arguments);
  tlGuardTheme();
};
/* 候选阶段：原逻辑只从「随机补的意象组」取句，词库外主题的句子根本进不了候选。
   这里按当前句长从全量句池抽含主题词的真实句，作为额外候选组。 */
var TL_ORIG_CAND=(typeof plCandidateClean==='function')?plCandidateClean:null;
var TL_CAND_CACHE={};
function tlThemePool(n,tw){
  var key=n+'|'+tw.join('');
  if(TL_CAND_CACHE[key])return TL_CAND_CACHE[key];
  var all=[],base=PL.pool[String(n)]||[],set={};
  for(var k=0;k<tw.length;k++)set[tw[k]]=1;
  /* 一次切片查 Set，比逐词 indexOf 快一个数量级 */
  for(var i=0;i<base.length&&all.length<700&&i<300000;i++){
    var s=base[i];
    if(!s||s.length!==n)continue;
    for(var j=0;j<s.length-1;j++)if(set[s.slice(j,j+2)]){all.push(s);break;}
  }
  TL_CAND_CACHE[key]=all;
  return all;
}
if(TL_ORIG_CAND){
  plCandidateClean=function(n,want,r,mood,usedChars,strict){
    var c=TL_ORIG_CAND.apply(this,arguments);
    var tw=state.themeWords||[];
    if(tw.length&&PL.pool&&PL.pool[String(n)]){
      var all=tlThemePool(n,tw),tg=[],tmp=all.slice();
      while(tg.length<180&&tmp.length){
        var s=tmp.splice(Math.floor(r()*tmp.length),1)[0];
        if(strict&&usedChars&&typeof dupBad==='function'&&dupBad(s,usedChars).length)continue;
        tg.push(s);
      }
      /* 必须放首位：factoryPoem 只轮转前 wantMain 组，放末尾永远采不到 */
      if(tg.length)c.groups.unshift(tg);
    }
    return c;
  };
}
/* 选句打分：命中主题特征词的句子优先；完全不沾题的句子轻罚（不硬淘汰，避免空诗） */
var TL_ORIG_SCORE=plScore;
plScore=function(s){
  var v=TL_ORIG_SCORE.apply(this,arguments);
  var tw=state.themeWords||[];
  if(tw.length&&typeof s==='string'){
    var hit=0;
    for(var i=0;i<tw.length;i++)if(s.indexOf(tw[i])>=0){hit++;if(hit>=4)break;}
    v+=hit*5.5;
    if(!hit)v-=5;
  }
  return v;
};
/* 赏析：把「本主题从语料学到什么词、诗中命中哪些」写进细读 */
var TL_ORIG_ANALYZE=(typeof provAnalyze==='function')?provAnalyze:null;
if(TL_ORIG_ANALYZE){
  provAnalyze=function(p){
    var a=TL_ORIG_ANALYZE.apply(this,arguments),hits=[],lines=(p&&p.lines)||[];
    (state.themeWords||[]).forEach(function(w){
      for(var i=0;i<lines.length;i++)if(lines[i].indexOf(w)>=0){hits.push(w);break;}
    });
    a.themeHits=hits.slice(0,10);
    return a;
  };
}
var TL_ORIG_INSIGHT=(typeof provInsight==='function')?provInsight:null;
if(TL_ORIG_INSIGHT){
  provInsight=function(a){
    var out=TL_ORIG_INSIGHT.apply(this,arguments)||[];
    var th=(($('theme')&&$('theme').value)||'').trim(),hits=(a&&a.themeHits)||[];
    if(th&&out.length>1){
      out.splice(1,0,{k:'题面',t:'题面「'+th+'」：从 217.8 万句真实语料学到「'+
        ((state.themeWords||[]).slice(0,5).join('、'))+'」等主题词，本诗命中 '+
        hits.length+' 个'+(hits.length?'（'+hits.slice(0,5).join('、')+'）':'')+
        '，'+(hits.length?'题与句之间确有语料层面的呼应。':'这一首偏重意象与情感，题面落实得较松。')});
    }
    return out;
  };
}
window.__THEME_LEARN__={words:themeWords,lib:TL_LIB,dynamic:tlDynamic,get:function(){return state.themeWords||[];}};
/* ENH:THEME-LEARN-END */'''

if 'ENH:THEME-LEARN-BEGIN' in h:
    h = re.sub(r'\n?/\* ENH:THEME-LEARN-BEGIN \*/[\s\S]*?/\* ENH:THEME-LEARN-END \*/\n?',
               lambda m: '\n', h, count=1)
# 始终放在化用块之后：保证收尾守卫看到的是化用后的最终诗句
if '/* ENH:HUAYONG-END */' not in h:
    raise SystemExit('找不到 HUAYONG-END 锚点')
h = h.replace('/* ENH:HUAYONG-END */',
              '/* ENH:HUAYONG-END */\n' + BLOCK, 1)

open(HTML, 'w', encoding='utf-8').write(h)
print('lab3.html %.0fKB' % (os.path.getsize(HTML) / 1024))
