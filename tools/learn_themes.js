/*
 * 从全量真实语料自动学习「主题 → 特征词」词库。
 * 不手工写任何主题关键词：主题候选本身也由语料词频自动选出。
 * 产出：theme_library.json  { total, df, themes:{词:[特征词...]} }
 */
const fs = require('fs'), vm = require('vm'), path = require('path');
const REPO = path.resolve(__dirname, '..');

function loadCorpus() {
  const ctx = { window: {} };
  vm.createContext(ctx);
  const dir = path.join(REPO, 'poem_full');
  // 只读句子分片 f*.js，结构分片 m_* 不参与词频统计
  for (const f of fs.readdirSync(dir).filter(x => /^f\d+\.js$/.test(x))) {
    vm.runInContext(fs.readFileSync(path.join(dir, f), 'utf8'), ctx);
  }
  return ctx.window.PL_FULL;
}

const FULL = loadCorpus();
const sentences = [];
for (const len in FULL) {
  const raw = FULL[len];
  const arr = Array.isArray(raw) ? raw : String(raw).split('\n');
  for (const s of arr) if (s && typeof s === 'string') sentences.push(s);
}
console.error('语料句数:', sentences.length);

/* ---------- 1. 全局二字词频（按句计，一句一词只计一次） ---------- */
const gDF = Object.create(null);
const gDF1 = Object.create(null);
for (let i = 0; i < sentences.length; i++) {
  const s = sentences[i];
  const seen2 = new Set(), seen1 = new Set();
  for (let j = 0; j < s.length - 1; j++) seen2.add(s.slice(j, j + 2));
  for (let j = 0; j < s.length; j++) seen1.add(s.charAt(j));
  for (const w of seen2) gDF[w] = (gDF[w] || 0) + 1;
  for (const w of seen1) gDF1[w] = (gDF1[w] || 0) + 1;
}
const TOTAL = sentences.length;
console.error('二字词种数:', Object.keys(gDF).length, ' 单字种数:', Object.keys(gDF1).length);

/* ---------- 2. 候选主题：语料里自动挑高频实词 ---------- */
// 虚词/泛字不属"主题"：按语料自身频次剔除最高频的一小段，而不是人工列词表
const freqSorted2 = Object.keys(gDF).sort((a, b) => gDF[b] - gDF[a]);
const freqSorted1 = Object.keys(gDF1).sort((a, b) => gDF1[b] - gDF1[a]);
// 候选不按排名硬切：按绝对频纳入，由后面的 lift 自动淘汰虚词（"不/何/之"共现无特征）
const cand2 = freqSorted2.filter(w => gDF[w] >= 80).slice(0, 14000);
const cand1 = freqSorted1.filter(w => gDF1[w] >= 500);
const candSet = new Set([...cand2, ...cand1]);
console.error('候选主题: 二字', cand2.length, ' 单字', cand1.length);

/* ---------- 3. 一次遍历统计共现 ---------- */
// co[w] = Map(共现词 -> 次数)；DF[w] 已有，可直接算 lift
const co = Object.create(null);
for (let i = 0; i < sentences.length; i++) {
  const s = sentences[i];
  const bgs = new Set();
  for (let j = 0; j < s.length - 1; j++) bgs.add(s.slice(j, j + 2));
  for (let j = 0; j < s.length; j++) bgs.add(s.charAt(j));
  for (const w of bgs) {
    if (!candSet.has(w)) continue;
    let m = co[w];
    if (!m) { m = new Map(); co[w] = m; }
    for (const u of bgs) if (u !== w) m.set(u, (m.get(u) || 0) + 1);
  }
}
console.error('共现表条目:', Object.keys(co).length);

/* ---------- 4. TF-IDF / lift 提炼每个主题的特征词 ---------- */
const themes = Object.create(null);
const themeDF = Object.create(null);
let nonempty = 0;
for (const w of candSet) {
  const m = co[w];
  if (!m) continue;
  const n = w.length === 1 ? gDF1[w] : gDF[w];
  const scored = [];
  for (const [u, c] of m) {
    if (c < 40) continue;                       // 至少 40 句共现，避免噪声
    // 特征词只取二字搭配：古诗里成词的是二字组合，单字作为特征信息量低且易带虚字
    if (u.length !== 2) continue;
    const bu = gDF[u];
    if (!bu) continue;
    // 特征词自身不能是全语料泛滥的泛词（如"人不何此"），否则 lift 再高也无信息量
    if (bu / TOTAL > 0.10) continue;
    // lift：主题句里的出现率 / 全语料出现率；再乘共现次数做置信度加权
    const lift = (c / n) / (bu / TOTAL);
    if (lift < 2.2) continue;
    scored.push({ u, lift, c, score: lift * Math.log(1 + c) });
  }
  scored.sort((a, b) => b.score - a.score);
  const words = scored.slice(0, 48).map(x => x.u);
  if (words.length >= 6) { themes[w] = words; themeDF[w] = n; nonempty++; }
}
console.error('学到有效主题:', nonempty);

const out = {
  total: TOTAL,
  method: 'corpus bigram co-occurrence TF-IDF/lift, no hand-written keywords',
  df: Object.assign({}, themeDF),
  themes: themes
};
const dst = path.join(__dirname, 'theme_library.json');
fs.writeFileSync(dst, JSON.stringify(out));
console.error('写出:', dst, (fs.statSync(dst).size / 1024).toFixed(0) + 'KB');

/* 抽样打印，人工核验学到的不是垃圾 */
const probes = process.argv.slice(2);
if (probes.length) for (const p of probes) console.log(p, 'DF=' + themeDF[p], '=>', (themes[p] || []).join(' '));
