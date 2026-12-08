/* 全诗无重字回归（全量语料）：短诗(<=60字)严格，长调放宽；叠词/词牌叠句除外 */
const fs=require('fs'),vm=require('vm'),path=require('path');
const REPO=path.resolve(__dirname,'..');
const H=require('./harness_full.js');
const B=H.bootFull(process.env.LAB3||path.join(REPO,'lab3.html'));
const L=B.ctx.__L3,D=B.ctx.__DUP__;
if(!D){console.log('FAIL: ENH:DUP 未注入');process.exit(1);}
function bad(lines,form){
  const used={};let n=0,det=[];
  for(let i=0;i<lines.length;i++){
    const s=lines[i],loc={};
    const F=L.FORMS[form];
    const slot=i>0&&F&&F.lens[i]===F.lens[i-1]&&F.lens[i]<=3;
    if(slot&&lines[i-1]===s)continue;
    for(let j=0;j<s.length;j++){
      const c=s[j];
      if(j>0&&s[j-1]===c){loc[c]=1;continue;}
      if(loc[c]){n++;det.push(c+'@'+i+'内');continue;}
      loc[c]=1;
      if(used[c]){n++;det.push(c+'@'+i);}
    }
    for(const c of s)used[c]=1;
  }
  return {n,det};
}
const THEMES=['秋夜江边','苏州','杭州'];
const MOODS=['jing','bei'];
const FORMS=process.env.DUP_FORMS?process.env.DUP_FORMS.split(','):Object.keys(L.FORMS);
let shortN=0,shortBad=0,shortChars=0,longN=0;
const samples=[];
for(const th of THEMES)for(const mo of MOODS)for(let k=0;k<FORMS.length;k++){
  L.state.mood=mo;L.state.form=FORMS[k];L.state.nonce=k;
  (B.els['theme']||(B.els['theme']=B.ctx.document.getElementById('theme'))).value=th;
  L.generateOffline();
  const p=L.state.poem;if(!p||!p.lines)continue;
  const r=bad(p.lines,FORMS[k]);
  const isShort=D.chars(FORMS[k])<=60;
  if(isShort){shortN++;if(r.n){shortBad++;shortChars+=r.n;if(samples.length<6)samples.push(th+'/'+L.FORMS[FORMS[k]].n+' '+r.det.join(','));}}
  else longN++;
}
console.log('短诗(<=60字):',shortN,'首，有重字',shortBad,'首，重字',shortChars,'个');
console.log('长调（放宽）:',longN,'首');
for(const s of samples)console.log('  FAIL '+s);
console.log(shortBad===0?'\nRESULT: ALL OK':'\nRESULT: FAILED');
process.exit(shortBad?1:0);
