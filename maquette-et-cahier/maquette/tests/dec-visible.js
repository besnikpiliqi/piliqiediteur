// La colonne du mois en cours (Déc.) se voit sans faire défiler le tableau, pour la société et pour le cabinet.
const { chromium } = require('playwright');
(async () => {
  const [file, sortie] = process.argv.slice(2);
  /* Sans dossier de sortie donné, la capture va dans maquette/out, jamais dans un dossier « undefined ». */
  const out = sortie || require('node:path').join(__dirname, '..', 'out');
  require('node:fs').mkdirSync(out, { recursive: true });
  const b = await chromium.launch(); const errs = []; let ok = 0; const ko = [];
  for (const [w, per, r] of [[1280, 'paul', { v: 'dos', d: '0641', t: 'charges' }], [1280, 'shaddad', { v: 'fin', t: 'charges' }], [1024, 'paul', { v: 'dos', d: '0641', t: 'charges' }], [1024, 'shaddad', { v: 'fin', t: 'charges' }]]) {
    const page = await b.newPage({ viewport: { width: w, height: 900 } });
    page.on('pageerror', e => errs.push('pageerror: ' + e.message));
    await page.goto('file://' + file); await page.evaluate(() => localStorage.clear()); await page.reload(); await page.waitForTimeout(300);
    await page.evaluate(async ([per, r]) => { await Pont.regarder(per); S.tourOpen = false; S.route[per] = r; render(); }, [per, r]); await page.waitForTimeout(200);
    const m = await page.evaluate(() => { const g = document.querySelector('main .pc-grid'), th = [...g.querySelectorAll('thead th')].pop(), gr = g.getBoundingClientRect(), tr = th.getBoundingClientRect(); return { dec: th.textContent, visible: tr.right <= gr.right + 1, defile: g.scrollWidth > g.clientWidth }; });
    if (m.dec === 'Déc.' && m.visible && !m.defile) ok++; else ko.push(per + ' ' + w + ' : ' + JSON.stringify(m));
    if (w === 1024) await page.screenshot({ path: out + '/charges-' + per + '-1024.png', clip: await page.evaluate(() => { const r = document.querySelector('main [data-tableau-des-mois]').closest('section, .fi-sec, .sec') || document.querySelector('main [data-tableau-des-mois]'); const b = r.getBoundingClientRect(); return { x: b.x, y: b.y + window.scrollY, width: b.width, height: Math.min(b.height, 700) }; }), fullPage: true });
    await page.close();
  }
  await b.close();
  console.log(ok + ' vérifications réussies'); ko.forEach(k => console.log('ÉCHEC : ' + k)); errs.forEach(e => console.log(e)); if (!ko.length && !errs.length) console.log('aucune erreur');
  /* Un contrôle en échec ou une erreur de la page : le test échoue, et run-all.sh le compte. */
  process.exit(ko.length || errs.length ? 1 : 0);
})();
