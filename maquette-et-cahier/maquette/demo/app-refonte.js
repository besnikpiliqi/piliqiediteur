'use strict';
/* ==================================================================
   REFONTE · vague 1 : le socle commun à tous les écrans de PILIQI
   Rien n'est retiré : chaque écran garde ses colonnes, ses boutons, ses
   filtres et ses droits. Ce fichier ajoute, partout à la fois :
   - les tableaux : montants alignés à droite et jamais coupés, tri d'un
     clic sur l'en-tête (texte, montant, date), ligne entière cliquable
     quand elle a « Afficher », « Voir », « Ouvrir » ou « Modifier » ;
   - la recherche d'un tableau : le nombre de résultats se met à jour,
     un message quand rien ne correspond, « / » pour y aller ;
   - le clavier : « / » cherche dans la liste, « N » lance l'action
     principale de la page (Nouvelle facture, Nouveau devis…), Échap ferme ;
   - le tableau de bord : chaque ligne d'« À faire » se clique en entier.
   ================================================================== */

/* ------------------------------------------------------------------ les montants et les nombres d'un tableau */
const RX_NOMBRE = /^[−–-]?\s*[\d   .]+(,\d+)?\s*(€|%|Go)?$/;
const RX_DATE = /^(\d{2})\/(\d{2})\/(\d{4})/;
const cellTexte = td => (td ? td.textContent : '').replace(/\s+/g, ' ').trim();
function colonnesNumeriques(table) {
  const lignes = [...table.tBodies[0]?.rows || []].filter(tr => !tr.hidden);
  const nb = table.tHead?.rows[0]?.cells.length || 0;
  for (let i = 0; i < nb; i++) {
    const th = table.tHead.rows[0].cells[i];
    if (!th || th.classList.contains('num') || th.querySelector('.sr')) continue;
    const vals = lignes.map(tr => tr.cells[i]).filter(Boolean).map(td => (td.querySelector('.ds, small') ? td.firstChild?.textContent || '' : td.textContent).replace(/\s+/g, ' ').trim()).filter(v => v && v !== '—');
    if (vals.length && vals.filter(v => RX_NOMBRE.test(v) && /\d/.test(v)).length / vals.length >= .8) {
      th.classList.add('num', 'rf-auto');
      lignes.forEach(tr => tr.cells[i] && tr.cells[i].classList.add('num', 'rf-auto'));
    }
  }
}

/* ------------------------------------------------------------------ tri d'un tableau d'un clic sur son en-tête */
const triable = table => {
  const tb = table.tBodies[0], nb = table.tHead?.rows[0]?.cells.length || 0;
  if (!tb || tb.rows.length < 2 || !nb) return false;
  return [...tb.rows].every(tr => tr.cells.length === nb && ![...tr.cells].some(td => td.colSpan > 1));
};
function cleDeTri(td) {
  const t = cellTexte(td);
  if (!t || t === '—') return { v: null };
  const d = t.match(RX_DATE);
  if (d) return { v: +(d[3] + d[2] + d[1]) };
  const premier = t.split(' ').slice(0, 6).join(' ');
  if (/\d/.test(premier) && RX_NOMBRE.test(premier.replace(/\s*(€|%).*$/, '$1'))) {
    const n = parseFloat(premier.replace(/[^\d,−–-]/g, '').replace(',', '.').replace(/[−–]/, '-'));
    if (!isNaN(n)) return { v: n };
  }
  return { v: t.toLowerCase() };
}
function trierTableau(th) {
  const table = th.closest('table'), tb = table.tBodies[0], i = th.cellIndex;
  const sens = th.getAttribute('aria-sort') === 'ascending' ? 'descending' : 'ascending';
  table.querySelectorAll('thead th[aria-sort]').forEach(x => x.removeAttribute('aria-sort'));
  th.setAttribute('aria-sort', sens);
  const k = sens === 'ascending' ? 1 : -1;
  const L = [...tb.rows].map((tr, n) => ({ tr, n, c: cleDeTri(tr.cells[i]) }));
  L.sort((a, b) => {
    if (a.c.v == null && b.c.v == null) return a.n - b.n;
    if (a.c.v == null) return 1;
    if (b.c.v == null) return -1;
    const r = typeof a.c.v === 'number' && typeof b.c.v === 'number' ? a.c.v - b.c.v : String(a.c.v).localeCompare(String(b.c.v), 'fr', { numeric: true });
    return r * k || a.n - b.n;
  });
  L.forEach(x => tb.appendChild(x.tr));
}
function preparerTri(table) {
  if (!triable(table)) return;
  [...table.tHead.rows[0].cells].forEach(th => {
    const brut = th.children.length === 0 || [...th.children].every(c => c.tagName === 'SUP' || c.tagName === 'SMALL');
    if (!brut || !th.textContent.trim() || /↕|↑|↓/.test(th.textContent)) return;
    th.classList.add('rf-tri'); th.tabIndex = 0; th.title = 'Trier';
  });
}

/* ------------------------------------------------------------------ une ligne se clique en entier quand elle s'ouvre */
const RX_OUVRIR = /^(Afficher|Voir|Ouvrir|Modifier|Consulter|Détail|Détails)\b/;
const actionDOuverture = tr => [...tr.querySelectorAll('.ra [data-a], td:last-child [data-a]')].find(b => RX_OUVRIR.test(b.textContent.trim()) && !b.disabled);
function preparerLignes(root) {
  root.querySelectorAll('.fi-ta tbody tr').forEach(tr => { if (actionDOuverture(tr)) tr.classList.add('rf-clic'); });
  root.querySelectorAll('.pg-afaire li').forEach(li => { if (li.querySelector('[data-a="go"]')) li.classList.add('rf-clic'); });
}
ecouter(document, 'click', aiguillage(e => {
  if (e.defaultPrevented || e.button !== 0) return;
  const th = e.target.closest('.fi-ta thead th.rf-tri');
  if (th) { trierTableau(th); return; }
  const ligne = e.target.closest('.fi-ta tbody tr.rf-clic, .pg-afaire li.rf-clic');
  if (!ligne || e.target.closest('button, a, input, select, textarea, label, summary, details, [data-a], [data-c]')) return;
  if (getSelection && String(getSelection()).length) return;
  const b = ligne.tagName === 'LI' ? ligne.querySelector('[data-a="go"]') : actionDOuverture(ligne);
  if (b) b.click();
}));
ecouter(document, 'keydown', affichage(e => {
  const th = e.target.closest && e.target.closest('.fi-ta thead th.rf-tri');
  if (th && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); trierTableau(th); }
}));

/* ------------------------------------------------------------------ la recherche d'un tableau : nombre de résultats, message quand rien ne correspond */
const rechercheAvantRefonte = I.fisearch;
I.fisearch = affichage(el => {
  rechercheAvantRefonte(el);
  const ta = el.closest('.fi-ta'); if (!ta) return;
  const L = [...ta.querySelectorAll('tbody tr')], vus = L.filter(tr => !tr.hidden).length, q = el.value.trim();
  const ft = ta.querySelector('.ft > span');
  if (ft) { if (ft.dataset.avant == null) ft.dataset.avant = ft.textContent; ft.textContent = q ? `${plur(vus, 'résultat', 'résultats')} sur ${L.length}` : ft.dataset.avant; }
  let vide = ta.querySelector('.rf-vide');
  if (q && !vus) {
    if (!vide) { vide = document.createElement('div'); vide.className = 'rf-vide'; ta.querySelector('.tw')?.after(vide); }
    vide.innerHTML = `${hi('search', 20)}<span>Aucun résultat pour « ${esc(q)} ».</span><button type="button" class="fi-lk" data-a="rfeff">Effacer la recherche</button>`;
  } else if (vide) vide.remove();
});
A.rfeff = affichage((ds, el) => { const ta = el.closest('.fi-ta'), inp = ta && ta.querySelector('[data-i="fisearch"]'); if (inp) { inp.value = ''; I.fisearch(inp); inp.focus(); } });

/* ------------------------------------------------------------------ le clavier : « / » cherche, « N » crée, Échap ferme */
const enSaisie = t => t && (t.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName));
ecouter(document, 'keydown', aiguillage(e => {
  if (e.ctrlKey || e.metaKey || e.altKey || enSaisie(e.target)) return;
  const modal = document.querySelector('#modal .ov');
  if (modal) return;
  if (e.key === '/') {
    const inp = document.querySelector('#main .fi-ta [data-i="fisearch"], #main input[type="search"]');
    if (inp) { e.preventDefault(); inp.focus(); inp.select && inp.select(); }
  } else if (e.key === 'n' || e.key === 'N') {
    const b = actionPrincipale();
    if (b) { e.preventDefault(); b.click(); }
  }
}));
function actionPrincipale() {
  return [...document.querySelectorAll('#main .fi-hd .acts .fi-btn')].find(b => !b.disabled && !b.classList.contains('gray') && /^(Nouvel|Nouvelle|Nouveau|Créer|Ajouter)\b/.test(b.textContent.trim()));
}
function marquerActionPrincipale(root) {
  const b = actionPrincipale(); if (!b || b.querySelector('.rf-kbd')) return;
  b.insertAdjacentHTML('beforeend', '<kbd class="rf-kbd" aria-hidden="true">N</kbd>');
  b.setAttribute('aria-keyshortcuts', 'N');
}
function marquerRecherche(root) {
  root.querySelectorAll('.fi-ta .srch').forEach(s => { if (!s.querySelector('.rf-kbd')) { s.insertAdjacentHTML('beforeend', '<kbd class="rf-kbd" aria-hidden="true">/</kbd>'); s.querySelector('input')?.setAttribute('aria-keyshortcuts', '/'); } });
}

/* ------------------------------------------------------------------ après chaque rendu */
function apresRenduRefonte() {
  const root = document.getElementById('main'); if (!root) return;
  root.querySelectorAll('.fi-ta table').forEach(t => { colonnesNumeriques(t); preparerTri(t); });
  preparerLignes(root);
  marquerActionPrincipale(root);
  marquerRecherche(root);
}
const renderAvantRefonte = render;
render = function (...a) { renderAvantRefonte(...a); try { apresRenduRefonte(); } catch (e) { console.warn('refonte', e); } };
