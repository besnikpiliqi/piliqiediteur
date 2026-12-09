const { chromium } = require('playwright');
(async () => {
  const [file, outdir, list] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: +(process.env.W||1440), height: +(process.env.H||900) }, deviceScaleFactor: 1 });
  const errs = [];
  page.on('pageerror', e => errs.push('pageerror: ' + e.message));
  page.on('console', m => { if (m.type() === 'error') errs.push('console: ' + m.text()); });
  await page.goto('file://' + file);
  await page.evaluate(() => { localStorage.clear(); });
  await page.reload();
  await page.waitForTimeout(600);
  const shots = JSON.parse(list);
  for (const [name, per, r, opts] of shots) {
    await page.evaluate(async ([per, r]) => { S.tourOpen = false; await Pont.regarder(per); S.route[per] = r; render(); window.scrollTo(0, 0); }, [per, r]);
    if (opts && opts.dark) await page.evaluate(() => { document.documentElement.dataset.theme = 'dark'; });
    else await page.evaluate(() => { delete document.documentElement.dataset.theme; });
    await page.waitForTimeout(150);
    await page.screenshot({ path: `${outdir}/${name}.png`, fullPage: !!(opts && opts.full) });
  }
  console.log('errors:', errs.length); errs.forEach(e => console.log(e));
  await browser.close();
})();
