'use strict';
/* ===================================================================
   Les écrans du module 1, rebranchés sur la base (plan, 1.18 et « Module 1 »)

   Établissements de la société (liste, création en étapes, fiche), équipe d'un établissement, comptes, audit : chaque
   écran lit ses lignes par Lire et LP, dans la portée du compte connecté, et ne désigne une ligne que par son uuid.
   Un geste qui écrit PRÉPARE sa demande et la rend au distributeur (app-ui.js) : le serveur la traite, le refus
   s'affiche dans l'alerte du geste, la confirmation vient du catalogue. Les gestes qui ne changent que l'affichage
   (filtres, étapes d'un assistant, bulle « i », menu « ⋯ », dépliés) n'appellent jamais le serveur.
   Le dessin suit les images acceptées (en-cours/images-module-1) : le vocabulaire de app-m1.css.
   =================================================================== */

const ACTIVITES_M1 = Object.freeze([
  { cle: 'revente_articles', nom: 'Revente d’articles', detail: 'Stock, achats, inventaire', classe: 'revente', icone: 'cube' },
  { cle: 'objets_occasion', nom: 'Objets d’occasion', detail: 'Livre de police, rachats', classe: 'occasion', icone: 'archive' },
  { cle: 'restauration', nom: 'Restauration', detail: 'Sur place ou à emporter', classe: 'restauration', icone: 'cash' },
  { cle: 'hebergement', nom: 'Hébergement', detail: 'Nuitées, taxe de séjour', classe: 'hebergement', icone: 'office' },
  { cle: 'chantiers', nom: 'Chantiers', detail: 'Situations, retenue de garantie', classe: 'chantiers', icone: 'wrench' },
  { cle: 'location', nom: 'Location', detail: 'Contrats, dépôts de garantie', classe: 'location', icone: 'truck' },
]);
const TERRITOIRES_M1 = Object.freeze({
  metropole: 'Métropole', corse: 'Corse', guadeloupe: 'Guadeloupe', martinique: 'Martinique', reunion: 'La Réunion', guyane: 'Guyane',
  mayotte: 'Mayotte', saint_martin: 'Saint-Martin', saint_barthelemy: 'Saint-Barthélemy', saint_pierre_et_miquelon: 'Saint-Pierre-et-Miquelon',
});
const TERRITOIRES_DE_LA_TVA = Object.freeze(['metropole', 'corse', 'guadeloupe', 'martinique', 'reunion']);
/** Les nomenclatures d'activité du répertoire Sirene : la NAF rév. 2, puis la NAF 2025 (référence au 1er janvier 2027). */
const NOMENCLATURES_M1 = Object.freeze({ naf_rev2: 'NAF rév. 2', naf_2025: 'NAF 2025' });
/** Un code d'activité suivi de sa nomenclature, ou un tiret quand le répertoire n'en donne pas. */
const codeDActiviteM1 = (code, nomenclature) => (code ? `<span class="nombre-fixe">${esc(code)}</span> · ${NOMENCLATURES_M1[nomenclature]}` : '—');
Object.assign(ICONS, {
  'h-coche': '<path d="m4.5 12.75 6 6 9-13.5"/>',
  'h-hashtag': '<path d="M5.25 8.25h15m-16.5 7.5h15m-1.8-13.5-3.9 19.5m-2.1-19.5-3.9 19.5"/>',
  'h-pave': '<rect x="2.75" y="6.5" width="18.5" height="11" rx="2"/><path d="M6.5 10h.01M9.5 10h.01M12.5 10h.01M15.5 10h.01M18 10h.01M7.5 14h9"/>',
  'h-clock': '<path d="M12 6v6h4.5m4.5 0a9 9 0 1 1-18 0 9 9 0 0 1 18 0Z"/>',
  'h-sliders': '<path d="M10.5 6h9.75M10.5 6a1.5 1.5 0 1 1-3 0m3 0a1.5 1.5 0 1 0-3 0M3.75 6H7.5m3 12h9.75m-9.75 0a1.5 1.5 0 0 1-3 0m3 0a1.5 1.5 0 0 0-3 0m-3.75 0H7.5m9-6h3.75m-3.75 0a1.5 1.5 0 0 1-3 0m3 0a1.5 1.5 0 0 0-3 0m-9.75 0h9.75"/>',
  'h-link': '<path d="M13.19 8.688a4.5 4.5 0 0 1 1.242 7.244l-4.5 4.5a4.5 4.5 0 0 1-6.364-6.364l1.757-1.757m13.35-.622 1.757-1.757a4.5 4.5 0 0 0-6.364-6.364l-4.5 4.5a4.5 4.5 0 0 0 1.242 7.244"/>',
  'h-ellipsis': '<path d="M6.75 12a.75.75 0 1 1-1.5 0 .75.75 0 0 1 1.5 0ZM12.75 12a.75.75 0 1 1-1.5 0 .75.75 0 0 1 1.5 0ZM18.75 12a.75.75 0 1 1-1.5 0 .75.75 0 0 1 1.5 0Z"/>',
  'h-pin': '<path d="M15 10.5a3 3 0 1 1-6 0 3 3 0 0 1 6 0Z"/><path d="M19.5 10.5c0 7.142-7.5 11.25-7.5 11.25S4.5 17.642 4.5 10.5a7.5 7.5 0 1 1 15 0Z"/>',
  'h-padlock': '<path d="M16.5 10.5V6.75a4.5 4.5 0 1 0-9 0v3.75m-.75 11.25h10.5a2.25 2.25 0 0 0 2.25-2.25v-6.75a2.25 2.25 0 0 0-2.25-2.25H6.75a2.25 2.25 0 0 0-2.25 2.25v6.75a2.25 2.25 0 0 0 2.25 2.25Z"/>',
});

/* ------------------------------------------------------------------ petites pièces */
const siretEnClair = siret => String(siret).replace(/^(\d{3})(\d{3})(\d{3})(\d{5})$/, '$1 $2 $3 $4');
const sirenEnClair = siren => String(siren).replace(/^(\d{3})(\d{3})(\d{3})$/, '$1 $2 $3');
const pastille = (ton, texte, o = {}) => `<span class="pastille pastille--${ton}${o.grande ? '' : ' pastille--petite'}">${o.icone ? hi(o.icone, 14) : o.point === false ? '' : '<span class="pastille__point"></span>'}${texte}</span>`;
const bulleI = (texte, o = {}) => `<details class="bulle-i${o.gauche ? ' bulle-i--vers-la-gauche' : ''}"><summary class="bulle-i__bouton" aria-label="Explication : ${esc(o.libelle || '')}">i</summary><div class="bulle-i__texte" role="note">${(Array.isArray(texte) ? texte : [texte]).map(t => `<p>${t}</p>`).join('')}</div></details>`;
const alerteM1 = (ton, texte, o = {}) => `<div class="alerte alerte--${ton}" role="${ton === 'danger' ? 'alert' : 'note'}"${o.id ? ` id="${o.id}"` : ''}>${hi(ton === 'danger' ? 'warn' : ton === 'info' ? 'info' : 'warn', 20)}<div class="alerte__texte"><p>${texte}</p></div></div>`;
const zoneDAlerte = id => `<div class="alerte-zone" id="${id}" aria-live="polite"></div>`;
/** Montre le refus d'un geste dans la zone d'alerte de son carreau, à l'endroit du geste. */
function montrerLAlerte(idDeLaZone, texte) {
  const zone = document.getElementById(idDeLaZone);
  if (!zone) { fiRefuse(texte); return; }
  zone.innerHTML = alerteM1('danger', esc(texte));
  zone.scrollIntoView({ block: 'nearest' });
}
const pageM1 = contenu => `<div class="page-m1">${contenu}</div>`;
const enteteM1 = (titre, o = {}) => `<header class="entete-page"><div class="entete-page__titres">${o.ariane ? `<nav class="fil-ariane" aria-label="Fil d’Ariane">${o.ariane.map(([lib, r], i) => (i ? hi('chev', 14) : '') + (r ? `<a href="#" data-a="go" data-r="${esc(JSON.stringify(r))}">${esc(lib)}</a>` : `<span>${esc(lib)}</span>`)).join('')}</nav>` : ''}${o.titreHtml || (o.titreBulle ? `<div class="entete-page__titre"><h1 class="titre-nu">${esc(titre)}</h1>${bulleI(o.titreBulle, { libelle: titre })}</div>` : `<h1 class="entete-page__titre">${esc(titre)}</h1>`)}${o.sousTitre ? `<p class="entete-page__sous-titre">${o.sousTitre}</p>` : ''}${o.marques ? `<div class="entete-page__marques">${o.marques}</div>` : ''}</div>${o.actions ? `<div class="entete-page__actions">${o.actions}</div>` : ''}</header>`;
const boutonM1 = (libelle, o = {}) => `<button type="${o.submit ? 'submit' : 'button'}" class="bouton bouton--${o.ton || 'secondaire'}${o.petit ? ' bouton--petit' : ''}"${o.a ? ` data-a="${o.a}"` : ''}${o.data ? ' ' + dataAttrs(o.data) : ''}${o.form ? ` form="${o.form}"` : ''}${o.dis ? ' disabled' : ''}>${o.icone ? hi(o.icone, 18) : ''}${libelle}${o.apres ? hi(o.apres, 16) : ''}</button>`;

/* ------------------------------------------------------------------ lectures de la société */
/** Les établissements de la portée du compte connecté : leurs colonnes (Lire) et leurs chiffres (LP-01), l'établissement principal d'abord, puis dans l'ordre de leur code. */
function etablissementsDeLaPorteeM1() {
  const detail = new Map(Lire.ici('etablissements').map(e => [e.uuid, e]));
  return LP.adminEtablissementsEtMembres().etablissements.map(f => Object.assign({}, detail.get(f.uuid), f)).sort((a, b) => (b.est_etablissement_principal === true) - (a.est_etablissement_principal === true) || a.code.localeCompare(b.code));
}
const territoireDe = e => TERRITOIRES_M1[e.territoire] || e.territoire;
const lieuDe = e => esc(e.ville) + (e.code_commune ? ' · <span class="nombre-fixe">' + esc(e.code_commune) + '</span>' : '');
const nombreDeMembres = e => e.nombre_responsables + e.nombre_vendeurs + e.nombre_observateurs;
const activitesCochees = e => ACTIVITES_M1.filter(a => e[a.cle] === true);

const tuilesDActivites = (e, o = {}) => ACTIVITES_M1.map(a => {
  const cochee = o.cochees ? o.cochees.includes(a.cle) : e[a.cle] === true;
  const marques = (a.cle === 'objets_occasion' ? `<span class="marque-lien">${hi('link', 14)}Avec Revente d’articles</span>` : '') + (o.proposees && o.proposees.includes(a.cle) ? `<span class="marque-proposee">${hi('sparkles', 14)}Proposée</span>` : '');
  return `<label class="tuile-activite activite--${a.classe}"><input class="sr" type="checkbox" name="activites" value="${a.cle}"${cochee ? ' checked' : ''}${o.dis ? ' disabled' : ''}><span class="tuile-activite__icone">${hi(a.icone, 20)}</span><span class="tuile-activite__nom">${a.nom}</span><span class="tuile-activite__detail">${a.detail}</span><span class="tuile-activite__case" aria-hidden="true">${hi('check', 15)}</span>${marques ? `<span class="tuile-activite__marques">${marques}</span>` : ''}</label>`;
}).join('');

/* ------------------------------------------------------------------ la liste des établissements */
/** « Fermer l'établissement » et « Rouvrir l'établissement », chacun seulement quand la garde de son geste le permet. */
function entreesDeFermeture(e, gestes) {
  return (gestes.includes('etablissement.fermer') ? `<button type="button" class="menu-gestes__geste menu-gestes__geste--attention" role="menuitem" data-a="m1fermer" data-uuid="${e.uuid}">${hi('lock', 16)}Fermer l’établissement</button>` : '')
    + (gestes.includes('etablissement.rouvrir') ? `<button type="button" class="menu-gestes__geste" role="menuitem" data-a="m1rouvrir" data-uuid="${e.uuid}">${hi('uturn', 16)}Rouvrir l’établissement</button>` : '');
}
const menuDeGestesM1 = (nom, entrees) => (entrees ? `<details class="menu-gestes"><summary class="menu-gestes__bouton" aria-label="Autres gestes : ${esc(nom)}" aria-haspopup="menu">${hi('ellipsis', 18)}</summary><div class="menu-gestes__liste" role="menu">${entrees}</div></details>` : '');
function carteEtablissement(e) {
  const ouvert = e.statut === 'actif';
  const marques = pastille(ouvert ? 'ok' : 'attention', ouvert ? 'Ouvert' : e.motif_fermeture === 'cessation' ? 'Fermé définitivement' : 'Fermé temporairement') + pastille('info', territoireDe(e), { icone: 'pin' }) + (e.est_etablissement_principal === true ? pastille('accent', 'Établissement principal', { icone: 'check' }) : '');
  const entrees = entreesDeFermeture(e, Autorisations.gestesSurLEtablissement(e.uuid));
  const activites = activitesCochees(e).map(a => `<span class="activite activite--${a.classe}"><span class="activite__icone">${hi(a.icone, 14)}</span>${a.nom}</span>`).join('');
  return `<article class="carte-etab" aria-label="${esc(e.nom)}" data-uuid="${e.uuid}" data-statut="${ouvert ? 'ouvert' : 'ferme'}" data-territoire="${e.territoire}" data-s="${esc(pnorm([e.nom, e.code, e.siret, e.ville, e.code_commune].join(' ')))}">
    <div class="carte-etab__tete"><span class="code-etab" aria-label="Code ${esc(e.code)}">${esc(e.code)}</span><div class="carte-etab__titres"><h2 class="carte-etab__nom">${esc(e.nom)}</h2><p class="carte-etab__lieu">${hi('pin', 14)}${lieuDe(e)}</p><div class="carte-etab__marques">${marques}</div></div></div>
    <div class="carte-etab__donnees"><div class="donnee"><span class="donnee__libelle">SIRET</span><span class="donnee__valeur nombre-fixe">${siretEnClair(e.siret)}</span></div><div class="donnee"><span class="donnee__libelle">Code d’activité</span><span class="donnee__valeur"><span class="nombre-fixe">${esc(e.code_activite || '—')}</span>${e.code_activite ? `<small>${NOMENCLATURES_M1[e.nomenclature_activite]}</small>` : ''}</span></div></div>
    <div class="activites" aria-label="Activités">${activites || '<span class="activite__aucune">Aucune activité cochée</span>'}</div>
    <div class="carte-etab__pied"><div class="carte-etab__meta"><span>${hi('users', 14)}${nombreDeMembres(e)} membre${nombreDeMembres(e) > 1 ? 's' : ''} de l’équipe</span>${e.etablissement_verifie_le ? `<span class="carte-etab__meta-ok">${hi('check', 14)}Sirene vérifié</span>` : ''}</div>
    <div class="carte-etab__gestes">${boutonM1('Gérer', { petit: 1, a: 'go', data: { r: JSON.stringify({ v: 'soc', t: 'etabs', x: e.uuid }) }, apres: 'arrowr' })}${menuDeGestesM1(e.nom, entrees)}</div></div></article>`;
}
function pgEtabs() {
  const liste = etablissementsDeLaPorteeM1(), soc = Lire.parUuid('societes', qui().societe);
  const ouverts = liste.filter(e => e.statut === 'actif'), fermes = liste.length - ouverts.length;
  const territoires = [...new Set(liste.map(e => e.territoire))], sansTva = territoires.filter(t => !TERRITOIRES_DE_LA_TVA.includes(t)).length;
  const verifies = ouverts.filter(e => e.etablissement_verifie_le).length;
  const chiffre = (ton, icone, libelle, valeur, detail, extra = '') => `<div class="chiffre"><span class="chiffre__icone${ton ? ' chiffre__icone--' + ton : ''}">${hi(icone, 20)}</span><div class="chiffre__texte"><span class="chiffre__libelle">${libelle}</span><span class="chiffre__valeur">${valeur}</span><span class="chiffre__detail">${detail}</span>${extra}</div></div>`;
  const filtres = `<button type="button" class="filtre filtre--actif" aria-pressed="true" data-a="m1filtre" data-f="statut" data-v="">Tout <span class="filtre__nombre">${liste.length}</span></button><button type="button" class="filtre" aria-pressed="false" data-a="m1filtre" data-f="statut" data-v="ouvert"><span class="filtre__point filtre__point--ok"></span>Ouverts <span class="filtre__nombre">${ouverts.length}</span></button><button type="button" class="filtre" aria-pressed="false" data-a="m1filtre" data-f="statut" data-v="ferme"><span class="filtre__point filtre__point--attention"></span>Fermés <span class="filtre__nombre">${fermes}</span></button><span class="filtres__separateur" aria-hidden="true"></span>`
    + territoires.map(t => `<button type="button" class="filtre" aria-pressed="false" data-a="m1filtre" data-f="territoire" data-v="${t}">${TERRITOIRES_M1[t]} <span class="filtre__nombre">${liste.filter(e => e.territoire === t).length}</span></button>`).join('');
  const peutCreer = Autorisations.gestesDeLaSociete().includes('etablissement.creer');
  return pageM1(enteteM1('Établissements', { sousTitre: `${esc(nomDeLaSociete(soc))} · SIREN <span class="nombre-fixe">${sirenEnClair(soc.siren)}</span>`, actions: `<label class="champ-recherche">${hi('search', 18)}<input type="search" placeholder="Nom, code, SIRET, commune" aria-label="Rechercher un établissement" data-i="m1recherche"></label>${peutCreer ? boutonM1('Créer un établissement', { ton: 'principal', icone: 'plus', a: 'm1nouveau' }) : ''}` })
    + `<section class="chiffres" aria-label="Chiffres des établissements">${chiffre('ok', 'store', 'Ouverts', ouverts.length, `sur ${liste.length} établissement${liste.length > 1 ? 's' : ''}`)}${chiffre('attention', 'lock', 'Fermés', fermes, 'temporairement ou définitivement')}${chiffre('info', 'pin', 'Territoires', territoires.length, `dont ${sansTva} sans TVA`)}${chiffre('', 'check', 'Répertoire Sirene', `${verifies}<small>sur ${ouverts.length}</small>`, 'ouverts vérifiés', `<span class="jauge" aria-hidden="true"><span class="jauge__barre" style="width:${ouverts.length ? Math.round(100 * verifies / ouverts.length) : 0}%"></span></span>`)}</section>`
    + `<div class="barre-outils"><div class="filtres" role="group" aria-label="Filtrer les établissements">${filtres}</div></div>`
    + `<section class="grille-cartes" aria-label="Liste des établissements" id="liste-des-etablissements">${liste.map(carteEtablissement).join('')}</section>`
    + `<p class="aucun-resultat" id="aucun-resultat" hidden>Aucun établissement ne correspond.</p>`);
}
const filtreCourant = { statut: '', territoire: '', q: '' };
function appliquerLesFiltres() {
  const cartes = [...document.querySelectorAll('#liste-des-etablissements .carte-etab')];
  cartes.forEach(c => { c.hidden = !((!filtreCourant.statut || c.dataset.statut === filtreCourant.statut) && (!filtreCourant.territoire || c.dataset.territoire === filtreCourant.territoire) && (!filtreCourant.q || c.dataset.s.includes(filtreCourant.q))); });
  const vide = document.getElementById('aucun-resultat'); if (vide) vide.hidden = cartes.some(c => !c.hidden);
}
A.m1filtre = affichage((ds, el) => {
  const actuel = filtreCourant[ds.f] === ds.v && ds.v !== '';
  filtreCourant[ds.f] = actuel ? '' : ds.v;
  document.querySelectorAll(`.filtre[data-f="${ds.f}"]`).forEach(b => { const on = b.dataset.v === filtreCourant[ds.f]; b.classList.toggle('filtre--actif', on); b.setAttribute('aria-pressed', String(on)); });
  appliquerLesFiltres();
});
I.m1recherche = affichage(el => { filtreCourant.q = pnorm(el.value.trim()); appliquerLesFiltres(); });

/* ------------------------------------------------------------------ la fiche d'un établissement */
const pasOuverte = () => pageM1(`<div class="alerte alerte--danger" role="alert">${hi('warn', 20)}<div class="alerte__texte"><p>${esc(Messages.texte('page.introuvable', {}))}</p></div></div>`);
/** Les comptes de membre actifs d'un établissement et les cases que l'activité décochée leur retire (la même règle que le geste). */
function autorisationsQueRetireraLeDecochage(etab, decochees) {
  const reponse = new Map();
  if (decochees.length === 0) return [];
  const referentiel = Lire.ici('referentiel_autorisations_etablissement');
  const libelle = new Map(referentiel.map(l => [l.cle, l.libelle]));
  const concernees = cle => (decochees.includes('revente_articles') && referentiel.some(l => l.cle === cle && l.famille === 'articles')) || (decochees.includes('objets_occasion') && cle === 'livre_police.inscrire');
  const tousLesEtablissements = Lire.ici('etablissements');
  const unAutreLaCoche = activite => tousLesEtablissements.some(x => x.uuid !== etab.uuid && x[activite] === true);
  const affectations = Lire.ici('affectations').filter(a => a.etablissement === etab.uuid || (a.etablissement === null && decochees.some(act => !unAutreLaCoche(act))));
  const cases = Lire.ici('autorisations_affectations');
  affectations.forEach(a => {
    const cles = cases.filter(c => c.affectation === a.uuid && concernees(c.autorisation)).map(c => libelle.get(c.autorisation) || c.autorisation).sort();
    if (cles.length === 0) return;
    const compte = Lire.parUuid('users', a.user);
    if (compte === null) return;
    const deja = reponse.get(compte.uuid) || { compte, role: a.role, libelles: [] };
    deja.libelles.push(...cles);
    reponse.set(compte.uuid, deja);
  });
  return [...reponse.values()].sort((x, y) => x.compte.name.localeCompare(y.compte.name, 'fr'));
}
const ETIQUETTES_DE_ROLE = Object.freeze({ responsable: 'Responsable', vendeur: 'Vendeur', observateur: 'Observateur', administrateur: 'Administrateur', proprietaire: 'Propriétaire' });
const etiquetteDeRole = role => `<span class="etiquette-role etiquette-role--${role === 'administrateur' ? 'responsable' : role}">${ETIQUETTES_DE_ROLE[role] || role}</span>`;
const initialesDeCompte = nom => nom.split(/[\s.]+/).filter(Boolean).map(m => m[0].toUpperCase()).join('').slice(0, 2);

function pgEtabFiche(uuid) {
  const liste = etablissementsDeLaPorteeM1(), e = liste.find(x => x.uuid === uuid);
  if (!e) return pasOuverte();
  const ouvert = e.statut === 'actif', p = qui(), proprio = p.role === 'prop', gestes = Autorisations.gestesSurLEtablissement(e.uuid);
  const modifiable = gestes.includes('etablissement.modifier'), codeModifiable = gestes.includes('etablissement.modifier.code'), activitesModifiables = gestes.includes('etablissement.activites');
  const marques = pastille(ouvert ? 'ok' : 'attention', ouvert ? 'Ouvert' : e.motif_fermeture === 'cessation' ? 'Fermé définitivement' : 'Fermé temporairement') + pastille('info', territoireDe(e), { icone: 'pin' }) + (e.est_etablissement_principal === true ? pastille('accent', 'Établissement principal', { icone: 'check' }) : '');
  const menu = menuDeGestesM1(e.nom, entreesDeFermeture(e, gestes));
  const sirene = e.diffusion_partielle === true ? carteDuRepertoireEnDiffusionPartielleM1(e, gestes.includes('etablissement.modifier.adresse')) : `<section class="carte" aria-labelledby="titre-sirene"><div class="carte__tete"><div><div class="carte__titre">${hi('office', 20)}<h2 class="titre-nu" id="titre-sirene">Répertoire Sirene</h2>${bulleI('L’adresse, la commune et le code postal de l’établissement sont ceux du répertoire Sirene : ils ne se modifient pas ici. Un déménagement passe par un changement de SIRET.', { libelle: 'répertoire Sirene' })}</div><p class="carte__sous-titre">${hi('check', 14)}Vérifié le ${fd((e.etablissement_verifie_le || '').slice(0, 10))}</p></div><span class="marque-verrou">${hi('padlock', 14)}Lecture seule</span></div>
    <ul class="liste-donnees"><li><span>SIRET</span><b class="nombre-fixe">${siretEnClair(e.siret)}</b></li><li><span>Adresse</span><b>${esc(e.adresse || '—')}</b></li><li><span>Code postal et ville</span><b><span class="nombre-fixe">${esc(e.code_postal || '')}</span> ${esc(e.ville)}</b></li><li><span>Code de commune</span><b class="nombre-fixe">${esc(e.code_commune || '—')}</b></li><li><span>Territoire</span><b>${pastille('info', territoireDe(e), { icone: 'pin' })}</b></li><li><span>Code d’activité</span><b>${codeDActiviteM1(e.code_activite, e.nomenclature_activite)}</b></li></ul></section>`;
  const coordonnees = `<section class="carte" aria-labelledby="titre-etab"><div class="carte__titre">${hi('store', 20)}<h2 class="titre-nu" id="titre-etab">Établissement</h2></div>${zoneDAlerte('alerte-modifier')}
    <form data-f="m1modifier" id="f-m1modifier" novalidate><input type="hidden" name="uuid" value="${e.uuid}"><div class="champs">
    <div class="champ"><label class="champ__libelle" for="champ-nom">Nom</label><input class="champ__saisie" id="champ-nom" name="nom" value="${esc(e.nom)}"${modifiable ? '' : ' readonly'}></div>
    <div class="champ"><div class="champ__libelle"><label for="champ-code">Code</label>${bulleI('Court et unique dans la société. Il entre dans tous les numéros de l’établissement et ne change plus dès son premier document.', { gauche: true, libelle: 'code' })}</div><input class="champ__saisie champ__saisie--code nombre-fixe" id="champ-code" name="code" value="${esc(e.code)}" maxlength="10"${codeModifiable ? '' : ' readonly'}></div>
    <div class="champ champ--large"><span class="apercu-numero">Ses numéros <span class="apercu-numero__valeur nombre-fixe">FAC-<b>${esc(e.code)}</b>-2027-…</span><span class="apercu-numero__valeur nombre-fixe">TK-<b>${esc(e.code)}</b>-2027-…</span></span></div>
    <div class="champ champ--seul-sur-telephone"><label class="champ__libelle" for="champ-email">E-mail <span class="champ__facultatif">facultatif</span></label><input class="champ__saisie" id="champ-email" name="email" type="email" value="${esc(e.email || '')}"${modifiable ? '' : ' readonly'}></div>
    <div class="champ champ--seul-sur-telephone"><label class="champ__libelle" for="champ-tel">Téléphone</label><input class="champ__saisie nombre-fixe" id="champ-tel" name="telephone" type="tel" value="${esc(e.telephone || '')}"${modifiable ? '' : ' readonly'}></div></div>
    ${modifiable ? `<div class="carte__pied">${boutonM1('Enregistrer', { ton: 'principal', icone: 'check', submit: 1 })}</div>` : ''}</form></section>`;
  const activites = `<section class="carte" aria-labelledby="titre-activites"><div class="carte__tete"><div class="carte__titre"><h2 class="titre-nu" id="titre-activites">Activités de l’établissement</h2>${bulleI(['Chaque case ouvre ce que la loi demande en plus, et les écrans qui vont avec dans le menu de l’établissement.', 'Une case ne se décoche plus dès qu’un document de l’établissement en dépend.'], { libelle: 'activités' })}</div><span class="carte__compte" id="compte-activites">${activitesCochees(e).length} cochée${activitesCochees(e).length > 1 ? 's' : ''}</span></div>${zoneDAlerte('alerte-activites')}
    <form data-f="m1activites" id="f-m1activites" novalidate><input type="hidden" name="uuid" value="${e.uuid}"><div class="tuiles-activites" data-c="m1compteactivites">${tuilesDActivites(e, { dis: !activitesModifiables })}</div><div class="carte__pied">${activitesModifiables ? boutonM1('Enregistrer les activités', { icone: 'check', submit: 1 }) : ''}</div></form></section>`;
  const vente = proprio ? `<section class="carte" aria-labelledby="titre-vente"><div class="carte__titre">${hi('cash', 20)}<h2 class="titre-nu" id="titre-vente">Votre vente</h2></div><div class="tuile-interrupteur"><span class="tuile-interrupteur__icone">${hi('cash', 20)}</span><div class="tuile-interrupteur__textes"><div class="tuile-interrupteur__titre"><h3 class="titre-nu">Je vends moi-même ici</h3>${bulleI('Elle se coche et se décoche dans « Équipe de l’établissement », en redonnant votre mot de passe.', { gauche: true, libelle: 'Je vends moi-même ici' })}</div><p class="tuile-interrupteur__etat">${e.proprietaire_vend ? pastille('ok', 'Vous vendez ici') : pastille('neutre', 'Vous ne vendez pas ici')}</p></div>${boutonM1('Équipe', { petit: 1, icone: 'users', a: 'm1equipe', data: { uuid: e.uuid } })}</div></section>` : '';
  return pageM1(enteteM1(e.nom, { ariane: [['Établissements', { v: 'soc', t: 'etabs' }], [e.nom]], titreHtml: `<div class="entete-page__titre"><span class="code-etab" aria-label="Code ${esc(e.code)}">${esc(e.code)}</span><h1 class="titre-nu">${esc(e.nom)}</h1></div>`, marques, actions: menu })
    + `<div class="deux-colonnes">${sirene}${coordonnees}</div>${activites}${vente}`);
}
/**
 * La carte « Répertoire Sirene » d'un établissement en diffusion partielle : le répertoire n'en diffuse que la commune et
 * le code d'activité. Sa voie, son complément et son code postal se tapent, le code postal dans le territoire de sa
 * commune, par qui la garde « etablissement.modifier.adresse » laisse les modifier (Autorisations.gestesSurLEtablissement) ;
 * les autres les lisent. Sa commune et sa ville ne changent qu'avec son SIRET.
 */
function carteDuRepertoireEnDiffusionPartielleM1(e, modifiable) {
  const champ = (id, nom, libelle, valeur, o) => `<div class="champ${o.large ? ' champ--large' : ''}"><label class="champ__libelle" for="${id}">${libelle}${o.facultatif ? ' <span class="champ__facultatif">facultatif</span>' : ''}</label><input class="champ__saisie${o.fixe ? ' nombre-fixe' : ''}" id="${id}" name="${nom}" value="${esc(valeur || '')}" maxlength="${o.max}"${o.fixe ? ' inputmode="numeric"' : ''}></div>`;
  const adresse = modifiable
    ? `${zoneDAlerte('alerte-adresse')}<form data-f="m1adresse" id="f-m1adresse" novalidate><input type="hidden" name="uuid" value="${e.uuid}"><div class="champs">${champ('champ-voie', 'adresse', 'Voie', e.adresse, { large: true, facultatif: true, max: 255 })}${champ('champ-complement', 'complement_adresse', 'Complément', e.complement_adresse, { facultatif: true, max: 255 })}${champ('champ-code-postal', 'code_postal', 'Code postal', e.code_postal, { fixe: true, max: 5 })}</div><div class="carte__pied">${boutonM1('Enregistrer l’adresse', { ton: 'principal', icone: 'check', submit: 1 })}</div></form>`
    : `<ul class="liste-donnees"><li><span>Voie</span><b>${esc(e.adresse || '—')}</b></li><li><span>Complément</span><b>${esc(e.complement_adresse || '—')}</b></li><li><span>Code postal</span><b class="nombre-fixe">${esc(e.code_postal || '—')}</b></li></ul>`;
  const bulle = bulleI(['En diffusion partielle, le répertoire Sirene ne diffuse que la commune et le code d’activité de l’établissement : sa voie, son complément et son code postal se tapent, le code postal dans le territoire de sa commune.', 'Sa commune ne change qu’avec son SIRET : un déménagement dans une autre commune passe par un changement de SIRET.'], { libelle: 'diffusion partielle' });
  return `<section class="carte" aria-labelledby="titre-sirene"><div class="carte__tete"><div><div class="carte__titre">${hi('office', 20)}<h2 class="titre-nu" id="titre-sirene">Répertoire Sirene</h2>${bulle}</div><p class="carte__sous-titre">${hi('check', 14)}Vérifié le ${fd((e.etablissement_verifie_le || '').slice(0, 10))}</p></div>${modifiable ? pastille('info', 'Diffusion partielle') : `<span class="marque-verrou">${hi('padlock', 14)}Lecture seule</span>`}</div>
    <ul class="liste-donnees"><li><span>SIRET</span><b class="nombre-fixe">${siretEnClair(e.siret)}</b></li><li><span>Commune</span><b>${esc(e.ville)}</b></li><li><span>Code de commune</span><b class="nombre-fixe">${esc(e.code_commune || '—')}</b></li><li><span>Territoire</span><b>${pastille('info', territoireDe(e), { icone: 'pin' })}</b></li><li><span>Code d’activité</span><b>${codeDActiviteM1(e.code_activite, e.nomenclature_activite)}</b></li></ul>${adresse}</section>`;
}
/** Le compteur « N cochées » suit les cases : un geste d'affichage, jamais le serveur. */
CH.m1compteactivites = affichage(el => {
  const n = el.closest('form').querySelectorAll('input[name="activites"]:checked').length, c = document.getElementById('compte-activites');
  if (c) c.textContent = n + (n > 1 ? ' cochées' : ' cochée');
});
ecouter(document, 'change', aiguillage(e => { const t = e.target.closest('.tuiles-activites[data-c="m1compteactivites"]'); if (t && t.dataset.c === 'm1compteactivites' && e.target.name === 'activites') CH.m1compteactivites(t, e); }));
A.m1equipe = affichage(ds => go({ v: 'm', g: Lire.parUuid('etablissements', ds.uuid).code, t: 'equipe', x: ds.uuid }));

/* ------------------------------------------------------------------ les gestes de la fiche */
const saisieActivites = f => Object.fromEntries(ACTIVITES_M1.map(a => [a.cle, fall(f, 'activites').includes(a.cle)]));
F.m1modifier = ecrit('etablissement.modifier', f => {
  const e = Lire.parUuid('etablissements', fval(f, 'uuid'));
  if (e === null) throw new ErreurTechnique('fiche : établissement absent de la portée', { motif: 'ecran' });
  const donnees = { etablissement: e.uuid };
  [['nom', 'nom'], ['code', 'code'], ['email', 'email'], ['telephone', 'telephone']].forEach(([champ, nom]) => { if (fval(f, nom) !== (e[champ] || '')) donnees[champ] = fval(f, nom); });
  return { donnees, alerte: 'alerte-modifier' };
});
/** L'adresse tapée d'un établissement en diffusion partielle : seuls les champs changés partent au serveur. */
F.m1adresse = ecrit('etablissement.modifier', f => {
  const e = Lire.parUuid('etablissements', fval(f, 'uuid'));
  if (e === null) throw new ErreurTechnique('fiche : établissement absent de la portée', { motif: 'ecran' });
  const donnees = { etablissement: e.uuid };
  ['adresse', 'complement_adresse', 'code_postal'].forEach(champ => { if (fval(f, champ) !== (e[champ] || '')) donnees[champ] = fval(f, champ); });
  return { donnees, alerte: 'alerte-adresse' };
});
let activitesEnAttente = null;
F.m1activites = ecrit('etablissement.activites', f => {
  const e = Lire.parUuid('etablissements', fval(f, 'uuid'));
  if (e === null) throw new ErreurTechnique('fiche : établissement absent de la portée', { motif: 'ecran' });
  const voulues = saisieActivites(f), decochees = ACTIVITES_M1.filter(a => e[a.cle] === true && !voulues[a.cle]).map(a => a.cle);
  const retraits = autorisationsQueRetireraLeDecochage(e, decochees);
  if (retraits.length > 0) {
    activitesEnAttente = { etablissement: e.uuid, activites: voulues };
    ouvrirLaFenetreDeRetrait(e, decochees, retraits);
    return null;
  }
  return { donnees: { etablissement: e.uuid, activites: voulues }, alerte: 'alerte-activites' };
});
/* La fenêtre de confirmation du retrait d'une activité : les comptes et les autorisations qui seront retirées. */
function ouvrirLaFenetreDeRetrait(e, decochees, retraits) {
  const noms = decochees.map(c => ACTIVITES_M1.find(a => a.cle === c).nom);
  const comptes = retraits.map(r => `<li class="retrait__compte"><div class="retrait__tete"><span class="avatar avatar--${r.role || 'responsable'}" aria-hidden="true">${esc(initialesDeCompte(r.compte.name))}</span><div class="retrait__qui"><p class="retrait__nom">${esc(r.compte.name)}${etiquetteDeRole(r.role || r.compte.role_societe)}</p></div><span class="retrait__nombre">${r.libelles.length} autorisation${r.libelles.length > 1 ? 's' : ''}</span></div><ul class="retrait__autorisations" aria-label="Autorisations retirées à ${esc(r.compte.name)}">${r.libelles.map(l => `<li class="retrait__autorisation">${hi('check', 14)}${esc(l)}</li>`).join('')}</ul></li>`).join('');
  $('#modal').innerHTML = `<div class="voile voile--centre" data-a="m1fermerfenetre-fond"><section class="fenetre fenetre--retrait" role="alertdialog" aria-modal="true" aria-labelledby="titre-fenetre" aria-describedby="texte-fenetre"><div class="fenetre__tete"><span class="fenetre__icone fenetre__icone--attention">${hi('warn', 22)}</span><div class="fenetre__titres"><h2 class="fenetre__titre" id="titre-fenetre">${decochees.length > 1 ? 'Décocher ' : 'Décocher '}${noms.map(n => '« ' + esc(n) + ' »').join(' et ')}</h2><p class="fenetre__sous-titre">${esc(e.nom)}</p></div><button type="button" class="bouton-fermer" aria-label="Fermer" data-a="m1fermerfenetre">${hi('x', 18)}</button></div>
    <p class="fenetre__texte" id="texte-fenetre">Décocher cette activité retire les autorisations qui en dépendent. Elles sont retirées en même temps que l’enregistrement ; les autres autorisations de ces comptes ne changent pas.</p>
    <section class="retrait" aria-labelledby="titre-retrait"><h3 class="retrait__titre" id="titre-retrait">Autorisations qui seront retirées</h3><ul class="retrait__comptes">${comptes}</ul></section>
    <div class="alerte alerte--info" role="note">${hi('info', 20)}<div class="alerte__texte"><p>Cocher de nouveau l’activité ne les redonne pas : elles se cochent une à une, dans « Rôle et autorisations ».</p></div></div>
    ${zoneDAlerte('alerte-fenetre')}<div class="fenetre__pied">${boutonM1('Annuler', { a: 'm1fermerfenetre' })}${boutonM1('Décocher et retirer les autorisations', { ton: 'valider', icone: 'check', a: 'm1activitesok' })}</div></section></div>`;
}
A.m1fermerfenetre = affichage(() => { closeModal(); activitesEnAttente = null; });
A['m1fermerfenetre-fond'] = affichage((ds, el, e) => { if (e.target === el) A.m1fermerfenetre(); });
A.m1activitesok = ecrit('etablissement.activites', () => {
  const demande = activitesEnAttente;
  if (demande === null) return null;
  return { donnees: demande, alerte: 'alerte-fenetre', apres: () => { closeModal(); activitesEnAttente = null; } };
});

/* « Fermer » et « Rouvrir » : le mot de passe se redonne dans la fenêtre. */
const fenetreDeMotDePasse = (o) => {
  $('#modal').innerHTML = `<div class="voile voile--centre" data-a="m1fermerfenetre-fond"><section class="fenetre" role="dialog" aria-modal="true" aria-labelledby="titre-fenetre"><div class="fenetre__tete"><span class="fenetre__icone fenetre__icone--${o.ton}">${hi(o.icone, 22)}</span><div class="fenetre__titres"><h2 class="fenetre__titre" id="titre-fenetre">${o.titre}</h2><p class="fenetre__sous-titre">${esc(o.sousTitre)}</p></div><button type="button" class="bouton-fermer" aria-label="Fermer" data-a="m1fermerfenetre">${hi('x', 18)}</button></div>
    <form data-f="${o.formulaire}" id="f-${o.formulaire}" novalidate><input type="hidden" name="uuid" value="${o.uuid}">${o.champs || ''}
    <div class="champ"><label class="champ__libelle" for="champ-mdp">Votre mot de passe</label><input class="champ__saisie" id="champ-mdp" name="mdp" type="password" autocomplete="current-password" required></div>${zoneDAlerte('alerte-fenetre')}</form>
    <div class="fenetre__pied">${boutonM1('Annuler', { a: 'm1fermerfenetre' })}${boutonM1(o.bouton, { ton: o.ton === 'attention' ? 'principal' : 'principal', submit: 1, form: 'f-' + o.formulaire })}</div></section></div>`;
  const champ = document.getElementById('champ-mdp'); if (champ) champ.focus();
};
A.m1fermer = affichage(ds => { const e = Lire.parUuid('etablissements', ds.uuid); closePop(); fenetreDeMotDePasse({ uuid: e.uuid, titre: 'Fermer l’établissement', sousTitre: e.nom, ton: 'attention', icone: 'lock', formulaire: 'm1fermer', bouton: 'Fermer l’établissement', champs: `<fieldset class="choix-motif"><legend class="champ__libelle">Motif</legend><label class="choix-motif__option"><input type="radio" name="motif" value="temporaire" checked> <span><b>Fermeture temporaire</b><small>Il se rouvre quand vous le décidez.</small></span></label><label class="choix-motif__option"><input type="radio" name="motif" value="cessation"> <span><b>Cessation d’activité</b><small>L’établissement cesse son activité.</small></span></label></fieldset>` }); });
A.m1rouvrir = affichage(ds => { const e = Lire.parUuid('etablissements', ds.uuid); closePop(); fenetreDeMotDePasse({ uuid: e.uuid, titre: 'Rouvrir l’établissement', sousTitre: e.nom, ton: 'ok', icone: 'uturn', formulaire: 'm1rouvrir', bouton: 'Rouvrir l’établissement' }); });
F.m1fermer = ecrit('etablissement.fermer', f => ({ donnees: { etablissement: fval(f, 'uuid'), motif: fval(f, 'motif'), mot_de_passe: fval(f, 'mdp') }, alerte: 'alerte-fenetre', apres: () => closeModal() }));
F.m1rouvrir = ecrit('etablissement.rouvrir', f => ({ donnees: { etablissement: fval(f, 'uuid'), mot_de_passe: fval(f, 'mdp') }, alerte: 'alerte-fenetre', apres: () => closeModal() }));

/* ------------------------------------------------------------------ la création en quatre étapes */
const ETAPES_M1 = Object.freeze([['Répertoire Sirene', 'Choisir l’établissement'], ['Activités', 'Ce qu’il fait'], ['Votre vente', 'Je vends moi-même ici'], ['Récapitulatif', 'Vérifier et créer']]);
const SAISIE_VIDE_M1 = Object.freeze({ nic: '', adr: '', cpl: '', cp: '' });
const assistantNeuf = () => ({ etape: 1, choix: '', nic: '', manuel: false, saisie: { ...SAISIE_VIDE_M1 }, nom: '', code: '', email: '', activites: null, vend: false, refus: '' });
let ASSISTANT = assistantNeuf();
const PREFIXES_DE_CODE_POSTAL = Object.freeze([['97150', 'saint_martin'], ['97133', 'saint_barthelemy'], ['975', 'saint_pierre_et_miquelon'], ['971', 'guadeloupe'], ['972', 'martinique'], ['973', 'guyane'], ['974', 'reunion'], ['976', 'mayotte']]);
const PREFIXES_DE_COMMUNE = Object.freeze([['97801', 'saint_martin'], ['97701', 'saint_barthelemy'], ['975', 'saint_pierre_et_miquelon'], ['971', 'guadeloupe'], ['972', 'martinique'], ['973', 'guyane'], ['974', 'reunion'], ['976', 'mayotte']]);
/** Le territoire d'un code de l'outre-mer (97 ou 98), comparé à ses préfixes ; null hors des territoires de PILIQI. */
const territoireDOutreMerM1 = (code, prefixes) => { const p = prefixes.find(([prefixe]) => code.startsWith(prefixe)); return p ? p[1] : null; };
/**
 * Le territoire d'une entrée du répertoire Sirene, pour l'afficher avant la création, lu comme le serveur le relira :
 * au code de commune entier, à défaut au code postal entier, jamais à ses trois premiers chiffres seuls. null hors des
 * territoires de PILIQI (Monaco, Nouvelle-Calédonie, Polynésie, Wallis-et-Futuna) ou sans code lisible : jamais la
 * métropole par défaut. Le serveur relit le territoire à la création, et refuse un lieu hors de PILIQI.
 */
function territoireDeLEntreeM1(e) {
  const commune = String(e.commune || '').toUpperCase(), cp = String(e.cp || '');
  if (commune) {
    if (/^2[AB][0-9]{3}$/.test(commune)) return 'corse';
    if (!/^[0-9]{5}$/.test(commune)) return null;
    return /^9[78]/.test(commune) ? territoireDOutreMerM1(commune, PREFIXES_DE_COMMUNE) : 'metropole';
  }
  if (!/^[0-9]{5}$/.test(cp) || cp.startsWith('00')) return null;
  if (/^9[78]/.test(cp)) return territoireDOutreMerM1(cp, PREFIXES_DE_CODE_POSTAL);
  return cp.startsWith('20') ? 'corse' : 'metropole';
}
/** Le nom du territoire d'une entrée ; celui d'un NIC saisi se lit au répertoire à la création. */
const libelleDuTerritoireM1 = e => (e.saisie ? 'Lu au répertoire Sirene à la création' : TERRITOIRES_M1[territoireDeLEntreeM1(e)] || 'Hors des territoires de PILIQI');
const proposerLeNom = e => (e.ens ? e.ens.toLowerCase().replace(/(^|[\s-])\S/g, c => c.toUpperCase()) : '');
const sansAccentsM1 = s => s.normalize('NFD').replace(/[̀-ͯ]/g, '');
/**
 * L'adresse d'une entrée sur une ligne. Celle d'un NIC saisi est la voie, le complément et le code postal tapés,
 * facultatifs : sa commune se lit au répertoire à la création.
 */
const adresseDeLEntree = e => (e.saisie ? [e.adr, e.cp, 'commune lue au répertoire Sirene à la création'] : [e.adr, [e.cp, e.ville].filter(Boolean).join(' ')]).filter(Boolean).join(', ');
function activitesProposees(ape) {
  const a = String(ape || '');
  if (a.startsWith('55')) return ['hebergement'];
  if (a.startsWith('56')) return ['restauration'];
  if (/^4[123]/.test(a)) return ['chantiers'];
  if (a.startsWith('77')) return ['location'];
  if (a.startsWith('47')) return ['revente_articles'];
  return [];
}
/**
 * Les établissements du répertoire Sirene que l'assistant propose : les établissements actifs du SIREN de la société
 * de la session (Services.insee.etablissements(), sans argument : la façade lit elle-même la société de la session, et
 * ne rend rien à qui ne crée pas d'établissement), diffusés (un établissement en diffusion partielle se crée par son NIC
 * saisi à la main), qui ne sont pas encore dans la société.
 */
function repertoireDeLaSociete() {
  const pris = new Set(etablissementsDeLaPorteeM1().map(x => x.siret));
  return Services.insee.etablissements().filter(x => !x.diffusion_partielle && !pris.has(x.siret)).map(x => ({
    nic: x.siret.slice(9), ens: x.enseigne || '', adr: [x.adresse, x.complement_adresse].filter(Boolean).join(', '), cp: x.code_postal || '', ville: x.ville || '',
    commune: x.code_commune || '', ape: x.code_activite || '', nomenclature: x.nomenclature_activite, saisie: false,
  }));
}
/** Le nom, le code et l'e-mail de l'établissement à créer, avec l'aperçu de ses numéros. */
const carteNomEtCodeM1 = A_ => `<section class="carte" aria-labelledby="titre-nom"><div class="carte__titre">${hi('store', 20)}<h2 class="titre-nu" id="titre-nom">Nom et code</h2></div><div class="champs"><div class="champ"><label class="champ__libelle" for="champ-nom">Nom</label><input class="champ__saisie" id="champ-nom" name="nom" value="${esc(A_.nom)}" data-i="m1nomcode"></div><div class="champ"><div class="champ__libelle"><label for="champ-code">Code</label>${bulleI('Court et unique dans la société. Il entre dans tous les numéros de l’établissement et ne change plus dès son premier document.', { gauche: true, libelle: 'code' })}</div><input class="champ__saisie champ__saisie--code nombre-fixe" id="champ-code" name="code" value="${esc(A_.code)}" maxlength="10" data-i="m1nomcode"></div><div class="champ champ--large"><span class="apercu-numero">Ses numéros <span class="apercu-numero__valeur nombre-fixe">FAC-<b id="apercu-code-fac">${esc(A_.code || '…')}</b>-2027-000001</span><span class="apercu-numero__valeur nombre-fixe">TK-<b id="apercu-code-tk">${esc(A_.code || '…')}</b>-2027-000001</span></span></div><div class="champ champ--large"><label class="champ__libelle" for="champ-email">E-mail <span class="champ__facultatif">facultatif</span></label><input class="champ__saisie" id="champ-email" name="email" type="email" value="${esc(A_.email)}" data-i="m1nomcode"></div></div></section>`;
/** L'établissement choisi : une entrée du répertoire, ou celui dont on saisit le NIC (« Saisir un NIC »), que le serveur lit au répertoire à la création. */
function entreeChoisie() {
  if (ASSISTANT.manuel) { const s = ASSISTANT.saisie; return { nic: s.nic, ens: '', adr: [s.adr, s.cpl].filter(Boolean).join(', '), cp: s.cp, ville: '', commune: '', ape: '', nomenclature: null, saisie: true }; }
  return repertoireDeLaSociete().find(x => x.nic === ASSISTANT.nic) || null;
}
/**
 * Les champs d'un établissement absent de la liste : son NIC, lu au répertoire Sirene à la création, et la voie, le
 * complément et le code postal de son adresse, que le répertoire ne diffuse pas pour un établissement en diffusion
 * partielle (sa commune, il la donne ; le code postal se tape dans son territoire).
 */
const carteDeLaSaisieM1 = s => `<section class="carte" aria-labelledby="titre-saisie"><div class="carte__titre">${hi('pave', 20)}<h2 class="titre-nu" id="titre-saisie">Établissement absent de la liste</h2>${bulleI(['Son SIRET est votre SIREN suivi de son NIC à cinq chiffres. Il est lu au répertoire Sirene de l’INSEE à la création : un SIRET inconnu ou fermé au répertoire est refusé.', 'En diffusion partielle, le répertoire ne donne que sa commune : tapez sa voie, son complément et son code postal, le code postal dans le territoire de sa commune. Sinon, laissez-les vides : PILIQI prend l’adresse du répertoire.'], { libelle: 'établissement absent de la liste' })}</div><div class="champs"><div class="champ"><label class="champ__libelle" for="champ-nic">NIC</label><input class="champ__saisie nombre-fixe" id="champ-nic" name="nic_saisi" value="${esc(s.nic)}" inputmode="numeric" maxlength="5" data-i="m1saisie"></div><div class="champ champ--large"><label class="champ__libelle" for="champ-adr">Voie <span class="champ__facultatif">en diffusion partielle seulement</span></label><input class="champ__saisie" id="champ-adr" name="adr_saisie" value="${esc(s.adr)}" maxlength="255" data-i="m1saisie"></div><div class="champ"><label class="champ__libelle" for="champ-cpl">Complément <span class="champ__facultatif">en diffusion partielle seulement</span></label><input class="champ__saisie" id="champ-cpl" name="cpl_saisi" value="${esc(s.cpl)}" maxlength="255" data-i="m1saisie"></div><div class="champ"><label class="champ__libelle" for="champ-cp">Code postal <span class="champ__facultatif">en diffusion partielle seulement</span></label><input class="champ__saisie nombre-fixe" id="champ-cp" name="cp_saisi" value="${esc(s.cp)}" inputmode="numeric" maxlength="5" data-i="m1saisie"></div></div></section>`;
const siretDeLEntree = nic => String(Lire.parUuid('societes', qui().societe).siren) + nic;

function pgEtabNew() {
  if (!Autorisations.gestesDeLaSociete().includes('etablissement.creer')) return pasOuverte();
  const A_ = ASSISTANT, e = entreeChoisie(), existants = etablissementsDeLaPorteeM1();
  const pris = new Set(existants.map(x => x.siret));
  const rond = (i) => i + 1 < A_.etape ? hi('check', 14) : String(i + 1);
  const faite = i => i + 1 < A_.etape;
  const resume = [
    () => (A_.nom || proposerLeNom(e || {})) + ' · ' + A_.code,
    () => (A_.activites || []).length ? A_.activites.map(c => ACTIVITES_M1.find(a => a.cle === c).nom).join(', ') : 'Aucune activité',
    () => (A_.vend ? 'Vous vendez ici' : 'Vous ne vendez pas ici'),
    () => 'Vérifier et créer',
  ];
  const etapes = `<ol class="etapes" aria-label="Étapes de la création">${ETAPES_M1.map(([nom, detail], i) => `<li class="etape${faite(i) ? ' etape--faite' : i + 1 === A_.etape ? ' etape--en-cours' : ''}"${i + 1 === A_.etape ? ' aria-current="step"' : faite(i) ? ' aria-label="Étape faite"' : ''}><span class="etape__rond">${rond(i)}</span><span class="etape__textes"><span class="etape__nom">${nom}</span><span class="etape__detail${faite(i) ? ' etape__detail--accent' : ''}">${esc(faite(i) ? resume[i]() : detail)}</span></span></li>`).join('')}</ol>`;
  const court = `<div class="etapes-court" aria-hidden="true"><p class="etapes-court__ligne"><span><span class="etapes-court__etape">Étape ${A_.etape} sur 4</span><span class="etapes-court__nom">${ETAPES_M1[A_.etape - 1][0]}</span></span>${A_.etape < 4 ? `<span class="etapes-court__suite">Ensuite : ${ETAPES_M1[A_.etape][0]}</span>` : ''}</p><span class="etapes-court__barre">${[1, 2, 3, 4].map(i => `<span class="etapes-court__trait${i < A_.etape ? ' etapes-court__trait--fait' : ''}"></span>`).join('')}</span></div>`;
  let corps = '';
  if (A_.etape === 1) {
    const rep = repertoireDeLaSociete(), soc = Lire.parUuid('societes', qui().societe);
    const tuiles = rep.map(x => `<label class="tuile-sirene${A_.nic === x.nic ? ' tuile-sirene--choisie' : ''}"><input class="sr" type="radio" name="sirene" value="${x.nic}" data-c="m1sirene"${A_.nic === x.nic ? ' checked' : ''}><span class="tuile-sirene__radio" aria-hidden="true"></span><span class="tuile-sirene__nom">${esc(proposerLeNom(x) || 'Sans enseigne')}</span><span class="tuile-sirene__adresse">${esc(adresseDeLEntree(x))}</span><span class="tuile-sirene__donnees"><span>SIRET <b class="nombre-fixe">${siretEnClair(siretDeLEntree(x.nic))}</b></span><span>Code d’activité <b class="nombre-fixe">${esc(x.ape || '—')}</b></span></span></label>`).join('') + `<label class="tuile-sirene tuile-sirene--saisie${A_.manuel ? ' tuile-sirene--choisie' : ''}"><input class="sr" type="radio" name="sirene" value="saisie" data-c="m1sirene"${A_.manuel ? ' checked' : ''}><span class="tuile-sirene__icone" aria-hidden="true">${hi('pave', 20)}</span><span class="tuile-sirene__nom">Saisir un NIC</span><span class="tuile-sirene__adresse">Un établissement absent de la liste</span></label>`;
    const choisi = e && e.saisie ? `<div class="deux-colonnes">${carteDeLaSaisieM1(A_.saisie)}${carteNomEtCodeM1(A_)}</div>` : e ? (() => { const terr = territoireDeLEntreeM1(e); return `<div class="deux-colonnes"><section class="carte carte-territoire" aria-labelledby="titre-territoire"><div class="carte-territoire__tete"><span class="carte-territoire__icone">${hi('pin', 20)}</span><div><div class="carte-territoire__libelle"><h2 class="titre-nu" id="titre-territoire">Territoire</h2>${bulleI(['Lu au <b>code de commune</b> du répertoire Sirene, comparé en entier, à défaut au code postal entier, jamais à ses trois premiers chiffres.', 'Le premier contrôle concluant le fixe : il ne change plus. Il donne la taxe, les taux et le calendrier de l’établissement.'], { libelle: 'territoire' })}</div><p class="carte-territoire__nom">${esc(libelleDuTerritoireM1(e))}</p></div></div>${terr === null ? alerteM1('attention', esc(Messages.texte('refus.etablissements.territoire_hors_de_piliqi', {}))) : TERRITOIRES_DE_LA_TVA.includes(terr) ? '' : alerteM1('attention', terr === 'guyane' || terr === 'mayotte' ? esc(Messages.texte('avertissement.etablissements.octroi_de_mer_non_calcule', {})) : 'La TVA n’existe pas dans ce territoire.')}<ul class="liste-donnees"><li><span>Commune</span><b>${esc(e.ville || '—')}</b></li><li><span>Code de commune</span><b class="nombre-fixe">${esc(e.commune || '—')}</b></li><li><span>Code d’activité</span><b>${codeDActiviteM1(e.ape, e.nomenclature)}</b></li></ul></section>
      ${carteNomEtCodeM1(A_)}</div>`; })() : '';
    corps = `<section class="carte" aria-labelledby="titre-sirene"><div class="carte__tete"><div><div class="carte__titre">${hi('office', 20)}<h2 class="titre-nu" id="titre-sirene">Répertoire Sirene</h2>${bulleI(['Les établissements <b>actifs</b> de votre SIREN, lus au répertoire Sirene de l’INSEE. Un établissement fermé ou inconnu au répertoire est refusé.', 'Choisir un établissement reprend son NIC, son nom et son adresse, et propose un code et des activités.'], { libelle: 'répertoire Sirene' })}</div><p class="carte__sous-titre">SIREN <span class="nombre-fixe">${sirenEnClair(soc.siren)}</span> · lu aujourd’hui à ${clock()}</p></div><span class="carte__compte">${rep.length} disponible${rep.length > 1 ? 's' : ''}</span></div>${zoneDAlerte('alerte-assistant')}<div class="tuiles-sirene" role="radiogroup" aria-label="Établissement du répertoire Sirene">${tuiles}</div><div class="deja-crees"><span class="deja-crees__titre">${hi('check', 14)}Déjà dans PILIQI</span>${existants.map(x => `<span class="deja-crees__code"><b>${esc(x.code)}</b>${esc(x.ville)}</span>`).join('')}</div></section>${choisi}`;
  } else if (A_.etape === 2) {
    const cochees = A_.activites === null ? activitesProposees(e && e.ape) : A_.activites;
    corps = `<section class="rappel-choix" aria-label="Établissement choisi"><span class="code-etab" aria-label="Code ${esc(A_.code)}">${esc(A_.code)}</span><div class="rappel-choix__textes"><p class="rappel-choix__nom">${esc(A_.nom)}</p><p class="rappel-choix__ligne">${esc(adresseDeLEntree(e))} · SIRET <span class="nombre-fixe">${siretEnClair(siretDeLEntree(e.nic))}</span></p></div><div class="rappel-choix__marques">${pastille('info', libelleDuTerritoireM1(e), { icone: 'pin' })}${e.ape ? `<span class="pastille pastille--contour pastille--petite nombre-fixe">${esc(e.ape)}</span>` : ''}${boutonM1('Modifier', { ton: 'discret', petit: 1, icone: 'pencil', a: 'm1etape', data: { vers: 1 } })}</div></section>
      <section class="carte" aria-labelledby="titre-activites"><div class="carte__tete"><div><div class="carte__titre"><h2 class="titre-nu" id="titre-activites">Activités de l’établissement</h2>${bulleI(['Chaque case ouvre ce que la loi demande en plus, et les écrans qui vont avec dans le menu de l’établissement.', 'Une case ne se décoche plus dès qu’un document de l’établissement en dépend.'], { libelle: 'activités' })}</div><p class="carte__sous-titre">${e.ape ? `${hi('sparkles', 14)}Proposées d’après le code d’activité <span class="nombre-fixe">${esc(e.ape)}</span>` : 'Cochez ce que fait l’établissement'}</p></div><span class="carte__compte" id="compte-activites">${cochees.length} cochée${cochees.length > 1 ? 's' : ''}</span></div>${zoneDAlerte('alerte-assistant')}<div class="tuiles-activites" data-c="m1compteactivites">${tuilesDActivites({}, { cochees, proposees: activitesProposees(e.ape) })}</div><div class="inclus"><div class="inclus__titre"><h3 class="titre-nu">Dans tout établissement</h3>${bulleI('Sans case : services, articles fabriqués ou préparés par l’entreprise (sans stock), devis, acomptes, factures, avoirs, paiements, relances, caisse sécurisée et clôtures, charges, équipe, facture électronique et e-reporting.', { libelle: 'inclus dans tout établissement' })}</div>${['Services', 'Articles fabriqués', 'Devis et factures', 'Caisse et clôtures', 'Charges', 'Facture électronique'].map(x => `<span class="inclus__element">${hi('check', 14)}${x}</span>`).join('')}</div></section>`;
  } else if (A_.etape === 3) {
    corps = `<section class="carte" aria-labelledby="titre-vente"><div class="carte__titre">${hi('cash', 20)}<h2 class="titre-nu" id="titre-vente">Votre vente</h2></div>${zoneDAlerte('alerte-assistant')}<label class="tuile-interrupteur tuile-interrupteur--case"><span class="tuile-interrupteur__icone">${hi('cash', 20)}</span><div class="tuile-interrupteur__textes"><div class="tuile-interrupteur__titre"><h3 class="titre-nu">Je vends moi-même ici</h3>${bulleI('Cochée, elle ouvre votre caisse et vos ventes dans cet établissement ; elle se redemande votre mot de passe. Vous pourrez la cocher ou la décocher plus tard dans « Équipe de l’établissement ».', { gauche: true, libelle: 'Je vends moi-même ici' })}</div></div><input class="interrupteur" type="checkbox" name="vend" data-c="m1vend"${A_.vend ? ' checked' : ''}></label><div class="champ champ--large" id="bloc-mdp"${A_.vend ? '' : ' hidden'}><label class="champ__libelle" for="champ-mdp">Votre mot de passe</label><input class="champ__saisie" id="champ-mdp" name="mdp" type="password" autocomplete="current-password"></div></section>`;
  } else {
    const terr = territoireDeLEntreeM1(e), cochees = A_.activites || [];
    corps = `<section class="carte" aria-labelledby="titre-recap"><div class="carte__titre">${hi('check', 20)}<h2 class="titre-nu" id="titre-recap">Récapitulatif</h2></div>${zoneDAlerte('alerte-assistant')}<ul class="liste-donnees"><li><span>Nom</span><b>${esc(A_.nom)}</b></li><li><span>Code</span><b class="nombre-fixe">${esc(A_.code)}</b></li><li><span>SIRET</span><b class="nombre-fixe">${siretEnClair(siretDeLEntree(e.nic))}</b></li><li><span>Adresse</span><b>${esc(adresseDeLEntree(e))}</b></li><li><span>Territoire</span><b>${pastille('info', libelleDuTerritoireM1(e), { icone: 'pin' })}</b></li><li><span>Activités</span><b>${cochees.length ? cochees.map(c => ACTIVITES_M1.find(a => a.cle === c).nom).join(', ') : 'Aucune'}</b></li><li><span>Je vends moi-même ici</span><b>${A_.vend ? 'Oui' : 'Non'}</b></li></ul>${terr === 'guyane' || terr === 'mayotte' ? alerteM1('attention', esc(Messages.texte('avertissement.etablissements.octroi_de_mer_non_calcule', {}))) : ''}</section>`;
  }
  const retour = A_.etape > 1 ? boutonM1('Retour', { icone: 'arrowr', a: 'm1etape', data: { vers: A_.etape - 1 } }) : boutonM1('Annuler', { a: 'go', data: { r: JSON.stringify({ v: 'soc', t: 'etabs' }) } });
  const suite = A_.etape < 4 ? boutonM1('Continuer', { ton: 'principal', apres: 'arrowr', a: 'm1etape', data: { vers: A_.etape + 1 } }) : boutonM1('Créer l’établissement', { ton: 'principal', icone: 'check', a: 'm1creer' });
  return pageM1(enteteM1('Créer un établissement', { ariane: [['Établissements', { v: 'soc', t: 'etabs' }], ['Créer']] }) + etapes + court + `<form data-f="m1assistant" id="f-m1assistant" novalidate onsubmit="return false">${corps}</form><footer class="pied-assistant"><span class="pied-assistant__etape">Étape ${A_.etape} sur 4</span><div class="pied-assistant__boutons">${retour}${suite}</div></footer>`);
}
/* Chaque geste de l'assistant ne change que l'affichage : les saisies restent dans la page jusqu'à « Créer ». */
function lireLAssistant() {
  const f = document.getElementById('f-m1assistant'); if (!f) return;
  const d = new FormData(f);
  if (ASSISTANT.etape === 1 && d.has('nom')) { ASSISTANT.nom = fval(d, 'nom'); ASSISTANT.code = fval(d, 'code'); ASSISTANT.email = fval(d, 'email'); }
  if (ASSISTANT.etape === 1 && ASSISTANT.manuel && d.has('nic_saisi')) ASSISTANT.saisie = { nic: fval(d, 'nic_saisi'), adr: fval(d, 'adr_saisie'), cpl: fval(d, 'cpl_saisi'), cp: fval(d, 'cp_saisi') };
  if (ASSISTANT.etape === 2) ASSISTANT.activites = fall(d, 'activites');
  if (ASSISTANT.etape === 3) { ASSISTANT.vend = d.has('vend'); ASSISTANT.mdp = fval(d, 'mdp'); }
}
A.m1nouveau = affichage(() => { ASSISTANT = assistantNeuf(); go({ v: 'soc', t: 'etabs', x: 'new' }); });
CH.m1sirene = affichage(el => {
  lireLAssistant();
  if (el.value === 'saisie') {
    Object.assign(ASSISTANT, { manuel: true, nic: '', saisie: { ...SAISIE_VIDE_M1 }, nom: '', code: '', email: '', activites: null });
    render();
    return;
  }
  ASSISTANT.manuel = false;
  const x = repertoireDeLaSociete().find(y => y.nic === el.value);
  ASSISTANT.nic = x.nic;
  ASSISTANT.nom = proposerLeNom(x) || 'Établissement ' + x.ville;
  ASSISTANT.code = sansAccentsM1(ASSISTANT.nom).replace(/^Etablissement\s+/i, '').replace(/[^A-Za-z0-9]/g, '').toUpperCase().slice(0, 3) || 'ETB';
  ASSISTANT.email = '';
  ASSISTANT.activites = null;
  render();
});
I.m1saisie = affichage(() => { lireLAssistant(); });
I.m1nomcode = affichage(el => { lireLAssistant(); const c = document.getElementById('apercu-code-fac'), t = document.getElementById('apercu-code-tk'); if (c) c.textContent = ASSISTANT.code || '…'; if (t) t.textContent = ASSISTANT.code || '…'; });
CH.m1vend = affichage(el => { const b = document.getElementById('bloc-mdp'); if (b) b.hidden = !el.checked; });
A.m1etape = affichage(ds => {
  lireLAssistant();
  const vers = +ds.vers;
  if (vers > ASSISTANT.etape && ASSISTANT.etape === 1) {
    if (!entreeChoisie()) { montrerLAlerte('alerte-assistant', 'Choisissez l’établissement dans la liste du répertoire Sirene.'); return; }
    const saisie = ASSISTANT.saisie;
    if (ASSISTANT.manuel && !/^[0-9]{5}$/.test(saisie.nic)) { montrerLAlerte('alerte-assistant', 'Saisissez le NIC à cinq chiffres de l’établissement.'); return; }
    if (ASSISTANT.manuel && repertoireDeLaSociete().some(x => x.nic === saisie.nic)) { montrerLAlerte('alerte-assistant', 'Cet établissement est dans la liste du répertoire Sirene : choisissez-le dans la liste.'); return; }
    if (!ASSISTANT.nom || !ASSISTANT.code) { montrerLAlerte('alerte-assistant', 'Saisissez le nom et le code de l’établissement.'); return; }
  }
  if (vers > ASSISTANT.etape && ASSISTANT.etape === 3 && ASSISTANT.vend && !ASSISTANT.mdp) { montrerLAlerte('alerte-assistant', 'Redonnez votre mot de passe pour vendre dans cet établissement.'); return; }
  ASSISTANT.etape = vers; render();
});
A.m1creer = ecrit('etablissement.creer', () => {
  lireLAssistant();
  const e = entreeChoisie();
  if (e === null) throw new ErreurTechnique('création : aucun établissement choisi', { motif: 'ecran' });
  const activites = Object.fromEntries(ACTIVITES_M1.map(a => [a.cle, (ASSISTANT.activites || []).includes(a.cle)]));
  /* Le serveur lit le SIRET au répertoire Sirene : l'écran n'envoie ni la commune, ni la ville, ni le territoire, ni le code d'activité, ni rien du répertoire ; seulement, pour un NIC saisi, la voie, le complément et le code postal tapés, que le serveur refuse hors de la diffusion partielle. */
  const donnees = { nom: ASSISTANT.nom, code: ASSISTANT.code, siret: siretDeLEntree(e.nic), activites, proprietaire_vend: ASSISTANT.vend };
  if (e.saisie) [['adresse', 'adr'], ['complement_adresse', 'cpl'], ['code_postal', 'cp']].forEach(([champ, cle]) => { if (ASSISTANT.saisie[cle]) donnees[champ] = ASSISTANT.saisie[cle]; });
  if (ASSISTANT.email) donnees.email = ASSISTANT.email;
  if (ASSISTANT.vend) donnees.mot_de_passe = ASSISTANT.mdp;
  return { donnees, alerte: 'alerte-assistant', apres: reponse => { const nouveau = Lire.ici('etablissements').find(x => x.code === ASSISTANT.code.toUpperCase()); (reponse.resultat.avertissements || []).forEach(a => fiNotify(esc(Messages.texte(a.cle_message, a.parametres)), 'warning')); ASSISTANT = assistantNeuf(); go({ v: 'soc', t: 'etabs', x: nouveau ? nouveau.uuid : null }); } };
});

/* ------------------------------------------------------------------ l'équipe d'un établissement */
const ORDRE_DES_ROLES_M1 = Object.freeze(['responsable', 'vendeur', 'observateur']);
const ROLES_D_EQUIPE = Object.freeze({ responsable: 'Responsables', vendeur: 'Vendeurs', observateur: 'Observateurs' });
const CASES_DU_PROPRIETAIRE_M1 = Object.freeze(['documents.telecharger', 'tableau_de_bord.graphiques', 'charges.ajouter']);
const CASES_DE_VENTE_M1 = Object.freeze(['facture.create', 'facture.emettre', 'paiement.creer', 'stock.vendre_sans_stock']);
const ICONE_DE_DOMAINE = Object.freeze({ Clients: 'users', Services: 'wrench', Ventes: 'tag', Devis: 'doc', Factures: 'receipt', Relances: 'mail', 'Paramètres de l’établissement': 'cog', Paiements: 'cash', Avoirs: 'uturn', 'Clôture de caisse': 'banknotes', 'Caisse sécurisée': 'shield', Documents: 'download', 'Tableau de bord': 'chart', Charges: 'receipt', 'Articles fabriqués': 'wrench', Fournisseurs: 'truck', Produits: 'cube', 'Prix de vente': 'tag', Stock: 'cube', 'Factures d’achat': 'doc', 'Avoirs fournisseur': 'uturn', 'Livre de police': 'clipboard' });
const MODELES_DE_ROLE = Object.freeze({ vendeur: ['Vendeur', 'Vend et encaisse', 'modele_vendeur'], observateur: ['Observateur', 'Consulte', 'modele_observateur'] });
const statutDeCompte = Object.freeze({ actif: ['ok', 'Actif'], suspendu: ['attention', 'Suspendu'], retire: ['danger', 'Retiré'] });
const nouveauJeton = () => crypto.randomUUID();
const etablissementDeLaRoute = r => Lire.ici('etablissements').find(e => e.code === r.g) || null;
/** Un instant UTC de la base en heure de Paris (le calendrier des établissements de la démonstration), en toutes lettres. */
function connexionEnClair(iso) {
  if (!iso) return 'Jamais connecté';
  const p = Object.fromEntries(new Intl.DateTimeFormat('fr-FR', { timeZone: 'Europe/Paris', year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', hourCycle: 'h23' }).formatToParts(new Date(iso)).map(x => [x.type, x.value]));
  const jour = p.year + '-' + p.month + '-' + p.day;
  return 'Dernière connexion ' + (jour === TODAY ? 'aujourd’hui' : 'le ' + fd(jour)) + ' à ' + p.hour + ':' + p.minute;
}
/** Les autorisations qui valent dans cet établissement, d'après ses activités (le référentiel et ses familles). */
function casesValablesM1(e) {
  return Lire.ici('referentiel_autorisations_etablissement').filter(l => (l.famille !== 'articles' || e.revente_articles === true) && (l.cle !== 'livre_police.inscrire' || e.objets_occasion === true));
}
/** Les rôles des comptes que le compte connecté peut créer dans l'équipe d'un établissement, par la garde de compte.creer. */
const rolesQueJeCreeM1 = e => { const gestes = Autorisations.gestesSurLEtablissement(e.uuid); return ['vendeur', 'observateur', 'responsable'].filter(role => gestes.includes('compte.creer.' + role)); };
/**
 * Les gestes d'un compte dans un menu « ⋯ », chacun seulement quand Autorisations.gestesSur le propose (la garde du
 * geste lui-même : l'écran ne déduit rien d'un rôle).
 */
function gestesDuCompteM1(c, gestes, etab) {
  const g = (a, libelle, o = '', geste = '') => `<button type="button" class="menu-gestes__geste${o}" role="menuitem" data-a="${a}"${geste ? ` data-geste="${geste}"` : ''} data-uuid="${c.uuid}" data-etab="${etab}">${libelle}</button>`;
  return [
    gestes.includes('compte.nommer_responsable') ? g('m1nommer', 'Nommer responsable') : '',
    gestes.includes('compte.redonner_acces') ? g('m1acces', 'Redonner l’accès') : '',
    gestes.includes('compte.afficher_identifiant') ? g('m1identifiant', 'Afficher l’identifiant', '', 'afficher_identifiant') : '',
    gestes.includes('compte.suspendre') ? g('m1statut', 'Suspendre', ' menu-gestes__geste--attention', 'suspendre') : '',
    gestes.includes('compte.reactiver') ? g('m1statut', 'Réactiver', '', 'reactiver') : '',
    gestes.includes('compte.reintegrer') ? g('m1statut', 'Réintégrer', '', 'reintegrer') : '',
    gestes.includes('compte.retirer') ? '<div class="menu-gestes__separateur" role="separator"></div>' + g('m1statut', 'Retirer de la société', ' menu-gestes__geste--danger', 'retirer') : '',
  ].join('');
}
/**
 * Les gestes d'un compte qui ne se montrent que sur sa fiche, jamais sur sa carte d'équipe : « Afficher l'identifiant »,
 * geste de la fiche comme l'ancien « Afficher l'identifiant » (décision du coordinateur après la revue du rebranchement ;
 * l'image acceptée de l'équipe n'a pas cette entrée).
 */
const GESTES_DE_LA_FICHE_SEULE_M1 = Object.freeze(['compte.afficher_identifiant']);
function equipeDe(e) {
  const comptes = new Map(Lire.ici('users').map(u => [u.uuid, u])), cases = Lire.ici('autorisations_affectations');
  return Lire.ici('affectations').filter(a => a.etablissement === e.uuid && comptes.has(a.user) && comptes.get(a.user).role_societe === 'membre')
    .map(a => ({ compte: comptes.get(a.user), affectation: a, role: a.role, cases: cases.filter(c => c.affectation === a.uuid).map(c => c.autorisation) }))
    .sort((x, y) => ORDRE_DES_ROLES_M1.indexOf(x.role) - ORDRE_DES_ROLES_M1.indexOf(y.role) || x.compte.name.localeCompare(y.compte.name, 'fr'));
}
/**
 * Les identifiants de connexion que la session lit, par uuid de compte (Lire, politique « identifiants » : le sien ; le
 * propriétaire, ceux des comptes qu'il voit ; le responsable, ceux des vendeurs et des observateurs de son
 * établissement ; jamais un autre à un administrateur, qui le demande par « Afficher l'identifiant »). Un identifiant
 * absent de cette lecture n'arrive jamais à l'écran, pas même dans la recherche.
 */
const identifiantsLusM1 = () => new Map(Lire.ici('identifiants').map(i => [i.user, i.identifiant]));
/** L'identifiant d'un compte comme l'image de l'équipe le montre (dièse, chiffres fixes), ou rien quand la session ne le lit pas. */
const identifiantM1 = (identifiant, taille) => identifiant ? `<span>${hi('hashtag', taille)}<span class="nombre-fixe" aria-label="Identifiant">${esc(identifiant)}</span></span>` : '';
const jaugeM1 = (n, sur) => `<span class="jauge" role="img" aria-label="${n} autorisations sur ${sur}"><span class="jauge__barre jauge__barre--accent" style="width:${sur ? Math.round(100 * n / sur) : 0}%"></span></span>`;
const surveille = m => m.compte.statut !== 'retire' && (m.compte.mot_de_passe_est_l_identifiant === true || !m.compte.derniere_connexion_le);

function carteDeMembre(m, e, valables, identifiants) {
  const c = m.compte, identifiant = identifiants.get(c.uuid), [tonStatut, libStatut] = statutDeCompte[c.statut] || ['neutre', c.statut], resp = m.role === 'responsable';
  const en_plus = resp ? m.cases.filter(k => CASES_DU_PROPRIETAIRE_M1.includes(k)).map(k => (valables.find(l => l.cle === k) || { libelle: k }).libelle) : [];
  const nb = m.cases.filter(k => valables.some(l => l.cle === k)).length;
  const autorisations = resp
    ? `<div class="carte-membre__autorisations"><p class="carte-membre__compte"><span>Autorisations</span><b>Tous les droits ici</b></p>${en_plus.map(x => `<p class="carte-membre__en-plus">${hi('plus', 14)}${esc(x)}</p>`).join('')}</div>`
    : `<div class="carte-membre__autorisations"><p class="carte-membre__compte"><span>Autorisations</span><span><b>${nb}</b> <span class="nombre-fixe">sur ${valables.length}</span></span></p>${jaugeM1(nb, valables.length)}</div>`;
  const alerte = c.mot_de_passe_est_l_identifiant === true ? `<p class="carte-membre__alerte">${hi('warn', 16)}Mot de passe : encore son identifiant</p>` : '';
  const permis = Autorisations.gestesSur(c.uuid, e.uuid);
  const menu = menuDeGestesM1(c.name, gestesDuCompteM1(c, permis.filter(g => !GESTES_DE_LA_FICHE_SEULE_M1.includes(g)), e.uuid));
  const regler = permis.includes('autorisations.cocher') || permis.includes('compte.modifier') ? boutonM1('Rôle et autorisations', { petit: 1, icone: 'sliders', a: 'm1droits', data: { uuid: c.uuid, etab: e.uuid } }) : '';
  return `<article class="carte-membre" aria-label="${esc(c.name)}" data-uuid="${c.uuid}" data-role="${m.role}" data-surveille="${surveille(m) ? '1' : '0'}" data-s="${esc(pnorm(identifiant ? c.name + ' ' + identifiant : c.name))}">
    <div class="carte-membre__tete"><span class="avatar avatar--${m.role}" aria-hidden="true">${esc(initialesDeCompte(c.name))}</span><div class="carte-membre__titres"><h2 class="carte-membre__nom">${esc(c.name)}</h2><p class="carte-membre__ligne">${etiquetteDeRole(m.role)}${identifiantM1(identifiant, 15)}</p><p class="carte-membre__connexion">${hi('clock', 15)}${connexionEnClair(c.derniere_connexion_le)}</p></div>${pastille(tonStatut, libStatut)}</div>
    ${autorisations}${alerte}<div class="carte-membre__pied">${regler}${menu}</div></article>`;
}
function pgEquipe(r) {
  const e = etablissementDeLaRoute(r);
  if (e === null) return pasOuverte();
  const equipe = equipeDe(e), valables = casesValablesM1(e), p = qui(), proprio = p.role === 'prop', gestesDeLEtablissement = Autorisations.gestesSurLEtablissement(e.uuid), identifiants = identifiantsLusM1();
  const nombres = { tout: equipe.length, responsable: 0, vendeur: 0, observateur: 0, surveille: equipe.filter(surveille).length };
  equipe.forEach(m => { nombres[m.role] += 1; });
  const filtre = (cle, lib, point) => `<button type="button" class="filtre${cle === 'tout' ? ' filtre--actif' : ''}" aria-pressed="${cle === 'tout'}" data-a="m1filtreequipe" data-filtre="${cle}">${point ? '<span class="filtre__point filtre__point--attention"></span>' : ''}${lib} <span class="filtre__nombre">${nombres[cle]}</span></button>`;
  const vend = proprio ? `<section class="carte-proprietaire" aria-label="Vous, propriétaire"><div class="carte-proprietaire__identite"><span class="avatar avatar--grand avatar--proprietaire" aria-hidden="true">${esc(p.ini)}</span><div class="carte-proprietaire__textes"><p class="carte-proprietaire__nom">${esc(p.n)} <small>vous</small>${etiquetteDeRole('proprietaire')}</p><p class="carte-proprietaire__ligne"><span>Tous les droits</span>${identifiantM1(identifiants.get(p.uuid), 16)}</p></div></div>
    <div class="tuile-interrupteur"><span class="tuile-interrupteur__icone">${hi('cash', 20)}</span><div class="tuile-interrupteur__textes"><div class="tuile-interrupteur__titre"><h2 class="titre-nu" id="titre-je-vends">Je vends moi-même ici</h2>${bulleI(['Cochée, elle vous donne ici les autorisations de vente (créer et émettre un ticket ou une facture, enregistrer un encaissement, utiliser un bon d’avoir, vendre sans stock) et une caisse personnelle.', 'Votre mot de passe est redemandé pour la cocher. Elle se décoche quand votre caisse personnelle est fermée.'], { gauche: true, libelle: 'Je vends moi-même ici' })}</div><p class="tuile-interrupteur__etat">${pastille(e.proprietaire_vend ? 'ok' : 'neutre', e.proprietaire_vend ? 'Vous vendez ici' : 'Vous ne vendez pas ici')}</p></div>
    <button type="button" class="interrupteur" role="switch" aria-checked="${e.proprietaire_vend === true}" aria-labelledby="titre-je-vends" data-a="m1vendre" data-etab="${e.uuid}"${gestesDeLEtablissement.includes('etablissement.proprietaire_vend') ? '' : ' disabled'}></button></div></section>` : '';
  const creer = rolesQueJeCreeM1(e).length > 0 ? boutonM1('Créer un compte', { ton: 'principal', icone: 'plus', a: 'm1comptenew', data: { etab: e.uuid } }) : '';
  return pageM1(enteteM1('Équipe de l’établissement', { titreBulle: 'Un compte ne vaut que pour cet établissement, qu’il ne quitte jamais. Son identifiant de 8 chiffres ne change jamais, même quand son rôle change.', sousTitre: `${esc(e.nom)} · ${equipe.length} compte${equipe.length > 1 ? 's' : ''}`, actions: `<label class="champ-recherche">${hi('search', 18)}<input type="search" placeholder="Nom ou identifiant" aria-label="Rechercher dans l’équipe" data-i="m1cherche"></label>${creer}` })
    + vend + `<div class="barre-outils"><div class="filtres" role="group" aria-label="Filtrer l’équipe">${filtre('tout', 'Tout')}${Object.entries(ROLES_D_EQUIPE).map(([k, l]) => filtre(k, l)).join('')}<span class="filtres__separateur" aria-hidden="true"></span>${filtre('surveille', 'À surveiller', 1)}</div></div>`
    + `<section class="grille-membres" aria-label="Comptes de l’établissement">${equipe.map(m => carteDeMembre(m, e, valables, identifiants)).join('') || '<p class="vide">Personne dans cet établissement.</p>'}</section>`);
}
/* Les filtres et la recherche ne font que masquer des cartes déjà dans la page : jamais le serveur. */
A.m1filtreequipe = affichage(ds => {
  document.querySelectorAll('.filtres [data-a="m1filtreequipe"]').forEach(b => { const on = b.dataset.filtre === ds.filtre; b.classList.toggle('filtre--actif', on); b.setAttribute('aria-pressed', on); });
  document.querySelectorAll('.grille-membres .carte-membre').forEach(c => { c.hidden = !(ds.filtre === 'tout' || c.dataset.role === ds.filtre || (ds.filtre === 'surveille' && c.dataset.surveille === '1')); });
});
I.m1cherche = affichage(el => { const q = pnorm(el.value); document.querySelectorAll('.grille-membres .carte-membre').forEach(c => { c.hidden = q !== '' && !c.dataset.s.includes(q); }); });

/* « Je vends moi-même ici » : le propriétaire redonne son mot de passe. */
A.m1vendre = affichage((ds, el) => {
  const e = Lire.parUuid('etablissements', ds.etab), coche = el.getAttribute('aria-checked') !== 'true';
  fenetreDeMotDePasse({ uuid: e.uuid, titre: coche ? 'Je vends moi-même ici' : 'Ne plus vendre moi-même ici', sousTitre: e.nom, ton: 'ok', icone: 'cash', formulaire: 'm1vendre', bouton: coche ? 'Cocher' : 'Décocher', champs: `<input type="hidden" name="coche" value="${coche ? '1' : '0'}">` });
});
F.m1vendre = ecrit('etablissement.proprietaire_vend', f => ({ donnees: { etablissement: fval(f, 'uuid'), coche: fval(f, 'coche') === '1', mot_de_passe: fval(f, 'mdp') }, alerte: 'alerte-fenetre', apres: () => closeModal() }));

/* Redonner l'accès, nommer, suspendre, retirer : une fenêtre, puis le geste. */
const fenetreSimple = o => {
  $('#modal').innerHTML = `<div class="voile voile--centre" data-a="m1fermerfenetre-fond"><section class="fenetre" role="dialog" aria-modal="true" aria-labelledby="titre-fenetre"><div class="fenetre__tete"><span class="fenetre__icone fenetre__icone--${o.ton}">${hi(o.icone, 22)}</span><div class="fenetre__titres"><h2 class="fenetre__titre" id="titre-fenetre">${o.titre}</h2><p class="fenetre__sous-titre">${esc(o.sousTitre || '')}</p></div></div>
    <form data-f="${o.formulaire}" id="f-${o.formulaire}" novalidate><input type="hidden" name="compte" value="${o.compte}"><input type="hidden" name="etab" value="${o.etab}">${o.jeton ? `<input type="hidden" name="jeton" value="${o.jeton}">` : ''}${o.champs || ''}${zoneDAlerte('alerte-fenetre')}</form>
    <div class="fenetre__pied">${boutonM1('Annuler', { a: 'm1fermerfenetre' })}${boutonM1(o.bouton, { ton: 'principal', submit: 1, form: 'f-' + o.formulaire })}</div></section></div>`;
};
A.m1nommer = affichage(ds => { const c = Lire.parUuid('users', ds.uuid); closePop(); fenetreSimple({ compte: c.uuid, etab: ds.etab, titre: 'Nommer responsable', sousTitre: c.name, ton: 'ok', icone: 'check', formulaire: 'm1nommer', bouton: 'Nommer responsable', champs: '<p class="fenetre__texte">Un responsable a toutes les autorisations de son établissement, sans case. Le propriétaire est prévenu de chaque nomination qu’un administrateur fait.</p>' }); });
F.m1nommer = ecrit('compte.nommer_responsable', f => ({ donnees: { compte: fval(f, 'compte') }, alerte: 'alerte-fenetre', apres: () => closeModal() }));
A.m1acces = affichage(ds => { const c = Lire.parUuid('users', ds.uuid); closePop(); fenetreSimple({ compte: c.uuid, etab: ds.etab, titre: 'Redonner l’accès', sousTitre: c.name, ton: 'ok', icone: 'uturn', formulaire: 'm1acces', bouton: 'Redonner l’accès', champs: `<fieldset class="choix-motif"><legend class="champ__libelle">La personne est</legend><label class="choix-motif__option"><input type="radio" name="present" value="1" checked><span>Présente : elle tape son nouveau mot de passe</span></label><label class="choix-motif__option"><input type="radio" name="present" value="0"><span>Absente : son mot de passe redevient son identifiant</span></label></fieldset><div class="champ" id="bloc-nouveau-mdp"><label class="champ__libelle" for="champ-nouveau-mdp">Nouveau mot de passe</label><input class="champ__saisie" id="champ-nouveau-mdp" name="nouveau_mdp" type="password" autocomplete="new-password"></div>` }); });
CH.m1present = affichage(el => { const b = document.getElementById('bloc-nouveau-mdp'); if (b) b.hidden = el.value !== '1'; });
ecouter(document, 'change', aiguillage(e => { if (e.target.name === 'present' && e.target.closest('#f-m1acces')) CH.m1present(e.target, e); }));
F.m1acces = ecrit('compte.redonner_acces', f => {
  const present = fval(f, 'present') === '1', donnees = { compte: fval(f, 'compte'), present };
  if (present) donnees.mot_de_passe = fval(f, 'nouveau_mdp');
  return { donnees, alerte: 'alerte-fenetre', confirmer: r => esc(Messages.texte(r.confirmation.cle_message, r.confirmation.parametres)), apres: () => closeModal() };
});
/* « Afficher l'identifiant » : la fenêtre s'ouvre sans appel ; la demande, inscrite au journal d'audit, rend l'identifiant dans sa seule confirmation. */
A.m1identifiant = affichage(ds => { const c = Lire.parUuid('users', ds.uuid); closePop(); fenetreSimple({ compte: c.uuid, etab: '', titre: 'Afficher l’identifiant', sousTitre: c.name, ton: 'attention', icone: 'eye', formulaire: 'm1identifiant', bouton: 'Afficher l’identifiant', champs: '<p class="fenetre__texte">Votre demande s’inscrit au journal d’audit. Si le mot de passe de ce compte est encore son identifiant, le propriétaire en est prévenu.</p>' }); });
F.m1identifiant = ecrit('compte.afficher_identifiant', f => ({ donnees: { compte: fval(f, 'compte') }, alerte: 'alerte-fenetre', confirmer: r => esc(Messages.texte(r.confirmation.cle_message, r.confirmation.parametres)), apres: () => closeModal() }));
A.m1statut = affichage(ds => {
  const c = Lire.parUuid('users', ds.uuid), geste = ds.geste, libelles = { suspendre: 'Suspendre', reactiver: 'Réactiver', reintegrer: 'Réintégrer', retirer: 'Retirer de la société' };
  closePop(); fenetreSimple({ compte: c.uuid, etab: ds.etab, titre: libelles[geste], sousTitre: c.name, ton: geste === 'retirer' ? 'danger' : 'attention', icone: geste === 'reactiver' || geste === 'reintegrer' ? 'uturn' : 'lock', formulaire: 'm1' + geste, bouton: libelles[geste] });
});
const statutDemande = f => ({ donnees: { compte: fval(f, 'compte') }, alerte: 'alerte-fenetre', apres: () => closeModal() });
F.m1suspendre = ecrit('compte.suspendre', f => statutDemande(f));
F.m1reactiver = ecrit('compte.reactiver', f => statutDemande(f));
F.m1reintegrer = ecrit('compte.reintegrer', f => statutDemande(f));
F.m1retirer = ecrit('compte.retirer', f => statutDemande(f));

/* ------------------------------------------------------------------ créer un compte */
A.m1comptenew = affichage(ds => {
  const e = Lire.parUuid('etablissements', ds.etab), roles = rolesQueJeCreeM1(e);
  const choix = [['vendeur', 'Vendeur', 'Vend et encaisse'], ['observateur', 'Observateur', 'Consulte'], ['responsable', 'Responsable', 'Tous les droits ici']].filter(([role]) => roles.includes(role));
  fenetreSimple({ compte: '', etab: e.uuid, jeton: nouveauJeton(), titre: 'Créer un compte', sousTitre: e.nom, ton: 'ok', icone: 'users', formulaire: 'm1comptenew', bouton: 'Créer le compte',
    champs: `<p class="fenetre__texte">Le compte ne vaut que pour cet établissement. PILIQI lui donne un identifiant de 8 chiffres, qui est aussi son premier mot de passe : remettez-le en main propre.</p><div class="champ"><label class="champ__libelle" for="champ-nom-compte">Nom complet</label><input class="champ__saisie" id="champ-nom-compte" name="nom" maxlength="255" autocomplete="off"></div>
    <div class="tuiles-choix" role="radiogroup" aria-label="Rôle">${choix.map(([k, nom, detail], i) => `<label class="tuile-choix tuile-choix--${k}"><input class="sr" type="radio" name="role" value="${k}"${i === 0 ? ' checked' : ''}><span class="tuile-choix__nom">${nom}</span><span class="tuile-choix__detail">${detail}</span><span class="tuile-choix__radio" aria-hidden="true"></span></label>`).join('')}</div>` });
});
F.m1comptenew = ecrit('compte.creer', f => ({
  donnees: { role: fval(f, 'role'), etablissement: fval(f, 'etab'), nom: fval(f, 'nom') }, jeton: fval(f, 'jeton'), alerte: 'alerte-fenetre',
  confirmer: r => esc(Messages.texte(r.confirmation.cle_message, r.confirmation.parametres)), apres: () => closeModal(),
}));

/* ------------------------------------------------------------------ « Rôle et autorisations » */
const dernierMot = s => s.charAt(0).toUpperCase() + s.slice(1);
/** « Clients : voir » donne le domaine « Clients » et l'action « Voir ». */
const decouperLibelle = libelle => { const i = libelle.indexOf(' : '); return i < 0 ? [libelle, libelle] : [libelle.slice(0, i), dernierMot(libelle.slice(i + 3))]; };
function panneauDesDroits(c, e) {
  const equipe = equipeDe(e), m = equipe.find(x => x.compte.uuid === c.uuid);
  if (!m) return null;
  const valables = casesValablesM1(e), resp = m.role === 'responsable', permis = Autorisations.gestesSur(c.uuid, e.uuid);
  /* Les cases que la garde d'autorisations.cocher laisse changer, une à une ; les autres, cochées, se renvoient telles quelles. */
  const modifiables = Autorisations.casesModifiables(c.uuid, e.uuid), roleModifiable = permis.includes('compte.modifier'), casesPermises = permis.includes('autorisations.cocher');
  const modele = k => valables.filter(l => l[MODELES_DE_ROLE[k][2]] === true).map(l => l.cle);
  const puce = (l, act) => {
    const fixe = resp && !CASES_DU_PROPRIETAIRE_M1.includes(l.cle), coche = resp ? (fixe || m.cases.includes(l.cle)) : m.cases.includes(l.cle), modifiable = modifiables.includes(l.cle);
    return `<label class="puce-autorisation${modifiable ? '' : ' puce-autorisation--verrouillee'}"><input class="sr" type="checkbox" name="autorisations" value="${l.cle}" data-c="m1casecochee" data-vendeur="${l.modele_vendeur === true}" data-observateur="${l.modele_observateur === true}"${coche ? ' checked' : ''}${modifiable ? '' : ' disabled'}><span class="puce-autorisation__case" aria-hidden="true">${hi('coche', 12)}</span>${esc(act)}${!resp && modele(m.role).includes(l.cle) ? '<span class="point-modele" role="img" aria-label="précochée par le modèle"></span>' : ''}</label>`;
  };
  const compteDe = lignes => `${lignes.filter(l => resp || m.cases.includes(l.cle)).length} sur ${lignes.length}`;
  const enGroupe = (titre, icone, lignes, o = {}) => {
    if (lignes.length === 0) return '';
    const domaines = new Map();
    if (!o.seules) lignes.forEach(l => { const [dom, act] = decouperLibelle(l.libelle); if (!domaines.has(dom)) domaines.set(dom, []); domaines.get(dom).push({ l, act }); });
    const corps = o.seules
      ? `<div class="ligne-autorisations ligne-autorisations--seule" data-s="${esc(pnorm(lignes.map(l => l.libelle).join(' ')))}"><div class="ligne-autorisations__puces">${lignes.map(l => puce(l, l.libelle)).join('')}</div></div>`
      : [...domaines].map(([dom, acts]) => `<div class="ligne-autorisations" data-s="${esc(pnorm(dom + ' ' + acts.map(a => a.act).join(' ')))}"><div class="ligne-autorisations__domaine"><span class="ligne-autorisations__icone">${hi(ICONE_DE_DOMAINE[dom] || 'doc', 17)}</span><span class="ligne-autorisations__textes"><span class="ligne-autorisations__nom">${esc(dom)}</span><span class="ligne-autorisations__compte" data-compte-domaine>${compteDe(acts.map(a => a.l))}</span></span></div><div class="ligne-autorisations__puces">${acts.map(({ l, act }) => puce(l, act)).join('')}</div></div>`).join('');
    return `<section class="groupe-autorisations${o.classe ? ' ' + o.classe : ''}"><div class="groupe-autorisations__tete"><h3 class="groupe-autorisations__titre">${hi(icone, 18)}${titre}</h3><span class="carte__compte" data-compte-groupe>${compteDe(lignes)}</span></div>${corps}${o.note ? `<p class="groupe-autorisations__note">${hi('lock', 16)}${o.note}</p>` : ''}</section>`;
  };
  const horsVenteNiProprio = l => !CASES_DE_VENTE_M1.includes(l.cle) && !CASES_DU_PROPRIETAIRE_M1.includes(l.cle);
  const groupes = enGroupe('Dans tout établissement', 'store', valables.filter(l => l.famille === 'commune' && horsVenteNiProprio(l)))
    + enGroupe('Revente d’articles', 'cube', valables.filter(l => l.famille === 'articles' && horsVenteNiProprio(l)))
    + enGroupe('Vente', 'tag', valables.filter(l => CASES_DE_VENTE_M1.includes(l.cle)), { seules: true, classe: 'groupe-autorisations--vente' })
    + enGroupe('Réservées au propriétaire', 'lock', valables.filter(l => CASES_DU_PROPRIETAIRE_M1.includes(l.cle)), { seules: true, note: 'Les graphiques du tableau de bord et l’ajout de charges ne se cochent jamais à un vendeur ni à un observateur.' });
  const total = valables.length, n = resp ? total - CASES_DU_PROPRIETAIRE_M1.filter(k => !m.cases.includes(k)).length : m.cases.filter(k => valables.some(l => l.cle === k)).length;
  const [tonStatut, libStatut] = statutDeCompte[c.statut] || ['neutre', c.statut];
  const roles = resp ? '' : `<section class="carte" aria-labelledby="titre-role"><div class="carte__tete"><div class="carte__titre"><h3 class="titre-nu" id="titre-role">Rôle</h3>${bulleI(['Le rôle n’est qu’un modèle : il précoche des autorisations, que vous cochez ou décochez ensuite une à une.', 'Un vendeur ou un observateur devient responsable par « Nommer responsable ».'], { libelle: 'rôle' })}</div></div>${zoneDAlerte('alerte-role')}<div class="tuiles-choix" role="radiogroup" aria-label="Rôle">${Object.entries(MODELES_DE_ROLE).map(([k, [nom, detail]]) => `<label class="tuile-choix tuile-choix--${k}"><input class="sr" type="radio" name="role" value="${k}" data-c="m1rolechoisi"${m.role === k ? ' checked' : ''}${roleModifiable ? '' : ' disabled'}><span class="tuile-choix__nom">${nom}</span><span class="tuile-choix__detail">${detail} · ${modele(k).length} précochées</span><span class="tuile-choix__radio" aria-hidden="true"></span></label>`).join('')}</div></section>`;
  const pied = `<div class="panneau-lateral__pied">${resp ? '' : boutonM1('Revenir au modèle', { icone: 'uturn', a: 'm1retourmodele' }).replace('<button ', '<button hidden id="retour-modele" ')}${boutonM1('Annuler', { a: 'm1fermerpanneau' })}${boutonM1('Changer le rôle', { ton: 'principal', a: 'm1changerole', data: { uuid: c.uuid, etab: e.uuid }, form: 'f-m1droits' }).replace('<button ', '<button hidden id="bouton-role" ')}${boutonM1('Enregistrer', { ton: 'principal', icone: 'check', submit: 1, form: 'f-m1droits' }).replace('<button ', `<button id="bouton-cases"${casesPermises ? '' : ' hidden'} `)}</div>`;
  return `<div class="voile voile--droite" data-a="m1fermerpanneau-fond"><aside class="panneau-lateral" role="dialog" aria-modal="true" aria-labelledby="titre-panneau"><div class="panneau-lateral__tete"><span class="avatar avatar--${m.role}" aria-hidden="true">${esc(initialesDeCompte(c.name))}</span><div class="panneau-lateral__titres"><p class="panneau-lateral__surtitre">Rôle et autorisations · ${esc(e.nom)}</p><h2 class="panneau-lateral__nom" id="titre-panneau">${esc(c.name)}</h2><p class="carte-membre__ligne">${etiquetteDeRole(m.role)}${pastille(tonStatut, libStatut)}</p></div><button type="button" class="bouton-fermer" aria-label="Fermer" data-a="m1fermerpanneau">${hi('x', 18)}</button></div>
    <form class="panneau-lateral__corps" data-f="m1droits" id="f-m1droits" data-cases="${casesPermises ? '1' : '0'}" novalidate><input type="hidden" name="compte" value="${c.uuid}"><input type="hidden" name="etab" value="${e.uuid}"><input type="hidden" name="role_actuel" value="${m.role}">${m.cases.filter(k => !modifiables.includes(k)).map(k => `<input type="hidden" name="autorisations_gardees" value="${esc(k)}">`).join('')}${roles}
    <section class="resume-autorisations" aria-label="Autorisations cochées"><p class="resume-autorisations__nombre"><span id="nombre-cochees">${n}</span> <small>sur ${total}</small></p><p class="resume-autorisations__ligne">${resp ? '' : '<span id="ecart-modele" class="pastille pastille--ok pastille--petite"></span>'}<span class="legende"><span class="point-modele"></span>précochée par le modèle</span></p>${jaugeM1(n, total)}</section>
    <div class="barre-outils"><label class="champ-recherche">${hi('search', 18)}<input type="search" placeholder="Chercher une autorisation" aria-label="Chercher une autorisation" data-i="m1chercheautorisation"></label></div>${zoneDAlerte('alerte-droits')}${groupes}</form>${pied}</aside></div>`;
}
A.m1droits = affichage(ds => {
  const c = Lire.parUuid('users', ds.uuid), e = Lire.parUuid('etablissements', ds.etab), html = panneauDesDroits(c, e);
  if (html === null) throw new ErreurTechnique('droits : compte hors de l’équipe', { motif: 'ecran' });
  closePop(); $('#modal').innerHTML = html;
  recompterLesDroits($('#f-m1droits'));
});
A.m1fermerpanneau = affichage(() => closeModal());
A['m1fermerpanneau-fond'] = affichage((ds, el, ev) => { if (ev.target === el) closeModal(); });
/* Cocher une case, choisir un modèle, chercher : l'affichage seul, tout est déjà dans la page. */
/** Recompte dans la page seule les cases cochées : le total, la jauge, chaque domaine, chaque groupe et l'écart avec le modèle du rôle choisi. */
function recompterLesDroits(f) {
  const cases = [...f.querySelectorAll('input[name="autorisations"]')], n = cases.filter(c => c.checked).length;
  document.getElementById('nombre-cochees').textContent = n;
  const barre = f.querySelector('.resume-autorisations .jauge__barre');
  if (barre) barre.style.width = Math.round(100 * n / cases.length) + '%';
  const compte = (zone, selecteur) => { const xs = [...zone.querySelectorAll('input[name="autorisations"]')], c = zone.querySelector(selecteur); if (c) c.textContent = xs.filter(x => x.checked).length + ' sur ' + xs.length; };
  f.querySelectorAll('.ligne-autorisations').forEach(l => compte(l, '[data-compte-domaine]'));
  f.querySelectorAll('.groupe-autorisations').forEach(g => compte(g, '[data-compte-groupe]'));
  const role = [...f.querySelectorAll('input[name="role"]')].find(r => r.checked), ecart = document.getElementById('ecart-modele'), retour = document.getElementById('retour-modele');
  if (!role || !ecart) return;
  const libelle = MODELES_DE_ROLE[role.value][0], diff = cases.filter(c => !c.disabled && c.checked !== (c.dataset[role.value] === 'true')).length;
  ecart.className = 'pastille pastille--' + (diff ? 'attention' : 'ok') + ' pastille--petite';
  ecart.innerHTML = '<span class="pastille__point"></span>' + (diff ? diff + (diff > 1 ? ' changements' : ' changement') + ' par rapport au modèle ' + libelle : 'Comme le modèle ' + libelle);
  if (retour) retour.hidden = diff === 0;
}
CH.m1casecochee = affichage(el => recompterLesDroits(el.closest('form')));
A.m1retourmodele = affichage((ds, el) => {
  const f = el.closest('aside').querySelector('form'), role = [...f.querySelectorAll('input[name="role"]')].find(r => r.checked);
  f.querySelectorAll('input[name="autorisations"]:not([disabled])').forEach(c => { c.checked = c.dataset[role.value] === 'true'; });
  recompterLesDroits(f);
});
CH.m1rolechoisi = affichage(el => {
  const f = el.closest('form'), change = el.value !== f.elements.role_actuel.value;
  f.querySelectorAll('input[name="autorisations"]:not([disabled])').forEach(c => { c.checked = c.dataset[el.value] === 'true'; });
  recompterLesDroits(f);
  document.getElementById('bouton-role').hidden = !change; document.getElementById('bouton-cases').hidden = change || f.dataset.cases !== '1';
});
I.m1chercheautorisation = affichage(el => { const q = pnorm(el.value); document.querySelectorAll('.ligne-autorisations').forEach(l => { l.hidden = q !== '' && !l.dataset.s.includes(q); }); });
ecouter(document, 'change', aiguillage(e => { const t = e.target; if (t.name === 'autorisations' && t.closest('#f-m1droits')) CH.m1casecochee(t, e); if (t.name === 'role' && t.closest('#f-m1droits')) CH.m1rolechoisi(t, e); }));
/* Les cases envoyées : celles cochées que la grille laisse changer, et celles déjà cochées qu'elle ne laisse pas changer (autorisations_gardees). */
F.m1droits = ecrit('autorisations.cocher', f => ({ donnees: { compte: fval(f, 'compte'), etablissement: fval(f, 'etab'), autorisations: fall(f, 'autorisations').concat(fall(f, 'autorisations_gardees')) }, alerte: 'alerte-droits', apres: () => closeModal() }));
A.m1changerole = ecrit('compte.modifier', (ds, el) => ({ donnees: { compte: ds.uuid, role: new FormData(el.form).get('role') }, alerte: 'alerte-role', apres: () => closeModal() }));

/* ------------------------------------------------------------------ les comptes de la société */
const ROLES_DE_SOCIETE_M1 = Object.freeze({ proprietaire: ['Propriétaire', 'proprietaire'], administrateur: ['Administrateur', 'responsable'], membre: ['Membre', 'vendeur'], expert_comptable: ['Expert-comptable de la société', 'observateur'], membre_cabinet: ['Membre du cabinet', 'observateur'] });
/** Le rôle affiché d'un compte : son rôle d'établissement pour un membre, son rôle de société sinon. */
function roleAffiche(c, affectations) {
  if (c.role_societe !== 'membre') return { cle: c.role_societe, libelle: ROLES_DE_SOCIETE_M1[c.role_societe][0], classe: ROLES_DE_SOCIETE_M1[c.role_societe][1] };
  const a = affectations.find(x => x.user === c.uuid);
  const cle = a ? a.role : 'membre';
  return { cle, libelle: ETIQUETTES_DE_ROLE[cle] || 'Membre', classe: cle };
}
function etablissementsDuCompte(c, affectations, etabs) {
  const siennes = affectations.filter(a => a.user === c.uuid);
  if (c.role_societe === 'proprietaire') return 'Tous les établissements';
  if (siennes.some(a => a.etablissement === null)) return 'Tous les établissements';
  return siennes.map(a => (etabs.find(e => e.uuid === a.etablissement) || { nom: '' }).nom).filter(Boolean).join(', ') || '—';
}
function pgComptes() {
  const p = qui(), soc = Lire.parUuid('societes', p.societe), comptes = Lire.ici('users'), affectations = Lire.ici('affectations'), etabs = Lire.ici('etablissements');
  const prop = p.role === 'prop', identifiants = identifiantsLusM1(), lignes = comptes.map(c => ({ c, r: roleAffiche(c, affectations) })).sort((a, b) => (a.c.role_societe === 'proprietaire' ? -1 : 0) - (b.c.role_societe === 'proprietaire' ? -1 : 0) || a.c.name.localeCompare(b.c.name, 'fr'));
  const filtres = [['tout', 'Tout', lignes.length]].concat(['administrateur', 'responsable', 'vendeur', 'observateur'].map(k => [k, (ETIQUETTES_DE_ROLE[k] || k) + 's', lignes.filter(x => x.r.cle === k).length]).filter(x => x[2] > 0)).concat(prop ? [['surveille', 'À surveiller', lignes.filter(x => x.c.statut !== 'retire' && (x.c.mot_de_passe_est_l_identifiant === true || !x.c.derniere_connexion_le)).length]] : []);
  const cartes = lignes.map(({ c, r }) => {
    const [ton, lib] = statutDeCompte[c.statut] || ['neutre', c.statut], surv = c.statut !== 'retire' && (c.mot_de_passe_est_l_identifiant === true || !c.derniere_connexion_le), identifiant = identifiants.get(c.uuid);
    return `<article class="carte-membre" aria-label="${esc(c.name)}" data-uuid="${c.uuid}" data-role="${r.cle}" data-surveille="${surv ? '1' : '0'}" data-s="${esc(pnorm([c.name, r.libelle].concat(identifiant ? [identifiant] : []).join(' ')))}"><div class="carte-membre__tete"><span class="avatar avatar--${r.classe}" aria-hidden="true">${esc(initialesDeCompte(c.name))}</span><div class="carte-membre__titres"><h2 class="carte-membre__nom">${esc(c.name)}</h2><p class="carte-membre__ligne"><span class="etiquette-role etiquette-role--${r.classe}">${esc(r.libelle)}</span>${identifiantM1(identifiant, 15)}</p><p class="carte-membre__connexion">${hi('clock', 15)}${connexionEnClair(c.derniere_connexion_le)}</p></div>${pastille(ton, lib)}</div>
      <div class="carte-membre__autorisations"><p class="carte-membre__compte"><span>Établissements</span><b>${esc(etablissementsDuCompte(c, affectations, etabs))}</b></p></div>${c.mot_de_passe_est_l_identifiant === true ? `<p class="carte-membre__alerte">${hi('warn', 16)}Mot de passe : encore son identifiant</p>` : ''}
      <div class="carte-membre__pied">${boutonM1('Fiche', { petit: 1, a: 'go', data: { r: JSON.stringify({ v: 'soc', t: 'roles', x: c.uuid }) }, apres: 'arrowr' })}</div></article>`;
  }).join('');
  const bouton = (k, lib, n) => `<button type="button" class="filtre${k === 'tout' ? ' filtre--actif' : ''}" aria-pressed="${k === 'tout'}" data-a="m1filtreequipe" data-filtre="${k}">${k === 'surveille' ? '<span class="filtre__point filtre__point--attention"></span>' : ''}${lib} <span class="filtre__nombre">${n}</span></button>`;
  return pageM1(enteteM1('Comptes', { titreBulle: 'Les comptes de la société que votre portée vous montre. Un compte garde son identifiant de 8 chiffres et son historique quand son rôle change.', sousTitre: `${esc(nomDeLaSociete(soc))} · ${lignes.length} comptes`, actions: `<label class="champ-recherche">${hi('search', 18)}<input type="search" placeholder="Nom, rôle ou identifiant" aria-label="Rechercher un compte" data-i="m1cherche"></label>${Autorisations.gestesDeLaSociete().includes('administrateur.creer') ? boutonM1('Créer un administrateur', { ton: 'principal', icone: 'plus', a: 'm1adminnew' }) : ''}` })
    + `<div class="barre-outils"><div class="filtres" role="group" aria-label="Filtrer les comptes">${filtres.map(([k, l, n]) => bouton(k, l, n)).join('')}</div></div><section class="grille-membres" aria-label="Comptes de la société">${cartes}</section>`);
}
function pgMembre(d, r) {
  const c = Lire.parUuid('users', r.x);
  if (c === null) return pasOuverte();
  const p = qui(), prop = p.role === 'prop', affectations = Lire.ici('affectations'), etabs = Lire.ici('etablissements'), role = roleAffiche(c, affectations), [ton, lib] = statutDeCompte[c.statut] || ['neutre', c.statut];
  const a = affectations.find(x => x.user === c.uuid), e = a && a.etablissement ? etabs.find(x => x.uuid === a.etablissement) : null;
  const gestes = gestesDuCompteM1(c, Autorisations.gestesSur(c.uuid, e ? e.uuid : undefined), e ? e.uuid : ''), identifiant = identifiantsLusM1().get(c.uuid);
  const ligneDeLIdentifiant = identifiant ? `<span class="nombre-fixe" aria-label="Identifiant">${esc(identifiant)}</span>` : '—';
  const menu = gestes ? `<details class="menu-gestes"><summary class="menu-gestes__bouton" aria-label="Gestes du compte" aria-haspopup="menu">${hi('ellipsis', 18)}</summary><div class="menu-gestes__liste" role="menu">${gestes}</div></details>` : '';
  const ligne = (l, v) => `<li><span>${l}</span><b>${v}</b></li>`;
  return pageM1(enteteM1(c.name, { ariane: [['Comptes', { v: 'soc', t: 'roles' }], [c.name]], titreHtml: `<div class="entete-page__titre"><span class="avatar avatar--${role.classe}" aria-hidden="true">${esc(initialesDeCompte(c.name))}</span><h1 class="titre-nu">${esc(c.name)}</h1></div>`, marques: `<span class="etiquette-role etiquette-role--${role.classe}">${esc(role.libelle)}</span>${pastille(ton, lib)}`, actions: menu })
    + `<section class="carte" aria-labelledby="titre-compte"><div class="carte__titre">${hi('user', 20)}<h2 class="titre-nu" id="titre-compte">Le compte</h2></div>${zoneDAlerte('alerte-compte')}<ul class="liste-donnees">${ligne('Nom', esc(c.name))}${ligne('Identifiant de connexion', ligneDeLIdentifiant)}${ligne('Rôle', esc(role.libelle))}${ligne('Établissements', esc(etablissementsDuCompte(c, affectations, etabs)))}${ligne('Statut', esc(lib))}${ligne('Connexion', esc(connexionEnClair(c.derniere_connexion_le)))}${prop ? ligne('Mot de passe', c.mot_de_passe_est_l_identifiant === true ? 'Encore son identifiant' : 'Choisi par la personne') : ''}${c.email ? ligne('E-mail', esc(c.email)) : ''}</ul></section>`
    + (e && (role.cle === 'vendeur' || role.cle === 'observateur' || role.cle === 'responsable') ? `<p class="carte__pied">${boutonM1('Équipe de l’établissement', { a: 'm1equipe', data: { uuid: e.uuid }, apres: 'arrowr' })}</p>` : ''));
}
/* « Créer un administrateur » : montré par la garde de la société (Autorisations.gestesDeLaSociete(), le propriétaire
   seul, dans une société de type entreprise) ; l'accès à tous les établissements ou à une sélection. */
A.m1adminnew = affichage(() => {
  const etabs = [...Lire.ici('etablissements')].sort((x, y) => x.code.localeCompare(y.code));
  fenetreSimple({ compte: '', etab: '', jeton: nouveauJeton(), titre: 'Créer un administrateur', sousTitre: 'Accès à la société', ton: 'ok', icone: 'users', formulaire: 'm1adminnew', bouton: 'Créer l’administrateur',
    champs: `<p class="fenetre__texte">PILIQI lui donne un identifiant de 8 chiffres, qui est aussi son premier mot de passe : remettez-le en main propre.</p><div class="champ"><label class="champ__libelle" for="champ-nom-admin">Nom complet</label><input class="champ__saisie" id="champ-nom-admin" name="nom" maxlength="255" autocomplete="off"></div>
    <fieldset class="choix-motif"><legend class="champ__libelle">Accès</legend><label class="choix-motif__option"><input type="radio" name="acces" value="tous" checked><span>Tous les établissements, présents et futurs</span></label><label class="choix-motif__option"><input type="radio" name="acces" value="selection"><span>Une sélection d’établissements</span></label></fieldset>
    <div class="champ" id="bloc-selection" hidden>${etabs.map(e => `<label class="choix-motif__option"><input type="checkbox" name="etabs" value="${e.uuid}"><span>${esc(e.nom)}</span></label>`).join('')}</div>` });
});
CH.m1acces = affichage(el => { const b = document.getElementById('bloc-selection'); if (b) b.hidden = el.value !== 'selection'; });
ecouter(document, 'change', aiguillage(e => { if (e.target.name === 'acces' && e.target.closest('#f-m1adminnew')) CH.m1acces(e.target, e); }));
F.m1adminnew = ecrit('administrateur.creer', f => ({
  donnees: { nom: fval(f, 'nom'), tous: fval(f, 'acces') === 'tous', etablissements: fall(f, 'etabs') }, jeton: fval(f, 'jeton'), alerte: 'alerte-fenetre',
  confirmer: r => esc(Messages.texte(r.confirmation.cle_message, r.confirmation.parametres)), apres: () => closeModal(),
}));

/* ------------------------------------------------------------------ le journal d'audit */
const CATEGORIES_D_AUDIT = Object.freeze({ acces: ['Accès', 'attention'], operations: ['Opérations', 'info'], verification: ['Vérification', 'ok'] });
const ORIGINES_D_AUDIT = Object.freeze({ membre: 'Une personne', editeur: 'L’éditeur', systeme: 'Le système', autre_societe: 'L’autre société', client: 'Un client, par son lien' });
const ACTIONS_D_AUDIT = Object.freeze({
  acces_redonne: 'Accès redonné', activites_modifiees: 'Activités de l’établissement modifiées', administrateur_cree: 'Administrateur créé', administrateur_modifie: 'Accès d’un administrateur modifié',
  compte_cree_par_un_administrateur: 'Compte créé par un administrateur', compte_reactive: 'Compte réactivé', compte_reintegre: 'Compte réintégré', compte_retire: 'Compte retiré de la société', compte_suspendu: 'Compte suspendu',
  connexion_depuis_le_bandeau: 'Connexion depuis « Qui regarde »', deconnexion: 'Déconnexion', droits_modifies: 'Autorisations modifiées', etablissement_cree: 'Établissement créé', etablissement_ferme: 'Établissement fermé',
  etablissement_modifie: 'Établissement modifié', etablissement_rouvert: 'Établissement rouvert', identifiant_affiche: 'Identifiant affiché', membre_cree: 'Compte créé', nomination_annulee: 'Nomination annulée', nomination_gardee: 'Nomination gardée',
  parametres_de_l_etablissement_modifies: 'Paramètres de l’établissement modifiés', premiere_connexion: 'Première connexion', proprietaire_vend_coche: '« Je vends moi-même ici » cochée', proprietaire_vend_decoche: '« Je vends moi-même ici » décochée',
  responsable_nomme: 'Responsable nommé', responsable_retire: 'Responsable retiré', role_d_etablissement_change: 'Rôle d’établissement changé', role_de_societe_change: 'Rôle de société changé',
});
const libelleDeLAction = a => ACTIONS_D_AUDIT[a] || a.replace(/_/g, ' ');
const instantEnClair = iso => { const p = Object.fromEntries(new Intl.DateTimeFormat('fr-FR', { timeZone: 'Europe/Paris', year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', hourCycle: 'h23' }).formatToParts(new Date(iso)).map(x => [x.type, x.value])); return p.day + '/' + p.month + '/' + p.year + ' ' + p.hour + ':' + p.minute; };
const filtreAudit = { categorie: '', etablissement: '', origine: '' };
function pgAudit() {
  const journal = Lire.ici('journal_audit').slice().sort((a, b) => b.sequence - a.sequence || b.created_at.localeCompare(a.created_at)), etabs = Lire.ici('etablissements');
  const nomEtab = u => u === null ? 'La société (hors établissement)' : (etabs.find(e => e.uuid === u) || { nom: 'Établissement' }).nom;
  const options = (cles, courant, libelle) => cles.map(k => `<option value="${esc(k)}"${courant === k ? ' selected' : ''}>${esc(libelle(k))}</option>`).join('');
  const select = (champ, titre, vide, cles, libelle) => `<label class="champ-filtre"><span class="champ__libelle">${titre}</span><select class="champ__saisie" data-c="m1filtreaudit" data-champ="${champ}"><option value="">${vide}</option>${options(cles, filtreAudit[champ], libelle)}</select></label>`;
  const lignes = journal.map(j => `<tr data-uuid="${j.uuid}" data-categorie="${j.categorie}" data-etablissement="${j.etablissement === null ? 'societe' : j.etablissement}" data-origine="${j.origine}"><td>${instantEnClair(j.created_at)}</td><td>${pastille((CATEGORIES_D_AUDIT[j.categorie] || ['', 'neutre'])[1], (CATEGORIES_D_AUDIT[j.categorie] || [j.categorie])[0])}</td><td>${esc(libelleDeLAction(j.action))}</td><td>${esc(nomEtab(j.etablissement))}</td><td>${esc(j.auteur_libelle || '—')}</td><td>${boutonM1('Afficher', { petit: 1, a: 'go', data: { r: JSON.stringify({ v: 'soc', t: 'audit', x: j.uuid }) } })}</td></tr>`).join('');
  return pageM1(enteteM1('Journal d’audit', { titreBulle: 'Toutes les actions sur la société et ses établissements que votre portée vous montre. Une entrée ne change jamais.', sousTitre: `${journal.length} entrées` })
    + `<div class="barre-outils">${select('categorie', 'Catégorie', 'Toutes', Object.keys(CATEGORIES_D_AUDIT), k => CATEGORIES_D_AUDIT[k][0])}${select('etablissement', 'Établissement', 'Tous', ['societe'].concat(etabs.map(e => e.uuid)), k => k === 'societe' ? 'La société (hors établissement)' : nomEtab(k))}${select('origine', 'Origine', 'Toutes', Object.keys(ORIGINES_D_AUDIT), k => ORIGINES_D_AUDIT[k])}</div>`
    + `<div class="tableau-defilant"><table class="tableau" id="journal-audit"><thead><tr><th>Date (heure de Paris)</th><th>Catégorie</th><th>Action</th><th>Établissement</th><th>Auteur</th><th></th></tr></thead><tbody>${lignes}</tbody></table></div>`);
}
CH.m1filtreaudit = affichage(el => {
  filtreAudit[el.dataset.champ] = el.value;
  document.querySelectorAll('#journal-audit tbody tr').forEach(l => { l.hidden = !((!filtreAudit.categorie || l.dataset.categorie === filtreAudit.categorie) && (!filtreAudit.etablissement || l.dataset.etablissement === filtreAudit.etablissement) && (!filtreAudit.origine || l.dataset.origine === filtreAudit.origine)); });
});
function pgAuditView(d, r) {
  const j = Lire.parUuid('journal_audit', r.x);
  if (j === null) return pasOuverte();
  const etabs = Lire.ici('etablissements'), valeurs = o => o && Object.keys(o).length ? `<dl class="liste-valeurs">${Object.entries(o).map(([k, v]) => `<dt>${esc(k)}</dt><dd>${esc(typeof v === 'object' ? JSON.stringify(v) : String(v))}</dd>`).join('')}</dl>` : '<span>Aucune</span>';
  const ligne = (l, v) => `<li><span>${l}</span><b>${v}</b></li>`, [, ton] = CATEGORIES_D_AUDIT[j.categorie] || ['', 'neutre'];
  return pageM1(enteteM1('Entrée du journal d’audit', { ariane: [['Journal d’audit', { v: 'soc', t: 'audit' }], ['Afficher']] })
    + `<div class="deux-colonnes"><section class="carte"><div class="carte__titre"><h2 class="titre-nu">Entrée</h2></div><ul class="liste-donnees">${ligne('Date (heure de Paris)', instantEnClair(j.created_at))}${ligne('Catégorie', pastille(ton, (CATEGORIES_D_AUDIT[j.categorie] || [j.categorie])[0]))}${ligne('Action', esc(libelleDeLAction(j.action)))}${ligne('Établissement', j.etablissement === null ? 'La société (hors établissement)' : esc((etabs.find(e => e.uuid === j.etablissement) || { nom: 'Établissement' }).nom))}${ligne('Auteur', esc(j.auteur_libelle || '—'))}${ligne('Origine', esc(ORIGINES_D_AUDIT[j.origine] || j.origine))}</ul></section>
    <section class="carte"><div class="carte__titre"><h2 class="titre-nu">Valeurs</h2></div><ul class="liste-donnees">${ligne('Avant', valeurs(j.anciennes_valeurs))}${ligne('Après', valeurs(j.nouvelles_valeurs))}</ul></section></div>
    <section class="carte"><div class="carte__titre"><h2 class="titre-nu">Chaîne et conservation</h2></div><ul class="liste-donnees">${ligne('Place dans sa chaîne', String(j.sequence))}${ligne('Conservée jusqu’au', instantEnClair(j.expire_le).slice(0, 10))}${ligne('Empreinte', `<code class="nombre-fixe">${esc(j.empreinte)}</code>`)}</ul></section>`);
}

/* ------------------------------------------------------------------ société sans dossier d'aujourd'hui
   Une société de la base dont le SIREN n'a pas de dossier dans les données d'aujourd'hui (la boulangerie de L. Marchand)
   n'ouvre que les écrans du module 1, lus dans la base : son tableau de bord, ses comptes, ses établissements et son
   journal d'audit. Les autres modules s'ouvrent à elle quand ils sont rebranchés. */
const societeSansDossierM1 = () => { const p = qui(); return p !== null && p.sp === 'soc' && p.d === null; };
function menuSansDossierM1(r) {
  const p = qui(), soc = Lire.parUuid('societes', p.societe);
  let h = `<button class="fi-ten" data-a="go" data-r="${esc(JSON.stringify({ v: 'acc' }))}"><span class="tav">${esc(p.nomSociete.slice(0, 2).toUpperCase())}</span><span style="min-width:0"><b>${esc(p.nomSociete)}</b><small>SIREN ${esc(sirenEnClair(soc.siren))}</small></span></button>`;
  h += fiNav('Tableau de bord', 'home', { v: 'acc' }, r) + fiNav('Comptes', 'users', { v: 'soc', t: 'roles' }, r) + fiNav('Établissements', 'store', { v: 'soc', t: 'etabs' }, r);
  if (p.role === 'prop') h += fiNav('Journal d’audit', 'clipboard', { v: 'soc', t: 'audit' }, r);
  return h;
}
function pgAccueilSansDossierM1() {
  const p = qui(), soc = Lire.parUuid('societes', p.societe), liste = etablissementsDeLaPorteeM1();
  const comptes = LP.adminEtablissementsEtMembres().membres.length + 1;
  return pageM1(enteteM1('Tableau de bord', { sousTitre: `${esc(p.nomSociete)} · SIREN <span class="nombre-fixe">${sirenEnClair(soc.siren)}</span>` })
    + `<section class="grille-cartes" aria-label="Vos établissements">${liste.map(carteEtablissement).join('')}</section>`
    + `<p class="aide-page">${hi('users', 16)} ${comptes} compte${comptes > 1 ? 's' : ''} dans la société. Les autres écrans de PILIQI s’ouvrent à cette société quand ils sont rebranchés sur sa base.</p>`);
}
/** L'écran du module 1 que la route demande (Comptes, fiche d'un compte, Établissements, Journal d'audit), ou null pour une autre route ou un compte qui n'administre pas. */
function ecranDuModule1(r) {
  const p = qui();
  if (r.v !== 'soc' || !['prop', 'admin', 'adminp'].includes(p.role)) return null;
  if (r.t === 'roles') return r.x ? pgMembre(p.d, r) : pgComptes(p.d, r);
  if (r.t === 'etabs') return r.x === 'new' ? pgEtabNew() : r.x ? pgEtabFiche(r.x) : pgEtabs();
  if (r.t === 'audit' && p.role === 'prop') return r.x != null ? pgAuditView(p.d, r) : pgAudit(p.d, r);
  return null;
}
function viewSansDossierM1(r) {
  if (!['prop', 'admin', 'adminp'].includes(qui().role)) return pasOuverte();
  if (r.v === 'acc') return pgAccueilSansDossierM1();
  if (r.v === 'm' && r.t === 'equipe') return pgEquipe(r);
  return ecranDuModule1(r) || pasOuverte();
}
