/* Contrôle du correctif 53bc2739 · 'use strict' : le script des écrans était-il déjà strict avant le correctif ? Une
   fonction stricte lève quand on lit sa propriété caller ; une fonction non stricte rend null. On lit render.caller (et
   deux autres fonctions des écrans) sur la page publique construite à c14d34cf et à 53bc2739, et on compte les erreurs
   de page en parcourant quelques écrans. Usage : NODE_PATH=… node c06-mode-strict.js <page c14d34cf> <page 53bc2739> */
'use strict';
const { chromium } = require('playwright');
(async () => {
  const navigateur = await chromium.launch();
  for (const fichier of process.argv.slice(2)) {
    const page = await navigateur.newPage();
    const erreurs = [];
    page.on('pageerror', (e) => erreurs.push(String(e)));
    await page.goto(`file://${fichier}`);
    await page.waitForTimeout(300);
    const r = await page.evaluate(() => {
      const stricte = (nom) => { const f = (0, eval)(nom); try { void f.caller; return 'non stricte'; } catch (e) { return 'stricte'; } };
      return { render: stricte('render'), reprendreLaMarque: stricte('reprendreLaMarque'), cptRedirige: stricte('cptRedirige') };
    });
    console.log(`${fichier} : ${JSON.stringify(r)} ; erreurs de page : ${JSON.stringify(erreurs)}`);
    await page.close();
  }
  await navigateur.close();
})();
