/* 地名主题回归工具（verify_place.js）
 *
 * 用法：node tools/verify_place.js
 *
 * 两类指标：
 *  1) 地名意象命中率：诗中每句是否命中该地名转译出的意象（所有地名都必须过）；
 *  2) 地名原字出现率：仅统计语料里确实存在该地名真实句的地名（杭州/苏州/姑苏/
 *     长安/洛阳/西湖/江南），存在则必须至少一句含地名原字或古称。
 *
 * 地名映射与替换逻辑由 mlp_project/apply_place_guard.py 注入到 lab3.html 的
 * ENH:PLACE 块，重跑其它生成源后需再跑该注入脚本。
 */
const fs = require('fs'), vm = require('vm'), path = require('path');
const REPO = path.resolve(__dirname, '..');

const src = fs.readFileSync(path.join(REPO, 'tools', 'verify_tightness.js'), 'utf8');
const head = src.split('const STOP=')[0];
const sb = { require, console, __dirname: path.join(REPO, 'tools'), process, Date, Math, JSON };
vm.createContext(sb);
vm.runInContext(head, sb);
const B = sb.boot(fs.readFileSync(path.join(REPO, 'lab3.html'), 'utf8'));
const L = B.ctx.__L3, PH = B.ctx.__PLACE__;
if (!PH) { console.log('FAIL: ENH:PLACE 守卫未注入'); process.exit(1); }

/* 按「诗体」统计是否有真实地名句：部分地名只有 7 言句，5 言无句属语料边界，不能硬造。
 * 判据：某诗体全局存在该地名句 → 该诗体的每首诗都必须出现；否则跳过。 */
const WITH_SENTENCE = ['杭州', '苏州', '姑苏', '长安', '洛阳', '西湖', '江南'];
const poolByLen = {};
for (const len of [5, 7]) poolByLen[len] = (L.PL.pool[String(len)] || []);
function hasRealSentence(place, len) {
  return poolByLen[len].some(line => PH.hit(place, line));
}
const ALL = ['杭州','苏州','姑苏','北京','上海','长安','洛阳','西湖','黄山','金陵','扬州','江南','我的家乡海南'];
const MOODS = ['jing', 'bei', 'xi', 'zhuang', 'you'];
const FORMS = ['wujue', 'qijue', 'wulv', 'qilv'];

let imgHit = 0, imgTotal = 0, nameHit = 0, nameTotal = 0, fail = 0;
const detail = [];
for (const th of ALL) {
  const imgs = L.themeImgs(th);
  const place = PH.placeOf(th);
  let iHit = 0, iTotal = 0, nHit = 0, nTotal = 0, sample = '';
  for (const mood of MOODS) for (let k = 0; k < 4; k++) {
    L.state.mood = mood; L.state.form = FORMS[k % FORMS.length]; L.state.nonce = k;
    (B.els['theme'] || (B.els['theme'] = B.ctx.document.getElementById('theme'))).value = th;
    L.generateOffline();
    const p = L.state.poem;
    if (!p || !p.lines) { fail++; continue; }
    if (!sample) sample = p.lines.join(' / ');
    for (const line of p.lines) {
      iTotal++;
      const ks = L.plKeys(line);
      for (const key in ks) if (imgs.indexOf(key) >= 0) { iHit++; break; }
    }
    if (WITH_SENTENCE.indexOf(place) >= 0) {
      /* 只要这首诗里任意一句的字数在语料中存在该地名句，就要求出现地名 */
      const applicable = p.lines.some(line => hasRealSentence(place, line.length));
      if (applicable) {
        nTotal++;
        if (p.lines.some(line => PH.hit(place, line))) nHit++;
      }
    }
  }
  imgHit += iHit; imgTotal += iTotal;
  nameHit += nHit; nameTotal += nTotal;
  const okImg = iTotal && iHit / iTotal >= 0.75;
  const okName = !nTotal || nHit / nTotal >= 0.9;
  if (!okImg || !okName) fail++;
  detail.push({ th, img: iTotal ? (iHit / iTotal * 100).toFixed(0) + '%' : '—',
    name: nTotal ? (nHit / nTotal * 100).toFixed(0) + '%' : 'N/A',
    ok: okImg && okName ? 'OK' : 'FAIL', sample });
}
console.log('地名意象命中率（整体）: ' + (imgHit / imgTotal * 100).toFixed(1) + '%');
console.log('地名原字出现率（有真实句的地名）: ' + (nameHit / nameTotal * 100).toFixed(1) + '%');
console.log('');
console.log('主题        意象命中  原字出现  结果');
for (const d of detail) console.log(d.th.padEnd(11) + ('  ' + d.img).padEnd(10) + ('  ' + d.name).padEnd(10) + '  ' + d.ok + '  ' + d.sample.slice(0, 40));
console.log('');
console.log('FAIL 数:', fail);
process.exit(fail ? 1 : 0);
