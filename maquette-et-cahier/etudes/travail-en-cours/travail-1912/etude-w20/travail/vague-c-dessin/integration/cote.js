// Défilement de côté des pages neuves et corrigées, à 390 et à 1280 de large (maquette assemblée, essai.html).
const { chromium } = require('playwright');
const fs = require('fs');
const L = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
(async () => {
  const b = await chromium.launch();
  const out = [], erreurs = [];
  for (const w of [390, 1280]) {
    let j = 0;
    await Promise.all([0, 1, 2].map(async () => {
      const ctx = await b.newContext({ viewport: { width: w, height: 844 } });
      const pg = await ctx.newPage();
      pg.on('pageerror', e => erreurs.push(String(e).slice(0, 200)));
      while (j < L.length) {
        const p = L[j++];
        try {
          await pg.goto('about:blank');
          await pg.goto('http://127.0.0.1:8765/essai.html' + p.h);
          await pg.waitForFunction(() => !!document.getElementById('qr-bande') && !document.querySelector('.parties'), null, { timeout: 30000 });
          await pg.waitForTimeout(80);
          const d = await pg.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
          if (d > 1) out.push([w, p.page, p.sorte, d]);
        } catch (e) { erreurs.push(p.page + ' ' + String(e).slice(0, 150)); }
      }
      await ctx.close();
    }));
  }
  console.log('pages', L.length, 'x 2 largeurs ; défilement de côté', out.length, 'erreurs', erreurs.length);
  for (const x of out) console.log(x.join(' '));
  for (const x of erreurs.slice(0, 10)) console.log(x);
  await b.close();
})();
