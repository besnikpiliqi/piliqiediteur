'use strict';
/* ===================================================================
   Le compte connecté, lu dans la base (plan, 1.6 et 1.18)

   « Qui regarde » connecte un compte de la base (geste connexion.demonstration) : la session de l'onglet dit qui il
   est, dans quel espace et dans quel établissement. Ce fichier en tire ce que les écrans affichent (nom, rôle, société,
   établissements de sa portée) en lisant les tables par Lire, jamais par un tableau écrit à la main, et les droits
   que les modules suivants lisent encore par rôle (perimetre) jusqu'à leur propre rebranchement.

   Ponts (plan, 1.18), supprimés avec le module qui remplace la clé de S qu'ils servent :
   - AUTEURS : le nom et les initiales des auteurs que les données encore dans S citent par la clé d'aujourd'hui
     (S.msg, S.req, S.log, S.rd…) ; supprimé au module 19, avec Pont.cleDuCompte ;
   - S.per : la clé d'aujourd'hui du compte connecté, calculée depuis la session ; elle ne s'écrit plus ;
   - perimetre() : les droits par rôle que lisent les écrans des modules 3 à 12 ; chaque module le remplace par les
     autorisations (Autorisations) de ses écrans.
   =================================================================== */

/* Les auteurs des données encore dans S : leur nom, leurs initiales et leur espace, par la clé d'aujourd'hui. */
const AUTEURS = Object.freeze({
  claire: { n: 'Claire D.', ini: 'CD', sp: 'cab', fn: 'Claire', r: 'Expert-comptable associée' },
  paul: { n: 'Paul R.', ini: 'PR', sp: 'cab', fn: 'Paul', r: 'Chef de mission' },
  ines: { n: 'Inès B.', ini: 'IB', sp: 'cab', fn: 'Inès', r: 'Collaboratrice comptable' },
  sarah: { n: 'Sarah V.', ini: 'SV', sp: 'cab', fn: 'Sarah', r: 'Gestionnaire de paie' },
  marc: { n: 'Marc L.', ini: 'ML', sp: 'cab', fn: 'Marc', r: 'Juriste' },
  jmorel: { n: 'J. Morel', ini: 'JM', sp: 'soc', d: '0427', fn: 'J. Morel' },
  srenaud: { n: 'S. Renaud', ini: 'SR', sp: 'soc', d: '0512', fn: 'S. Renaud' },
  drak: { n: 'Dr A. K.', ini: 'AK', sp: 'soc', d: '0388', fn: 'Docteur' },
  nlebrun: { n: 'N. Lebrun', ini: 'NL', sp: 'soc', d: '0633', fn: 'Bonjour' },
  shaddad: { n: 'S. Haddad', ini: 'SH', sp: 'soc', d: '0641', fn: 'Bonjour' },
  lfontaine: { n: 'L. Fontaine', ini: 'LF', sp: 'soc', d: '0641', fn: 'Bonjour' },
  hperrin: { n: 'H. Perrin', ini: 'HP', sp: 'soc', d: '0641', fn: 'Bonjour' },
  tgirard: { n: 'T. Girard', ini: 'TG', sp: 'soc', d: '0641', fn: 'Bonjour' },
  jmasson: { n: 'J. Masson', ini: 'JM', sp: 'soc', d: '0655', fn: 'Bonjour' },
  cferrand: { n: 'C. Ferrand', ini: 'CF', sp: 'soc', d: '0702', fn: 'Bonjour' },
  lferrand: { n: 'L. Ferrand', ini: 'LF', sp: 'soc', d: '0702', fn: 'Bonjour' },
  mjoseph: { n: 'M. Joseph', ini: 'MJ', sp: 'soc', d: '0702', fn: 'Bonjour' },
});
/**
 * La clé d'aujourd'hui d'un compte : sa clé de démonstration s'il est du jeu de départ (« cferrand »), sinon « u: »
 * suivi de son uuid ; jamais son nom, que deux comptes peuvent porter.
 */
const cleDuCompte = compte => Demonstration.cleDuJeuDeDepart(compte.uuid) || 'u:' + compte.uuid;
/* Un auteur dont la clé n'est pas dans AUTEURS (un autre compte du jeu de départ, ou un compte créé dans la maquette) :
   son nom vient de son compte, lu dans la portée de la session, jamais d'un tableau ; hors de la portée, il n'est pas
   nommé. */
const personne = (cle) => {
  const moi = qui();
  if (moi !== null && moi.cle === cle) return moi;
  if (AUTEURS[cle]) return AUTEURS[cle];
  const uuid = String(cle).startsWith('u:') ? String(cle).slice(2) : Demonstration.compteDuJeuDeDepart(cle);
  const compte = uuid ? Lire.parUuid('users', uuid) : null;
  const n = compte ? compte.name : 'Un compte';
  return { n, ini: compte ? n.split(/[\s.]+/).filter(Boolean).map(x => x[0].toUpperCase()).join('').slice(0, 2) : '?', sp: 'soc', fn: 'Bonjour' };
};

const ROLES_HERITES = Object.freeze({
  proprietaire: 'prop', administrateur: 'admin', responsable: 'resp', vendeur: 'vend', observateur: 'obs', expert_comptable: 'ec', membre_cabinet: 'cab',
});
/* Les droits que les écrans des modules suivants lisent encore par rôle (plan, 1.18) : propriétaire et administrateur
   de tous les établissements ont les finances de la société ; les autres, leur établissement. */
const DROITS_HERITES = Object.freeze({
  prop: { lab: 'Propriétaire', fin: 1, tva: 1, cab: 1, accord: 1, chg: 'all', stock: 'all' },
  admin: { lab: 'Administrateur, tous les établissements', fin: 1, tva: 1, cab: 1, accord: 0, chg: 'all', stock: 'all' },
  adminp: { lab: 'Administrateur, une partie des établissements', fin: 0, tva: 0, cab: 0, accord: 0, chg: 'etab', stock: 'etab' },
  resp: { lab: 'Responsable d’un établissement', fin: 0, tva: 0, cab: 0, accord: 0, chg: 'etab', stock: 'etab' },
  vend: { lab: 'Vendeur', fin: 0, tva: 0, cab: 0, accord: 0, chg: 'own', stock: 0 },
  obs: { lab: 'Observateur', fin: 0, tva: 0, cab: 0, accord: 0, chg: 0, stock: 0 },
  ec: { lab: 'Expert-comptable de la société', fin: 0, tva: 0, cab: 0, accord: 0, chg: 0, stock: 0 },
  cab: { lab: 'Membre du cabinet', fin: 0, tva: 0, cab: 0, accord: 0, chg: 0, stock: 0 },
});

const sansEspaces = s => String(s == null ? '' : s).replace(/\s/g, '');
/* Le dossier d'aujourd'hui d'une société de la base : le même SIREN. */
const dossierDuSiren = siren => (Object.keys(DOS).find(d => sansEspaces(DOS[d].siren) === siren) || null);
/* Le nom d'une société tel que ses écrans le disent : celui du dossier, sinon la raison sociale en minuscules. */
function nomDeLaSociete(societe) {
  const d = dossierDuSiren(societe.siren);
  if (d) return DOS[d].nom;
  return societe.raison_sociale.toLowerCase().replace(/(^|[\s.'-])(\p{L})/gu, (m, a, b) => a + b.toUpperCase());
}

let memoQui = null;
/**
 * La description d'un compte telle que les écrans d'aujourd'hui la lisent : { cle, uuid, n, ini, fn, sp ('soc' ou
 * 'cab'), d (dossier d'aujourd'hui), role (vocabulaire d'aujourd'hui), mgs (codes des établissements de sa portée, null
 * pour tous), societe, nomSociete, r }. Lue dans la base : le compte, sa société et ses affectations, que Lire ne rend
 * que dans la portée de la session.
 */
function decrire(moi, societe, etabs, affectations, lieu) {
  const cle = cleDuCompte(moi);
  const sp = societe.type_activite === 'cabinet' ? 'cab' : 'soc';
  const codeDe = uuid => { const e = etabs.find(x => x.uuid === uuid); return e ? e.code : null; };
  const siennes = affectations.filter(a => a.user === moi.uuid);
  let role = ROLES_HERITES[moi.role_societe] || 'prop', mgs = null;
  if (moi.role_societe === 'administrateur' && !siennes.some(a => a.etablissement === null)) {
    role = 'adminp'; mgs = etabs.map(e => e.code);
  } else if (moi.role_societe === 'membre') {
    const a = siennes[0] || {};
    role = ROLES_HERITES[a.role] || 'obs'; mgs = siennes.map(x => codeDe(x.etablissement)).filter(c => c !== null);
  }
  const d = dossierDuSiren(societe.siren);
  const nomSoc = nomDeLaSociete(societe);
  const nomEtab = c => { const e = etabs.find(x => x.code === c); return e ? e.nom : lieu; };
  const r = ({
    prop: 'Propriétaire · ' + nomSoc,
    admin: 'Administrateur, tous les établissements · ' + nomSoc,
    adminp: 'Administrateur, une partie des établissements' + (mgs && mgs.length ? ' (' + mgs.map(c => (etabs.find(e => e.code === c) || {}).ville || c).join(', ') + ')' : ''),
    resp: 'Responsable de l’établissement ' + nomEtab(mgs && mgs[0]),
    vend: 'Vendeur · établissement ' + nomEtab(mgs && mgs[0]),
    obs: 'Observateur · établissement ' + nomEtab(mgs && mgs[0]),
    ec: 'Expert-comptable · ' + nomSoc,
    cab: 'Membre du cabinet · ' + nomSoc,
  })[role];
  const initiales = (AUTEURS[cle] && AUTEURS[cle].ini) || moi.name.split(/[\s.]+/).filter(Boolean).map(x => x[0].toUpperCase()).join('').slice(0, 2);
  return Object.freeze({
    cle, uuid: moi.uuid, n: moi.name, ini: initiales, fn: (AUTEURS[cle] && AUTEURS[cle].fn) || 'Bonjour', sp, d, role, mgs, societe: societe.uuid, nomSociete: nomSoc,
    r: sp === 'cab' ? (AUTEURS[cle] && AUTEURS[cle].r) || DROITS_HERITES.cab.lab : r,
  });
}
/**
 * Le compte connecté : sa description (decrire) et, de la session, { espace, etab (uuid), etabCode }, ou null quand
 * personne n'est connecté. Gardé le temps d'une tâche : un affichage entier la demande des centaines de fois, et la
 * base ne change pas pendant lui ; la tâche suivante la relit.
 */
function qui() {
  if (memoQui !== null) return memoQui.valeur;
  const s = Session.courante();
  if (s.compte === null) return null;
  const moi = Lire.parUuid('users', s.compte), societe = Lire.parUuid('societes', s.societe);
  if (!moi || !societe) return null;
  const etabs = Lire.ici('etablissements');
  const etab = s.etablissement ? etabs.find(e => e.uuid === s.etablissement) || null : null;
  const base = decrire(moi, societe, etabs, Lire.ici('affectations'), etab ? etab.nom : '');
  const valeur = Object.assign({}, base, { espace: s.espace, etab: etab ? etab.uuid : null, etabCode: etab ? etab.code : null });
  /* Dans le panneau d'un établissement, le rôle d'un administrateur ne nomme que cet établissement, jamais sa portée dans la société. */
  if (s.espace === 'etablissement' && etab && (base.role === 'admin' || base.role === 'adminp')) valeur.r = 'Administrateur · ' + etab.nom;
  if (base.sp === 'cab') {
    /* Les écrans d'établissement lisent la société par qui().d : pour un compte du cabinet, c'est le client ouvert (module 13). */
    Object.defineProperty(valeur, 'd', {
      enumerable: false, configurable: false,
      get() {
        const r = routeBrute();
        if (r.v === 'm' || (r.v === 'c' && r.t === 'dl')) return (S.cabCtx || {})[base.cle];
        if (r.v === 'c' && r.t === 'dash') return 'cab';
        return undefined;
      },
    });
  }
  Object.freeze(valeur);
  memoQui = { valeur };
  queueMicrotask(() => { memoQui = null; });
  return valeur;
}
/** Les personnes de la société du compte connecté que sa portée lui montre, décrites comme qui(). */
function lesPersonnesDeLaSociete() {
  const moi = qui();
  if (moi === null) return [];
  const societe = Lire.parUuid('societes', moi.societe), etabs = Lire.ici('etablissements'), affectations = Lire.ici('affectations');
  return Lire.ici('users').map(u => decrire(u, societe, etabs, affectations, ''));
}

/* Les droits par rôle que lisent encore les écrans des modules suivants (plan, 1.18). */
function perimetre() {
  const p = qui() || {};
  return Object.assign({ role: p.role || 'prop', mgs: p.mgs || null, d: p.d }, DROITS_HERITES[p.role || 'prop'] || DROITS_HERITES.prop);
}
const estSociete = () => (qui() || {}).sp === 'soc';
/** Les établissements de la base que le compte connecté voit dans la société du dossier `d` (aucun pour un autre dossier ou pour un cabinet). */
function lesEtablissementsDeLaBase(d) {
  const moi = qui();
  return moi !== null && moi.sp === 'soc' && moi.d === d ? Lire.ici('etablissements') : [];
}

/* La clé d'aujourd'hui du compte connecté : S.per, que la session calcule et que rien n'écrit. */
function relier(s) {
  Object.defineProperty(s, 'per', {
    enumerable: false, configurable: true,
    get() { const p = qui(); return p ? p.cle : null; },
    set() { throw new ErreurTechnique('S.per est remplacé par la session : « Qui regarde » connecte un compte par connexion.demonstration', { motif: 'transition' }); },
  });
  return s;
}

const Pont = Object.freeze({
  /** Le compte (uuid) d'une personne du jeu de départ, par sa clé de démonstration (« cferrand »), ou null. */
  compteDe: cle => Demonstration.compteDuJeuDeDepart(cle),
  /** Connecte la personne d'aujourd'hui `cle` (geste connexion.demonstration) ; sert aux tests et à « Voir comme ». */
  async regarder(cle) {
    const compte = Pont.compteDe(cle);
    if (compte === null) throw new ErreurTechnique('Pont.regarder : personne inconnue ' + cle, { motif: 'pont' });
    const r = await serveur('connexion.demonstration', { compte });
    if (!r.ok) throw new ErreurTechnique('Pont.regarder : ' + cle + ' ne se connecte pas', { motif: 'pont' });
    nouvelleSessionDeLEcran();
    return r;
  },
});
