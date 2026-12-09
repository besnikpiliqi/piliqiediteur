const { chromium } = require('playwright');
(async () => {
  const file = process.argv[2];
  const b = await chromium.launch(); const page = await b.newPage({ viewport: { width: 1440, height: 900 } });
  await page.goto('file://' + file); await page.evaluate(() => localStorage.clear()); await page.reload(); await page.waitForTimeout(400);
  const out = await page.evaluate(() => {
    const R = [];
    TOUR.forEach((sc, s) => sc.steps.forEach(async (st, i) => {
      await Pont.regarder(st.p); S.route[st.p] = Object.assign({}, st.r); render();
      const acts = [...document.querySelectorAll('main [data-a]')].map(e => e.dataset.a).filter(a => a !== 'go');
      const forms = [...document.querySelectorAll('main form[data-f]')].map(f => f.dataset.f);
      R.push(`${s}.${i} ${st.p} ${JSON.stringify(st.r)} :: ${[...new Set(acts)].join(',')} || forms: ${[...new Set(forms)].join(',')}`);
    }));
    return R;
  });
  console.log(out.join('\n'));
  await b.close();
})();
