const { chromium } = require('playwright');
const path = require('path');
const base = path.resolve(__dirname, '..', 'sortie');
(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: 1 });
  const log = [];
  const cur = () => path.basename(new URL(pg.url()).pathname, '.html');
  await pg.goto('file://' + base + '/E8.10-tableau-de-bord-hebergement.html');
  log.push(cur());
  async function clic(sel, nom) {
    const l = pg.locator(sel).first();
    const n = await pg.locator(sel).count();
    if (!n) { log.push('!! introuvable : ' + nom); return; }
    await Promise.all([pg.waitForLoadState('load').catch(() => {}), l.click()]);
    await pg.waitForTimeout(150);
    log.push(nom + ' -> ' + cur());
  }
  await clic('nav.side a:has-text("Caisse"), nav.side button:has-text("Caisse")', 'menu Caisse');
  await clic('a:has-text("Mettre sur la chambre"), button:has-text("Mettre sur la chambre")', 'Mettre sur la chambre');
  await pg.screenshot({ path: '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/08/controle/parcours-1.png' });
  await clic('[role=dialog] a:has-text("Mettre sur la chambre"), [role=dialog] button:has-text("Mettre sur la chambre")', 'fenêtre : Mettre sur la chambre');
  await clic('a:has-text("Facturer le séjour"), button:has-text("Facturer le séjour")', 'Facturer le séjour');
  await clic('[role=dialog] a:has-text("Facturer le séjour"), [role=dialog] button:has-text("Facturer le séjour")', 'fenêtre : Facturer le séjour');
  await pg.screenshot({ path: '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/08/controle/parcours-2.png' });
  await clic('a:has-text("Voir le ticket"), button:has-text("Voir le ticket")', 'Voir le ticket');
  await clic('nav.side a:has-text("Tableau de bord"), nav.side button:has-text("Tableau de bord")', 'menu Tableau de bord');
  console.log(log.join('\n'));
  await b.close();
})();
