const M = process.argv[2]; const OUT = __dirname + '/modeles/';
const { ouvrir } = require(M + '/tests/m1-outils');
(async () => {
  const t = await ouvrir(M + '/piliqi-demo.html'); const { page } = t;
  const cas = [['fenetre-nouveau-client', 'claire', { v: 'c', t: 'clients' }, 'Nouveau client'], ['fenetre-inviter-par-siren', 'claire', { v: 'c', t: 'clients' }, 'Inviter par SIREN'], ['fenetre-creer-collaborateur', 'claire', { v: 'c', t: 'collab' }, 'Créer un collaborateur'], ['fenetre-renvoyer-charge', 'paul', { v: 'dos', d: '0427', t: 'charges' }, null]];
  for (const [nom, cle, route, btn] of cas) {
    try {
      await t.aller(cle, route);
      if (btn) await page.click('main button:has-text("' + btn + '")'); else await page.click('main [data-a="chrgret"], main button[title*="enverr"], main button:has-text("↩")').catch(() => {});
      await page.waitForTimeout(400);
      await page.screenshot({ path: OUT + nom + '.png' });
      console.log(nom, await page.evaluate(() => { const m = document.querySelector('.modal, #modal, [role=dialog]'); return m ? m.innerText.replace(/\s+/g, ' ').slice(0, 300) : 'PAS DE FENETRE'; }));
      await page.evaluate(() => closeModal());
    } catch (e) { console.log(nom, 'ERREUR', e.message.slice(0, 100)); }
  }
  await t.fermer();
})();
