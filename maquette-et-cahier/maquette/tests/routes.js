const { chromium } = require('playwright');
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
  const errs = [];
  page.on('pageerror', e => errs.push('pageerror: ' + e.message));
  page.on('console', m => { if (m.type() === 'error') errs.push('console: ' + m.text()); });
  await page.goto('file://' + process.argv[2]);
  await page.evaluate(() => { localStorage.clear(); });
  await page.reload();
  await page.waitForTimeout(300);
  const res = await page.evaluate(async () => {
    const out = [];
    const check = async (per, r) => {
      await Pont.regarder(per); S.route[per] = r;
      try { render(); } catch (e) { out.push([per, JSON.stringify(r), 'THROW ' + e.message + ' ' + (e.stack || '').split('\n')[1]]); return; }
      const m = document.querySelector('#main');
      const lb = m.querySelector('.lockbox b');
      if (lb && lb.textContent.includes('indisponible')) out.push([per, JSON.stringify(r), 'UNAVAILABLE ' + m.querySelector('.lockbox p').textContent]);
      if (!m.textContent.trim()) out.push([per, JSON.stringify(r), 'EMPTY']);
      if (/undefined|NaN|\[object Object\]/.test(m.textContent)) { const t = m.textContent; const i = t.search(/undefined|NaN|\[object Object\]/); out.push([per, JSON.stringify(r), 'TEXT: …' + t.slice(Math.max(0, i - 80), i + 30)]); }
    };
    let n = 0;
    for (const per of Object.keys(AUTEURS)) {
      const p = personne(per);
      if (p.sp === 'cab') {
        for (const v of ['home', 'queue', 'ech', 'msgs', 'team', 'params', 'audit', 'jur']) { await check(per, { v }); n++; }
        for (const d of DLIST) { await Pont.regarder(per); for (const t of dosTabs(d)) { await check(per, { v: 'dos', d, t: t.k }); n++; } }
        for (const d of ['0641', '0655', '0633']) for (const x of ['reg', 'lp', 'dep', 'marge']) { await check(per, { v: 'dos', d, t: 'stock', x }); n++; }
      } else {
        const rs = [{ v: 'acc' }, { v: 'ventes' }, { v: 'achats' }, { v: 'banque' }];
        for (const t of ['charges', 'tva', 'stock', 'treso', 'impots', 'remu', 'assoc']) rs.push({ v: 'fin', t });
        for (const x of ['reg', 'lp', 'dep', 'marge']) rs.push({ v: 'fin', t: 'stock', x });
        for (const t of ['over', 'todo', 'msg', 'docs', 'banque', 'compta', 'decl', 'paie', 'jur', 'mission', 'liaison']) rs.push({ v: 'mc', t });
        for (const t of MIR_T) rs.push({ v: 'mir', t });
        for (const t of ['id', 'etabs', 'roles', 'audit']) rs.push({ v: 'soc', t });
        for (const r of rs) { await check(per, r); n++; }
      }
    }
    return { n, out };
  });
  console.log('routes checked:', res.n);
  for (const o of res.out) console.log(o.join(' | '));
  console.log('errors:', errs.length); errs.slice(0, 30).forEach(e => console.log(e));
  await browser.close();
  /* Une route qui lève, reste vide, se dit indisponible ou écrit undefined, NaN ou [object Object] fait échouer le test. */
  if (res.out.length > 0 || errs.length > 0) process.exitCode = 1;
})();
