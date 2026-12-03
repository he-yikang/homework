/* lab3 诗歌评估系统回归测试（verify_eval.js）
 *
 * 用法：node tools/verify_eval.js
 *
 * 检验：
 *  1) 面板结构与编号连续（①…⑪）、注入块各恰好一处；
 *  2) Spearman ρ 公式（完美 / 倒序 / 已知样例）；
 *  3) Poetry-Tree 降级链：深度有序、八维不重复、每步仅删一种优点且字符改动 ≤15%；
 *  4) 八种降级器逐一起效；
 *  5) 盲排提交流程：按真值排序应得 ρ=1；
 *  6) 既有生成链路未被破坏。
 */
const fs = require('fs'), vm = require('vm'), path = require('path');
const REPO = path.resolve(__dirname, '..');
const html = fs.readFileSync(REPO + '/lab3.html', 'utf8');

const ctx2d = new Proxy({}, { get: (t, k) => {
  if (k === 'canvas') return { width: 800, height: 600 };
  if (k === 'createLinearGradient' || k === 'createRadialGradient') return () => ({ addColorStop() {} });
  if (k === 'measureText') return () => ({ width: 10 });
  if (k === 'getImageData') return () => ({ data: [] });
  return () => {};
}});
const selectVals = {};

function mkEl(id) {
  const target = { id: id || '', value: '', textContent: '', innerHTML: '', style: {}, className: '',
    checked: false, selectedIndex: 0, options: [], length: 0, children: [], childNodes: [], dataset: {},
    offsetWidth: 800, offsetHeight: 600, scrollHeight: 2000, scrollTop: 0, scrollWidth: 1200,
    tagName: 'DIV', nodeType: 1, hidden: false, disabled: false };
  return new Proxy(target, {
    get(t, k) {
      if (k in t) return t[k];
      if (k === 'getContext') return () => ctx2d;
      if (k === 'getBoundingClientRect') return () => ({ top: 0, left: 0, width: 800, height: 600, right: 800, bottom: 600 });
      if (k === 'querySelectorAll') return (sel) => {
        const src = t.innerHTML || '';
        if (/data-eval-rank/.test(sel)) {
          return [...src.matchAll(/data-eval-rank="(\d+)"/g)].map(m => ({
            value: selectVals['rank' + m[1]] || '',
            getAttribute: () => m[1]
          }));
        }
        if (/data-eval-batch/.test(sel)) {
          return [...src.matchAll(/data-eval-batch="(\d+)"/g)].map(m => ({
            value: selectVals['batch' + m[1]] || '',
            getAttribute: () => m[1]
          }));
        }
        if (/data-eval-dim="(\d+)"/.test(sel)) {
          const idx = sel.match(/data-eval-dim="(\d+)"/)[1];
          return [...src.matchAll(/data-eval-merit="([^"]+)"/g)].map(m => ({
            value: selectVals['dim' + idx + '_' + m[1]] || '3',
            getAttribute: (a) => a === 'data-eval-merit' ? m[1] : null
          }));
        }
        return [];
      };
      if (k === 'querySelector') return (sel) => {
        const m = sel.match(/data-eval-avg="(\d+)"/);
        if (m) return mkEl('avg' + m[1]);
        return null;
      };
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

function makeEnv() {
  const els = {};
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

function injectApi(src) {
  const api = 'window.__L3={state:state,generateOffline:generateOffline,factoryPoem:factoryPoem,'
    + 'IMG:IMG,PL:PL,MOOD:MOOD,FORMS:FORMS};\n';
  // 兼容 LF / CRLF（git checkout 会按 core.autocrlf 转换行尾）
  const nl = src.indexOf('\r\nbuildSelects();') >= 0 ? '\r\n' : '\n';
  const marker = nl + 'buildSelects();' + nl + '})();';
  if (src.indexOf(marker) < 0) throw new Error('注入锚点未找到');
  return src.replace(marker, nl + api + 'buildSelects();' + nl + '})();');
}

function boot(src) {
  const { sandbox, els } = makeEnv();
  const ctx = vm.createContext(sandbox);
  vm.runInContext(fs.readFileSync(REPO + '/poem_lib.js', 'utf8'), ctx);
  for (const f of fs.readdirSync(REPO + '/poem_full')) vm.runInContext(fs.readFileSync(REPO + '/poem_full/' + f, 'utf8'), ctx);
  const blocks = [...injectApi(src).matchAll(/<script(?![^>]*\bsrc=)[^>]*>([\s\S]*?)<\/script>/g)].map(m => m[1]);
  blocks.forEach(b => { try { vm.runInContext(b, ctx); } catch (e) { console.log('  脚本块异常:', e.message); } });
  if (!ctx.__LAB3_EVAL__) throw new Error('未找到 __LAB3_EVAL__ 接口');
  if (!ctx.__L3) throw new Error('未找到 __L3 接口');
  return { ctx, els };
}

let fail = 0;
function ok(cond, name, extra) {
  if (cond) console.log('  PASS ' + name);
  else { fail++; console.log('  FAIL ' + name + (extra ? ' — ' + extra : '')); }
}

console.log('一、结构检查');
for (const [b, e] of [['/* ENH:EVAL-STYLE-BEGIN */', '/* ENH:EVAL-STYLE-END */'],
                      ['<!-- ENH:EVAL-HTML-BEGIN -->', '<!-- ENH:EVAL-HTML-END -->'],
                      ['/* ENH:EVAL-JS-BEGIN */', '/* ENH:EVAL-JS-END */']]) {
  ok(html.split(b).length === 2 && html.split(e).length === 2, '注入块唯一：' + b);
}
const nums = [...html.matchAll(/<h2>([①-⑪]) /g)].map(m => m[1]);
const expect = ['①','②','③','④','⑤','⑥','⑦','⑧','⑨','⑩'];
ok(JSON.stringify(nums) === JSON.stringify(expect), '面板编号连续 ①…⑩', nums.join(''));
ok(html.indexOf('id="evalStudio"') < html.indexOf('id="collection"'), '评估面板位于诗集面板之前');
ok(/href="#evalStudio"/.test(html), '顶栏含评审台入口');

console.log('\n二、Spearman ρ');
const B = boot(html), E = B.ctx.__LAB3_EVAL__;
ok(E.spearman([1,2,3,4,5],[1,2,3,4,5]) === 1, '完全一致 → 1');
ok(E.spearman([5,4,3,2,1],[1,2,3,4,5]) === -1, '完全倒序 → -1');
ok(Math.abs(E.spearman([1,3,2,4,5],[1,2,3,4,5]) - 0.9) < 1e-9, '一次相邻交换 → 0.9');

console.log('\n三、降级链（跨诗体 / 情感 / 主题）');
const L = B.ctx.__L3;
const forms = ['wujue','qijue','wulv','qilv','rumengling','tianjingsha'];
const moods = ['jing','bei','xi','zhuang','you'];
const themes = ['秋夜江边','春日','雪落寒江','思乡'];
let chains = 0, edges = 0, badDepth = 0, badMerit = 0, badEdit = 0, short = 0;
const meritUse = {};
for (const f of forms) for (const mood of moods) for (const theme of themes) {
  B.els['theme'].value = theme;
  L.state.form = f; L.state.mood = mood; L.state.nonce = chains;
  L.generateOffline();
  const root = L.state.poem;
  if (!root) continue;
  const chain = E.buildTree(root, { keys: L.state.keys.slice(), mood });
  chains++;
  if (chain.length < 3) short++;
  for (let i = 0; i < chain.length; i++) {
    if (chain[i].depth !== i) badDepth++;
    if (i > 0) {
      edges++;
      if (!E.validEdit(chain[i-1].poem, chain[i].poem)) badEdit++;
      meritUse[chain[i].merit] = (meritUse[chain[i].merit] || 0) + 1;
    }
  }
  const seen = chain.slice(1).map(x => x.merit);
  if (new Set(seen).size !== seen.length) badMerit++;
}
ok(chains >= 100, '生成链样本数 ' + chains);
ok(short === 0, '每条链至少 3 首', '短链 ' + short);
ok(badDepth === 0, '深度字段 0..n-1 连续', badDepth);
ok(badEdit === 0, '每条边 ≤15% 字符改动且行数/句长不变', badEdit + '/' + edges);
ok(badMerit === 0, '同一链中八维不重复', badMerit);
console.log('  八维被使用次数：' + JSON.stringify(meritUse));

console.log('\n四、八种降级器逐一可生成');
B.els['theme'].value = '秋夜江边';
L.state.form = 'wujue'; L.state.mood = 'jing'; L.state.nonce = 7;
L.generateOffline();
const root = L.state.poem, ctx = { keys: L.state.keys.slice(), mood: 'jing' };
for (const m of E.merits) {
  const out = E.editors[m.id](root, ctx);
  ok(!!out && out.merit === m.id && E.validEdit(root, out.poem), m.n + '（' + m.id + '）可生成且合规',
     out ? ('改动比 ' + (out.poem.lines.join('').length ? '' : '')) : '返回 null');
}

console.log('\n四之二、简单档（3 首 + 放大改动 + 提示高亮）');
{
  const easy = E.buildTree(root, {keys:L.state.keys.slice(),mood:'jing'}, 'easy');
  ok(easy.length===3, '简单档出 3 首', '实际 '+easy.length);
  ok(easy.every((x,i)=>x.depth===i), '简单档深度 0..2 连续');
  const loose = easy.slice(1).every(x=>E.validEditLoose(easy[x.depth-1].poem,x.poem));
  ok(loose, '简单档改动 ≤45% 且句长不变');
  // 简单档隔步取 D1/D3/D5，每步跨 2 处降级；困难档每步 1 处。
  // 单次有随机性，统计多组的「每步平均」改动比。
  let easySum=0,hardSum=0,easySteps=0,hardSteps=0,nSample=12;
  for (let k=0;k<nSample;k++){
    for (const [level,acc] of [['easy',1],['hard',0]]){
      const arr=E.buildTree(root,{keys:L.state.keys.slice(),mood:'jing'},level);
      for (let i=1;i<arr.length;i++){
        const a=arr[i-1].poem.lines.join(''),b=arr[i].poem.lines.join('');
        let d=0;for(let z=0;z<Math.max(a.length,b.length);z++)if(a.charAt(z)!==b.charAt(z))d++;
        const ratio=d/Math.max(a.length,b.length);
        if(acc===1){easySum+=ratio;easySteps++;}else{hardSum+=ratio;hardSteps++;}
      }
    }
  }
  const eAvg=easySum/easySteps,hAvg=hardSum/hardSteps;
  ok(eAvg>hAvg*1.5, '简单档每步平均改动 > 困难档 1.5 倍',
     '简单 '+eAvg.toFixed(3)+' vs 困难 '+hAvg.toFixed(3));
  const marked = E.diffHTML('月落千山静','月落千山静');
  ok(marked.indexOf('<mark>')<0, '提示：相同字不高亮');
  ok(E.diffHTML('月落千山静','月落千山静').length>0 && E.diffHTML('伤心满船秋','独钓满船秋').indexOf('<mark>')>=0,
     '提示：改动字高亮');
}

console.log('\n五、盲排提交流程');
E.state.level='hard'; // 盲排/批量流程用困难档（5 首），保证批量有公理真值
E.newTree();
const tree = E.state.tree;
ok(!!tree && tree.order.length >= 3, '生成梯度组 ' + (tree ? tree.order.length : 0) + ' 首');
if (tree) {
  tree.order.forEach((node, i) => { selectVals['rank' + i] = String(node.depth + 1); });
  E.submitTree();
  const verdict = B.els['evalTreeResult'].innerHTML;
  ok(/ρ = <b>1\.0000<\/b>/.test(verdict), '按真值排序 → ρ=1.0000', verdict.slice(0, 120));
  ok(B.ctx.localStorage.getItem('hw_lab3_eval_v1') !== null, '成绩已写入本机存储');
  ok(/id="evalToRefine"/.test(verdict), '结果页含「送进改写」闭环按钮');
  ok(E.state.worst && E.state.worst.depth===tree.order.length-1,
     '最差作品 = 用户排最后那首', E.state.worst?('depth '+E.state.worst.depth):'null');
}

console.log('\n五之一、评估 → 改写闭环');
{
  const w=E.state.worst;
  if(w){
    const before=w.poem.lines.join('');
    E.sendToRefine();
    const L3=B.ctx.__L3;
    ok(L3.state.poem && L3.state.poem.lines.join('')===before,
       '最差诗已设为当前作品（送进第⑧区）');
    ok(L3.state.checks.poem && L3.state.checks.poem.items.length>0,
       '降级诊断已注入 state.checks.poem', L3.state.checks.poem?L3.state.checks.poem.items.length+' 项':'null');
    ok(/evalToRefine/.test(B.els['evalTreeResult'].innerHTML), '闭环按钮仍在，可再评一次');
  }
}

console.log('\n五之二、批量评审提交流程');
E.newBatch();
const batch = E.state.batch;
ok(!!batch && batch.items.length === 4, '批量组 ' + (batch ? batch.items.length : 0) + ' 首');
if (batch) {
  batch.items.forEach((it, i) => { selectVals['batch' + i] = String(it.gold || (i + 1)); });
  E.submitBatch();
  const bout = B.els['evalBatchResult'].innerHTML;
  ok(/与公理真值 ρ = <b>1\.0000<\/b>/.test(bout), '批量按真值排序 → ρ=1.0000', bout.slice(0, 140));
  ok(/维度均分给出的顺序/.test(bout), '八维均分与整体排序一致性已计算');
}

console.log('\n六、生成链路无回归');
let genBad = 0;
for (let i = 0; i < 10; i++) {
  L.state.form = forms[i % forms.length]; L.state.mood = moods[i % moods.length];
  L.generateOffline();
  if (!L.state.poem || !L.state.poem.lines || !L.state.poem.lines.length) genBad++;
}
ok(genBad === 0, '10 次生成均产出作品', genBad);

console.log('\n结果：' + (fail ? '失败 ' + fail + ' 项' : '全部通过'));
process.exit(fail ? 1 : 0);
