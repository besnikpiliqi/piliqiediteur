/* Le contraste du bandeau (étape 1d) : au moins 4,5 : 1 pour le « P » du logo, l'initiale de la société (« MA »), l'entrée
   active du menu et le chiffre de la pastille de la cloche, dans les trois thèmes (clair, sombre choisi, sombre du
   système sans attribut) ; l'en-tête des tableaux et le badge gris suivent le thème sombre du système.
   Usage : node tests/contraste.js piliqi-demo.html */
const { chromium } = require('playwright');
(async () => {
  const browser = await chromium.launch();
  let ok = 0, ko = 0;
  const verif = (nom, bien, detail) => { if (bien) ok++; else { ko++; console.log('ÉCHEC', nom, detail || ''); } };
  const erreurs = [];
  const themes = [['clair', { scheme: 'light', theme: 'light' }], ['sombre choisi', { scheme: 'light', theme: 'dark' }], ['sombre du système', { scheme: 'dark', theme: null }]];
  for (const [nom, m] of themes) {
    const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 }, colorScheme: m.scheme });
    const page = await ctx.newPage();
    page.on('pageerror', e => erreurs.push('pageerror: ' + e.message));
    await page.goto('file://' + process.argv[2] + '?test=1');
    await page.waitForTimeout(300);
    const r = await page.evaluate(async ([theme]) => {
      if (theme) document.documentElement.dataset.theme = theme; else delete document.documentElement.dataset.theme;
      const parse = c => { const srgb = c.match(/^color\(srgb ([^)]+)\)/); if (srgb) { const y = srgb[1].split(/[ \/]+/).map(Number); return [y[0] * 255, y[1] * 255, y[2] * 255, y[3] === undefined ? 1 : y[3]]; } const x = c.match(/rgba?\(([^)]+)\)/)[1].split(/[ ,\/]+/).map(Number); return [x[0], x[1], x[2], x[3] === undefined ? 1 : x[3]]; };
      const over = (f, b) => [f[0] * f[3] + b[0] * (1 - f[3]), f[1] * f[3] + b[1] * (1 - f[3]), f[2] * f[3] + b[2] * (1 - f[3]), 1];
      const lum = c => { const f = v => { v /= 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); }; return .2126 * f(c[0]) + .7152 * f(c[1]) + .0722 * f(c[2]); };
      const rapport = el => { const chaine = []; for (let e = el; e; e = e.parentElement) chaine.push(parse(getComputedStyle(e).backgroundColor)); let fond = [255, 255, 255, 1]; for (let i = chaine.length - 1; i >= 0; i--) fond = over(chaine[i], fond); const texte = over(parse(getComputedStyle(el).color), fond); const a = lum(texte), b = lum(fond); return (Math.max(a, b) + .05) / (Math.min(a, b) + .05); };
      const mini = {}; const noter = (cle, el) => { if (el) mini[cle] = Math.min(mini[cle] === undefined ? 99 : mini[cle], rapport(el)); };
      for (const per of Object.keys(AUTEURS)) {
        for (const route of [{ v: 'home' }, { v: 'clients' }, { v: 'factures' }, { v: 'fin', t: 'charges' }, { v: 'soc', t: 'roles' }, { v: 'soc', t: 'audit' }, { v: 'soc', t: 'etabs' }, { v: 'm', g: 'LYO', t: 'equipe' }, { v: 'm', g: 'MTR', t: 'equipe' }, { v: 'queue' }]) {
          await Pont.regarder(per); S.route[per] = route; try { render(); } catch (e) { continue; }
          noter('logo', document.querySelector('.brand .logo'));
          document.querySelectorAll('.fi-ten .tav').forEach(e => noter('initiale', e));
          document.querySelectorAll('.ni.on').forEach(e => noter('menu actif', e));
          document.querySelectorAll('.bell .badge').forEach(e => noter('cloche', e));
          document.querySelectorAll('.fi-ta th, .tableau th').forEach(e => noter('en-tête de tableau', e));
          document.querySelectorAll('.pastille').forEach(e => noter('pastille du module 1', e));
          document.querySelectorAll('.carte-membre__alerte, .carte-membre__connexion, .filtre, .activite, .carte-etab__meta, .carte-etab__meta-ok, .puce-autorisation, .carte-membre__compte').forEach(e => noter('texte du module 1', e));
          document.querySelectorAll('.fi-badge:not(.primary):not(.success):not(.warning):not(.danger):not(.info)').forEach(e => noter('badge gris', e));
        }
      }
      return mini;
    }, [m.theme]);
    ['logo', 'initiale', 'menu actif', 'cloche', 'en-tête de tableau', 'badge gris', 'pastille du module 1', 'texte du module 1'].forEach(cle => {
      verif(`${nom} : ${cle} mesuré`, r[cle] !== undefined);
      if (r[cle] !== undefined) verif(`${nom} : ${cle} au moins 4,5 : 1`, r[cle] >= 4.5, r[cle].toFixed(2));
    });
    await ctx.close();
  }
  await browser.close();
  console.log(`contraste : ${ok} OK, ${ko} échecs`);
  console.log(erreurs.length ? erreurs.join('\n') : 'aucune erreur');
  process.exit(ko || erreurs.length ? 1 : 0);
})();
