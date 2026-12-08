const { chromium } = require('playwright');
(async () => {
  const [file, out] = process.argv.slice(2);
  const b = await chromium.launch();
  for (const [w, h, tag, dark] of [[390, 844, 'm', 0], [1440, 900, 'd', 1]]) {
    const page = await b.newPage({ viewport: { width: w, height: h } });
    const errs = []; page.on('pageerror', e => errs.push(e.message));
    await page.goto('file://' + file); await page.evaluate(() => localStorage.clear()); await page.reload(); await page.waitForTimeout(300);
    if (dark) await page.evaluate(() => { document.documentElement.dataset.theme = 'dark'; });
    await page.evaluate(async () => { S.tourOpen = false; await Pont.regarder('paul'); S.route.paul = { v: 'home' }; render(); A.newcli(); A.ncpick({ i: 0 }); document.querySelectorAll('#toasts > *').forEach(t => t.remove()); });
    await page.waitForTimeout(150);
    const ov = await page.evaluate(() => ({ sw: document.documentElement.scrollWidth, mw: document.querySelector('.mod').scrollWidth, mcw: document.querySelector('.mod').clientWidth }));
    await page.screenshot({ path: `${out}/${tag}-wizard.png`, fullPage: false });
    await page.evaluate(() => { $('#f-newcli').requestSubmit(); const d = S.route.paul.d; A.onbdo({ d, k: 'lcb' }); document.querySelectorAll('#toasts > *').forEach(t => t.remove()); window.scrollTo(0, 0); });
    await page.waitForTimeout(150);
    const ov2 = await page.evaluate(() => document.documentElement.scrollWidth);
    await page.screenshot({ path: `${out}/${tag}-onb.png`, fullPage: true });
    console.log(tag, JSON.stringify(ov), 'onb scrollWidth', ov2, 'errors', errs.length, errs.slice(0, 3));
    await page.close();
  }
  await b.close();
})();
