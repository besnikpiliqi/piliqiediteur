const M = process.argv[2]; const OUT = __dirname + '/modeles/';
const { ouvrir } = require(M + '/tests/m1-outils'); const FP = require('./fp.js'); const fs = require('fs');
const V = [
 ['accueil-c-209', 'claire', { v: 'c', t: 'dash' }],
 ['accueil-portefeuille-110', 'claire', { v: 'home' }],
 ['collaborateurs-210', 'claire', { v: 'c', t: 'collab' }],
 ['verification-211', 'claire', { v: 'c', t: 'verif' }],
 ['identite-212', 'claire', { v: 'c', t: 'id' }],
 ['clients-213', 'claire', { v: 'c', t: 'clients' }],
 ['invitations', 'claire', { v: 'c', t: 'inv' }],
 ['telecharger-214', 'claire', { v: 'c', t: 'dl' }],
 ['journal-audit-215', 'claire', { v: 'c', t: 'audit' }],
 ['a-traiter-216', 'claire', { v: 'queue' }],
 ['echeancier-217', 'paul', { v: 'ech' }],
 ['messagerie-218', 'claire', { v: 'msgs' }],
 ['equipe-droits-219', 'claire', { v: 'team' }],
 ['veille-params', 'claire', { v: 'params' }],
 ['juridique-229', 'marc', { v: 'jur' }],
 ['journal-dossiers-221', 'claire', { v: 'audit' }],
 ['dos-synthese', 'paul', { v: 'dos', d: '0427', t: 'syn' }],
 ['dos-fiche', 'paul', { v: 'dos', d: '0427', t: 'fiche' }],
 ['dos-pieces', 'paul', { v: 'dos', d: '0427', t: 'pieces' }],
 ['dos-charges', 'paul', { v: 'dos', d: '0427', t: 'charges' }],
 ['dos-banque', 'paul', { v: 'dos', d: '0427', t: 'banque' }],
 ['dos-ecritures', 'paul', { v: 'dos', d: '0427', t: 'ecr' }],
 ['dos-comptes', 'paul', { v: 'dos', d: '0427', t: 'comptes' }],
 ['dos-tva', 'paul', { v: 'dos', d: '0427', t: 'tva' }],
 ['dos-controles', 'paul', { v: 'dos', d: '0427', t: 'ctrl' }],
 ['dos-paie', 'claire', { v: 'dos', d: '0427', t: 'paie' }],
 ['dos-juridique', 'marc', { v: 'dos', d: '0427', t: 'juridique' }],
 ['dos-conseil', 'paul', { v: 'dos', d: '0427', t: 'conseil' }],
 ['dos-declaration-2035', 'paul', { v: 'dos', d: '0388', t: 'bnc' }],
 ['dos-mission', 'paul', { v: 'dos', d: '0427', t: 'mission' }],
 ['dos-echanges', 'claire', { v: 'dos', d: '0427', t: 'echanges' }],
 ['dos-ventes-achats', 'paul', { v: 'dos', d: '0427', t: 'vach' }],
 ['dos-banque-bnc', 'paul', { v: 'dos', d: '0388', t: 'banque' }],
 ['soc-charges', 'shaddad', { v: 'fin', t: 'charges' }],
 ['soc-tva', 'shaddad', { v: 'fin', t: 'tva' }],
 ['dos-charges-0641', 'paul', { v: 'dos', d: '0641', t: 'charges' }],
 ['dos-tva-0641', 'paul', { v: 'dos', d: '0641', t: 'tva' }],
 ['client-fiche', 'claire', { v: 'c', t: 'clients', x: '0427' }],
];
(async () => {
  const t = await ouvrir(M + '/piliqi-demo.html'); const { page } = t; const res = {};
  for (const [nom, cle, route] of V) {
    try {
      await t.aller(cle, route);
      const r = await page.evaluate(FP); r.route = JSON.stringify(await page.evaluate(() => routeBrute())); r.compte = cle;
      const m = await page.$('main'); await m.screenshot({ path: OUT + nom + '.png' });
      res[nom] = r;
    } catch (e) { res[nom] = { erreur: e.message }; }
  }
  fs.writeFileSync(__dirname + '/modeles.json', JSON.stringify(res, null, 1));
  console.log(Object.entries(res).map(([k, v]) => k + ' ' + (v.erreur || (v.route + ' h=' + v.hauteur + ' h1=' + v.h1.join('/')))).join('\n'));
  console.log(t.erreurs.join('\n')); await t.fermer();
})();
