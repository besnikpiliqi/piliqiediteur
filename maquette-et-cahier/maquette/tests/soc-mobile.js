// Les pages de l'espace de la société à 390 px (S. Haddad, propriétaire de MOBILE EXPRESS) : aucune ne déborde, et
// chacune affiche sa page, jamais « Page introuvable. » ni « pas ouverte ». Les fiches (un compte, un établissement, une
// entrée du journal d'audit) se désignent par l'uuid que la base de la page leur donne, lu à l'exécution, jamais par une
// clé des anciennes données (« m41e », « PAR », « a00 ») qui ne désigne plus rien (correction 6).
// Usage : node tests/soc-mobile.js piliqi-demo.html [dossier des captures]
const { chromium } = require('playwright');
const path = require('node:path');
const fs = require('node:fs');
const SORTIE = process.argv[3] || path.join(__dirname, '..', 'out');
fs.mkdirSync(SORTIE, { recursive: true });
(async () => {
  const b = await chromium.launch(); const page = await b.newPage({ viewport: { width: 390, height: 844 } });
  const errs = []; page.on('pageerror', e => errs.push(e.message));
  await page.goto('file://' + process.argv[2]); await page.waitForTimeout(400);
  /* Les fiches lues dans la base de la page, dans la portée de S. Haddad : un nom porté par deux comptes, ou absent, fait échouer. */
  const fiches = await page.evaluate(async () => {
    await Pont.regarder('shaddad');
    const un = (table, filtre, quoi) => { const l = Lire.ici(table).filter(filtre); if (l.length !== 1) throw new Error(l.length + ' ' + quoi); return l[0]; };
    const benali = un('users', u => u.name === 'K. Benali', 'comptes nommés K. Benali');
    const par = un('etablissements', e => e.code === 'PAR', 'établissements de code PAR');
    const entrees = Lire.ici('journal_audit');
    if (entrees.length === 0) throw new Error('aucune entrée du journal d’audit');
    return { benali: benali.uuid, par: { uuid: par.uuid, nom: par.nom }, audit: entrees[0].uuid };
  });
  /* Chaque route, et le titre attendu de sa page quand c'est une fiche. */
  const R = [
    ['shaddad', { v: 'acc' }], ['shaddad', { v: 's', t: 'cab' }], ['shaddad', { v: 'soc', t: 'roles' }],
    ['shaddad', { v: 'soc', t: 'roles', x: fiches.benali }, 'K. Benali'],
    ['shaddad', { v: 'soc', t: 'etabs' }], ['shaddad', { v: 'soc', t: 'etabs', x: 'new' }, 'Créer un établissement'],
    ['shaddad', { v: 'soc', t: 'etabs', x: fiches.par.uuid }, fiches.par.nom],
    ['shaddad', { v: 's', t: 'dl' }], ['shaddad', { v: 'soc', t: 'audit' }],
    ['shaddad', { v: 'soc', t: 'audit', x: fiches.audit }, 'Entrée du journal d’audit'],
    ['shaddad', { v: 's', t: 'caisses' }], ['shaddad', { v: 's', t: 'fisc' }], ['shaddad', { v: 'soc', t: 'id' }],
  ];
  let deb = 0, absentes = 0;
  for (const [per, r, titre] of R) {
    const etat = await page.evaluate(async ([per, r]) => {
      await Pont.regarder(per); S.route[per] = r; S.tourOpen = false; closeModal(); render();
      const h1 = document.querySelector('main h1');
      return { largeur: document.documentElement.scrollWidth, introuvable: !!document.querySelector('main [data-page="introuvable"]'), pasOuverte: !!document.querySelector('main [data-page="pas-ouverte"]'), titre: h1 ? h1.innerText.trim() : '' };
    }, [per, r]);
    if (etat.largeur > 390) deb++;
    const absente = etat.introuvable || etat.pasOuverte || (titre !== undefined && etat.titre !== titre);
    if (absente) absentes++;
    console.log(JSON.stringify(r), etat.largeur > 390 ? 'DÉBORDE ' + etat.largeur : 'ok', absente ? 'PAGE ABSENTE (' + (etat.introuvable ? 'introuvable' : etat.pasOuverte ? 'pas ouverte' : 'titre « ' + etat.titre + ' » au lieu de « ' + titre + ' »') + ')' : '« ' + etat.titre + ' »');
  }
  console.log(deb ? deb + ' pages débordent' : 'aucune page ne déborde');
  console.log(absentes ? absentes + ' routes n’affichent pas leur page' : 'chaque route affiche sa page');
  await page.evaluate(() => { S.route.shaddad = { v: 's', t: 'dl' }; render(); });
  await page.screenshot({ path: SORTIE + '/m-dl.png' });
  console.log(errs.length ? errs.join('\n') : 'aucune erreur'); await b.close();
  /* Une page qui déborde, une route qui n'affiche pas sa page, ou une erreur de la page : le test échoue, et run-all.sh le compte. */
  process.exit(deb || absentes || errs.length ? 1 : 0);
})();
