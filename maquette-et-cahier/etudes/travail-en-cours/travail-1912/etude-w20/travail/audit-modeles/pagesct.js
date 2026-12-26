const { chromium } = require('playwright'); const FP = require('./fp.js'); const fs = require('fs'); const path = require('path');
const EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/';
const re = /^(R14\.2|R17\.1|N17\.1|N17\.8|F17\.12|F17\.4)-.*\.html$/;
const L = []; for (const d of fs.readdirSync(EC)) { if (!d.startsWith('images-module-')) continue; for (const f of fs.readdirSync(EC + d)) if (re.test(f)) L.push([d, f]); }
(async () => {
  const b = await chromium.launch(); const res = {};
  for (const [m, f] of L) {
    const p = await b.newPage({ viewport: { width: 1280, height: 900 } });
    try {
      await p.goto('file://' + EC + m + '/' + f); await p.waitForTimeout(200);
      const r = await p.evaluate(FP); r.m = m;
      r.annot = await p.evaluate(() => { const a = document.querySelector('aside.annotation'); return a ? a.innerText.replace(/\s+/g, ' ').slice(0, 400) : ''; });
      r.modernise = /Modernisé/.test(await p.evaluate(() => (document.querySelector('aside.annotation') || { innerText: '' }).innerText));
      const key = m.replace('images-module-', '') + '__' + f.replace('.html', '');
      const el = await p.$('main') || await p.$('#app'); await el.screenshot({ path: __dirname + '/pages-ct/' + key + '.png' });
      res[key] = r;
    } catch (e) { res[m + '__' + f] = { erreur: e.message }; }
    await p.close();
  }
  fs.writeFileSync(__dirname + '/pages-ct.json', JSON.stringify(res));
  await b.close();
})();
