/* 主题覆盖回归：原先 154 个「无意象映射→随机补意象」的主题，
   现在必须能从语料学到主题词，且生成的诗要命中它们。
   用法：node tools/verify_theme.js [主题...]  */
const {bootFull}=require('./harness_full.js');
const B=bootFull('lab3.html'), L=B.ctx.__L3, S=B.ctx;
const TL=S.__THEME_LEARN__;
if(!TL){console.log('FAIL: ENH:THEME-LEARN 未注入');process.exit(1);}
const args=process.argv.slice(2);
const THEMES=args.length?args:('梅 兰 菊 松 柏 燕 雁 蝉 蝶 鹤 马 剑 琴 棋 书 画 酒 茶 灯 烛 钟 鼓 帆 桥 路 城 关 塞 沙 湖 海 溪 泉 池 塘 田 园 村 家 门 窗 楼 阁 殿 宫 寺 庙 塔 碑 墓 晨 暮 朝 夕 重阳 清明 除夕 元宵 端午 七夕 登高 怀古 隐逸 闺怨 悼亡 咏物 羁旅 友情 师生 父母 兄弟 夫妻 战争 丰收 狩猎 垂钓 饮酒 品茶 弈棋 抚琴 探梅 观瀑 赤壁 边关 疆场 功名 归隐 隐居 村居 牧童 渔父 农夫 商人 客人 主人 儿女 佳人 美人 少年 老人 故人 知己 相逢 相遇 聚会 宴饮 重逢 梦境 生死 光阴 年华 白发 功业 事业 学问 读书 科举 及第 落第 做官 贬谪 流放 囚禁 家书 书信 音信 消息 前程 命运 天道 人心 世事 人生 感悟 禅意 佛理 道家 神仙 鬼神 蝴蝶 庄周 屈原 李白 杜甫 苏轼 陶渊明 诸葛亮 岳飞 文天祥').split(/\s+/);
const FORMS=(process.env.THEME_FORMS||'wujue').split(',');
let noWords=[],lowHit=[],totalPoems=0,hitPoems=0,hitLines=0,allLines=0;
console.log('词库主题数:',Object.keys(TL.lib).length);
for(const t of THEMES){
  const t0=Date.now();const words=TL.words(t);const tWord=Date.now()-t0;
  if(!words.length){noWords.push(t);continue;}
  B.els['theme'].value=t;
  let poemHit=0,poemTotal=0;
  for(const f of FORMS){
    L.state.form=f;L.state.mood='jing';L.state.nonce++;
    L.generateOffline();
    const p=L.state.poem;if(!p||!p.lines)continue;
    totalPoems++;poemTotal++;
    let h=0;
    for(const line of p.lines){
      allLines++;
      if(words.some(w=>line.indexOf(w)>=0)){h++;hitLines++;}
    }
    if(h>0){poemHit++;hitPoems++;}
  }
  if(poemHit===0)lowHit.push(t+'(词:'+words.slice(0,3).join('/')+')');
}
console.log('测试主题:',THEMES.length,'  学到词为空:',noWords.length,noWords.join(' '));
console.log('生成诗:',totalPoems,'  至少一句命中主题词:',hitPoems,'('+(100*hitPoems/totalPoems).toFixed(1)+'%)');
console.log('句级命中:',hitLines+'/'+allLines,'('+(100*hitLines/allLines).toFixed(1)+'%)');
console.log('零命中主题:',lowHit.length,lowHit.slice(0,30).join(' '));
if(noWords.length||hitPoems/totalPoems<0.9)process.exit(1);
