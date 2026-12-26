const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const dir = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/21/sortie/';
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: 1 });
  const p = await ctx.newPage();
  const cur = () => path.basename(p.url()).replace('.html', '');
  await p.goto('file://' + dir + 'E21.1-075-tableau-de-bord-a-faire-donnees-personnelles.html');
  console.log('0', cur());
  const clic = async (sel, nom) => {
    const loc = p.locator(sel).first();
    await loc.click();
    await p.waitForLoadState('load');
    console.log(nom, '->', cur());
  };
  await clic('main a:has-text("Lire l’avis"), a:has-text("Lire l’avis")', 'Lire l’avis');
  await clic('a:has-text("Marquer comme lu")', 'Marquer comme lu');
  await clic('nav.side button:has-text("Données personnelles"), nav.side a:has-text("Données personnelles")', 'menu Données personnelles');
  await clic('[role=tab]:has-text("Conservation")', 'onglet Conservation');
  await clic('a:has-text("Effacer")', 'Effacer');
  await clic('a:has-text("Effacer l’exercice")', 'Effacer l’exercice 2016');
  await p.screenshot({ path: '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/21/controle/parcours-fin.png' });
  await clic('a:has-text("Noter une demande")', 'Noter une demande');
  await clic('a:has-text("Noter la demande")', 'Noter la demande (vide)');
  await clic('[role=dialog] a:has-text("Annuler"), [role=dialog] button:has-text("Fermer")', 'Fermer la fenêtre (retour)');
  await b.close();
})();
