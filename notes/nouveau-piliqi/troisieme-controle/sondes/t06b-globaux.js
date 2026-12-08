/* F4, suite · Les propriétés que la page ajoute à la fenêtre, comparées à une page file:// vide, et les noms globaux
   lexicaux (const, let, class) que les écrans atteignent : rien de la base hors des NOMS_PUBLICS.
   Usage : NODE_PATH=/opt/node22/lib/node_modules node t06b-globaux.js <dossier maquette> <vide.html> */
'use strict';
const path = require('node:path');
const fs = require('node:fs');
const { chromium } = require('playwright');
const [, , racine, vide] = process.argv;
(async () => {
  const b = await chromium.launch();
  const pv = await b.newPage();
  await pv.goto(`file://${vide}`);
  const base = await pv.evaluate(() => Object.getOwnPropertyNames(window));
  await pv.close();
  /* les noms de premier niveau déclarés par base/, fictif/ et demonstration.js, lus dans les sources */
  const DECL = /^(?:const|let|var|class|function\*?|async function)\s+([A-Za-z_$][\w$]*)/gmu;
  const fichiers = [...fs.readdirSync(path.join(racine, 'demo/base')).filter((f) => f.endsWith('.js')).map((f) => path.join(racine, 'demo/base', f)),
    ...fs.readdirSync(path.join(racine, 'demo/base/gestes')).map((f) => path.join(racine, 'demo/base/gestes', f)),
    ...fs.readdirSync(path.join(racine, 'demo/fictif')).filter((f) => f.endsWith('.js')).map((f) => path.join(racine, 'demo/fictif', f)),
    path.join(racine, 'demo/demonstration.js')];
  const nomsDeLaBase = [...new Set(fichiers.flatMap((f) => [...fs.readFileSync(f, 'utf8').matchAll(DECL)].map((m) => m[1])))].sort();
  /* les noms de premier niveau des écrans (app-*.js) et des deux scripts SEED et PUBLIQUE */
  const nomsDesEcrans = new Set(fs.readdirSync(path.join(racine, 'demo')).filter((f) => /^app-.*\.js$/u.test(f))
    .flatMap((f) => [...fs.readFileSync(path.join(racine, 'demo', f), 'utf8').matchAll(DECL)].map((m) => m[1])));
  for (const fichier of ['piliqi-demo.html', 'piliqi-demo-publique.html']) {
    const p = await b.newPage();
    await p.goto(`file://${path.join(racine, fichier)}`);
    await p.waitForTimeout(400);
    const r = await p.evaluate(({ base, nomsDeLaBase }) => {
      const ajoutees = Object.getOwnPropertyNames(window).filter((n) => !base.includes(n));
      const lexicaux = nomsDeLaBase.filter((n) => { try { return (0, eval)(`typeof ${n}`) !== 'undefined'; } catch (e) { return false; } });
      const proprietes = nomsDeLaBase.filter((n) => Object.prototype.hasOwnProperty.call(window, n));
      return { ajoutees: ajoutees.filter((n) => typeof window[n] !== 'function' || !/\[native code\]/u.test(Function.prototype.toString.call(window[n]))), lexicaux, proprietes };
    }, { base, nomsDeLaBase });
    console.log(`--- ${fichier}`);
    console.log(`noms de premier niveau de la base (${nomsDeLaBase.length}) atteignables comme nom global : ${JSON.stringify(r.lexicaux)}`);
    console.log(`... comme propriété de la fenêtre : ${JSON.stringify(r.proprietes)}`);
    const horsEcrans = r.ajoutees.filter((n) => !nomsDesEcrans.has(n));
    console.log(`propriétés non natives ajoutées à la fenêtre : ${r.ajoutees.length}, dont hors des noms de premier niveau des app-*.js : ${JSON.stringify(horsEcrans)}`);
    await p.close();
  }
  await b.close();
})();
