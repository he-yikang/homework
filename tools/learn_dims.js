/* 四类词库学习（全部来自 217.8 万句全量语料，不手搓词表）：
   1) 情感词：5 个情绪句池（byEmo）TF-IDF/lift 学出每个基调的特征词
   2) 动态词：m_skel 的 {V} 动词占位骨架与真实句对齐，学出单字动词与双字动词
   3) 空间词：语料高频二字词按处所/方位后缀 + 地名用词筛选
   4) 时间词：语料高频二字词按时间语素后缀筛选
   输出 dims_library.js -> window.DIM4 = {emo, emoAll, verbs, space, time}
   用法：node tools/learn_dims.js */
const fs = require('fs'), vm = require('vm'), path = require('path');
const REPO = path.resolve(__dirname, '..');
const html0 = fs.readFileSync(path.join(REPO, 'lab3.html'), 'utf8');

/* ---------- 1. 载入全量语料与元数据 ---------- */
const ctx = { window: {} };
vm.createContext(ctx);
for (const f of fs.readdirSync(path.join(REPO, 'poem_full'))) {
  if (/^f\d+\.js$/.test(f)) vm.runInContext(fs.readFileSync(path.join(REPO, 'poem_full', f), 'utf8'), ctx);
}
const PL_FULL = ctx.window.PL_FULL;
const sentences = [];
for (const len in PL_FULL) {
  const arr = String(PL_FULL[len]).split('\n');
  for (const s of arr) if (s) sentences.push(s);
  PL_FULL[len] = arr;
}
console.log('语料句数:', sentences.length);

/* ---------- 2. 全局二字词 DF ---------- */
const gDF = new Map();
let totalBig = 0;
for (const s of sentences) {
  const seen = new Set();
  for (let i = 0; i + 1 < s.length; i++) {
    const w = s.slice(i, i + 2);
    if (seen.has(w)) continue;
    seen.add(w);
    gDF.set(w, (gDF.get(w) || 0) + 1);
    totalBig++;
  }
}
const TOTAL = sentences.length;
console.log('global bigram DF:', gDF.size);
/* 全局单字 DF（供情感词单字学习） */
const gDF1 = new Map();
for (const s of sentences) {
  const seen = new Set();
  for (const ch of s) { if (seen.has(ch)) continue; seen.add(ch); gDF1.set(ch, (gDF1.get(ch) || 0) + 1); }
}
/* 意象字表（从 lab3.html 的 IMG 取）：动词单字学习时排除意象名词字，避免「风/水/花/山」被当动词 */
const im = html0.match(/var IMG=\{([\s\S]*?)\n\};/);
const ibox = {}; vm.createContext(ibox);
vm.runInContext('var IMG={' + (im ? im[1] : '') + '\n};\nthis.__I=IMG;', ibox);
const IMG_CHARS = new Set('风雨春秋夏冬夜'.split(''));
Object.values(ibox.__I || {}).forEach(function (o) { if (o && o.n) IMG_CHARS.add(o.n); });

/* ---------- 3. 情感词：5 个情绪池 lift ---------- */
const tagCtx = { window: {} }; vm.createContext(tagCtx);
vm.runInContext(fs.readFileSync(path.join(REPO, 'poem_full', 'm_tag.js'), 'utf8'), tagCtx);
const byEmo = tagCtx.window.PL_META.byEmo;
const emo = {};
const STOPCH = new Set('之其而以于也矣兮哉不无有是此则乃与及并如在所为'.split(''));
for (const mood of Object.keys(byEmo)) {
  const pool = byEmo[mood], nPool = pool.length;
  const df = new Map();
  for (const s of pool) {
    const seen = new Set();
    for (let i = 0; i + 1 < s.length; i++) {
      const w = s.slice(i, i + 2);
      if (seen.has(w)) continue;
      seen.add(w);
      df.set(w, (df.get(w) || 0) + 1);
    }
  }
  const scored = [];
  for (const [w, c] of df) {
    if (c < 30) continue;
    const g = gDF.get(w) || 0;
    if (!g) continue;
    if (g / TOTAL > 0.12) continue;                 // 泛词不要
    if ([...w].some(ch => STOPCH.has(ch))) continue; // 虚字组成词不要
    const lift = (c / nPool) / (g / TOTAL);
    if (lift < 2.4) continue;
    scored.push({ w, c, lift, score: lift * Math.log(1 + c) });
  }
  scored.sort((a, b) => b.score - a.score);
  const words = scored.slice(0, 90).map(x => x.w);
  /* 单字情感词：池内单字 DF vs 全局单字 DF 的 lift（如 愁/恨/泪/喜/笑） */
  const cdf = new Map();
  for (const s of pool) { const seen = new Set(); for (const ch of s) { if (seen.has(ch)) continue; seen.add(ch); cdf.set(ch, (cdf.get(ch) || 0) + 1); } }
  const csc = [];
  for (const [ch, c] of cdf) {
    if (c < 200) continue;
    const g = gDF1.get(ch) || 0; if (!g) continue;
    if (g / TOTAL > 0.15) continue;
    if (STOPCH.has(ch)) continue;
    const lift = (c / nPool) / (g / TOTAL);
    if (lift < 1.6) continue;
    csc.push({ ch, score: lift * Math.log(1 + c) });
  }
  csc.sort((a, b) => b.score - a.score);
  const chars = csc.slice(0, 24).map(x => x.ch);
  emo[mood] = words.concat(chars);
  console.log('emo', mood, pool.length, '->', emo[mood].length, '单字:', chars.join(''), '词:', words.slice(0, 8).join(' '));
}
const emoAll = [...new Set(Object.values(emo).flat())];

/* ---------- 4. 动态词：{V} 骨架对齐 ---------- */
const skCtx = { window: {} }; vm.createContext(skCtx);
vm.runInContext(fs.readFileSync(path.join(REPO, 'poem_full', 'm_skel.js'), 'utf8'), skCtx);
const skel = skCtx.window.PL_META.skeleton;
const vSet = {}, vvSet = {};
for (const len of Object.keys(skel)) {
  vSet[len] = new Set(); vvSet[len] = new Set();
  for (const s of skel[len]) {
    if (s.indexOf('{I}') >= 0) continue;
    if (s.indexOf('{V}{V}') >= 0) vvSet[len].add(s);
    else if (s.indexOf('{V}') >= 0) vSet[len].add(s);
  }
}
const vChar = new Map(), vWord = new Map();
for (const s of sentences) {
  const len = s.length;
  if (len < 2 || len > 9) continue;
  const vs = vSet[len], vvs = vvSet[len];
  if (!vs && !vvs) continue;
  if (vs && vs.size) {
    for (let k = 0; k < len; k++) {
      const p = s.slice(0, k) + '{V}' + s.slice(k + 1);
      if (vs.has(p)) { const c = s[k]; vChar.set(c, (vChar.get(c) || 0) + 1); }
    }
  }
  if (vvs && vvs.size) {
    for (let k = 0; k + 1 < len; k++) {
      const p = s.slice(0, k) + '{V}{V}' + s.slice(k + 2);
      if (vvs.has(p)) { const w = s.slice(k, k + 2); vWord.set(w, (vWord.get(w) || 0) + 1); }
    }
  }
}
/* 单字动词：{V} 位命中次数 / 全语料字频 >= 0.15 才算（过滤 路/边/长/东 等偶入动词位的名词） */
const verbsChar = [...vChar].filter(x => x[1] >= 80 && !IMG_CHARS.has(x[0]))
  .map(x => ({ ch: x[0], c: x[1], r: x[1] / (gDF1.get(x[0]) || 1) }))
  .filter(o => o.r >= 0.15).sort((a, b) => b.c - a.c).slice(0, 200).map(o => o.ch);
const verbsWord = [...vWord].filter(x => x[1] >= 12 && x[0][0] !== x[0][1] && x[1] / (gDF.get(x[0]) || 1) >= 0.35)
  .sort((a, b) => b[1] - a[1]).slice(0, 200).map(x => x[0]);
console.log('verbs char ratio kept', verbsChar.length, verbsChar.slice(0, 30).join(''));
console.log('verbs char', verbsChar.length, verbsChar.slice(0, 24).join(''));
console.log('verbs word', verbsWord.length, verbsWord.slice(0, 20).join(' '));

/* ---------- 5. 空间词 / 时间词：语料高频二字词 + 语素后缀 ---------- */
const SPACE_SUFFIX = new Set('上中下里外前后边畔头际涯处间旁'.split(''));
const TIME_SUFFIX = new Set('夜朝暮晨昏晓夕年岁载更旦宵午刻日时古今昔昨春夏秋冬晚早'.split(''));
/* 地名表也从 lab3.html 的 PLACE_IMG 取（单一来源） */
const pa = html0.indexOf('var PLACE_IMG={');
const pb = html0.indexOf('\n};', pa);
const pbox = {}; vm.createContext(pbox);
vm.runInContext(html0.slice(pa, pb + 3) + '\nthis.__PI=PLACE_IMG;', pbox);
const PLACE_NAMES = new Set(Object.keys(pbox.__PI));
const cand = [...gDF].filter(x => x[1] >= 80).map(x => x[0]);
const space = [], time = [];
for (const w of cand) {
  const [a, b] = [w[0], w[1]];
  if (SPACE_SUFFIX.has(b) || PLACE_NAMES.has(w)) space.push([w, gDF.get(w)]);
  if (TIME_SUFFIX.has(b)) time.push([w, gDF.get(w)]);
}
space.sort((x, y) => y[1] - x[1]);
time.sort((x, y) => y[1] - x[1]);
const spaceWords = space.slice(0, 220).map(x => x[0]);
/* 时间词再补单字：时间语素字里全语料高频的（日/春/秋/夜/年/时/朝/暮…），覆盖「宵风」「春雁」这类无二字时间词的句子 */
const singleTime = [...gDF1].filter(x => x[1] >= 800 && TIME_SUFFIX.has(x[0])).sort((a, b) => b[1] - a[1]).map(x => x[0]).slice(0, 26);
const timeWords = [...new Set(time.slice(0, 220).map(x => x[0]).concat(singleTime))];
console.log('time single:', singleTime.join(''));
console.log('space', spaceWords.length, spaceWords.slice(0, 30).join(' '));
console.log('time', timeWords.length, timeWords.slice(0, 30).join(' '));

const out = {
  method: 'emo=byEmo pool lift; verbs=skeleton {V} alignment; space/time=corpus bigram DF + suffix morphemes',
  counts: { emo: Object.fromEntries(Object.entries(emo).map(([k, v]) => [k, v.length])), verbsChar: verbsChar.length, verbsWord: verbsWord.length, space: spaceWords.length, time: timeWords.length },
  emo, emoAll, verbsChar, verbsWord, space: spaceWords, time: timeWords
};
fs.writeFileSync(path.join(REPO, 'dims_library.js'), 'window.DIM4=' + JSON.stringify(out) + ';\n', 'utf8');
console.log('写入 dims_library.js');
