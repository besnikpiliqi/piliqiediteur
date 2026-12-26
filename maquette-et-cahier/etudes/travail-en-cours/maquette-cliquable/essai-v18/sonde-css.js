const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const [w, hh] = process.argv[2].split('x').map(Number);
  const pg = await (await b.newContext({ viewport: { width: w, height: hh } })).newPage();
  const h = process.argv[3], re = new RegExp(process.argv[4]);
  await pg.goto('http://127.0.0.1:8765/essai.html' + h);
  await pg.waitForFunction(x => location.hash === x && !document.querySelector('.parties') && !!document.getElementById('qr-bande') && !document.getElementById('charge'), h);
  await pg.waitForTimeout(300);
  const r = await pg.evaluate((src) => {
    const re = new RegExp(src); const out = [];
    const walk = (rules, med) => { for (const r of rules) { if (r.cssRules && !r.selectorText) walk(r.cssRules, (r.conditionText || r.media && r.media.mediaText || '') ); else if (r.selectorText && re.test(r.selectorText)) out.push((med ? '@' + med + ' ' : '') + r.cssText.slice(0, 300)); } };
    for (const s of document.styleSheets) { try { walk(s.cssRules, ''); } catch (e) {} }
    return out;
  }, process.argv[4]);
  console.log(r.join('\n'));
  await b.close();
})();
