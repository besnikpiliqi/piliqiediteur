'use strict';
/* ==================================================================
   ESPACE DU CABINET : LES CLIENTS, REPENSÉS
   - une seule liste, « Clients », qui ouvre le dossier du client ; le
     dossier réunit tout : synthèse, fiche, pièces, charges, banque, TVA ;
   - plus de fiche client à part, ni de pages « Graphiques », « Charges »
     ou « TVA » à côté du dossier, ni de visite des établissements du client ;
   - l'équipe d'un client donne à la fois les rôles et les accès : une
     personne de l'équipe ouvre ce client, les autres ne le voient pas ;
   - les invitations et les demandes de liaison sont rangées dans « Clients ».
   ================================================================== */

/* ------------------------------------------------------------------ l'équipe d'un client : rôles et accès, une seule vérité */
ROLE.acc = 'Accès au dossier';
const ORDRE_DES_ROLES = ['ec', 'cm', 'col', 'paie', 'jur', 'acc'];
const ROLES_CONFIABLES = ['cm', 'col', 'paie', 'jur', 'acc'];
const EQUIPE_DE_BASE = {};
for (const d of DLIST) EQUIPE_DE_BASE[d] = Object.assign({}, DOS[d].team);
/* Troc Multimédia n'a pas de juriste : Marc L. n'y passe aucune heure */
EQUIPE_DE_BASE['0655'] = { ec: 'claire', cm: 'paul', col: 'ines' };
/* l'équipe de départ : celle des clients de la démonstration, ou celle choisie à la création d'un nouveau client */
const baseDe = d => EQUIPE_DE_BASE[d] || (DOS[d] && !DLIST.includes(d) ? DOS[d].team : null) || {};
/* au départ, les clients confiés suivent ces équipes : être dans l'équipe, c'est avoir le client confié */
for (const c of COLLABS0) if (c.st !== 'retire') CONFIES0[c.id] = c.per ? DLIST.filter(d => Object.values(EQUIPE_DE_BASE[d]).includes(c.per)) : [];

const lieAuCabinet = d => !!(S && S.L && S.L[d] && S.L[d].st === 'liee');
const trierEquipe = L => L.sort((a, b) => ORDRE_DES_ROLES.indexOf(a.role) - ORDRE_DES_ROLES.indexOf(b.role) || a.n.localeCompare(b.n));
function roleDuCollaborateur(d, c) {
  const R = ((etatCab().roles || {})[d]) || {};
  if (R[c.id]) return R[c.id];
  const B = baseDe(d), k = c.per ? Object.keys(B).find(x => x !== 'ec' && B[x] === c.per) : null;
  return k || 'acc';
}
/* l'équipe : le propriétaire du cabinet (signataire, il voit tous les clients), puis chaque collaborateur à qui le client est confié, avec son rôle */
function equipeDuDossier(d) {
  const P = PROPRIETAIRE_CAB, membre = (role, per) => ({ per, n: pname(per), role, prop: per === P });
  if (typeof S === 'undefined' || !S || !S.L || !lieAuCabinet(d)) return trierEquipe(Object.entries(baseDe(d)).filter(([, p]) => p).map(([r, p]) => membre(r, p)));
  const C = etatCab(), L = [membre('ec', P)];
  for (const c of C.col) if (c.st !== 'retire' && (C.conf[c.id] || []).includes(d)) L.push({ id: c.id, per: c.per, n: c.n, role: roleDuCollaborateur(d, c), st: c.st });
  return trierEquipe(L);
}
/* les écrans qui lisent DOS[d].team (avatars, paie, miroir) lisent désormais cette équipe */
function equipeEnRoles(d) {
  const E = equipeDuDossier(d), o = {};
  for (const m of E) if (m.per && personne(m.per) && !o[m.role]) o[m.role] = m.per;
  if (!o.ec) o.ec = PROPRIETAIRE_CAB;
  const autre = (E.find(m => m.per && personne(m.per) && !m.prop) || {}).per || o.ec;
  if (!o.cm) Object.defineProperty(o, 'cm', { value: autre, enumerable: false });
  if (!o.col) Object.defineProperty(o, 'col', { value: o.cm, enumerable: false });
  return o;
}
for (const d of DLIST) Object.defineProperty(DOS[d], 'team', { configurable: true, enumerable: true, get: () => equipeEnRoles(d), set: v => { EQUIPE_DE_BASE[d] = Object.assign({}, v); } });

/* un client qui se relie : les collaborateurs de son équipe de départ le reçoivent, avec leur rôle */
function confierEquipeDeBase(d) {
  const C = etatCab(), B = baseDe(d);
  C.roles = C.roles || {}; const R = C.roles[d] = C.roles[d] || {};
  for (const c of C.col) {
    const role = c.st !== 'retire' && c.per ? Object.keys(B).find(k => k !== 'ec' && B[k] === c.per) : null;
    if (!role || (C.conf[c.id] || []).includes(d)) continue;
    C.conf[c.id] = [...(C.conf[c.id] || []), d]; R[c.id] = role;
  }
}
const onbdoAvantEquipe = A.onbdo;
A.onbdo = ecrit('transition.cab', function (ds, el) {
  const avant = lieAuCabinet(ds.d), r = onbdoAvantEquipe(ds, el);
  if (!avant && lieAuCabinet(ds.d)) { confierEquipeDeBase(ds.d); render(); }
  return r;
});

/* les droits : le propriétaire voit tous les clients ; un collaborateur, ceux de son équipe */
const dosVisibleAvantEquipe = dosVisible;
dosVisible = function (d) {
  if (!DOS[d] || !estCab()) return dosVisibleAvantEquipe(d);
  if (estProprietaireCab()) return true;
  if (lieAuCabinet(d)) return lienOuvert(d);
  return equipeDuDossier(d).some(m => m.per === S.per);
};
const tasksAvantEquipe = tasks;
tasks = function (per) { const T = tasksAvantEquipe(per); return estCab() ? T.filter(t => !t.d || !DOS[t.d] || dosVisible(t.d)) : T; };
const cabDosAvantEquipe = cabDos;
cabDos = function (r) { return r && DOS[r.d] && estCab() && !dosVisible(r.d) ? fiPage('Accès refusé', fiSec('', '<p>Ce client n’est pas dans votre équipe : le propriétaire du cabinet compose l’équipe de chaque client.</p>')) : cabDosAvantEquipe(r); };

function avMembre(m, sz = '') {
  if (m.per && personne(m.per)) return av(m.per, sz);
  const ini = m.n.split(/[\s.]+/).filter(Boolean).map(x => x[0]).join('').slice(0, 2).toUpperCase();
  return `<span class="av av-cab ${sz}" title="${esc(m.n + (ROLE[m.role] ? ' · ' + ROLE[m.role] : ''))}">${esc(ini)}</span>`;
}
function equipeListeHtml(d) {
  return `<ul class="team-l" data-equipe-du-dossier="${d}">${equipeDuDossier(d).map(m => `<li data-membre="${esc(m.id || m.per)}">${avMembre(m)}<span><b>${esc(m.n)}</b><small>${esc(ROLE[m.role] || ROLE.acc)}${m.prop ? ' · propriétaire du cabinet' : ''}${m.st === 'suspendu' ? ' · compte suspendu' : ''}</small></span></li>`).join('')}</ul>`;
}
teamHtml = function (d) {
  return equipeListeHtml(d) + (DOS[d].paieExt ? `<p class="muted small">${ic('info', 14)} Paie confiée à un prestataire extérieur : le cabinet comptabilise chaque mois le journal de paie reçu.</p>` : '');
};

/* ------------------------------------------------------------------ la fiche du dossier : l'équipe, le lien et les autorisations */
function equipeFicheHtml(d, mir) {
  let h = equipeListeHtml(d);
  if (!mir && estCab() && lieAuCabinet(d)) h += estProprietaireCab()
    ? `<div class="ccl-eqa">${fiBtn('Gérer l’équipe', 'cabconfier', { d }, { c: 'gray', sz: 'sm', icon: 'users' })}<p class="muted small">Chaque personne de l’équipe ouvre ce client, avec son rôle ; vos autres collaborateurs ne le voient pas.</p></div>`
    : `<p class="muted small">L’équipe donne l’accès à ce client : le propriétaire du cabinet la compose.</p>`;
  return h;
}
function lienFicheHtml(d, esp, mir) {
  if (mir || !estCab() || !lieAuCabinet(d)) return card('Espace Piliqi du client', esp);
  const O = origineDuLien(d), Au = autorisationsListe(d);
  const orig = ((ORIGINE_DU_LIEN[O.orig] || O.orig) + ', actif depuis le ' + fd(S.L[d].since) + (O.par ? ' · demandé par ' + O.par : '') + (O.rep ? ' · accepté par ' + O.rep : '')).replace(/\.?$/, '.');
  const aut = Au.length ? `<details class="ccl-aut"><summary>${esc(plur(Au.length, 'autorisation accordée', 'autorisations accordées'))} à votre cabinet</summary><ul>${Au.map(x => `<li>${esc(x)}</li>`).join('')}</ul></details>`
    : '<p class="muted small">Ce client n’accorde aucune autorisation sur les documents de ses établissements.</p>';
  return card('Lien avec le client', esp + `<p class="ccl-orig" data-origine-du-lien>${esc(orig)}</p>` + aut
    + (estProprietaireCab() ? `<div class="ccl-fin">${fiBtn('Mettre fin au lien', 'cabfinlien', { d }, { c: 'danger', sz: 'sm', icon: 'unlink' })}</div>` : ''));
}

/* « Gérer l'équipe » : un rôle par collaborateur, ou « Pas d'accès » ; remplace « Confier » */
A.cabconfier = ecrit('transition.cab', ds => {
  const d = ds.d;
  if (!estProprietaireCab()) return fiRefuse('Seul le propriétaire du cabinet compose l’équipe d’un client.');
  if (!lieAuCabinet(d)) return fiRefuse('Ce client n’est pas lié à votre cabinet.');
  const C = etatCab(), opts = [['', 'Pas d’accès']].concat(ROLES_CONFIABLES.map(k => [k, ROLE[k]]));
  const P = PROPRIETAIRE_CAB;
  const lignes = collaborateursNonRetires().map(c => {
    const dedans = (C.conf[c.id] || []).includes(d);
    return `<div class="ccl-mb" data-collaborateur="${c.id}">${avMembre({ per: c.per, n: c.n, role: 'acc' })}<div class="ccl-mbn"><b>${esc(c.n)}</b><small>${c.st === 'suspendu' ? 'Compte suspendu' : plur(confiesDe(c).length, 'client confié', 'clients confiés')}</small></div>${fx.sel('r_' + c.id, '', opts, { val: dedans ? roleDuCollaborateur(d, c) : '' }).replace('<select', `<select aria-label="${esc('Rôle de ' + c.n)}"`)}</div>`;
  }).join('');
  fiModal({ f: 'cabconfier', h: 'Équipe de ' + esc(rsClient(d)), hid: { d }, body: `<p class="fi-desc">Une personne de l’équipe ouvre ce client, avec son rôle ; vos autres collaborateurs ne le voient pas. Vous voyez tous les clients du cabinet.</p><div class="ccl-mbs"><div class="ccl-mb">${avMembre({ per: P, n: pname(P), role: 'ec' })}<div class="ccl-mbn"><b>${esc(pname(P))}</b><small>${esc(ROLE.ec)} · propriétaire du cabinet</small></div><span class="ccl-mbr">Tous les clients</span></div>${lignes}</div>` });
});
F.cabconfier = ecrit('transition.cab', f => {
  const d = fval(f, 'd'), C = etatCab();
  if (!estProprietaireCab() || !lieAuCabinet(d)) { closeModal(); return fiRefuse('Ce client n’est plus lié à votre cabinet.'); }
  C.roles = C.roles || {}; const R = C.roles[d] = C.roles[d] || {};
  for (const c of collaborateursNonRetires()) {
    const role = fval(f, 'r_' + c.id), avant = (C.conf[c.id] || []).slice(), dedans = avant.includes(d), ancien = dedans ? roleDuCollaborateur(d, c) : null;
    const apres = role ? [...new Set([...avant, d])] : avant.filter(x => x !== d);
    if (apres.length !== avant.length) { C.conf[c.id] = apres; audit('cab', 'Accès', 'Clients confiés à un collaborateur modifiés', { objet: c.n, avant: { clients: avant.map(rsClient).join(', ') || 'aucun' }, apres: { clients: apres.map(rsClient).join(', ') || 'aucun' } }); }
    if (role) { R[c.id] = role; if (dedans && ancien !== role) audit('cab', 'Accès', 'Rôle sur un client modifié', { objet: c.n + ' · ' + rsClient(d), avant: { role: ROLE[ancien] }, apres: { role: ROLE[role] } }); }
    else delete R[c.id];
  }
  closeModal(); render(); fiNotify('L’équipe de ce client est enregistrée.');
});

/* ------------------------------------------------------------------ les anciennes adresses (fiche, graphiques, charges, TVA d'un client) mènent au dossier */
function versLeDossier(r) {
  const t = { graph: 'syn', charges: 'charges', tva: 'tva' }[r.s] || 'fiche', nr = { v: 'dos', d: r.x, t };
  S.route[S.per] = nr;
  return viewCab(nr);
}
A.cabcharges = affichage(ds => {
  const f = filtresCh(ds.d);
  if (ds.vue === 'a_valider') { f.vue = 'a_valider'; f.ty = null; f.ym = null; }
  go({ v: 'dos', d: ds.d, t: 'charges' });
});
A.cabtva = affichage(ds => { S.scrollTo = 'credit-de-tva'; go({ v: 'dos', d: ds.d, t: 'tva' }); });

/* ------------------------------------------------------------------ « Clients » : la liste, qui ouvre le dossier */
const filtreClientsCab = () => (S.cclf = S.cclf || { q: '', f: 'tous' });
const FILTRES_CCL = [['tous', 'Tous'], ['lies', 'Reliés'], ['attente', 'En attente de liaison'], ['sans', 'Non reliés']];
const sansAccents = s => String(s || '').normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase();
function etatDuLien(d) {
  const L = S.L[d] || {};
  if (L.st === 'liee') return 'lies';
  return L.st === 'inv' || demandesRecues().some(x => x.d === d) ? 'attente' : 'sans';
}
function clientsDuCabinet() {
  return [...DLIST, ...NLIST()].filter(d => DOS[d] && dosVisible(d)).sort((a, b) => (DOS[a].court || DOS[a].nom).localeCompare(DOS[b].court || DOS[b].nom));
}
function lienDuClientHtml(d) {
  const L = S.L[d] || {}, D = DOS[d], rec = demandesRecues().find(x => x.d === d);
  if (L.st === 'liee') return `<span class="ccl-st ok">${hi('link', 14)}Relié</span><small>depuis le ${fd(L.since)}</small>${D.kind === 'is' && L.sh && !L.sh.banque ? '<small class="ccl-wa">Banque non partagée</small>' : ''}`;
  if (rec) return `<span class="ccl-st wa">Demande reçue</span><small>le ${fd(rec.at)}</small>`;
  if (L.st === 'inv') return `<span class="ccl-st in">Invitation envoyée</span><small>${ftime(L.invAt)}</small>`;
  return '<span class="ccl-st">Non relié</span><small>rien n’arrive au cabinet</small>';
}
function moisDuClientHtml(d) {
  const D = DOS[d];
  if (D.onb) { const st = onbSteps(d), n = st.filter(x => x.ok).length; return `<span class="ccl-m">${meter(n / st.length * 100)}<b>${n}/${st.length}</b></span><small>mise en place</small>`; }
  const A_ = avancement(d), L = S.L[d] || {};
  if (L.st !== 'liee' && !A_.pct) return '<span class="muted">—</span><small>sans liaison</small>';
  return `<span class="ccl-m">${meter(A_.pct)}<b>${Math.round(A_.pct)} %</b></span><small>de novembre traité</small>`;
}
function tvaDuClientHtml(d) {
  const D = DOS[d];
  if (D.onb) return '<span class="muted">—</span>';
  if (D.kind === 'bnc') return '<span>Exonérée</span><small>soins médicaux</small>';
  if (perOpen(d)) return `<span>${chip('T4 en cours', '')}</span><small>trimestrielle · CA3 en janvier</small>`;
  return `<span>${tvaChip(d)}</span><small>${D.tvaPer === 'T' ? 'trimestrielle' : 'mensuelle'} (CA3)</small>`;
}
function echeanceDuClientHtml(d) {
  let e = null;
  try { e = (echeances(d) || []).filter(x => x.st !== 'done').sort((a, b) => a.dt.localeCompare(b.dt))[0]; } catch (err) { e = null; }
  if (!e) return '<span class="muted">—</span>';
  const j = days(TODAY, e.dt);
  return `<span class="ccl-ech" title="${esc(e.ti)}"><b>${+e.dt.slice(8, 10)} ${MC[+e.dt.slice(5, 7) - 1]}</b> ${esc(e.ti)}</span><small>${j <= 0 ? 'aujourd’hui' : 'dans ' + plural(j, 'jour')}</small>`;
}
function equipeDuClientHtml(d) {
  const E = equipeDuDossier(d), D = DOS[d];
  return `<span class="ccl-av" title="${esc(E.map(m => m.n + ' (' + (ROLE[m.role] || ROLE.acc).toLowerCase() + ')').join(', '))}">${E.slice(0, 4).map(m => avMembre(m, 'sm')).join('')}${E.length > 4 ? `<span class="av sm av-x">+${E.length - 4}</span>` : ''}</span>${D.budget ? `<small>${NF1.format(D.temps || 0)} h sur ${D.budget} h</small>` : ''}`;
}
function ligneClientCab(d, q) {
  const D = DOS[d], r = esc(JSON.stringify(D.onb ? { v: 'dos', d, t: 'onb' } : { v: 'dos', d, t: 'syn' }));
  const cle = sansAccents([d, D.nom, D.court, D.siren, String(D.siren || '').replace(/\s/g, ''), villeClient(d), D.act, D.dir ? pname(D.dir) : '', D.dirn].filter(Boolean).join(' '));
  const vu = !q || q.split(/\s+/).every(w => cle.includes(w));
  return `<li class="ccl-r" data-a="go" data-r="${r}" data-client="${d}" data-lien="${etatDuLien(d)}" data-q="${esc(cle)}"${vu ? '' : ' hidden'}>
    <div class="ccl-id"><span class="dcode c-${D.color} ccl-code" aria-hidden="true">${d}</span><div class="ccl-nm"><button type="button" class="ccl-nom" data-a="go" data-r="${r}">${esc(D.nom)}</button><small title="${esc(D.act || '')}">${esc(D.act || '')}</small></div></div>
    <div class="ccl-c" data-l="Espace client">${lienDuClientHtml(d)}</div>
    <div class="ccl-c" data-l="Novembre">${moisDuClientHtml(d)}</div>
    <div class="ccl-c" data-l="TVA">${tvaDuClientHtml(d)}</div>
    <div class="ccl-c" data-l="Prochaine échéance">${echeanceDuClientHtml(d)}</div>
    <div class="ccl-c ccl-eq" data-l="Équipe">${equipeDuClientHtml(d)}</div>
    <span class="ccl-go" aria-hidden="true">${hi('chev', 18)}</span>
  </li>`;
}
function invitationsEtDemandesHtml() {
  const inv = invitationsVisibles(), env = demandesEnvoyeesCab(), rec = demandesRecues();
  const bloc = (titre, desc, L) => L.length ? `<div class="ccl-ib"><h4>${titre}</h4><p class="muted small">${desc}</p>${L.join('')}</div>` : '';
  const R = rec.map(x => `<div class="pg-ligne" data-demande-recue="${x.id}"><div><p class="pg-b">${esc(rsClient(x.d))} · SIREN ${esc(sirenClient(x.d))}${villeClient(x.d) ? ' · ' + esc(villeClient(x.d)) : ''}</p><p class="pg-gris">Reçue le ${fd(x.at)} · expire le ${fd(x.exp)}</p></div><div class="pg-btns">${fiBtn('Accepter', 'cabacc', { id: x.id }, { sz: 'sm', c: 'success' })}${fiBtn('Refuser', 'cabref', { id: x.id }, { sz: 'sm', c: 'danger' })}</div></div>`);
  const I_ = inv.map(i => `<div class="pg-ligne" data-invitation="${i.id}"><div><p class="pg-b">SIREN ${esc(i.siren)} · ${esc(i.email)}</p><p class="pg-gris">Envoyée le ${fd(i.at)} par ${esc(i.par)} · expire le ${fd(i.exp)} · ${esc(i.etat)}</p></div>${i.etat === 'Ouverte' ? fiBtn('Retirer', 'cabinvret', { id: i.id }, { sz: 'sm', c: 'danger' }) : ''}</div>`);
  const E_ = env.map(x => `<div class="pg-ligne" data-demande-envoyee="${x.id}"><div><p class="pg-b">SIREN ${esc(x.siren)}</p><p class="pg-gris">Envoyée le ${fd(x.at)} · ${x.etat === 'En cours' ? 'expire le ' + fd(x.exp) + ' · En cours' : esc(x.etat) + ' le ' + fd(x.fin)}</p></div>${x.etat === 'En cours' ? fiBtn('Retirer', 'cabdemret', { id: x.id }, { sz: 'sm', c: 'danger' }) : ''}</div>`);
  const corps = bloc('Demandes reçues des clients', 'Les entreprises qui ont désigné votre cabinet. Une demande sans réponse expire après 7 jours.', R)
    + bloc('Invitations envoyées', 'Les entreprises pas encore inscrites que votre cabinet a invitées. Une invitation close disparaît 48 heures après sa fin, une invitation refusée 7 jours après.', I_)
    + bloc('Demandes de rattachement envoyées', 'Les SIREN déjà inscrits que votre cabinet a invités : leur propriétaire répond dans son espace. Vous n’en voyez que le SIREN tant que le lien n’est pas actif. Une demande refusée, retirée ou expirée reste ici 7 jours.', E_);
  return fiSec(`${hi('mail', 24)} Invitations et demandes`, corps || '<p class="pg-gris">Aucune invitation ni demande en cours.</p>', { id: 'invitations-et-demandes', cls: 'ccl-inv' });
}
function pgClientsCab(r = {}) {
  const F_ = filtreClientsCab(), prop = estProprietaireCab(), tous = clientsDuCabinet(), q = sansAccents(F_.q.trim());
  const L = tous.filter(d => F_.f === 'tous' || etatDuLien(d) === F_.f);
  const filtres = `<div class="ccl-f" role="group" aria-label="Afficher">${FILTRES_CCL.map(([k, l]) => `<button type="button" class="pc-mois-b${F_.f === k ? ' on' : ''}" data-a="cclf" data-f="${k}" aria-pressed="${F_.f === k}">${l}</button>`).join('')}</div>`;
  const rech = `<label class="ccl-q">${hi('search', 18)}<input type="search" data-i="cclq" value="${esc(F_.q)}" placeholder="Nom, code, SIREN, ville, dirigeant" aria-label="Rechercher un client"></label>`;
  const tete = `<div class="ccl-h" aria-hidden="true"><span>Client</span><span>Espace client</span><span>Novembre</span><span>TVA</span><span>Prochaine échéance</span><span>Équipe</span><span></span></div>`;
  const rien = !tous.length ? (prop ? 'Aucun client pour le moment : créez-en un, ou invitez-le par son SIREN.' : 'Le propriétaire du cabinet compose l’équipe de chaque client : les vôtres apparaîtront ici.') : 'Aucun client dans ce filtre.';
  const lignes = L.map(d => ligneClientCab(d, q)), visibles = L.filter(d => !q || q.split(/\s+/).every(w => sansAccents([d, DOS[d].nom, DOS[d].court, DOS[d].siren, String(DOS[d].siren || '').replace(/\s/g, ''), villeClient(d), DOS[d].act, DOS[d].dir ? pname(DOS[d].dir) : '', DOS[d].dirn].filter(Boolean).join(' ')).includes(w))).length;
  const liste = L.length ? `<ul class="ccl-l" data-liste-des-clients>${lignes.join('')}</ul><p class="ccl-vide" data-ccl-vide${visibles ? ' hidden' : ''}>Aucun client ne correspond à « ${esc(F_.q)} ».</p>` : `<p class="ccl-vide">${rien}</p>`;
  let h = fiSec('', `<div class="ccl-bar">${rech}${filtres}</div><div class="ccl">${L.length ? tete : ''}${liste}</div>`, { cls: 'ccl-sec' });
  if (prop) h += invitationsEtDemandesHtml();
  if (r.inv) S.scrollTo = 'invitations-et-demandes';
  const acts = (can('invite', 1) ? fiBtn('Nouveau client', 'newcli', {}, { icon: 'plus' }) : '') + (prop ? fiBtn('Inviter par SIREN', 'cabinviter', {}, { c: 'gray', icon: 'send' }) : '');
  return fiPage('Clients', h, {
    pre: fiProp('<b>Écran repensé</b> : la liste des clients ouvre directement le dossier, où se trouve tout le reste (synthèse, fiche, pièces, charges, banque, TVA). Plus de fiche client à part.'),
    sub: esc(plur(tous.length, prop ? 'client suivi par le cabinet' : 'client dans votre équipe', prop ? 'clients suivis par le cabinet' : 'clients dans votre équipe')) + ' · un clic ouvre le dossier.',
    acts,
  });
}
A.cclf = affichage(ds => { filtreClientsCab().f = ds.f; render(); });
I.cclq = affichage(el => {
  const F_ = filtreClientsCab(); F_.q = el.value;
  const q = sansAccents(el.value.trim()); let n = 0;
  document.querySelectorAll('[data-liste-des-clients] [data-client]').forEach(li => { const ok = !q || q.split(/\s+/).every(w => li.dataset.q.includes(w)); li.hidden = !ok; if (ok) n++; });
  const v = document.querySelector('[data-ccl-vide]'); if (v) { v.hidden = n > 0; v.textContent = 'Aucun client ne correspond à « ' + el.value + ' ».'; }
});
