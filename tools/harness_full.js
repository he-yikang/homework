const fs=require('fs'),vm=require('vm'),path=require('path');
const REPO=path.resolve(__dirname,'..');
const src=fs.readFileSync('tools/verify_tightness.js','utf8');
const sb={require,console,__dirname:path.resolve('tools'),process,Date,Math,JSON};
vm.createContext(sb); vm.runInContext(src.split('const STOP=')[0],sb);
function bootFull(file){
  const html=fs.readFileSync(file,'utf8');
  const {sandbox,els}=sb.makeEnv();
  const ctx=vm.createContext(sandbox);
  vm.runInContext(fs.readFileSync(path.join(REPO,'poem_lib.js'),'utf8'),ctx);
  if(fs.existsSync(path.join(REPO,'theme_library.js'))) vm.runInContext(fs.readFileSync(path.join(REPO,'theme_library.js'),'utf8'),ctx);
  if(fs.existsSync(path.join(REPO,'dims_library.js'))) vm.runInContext(fs.readFileSync(path.join(REPO,'dims_library.js'),'utf8'),ctx);
  if(fs.existsSync(path.join(REPO,'honglou_lib.js'))) vm.runInContext(fs.readFileSync(path.join(REPO,'honglou_lib.js'),'utf8'),ctx);
  if(fs.existsSync(path.join(REPO,'prov_keys.js'))) vm.runInContext(fs.readFileSync(path.join(REPO,'prov_keys.js'),'utf8'),ctx);
  sandbox.PL=sandbox.PL;
  for(const f of fs.readdirSync('poem_full')) vm.runInContext(fs.readFileSync(path.join(REPO,'poem_full/')+f,'utf8'),ctx);
  const api="window.__L3={state:state,generateOffline:generateOffline,factoryPoem:factoryPoem,plKeys:plKeys,IMG:IMG,THEME:THEME,PL:PL,MOOD:MOOD,FORMS:FORMS};\n"
   +"if(typeof emoIndex==='function')window.__L3.emoIndex=emoIndex;\n"
   +"if(typeof themeChars==='function')window.__L3.themeChars=themeChars;\n"
   +"if(typeof themeImgs==='function')window.__L3.themeImgs=themeImgs;\n"
   +"if(typeof provAnalyze==='function')window.__L3.provAnalyze=provAnalyze;\n"
   +"if(typeof provInsight==='function')window.__L3.provInsight=provInsight;\n"
   +"window.__ACT__=function(){fullActivate();};\n"
   +"window.__SEASONFW__={seasonClashWord:(typeof seasonClashWord==='function'?seasonClashWord:null),seasonOfTheme:(typeof seasonOfTheme==='function'?seasonOfTheme:null),poemSeasonClash:(typeof poemSeasonClash==='function'?poemSeasonClash:null),themeChars:(typeof themeChars==='function'?themeChars:null)};\n";
  const nl=html.indexOf('\r\nbuildSelects();')>=0?'\r\n':'\n';
  const marker=nl+'buildSelects();'+nl+'})();';
  const patched=html.replace(marker,nl+api+'buildSelects();'+nl+'})();');
  const blocks=[...patched.matchAll(/<script(?![^>]*\bsrc=)[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
  blocks.forEach(b=>{try{vm.runInContext(b,ctx);}catch(e){console.log('  块异常:',e.message);}});
  vm.runInContext('window.__ACT__();',ctx);
  return {ctx,els};
}
module.exports={bootFull};
if(require.main===module){
  const B=bootFull('lab3.html'),L=B.ctx.__L3;
  console.log('PL.isFull:',L.PL.isFull,'pool[5]:',L.PL.pool[5].length,'byImg[5].moon:',L.PL.byImg[5].moon.length);
}
