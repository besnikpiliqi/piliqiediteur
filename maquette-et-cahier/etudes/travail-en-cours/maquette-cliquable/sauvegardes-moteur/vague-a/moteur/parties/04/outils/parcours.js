const { chromium } = require('playwright');
const base = 'file:///tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/04/sortie/';
(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: 1 });
  const nom = () => decodeURIComponent(pg.url().replace(base, '')).replace('.html', '');
  const clic = async (sel, desc) => {
    const l = pg.locator(sel).first();
    await l.click({ timeout: 5000 });
    await pg.waitForLoadState('load');
    console.log(desc.padEnd(55), '->', nom());
  };
  await pg.goto(base + 'index.html');
  await pg.locator('a:has-text("Commencer")').first().click();
  await pg.waitForLoadState('load'); console.log('Commencer'.padEnd(55), '->', nom());
  await clic('a[aria-label="Voir Atelier Mobile Bruxelles SRL"]', 'Voir Atelier Mobile Bruxelles SRL');
  await clic('a:has-text("Vérifier sur VIES")', 'Vérifier sur VIES');
  await clic('[role=dialog] a:has-text("Vérifier")', 'Vérifier (fenêtre)');
  await pg.screenshot({ path: '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/04/captures/p04-1.png' });
  await clic('[role=dialog] a:has-text("Fermer") >> nth=-1', 'Fermer (fenêtre)');
  await clic('a:has-text("Clients") >> nth=-1', 'fil d’Ariane Clients');
  await clic('a[aria-label="Voir Camille Roux"]', 'Voir Camille Roux');
  await clic('a:has-text("Données personnelles")', 'Données personnelles');
  await clic('[role=dialog] a:has-text("Anonymiser la fiche")', 'Anonymiser la fiche');
  await clic('[role=dialog] a:has-text("Anonymiser la fiche")', 'confirmer l’anonymisation');
  await pg.screenshot({ path: '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/04/captures/p04-2.png' });
  await clic('a:has-text("Clients") >> nth=0', 'retour Clients (menu)');
  await b.close();
})().catch(e => { console.error('ERREUR', e.message.split('\n')[0]); process.exit(1); });
