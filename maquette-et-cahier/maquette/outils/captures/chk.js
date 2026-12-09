// Vérification rapide : ouvre des écrans pour des personnes données, relève les erreurs et prend des captures.
const { chromium } = require('playwright');
(async () => {
  const [file, outdir, spec] = process.argv.slice(2);
  const L = JSON.parse(spec);
  const b = await chromium.launch(); const page = await b.newPage({ viewport: { width: 1440, height: 900 } });
  const errs = []; page.on('pageerror', e => errs.push('pageerror: ' + e.message)); page.on('console', m => { if (m.type() === 'error') errs.push('console: ' + m.text()); });
  await page.goto('file://' + file); await page.waitForTimeout(400);
  for (const [name, per, r, act] of L) {
    await page.evaluate(async ([per, r]) => { await Pont.regarder(per); S.route[per] = r; S.tourOpen = false; closeModal(); render(); }, [per, r]);
    await page.waitForTimeout(150);
    if (act) { for (const a of act) { if (a.startsWith('click:')) { const el = await page.$(a.slice(6)); if (!el) { errs.push(name + ' absent ' + a); continue; } await el.click(); await page.waitForTimeout(200); } else if (a.startsWith('eval:')) { await page.evaluate(a.slice(5)); await page.waitForTimeout(150); } } }
    const txt = await page.evaluate(() => document.querySelector('main').innerText);
    if (/undefined|NaN|\[object Object\]|Écran indisponible/.test(txt)) errs.push(name + ' : texte suspect ' + (txt.match(/.{0,60}(undefined|NaN|\[object Object\]|Écran indisponible).{0,60}/) || [''])[0]);
    const mt = await page.evaluate(() => (document.querySelector('#modal') || {}).innerText || '');
    if (/undefined|NaN|\[object Object\]/.test(mt)) errs.push(name + ' : fenêtre suspecte ' + mt.match(/.{0,60}(undefined|NaN|\[object Object\]).{0,60}/)[0]);
    await page.screenshot({ path: outdir + '/' + name + '.png', fullPage: !(act && act.includes('vp')) });
  }
  console.log(errs.length ? errs.join('\n') : 'aucune erreur');
  await b.close();
})();
