const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const pg = await (await b.newContext({ viewport: { width: 1280, height: 800 } })).newPage();
  for (const h of process.argv.slice(2)) {
    await pg.goto('http://127.0.0.1:8765/essai.html' + h);
    await pg.waitForFunction(x => location.hash === x && !document.querySelector('.parties') && !!document.getElementById('qr-bande') && !document.getElementById('charge'), h);
    await pg.waitForTimeout(300);
    const r = await pg.evaluate(() => {
      const v = document.querySelector('.voile'); const f = v.querySelector('.fenetre-doc'); const c = getComputedStyle(f);
      const nm = el => el.tagName.toLowerCase() + '.' + (el.className || '').toString().trim().split(/\s+/).join('.');
      const kids = [...v.children].map(k => ({ el: nm(k), top: k.getBoundingClientRect().top, bot: k.getBoundingClientRect().bottom }));
      const fk = [...f.children].map(k => ({ el: nm(k), top: Math.round(k.getBoundingClientRect().top), bot: Math.round(k.getBoundingClientRect().bottom) }));
      const vc = getComputedStyle(v);
      return { voilePad: vc.padding, voileDisp: vc.display, align: vc.alignItems, rows: c.gridTemplateRows, ov: c.overflow, kids, fk };
    });
    console.log(h, JSON.stringify(r));
  }
  await b.close();
})();
