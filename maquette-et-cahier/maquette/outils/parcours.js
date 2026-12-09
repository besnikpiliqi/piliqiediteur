// Le parcours commun de outils/ecrans.js et outils/comptes.js : pour chaque compte de la maquette (Demonstration.comptes()),
// connecté comme « Qui regarde » le fait (Pont.regarder, geste connexion.demonstration), le menu exact dans l'ordre (barre
// latérale), les écrans que ce menu ouvre (titre de la page), les établissements qu'il lit, ses gestes (Autorisations) et
// les écrans de ses pairs qui lui sont refusés. Aucune donnée n'est écrite hors de la page : la base de la page est la
// base du navigateur de la démonstration, dans un navigateur neuf.
const { chromium } = require('playwright');
const path = require('path');

/** Ouvre la maquette en mode test, prête, dans un navigateur neuf. */
async function ouvrirLaMaquette(fichier, largeur = 1440) {
  const navigateur = await chromium.launch();
  const page = await navigateur.newPage({ viewport: { width: largeur, height: 900 } });
  const erreurs = [];
  page.on('pageerror', e => erreurs.push(e.message));
  page.on('console', m => { if (m.type() === 'error') erreurs.push('console : ' + m.text()); });
  await page.goto('file://' + path.resolve(fichier) + '?test=1');
  await page.evaluate(() => Demonstration.prete());
  return { navigateur, page, erreurs };
}

/** Le parcours de tous les comptes : { comptes: [...] }, chacun avec son menu, ses écrans, ses établissements, ses gestes et ses refus. */
async function parcourir(page) {
  const attendre = () => page.waitForFunction(() => !document.body.hasAttribute('data-occupe'), null, { timeout: 8000 });
  const voir = async (cle, route) => {
    await page.evaluate(async ([cle, route]) => { await Pont.regarder(cle); S.route[cle] = route; S.tourOpen = false; closeModal(); closePop(); render(); }, [cle, route]);
    await attendre();
    return page.evaluate(() => {
      const principal = document.querySelector('main'), h1 = principal && principal.querySelector('h1');
      const alerte = principal && principal.querySelector('[role="alert"]');
      const menu = []; let groupe = '';
      for (const x of document.querySelectorAll('#side .ng, #side button.ni[data-r]')) {
        if (x.matches('.ng')) groupe = x.textContent.replace(/\s+/g, ' ').trim();
        else menu.push({ groupe, libelle: (x.querySelector('.nl') || x).textContent.replace(/\s+/g, ' ').trim(), route: x.getAttribute('data-r') });
      }
      const titre = h1 ? h1.textContent.replace(/\s+/g, ' ').trim() : '';
      const refus = !h1 && !!alerte ? alerte.textContent.replace(/\s+/g, ' ').trim() : '';
      return { titre, refus, menu };
    });
  };
  const comptes = await page.evaluate(() => Demonstration.comptes().filter(c => c.statut === 'actif').map(c => ({ uuid: c.uuid, cle: Demonstration.cleDuJeuDeDepart(c.uuid), nom: c.nom, role_societe: c.role_societe, role_etablissement: c.role_etablissement, societe: c.raison_sociale, type_societe: c.type_societe })));
  const sortie = [];
  for (const c of comptes) {
    const depart = c.type_societe === 'cabinet' ? { v: 'home' } : { v: 'acc' };
    const accueil = await voir(c.cle, depart);
    const identite = await page.evaluate(() => ({ role: qui().role, nom: qui().n, espace: document.body.dataset.sp || '' }));
    const droits = await page.evaluate(() => {
      const etabs = Lire.ici('etablissements').filter(e => e.statut === 'actif').map(e => ({ code: e.code, nom: e.nom, uuid: e.uuid }));
      return { societe: Autorisations.gestesDeLaSociete().slice().sort(), etablissements: etabs.map(e => ({ code: e.code, nom: e.nom, gestes: Autorisations.gestesSurLEtablissement(e.uuid).slice().sort() })) };
    });
    const menus = [{ ou: c.type_societe === 'cabinet' ? 'Menu du cabinet' : 'Menu de la société', items: accueil.menu }];
    const etabs = droits.etablissements.map(e => e.code);
    if (etabs.length > 0 && c.type_societe !== 'cabinet') {
      const dansEtab = await voir(c.cle, { v: 'm', g: etabs[0], t: 'dash' });
      if (!dansEtab.refus) menus.push({ ou: 'Menu de l’établissement ' + etabs[0], items: dansEtab.menu.filter(x => JSON.parse(x.route).v === 'm') });
    }
    const vus = new Set(), ecrans = [];
    for (const m of menus) for (const x of m.items) {
      if (vus.has(x.route)) continue; vus.add(x.route);
      const v = await voir(c.cle, JSON.parse(x.route));
      ecrans.push({ ou: m.ou, groupe: x.groupe, libelle: x.libelle, route: x.route, titre: v.titre, refus: v.refus });
    }
    sortie.push({ ...c, ...identite, droits, menus, ecrans, etabs });
  }
  // Les écrans que chaque compte ne s'ouvre pas : chaque écran du menu d'un pair du même espace (par type d'écran, un seul par établissement), forcé.
  const genre = route => { const r = JSON.parse(route); return JSON.stringify([r.v, r.t || '', r.x && r.v !== 'm' ? 'x' : '']); };
  const tous = new Map();
  for (const o of sortie) for (const e of o.ecrans) { if (e.refus) continue; const r = JSON.parse(e.route); if (r.x && r.x.length > 12) continue; if (!tous.has(genre(e.route))) tous.set(genre(e.route), { route: e.route, titre: e.titre, espace: o.type_societe === 'cabinet' ? 'cabinet' : r.v === 'm' ? 'etablissement' : 'societe' }); }
  for (const o of sortie) {
    o.refus = [];
    const espaceDuCompte = o.type_societe === 'cabinet' ? 'cabinet' : 'societe';
    for (const [, e] of tous) {
      if ((e.espace === 'cabinet') !== (espaceDuCompte === 'cabinet')) continue;
      if (o.ecrans.some(x => genre(x.route) === genre(e.route) && !x.refus)) continue;
      let route = JSON.parse(e.route);
      if (route.v === 'm') { if (o.etabs.length === 0) continue; route = { ...route, g: o.etabs[0] }; }
      const v = await voir(o.cle, route);
      if (v.refus) o.refus.push({ titre: e.titre, route: JSON.stringify(route), dit: v.refus });
    }
  }
  return { comptes: sortie };
}
module.exports = { ouvrirLaMaquette, parcourir };
