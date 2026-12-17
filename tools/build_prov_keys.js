/* 从 poem_sources.js 生成 prov_keys.js：只保留句键（不含作品元数据），
   供 lab3 的出处守卫在离线生成时同步判定「引用 / 化用」，不必等 ④ 按需加载 3MB 全量索引。 */
const fs = require('fs'), path = require('path'), vm = require('vm');
const REPO = path.resolve(__dirname, '..');
const sb = {};
vm.createContext(sb);
vm.runInContext(fs.readFileSync(path.join(REPO, 'poem_sources.js'), 'utf8'), sb);
const SRC = vm.runInContext('POEM_SOURCES', sb);
const keys = Object.keys(SRC);
const out = '/* 由 tools/build_prov_keys.js 从 poem_sources.js 生成，勿手改 */\nwindow.PROV_KEYS=' + JSON.stringify(keys) + ';\n';
fs.writeFileSync(path.join(REPO, 'prov_keys.js'), out, 'utf8');
console.log('prov_keys.js:', keys.length, 'keys,', Buffer.byteLength(out), 'bytes');
