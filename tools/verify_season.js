/* lab3 季节一致性回归测试（verify_season.js）
 *
 * 用法：node tools/verify_season.js
 *
 * 检验：主题里明确写了某个季节时，生成的诗句不得出现其他季节的专属景物。
 * 复用 verify_tightness.js 的 vm 沙箱思路：在 lab3 的 IIFE 内注入 window.__L3，
 * 加载真实 poem_lib.js + poem_full/*，再调 generateOffline() 跑真实生成链路。
 */
const fs = require('fs'), vm = require('vm'), path = require('path');
const REPO = path.resolve(__dirname, '..');

const ctx2d = new Proxy({}, { get: (t, k) => {
  if (k === 'canvas') return { width: 800, height: 600 };
  if (k === 'createLinearGradient' || k === 'createRadialGradient') return () => ({ addColorStop() {} });
  if (k === 'measureText') return () => ({ width: 10 });
  if (k === 'getImageData') return () => ({ data: [] });
  return () => {};
}});

function makeEnv() {
  const els = {};
  function mkEl(id) {
    const target = { id: id || '', value: '', textContent: '', innerHTML: '', style: {}, className: '',
      checked: false, selectedIndex: 0, options: [], length: 0, children: [], childNodes: [], dataset: {},
      offsetWidth: 800, offsetHeight: 600, scrollHeight: 2000, scrollTop: 0, scrollWidth: 1200,
      tagName: 'DIV', nodeType: 1, firstChild: null, lastChild: null, parentNode: null };
    return new Proxy(target, {
      get(t, k) {
        if (k in t) return t[k];
        if (k === 'getContext') return () => ctx2d;
        if (k === 'getBoundingClientRect') return () => ({ top: 0, left: 0, width: 800, height: 600, right: 800, bottom: 600 });
        if (k === 'querySelectorAll') return () => [];
        if (k === 'querySelector') return () => null;
        if (k === 'closest') return () => null;
        if (k === 'getElementsByTagName') return () => [];
        if (k === 'getAttribute') return () => null;
        if (k === 'setAttribute' || k === 'removeAttribute') return () => {};
        if (k === 'hasAttribute') return () => false;
        if (k === 'appendChild') return (c) => { t.children.push(c); return c; };
        if (k === 'removeChild' || k === 'insertBefore' || k === 'replaceChild') return () => {};
        if (k === 'addEventListener' || k === 'removeEventListener') return () => {};
        if (k === 'focus' || k === 'blur' || k === 'click' || k === 'scrollIntoView') return () => {};
        if (k === 'classList') return { add() {}, remove() {}, contains() { return false; }, toggle() {} };
        if (typeof k === 'symbol') return undefined;
        return function () { return mkEl(); };
      },
      set(t, k, v) { t[k] = v; return true; }
    });
  }
  const getEl = id => { if (!els[id]) els[id] = mkEl(id); return els[id]; };
  const document = { getElementById: getEl, createElement: () => mkEl(), createElementNS: () => mkEl(),
    head: mkEl('head'), body: mkEl('body'), documentElement: mkEl('html'),
    querySelectorAll: () => [], querySelector: () => null, addEventListener() {},
    getElementsByTagName: () => [], createTextNode: () => mkEl(), title: 't',
    fonts: { ready: Promise.resolve() }, createEvent: () => ({ initEvent() {} }) };
  const sandbox = {};
  sandbox.window = sandbox; sandbox.document = document; sandbox.console = console;
  sandbox.location = { pathname: '/lab3.html', hash: '', href: 'http://x/lab3.html', search: '' };
  sandbox.history = { pushState() {}, replaceState() {} };
  sandbox.navigator = { userAgent: 'node', clipboard: { writeText() {} }, language: 'zh-CN' };
  sandbox.localStorage = { _d: {}, getItem(k) { return this._d[k] || null; }, setItem(k, v) { this._d[k] = v; }, removeItem(k) { delete this._d[k]; } };
  sandbox.addEventListener = () => {}; sandbox.removeEventListener = () => {};
  sandbox.requestAnimationFrame = () => 0; sandbox.cancelAnimationFrame = () => {};
  sandbox.setTimeout = () => 0; sandbox.clearTimeout = () => {};
  sandbox.setInterval = () => 0; sandbox.clearInterval = () => {};
  sandbox.requestIdleCallback = () => 0; sandbox.cancelIdleCallback = () => {};
  sandbox.matchMedia = () => ({ matches: false, addListener() {}, removeListener() {}, addEventListener() {}, removeEventListener() {} });
  sandbox.fetch = () => Promise.resolve({ ok: false, json: () => ({}) });
  sandbox.innerWidth = 1200; sandbox.innerHeight = 800; sandbox.scrollY = 0; sandbox.devicePixelRatio = 1;
  sandbox.alert = () => {}; sandbox.confirm = () => true; sandbox.prompt = () => null;
  sandbox.getComputedStyle = () => ({ getPropertyValue: () => '' });
  sandbox.MutationObserver = class { observe() {} disconnect() {} };
  sandbox.IntersectionObserver = class { observe() {} disconnect() {} };
  sandbox.ResizeObserver = class { observe() {} disconnect() {} };
  sandbox.Image = class { constructor() { this.width = 0; this.height = 0; } set src(v) {} };
  sandbox.performance = { now: () => Date.now() };
  sandbox.crypto = { randomUUID: () => 'uuid-' + Math.random() };
  return { sandbox, els };
}

function injectApi(html) {
  const api = 'window.__L3={state:state,generateOffline:generateOffline,factoryPoem:factoryPoem,plKeys:plKeys,IMG:IMG,THEME:THEME,PL:PL,MOOD:MOOD,FORMS:FORMS};\n'
    + 'if(typeof TUNE!=="undefined")window.__L3.TUNE=TUNE;\n'
    + 'if(typeof seasonOfTheme==="function")window.__L3.seasonOfTheme=seasonOfTheme;\n'
    + 'if(typeof seasonClashWord==="function")window.__L3.seasonClashWord=seasonClashWord;\n'
    + 'if(typeof poemSeasonClash==="function")window.__L3.poemSeasonClash=poemSeasonClash;\n';
  // 兼容 LF / CRLF（git checkout 会按 core.autocrlf 转换行尾）
  const nl = html.indexOf('\r\nbuildSelects();') >= 0 ? '\r\n' : '\n';
  const marker = nl + 'buildSelects();' + nl + '})();';
  if (html.indexOf(marker) < 0) throw new Error('注入锚点未找到：lab3.html 的 IIFE 结构可能变了');
  return html.replace(marker, nl + api + 'buildSelects();' + nl + '})();');
}

function boot(html) {
  const { sandbox, els } = makeEnv();
  const ctx = vm.createContext(sandbox);
  vm.runInContext(fs.readFileSync(REPO + '/poem_lib.js', 'utf8'), ctx);
  sandbox.PL = sandbox.PL;
  for (const f of fs.readdirSync(REPO + '/poem_full')) vm.runInContext(fs.readFileSync(REPO + '/poem_full/' + f, 'utf8'), ctx);
  const blocks = [...injectApi(html).matchAll(/<script(?![^>]*\bsrc=)[^>]*>([\s\S]*?)<\/script>/g)].map(m => m[1]);
  blocks.forEach(b => { try { vm.runInContext(b, ctx); } catch (e) { console.log('  脚本块异常:', e.message); } });
  try { vm.runInContext('if(window.PL_FULL&&window.PL_META&&typeof fullActivate==="function")fullActivate();', ctx); }
  catch (e) { console.log('  fullActivate 异常:', e.message); }
  if (!ctx.__L3) throw new Error('未能注入 __L3 接口');
  return { ctx, els };
}

/* 季节专属景物词：只收明确不会出现在其他季节的词，避免误杀。
   测试判定用；修复后的 lab3 内部词表应与此保持一致。 */
const WORDS = {
  spring: ['春', '东风', '桃花', '杏花', '柳絮', '莺', '燕', '芳草', '桃李'],
  summer: ['夏', '荷花', '莲', '蝉', '蛙', '暑', '炎', '纳凉', '绿荫'],
  autumn: ['秋', '枫', '桂', '菊', '落叶', '雁', '霜月', '霜天'],
  winter: ['冬', '雪', '冰', '梅', '腊', '朔风', '冻']
};
const CASES = [
  { theme: '秋夜江边', season: 'autumn' },
  { theme: '秋夜', season: 'autumn' },
  { theme: '春日', season: 'spring' },
  { theme: '夏日', season: 'summer' },
  { theme: '雪落寒江', season: 'winter' }
];
const FORMS = ['wujue', 'qijue', 'qilv', 'wulv'];
const MOODS = ['jing', 'bei', 'xi', 'zhuang', 'you'];
const N = Number(process.env.N || 24);

const html = fs.readFileSync(REPO + '/lab3.html', 'utf8');
const B = boot(html);
console.log('DIAG guard=' + !!B.ctx.__SEASON_GUARD__
  + ' wrapped=' + /original\.apply/.test(String(B.ctx.__L3.generateOffline))
  + ' seasonFn=' + (typeof B.ctx.__L3.seasonOfTheme));
let bad = 0, total = 0;
console.log('季节一致性回归：每个主题 × ' + (MOODS.length * N) + ' 次生成\n');
for (const c of CASES) {
  let clash = 0, samples = [];
  for (let k = 0; k < N; k++) {
    for (const mood of MOODS) {
      const L = B.ctx.__L3;
      L.state.mood = mood; L.state.form = FORMS[k % FORMS.length]; L.state.nonce = k;
      const tel = B.els['theme'] || (B.els['theme'] = B.ctx.document.getElementById('theme'));
      tel.value = c.theme;
      L.generateOffline();
      const p = L.state.poem;
      if (!p || !p.lines) continue;
      const text = p.lines.join('');
      total++;
      for (const other of Object.keys(WORDS)) {
        if (other === c.season) continue;
        const hit = WORDS[other].find(w => text.indexOf(w) >= 0);
        if (hit) {
          clash++;
          if (samples.length < 3) samples.push('[' + other + ':' + hit + '] ' + text);
          break;
        }
      }
    }
  }
  bad += clash;
  console.log(c.theme.padEnd(8) + ' 冲突 ' + String(clash).padStart(3) + '/' + (N * MOODS.length));
  samples.forEach(s => console.log('    ' + s));
}
console.log('\n合计冲突：' + bad + '/' + total);
process.exit(bad ? 1 : 0);
