// À une largeur étroite (panneau, tablette, téléphone) : « Valider » se voit et marche dans la fenêtre d'une case des charges,
// le tableau de bord du cabinet montre « N charges à valider », et la colonne des gestes d'une liste reste visible.
const { chromium } = require('playwright');
(async () => {
  const [file] = process.argv.slice(2);
  const b = await chromium.launch(); let ok = 0; const ko = [];
  const t = (c, m) => { if (c) ok++; else ko.push(m); };
  for (const w of [1440, 1024, 800, 390]) {
    const page = await b.newPage({ viewport: { width: w, height: 860 } });
    const errs = []; page.on('pageerror', e => errs.push(e.message));
    await page.goto('file://' + file); await page.waitForTimeout(300);
    await page.evaluate(async () => { localStorage.clear(); S = initState(); S.tourOpen = false; await Pont.regarder('paul'); S.route.paul = { v: 'dos', d: '0427', t: 'charges' }; render(); ouvrirLaCase('0427', 'fournitures', '2027-11', 'cab'); });
    await page.waitForTimeout(150);
    const v = page.locator('#modal tr[data-charge] button[data-a="chval"]').first();
    await v.scrollIntoViewIfNeeded();
    const vis = await v.evaluate(el => { const r = el.getBoundingClientRect(), m = el.closest('.fi-mod').getBoundingClientRect(); const x = r.left + r.width / 2, y = r.top + r.height / 2; return { dedans: r.left >= m.left && r.right <= m.right && r.right <= innerWidth, dessus: document.elementFromPoint(x, y) === el || el.contains(document.elementFromPoint(x, y)) }; });
    t(vis.dedans, w + ' : « Valider » hors de la fenêtre'); t(vis.dessus, w + ' : « Valider » recouvert');
    const montants = await page.evaluate(() => { const td = document.querySelector('#modal tr[data-charge] .chx-ttc'); const r = td.getBoundingClientRect(); return r.right <= innerWidth && r.width > 0; });
    t(montants, w + ' : TTC de la charge caché');
    await v.click(); await page.waitForTimeout(100);
    t(await page.locator('#modal').getByText('Une fois validée, la charge et sa pièce ne s’effacent plus').count() === 1, w + ' : confirmation de PILIQI absente');
    await page.locator('#modal button[type="submit"]').click(); await page.waitForTimeout(150);
    t(await page.evaluate(() => chargesCh('0427').some(x => x.four === 'Quincaillerie Martel' && x.st === 'ok')), w + ' : la charge n’est pas validée');
    t(/Charge validée/.test(await page.evaluate(() => document.body.innerText)), w + ' : notification « Charge validée. » absente');
    // le tableau de bord du cabinet : le lien des charges à valider se voit
    await page.evaluate(async () => { closeModal(); await Pont.regarder('claire'); S.route.claire = { v: 'c', t: 'dash' }; render(); });
    await page.waitForTimeout(150);
    const lien = page.locator('[data-vos-clients] [data-charges-a-valider] button').first();
    await lien.scrollIntoViewIfNeeded();
    t(await lien.evaluate(el => { const r = el.getBoundingClientRect(), wr = el.closest('.pg-tw').getBoundingClientRect(); return r.width > 0 && r.left >= wr.left - 1 && r.right <= wr.right + 1 && r.right <= innerWidth; }), w + ' : « charges à valider » caché au tableau de bord');
    // une liste d’établissement : « Afficher » reste visible
    await page.evaluate(async () => { await Pont.regarder('mjoseph'); S.route.mjoseph = { v: 'm', g: 'LYO', t: 'factures' }; render(); });
    await page.waitForTimeout(150);
    const aff = page.locator('#liste-factures tbody tr td:last-child button').first();
    t(await aff.evaluate(el => { const r = el.getBoundingClientRect(), wr = el.closest('.cx-tw').getBoundingClientRect(); return r.right <= wr.right + 1 && r.left >= wr.left - 1; }), w + ' : « Voir » caché dans la liste des factures');
    t(!errs.length, w + ' : erreurs ' + errs.join(' | '));
    t(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1), w + ' : la page déborde');
    await page.close();
  }
  console.log('largeurs : ' + ok + ' OK, ' + ko.length + ' échecs'); ko.forEach(x => console.log('  ✗ ' + x));
  await b.close(); process.exit(ko.length ? 1 : 0);
})();
