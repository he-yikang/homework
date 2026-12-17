/* 地名主题推演回归：地名诗必须能展开推演树，替换后全诗仍保留地名 */
const {bootFull}=require('./harness_full.js');
const B=bootFull('lab3.html'),L=B.ctx.__L3,S=B.ctx;
const CF=S.__CF__;
if(!CF){console.log('FAIL: ENH:CF 未注入');process.exit(1);}
const PH=S.__PLACE__;
const THEMES=['苏州','姑苏','杭州','长安'];
let failed=0;
for(const t of THEMES){
  B.els['theme'].value=t;L.state.form='wujue';L.state.mood='jing';L.state.nonce=3;L.generateOffline();
  const p=L.state.poem;
  if(!p||!p.lines){console.log('FAIL 生成空',t);failed++;continue;}
  const ok=CF.build();
  if(!ok){console.log('FAIL 地名不可推演',t);failed++;continue;}
  const st=CF.state;
  let opts=0;for(const slot of st.slots)opts+=slot.length-1;
  /* 应用一个备选（必须合法且仍保留地名） */
  let applied=0;
  for(let i=0;i<st.slots.length;i++){
    for(const o of st.slots[i]){
      if(o.cur)continue;
      CF.apply(i,o.s);applied++;
      break;
    }
    if(applied)break;
  }
  const joined=st.poem.lines.join('');
  const keep=PH.hit(st.place,joined);
  if(!keep){console.log('FAIL 替换后丢失地名',t,joined);failed++;}
  else console.log('OK',t,'备选',opts,'替换',applied,'句后仍含地名');
}
console.log(failed?'FAILED '+failed:'RESULT: ALL OK');
process.exit(failed?1:0);
