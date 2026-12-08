/* F5, F8 et points 3 sur les données fictives (celles que voit le visiteur) : chaque compte fictif, connecté dans
   chacun de ses espaces, lit toutes les tables par Lire et LP sans clé interdite ni erreur ; les noms polymorphes
   écrits sont ceux de cahier/2 (NomsPolymorphes), aux deux jours d'ancrage. */
'use strict';
const { charger, stockageEnMemoire, fabrique, montrer, verifier, bilan, simple } = require('./commun.js');
const { horlogeDeTest } = require('./commun.js').contexte;
function clesInterdites(valeur, secretes, chemin = '') {
  const t = [];
  if (Array.isArray(valeur)) {
    valeur.forEach((v, i) => t.push(...clesInterdites(v, secretes, `${chemin}[${i}]`)));
  } else if (valeur !== null && typeof valeur === 'object') {
    Object.entries(valeur).forEach(([c, v]) => {
      if (c === 'id' || c.endsWith('_id') || secretes.includes(c)) t.push(`${chemin}.${c}`);
      t.push(...clesInterdites(v, secretes, `${chemin}.${c}`));
    });
  }
  return t;
}
(async () => {
  for (const jour of ['2027-12-03', '2028-03-15']) {
    const page = charger.chargerLaPage();
    const stockage = stockageEnMemoire();
    page.Session.brancherStockage(stockage);
    const secret = 'ef'.repeat(32);
    await page.Persistance.ouvrir({
      indexedDB: null, IDBKeyRange: null, fabrique: fabrique(page, horlogeDeTest()), secretNeuf: () => secret,
      fictives: (s) => page.FICTIF.generer(jour, s), versionSchema: page.SCHEMA.version, empreinteDonnees: 'sonde', jourAncre: jour, ancreHorloge: `${jour}T08:12:00.000Z`,
    });
    const moteur = page.__base.moteur();
    const noms = Object.keys(page.SCHEMA.nomsPolymorphes);
    const types = [
      ...moteur.lignes('notifications').map((l) => ['notifications.notifiable_type', l.notifiable_type]),
      ...moteur.lignes('journal_audit').map((l) => ['journal_audit.cible_type', l.cible_type]),
      ...moteur.lignes('actions_traitees').map((l) => ['actions_traitees.resultat_type', l.resultat_type]),
      ...moteur.lignes('actions_traitees_de_la_societe').map((l) => ['actions_traitees_de_la_societe.resultat_type', l.resultat_type]),
    ].filter(([, v]) => v !== null);
    const horsListe = types.filter(([, v]) => !noms.includes(v));
    montrer(`${jour} · valeurs polymorphes écrites`, [...new Set(types.map(([c, v]) => `${c}=${v}`))]);
    verifier(`${jour} · F8 : chaque nom polymorphe est de NomsPolymorphes`, horsListe.length === 0, horsListe.slice(0, 5));
    const secretes = simple(page.__base.sortie.SECRETES);
    const tables = simple(page.__base.lectures.TABLES_AVEC_POLITIQUE);
    const fuites = [];
    const erreurs = [];
    let essais = 0;
    for (const compte of moteur.lignes('users')) {
      if (compte.statut !== 'actif') continue;
      const societe = moteur.un('societes', compte.societe_id);
      for (const espace of page.__base.comptes.espacesDuCompte(compte, societe)) {
        const etabs = espace === 'etablissement' ? page.__base.comptes.etablissementsOuvrables(moteur, compte) : [null];
        for (const etab of etabs) {
          stockage.setItem('piliqi-session', JSON.stringify(page.__base.sessions.nouvelle(compte, { espace, etablissementId: etab, deuxFacteursLe: null, connecteLe: null })));
          const lectures = [['LP-01', () => page.LP.adminEtablissementsEtMembres()], ['Session', () => page.Session.portee()], ['Aut', () => page.Autorisations.dans()],
            ...tables.map((t) => [`Lire.${t}`, () => page.Lire.ici(t)])];
          for (const [nom, f] of lectures) {
            essais += 1;
            try {
              clesInterdites(JSON.parse(JSON.stringify(f())), secretes).forEach((c) => fuites.push(`${compte.name}@${espace}${etab === null ? '' : `/${moteur.un('etablissements', etab).code}`} ${nom} ${c}`));
            } catch (e) {
              if (e.constructor.name !== 'Introuvable' && e.constructor.name !== 'RefusAutorisation') erreurs.push(`${compte.name}@${espace} ${nom} ${e.message}`);
            }
          }
        }
      }
    }
    montrer(`${jour} · lectures essayées sur les données fictives`, essais);
    verifier(`${jour} · aucune clé interdite`, fuites.length === 0, fuites.slice(0, 10));
    verifier(`${jour} · aucune erreur technique (une clé interdite dans un json ferait lever Lire)`, erreurs.length === 0, erreurs.slice(0, 10));
  }
  bilan();
})();
