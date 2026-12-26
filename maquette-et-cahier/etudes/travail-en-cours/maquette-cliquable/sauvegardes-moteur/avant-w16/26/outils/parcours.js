const { chromium } = require('playwright');
const path = require('path');
const S = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/26/sortie/';
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: 1 });
  const p = await ctx.newPage();
  const log = [];
  const nom = () => path.basename(p.url()).replace('.html','');
  await p.goto('file://' + S + 'index.html');
  await p.click('text=Commencer'); log.push('Commencer -> ' + nom());
  // 1 compte ouvert
  await p.click('[data-a="umenu"]'); log.push('menu du compte -> ' + nom());
  await p.click('text=Informations légales'); log.push('Informations légales -> ' + nom());
  await p.click('[data-a="umenu"]'); log.push('menu du compte (ouvert) -> ' + nom());
  // 2 cloche
  await p.click('[data-a="notifs"]'); log.push('cloche -> ' + nom());
  await p.click('[aria-label="Fermer la notification"] >> nth=0'); log.push('Fermer la notification -> ' + nom());
  // 3 liste factures par le tableau de bord
  await p.click('text=Toutes les factures'); log.push('Toutes les factures -> ' + nom());
  await p.click('text=Tableau de bord >> nth=0'); log.push('Tableau de bord -> ' + nom());
  // 4 carte à dessiner / hors
  const hors = await p.locator('[data-essai="lien-hors"], [data-essai="hors"]').count();
  log.push('éléments hors sur la page : ' + hors);
  console.log(log.join('\n'));
  await p.screenshot({ path: '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/26/controle/parcours-fin.png' });
  await b.close();
})().catch(e => { console.error('ERREUR', e.message); process.exit(1); });
