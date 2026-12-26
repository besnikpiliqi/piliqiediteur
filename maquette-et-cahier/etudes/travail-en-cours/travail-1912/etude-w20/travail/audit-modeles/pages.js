const { chromium } = require('playwright'); const FP = require('./fp.js'); const fs = require('fs');
const EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/';
const L = JSON.parse(fs.readFileSync(__dirname + '/pages.json'));
const sel = L.filter(o => !/^R14\.1-/.test(o.f) && !/R14\.1-mois-par-mois/.test(o.f) && !/^images-module-(13|15|26b|2c|2d)-/.test(o.f));
const part = +process.argv[2], tot = +process.argv[3];
(async () => {
  const b = await chromium.launch(); const res = {};
  for (let i = part; i < sel.length; i += tot) {
    const o = sel[i]; const p = await b.newPage({ viewport: { width: 1280, height: 900 } });
    try {
      await p.goto('file://' + EC + o.m + '/' + o.f); await p.waitForTimeout(250);
      const r = await p.evaluate(FP); r.titre = o.title; r.m = o.m;
      const key = o.m.replace('images-module-', '') + '__' + o.f.replace('.html', '');
      const el = await p.$('main') || await p.$('#app');
      await el.screenshot({ path: __dirname + '/pages/' + key + '.png' });
      res[key] = r;
    } catch (e) { res[o.m + '__' + o.f] = { erreur: e.message }; }
    await p.close();
  }
  fs.writeFileSync(__dirname + '/pages-' + part + '.json', JSON.stringify(res));
  await b.close();
})();
