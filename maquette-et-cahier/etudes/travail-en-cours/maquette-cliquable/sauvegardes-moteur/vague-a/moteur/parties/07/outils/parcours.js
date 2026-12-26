const { chromium } = require('playwright');
const base = 'file:///tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/07/sortie/';
(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: 1 });
  const etapes = [];
  const nom = () => pg.url().replace(base, '').replace('.html', '');
  await pg.goto(base + 'E7.1-devis-colonne-envoi.html'); etapes.push(nom());
  const clics = [
    ['a', 'Voir DEV-MTR-2027-000074'],
    ['a', 'Rappeler au client'],
    ['a', 'Rappeler'],
    ['a', 'Voir le message envoyé', 1],
    ['a', 'Lire le devis et répondre'],
    ['a', 'Vérifier ma réponse'],
    ['a', 'Accepter le devis avec obligation de paiement'],
  ];
  for (const [t, txt, nth] of clics) {
    const loc = pg.locator(t + ':visible').filter({ hasText: new RegExp('^\\s*' + txt.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '\\s*$') }).or(pg.locator(t + '[aria-label="' + txt + '"]:visible'));
    const n = await loc.count();
    if (!n) { etapes.push('!! introuvable : ' + txt + ' sur ' + nom()); break; }
    await loc.nth(nth || 0).click();
    await pg.waitForLoadState();
    etapes.push(nom());
  }
  await pg.screenshot({ path: '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/07/controle/parcours-fin.png' });
  await pg.goBack(); etapes.push('retour -> ' + nom());
  console.log(etapes.join('\n'));
  await b.close();
})();
