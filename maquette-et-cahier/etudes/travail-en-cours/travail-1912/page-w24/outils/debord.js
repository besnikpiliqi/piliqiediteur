// Liste les boîtes qui défilent de côté à 1280 (hors bande d'annotation) : node debord.js <page.html>...
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1280, height: 900 } });
  for (const f of process.argv.slice(2)) {
    await p.goto('file://' + f);
    const r = await p.evaluate(() => {
      const out = [];
      for (const el of document.querySelectorAll('body *')) {
        if (el.closest('aside.annotation')) continue;
        const cs = getComputedStyle(el);
        if (!['auto', 'scroll'].includes(cs.overflowX)) continue;
        if (el.clientWidth === 0) continue;
        if (el.closest('[hidden],dialog:not([open])')) continue;
        if (el.scrollWidth > el.clientWidth + 1) out.push((el.className || el.tagName).toString().slice(0, 40) + ' ' + el.scrollWidth + '>' + el.clientWidth);
      }
      return out;
    });
    if (r.length) console.log('DEBORDE', f.split('/').slice(-2).join('/'), r.join(' | '));
  }
  await b.close();
  console.log('fin');
})();
