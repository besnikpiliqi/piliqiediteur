const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1280, height: 900 } });
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  const base = 'file://' + __dirname + '/moteur/parties/24/sortie/';
  const pas = async (nom) => { await p.getByRole('button', { name: nom, exact: true }).or(p.getByRole('link', { name: nom, exact: true })).last().click(); await p.waitForLoadState(); console.log(nom, '->', p.url().split('/').pop()); };
  await p.goto(base + 'N24.14-a-faire-cabinet-attend-votre-lien.html');
  await pas('Refuser l’invitation');
  await pas('Annuler');
  await pas('Changer votre formule et vos options');
  await pas('Annuler');
  await p.goto(base + 'N24.14-dossiers-invitation-en-attente.html');
  await pas('Dossiers');
  console.log('erreurs', errs.length ? errs : 'aucune');
  await b.close();
})();
