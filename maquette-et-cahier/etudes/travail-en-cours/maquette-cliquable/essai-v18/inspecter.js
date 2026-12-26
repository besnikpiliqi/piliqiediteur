const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const pg = await (await b.newContext({ viewport: { width: 1280, height: 800 } })).newPage();
  for (const h of process.argv.slice(2)) {
    await pg.goto('http://127.0.0.1:8765/essai.html' + h);
    await pg.waitForFunction(x => location.hash === x && !document.querySelector('.parties') && !!document.getElementById('qr-bande') && !document.getElementById('charge'), h);
    const r = await pg.evaluate(() => {
      const out = [];
      for (const el of document.body.querySelectorAll('*')) {
        if (el.closest('#qr-bande,#essai-pied')) continue;
        const c = getComputedStyle(el);
        if ((c.outlineStyle === 'dashed' || c.outlineStyle === 'dotted') && parseFloat(c.outlineWidth) > 0) {
          const p = el.parentElement;
          out.push({ tag: el.outerHTML.slice(0, 160), parent: p ? p.outerHTML.slice(0, 120) : '', style: el.getAttribute('style'), color: c.outlineColor });
        }
      }
      return out.slice(0, 4);
    });
    console.log(h, JSON.stringify(r, null, 1));
  }
  await b.close();
})();
