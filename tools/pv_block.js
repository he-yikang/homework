/* ENH:PV-GUARD-BEGIN */
/* 出处守卫：每首离线生成的诗都必须满足——
   ① 「逐字引用」或「化用（改 1 字）」的句子 >= 2 句；
   ② 不得整首都是「逐字引用」（至少一句非引用，优先保证至少一句化用）。
   判定口径与 ④ 的 provMatch 完全一致：基于 prov_keys.js 的 22,959 条出处句键，
   引用=逐字命中，化用=与某条出处句只差 1 个字。
   化用候选由语料已学词族 HY_TABLE / HY_FAM 做整词替换生成（同族只差 1 字的二字词），
   不做单字全局替换，避免「明秋何皎皎」这类硬改词。 */
(function(){
  var W=(typeof window!=='undefined')?window:globalThis;
  var KEYS=(W&&W.PROV_KEYS)||[];
  if(!KEYS.length) return;
  var EX={},IDX={},BYLEN={};
  for(var i=0;i<KEYS.length;i++){
    var k=KEYS[i];if(!k)continue;
    EX[k]=1;
    var ik=k.length+'_'+k.charAt(0);
    (IDX[ik]||(IDX[ik]=[])).push(k);
    (BYLEN[k.length]||(BYLEN[k.length]=[])).push(k);
  }
  function oneDiff(a,b){
    if(a.length!==b.length||a.length<4)return 99;
    var d=0;
    for(var i=0;i<a.length;i++) if(a.charAt(i)!==b.charAt(i)&&++d>1) return 99;
    return d;
  }
  function pvKind(line){
    var s=(line||'').replace(/[，。？！、；：]/g,'');
    if(EX[s])return 'quote';
    var cand=IDX[s.length+'_'+s.charAt(0)]||[];
    for(var i=0;i<cand.length;i++) if(oneDiff(s,cand[i])===1) return 'near';
    return 'none';
  }
  /* 同族长词：w -> 与 w 等长、只差 1 个字的同族词（来自 HY_TABLE / HY_FAM） */
  var WALT={};
  function addWA(w,a){
    if(!w||!a||w===a||w.length!==a.length)return;
    var d=0,pos=-1;
    for(var i=0;i<w.length;i++)if(w.charAt(i)!==a.charAt(i)){d++;pos=i;}
    if(d!==1)return;
    (WALT[w]||(WALT[w]=[])).push({w:a,pos:pos});
  }
  function learnWords(arr){
    if(!arr||arr.length<2)return;
    for(var i=0;i<arr.length;i++)for(var j=0;j<arr.length;j++){
      if(i===j)continue;
      var x=arr[i],y=arr[j];
      if(x&&y&&x.length===2&&y.length===2)addWA(x,y);
    }
  }
  if(typeof HY_TABLE!=='undefined')for(var gi in HY_TABLE)learnWords(HY_TABLE[gi]);
  if(typeof HY_FAM!=='undefined')for(var gj in HY_FAM)learnWords(HY_FAM[gj]);
  /* 单字同义替换（HY_SINGLE，仅句内第 2 字起；避免改首字导致无法按首字桶匹配） */
  var SALT={};
  if(typeof HY_SINGLE!=='undefined')for(var gs in HY_SINGLE){var as=HY_SINGLE[gs]||[];for(var si=0;si<as.length;si++)addWA(gs,as[si]);}
  function variants(k){
    var out=[];
    if(k.length<4)return out;
    var p,j,alts,a,v;
    for(p=0;p<k.length-1;p++){
      var w=k.substr(p,2);alts=WALT[w];
      if(!alts)continue;
      for(j=0;j<alts.length;j++){
        a=alts[j].w;
        if(alts[j].pos===0&&p===0)continue; /* 句首首字不变，保证仍按原首字桶算化用 */
        v=k.slice(0,p)+a+k.slice(p+2);
        if(v===k||EX[v])continue;
        if(typeof HY_EXACT!=='undefined'&&HY_EXACT&&HY_EXACT[v])continue;
        out.push(v);
      }
    }
    for(p=1;p<k.length;p++){
      alts=SALT[k.charAt(p)];if(!alts)continue;
      for(j=0;j<alts.length;j++){
        a=alts[j].w;v=k.slice(0,p)+a+k.slice(p+1);
        if(v===k||EX[v])continue;
        if(typeof HY_EXACT!=='undefined'&&HY_EXACT&&HY_EXACT[v])continue;
        out.push(v);
      }
    }
    return out;
  }
  /* 全局化用池（按句长缓存一次） */
  var NEAR_POOL={};
  function nearPool(n){
    if(NEAR_POOL[n])return NEAR_POOL[n];
    var ks=BYLEN[n]||[],seen={},out=[];
    for(var c=0;c<ks.length;c++){
      var vs=variants(ks[c]);
      for(var vi=0;vi<vs.length;vi++){var s=vs[vi];if(seen[s])continue;seen[s]=1;out.push(s);}
    }
    NEAR_POOL[n]=out;
    return out;
  }
  /* 意象位掩码：把 plKeys 的命中结果缓存成位掩码（每个候选只算一次），主题筛池从 O(候选×词表) 降到 O(1) */
  var KMAP={},KN=0;
  (function(){
    var kk;
    if(typeof IMG!=='undefined')for(kk in IMG){KMAP[kk]=KN++;var wo=IMG[kk].w||[];for(var wi=0;wi<wo.length;wi++){var ch=wo[wi];if(ch.length===1&&!(ch in KMAP))KMAP[ch]=-1;}}
    if(typeof PL!=='undefined'&&PL.keyCN)for(kk in PL.keyCN){if(!(kk in KMAP))KMAP[kk]=KN++;}
    for(kk in KMAP)if(KMAP[kk]===-1)KMAP[kk]=KN++;
  })();
  function bitOf(k){return (typeof KMAP[k]==='number'&&KMAP[k]>=0)?(1<<KMAP[k]):0;}
  var MASK_CACHE={};
  function maskOf(s){
    var m=MASK_CACHE[s];
    if(m!==undefined)return m;
    m=0;
    if(typeof IMG!=='undefined')for(var kk in IMG){
      var wo=IMG[kk].w||[];
      for(var wi=0;wi<wo.length;wi++)if(s.indexOf(wo[wi])>=0){m|=bitOf(kk);break;}
    }
    if(typeof PL!=='undefined'&&PL.keyCN)for(var k2 in PL.keyCN){
      var ch=PL.keyCN[k2];
      if(ch&&s.indexOf(ch)>=0)m|=bitOf(k2);
    }
    MASK_CACHE[s]=m;
    return m;
  }
  var CACHE={};
  function pvGuard(){
    try{
      var p=state.poem;if(!p||!p.lines||!p.lines.length||p.ai)return;
      var lines=p.lines,n=lines.length;
      var kinds=[],q=0,nr=0;
      for(var i=0;i<n;i++){var kd=pvKind(lines[i]);kinds.push(kd);if(kd==='quote')q++;else if(kd==='near')nr++;}
      if(q+nr>=2&&q<n&&nr>=1)return;
      var isParty=(typeof PARTY_STATE!=='undefined'&&PARTY_STATE&&PARTY_STATE.poem===p);
      var th='',PH=window.__PLACE__;
      var place=null,tc={},tw=[],want=[],season=null,placeImgs=[];
      if(isParty){
        tc={};tw=[];want=(state.keys||[]).slice();
      }else{
        var tel=document.getElementById('theme');th=tel?tel.value.trim():'';
        place=(PH&&typeof PH.placeOf==='function')?PH.placeOf(th):null;
        tc=state.themeChars||{};
        tw=place?[]:(state.themeWords||[]);
        want=state.wantCore||state.keys||[];
        season=(typeof seasonOfTheme==='function')?seasonOfTheme(tc):null;
        placeImgs=place?((PH.map&&PH.map[place])||[]):[];
      }
      var wantMask=0;for(var wI=0;wI<want.length;wI++)wantMask|=bitOf(want[wI]);
      var placeMask=0;for(var pI=0;pI<placeImgs.length;pI++)placeMask|=bitOf(placeImgs[pI]);
      var strict=(typeof formChars==='function'&&formChars(state.form)<=60);
      var r=rng((state.seed||1)^0x9e37);
      var cachePrefix=(isParty?('P|'+want.join(',')):th)+'|'+(strict?'s':'l');
      function fit(s){
        var i,w;
        for(i=0;i<s.length;i++)if(tc[s.charAt(i)])return true;
        for(w=0;w<tw.length;w++)if(s.indexOf(tw[w])>=0)return true;
        return (maskOf(s)&wantMask)!==0;
      }
      function fitPlace(s){
        if(PH.hit(place,s))return true;
        return (maskOf(s)&placeMask)!==0;
      }
      function accept(lines,i,s){
        if(!s||s.length!==lines[i].length)return false;
        for(var j=0;j<lines.length;j++)if(lines[j]===s)return false;
        if(strict&&typeof dupBad==='function'){
          var used={};for(var j2=0;j2<lines.length;j2++)if(j2!==i){var lj=lines[j2];for(var z=0;z<lj.length;z++)used[lj.charAt(z)]=1;}
          if(dupBad(s,used).length)return false;
        }
        if(season&&typeof seasonClashWord==='function'&&seasonClashWord(season,s))return false;
        if(place){
          if(PH.hit(place,lines[i])&&!PH.hit(place,s))return false;
          var hp=false;for(var j3=0;j3<lines.length;j3++){var l3=(j3===i)?s:lines[j3];if(PH.hit(place,l3)){hp=true;break;}}
          if(!hp)return false;
          return fitPlace(s);
        }
        if(tw.length){
          var hit=false;
          for(var j4=0;j4<lines.length&&!hit;j4++){var l4=(j4===i)?s:lines[j4];for(var w2=0;w2<tw.length;w2++)if(l4.indexOf(tw[w2])>=0){hit=true;break;}}
          if(!hit)return false;
        }
        return true;
      }
      /* 主题相关候选池：优先命中主题意象的句子，其次命中主题词/主题字的句子，保证替换后意象命中不降 */
      function pool(n,mode){
        var key=cachePrefix+'|'+n+'|'+mode;
        if(CACHE[key])return CACHE[key];
        var src=(mode==='quote')?(BYLEN[n]||[]):nearPool(n);
        var strong=[],normal=[];
        for(var c=0;c<src.length;c++){
          var s=src[c];
          if(place){
            if(fitPlace(s)&&strong.length<120)strong.push(s);
            continue;
          }
          var hasWant=(maskOf(s)&wantMask)!==0;
          if(hasWant){if(strong.length<120)strong.push(s);continue;}
          var ok=false,w;
          for(w=0;w<tw.length;w++)if(s.indexOf(tw[w])>=0){ok=true;break;}
          if(!ok)for(var i=0;i<s.length;i++)if(tc[s.charAt(i)]){ok=true;break;}
          if(ok&&normal.length<120)normal.push(s);
        }
        var out=strong.concat(normal.slice(0,Math.max(0,120-strong.length)));
        CACHE[key]=out;
        return out;
      }
      function pick(i,mode){
        var list=pool(lines[i].length,mode);
        if(list.length){
          var start=Math.floor(r()*list.length)%list.length;
          for(var c=0;c<list.length;c++){
            var s=list[(start+c)%list.length];
            if(accept(lines,i,s))return s;
          }
        }
        /* 主题相关候选都不可用时退到全局池（accept 里的无重字/地名/季节约束仍然管着） */
        var arr=(mode==='quote')?(BYLEN[lines[i].length]||[]):nearPool(lines[i].length);
        if(arr.length){
          var st=Math.floor(r()*arr.length)%arr.length;
          for(var c2=0;c2<arr.length;c2++){
            var s2=arr[(st+c2)%arr.length];
            if(accept(lines,i,s2))return s2;
          }
        }
        return null;
      }
      function recount(){
        q=0;nr=0;kinds=[];
        for(var i=0;i<n;i++){var kd=pvKind(lines[i]);kinds.push(kd);if(kd==='quote')q++;else if(kd==='near')nr++;}
      }
      var changed=false;
      /* ① 至少一句化用（near） */
      if(nr===0){
        var order=[];for(var oi=0;oi<n;oi++)order.push(oi);
        for(var sh=n-1;sh>0;sh--){var jj=Math.floor(r()*(sh+1));var tt0=order[sh];order[sh]=order[jj];order[jj]=tt0;}
        var done=false;
        for(var pass=0;pass<2&&!done;pass++){
          for(var t=0;t<order.length&&!done;t++){
            var idx=order[t],kd0=kinds[idx];
            if(pass===0&&kd0!=='none')continue;
            if(pass===1&&kd0!=='quote')continue;
            var c1=pick(idx,'near');
            if(c1){lines[idx]=c1;changed=true;done=true;}
          }
        }
        if(done)recount();
      }
      /* ② 引用或化用不少于 2 句 */
      var tries=0;
      while(q+nr<2&&tries++<10){
        var slots=[];for(var i2=0;i2<n;i2++)if(pvKind(lines[i2])==='none')slots.push(i2);
        if(!slots.length)break;
        var ok=false;
        for(var si2=0;si2<slots.length&&!ok;si2++){
          var idx2=slots[si2];
          var c2=pick(idx2,'near')||pick(idx2,'quote');
          if(c2){lines[idx2]=c2;changed=true;ok=true;}
        }
        if(!ok)break;
        recount();
      }
      /* ③ 不得全是引用 */
      if(q===n&&n>0){
        var done3=false;
        for(var i3=0;i3<n&&!done3;i3++){
          var c3=pick(i3,'near');
          if(c3){lines[i3]=c3;changed=true;done3=true;}
        }
        if(done3)recount();
      }
      if(changed){
        state.seed=(typeof hash==='function')?hash(lines.join('')+p.title):state.seed;
        if(typeof renderPoem==='function')renderPoem(p);
      }
    }catch(e){}
  }
  W.__PV_GUARD__={kind:pvKind,rule:pvGuard,nearPool:nearPool};
  var pvOG=generateOffline;
  generateOffline=function(){ pvOG.apply(this,arguments); pvGuard(); };
  if(typeof partyRender==='function'){
    var pvPR=partyRender;
    partyRender=function(){ pvPR.apply(this,arguments); pvGuard(); };
  }
})();
/* ENH:PV-GUARD-END */
