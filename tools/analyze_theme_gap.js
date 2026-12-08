/* 统计当前主题映射的覆盖缺口：哪些常见主题会被随机补意象 */
const {bootFull}=require('./harness_full.js');
const B=bootFull('lab3.html'), L=B.ctx.__L3;
const S=B.ctx;
const singles='梅兰菊松柏柳燕雁蝉蝶鹤马剑琴棋书画酒茶灯烛钟鼓帆桥路城关塞沙江湖海河溪泉池塘田园村家门窗楼阁殿宫寺庙塔碑墓春夏秋冬晨暮朝夕'.split('');
const doubles='重阳 清明 中秋 除夕 元宵 端午 七夕 登高 送别 思乡 怀古 边塞 田园 隐逸 闺怨 相思 悼亡 咏物 羁旅 友情 师生 父母 兄弟 夫妻 战争 丰收 狩猎 垂钓 饮酒 品茶 弈棋 抚琴 赏花 探梅 观瀑 望月 听雨 观雪 泛舟 赤壁 西湖 泰山 黄河 长江 洞庭 江南 塞北 边关 疆场 功名 归隐 隐居 山居 村居 牧童 渔父 农夫 商人 客人 主人 儿女 佳人 美人 少年 老人 故人 知己 相逢 相遇 聚会 宴饮 离别 别离 相逢 重逢 梦境 梦境 生死 光阴 岁月 年华 青春 白发 白发 功业 事业 学问 读书 科举 及第 落第 做官 贬谪 流放 囚禁 归乡 还乡 思归 望乡 家书 书信 音信 消息 前程 命运 天道 人心 世事 人生 感悟 禅意 佛理 道家 神仙 鬼神 梦境 蝴蝶 庄周 屈原 李白 杜甫 苏轼 陶渊明 诸葛亮 岳飞 文天祥'.split(/\s+/);
const themes=[...singles,...doubles];
const rows=themes.map(t=>{
  const imgs=L.themeImgs(t);
  const tc=L.themeChars(t);
  // 语料中含主题任字的句子数（实测）
  let n=0;
  const chars=Object.keys(tc);
  for(const len in S.PL_FULL){ const arr=S.PL_FULL[len]; for(let i=0;i<arr.length;i++){ const s=arr[i]; for(const c of chars) if(s.indexOf(c)>=0){n++;break;} } }
  return {t,imgs:imgs.length,chars:chars.length,corpus:n};
});
const miss=rows.filter(r=>r.imgs===0);
console.log('测试主题数:',themes.length,'  无意象映射(会随机补):',miss.length);
console.log('全部无映射主题:'); console.log(miss.map(r=>r.t).join(' '));
console.log('\n无映射但语料句数>100 的（本可学好却没学好）:',miss.filter(r=>r.corpus>100).length);
console.log(miss.filter(r=>r.corpus>100).map(r=>r.t+':'+r.corpus).join(' '));
