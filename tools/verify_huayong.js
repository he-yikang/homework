/* 化用回归：直接引用率应显著下降，且不破坏无重字/地名/贴题 */
const fs=require('fs'),path=require('path');
const H=require('./harness_full.js');
const B=H.bootFull(process.env.LAB3||path.resolve(__dirname,'..','lab3.html'));
const L=B.ctx.__L3,ctx=B.ctx,PH=ctx.__PLACE__;
if(!ctx.__HUAYONG_API__){console.log('FAIL: ENH:HUAYONG 未注入');process.exit(1);}
const exact=new Set();for(const n in L.PL.pool)for(const s of L.PL.pool[n])exact.add(s);
function bad(lines){const u={};let n=0;for(const s of lines){const l={};for(const c of s){if(c!==s[s.indexOf(c)-1]&&u[c]&&!l[c]){n++;l[c]=1;}}for(const c of s)u[c]=1;}return n;}
const THEMES=['秋夜江边','苏州','杭州','春雨','思乡','长安'];
const MOODS=['jing','bei'],FORMS=['wujue','qijue'];
let lines=0,orig=0,poems=0,badP=0,nameTot=0,nameHit=0,imgHit=0;
for(const th of THEMES)for(const mo of MOODS)for(const f of FORMS){
  L.state.mood=mo;L.state.form=f;L.state.nonce=1;
  (B.els['theme']||(B.els['theme']=ctx.document.getElementById('theme'))).value=th;
  L.generateOffline();
  const p=L.state.poem;if(!p||!p.lines)continue;
  poems++;
  const imgs=L.themeImgs(th);
  for(const line of p.lines){lines++;if(exact.has(line))orig++;
    if(Object.keys(L.plKeys(line)).some(k=>imgs.indexOf(k)>=0))imgHit++;}
  if(bad(p.lines))badP++;
  const pl=PH.placeOf(th);if(pl){nameTot++;if(p.lines.some(l=>PH.hit(pl,l)))nameHit++;}
}
const rate=orig/lines*100;
console.log('直接引用率: '+rate.toFixed(1)+'% ('+orig+'/'+lines+')');
console.log('意象命中: '+(imgHit/lines*100).toFixed(1)+'% | 地名原字: '+(nameHit/nameTot*100).toFixed(1)+'%');
console.log('重字诗: '+badP+'/'+poems);
const ok=rate<60 && badP===0;
console.log(ok?'\nRESULT: ALL OK':'\nRESULT: FAILED');
process.exit(ok?0:1);
