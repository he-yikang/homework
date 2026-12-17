/* 从已核对的《红楼梦》诗词原文（tools/honglou_poems.json）学习人物口吻：
   1) 每个人物（daiyu/baoyu/baochai/tanchun/xiangyun）的意象偏好（按命中次数）
   2) 高频二字词（去掉虚字后的实词），用于描述人物用词
   3) 统计结果写入 honglou_lib.js（window.HONGLOU），页面据此覆盖 PARTY_PERSONAE 的 keys 与描述
   数据驱动，无手写关键词；诗原文逐字来自公开来源（见 json.source）。 */
const fs = require('fs'), path = require('path'), vm = require('vm');
const REPO = path.resolve(__dirname, '..');
const J = JSON.parse(fs.readFileSync(path.join(REPO, 'tools', 'honglou_poems.json'), 'utf8'));

/* 取 lab3.html 的 IMG 意象词表（单一来源）：把 var IMG={...}; 段放进 vm 求值 */
const html = fs.readFileSync(path.join(REPO, 'lab3.html'), 'utf8');
const a = html.indexOf('var IMG={');
const b = html.indexOf('\n};', a);
if (a < 0 || b < 0) throw new Error('找不到 IMG 定义');
const sandbox = {};
vm.createContext(sandbox);
vm.runInContext(html.slice(a, b + 3) + '\nthis.__IMG=IMG;', sandbox);
const IMG = sandbox.__IMG;
const IMG_KEYS = Object.keys(IMG).map(k => ({ key: k, name: IMG[k].n, words: (IMG[k].w || []).concat(IMG[k].n && IMG[k].n.length === 1 ? [IMG[k].n] : []) }));

const STOP = new Set('之其而以于也矣兮哉不无有是此则乃与及并如在所为'.split(''));
const byPersona = {};
for (const p of J.poems) {
  const k = p.persona === 'other' ? 'other' : p.persona;
  (byPersona[k] = byPersona[k] || []).push(p);
}
const personas = {};
for (const k of ['daiyu', 'baoyu', 'baochai', 'tanchun', 'xiangyun']) {
  const poems = byPersona[k] || [];
  const lines = []; poems.forEach(p => p.lines.forEach(l => lines.push(l)));
  const imgCount = {};
  for (const im of IMG_KEYS) {
    let c = 0;
    for (const w of im.words) for (const l of lines) if (l.indexOf(w) >= 0) c++;
    if (c) imgCount[im.key] = c;
  }
  const w2 = {};
  for (const l of lines) for (let i = 0; i + 1 < l.length; i++) {
    const w = l.slice(i, i + 2);
    if ([...w].some(c => STOP.has(c))) continue;
    w2[w] = (w2[w] || 0) + 1;
  }
  const topWords = Object.keys(w2).filter(w => w2[w] >= 2).sort((x, y) => w2[y] - w2[x]).slice(0, 24);
  const topImgs = Object.keys(imgCount).sort((x, y) => imgCount[y] - imgCount[x]).slice(0, 5);
  personas[k] = { poems: poems.length, lines: lines.length, imgs: topImgs, imgCount, words: topWords, titles: poems.map(p => p.title) };
  console.log('\n' + k, '诗', poems.length, '句', lines.length);
  console.log('  意象:', topImgs.map(x => x + '(' + imgCount[x] + ')').join(' '));
  console.log('  高频词:', topWords.slice(0, 16).join(' '));
}
const lib = {
  source: J.source, note: J.note,
  stats: {
    poems: J.poems.length,
    lines: J.poems.reduce((acc, p) => acc + p.lines.length, 0),
    personas: Object.fromEntries(Object.entries(personas).map(([k, v]) => [k, { poems: v.poems, lines: v.lines }]))
  },
  personas
};
const out = 'window.HONGLOU=' + JSON.stringify(lib) + ';\n';
fs.writeFileSync(path.join(REPO, 'honglou_lib.js'), out, 'utf8');
console.log('\n写入 honglou_lib.js', out.length, '字节；诗', lib.stats.poems, '首 /', lib.stats.lines, '句');
