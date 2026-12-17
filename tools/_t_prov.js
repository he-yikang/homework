const fs=require('fs'),vm=require('vm');
const {bootFull}=require('./harness_full.js');
const B=bootFull('lab3.html'),L=B.ctx.__L3,S=B.ctx;
const src=fs.readFileSync('poem_sources.js','utf8');
vm.runInContext(src.replace('globalThis.POEM_SOURCES=','this.__SRC='),S);
const SRC=S.__SRC;
const PROV=S.__LAB3_PROV__.get();
PROV.src=SRC;PROV.idx={};
for(const u in SRC){const k=u.length+'_'+u.charAt(0);(PROV.idx[k]||(PROV.idx[k]=[])).push(u);}
PROV.loaded=true;
const THEMES=['秋夜江边','苏州','杭州','春雨','思乡','长安','菊花','登高怀古'];
const FORMS=['wujue','qijue','wulv','qilv'];
let total=0,stat={};
let fail2=[],allq=[];
for(const th of THEMES)for(const mo of ['jing','bei'])for(const f of FORMS){
  S.document.getElementById('theme').value=th;L.state.mood=mo;L.state.form=f;L.state.nonce=3;
  L.generateOffline();
  const p=L.state.poem;if(!p||!p.lines)continue;
  total++;
  let q=0,n=0,x=0;
  for(const line of p.lines){const m=S.__LAB3_PROV__.match(line);stat[m.kind]=(stat[m.kind]||0)+1;
    if(m.kind==='quote')q++;else if(m.kind==='near')n++;else x++;}
  if(q+n<2)fail2.push(th+'/'+mo+'/'+f+' q'+q+' n'+n+' x'+x+' ['+p.lines.join(' / ')+']');
  if(q===p.lines.length)allq.push(th+'/'+mo+'/'+f+' ['+p.lines.join(' / ')+']');
}
console.log('poems',total,'line stat',stat,'fail<2:',fail2.length,'allQuote:',allq.length);
console.log('fail examples:');fail2.slice(0,8).forEach(x=>console.log(' ',x));
console.log('allquote examples:');allq.slice(0,5).forEach(x=>console.log(' ',x));
