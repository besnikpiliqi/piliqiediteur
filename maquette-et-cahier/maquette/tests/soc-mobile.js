const { chromium } = require('playwright');
const path = require('node:path');
const fs = require('node:fs');
const SORTIE = process.argv[3] || path.join(__dirname, '..', 'out');
fs.mkdirSync(SORTIE, { recursive: true });
(async () => {
  const b = await chromium.launch(); const page = await b.newPage({ viewport: { width: 390, height: 844 } });
  const errs = []; page.on('pageerror', e => errs.push(e.message));
  await page.goto('file://' + process.argv[2]); await page.waitForTimeout(400);
  const R = [['shaddad', { v: 'acc' }], ['shaddad', { v: 's', t: 'cab' }], ['shaddad', { v: 'soc', t: 'roles' }], ['shaddad', { v: 'soc', t: 'roles', x: 'm41e' }], ['shaddad', { v: 'soc', t: 'etabs' }], ['shaddad', { v: 'soc', t: 'etabs', x: 'new' }], ['shaddad', { v: 'soc', t: 'etabs', x: 'PAR' }], ['shaddad', { v: 's', t: 'dl' }], ['shaddad', { v: 'soc', t: 'audit' }], ['shaddad', { v: 'soc', t: 'audit', x: 'a00' }], ['shaddad', { v: 's', t: 'caisses' }], ['shaddad', { v: 's', t: 'fisc' }], ['shaddad', { v: 'soc', t: 'id' }]];
  let deb = 0;
  for (const [per, r] of R) {
    const w = await page.evaluate(async ([per, r]) => { await Pont.regarder(per); S.route[per] = r; S.tourOpen = false; closeModal(); render(); return document.documentElement.scrollWidth; }, [per, r]);
    if (w > 390) deb++;
    console.log(JSON.stringify(r), w > 390 ? 'DÉBORDE ' + w : 'ok');
  }
  console.log(deb ? deb + ' pages débordent' : 'aucune page ne déborde');
  await page.evaluate(() => { S.route.shaddad = { v: 's', t: 'dl' }; render(); });
  await page.screenshot({ path: SORTIE + '/m-dl.png' });
  console.log(errs.length ? errs.join('\n') : 'aucune erreur'); await b.close();
  /* Une page qui déborde ou une erreur de la page : le test échoue, et run-all.sh le compte. */
  process.exit(deb || errs.length ? 1 : 0);
})();
