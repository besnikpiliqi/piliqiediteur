// Les écrans du module 1 (Comptes, fiche d'un compte, Établissements, fiche d'un établissement, création en quatre
// étapes, journal d'audit et sa fiche, équipe d'un établissement) à 1280 px et à 390 px, en mode clair et en mode
// sombre : la page ne défile jamais en largeur (revue du module 1, M3), la colonne principale garde sa largeur, et
// aucun texte ne sort de son bloc. Une capture de chaque écran va dans le dossier de sortie (out/m1-<largeur>-<mode>-<n>.png).
// Usage : node tests/m1-mobile.js piliqi-demo.html [dossier de sortie]
const { ouvrir } = require('./m1-outils');
(async () => {
  const dossier = process.argv[3] || null;
  const erreurs = [], reussis = [];
  for (const [largeur, schema] of [[1280, 'light'], [1280, 'dark'], [390, 'light'], [390, 'dark']]) {
    const t = await ouvrir(process.argv[2], largeur, schema);
    const { page } = t;
    /** Les écrans lus pour chaque personne : leur route, après l'ouverture des comptes et des établissements qu'elle lit. */
    const ecrans = async cle => {
      await t.aller(cle, { v: 'acc' });
      return page.evaluate(() => {
        const r = [{ v: 'acc' }], role = qui().role;
        if (['prop', 'admin', 'adminp'].includes(role)) {
          r.push({ v: 'soc', t: 'roles' }, { v: 'soc', t: 'etabs' }, { v: 'soc', t: 'etabs', x: 'new' });
          Lire.ici('users').forEach(u => r.push({ v: 'soc', t: 'roles', x: u.uuid }));
          Lire.ici('etablissements').forEach(e => r.push({ v: 'soc', t: 'etabs', x: e.uuid }));
        }
        if (role === 'prop') {
          r.push({ v: 'soc', t: 'audit' });
          Lire.ici('journal_audit').slice(0, 3).forEach(j => r.push({ v: 'soc', t: 'audit', x: j.uuid }));
        }
        Lire.ici('etablissements').forEach(e => r.push({ v: 'm', g: e.code, t: 'equipe' }));
        return r;
      });
    };
    let numero = 0, lus = 0;
    for (const cle of ['cferrand', 'shaddad', 'lferrand', 'lfontaine', 'hperrin']) {
      for (const route of await ecrans(cle)) {
        await t.aller(cle, route);
        const mesure = await page.evaluate(() => {
          const racine = document.documentElement, principal = document.querySelector('main');
          const sortants = [...document.querySelectorAll('main *')].filter(e => { const r = e.getBoundingClientRect(); if (r.width === 0 || r.right <= racine.clientWidth + 1 || e.closest('[hidden], .sr')) return false; for (let a = e.parentElement; a && a !== document.body; a = a.parentElement) { if (['auto', 'scroll', 'hidden', 'clip'].includes(getComputedStyle(a).overflowX)) return false; } return true; }).slice(0, 3).map(e => e.tagName.toLowerCase() + '.' + String(e.className).slice(0, 30));
          return { page: racine.scrollWidth, fenetre: racine.clientWidth, principal: principal ? principal.getBoundingClientRect().width : 0, sortants };
        });
        lus += 1;
        const dit = `${cle} ${largeur} px ${schema} ${JSON.stringify(route).slice(0, 70)}`;
        t.expect(mesure.page <= mesure.fenetre && mesure.principal > 0 && mesure.sortants.length === 0, `${dit} : la page ne déborde pas (page ${mesure.page}, fenêtre ${mesure.fenetre}, colonne ${Math.round(mesure.principal)}, sortants ${mesure.sortants.join(', ')})`);
        if (dossier !== null && cle === 'cferrand') { numero += 1; await page.screenshot({ path: `${dossier}/m1-${largeur}-${schema}-${numero}.png`, fullPage: true }); }
      }
    }
    t.expect(lus > 40, `${largeur} px ${schema} : ${lus} écrans lus`);
    reussis.push(...t.reussis); erreurs.push(...t.erreurs);
    await t.fermer();
  }
  console.log(reussis.join('\n')); console.log(erreurs.length ? 'ERREURS\n' + erreurs.join('\n') : 'aucune erreur');
  process.exit(erreurs.length ? 1 : 0);
})();
