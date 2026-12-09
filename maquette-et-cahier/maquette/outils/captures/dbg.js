const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const page = await b.newPage();
  page.on('pageerror', e => console.log('pageerror', e.message));
  await page.goto('file://' + process.argv[2]); await page.evaluate(() => localStorage.clear()); await page.reload(); await page.waitForTimeout(300);
  const r = await page.evaluate(async () => {
    await Pont.regarder('paul'); S.route.paul = { v: 'home' }; render();
    A.newcli(); A.ncpick({ i: 6 }); $('#f-newcli').requestSubmit();
    const d = S.route.paul.d, before = onbSteps(d).map(s => s.k + ':' + (s.ok ? 1 : 0)).join(' ');
    for (const k of ['lcb', 'lm', 'lmsig', 'open', 'acc', 'bank', 'bankon']) A.onbdo({ d, k });
    for (const [k] of mandList(d)) CH.onbm({ dataset: { d, k }, checked: true });
    const mid = onbSteps(d).map(s => s.k + ':' + (s.ok ? 1 : 0)).join(' ');
    save();
    return { d, before, mid, onb: JSON.stringify(S.onb[d]) };
  });
  console.log(r);
  await page.reload(); await page.waitForTimeout(300);
  console.log(await page.evaluate(d => { render(); return onbSteps(d).map(s => s.k + ':' + (s.ok ? 1 : 0)).join(' ') + ' | ' + JSON.stringify(S.onb[d]) + ' | L=' + JSON.stringify(S.L[d]); }, r.d));
  await b.close();
})();
