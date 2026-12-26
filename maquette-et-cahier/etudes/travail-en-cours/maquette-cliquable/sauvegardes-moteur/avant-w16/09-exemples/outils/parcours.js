const { chromium } = require('playwright');
const base = 'file:///tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/09-exemples/sortie/';
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: 1 });
  const etapes = [];
  const ou = async () => (p.url().split('/').pop());
  await p.goto(base + 'index.html');
  await p.click('text=Commencer'); etapes.push(await ou());
  await p.locator('a[aria-label="Voir LOY-2027-12-0418"]').first().click(); etapes.push(await ou());
  await p.locator('a', { hasText: 'Importer en charge' }).first().click(); etapes.push(await ou());
  await p.locator('[role=dialog] a', { hasText: 'Facture reçue d’origine' }).first().click(); etapes.push(await ou());
  await p.locator('a', { hasText: /^\s*Refuser\s*$/ }).first().click(); etapes.push(await ou());
  await p.locator('[role=dialog] a', { hasText: 'Annuler' }).first().click(); etapes.push(await ou());
  await p.locator('a', { hasText: /^\s*Reçues\s*$/ }).first().click(); etapes.push(await ou());
  console.log(etapes.join('\n'));
  await b.close();
})().catch(e => { console.error('ECHEC', e.message.split('\n').slice(0,4).join(' | ')); process.exit(1); });
