'use strict';
/* ==================================================================
   ESPACE DE LA SOCIÉTÉ : les écrans réels de PILIQI (dépôt, lecture
   seule), remplis avec les données de la maquette. Chaque écran garde
   les libellés, aides, colonnes, gestes et notifications du dépôt :
   TableauDeBord, VerificationSociete, IdentiteSociete,
   ParametresFiscauxSociete, LesCaisses, TelechargerLesDocuments,
   CabinetComptable (ce fichier) ; MembreResource, EtablissementResource,
   JournalAuditResource (app-real4.js).
   ================================================================== */

/* ------------------------------------------------------------------ fiches des sociétés de la maquette (identité, siège, établissements) */
const FICHE_SOC = {
  '0633': { rs: 'LEBRUN MOBILE', forme: 'sas', cap: 15000, imm: 'RCS Lyon', adr: '48 cours Gambetta', cp: '69003', ville: 'Lyon', valide: '2027-01-12', principal: 'LYN',
    etabs: { LYN: { nic: '00014', adr: '48 cours Gambetta', cp: '69003', ville: 'Lyon', email: 'gambetta@lebrun-mobile.example' } },
    sirene: [{ nic: '00022', ens: 'LEBRUN MOBILE PART DIEU', adr: '17 rue du Docteur Bouchut', cp: '69003', ville: 'LYON' }] },
  '0641': { rs: 'MOBILE EXPRESS', forme: 'sas', cap: 30000, imm: 'RCS Paris', adr: '112 rue Oberkampf', cp: '75011', ville: 'Paris', valide: '2027-01-08', principal: 'PAR',
    etabs: { PAR: { nic: '00011', adr: '112 rue Oberkampf', cp: '75011', ville: 'Paris', email: 'oberkampf@mobile-express.example' },
      MTR: { nic: '00029', adr: '4 place de la Croix-de-Chavaux', cp: '93100', ville: 'Montreuil', email: 'montreuil@mobile-express.example' },
      VIN: { nic: '00037', adr: '18 avenue du Château', cp: '94300', ville: 'Vincennes', email: 'vincennes@mobile-express.example' } },
    sirene: [{ nic: '00045', ens: 'BOUTIQUE NATION', adr: '21 place de la Nation', cp: '75012', ville: 'PARIS' }, { nic: '00060', ens: null, adr: '9 rue de la Roquette', cp: '75011', ville: 'PARIS' }] },
  '0655': { rs: 'TROC MULTIMEDIA', forme: 'sarl', cap: 8000, imm: 'RCS Nantes', adr: '7 rue Talensac', cp: '44000', ville: 'Nantes', valide: '2027-02-03', principal: 'NTE',
    etabs: { NTE: { nic: '00018', adr: '7 rue Talensac', cp: '44000', ville: 'Nantes', email: 'talensac@troc-multimedia.example' } },
    sirene: [{ nic: '00026', ens: 'TROC MULTIMEDIA REZE', adr: '2 avenue de la Libération', cp: '44400', ville: 'REZE' }] },
  '0702': { rs: 'MAISON FERRAND', forme: 'sas', cap: 50000, imm: 'RCS Lyon', adr: '102 cours Lafayette', cp: '69003', ville: 'Lyon', valide: '2027-01-06', principal: 'LYO',
    etabs: { LYO: { nic: '00012', adr: '102 cours Lafayette', cp: '69003', ville: 'Lyon', email: 'halles@maison-ferrand.example' },
      FDF: { nic: '00020', adr: '12 rue Victor Hugo', cp: '97200', ville: 'Fort-de-France', terr: 'Martinique', email: 'fortdefrance@maison-ferrand.example' } },
    sirene: [{ nic: '00038', ens: 'CAVE FERRAND', adr: '5 place des Terreaux', cp: '69001', ville: 'LYON', commune: '69381', ape: '47.25Z' }, { nic: '00053', ens: null, adr: '12 avenue du Général de Gaulle', cp: '97300', ville: 'CAYENNE', commune: '97302', ape: '47.29Z' }] },
};
const sirenBrut = d => DOS[d].siren.replace(/\s/g, '');
const tvaIntra = d => { const s = sirenBrut(d); return 'FR' + String((12 + 3 * (Number(s) % 97)) % 97).padStart(2, '0') + s; };
const FORMES = [['sarl', 'SARL'], ['eurl', 'EURL'], ['sas', 'SAS'], ['sasu', 'SASU'], ['sa', 'SA'], ['sca', 'SCA'], ['se', 'SE'], ['snc', 'SNC'], ['scs', 'SCS'], ['ei', 'Entrepreneur individuel (micro-entrepreneur compris)'], ['autre', 'Autre forme']];
const REGIMES = [['reel_normal_mensuel', 'Réel normal, déclaration mensuelle (CA3)'], ['reel_normal_trimestriel', 'Réel normal, déclaration trimestrielle (CA3)'], ['franchise_en_base', 'Franchise en base de TVA']];
const NOM_CABINET = 'Cabinet Exemple';
/* un nombre stable tiré d'un texte : les chiffres de la maquette ne bougent pas d'un affichage à l'autre */
function tirage(s, a, b) { let h = 2166136261; for (const c of String(s)) { h ^= c.charCodeAt(0); h = Math.imul(h, 16777619); } return a + ((h >>> 0) % (b - a + 1)); }
const plur = (n, s, p) => n + ' ' + (n > 1 ? p : s);
const dhm = iso => iso ? fd(iso) + ' à ' + iso.slice(11, 16) : '';

/* ------------------------------------------------------------------ réglages de la société gardés dans l'état de la maquette */
const REGLAGES_ORIG = {};
for (const d of Object.keys(FICHE_SOC)) REGLAGES_ORIG[d] = { tvaPer: DOS[d].tvaPer, regime: DOS[d].regime };
const ETABS_ORIG = {};
for (const d of Object.keys(FICHE_SOC)) ETABS_ORIG[d] = (ETABS[d] || []).map(m => m.slice());
function identite(d) {
  S.ident = S.ident || {};
  if (!S.ident[d]) { const F = FICHE_SOC[d]; S.ident[d] = { rs: F.rs, forme: F.forme, autre: '', cap: F.cap, capv: false, imm: F.imm, tva: tvaIntra(d), adr: F.adr, comp: '', cp: F.cp, ville: F.ville, ass: '', ctr: '', assAdr: '', couv: '' }; }
  return S.ident[d];
}
function fiscal(d) {
  S.fisc = S.fisc || {};
  if (!S.fisc[d]) S.fisc[d] = { reg: REGLAGES_ORIG[d].tvaPer === 'T' ? 'reel_normal_trimestriel' : 'reel_normal_mensuel', debits: false, fin: 12, au: false };
  return S.fisc[d];
}
/* les établissements créés dans la maquette s'ajoutent à ceux de départ ; « Réinitialiser » les retire */
function appliquerReglagesSoc() {
  for (const d of Object.keys(FICHE_SOC)) {
    const f = S && S.fisc && S.fisc[d], o = REGLAGES_ORIG[d];
    if (!f) { DOS[d].tvaPer = o.tvaPer; DOS[d].regime = o.regime; }
    else if (f.reg === 'franchise_en_base') { DOS[d].tvaPer = o.tvaPer; DOS[d].regime = 'IS · TVA : franchise en base de TVA (art. 293 B du CGI)'; }
    else { DOS[d].tvaPer = f.reg === 'reel_normal_trimestriel' ? 'T' : 'M'; DOS[d].regime = o.regime.replace(/CA3 (mensuelle|trimestrielle)( sur option)?/, f.reg === 'reel_normal_trimestriel' ? 'CA3 trimestrielle' : 'CA3 mensuelle'); }
    const connus = new Set(ETABS_ORIG[d].map(m => m[0]));
    const extra = lesEtablissementsDeLaBase(d).filter(e => !connus.has(e.code)).map(e => [e.code, e.nom, e.ville]);
    ETABS[d] = ETABS_ORIG[d].map(m => m.slice()).concat(extra);
  }
}
const renderSansReglagesSoc = render;
render = function () { appliquerReglagesSoc(); renderSansReglagesSoc(); };
/* les établissements : fiche (SIRET, adresse, territoire) et état */
function etabFiche(d, g) {
  const F = FICHE_SOC[d] || { etabs: {}, principal: null }, base = F.etabs[g], b = lesEtablissementsDeLaBase(d).find(e => e.code === g) || null;
  const x = b ? { code: b.code, nom: b.nom, nic: String(b.siret).slice(9), adr: b.adresse || '', cp: b.code_postal || '', ville: b.ville || '', email: b.email || '', terr: TERRITOIRES_M1[b.territoire] || 'Métropole' } : null;
  const m = base || x || { nic: '00099', adr: '', cp: '', ville: '' };
  const ferme = b && b.statut !== 'actif' ? (b.motif_fermeture === 'cessation' ? 'cessation' : 'temporaire') : null;
  return Object.assign({ code: g, nom: etabLab(d, g), siret: sirenBrut(d) + m.nic, terr: m.terr || 'Métropole', principal: b ? b.est_etablissement_principal === true : F.principal === g, ferme, cede: false, email: m.email || '' }, m, { nom: (b && b.nom) || etabLab(d, g) });
}
function etatEtab(f) {
  if (f.cede) return 'Cédé';
  if (f.ferme === 'cessation') return 'Fermé : cessation d’activité';
  if (f.ferme === 'temporaire') return 'Fermé temporairement';
  return 'Ouvert';
}
const etablissementsDeLaPortee = d => etabsVus(d).map(m => m[0]);
function audit(d, cat, action, o = {}) {
  S.aud = S.aud || {}; S.aud[d] = S.aud[d] || [];
  S.aud[d].unshift(Object.assign({ id: uid('au'), at: stamp(), cat, action, portee: 'societe', by: qui().n, orig: 'membre' }, o));
}

/* ------------------------------------------------------------------ bienvenue (filament.bienvenue) */
function libelleDuRoleDeSociete(d) {
  const sc = perimetre();
  if (sc.role === 'prop') return 'Propriétaire de ' + identite(d).rs;
  return 'Administrateur';
}
function bienvenue(d) {
  const p = qui();
  return fiSec('', `<div class="pg-bienvenue">${av(S.per)}<div class="t"><h2>Bonjour ${esc(p.n)}</h2><p>${esc(libelleDuRoleDeSociete(d))}</p></div>${fiBtn('Déconnexion', 'umout', {}, { c: 'gray', icon: 'logout' })}</div>`);
}

/* ------------------------------------------------------------------ « À faire » de l'espace de la société (ChosesAFaireDeLaSociete) */
const URGENCE = { rouge: ['Urgent', 'danger'], orange: ['En attente', 'warning'], gris: ['Pour information', 'gray'] };
function chosesAFaireDeLaSociete(d) {
  const sc = perimetre(), prop = sc.role === 'prop', out = [];
  /* TVA : le crédit de TVA, pour le propriétaire seul */
  if (prop && !sansTvaCh(d)) {
    const anc = ancreCh(d);
    if (!anc) {
      const prem = periodesCh(d, TODAY.slice(0, 7))[0];
      if (!periodesCh(d, TODAY.slice(0, 7)).some(periodeFinie)) out.push({ cle: 'credit_de_tva_a_venir', u: 'gris', groupe: 'TVA', phrase: 'Crédit de TVA à déclarer à partir du ' + fd(addDays(perEnd(prem), 1)) + ' (déclaration ' + deLaPeriode(d, prem) + ').', bouton: 'Voir', gris: 1 });
      else out.push({ cle: 'credit_de_tva_a_indiquer', u: 'orange', groupe: 'TVA', phrase: 'Indiquez le crédit de TVA de votre dernière déclaration.', bouton: 'Saisir', a: 'chcredgo',
        precision: 'Tant qu’il manque, la TVA à payer est une estimation sans crédit. Vous pouvez le déclarer pour n’importe quel ' + nomPeriode(d) + ' depuis votre arrivée (' + libPeriode(d, prem) + ').' });
    } else {
      const st = etatCredit(d, anc);
      if (st === 'a_verifier') out.push({ cle: 'credit_de_tva_en_attente', u: 'gris', groupe: 'TVA', phrase: 'Crédit de TVA saisi, en attente de la vérification de votre comptable.', bouton: 'Voir', a: 'chcredgo', gris: 1 });
      if (st === 'non_verifie') out.push({ cle: 'credit_de_tva_en_attente', u: 'gris', groupe: 'TVA', phrase: 'Crédit de TVA saisi, non vérifié par un comptable : faites-le vérifier par votre expert-comptable.', bouton: 'Voir', a: 'chcredgo', gris: 1 });
    }
  }
  /* Charges : renvoyées par le comptable (propriétaire et administrateur coché), à valider (propriétaire sans comptable) */
  const A_ = accesCh(d, 'soc'), rows = chargesCh(d).filter(x => voitLaCharge(A_, x));
  const renv = rows.filter(x => x.st === 'renv').length, aval = rows.filter(x => ['av', 'sc'].includes(x.st)), sc0 = aval.filter(x => x.st === 'sc').length;
  if (A_.valide && aval.length) out.push({ cle: 'charges_a_valider', u: 'orange', groupe: 'Charges', phrase: (aval.length > 1 ? aval.length + ' charges à valider' : '1 charge à valider') + (sc0 ? ', ' + (sc0 > 1 ? 'dont ' + sc0 + ' pièces sans chiffres à saisir' : 'dont 1 pièce sans chiffres à saisir') : '') + ' : leur TVA déductible ne compte qu’en estimation tant qu’elles ne le sont pas.', bouton: 'Valider', r: { v: 'fin', t: 'charges' }, vue: 'a_valider' });
  if (renv) out.push({ cle: 'charges_renvoyees', u: 'rouge', groupe: 'Charges', phrase: (renv > 1 ? renv + ' charges renvoyées par votre comptable' : '1 charge renvoyée par votre comptable') + ' : corrigez ou remplacez sa pièce, elle repassera « à valider ».', bouton: 'Corriger', r: { v: 'fin', t: 'charges' }, vue: 'renvoyees' });
  /* Équipe : les nominations d'un administrateur, les mots de passe encore égaux à l'identifiant, pour le propriétaire */
  if (prop) {
    membres(d).filter(m => m.nomPar && !m.nomGardee && m.st !== 'retire').forEach(m => out.push({ cle: 'nomination', u: 'orange', groupe: 'Équipe', phrase: m.n + ' a été nommé responsable de ' + etabLab(d, m.mg) + ' par ' + m.nomPar + ' : gardez ou annulez cette nomination.', bouton: 'Garder ou annuler', r: { v: 'soc', t: 'roles', x: m.id } }));
    const n = membres(d).filter(m => m.mdpId && m.st === 'actif').length;
    if (n) out.push({ cle: 'mots_de_passe', u: 'gris', groupe: 'Équipe', phrase: (n > 1 ? n + ' comptes ont encore leur identifiant pour mot de passe' : '1 compte a encore son identifiant pour mot de passe') + ' : il n’ouvre son compte que depuis un poste reconnu de l’établissement.', bouton: 'Voir', r: { v: 'soc', t: 'roles' }, gris: 1 });
  }
  const rang = { rouge: 0, orange: 1, gris: 2 };
  return out.sort((a, b) => rang[a.u] - rang[b.u]);
}
A.afgo = affichage(ds => { const r = JSON.parse(ds.r); if (ds.vue) { const f = filtresCh(qui().d); f.vue = ds.vue; f.ty = f.ym = null; } go(r); });
/* le bouton du message de la TVA mène au bloc du crédit, sur la page TVA de l'espace où l'on est */
A.chcredgo = affichage(() => {
  const el = document.getElementById('credit-de-tva');
  if (el) { el.scrollIntoView({ block: 'start', behavior: 'smooth' }); return; }
  const r = route() || {}; S.scrollTo = 'credit-de-tva';
  if (r.v === 'c' && r.x) return go({ v: 'c', t: 'clients', x: r.x, s: 'tva' });
  if (r.v === 'dos' && r.d) return go({ v: 'dos', d: r.d, t: 'tva' });
  if (r.v === 'mir') return go({ v: 'mir', t: 'tva' });
  go({ v: 'fin', t: 'tva' });
});
function sectionAFaire(d) {
  const L = chosesAFaireDeLaSociete(d);
  if (!L.length) return '';
  return fiSec(`${hi('clipboard', 24)} À faire`, `<ul class="pg-afaire">${L.map(c => {
    const [lab, col] = URGENCE[c.u];
    const bouton = c.r ? fiBtn(esc(c.bouton), 'afgo', { r: JSON.stringify(c.r), vue: c.vue || '' }, { sz: 'sm', c: c.gris ? 'gray' : '' }) : c.a ? fiBtn(esc(c.bouton), c.a, {}, { sz: 'sm', c: c.gris ? 'gray' : '' }) : `<span class="pg-gris">${esc(c.bouton)}</span>`;
    return `<li data-a-faire="${c.cle}"><div class="t"><div class="hd">${fiBadge(lab, col)}<span class="gr">${esc(c.groupe)}</span></div><p class="ph">${esc(c.phrase)}</p>${c.precision ? `<p class="pr">${esc(c.precision)}</p>` : ''}</div>${bouton}</li>`;
  }).join('')}</ul>`, { cls: 'pg-sec-ic' });
}

/* ------------------------------------------------------------------ vos premières étapes (propriétaire, tant qu'il en reste une) */
function etapesDuProprietaire(d) {
  if (perimetre().role !== 'prop') return [];
  const F = fiscal(d), nbEtab = (ETABS[d] || []).length, nbComptes = membres(d).filter(m => m.role !== 'prop' && m.st !== 'retire').length, anc = ancreCh(d);
  const L = [
    { titre: 'Saisir le code du courrier recommandé', faite: true, etat: 'Validée le ' + fd(FICHE_SOC[d].valide) + '.', r: { v: 's', t: 'verif' } },
    { titre: 'Choisir le régime de TVA', faite: true, etat: 'Régime choisi : ' + REGIMES.find(x => x[0] === F.reg)[1] + '.', r: { v: 's', t: 'fisc' } },
  ];
  if (!sansTvaCh(d)) {
    const prem = periodesCh(d, TODAY.slice(0, 7))[0];
    L.push({ titre: 'Votre TVA avant PILIQI : avez-vous un crédit de TVA ?', faite: !!anc,
      etat: anc ? 'Indiqué : ' + soldeDeclare(d, anc) + ', ' + ETAT_CREDIT[etatCredit(d, anc)][0].toLowerCase() + '.' : 'Indiquez le crédit de TVA de votre déclaration ' + deLaPeriode(d, prem) + ', ou d’une plus récente : négatif pour un crédit, 0 € si vous n’en avez pas.', a: 'chcredgo' });
  }
  L.push({ titre: nbEtab ? 'Ajouter un établissement' : 'Créer votre premier établissement', faite: nbEtab > 0, etat: nbEtab ? plur(nbEtab, 'établissement', 'établissements') : 'Choisissez-le dans la liste de ceux de votre SIREN.', r: { v: 'soc', t: 'etabs', x: 'new' } });
  L.push({ titre: 'Ajouter votre équipe', faite: nbComptes > 0, etat: nbComptes ? (nbComptes > 1 ? nbComptes + ' comptes en plus du vôtre' : '1 compte en plus du vôtre') : 'Créez les comptes de vos administrateurs, responsables, vendeurs et observateurs.', r: { v: 'soc', t: 'roles' } });
  return L;
}
function sectionEtapes(d) {
  const L = etapesDuProprietaire(d);
  if (!L.length || L.every(e => e.faite)) return '';
  return fiSec(`${hi('list', 24)} Vos premières étapes`, `<ol class="pg-etapes">${L.map(e => `<li>${e.faite ? `<span class="ok" aria-label="Faite">${hi('ok', 24)}</span>` : `<span class="no" aria-label="À faire">${hi('dots', 24)}</span>`}<div>${e.r ? `<button class="fi-lk u" data-a="go" data-r="${esc(JSON.stringify(e.r))}">${esc(e.titre)}</button>` : `<button class="fi-lk u" data-a="${e.a}">${esc(e.titre)}</button>`}<p>${esc(e.etat)}</p></div></li>`).join('')}</ol>`);
}

/* ------------------------------------------------------------------ « Ma démonstration » (MaDemonstration, propriétaire seul) */
function maDemonstration(d) {
  if (perimetre().role !== 'prop') return '';
  S.demo = S.demo || {};
  const D = S.demo[d], P = [], notes = [];
  let boutons = '';
  if (!D) { P.push('Une société fictive, déjà remplie : plusieurs établissements, toute l’équipe, treize mois de ventes, d’achats et de clôtures. Rien de votre vraie société n’y entre.'); boutons = fiBtn('Créer ma démonstration', 'demcree'); }
  else {
    const jours = Math.max(0, Math.round((new Date(D.fin) - new Date(TODAY)) / 86400000));
    P.push('Supprimée le ' + fd(D.fin) + ', dans ' + plur(jours, 'jour', 'jours') + '. Vous pouvez donner le lien à votre équipe. Repère de votre démonstration : ' + D.repere + '.');
    if (D.renouv) notes.push('Ancien lien coupé le ' + dhm(D.renouv) + '.');
    if (D.zero) notes.push('Remise à zéro le ' + dhm(D.zero) + '.');
    boutons = fiBtn('Ouvrir ma démonstration', 'demouvre') + fiBtn('Renouveler le lien', 'demrenouv', {}, { c: 'gray' }) + fiBtn('Recommencer à zéro', 'demzero', {}, { c: 'gray' });
  }
  return `<div id="ma-demonstration">${fiSec(`${hi('play', 24)} Ma démonstration`, `<div class="pg-demo" data-carte-de-la-demonstration="${D ? 'prete' : 'a_creer'}">${P.map(t => `<p>${esc(t)}</p>`).join('')}<div class="pg-btns">${boutons}</div>${notes.map(t => `<p class="pg-note">${esc(t)}</p>`).join('')}<p class="pg-note">Chaque création, renouvellement, ouverture et nouveau départ s’inscrit au journal d’audit de la société, sans jamais le lien.</p></div>`)}</div>`;
}
const LIEN_DEMO = () => 'https://demonstration.exemple/#' + Array.from({ length: 43 }, (_, i) => 'abcdefghijkmnpqrstuvwxyzABCDEFGHJKLMNPQRSTUVWXYZ23456789'[tirage(stamp() + i, 0, 55)]).join('');
function montrerLeLien() {
  fiModal({ h: 'Le lien de votre démonstration', w: 'w2', foot: `<button type="button" class="fi-btn gray" data-a="mclose">Fermer</button>`,
    body: `<div class="pg-lien"><p class="b" data-lien-de-la-demonstration>${esc(LIEN_DEMO())}</p>${fiBtn('Copier le lien', 'demcopie')}<p class="pg-copie" hidden>Lien copié.</p><p>Le lien vous a été envoyé par e-mail. S’il est perdu, renouvelez-le.</p><p class="pg-note">Le lien ne se montre qu’une fois : il n’est gardé nulle part. Il peut rester dans l’historique de votre navigateur et chez une messagerie qui réécrit les liens.</p></div>` });
}
A.demcopie = affichage((ds, el) => { const p = el.closest('.pg-lien'); try { navigator.clipboard.writeText(p.querySelector('[data-lien-de-la-demonstration]').textContent); } catch (e) { /* copie refusée par le navigateur */ } p.querySelector('.pg-copie').hidden = false; });
A.demcree = affichage(() => fiConfirm({ f: 'demcree', h: 'Créer ma démonstration', icon: 'h-play', submit: 'Créer ma démonstration', d: '', body: '<p class="fi-desc">Votre démonstration est la copie d’une société fictive de votre activité, que vous et votre équipe pouvez essayer pendant 30 jours ; elle est ensuite supprimée. Rien de votre vraie société n’y entre. Le lien s’affiche une seule fois et part par e-mail à votre adresse de connexion.</p>' }));
F.demcree = ecrit('transition.demo', () => { const d = qui().d; S.demo = S.demo || {}; S.demo[d] = { fin: addDays(TODAY, 30), repere: 'D-' + String(tirage(d + stamp(), 1000, 9999)), at: stamp() }; audit(d, 'Accès', 'Démonstration créée'); closeModal(); render(); montrerLeLien(); });
A.demouvre = affichage(() => fiNotify('Votre démonstration s’ouvre dans un nouvel onglet, par un billet signé d’une minute.', 'info', 'Dans la maquette, aucune copie n’est créée.'));
A.demrenouv = affichage(() => fiModal({ f: 'demrenouv', h: 'Renouveler le lien', submit: 'Renouveler le lien', body: `<p class="fi-desc">Le lien n’est gardé nulle part : PILIQI en tire un nouveau, l’affiche ici et vous l’envoie par e-mail. L’ancien cessera de marcher dès que la démonstration l’aura reçu, en général en quelques secondes, sur tous les appareils, pour tous ceux à qui vous l’aviez donné, et toutes les visites ouvertes se fermeront, la vôtre comprise : rouvrez-la par « Ouvrir ma démonstration ». Votre démonstration et ce que vous y avez fait restent.</p>${fx.text('mdp', 'Votre mot de passe', { type: 'password', req: 1 })}` }));
F.demrenouv = ecrit('transition.demo', f => { if (!fval(f, 'mdp')) return fiRefuse('Saisissez votre mot de passe.'); const d = qui().d; S.demo[d].renouv = stamp(); audit(d, 'Accès', 'Lien de la démonstration renouvelé'); closeModal(); render(); montrerLeLien(); });
A.demzero = affichage(() => fiConfirm({ f: 'demzero', h: 'Recommencer à zéro', icon: 'h-arrows', submit: 'Confirmer', body: '<p class="fi-desc">Votre démonstration repart de la société fictive de départ ; le lien reste le même ; la date de fin ne bouge pas.</p>' }));
F.demzero = ecrit('transition.demo', () => { const d = qui().d; S.demo[d].zero = stamp(); audit(d, 'Accès', 'Démonstration remise à zéro'); closeModal(); render(); fiNotify('Votre démonstration repart de zéro : elle se prépare.'); });

/* ------------------------------------------------------------------ graphiques du tableau de bord (GrilleDesGraphiques, modèle « G1 + chiffres de G2 ») */
const POIDS_ETAB = { PAR: 45, MTR: 31, VIN: 24, LYO: 72, FDF: 28, NTE: 100, LYN: 100 };
function caDuMois(d, ym) {
  const T = (SEED.TVAP || {})[d] || {}, m = +ym.slice(5, 7), y = +ym.slice(0, 4);
  const val = k => { const x = T[k]; return x ? (x.A1 || 0) + (x.E2 || 0) : 0; };
  let v;
  if (y < 2027) v = Math.round(val(cadenceT(d) ? 'T1' : 'M01') * 0.93 / (cadenceT(d) ? 3 : 1));
  else if (DOS[d].tvaPer === 'T' || T.T1) { const q = Math.ceil(m / 3), k = 'T' + q, w = [0.32, 0.33, 0.35][(m - 1) % 3]; v = T[k] ? Math.round(val(k) * w) : Math.round(val('T3') * 0.36); }
  else { const k = 'M' + String(m).padStart(2, '0'); v = T[k] ? val(k) : Math.round(val('M10') * (m === 11 ? 1.06 : 1.18)); }
  if (ym === TODAY.slice(0, 7)) v = Math.round(v * 3 / 31);
  return v;
}
const caDuMoisEtab = (d, ym, g) => { const L = (ETABS[d] || []).map(m => m[0]), tot = L.reduce((s, x) => s + (POIDS_ETAB[x] || 20), 0); return Math.round(caDuMois(d, ym) * (POIDS_ETAB[g] || 20) / tot); };
const DOUZE_MOIS = () => { const out = []; let y = +TODAY.slice(0, 4), m = +TODAY.slice(5, 7); for (let i = 0; i < 12; i++) { out.unshift(y + '-' + String(m).padStart(2, '0')); m--; if (!m) { m = 12; y--; } } return out; };
const GRAPHIQUES = [['ca_mois', 'Chiffre d’affaires HT par mois'], ['ventes_achats', 'Ventes et achats HT par mois'], ['tva_mois', 'TVA à payer par mois (estimation)'], ['ca_an', 'Chiffre d’affaires HT par an'], ['marge', 'Marge brute HT par mois'], ['ca_etab', 'Chiffre d’affaires par établissement'],
  ['taux', 'Ventes par taux de TVA'], ['part_pro', 'Particuliers et professionnels'], ['modes', 'Encaissements par mode de paiement'], ['produits', 'Meilleurs produits'], ['clients', 'Meilleurs clients'], ['fournisseurs', 'Achats par fournisseur'], ['anciennete', 'Factures à encaisser par ancienneté'],
  ['stock', 'Valeur du stock au coût moyen'], ['panier', 'Nombre de ventes et panier moyen'], ['avoirs', 'Avoirs émis par mois'], ['jours', 'Ventes par jour de la semaine'], ['art_serv', 'Articles et services'], ['ecart', 'Écart des prix d’achat']];
const DESC_GRAPHIQUE = { ca_mois: 'Les ventes HT émises, moins les avoirs émis, mois par mois.', ventes_achats: 'Les ventes HT nettes des avoirs et les achats de marchandises HT (factures d’achat validées, nettes des avoirs fournisseur).', tva_mois: 'La TVA collectée des ventes (nette des avoirs), moins la TVA déductible des achats et des charges validées.', ca_etab: 'Les ventes HT nettes des avoirs de chaque établissement, sur la période.' };
function reglagesGraphiques(d) { S.graph = S.graph || {}; const k = S.per; if (!S.graph[k]) S.graph[k] = { per: 'douze', etab: '', cmp: false, cartes: ['ca_mois', 'tva_mois', 'ca_etab'], voir: {} }; return S.graph[k]; }
function voitLesGraphiques(d) { const sc = perimetre(); return sc.role === 'prop' || (sc.role === 'admin'); }
function barresSvg(series, labels, o = {}) {
  const W = 640, H = 220, pl = 64, pb = 28, pt = 12, max = Math.max(1, ...series.flatMap(s => s.v.map(Math.abs))), n = labels.length, k = series.length;
  const bw = Math.max(4, Math.min(28, ((W - pl - 8) / n - 6) / k)), x0 = i => pl + (W - pl - 8) * (i + 0.5) / n, y = v => pt + (H - pt - pb) * (1 - Math.max(0, v) / max);
  const ticks = [0, 0.5, 1].map(t => `<line x1="${pl}" x2="${W - 8}" y1="${y(max * t)}" y2="${y(max * t)}" class="gl"/><text x="${pl - 8}" y="${y(max * t) + 4}" text-anchor="end" class="ax">${esc(enEuros(Math.round(max * t / 100) * 100).replace(',00', ''))}</text>`).join('');
  const bars = series.map((s, j) => s.v.map((v, i) => { const h = Math.max(0, y(0) - y(v)), xx = x0(i) - (k * bw + (k - 1) * 2) / 2 + j * (bw + 2); return h ? `<path class="b${j}" d="M${xx},${y(0)} v${-(h - 4)} q0,-4 4,-4 h${bw - 8} q4,0 4,4 v${h - 4} z"><title>${esc(labels[i] + ' · ' + s.n + ' : ' + enEuros(v))}</title></path>` : ''; }).join('')).join('');
  const lx = labels.map((l, i) => `<text x="${x0(i)}" y="${H - 8}" text-anchor="middle" class="ax">${esc(l)}</text>`).join('');
  return `<svg viewBox="0 0 ${W} ${H}" class="pg-svg" role="img" aria-label="${esc(o.aria || '')}">${ticks}${bars}${lx}</svg>`;
}
function carteGraphique(d, g, key, i, n) {
  const titre = (GRAPHIQUES.find(x => x[0] === key) || [key, key])[1], mois = DOUZE_MOIS(), etabs = etablissementsDeLaPortee(d).filter(x => !g.etab || x === g.etab);
  const ca = ym => etabs.reduce((s, x) => s + caDuMoisEtab(d, ym, x), 0), lab = mois.map(ym => ABR[+ym.slice(5, 7) - 1]);
  let corps = '', chiffres = null, legende = '';
  if (key === 'ca_mois') { const v = mois.map(ca); corps = barresSvg([{ n: 'CA HT', v }], lab, { aria: titre }); chiffres = mois.map((ym, j) => [nomDuMois(ym), enEuros(v[j])]); }
  else if (key === 'ventes_achats') { const v = mois.map(ca), a = v.map(x => Math.round(x * 0.62)); corps = barresSvg([{ n: 'Ventes HT', v }, { n: 'Achats HT', v: a }], lab, { aria: titre }); legende = `<p class="pg-leg"><span class="k0"></span>Ventes HT <span class="k1"></span>Achats HT</p>`; chiffres = mois.map((ym, j) => [nomDuMois(ym), enEuros(v[j]) + ' · ' + enEuros(a[j])]); }
  else if (key === 'tva_mois') { const rows = chargesCh(d), v = mois.map(ym => ym >= '2027-01' ? Math.max(0, tvaDuMoisCh(d, ym, rows).estimee) : 0); corps = barresSvg([{ n: 'TVA à payer (estimation)', v }], lab, { aria: titre }); chiffres = mois.map((ym, j) => [nomDuMois(ym), enEuros(v[j])]); }
  else if (key === 'ca_etab') { const v = etabs.map(x => mois.reduce((s, ym) => s + caDuMoisEtab(d, ym, x), 0)); corps = barresSvg([{ n: 'CA HT', v }], etabs.map(x => x), { aria: titre }); chiffres = etabs.map((x, j) => [etabLab(d, x), enEuros(v[j])]); }
  else corps = `<p class="pg-gris">La maquette n’a pas les données de ce graphique : dans PILIQI, il se calcule depuis les documents des établissements.</p>`;
  const ouvert = !!g.voir[key];
  return `<section class="pg-carte"><div class="hd"><h3>${esc(titre)}</h3><div class="acts"><span class="fi-in"><select aria-label="Type du graphique"><option>Barres</option><option>Lignes</option><option>Aires</option></select></span>${i > 0 ? `<button class="ib" data-a="grmonte" data-k="${key}" title="Monter" aria-label="Monter">${hi('chevu', 18)}</button>` : ''}${i < n - 1 ? `<button class="ib" data-a="grdesc" data-k="${key}" title="Descendre" aria-label="Descendre">${hi('chevd', 18)}</button>` : ''}<button class="ib" data-a="grretire" data-k="${key}" title="Retirer" aria-label="Retirer">${hi('x', 18)}</button></div></div>${DESC_GRAPHIQUE[key] ? `<p class="pg-gris">${esc(DESC_GRAPHIQUE[key])}</p>` : ''}${legende}${corps}${chiffres ? `<button class="fi-lk" data-a="grvoir" data-k="${key}">${ouvert ? 'Masquer les chiffres' : 'Voir les chiffres'}</button>${ouvert ? `<table class="pg-chiffres-t"><tbody>${chiffres.map(([a, b]) => `<tr><td>${esc(a)}</td><td class="r">${esc(b)}</td></tr>`).join('')}</tbody></table>` : ''}` : ''}</section>`;
}
function chiffresCles(d, g) {
  const ym = TODAY.slice(0, 7), etabs = etablissementsDeLaPortee(d).filter(x => !g.etab || x === g.etab), tous = !g.etab && etabs.length === (ETABS[d] || []).length;
  const ca = etabs.reduce((s, x) => s + caDuMoisEtab(d, ym, x), 0), ca1 = Math.round(ca / 1.043), achats = Math.round(ca * 0.58), achats1 = Math.round(achats / 0.97);
  const varia = (a, b) => { const c = Math.round((a - b) * 10000 / Math.abs(b)); return (c > 0 ? '+' : '') + (c / 100).toFixed(1).replace('.', ',').replace(',0', '') + ' % sur un an'; };
  const rd = etabs.reduce((s, x) => s + tirage(d + x + 'rd', 40000, 380000), 0), rr = etabs.reduce((s, x) => s + tirage(d + x + 'rr', 0, 60000), 0);
  let tva = '';
  if (!sansTvaCh(d)) {
    const rows = chargesCh(d), P = reportCh(d, rows), per = periodeDuMois(d, ym), E = P[per], m = tvaDuMoisCh(d, ym, rows);
    if (tous && E) {
      const anc = ancreCh(d), pastille = anc ? [ETAT_CREDIT[etatCredit(d, anc)][1], 'Crédit de départ : ' + soldeDeclare(d, anc) + ' · ' + ETAT_CREDIT[etatCredit(d, anc)][0].toLowerCase()] : ['warning', 'Crédit de TVA de départ à indiquer'];
      tva = `<div class="pg-ch" data-chiffre="tva"><div class="l">TVA à payer (estimation) · ${esc(ucf(libPeriode(d, per)))} <span title="Calculée depuis vos documents et vos charges validées, avec le crédit de TVA reporté de la période d’avant. L’état de TVA officiel, avec l’exigibilité des services et les règles de la déclaration, viendra avec la comptabilité.">${hi('info', 16)}</span></div><div class="v" data-tva="reelle">${enEuros(E.r.aPayer || 0)}</div><div class="pa">${E.r.credit > 0 ? fiBadge('Crédit de TVA à reporter : ' + enEuros(E.r.credit), 'info') : ''}${fiBadge(esc(pastille[1]), pastille[0])}</div><div class="p" data-tva="calcul">${esc(calculDuReport(d, E))}</div><div class="p">collectée ${enEuros(E.mt.coll)} − déductible ${enEuros(E.mt.ded)}</div>${E.e ? `<div class="p" data-tva="estimation">estimation avec les charges à valider : ${E.e.aPayer > 0 ? enEuros(E.e.aPayer) + ' à payer' : enEuros(E.e.credit) + ' de crédit à reporter'}</div>` : ''}<button class="fi-lk" data-a="chcredgo">Indiquer ou voir le crédit de TVA</button></div>`;
    } else tva = `<div class="pg-ch" data-chiffre="tva"><div class="l">TVA à payer (estimation)</div><div class="v">${enEuros(m.reelle)}</div><div class="p">collectée ${enEuros(m.coll)} − déductible ${enEuros(m.ded)}</div><div class="p" data-tva="sans-le-report">sans le report du crédit de TVA, qui se calcule sur toute la société</div></div>`;
  }
  return `<div class="pg-chs" aria-label="Chiffres clés du mois"><div class="pg-ch" data-chiffre="ca"><div class="l">CA HT du mois</div><div class="v">${enEuros(ca)}</div><div class="p">${varia(ca, ca1)}</div></div><div class="pg-ch" data-chiffre="achats"><div class="l">Achats HT du mois</div><div class="v">${enEuros(achats)}</div><div class="p">${varia(achats, achats1)}</div></div>${tva}<div class="pg-ch" data-chiffre="restant_du"><div class="l">Restant dû des clients</div><div class="v">${enEuros(rd)}</div><div class="p">dont ${enEuros(rr)} en retard</div></div></div>`;
}
function grilleDesGraphiques(d) {
  const g = reglagesGraphiques(d), etabs = etabsVus(d), dispo = GRAPHIQUES.filter(x => !g.cartes.includes(x[0]));
  const filtres = `<div class="pg-filtres"><label><span>Période</span><span class="fi-in"><select data-c="grper"><option value="douze"${g.per === 'douze' ? ' selected' : ''}>12 derniers mois</option><option value="an"${g.per === 'an' ? ' selected' : ''}>Année 2027 (exercice en cours)</option><option value="prec"${g.per === 'prec' ? ' selected' : ''}>Année 2026 (exercice précédent)</option></select></span></label><label><span>Établissement</span><span class="fi-in"><select data-c="gretab"><option value="">Tous mes établissements</option>${etabs.map(m => `<option value="${m[0]}"${g.etab === m[0] ? ' selected' : ''}>${esc(m[1])}</option>`).join('')}</select></span></label><label class="fi-chk"><input type="checkbox" data-c="grcmp"${g.cmp ? ' checked' : ''}><span>Comparer avec l’année précédente</span></label><label><span>Ajouter un graphique</span><span class="fi-in"><select data-c="graj"><option value="">${dispo.length ? '— Choisir —' : 'Tous les graphiques sont affichés'}</option>${dispo.map(x => `<option value="${x[0]}">${esc(x[1])}</option>`).join('')}</select></span></label></div>`;
  const cartes = g.cartes.length ? `<div class="pg-cartes">${g.cartes.map((k, i) => carteGraphique(d, g, k, i, g.cartes.length)).join('')}</div>` : `<p class="pg-gris">Aucun graphique : ajoutez-en un par le menu « Ajouter un graphique ».</p>`;
  return `<div class="pg-graph">${chiffresCles(d, g)}${filtres}${cartes}</div>`;
}
CH.grper = affichage(el => { reglagesGraphiques().per = el.value; render(); });
CH.gretab = affichage(el => { reglagesGraphiques().etab = el.value; render(); });
CH.grcmp = affichage(el => { reglagesGraphiques().cmp = el.checked; render(); });
CH.graj = affichage(el => { if (el.value) { reglagesGraphiques().cartes.push(el.value); render(); } });
A.grretire = affichage(ds => { const g = reglagesGraphiques(); g.cartes = g.cartes.filter(k => k !== ds.k); render(); });
A.grmonte = affichage(ds => { const L = reglagesGraphiques().cartes, i = L.indexOf(ds.k); if (i > 0) { [L[i - 1], L[i]] = [L[i], L[i - 1]]; render(); } });
A.grdesc = affichage(ds => { const L = reglagesGraphiques().cartes, i = L.indexOf(ds.k); if (i >= 0 && i < L.length - 1) { [L[i + 1], L[i]] = [L[i], L[i + 1]]; render(); } });
A.grvoir = affichage(ds => { const g = reglagesGraphiques(); g.voir[ds.k] = !g.voir[ds.k]; render(); });

/* ------------------------------------------------------------------ le tableau de bord de la société (TableauDeBord) */
const GROUPES_AF = [['brouillon de facture', 'brouillons de facture'], ['devis qui expire', 'devis qui expirent'], ['achat à valider', 'achats à valider'], ['pièce du fournisseur manquante', 'pièces du fournisseur manquantes'], ['produit en stock bas', 'produits en stock bas'], ['preuve à fournir', 'preuves à fournir']];
function aFaireDuEtablissement(d, g) {
  const out = [];
  GROUPES_AF.forEach(([s, p], i) => { const n = tirage(d + g + i, -3, 4); if (n > 0) out.push(n + ' ' + (n > 1 ? p : s)); });
  const av = tirage(d + g + 'av', 0, 2); if (av) out.push(av + ' ' + (av > 1 ? 'avoirs non utilisés' : 'avoir non utilisé') + ' (' + enEuros(av * tirage(d + g + 'avm', 1500, 6000)) + ')');
  return out;
}
function pgSocDash(d) {
  const sc = perimetre(), prop = sc.role === 'prop', etabs = etabsVus(d), I = identite(d);
  let h = bienvenue(d) + sectionAFaire(d) + sectionEtapes(d) + maDemonstration(d);
  if (!sansTvaCh(d) && ['prop', 'admin'].includes(sc.role)) h += messageTvaHtml(messageTva(d, false, prop));
  if (voitLesGraphiques(d)) h += grilleDesGraphiques(d);
  h += fiSec(`${hi('shield', 24)} Vérification de la société`, `<p>Votre société est validée depuis le ${fd(FICHE_SOC[d].valide)}.</p><p>SIREN : ${sirenBrut(d)}</p>`);
  if (prop) {
    const L = S.L[d], dem = demandesEnvoyees(d);
    h += fiSec(`${hi('briefcase', 24)} Cabinet comptable`, `<p><button class="fi-lk u" data-a="go" data-r="${esc(JSON.stringify({ v: 's', t: 'cab' }))}">${L.st === 'liee' ? 'Cabinet comptable : ' + NOM_CABINET : 'Aucun cabinet lié'}</button></p>${dem.map(x => `<p class="pg-gris">Votre demande à ${esc(x.nom)} attend sa réponse.</p>`).join('')}`);
  }
  const lignes = etabs.map(([g, nom]) => {
    const f = etabFiche(d, g), n = tirage(d + g + 'n', 2, 14), rd = tirage(d + g + 'r', 30000, 420000), nr = tirage(d + g + 'nr', 0, 3), rr = nr ? tirage(d + g + 'rr', 8000, 90000) : 0, af = aFaireDuEtablissement(d, g), rm = { v: 'm', g, t: 'dash' };
    return `<tr><td><b>${esc(nom)}</b> (${esc(g)})</td><td>${esc(f.siret)} · établissement vérifié</td><td>${f.cede || f.ferme ? 'Cet établissement est fermé' : 'ouvert'}</td><td class="r"><button class="fi-lk" data-a="go" data-r="${esc(JSON.stringify({ v: 'm', g, t: 'ventes' }))}">${n}</button></td><td class="r">${enEuros(rd)}</td><td class="r${nr ? ' pg-retard' : ''}">${nr} · ${enEuros(rr)}</td><td data-a-faire-du-etablissement="${esc(g)}">${af.length ? `<button class="fi-lk" data-a="go" data-r="${esc(JSON.stringify(rm))}">${esc(af.join(' · '))}</button>` : '—'}</td></tr>`;
  }).join('');
  const nommer = sc.role !== 'prop' && membreDe(d, S.per) && (membreDe(d, S.per).soc || []).includes('RESPONSABLES_NOMMER') ? `<p class="pg-mb">Nommer un responsable : <button class="fi-lk u" data-a="go" data-r="${esc(JSON.stringify({ v: 'soc', t: 'roles' }))}">Comptes</button></p>` : '';
  h += fiSec(`${hi('store', 24)} Vos établissements`, nommer + (etabs.length ? `<div class="pg-tw"><table class="pg-t"><thead><tr><th>Établissement</th><th>SIRET</th><th>État</th><th class="r">À encaisser</th><th class="r">Restant dû</th><th class="r">dont en retard</th><th>À faire</th></tr></thead><tbody>${lignes}</tbody></table></div>` : '<p>Aucun établissement pour le moment.</p>'));
  return fiPage(esc(I.rs), h);
}

/* ------------------------------------------------------------------ Vérification de la société (VerificationSociete) */
function pgSocVerif(d) {
  return fiPage('Vérification de la société', fiSec(`${hi('shield', 24)} Où en est votre société`, `<p>Votre société est validée depuis le ${fd(FICHE_SOC[d].valide)}.</p>`));
}

/* ------------------------------------------------------------------ Identité de la société (IdentiteSociete, formulaire-de-parametres) */
function pgSocId(d) {
  const I = identite(d), ei = I.forme === 'ei', ro = !gereLesParametres() || MIRV;
  const body = fiSec('Identité légale', fx.grid(2,
    fx.ph('SIREN', esc(sirenBrut(d))),
    fx.ph('Type d’activité', 'Commerce ou atelier', { help: 'Choisi à l’inscription, il ne change jamais.' }),
    fx.text('rs', 'Raison sociale', { val: I.rs, max: 200, dis: ro }),
    fx.sel('forme', 'Forme juridique', FORMES, { val: I.forme, c: 'idforme', dis: ro }),
    ei ? '' : fx.text('autre', 'Libellé exact de la forme', { val: I.autre, max: 100, dis: ro, help: 'Pour une variante (SELARL, SA coopérative...) ou une autre forme : le libellé imprimé sur vos documents.' }),
    ei ? '' : `<label class="fi-fld">${fLab('Capital social')}<span class="fi-in ${ro ? 'dis' : ''}"><input name="cap" inputmode="decimal" value="${esc(I.cap == null ? '' : I.cap)}"${ro ? ' disabled' : ''}><span class="sfx">€</span></span>${fHelp('Obligatoire pour toute société commerciale ; imprimé sur vos documents quand il est renseigné.')}</label>`,
    ei ? '' : fx.tg('capv', 'Capital variable', { on: I.capv, dis: ro }),
    fx.text('imm', 'Immatriculation', { val: I.imm, ph: 'RCS Lyon', max: 100, dis: ro, help: 'RCS suivi de la ville du greffe (ex. RCS Lyon), RM suivi du département pour un artisan (ex. RM 69), ou la mention de la dispense qui s’applique.' }),
    fx.text('tva', 'N° TVA intracommunautaire', { val: I.tva, max: 20, dis: ro })), { d: 'Imprimée dans le pied des devis, factures, tickets et avoirs de tous vos établissements.' })
    + fiSec(ei ? 'Adresse de l’entreprise' : 'Siège social', fx.grid(2, fx.text('adr', 'Adresse', { val: I.adr, max: 255, full: 1, dis: ro }), fx.text('comp', 'Complément d’adresse', { val: I.comp, max: 255, full: 1, dis: ro }), fx.text('cp', 'Code postal', { val: I.cp, max: 10, dis: ro }), fx.text('ville', 'Ville', { val: I.ville, max: 100, dis: ro })))
    + fiSec('Assurance professionnelle', fx.grid(2, fx.text('ass', 'Assureur ou garant', { val: I.ass, max: 200, dis: ro, help: 'Obligatoire dès qu’un autre champ de l’assurance est renseigné.' }), fx.text('ctr', 'N° de contrat', { val: I.ctr, max: 100, dis: ro }), fx.text('assAdr', 'Adresse de l’assureur ou du garant', { val: I.assAdr, max: 300, full: 1, dis: ro }), fx.text('couv', 'Couverture géographique', { val: I.couv, ph: 'France métropolitaine', max: 200, full: 1, dis: ro })),
      { d: 'Facultative. Renseignée, elle s’imprime dans le pied des devis, factures, tickets et avoirs de tous vos établissements. La loi impose cette mention, sur chaque devis et chaque facture, aux artisans dont l’activité exige une assurance professionnelle, notamment la garantie décennale des travaux du bâtiment.' });
  return fiPage('Identité de la société', `<form data-f="socid" class="fi-form pg-stack" novalidate>${body}${ro ? '' : `<div>${fiBtn('Enregistrer', '', {}, { submit: 1 })}</div>`}</form>`);
}
CH.idforme = ecrit('transition.ident', el => { const I = identite(qui().d); I.forme = el.value; render(); });
F.socid = ecrit('transition.ident', f => {
  const d = qui().d, I = identite(d), av = Object.assign({}, I);
  const cap = fval(f, 'cap'), capN = cap === '' ? null : Number(cap.replace(/\s/g, '').replace(',', '.'));
  if (cap !== '' && !(capN >= 0)) return fiRefuse('Le capital social doit être un nombre.');
  const ass = fval(f, 'ass'), autresAss = ['ctr', 'assAdr', 'couv'].some(k => fval(f, k));
  if (!ass && autresAss) return fiRefuse('L’assureur ou le garant est obligatoire dès qu’un autre champ de l’assurance est renseigné.');
  const comm = ['sarl', 'eurl', 'sas', 'sasu', 'sa', 'sca', 'se', 'snc', 'scs'].includes(fval(f, 'forme') || I.forme);
  if (comm && capN == null) return fiRefuse('Le capital social est obligatoire pour une société commerciale.');
  Object.assign(I, { rs: fval(f, 'rs'), forme: fval(f, 'forme') || I.forme, autre: fval(f, 'autre'), cap: capN, capv: !!f.get('capv'), imm: fval(f, 'imm'), tva: fval(f, 'tva').replace(/[\s.-]/g, '').toUpperCase(), adr: fval(f, 'adr'), comp: fval(f, 'comp'), cp: fval(f, 'cp'), ville: fval(f, 'ville'), ass, ctr: fval(f, 'ctr'), assAdr: fval(f, 'assAdr'), couv: fval(f, 'couv') });
  const ch = Object.keys(I).filter(k => String(I[k]) !== String(av[k]));
  if (ch.length) audit(d, 'Opérations', 'Identité de la société modifiée', { objet: 'Société', avant: Object.fromEntries(ch.map(k => [k, av[k]])), apres: Object.fromEntries(ch.map(k => [k, I[k]])) });
  render(); fiNotify('Identité de la société enregistrée');
});

/* ------------------------------------------------------------------ Paramètres fiscaux de la société (ParametresFiscauxSociete) */
const AIDE_DU_REGIME = 'Obligatoire avant toute vente, facture, avoir, encaissement ou devis numéroté : il dit comment PILIQI calcule votre TVA et à quel rythme vous la déclarez. Déclaration trimestrielle tant que votre chiffre d’affaires, majoré des acquisitions taxables, ne dépasse pas 1 000 000 € l’année précédente et 1 100 000 € l’année en cours ; mensuelle au-delà, ou sur option. Le régime simplifié n’existe plus depuis le 1er janvier 2027 (loi n° 2025-127, art. 38). Le régime donne aussi la cadence de l’e-reporting de tous vos établissements. En franchise, vos ventes sont à 0 % avec la mention « TVA non applicable, art. 293 B du CGI » ; le prix TTC de vos produits ne change pas.';
function pgSocFisc(d) {
  const F = fiscal(d), ro = !gereLesParametres() || MIRV;
  const body = fx.sel('reg', 'Régime de TVA', REGIMES, { val: F.reg, req: 1, dis: ro, help: AIDE_DU_REGIME })
    + fx.tg('debits', 'Option pour les débits', { on: F.debits, dis: ro, help: 'Ne concerne que les prestations de services normalement soumises à la TVA sur les encaissements. Activée, la mention « Option pour le paiement de la taxe d’après les débits » est imprimée sur vos factures et avoirs. Laissez désactivé si vous ne savez pas, ou si votre activité est principalement de la vente de marchandises.' })
    + fx.sel('fin', 'Mois de fin d’exercice', MOIS.map((m, i) => [i + 1, ucf(m)]), { val: F.fin, req: 1, dis: true, help: 'Verrouillé depuis la première vente de l’un de vos établissements.' })
    + fx.tg('au', 'La société est membre d’un assujetti unique (groupe TVA, art. 256 C du CGI)', { on: F.au, dis: ro, help: 'PILIQI ne gère pas encore les sociétés membres d’un assujetti unique (groupe TVA) : aucune vente, facture, avoir, encaissement ni devis numéroté réel n’est possible.' });
  return fiPage('Paramètres fiscaux de la société', `<form data-f="socfisc" class="fi-form" novalidate>${fiSec('', `<div class="fi-grid" style="--cols:1">${body}</div>`)}${ro ? '' : `<div class="pg-mt">${fiBtn('Enregistrer', '', {}, { submit: 1 })}</div>`}</form>`);
}
F.socfisc = ecrit('transition.fisc', f => {
  const d = qui().d, F = fiscal(d), av = Object.assign({}, F), reg = fval(f, 'reg');
  if (!REGIMES.some(x => x[0] === reg)) return fiRefuse('Choisissez le régime de TVA.');
  Object.assign(F, { reg, debits: !!f.get('debits'), au: !!f.get('au') });
  const ch = Object.keys(F).filter(k => F[k] !== av[k]);
  if (ch.length) {
    audit(d, 'Opérations', 'Paramètres fiscaux modifiés', { objet: 'Société', avant: Object.fromEntries(ch.map(k => [k, av[k]])), apres: Object.fromEntries(ch.map(k => [k, F[k]])) });
    etablissementsDeLaPortee(d).forEach(g => audit(d, 'Opérations', 'Réglage de conformité inscrit au journal des événements de l’établissement', { portee: g, orig: 'systeme', by: 'Le système' }));
  }
  render(); fiNotify('Paramètres fiscaux enregistrés');
});

/* ------------------------------------------------------------------ Les caisses (LesCaisses) */
const MODES_ABR = [['cb', 'CB', 'Carte bancaire'], ['esp', 'ESP', 'Espèces'], ['chq', 'CHQ', 'Chèque'], ['vir', 'VIR', 'Virement']];
function vendeursDuEtablissement(d, g) { return membres(d).filter(m => m.role === 'membre' && m.mg === g && m.st !== 'retire' && ['resp', 'vend'].includes(m.rm)).map(m => m.n); }
function relevesDuJour(d, g, jour) {
  const V = vendeursDuEtablissement(d, g), dow = new Date(jour + 'T12:00:00').getDay();
  if (!V.length || dow === 0 || jour > TODAY || jour < '2027-01-01') return [];
  if (jour === TODAY) return [];
  return V.map((n, i) => {
    const s = d + g + jour + n, nb = tirage(s + 'n', 6, 31), ttc = nb * tirage(s + 't', 2400, 9800), cb = Math.round(ttc * tirage(s + 'cb', 58, 78) / 100), esp = Math.round(ttc * tirage(s + 'e', 8, 20) / 100), chq = tirage(s + 'q', 0, 3) === 0 ? tirage(s + 'qm', 3000, 12000) : 0;
    const credit = tirage(s + 'c', 0, 4) === 0 ? tirage(s + 'cm', 1500, 5000) : 0, enc = Math.min(ttc - credit, cb + esp + chq), vir = Math.max(0, Math.min(ttc - credit - enc, tirage(s + 'v', 0, 1) ? tirage(s + 'vm', 0, 9000) : 0)), reste = ttc - credit - enc - vir;
    const auto = tirage(s + 'f', 0, 9) === 0, mode = auto ? 'Fermée automatiquement' : i === 0 && tirage(s + 'r', 0, 3) === 0 ? 'Fermée par ' + personne(DOS[d].dir).n : 'Fermée par le vendeur';
    return { n, deb: jour + 'T0' + (9 + (i % 2)) + ':0' + i, fin: auto ? addDays(jour, 1) + 'T03:00' : jour + 'T19:' + String(10 + i * 7).padStart(2, '0'), mode, nb, ttc, par: [['cb', cb], ['esp', esp], ['chq', chq], ['vir', vir]].filter(x => x[1] > 0), credit, reste };
  });
}
function encaisseHtml(par) {
  if (!par.length) return '—';
  return `<span class="pg-enc">${par.map(([k, c]) => { const m = MODES_ABR.find(x => x[0] === k); return `<abbr title="${m[2]}">${m[1]}</abbr><span>${enEuros(c)}</span>`; }).join('')}${par.length > 1 ? `<b>Total</b><b>${enEuros(par.reduce((s, x) => s + x[1], 0))}</b>` : ''}</span>`;
}
function pgSocCaisses(d) {
  S.caisJour = S.caisJour || {};
  const jour = S.caisJour[S.per] || '', etabs = etabsVus(d);
  let h = fiSec('', `<label class="pg-jour"><span>Relevés du</span><span class="fi-in"><input type="date" value="${esc(jour)}" max="${TODAY}" data-c="caisjour"></span></label><p class="pg-gris">Sans jour choisi, chaque établissement montre sa journée en cours, à l’heure de son territoire ; un jour choisi est celui de chaque établissement. Les heures sont à l’heure de Paris, sauf mention.</p>`);
  for (const [g, nom] of etabs) {
    const j = jour || TODAY, R = relevesDuJour(d, g, j), ouv = j === TODAY ? caissesOuvertes(d, g) : [];
    const t = R.length ? `<div class="pg-tw"><table class="pg-t"><thead><tr><th>Vendeur</th><th>Période</th><th>Fermeture</th><th class="r">Ventes</th><th class="r">TTC vendu</th><th class="r">Encaissé</th><th class="r">Crédit d’avoir</th><th class="r">Reste dû</th></tr></thead><tbody>${R.map(x => `<tr><td>${esc(x.n)}</td><td>${fd(x.deb)} ${x.deb.slice(11, 16)} → ${fd(x.fin)} ${x.fin.slice(11, 16)}</td><td>${esc(x.mode)}</td><td class="r">${x.nb}</td><td class="r">${enEuros(x.ttc)}</td><td class="r">${encaisseHtml(x.par)}</td><td class="r">${enEuros(x.credit)}</td><td class="r">${enEuros(x.reste)}</td></tr>`).join('')}</tbody></table></div>` : `<p>Aucun relevé de caisse fermé le ${fd(j)}.</p>`;
    h += fiSec(`${hi('store', 24)} ${esc(nom)} (${esc(g)}) — journée du ${fd(j)}`, `<p class="pg-mb">Caisses encore ouvertes : ${ouv.length ? esc(ouv.join(', ')) + '.' : 'aucune.'}</p>${t}`, { acts: `<button class="fi-lk" data-a="go" data-r="${esc(JSON.stringify({ v: 'm', g, t: 'releves' }))}">Ouvrir dans l’établissement</button>` });
  }
  return fiPage('Les caisses', h);
}
CH.caisjour = affichage(el => { S.caisJour = S.caisJour || {}; S.caisJour[S.per] = el.value && el.value <= TODAY ? el.value : ''; render(); });
