const { chromium } = require('playwright');
const racine = 'file:///tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/';
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: 1 });
  const ou = () => decodeURIComponent(p.url().split('/').slice(-3).join('/'));
  const attendu = (reel, voulu) => { if (!reel.endsWith(voulu)) throw new Error('attendu ' + voulu + ', obtenu ' + reel); console.log('OK', reel); };
  // partie 9 : facture reçue de frais -> fenêtre -> charge « à valider »
  await p.goto(racine + '09/sortie/N9.4-facture-recue-charge.html');
  await p.locator('main a', { hasText: /^\s*Importer en charge\s*$/ }).first().click();
  attendu(ou(), '09/sortie/N9.4-importer-en-charge-type.html');
  await p.locator('[role=dialog] a', { hasText: 'Annuler' }).first().click();
  attendu(ou(), '09/sortie/N9.4-facture-recue-charge.html');
  await p.locator('main a', { hasText: /^\s*Importer en charge\s*$/ }).first().click();
  await p.locator('[role=dialog] a', { hasText: /^\s*Importer en charge\s*$/ }).first().click();
  attendu(ou(), '09/sortie/E9.7-charges-a-valider-d-une-facture-recue.html');
  // partie 9 : types de charge
  await p.locator('main a', { hasText: /^\s*Ajouter un type\s*$/ }).first().click();
  attendu(ou(), '09/sortie/E9.7-ajouter-un-type-de-charge.html');
  await p.locator('[role=dialog] a[aria-label="Fermer"]').first().click();
  attendu(ou(), '09/sortie/E9.7-charges-a-valider-d-une-facture-recue.html');
  // partie 24 : « À attribuer », facture de PILIQI -> fenêtre
  await p.goto(racine + '24/sortie/E24.7-a-attribuer-facture-de-piliqi.html');
  await p.locator('main a', { hasText: /Importer en charge de toute la société/ }).first().click();
  attendu(ou(), '24/sortie/E24.7-importer-en-charge-facture-de-piliqi.html');
  await p.locator('[role=dialog] a', { hasText: 'Annuler' }).first().click();
  attendu(ou(), '24/sortie/E24.7-a-attribuer-facture-de-piliqi.html');
  await b.close();
})().catch(e => { console.error('ECHEC', e.message.split('\n').slice(0,4).join(' | ')); process.exit(1); });
