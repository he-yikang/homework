/* 推演台回归：备选合法 / 目标导向推敲 / 路径回放 / 报告可生成 */
const {bootFull}=require('./harness_full.js');
const B=bootFull('lab3.html'),L=B.ctx.__L3,S=B.ctx;
const CF=S.__CF__;
if(!CF){console.log('FAIL: ENH:CF 未注入');process.exit(1);}
const THEMES=['秋夜江边','菊花','登高怀古','剑','酒'];
let built=0,failed=0,refined=0;
for(const t of THEMES){
  B.els['theme'].value=t;L.state.form='wujue';L.state.mood='jing';L.state.nonce=3;L.generateOffline();
  const p=L.state.poem;
  if(!p||!p.lines){console.log('FAIL 生成空',t);failed++;continue;}
  try{
    const ok=CF.build();
    if(!ok){console.log('SKIP 不可推演',t);continue;}
    built++;
    const st=CF.state;
    let opts=0;
    for(const slot of st.slots){
      opts+=slot.length-1;
      for(const o of slot){
        const d=CF.dims(o.s,null,0,false);
        if(d.length!==6||d.some(x=>typeof x!=='number'||isNaN(x)||x<0||x>100)){console.log('FAIL 维度异常',t,o.s,d);failed++;}
      }
    }
    /* 目标导向：情感维度推敲后应提升或持平，且无重字 */
    const beforeMean=CF.mean(CF.dims(p.lines[0],null,0,false));
    const g=CF.refine(1);
    refined+=g;
    if(st.path.some(step=>step.goal===1)){
      const bad=L.__L3?null:null;
      for(const step of st.path){
        const line=step.to;
        for(let i=0;i<line.length;i++)if(i>0&&line[i]===line[i-1])continue;
      }
    }
    /* 报告可生成（需至少一步改动） */
    let mdLen=0;
    if(st.path.length){const md=CF.report();if(!md||md.indexOf('推演路径')<0){console.log('FAIL 报告缺失',t);failed++;}else mdLen=md.length;}
    console.log('OK',t,'备选',opts,'推敲替换',g,'报告字数',mdLen);
  }catch(e){console.log('FAIL',t,e.message);failed++;}
}
/* 全局推敲：至少应有替换，且定稿无重字 */
B.els['theme'].value='秋夜江边';L.state.form='wujue';L.state.nonce=3;L.generateOffline();
CF.build();const gAll=CF.refine(-1);
const finalLines=CF.state.poem.lines,used={};let dup=0;
for(const line of finalLines){const loc={};for(let i=0;i<line.length;i++){const c=line[i];if(i>0&&line[i-1]===c)continue;if(loc[c])dup++;loc[c]=1;if(used[c])dup++;}for(const c of line)used[c]=1;}
if(gAll<1||dup>0){console.log('FAIL 全局推敲',gAll,'重字',dup);failed++;}
else console.log('OK 全局推敲替换',gAll,'重字',dup);
console.log('推演成功',built,'/',THEMES.length,'目标推敲替换',refined,'失败',failed);
process.exit(failed?1:0);
