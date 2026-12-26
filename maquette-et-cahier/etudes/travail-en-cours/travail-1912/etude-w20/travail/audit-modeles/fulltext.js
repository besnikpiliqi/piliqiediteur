const { chromium } = require('playwright'); const fs = require('fs');
const EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/';
const L = JSON.parse(fs.readFileSync(__dirname + '/pages-ct.json'));
(async () => {
  const b = await chromium.launch(); const res = {};
  for (const k of Object.keys(L)) {
    const [m, f] = k.split('__'); const p = await b.newPage({ viewport: { width: 1280, height: 900 } });
    await p.goto('file://' + EC + 'images-module-' + m + '/' + f + '.html'); await p.waitForTimeout(150);
    res[k] = await p.evaluate(() => { const r = document.querySelector('main') || document.body; const t = e => (e.innerText || '').replace(/\s+/g, ' ').trim();
      return { texte: t(r), btn: [...r.querySelectorAll('button,a.btn,[role=button]')].map(t).filter(Boolean), sel: [...r.querySelectorAll('select')].map(e => e.getAttribute('aria-label') || (e.options[e.selectedIndex] || {}).text) }; });
    await p.close();
  }
  fs.writeFileSync(__dirname + '/ct-full.json', JSON.stringify(res)); await b.close();
})();
