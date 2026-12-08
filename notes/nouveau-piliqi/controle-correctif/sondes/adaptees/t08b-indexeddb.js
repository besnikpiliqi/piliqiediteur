/* Adaptée par la correction du troisième contrôle (seule adaptation, jamais les attentes) : la sonde d'origine lançait
   son code par page.evaluate, hors des écrans ; or la question est ce qu'atteint « un écran qui contourne C7 par this ».
   Le même code s'insère donc à la fin du script des écrans (app-*.js) d'une copie de la page publique construite, et
   s'y exécute comme un écran, dans ce script en mode strict ('use strict' en tête de app-core.js, exigé de chaque
   app-*.js par C7). La sonde affiche ce que ce code atteint.
   F4, suite · À l'exécution, un écran qui contourne C7 par `this` (fonction non stricte) atteint-il la base sans portée
   par IndexedDB ? Usage : NODE_PATH=/opt/node22/lib/node_modules node t08b-indexeddb.js <dossier maquette> */
'use strict';
const fs = require('node:fs');
const path = require('node:path');
const { chromium } = require('playwright');
const SONDE = `
var __sondeT08b = async () => {
  await Demonstration.prete();
  let fenetre;
  try {
    fenetre = (function () { return this; })();
  } catch (erreur) {
    return { erreur: 'this : ' + erreur.name };
  }
  if (fenetre === undefined || fenetre === null) {
    return { this: String(fenetre), atteint: false };
  }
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
  return { bases: bases.map((x) => x.name), lu, atteint: true };
};
`;
(async () => {
  const source = fs.readFileSync(path.join(process.argv[2], 'piliqi-demo-publique.html'), 'utf8');
  const fin = source.lastIndexOf('</script>');
  const debut = source.lastIndexOf('<script>', fin);
  const ecrans = source.slice(debut + '<script>'.length, fin);
  if (!/^\s*'use strict';/.test(ecrans)) {
    throw new Error('le dernier script de la page n\'est pas celui des écrans en mode strict');
  }
  const dossier = fs.mkdtempSync(path.join(__dirname, 'travail-t08b-'));
  const copie = path.join(dossier, 'piliqi-demo-publique.html');
  fs.writeFileSync(copie, source.slice(0, fin) + SONDE + source.slice(fin));
  const b = await chromium.launch();
  const p = await b.newPage();
  const erreurs = [];
  p.on('pageerror', (e) => erreurs.push(String(e)));
  await p.goto(`file://${copie}`);
  await p.waitForTimeout(600);
  const r = await p.evaluate(async () => __sondeT08b());
  console.log(JSON.stringify({ ...r, erreursDeLaPage: erreurs }));
  await b.close();
  fs.rmSync(dossier, { recursive: true, force: true });
})();
