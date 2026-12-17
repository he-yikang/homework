/* 出处守卫回归：
   1) ④ 不再有 ②/③ 选择下拉（provPick 已删），解析只取主诗台当前诗
   2) 每首离线生成的诗：按 ④ 同口径（poem_sources.js 逐字=引用 / 差 1 字=化用）
      - 引用或化用句数 >= 2
      - 不得整首都是引用（quote < 句数）
   可用环境变量缩小范围：
     PV_THEMES=秋夜江边,苏州 PV_FORMS=wujue,qijue PV_MOODS=jing,bei */
const fs = require('fs'), vm = require('vm'), path = require('path');
const H = require('./harness_full.js');
const B = H.bootFull(process.env.LAB3 || path.resolve(__dirname, '..', 'lab3.html'));
const L = B.ctx.__L3, S = B.ctx;
const sb = {}; vm.createContext(sb);
vm.runInContext(fs.readFileSync(path.resolve(__dirname, '..', 'poem_sources.js'), 'utf8'), sb);
const SRC = vm.runInContext('POEM_SOURCES', sb);
const PROV = S.__LAB3_PROV__.get();
PROV.src = SRC; PROV.idx = {};
for (const u in SRC) { const k = u.length + '_' + u.charAt(0); (PROV.idx[k] || (PROV.idx[k] = [])).push(u); }
PROV.loaded = true;

let fail = 0;
if (!S.__PV_GUARD__) { console.log('FAIL: ENV:PV-GUARD 未注入'); fail++; }
if (S.document.getElementById('provPick').value !== '' && Object.keys(S.document.getElementById('provPick')).length > 3) {
  /* 模拟 DOM 对任意 id 都会返回占位元素，这里改用源码检查 */
}
const html = fs.readFileSync(process.env.LAB3 || path.resolve(__dirname, '..', 'lab3.html'), 'utf8');
if (/id=["']provPick["']/.test(html)) { console.log('FAIL: ④ 仍存在 provPick 下拉'); fail++; }
else console.log('OK ④ 已去掉 ②/③ 选择下拉');

const THEMES = (process.env.PV_THEMES || '秋夜江边,苏州,春雨,剑,酒,思乡').split(',');
const FORMS = (process.env.PV_FORMS || 'wujue,qijue').split(',');
let total = 0, bad = 0, allq = 0, noNear = 0;
for (const th of THEMES) for (const mo of ['jing', 'bei']) for (const f of FORMS) {
  const tel = B.els['theme'] || (B.els['theme'] = S.document.getElementById('theme'));
  tel.value = th; L.state.mood = mo; L.state.form = f; L.state.nonce = 3;
  L.generateOffline();
  const p = L.state.poem; if (!p || !p.lines) continue;
  total++;
  const kinds = p.lines.map(l => S.__LAB3_PROV__.match(l).kind);
  const q = kinds.filter(k => k === 'quote').length, nr = kinds.filter(k => k === 'near').length;
  if (q + nr < 2) { bad++; console.log('FAIL <2引用化用', th, mo, f, kinds.join(','), p.lines.join(' / ')); }
  if (q === p.lines.length) { allq++; console.log('FAIL 全是引用', th, mo, f, p.lines.join(' / ')); }
  if (nr === 0) { noNear++; console.log('WARN 无化用句', th, mo, f, kinds.join(','), p.lines.join(' / ')); }
}
console.log('测试诗:', total, ' 引用或化用<2:', bad, ' 全是引用:', allq, ' 无化用句:', noNear);
if (bad || allq) fail++;
console.log(fail ? 'RESULT: FAILED' : 'RESULT: ALL OK');
process.exit(fail ? 1 : 0);
