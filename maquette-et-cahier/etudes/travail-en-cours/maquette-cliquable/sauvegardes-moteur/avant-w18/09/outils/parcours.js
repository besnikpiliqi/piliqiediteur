const { chromium } = require('playwright');
const base = 'file:///tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/09/sortie/';
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: 1 });
  const etapes = [];
  const ou = async () => (p.url().split('/').pop());
  await p.goto(base + 'index.html');
  await p.click('text=Commencer'); etapes.push(await ou());
  // 1. Connecter (fenêtre)
  await p.locator('a', { hasText: /^\s*Connecter\s*$/ }).first().click(); etapes.push(await ou());
  // 2. Aller chez SUPER PDP (dans la fenêtre)
  await p.locator('[role=dialog] a', { hasText: 'Aller chez SUPER PDP' }).first().click(); etapes.push(await ou());
  // 3. Reprendre l'accord formel
  await p.locator('a', { hasText: 'Reprendre l’accord formel' }).first().click(); etapes.push(await ou());
  await p.screenshot({ path: base + '../controle/parcours-3-connectee.png' });
  // 4. Déconnecter (fenêtre) puis confirmer
  await p.locator('a', { hasText: /^\s*Déconnecter\s*$/ }).first().click(); etapes.push(await ou());
  await p.locator('[role=dialog] a', { hasText: 'Déconnecter' }).first().click(); etapes.push(await ou());
  await p.screenshot({ path: base + '../controle/parcours-5-deconnectee.png' });
  // 5. Tableau de bord du menu -> accueil non connectée, puis « Voir » du « À faire »
  await p.locator('nav.side a', { hasText: 'Tableau de bord' }).first().click(); etapes.push(await ou());
  console.log(etapes.join('\n'));
  // retour : « Fermer » d'une fenêtre ramène sous la fenêtre
  await p.goto(base + 'N9.1-connecter.html');
  await p.locator('[role=dialog] a', { hasText: 'Fermer' }).first().click();
  console.log('Fermer ->', await ou());
  await b.close();
})().catch(e => { console.error('ECHEC', e.message.split('\n').slice(0,4).join(' | ')); process.exit(1); });
