/* F4, suite · À l'exécution, un écran qui contourne C7 par `this` (fonction non stricte) atteint-il la base sans portée
   par IndexedDB ? Usage : NODE_PATH=/opt/node22/lib/node_modules node t08b-indexeddb.js <dossier maquette> */
'use strict';
const path = require('node:path');
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto(`file://${path.join(process.argv[2], 'piliqi-demo-publique.html')}`);
  await p.waitForTimeout(600);
  const r = await p.evaluate(async () => {
    await Demonstration.prete();
    const fenetre = (function () { return this; })();
    const idb = fenetre['indexed' + 'DB'];
    const bases = await idb.databases();
    const nom = bases[0] && bases[0].name;
    const lu = await new Promise((resoudre) => {
      const ouverture = idb.open(nom);
      ouverture.onsuccess = () => {
        const db = ouverture.result;
        const magasins = [...db.objectStoreNames];
        const tx = db.transaction(magasins, 'readonly');
        const req = tx.objectStore('meta').get('etat');
        req.onsuccess = () => resoudre({ magasins, meta: Object.keys(req.result || {}), secret: typeof (req.result || {}).secret });
        req.onerror = () => resoudre({ magasins, erreur: 'lecture' });
      };
      ouverture.onerror = () => resoudre({ erreur: 'ouverture' });
    });
    return { bases: bases.map((x) => x.name), lu };
  });
  console.log(JSON.stringify(r));
  await b.close();
})();
