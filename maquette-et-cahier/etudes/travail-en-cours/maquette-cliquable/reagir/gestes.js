  // Gestes d'affichage (option a, décision du 20/12/2026) : chaque geste qui ne change que l'affichage réagit sur son écran,
  // sans rien enregistrer ; une fenêtre se ferme sur place et montre la page dessous.
  var TITRES_MOTEUR = { 'Hors de cette partie': 1, 'Écran à dessiner': 1, 'Geste d’affichage : pas d’écran propre': 1, 'Bouton désactivé dans le dessin': 1, 'À décider': 1, 'Autre exemple : le même écran, dessiné pour une autre société, un autre compte ou d’autres données': 1 };
  function nettoyer(){ D.querySelectorAll('[title]').forEach(function(x){ if (TITRES_MOTEUR[x.getAttribute('title')]) x.removeAttribute('title'); }); }
  function texte(x){ return ((x.getAttribute('aria-label') || '') + ' ' + (x.textContent || '')).replace(/\s+/g, ' ').trim(); }
  function info(g, t){
    var v = D.getElementById('qr-info');
    if (v){ var meme = v._g === g; if (v._g) v._g.setAttribute('aria-expanded', 'false'); v.remove(); if (meme) return; }
    if (!g || !t) return;
    v = el('div', '', t); v.id = 'qr-info'; v.setAttribute('role', 'tooltip'); v._g = g; (D.body || D.documentElement).appendChild(v);
    var r = g.getBoundingClientRect(), w = v.offsetWidth, x = Math.min(Math.max(16, r.left + window.scrollX), window.scrollX + innerWidth - w - 16);
    v.style.left = x + 'px'; v.style.top = (r.bottom + window.scrollY + 8) + 'px'; g.setAttribute('aria-expanded', 'true');
  }
  function fermerFenetre(o){
    var r = o.closest('.pile-m__voile') || o, h;
    while (r.parentElement && (h = r.parentElement.closest('.voile,.ov,.pile-m__voile'))) r = h;
    r.hidden = true; r.classList.add('qr-ferme');
    var m = r.closest('.modal-fige'); if (m) m.classList.remove('modal-fige');
    D.querySelectorAll('[inert]').forEach(function(x){ x.removeAttribute('inert'); });
  }
  function signature(g){
    var s = g.tagName.toLowerCase(), a = g.getAttribute('data-a'), r = g.getAttribute('role');
    if (a) s += '[data-a="' + a + '"]'; if (r) s += '[role="' + r + '"]';
    if (g.hasAttribute('aria-pressed')) s += '[aria-pressed]'; else if (g.hasAttribute('aria-selected')) s += '[aria-selected]';
    var c0 = Array.prototype.filter.call(g.classList, function(c){ return !classeActive(c) && !/^essai-/.test(c); })[0];
    if (c0 && !a) s += '.' + (window.CSS && CSS.escape ? CSS.escape(c0) : c0);
    return s;
  }
  function groupeDe(g){
    var sig = signature(g), p = g.parentElement;
    for (var k = 0; p && k < 4; k++, p = p.parentElement){ var l = Array.prototype.slice.call(p.querySelectorAll(sig)); if (l.length > 1) return l; }
    return [g];
  }
  var ACTIF = /^(on|actif|active|is-active|courant|selected|sel)$|--(actif|active|on|courant|selected)$|-on$/;
  function classeActive(c){ return ACTIF.test(c); }
  function estActif(x){ return x.getAttribute('aria-pressed') === 'true' || x.getAttribute('aria-selected') === 'true' || x.hasAttribute('aria-current') || Array.prototype.some.call(x.classList, classeActive); }
  function activer(g, l){
    var act = l.filter(estActif), ina = l.filter(function(x){ return !estActif(x); }), cl = [];
    if (act.indexOf(g) >= 0 && act.length === 1) return;
    if (act.length){
      Array.prototype.forEach.call(act[0].classList, function(c){
        if (!ina.some(function(x){ return x.classList.contains(c); }) && act.every(function(x){ return x.classList.contains(c); })) cl.push(c); });
    }
    var cur = act.length ? act[0].getAttribute('aria-current') : null;
    l.forEach(function(x){
      cl.forEach(function(c){ x.classList.remove(c); });
      if (x.hasAttribute('aria-pressed')) x.setAttribute('aria-pressed', 'false');
      if (x.hasAttribute('aria-selected')) x.setAttribute('aria-selected', 'false');
      if (x.hasAttribute('aria-current')) x.removeAttribute('aria-current');
      var pc = x.getAttribute('aria-controls'), pn = pc && D.getElementById(pc); if (pn && x !== g) pn.hidden = true;
    });
    cl.forEach(function(c){ g.classList.add(c); });
    if (!cl.length) g.classList.add('on');
    if (g.hasAttribute('aria-pressed')) g.setAttribute('aria-pressed', 'true');
    if (g.hasAttribute('aria-selected') || g.getAttribute('role') === 'tab') g.setAttribute('aria-selected', 'true');
    if (cur) g.setAttribute('aria-current', cur);
    var gc = g.getAttribute('aria-controls'), gp = gc && D.getElementById(gc); if (gp) gp.hidden = false;
  }
  function nombre(t){ var u = t.replace(/[\s\u00a0\u202f]/g, '').replace(/[€%]/g, '').replace('−', '-'); return /^[-+]?\d+(?:[.,]\d+)?$/.test(u) ? parseFloat(u.replace(',', '.')) : null; }
  function trier(g){
    var th = g.closest('th'), tb = g.closest('table'); if (!th || !tb || !tb.tBodies[0]) return false;
    var cells = Array.prototype.slice.call(th.parentElement.children), i = cells.indexOf(th);
    var sens = th.getAttribute('aria-sort') === 'ascending' ? 'descending' : 'ascending';
    cells.forEach(function(c){ if (c === th) return; if (c.hasAttribute('aria-sort')) c.setAttribute('aria-sort', 'none');
      var b = c.querySelector('button'); if (b){ b.classList.remove('on'); var f = b.querySelector('span[aria-hidden]'); if (f) f.textContent = '↕'; } });
    th.setAttribute('aria-sort', sens); g.classList.add('on'); var f = g.querySelector('span[aria-hidden]'); if (f) f.textContent = sens === 'ascending' ? '↑' : '↓';
    var rows = Array.prototype.slice.call(tb.tBodies[0].rows).filter(function(r){ return r.cells.length > i; });
    function cle(r){ return (r.cells[i].textContent || '').replace(/\s+/g, ' ').trim(); }
    rows.sort(function(a, b){ var x = cle(a), y = cle(b), nx = nombre(x), ny = nombre(y);
      var c = (nx != null && ny != null) ? nx - ny : x.localeCompare(y, 'fr', { numeric: true, sensitivity: 'base' }); return sens === 'ascending' ? c : -c; });
    rows.forEach(function(r){ tb.tBodies[0].appendChild(r); });
    return true;
  }
  var LIGNE = 'tbody>tr,.pg-row,li,[class*="ligne"]:not(button):not(a),[class*="palier"]:not(button):not(a),[class*="-row"]:not(button):not(a)';
  function retirerLigne(g){
    var r = g.closest(LIGNE);
    if (!r && g.parentElement && g.parentElement.querySelector('input,select,textarea') && !g.parentElement.matches('form,section,main,body,.fenetre,.voile,.ov')) r = g.parentElement;
    if (!r || r.offsetHeight > 560 || r.matches('main,body,form,section')) return false;
    r.remove(); return true;
  }
  function ajouterLigne(g){
    for (var a = g.parentElement, k = 0; a && k < 5; a = a.parentElement, k++){
      var l = Array.prototype.filter.call(a.querySelectorAll(LIGNE), function(x){ return !x.contains(g) && (x.compareDocumentPosition(g) & 4) && x.offsetHeight > 0 && x.offsetHeight < 260; });
      if (l.length){
        var d = l[l.length - 1], c = d.cloneNode(true);
        c.querySelectorAll('input:not([type=checkbox]):not([type=radio]),textarea').forEach(function(x){ x.value = ''; x.setAttribute('value', ''); });
        c.querySelectorAll('[id]').forEach(function(x){ x.removeAttribute('id'); });
        d.parentElement.insertBefore(c, d.nextSibling);
        var f = c.querySelector('input:not([type=checkbox]):not([type=radio]),textarea,select'); if (f) try { f.focus({ preventScroll: false }); } catch (e) {}
        return true;
      }
    }
    var pr = g.previousElementSibling, pp = pr && pr.previousElementSibling;
    if (pr && pp && /^(retirer|supprimer)/i.test(texte(pr))){ var c1 = pp.cloneNode(true), c2 = pr.cloneNode(true);
      c1.querySelectorAll('input').forEach(function(x){ x.value = ''; x.setAttribute('value', ''); }); if (c1.matches('input')){ c1.value = ''; c1.setAttribute('value', ''); }
      g.parentElement.insertBefore(c1, g); g.parentElement.insertBefore(c2, g); return true; }
    return false;
  }
  function chiffres(g){
    var s = g.closest('section,.pg-carte,article,.carte') || g.parentElement, vu = s.querySelector('.qr-chiffres');
    if (vu){ vu.remove(); g.textContent = 'Voir les chiffres'; return true; }
    var t = Array.prototype.map.call(s.querySelectorAll('svg title'), function(x){ return x.textContent.trim(); }).filter(Boolean);
    if (!t.length) return false;
    var tb = el('table', 'qr-chiffres'); tb.style.cssText = 'width:100%;border-collapse:collapse;margin-top:10px;font-size:13px';
    t.forEach(function(x){ var m = x.split(/\s*:\s*/), tr = el('tr'); var a = el('td', '', m[0]), b = el('td', '', m.slice(1).join(' : '));
      a.style.cssText = b.style.cssText = 'padding:4px 6px;border-bottom:1px solid rgba(127,127,127,.25)'; b.style.textAlign = 'right'; b.style.whiteSpace = 'nowrap';
      tr.appendChild(a); tr.appendChild(b); tb.appendChild(tr); });
    g.parentElement.insertBefore(tb, g.nextSibling); g.textContent = 'Masquer les chiffres'; return true;
  }
  function toutCocher(g, v){
    var c = g.closest('section,form,.cx-card,main') || D.body;
    c.querySelectorAll('input[type=checkbox]').forEach(function(x){ if (!x.disabled) x.checked = v; });
    return true;
  }
  function colonnes(g){
    var tb = null;
    for (var a = g.parentElement, k = 0; a && k < 6 && !tb; a = a.parentElement, k++) tb = a.querySelector('table');
    if (!tb || !tb.tHead) return false;
    info(null);
    var v = el('div'); v.id = 'qr-info'; v._g = g; v.setAttribute('role', 'dialog'); v.setAttribute('aria-label', 'Colonnes');
    var ths = Array.prototype.slice.call(tb.tHead.rows[0].cells);
    ths.forEach(function(th, i){
      var t = (th.textContent || '').replace(/[↑↓↕]/g, '').replace(/\s+/g, ' ').trim(); if (!t) return;
      var lb = el('label'), cb = el('input'); cb.type = 'checkbox'; cb.checked = th.style.display !== 'none';
      lb.style.cssText = 'display:flex;gap:8px;align-items:center;padding:3px 0;cursor:pointer';
      cb.addEventListener('change', function(){ var vis = cb.checked ? '' : 'none';
        Array.prototype.forEach.call(tb.rows, function(r){ if (r.cells[i]) r.cells[i].style.display = vis; }); });
      lb.appendChild(cb); lb.appendChild(el('span', '', t)); v.appendChild(lb);
    });
    (D.body || D.documentElement).appendChild(v);
    var r = g.getBoundingClientRect(), w = v.offsetWidth, x = Math.min(Math.max(16, r.left + window.scrollX), window.scrollX + innerWidth - w - 16);
    v.style.left = x + 'px'; v.style.top = (r.bottom + window.scrollY + 8) + 'px'; g.setAttribute('aria-expanded', 'true');
    return true;
  }
  var REF_ENTETE = {
    umenu: { etab: 'E26.1-menu-du-compte-etablissement-ouvert', soc: 'E26.2-menu-du-compte-societe-ouvert', r6: 'F26.20-menu-du-compte-panneau-proprietaire', r7: 'F26.20-menu-du-compte-panneau-administrateur', cab: 'R26.1-menu-du-compte-du-cabinet-ouvert' },
    notifs: { etab: 'N26.5-carte-de-notification-etablissement-trois-cartes', soc: 'N26.5-carte-de-notification-societe-une-carte', cab: 'R26.2-carte-de-notification-cabinet-trois-cartes' },
    palette: { etab: 'E26.11-palette-ouverte' }
  };
  function fermerEntete(){ var o = D.querySelector('.qr-entete'); if (!o) return null; var s = o._s; if (o._g) o._g.setAttribute('aria-expanded', 'false'); o.remove(); return s; }
  var RE_SORTE = { umenu: /menu-du-compte|menu-compte/, notifs: /^(?!.*(ouverture|session|bandeau)).*(cloche|notification)/, palette: /palette/ };
  function sourceEntete(doc, sorte){ return sorte === 'palette' ? doc.querySelector('.ov') : (sorte === 'notifs' ? doc.querySelector('.p26-pile') : doc.getElementById('pop')); }
  function chargerEntete(srcs, sorte){
    var s0 = srcs[0];
    if (!s0) return Promise.reject(new Error('page'));
    return manifeste().then(function(m){ var i = m.idx[s0.nn] && m.idx[s0.nn][s0.nom]; if (i == null) throw new Error('page'); return partie(s0.nn).then(function(p){ return p[i]; }); })
      .then(function(h){ var doc = new DOMParser().parseFromString(h || '', 'text/html'), src = sourceEntete(doc, sorte); if (!src) throw new Error('vide'); return { src: src, nn: s0.nn }; })
      .catch(function(){ return chargerEntete(srcs.slice(1), sorte); });
  }
  function entete(g, sorte){
    var refs = REF_ENTETE[sorte]; if (!refs || !cur) return false;
    var deja = fermerEntete(); if (deja === sorte) return true;
    var meta = MAN && MAN.parties[cur.nn] && MAN.parties[cur.nn].pages[cur.i];
    var n = +String((meta && meta[3]) || roleCourant || '').replace(/\D/g, '') || 8;
    var cle = (n >= 11 && n !== 13) ? 'cab' : (n === 1 ? 'soc' : (n <= 5 ? 'autre' : (refs['r' + n] ? 'r' + n : 'etab')));
    var nom = refs[cle] || ((cle === 'r6' || cle === 'r7') ? refs.etab : null);
    var pc = cheminDe(g.getAttribute('href'), cur.nn), srcs = [];
    if (pc && RE_SORTE[sorte].test(pc.nom)) srcs.push(pc);
    if (nom) srcs.push({ nn: '26', nom: nom });
    if (!srcs.length){ if (deja) return true; return false; }
    var ici = cur;
    chargerEntete(srcs, sorte).then(function(r){
      if (cur !== ici) return;
      var src = r.src;
      src.querySelectorAll('a[href]').forEach(function(a){ var x = a.getAttribute('href'); if (/^[^\/#?:]+\.html$/.test(x) && r.nn !== ici.nn) a.setAttribute('href', '../' + r.nn + '/' + x); });
      src.querySelectorAll('.p26-nt .x, [data-a="mclose"]').forEach(function(x){ x.removeAttribute('href'); x.setAttribute('data-essai', 'affichage'); x.setAttribute('role', 'button'); });
      src.querySelectorAll('.temps').forEach(function(x){ x.remove(); });
      var o = D.importNode(src, true);
      if (sorte === 'umenu'){
        var w = g.querySelector('.who-t'), ph = o.querySelector('.pop-h');
        if (w && ph){ var b = w.querySelector('b'), sm = w.querySelector('small'), ps = ph.querySelector('small');
          if (b){ ph.firstChild && ph.firstChild.nodeType === 3 ? ph.firstChild.nodeValue = b.textContent : ph.insertBefore(D.createTextNode(b.textContent), ph.firstChild); }
          if (sm && ps) ps.textContent = sm.textContent; }
      }
      o.classList.add('qr-entete'); o.hidden = false; o.classList.remove('qr-ferme'); o._s = sorte; o._g = g;
      var app = D.getElementById('app'); (sorte === 'palette' ? (D.body || D.documentElement) : (app || D.body || D.documentElement)).appendChild(o);
      var rg = g.getBoundingClientRect();
      if (sorte === 'umenu'){ o.style.top = Math.round(rg.bottom + 8) + 'px'; o.style.right = Math.max(12, Math.round(innerWidth - rg.right)) + 'px'; o.style.left = 'auto'; }
      else if (sorte === 'notifs' && app){ o.style.top = Math.round(rg.bottom - app.getBoundingClientRect().top + 8) + 'px'; }
      g.setAttribute('aria-expanded', 'true'); nettoyer();
      var q = o.querySelector('input'); if (q) q.focus();
    }).catch(function(){ bulle('Cet écran n’a pas pu s’ouvrir.', 2400); });
    return true;
  }
  D.addEventListener('keydown', function(e){
    if (e.key === 'Escape'){ if (fermerEntete()) return; var vi = D.getElementById('qr-info'); if (vi) info(null); return; }
    if ((e.ctrlKey || e.metaKey) && (e.key === 'k' || e.key === 'K')){ var p = D.querySelector('[data-a="palette"]'); if (p){ e.preventDefault(); p.click(); } }
  });
  function enteteClic(t, e){
    var g = t.closest('[data-a="umenu"],[data-a="notifs"],[data-a="palette"]');
    if (!g || g.closest('.qr-entete') || !g.closest('header,.topbar,.fi-top,.hdr')) return false;
    e.preventDefault(); return entete(g, g.getAttribute('data-a'));
  }
  // Menu « ⋯ » d'une ligne : les actions de la fiche de cette ligne (dessinée pour le même compte), sinon le menu de la page
  function cheminDe(h, nn){ var m = /^(?:\.\.\/([^\/]+)\/)?([^\/#?]+)\.html$/.exec(h || ''); return m ? { nn: m[1] || nn, nom: m[2] } : null; }
  function lienFiche(row, g, nn){
    var ls = Array.prototype.filter.call(row.querySelectorAll('a[href]'), function(a){ return a !== g && cheminDe(a.getAttribute('href'), nn); });
    function pr(f){ return ls.filter(f)[0]; }
    return pr(function(a){ return /^voir\b/i.test(texte(a)); }) || pr(function(a){ return /fiche/i.test(a.getAttribute('href')); }) || pr(function(a){ return !/^modifier\b/i.test(texte(a)); }) || null;
  }
  function montrerMenu(g, items, nnSrc){
    var o = el('div', 'qr-entete qr-menu'); o.setAttribute('role', 'menu'); o._s = 'ligne'; o._g = g;
    items.forEach(function(x){
      var c = D.importNode(x, true);
      c.className = /archiver|anonymiser|supprimer|retirer/i.test(texte(x)) ? 'danger' : ''; c.setAttribute('role', 'menuitem');
      if (c.tagName === 'A'){ var h = c.getAttribute('href') || ''; if (nnSrc !== cur.nn && /^[^\/#?:]+\.html$/.test(h)) c.setAttribute('href', '../' + nnSrc + '/' + h); }
      o.appendChild(c);
    });
    (D.body || D.documentElement).appendChild(o);
    var r = g.getBoundingClientRect(), w = o.offsetWidth;
    o.style.left = Math.max(scrollX + 12, Math.min(scrollX + innerWidth - w - 12, r.right + scrollX - w)) + 'px';
    o.style.top = (r.bottom + scrollY + 6) + 'px';
    g.setAttribute('aria-expanded', 'true'); nettoyer();
  }
  function menuLigne(g){
    var deja = D.querySelector('.qr-menu'); if (deja && deja._g === g){ fermerEntete(); return true; }
    fermerEntete(); info(null);
    if (!cur) return true;
    var ici = cur, row = g.closest('tbody>tr,.pg-row,li,article,[class*="-row"],[class*="carte"]');
    var lien = row && g.getAttribute('data-a') !== 'clmenu2' ? lienFiche(row, g, ici.nn) : null;
    if (!lien){
      var its = g.getAttribute('data-a') === 'clmenu2' || !row ? Array.prototype.filter.call(D.querySelectorAll('.menu-gestes__liste [role="menuitem"]'), function(x){ return !x.closest('.qr-menu'); }) : [];
      if (!its.length){ bulle('Cet écran n’est pas encore dessiné.', 2400); return true; }
      montrerMenu(g, its, ici.nn); return true;
    }
    var p = cheminDe(lien.getAttribute('href'), ici.nn);
    manifeste().then(function(m){ var i = m.idx[p.nn] && m.idx[p.nn][p.nom]; if (i == null) throw new Error('page'); return partie(p.nn).then(function(ps){ return ps[i]; }); }).then(function(h){
      if (cur !== ici || h == null) return;
      var doc = new DOMParser().parseFromString(h, 'text/html'), vu = {}, l = [];
      var its = Array.prototype.slice.call(doc.querySelectorAll('[data-a="clvente"]')).concat(Array.prototype.slice.call(doc.querySelectorAll('.menu-gestes__liste [role="menuitem"]')));
      its.forEach(function(x){ var k = texte(x); if (k && !vu[k]){ vu[k] = 1; l.push(x); } });
      if (!l.length){ bulle('Cet écran n’est pas encore dessiné.', 2400); return; }
      montrerMenu(g, l, p.nn);
    }).catch(function(){ bulle('Cet écran n’a pas pu s’ouvrir.', 2400); });
    return true;
  }
  var FERMER = /^(fermer|annuler|×|✕|retour)\b/i;
  function plusDeLignes(g, lab){
    // « Afficher N de plus » : le bouton laisse place, sur la page, à une ligne discrète (pas de bulle)
    var n = (lab.match(/[\d\s\u202f]+/) || [''])[0].trim();
    var t = document.createElement('p');
    t.className = 'qr-plus-note';
    t.setAttribute('role', 'status');
    t.textContent = n ? ('Les ' + n + ' lignes suivantes s’affichent ici.') : 'Les lignes suivantes s’affichent ici.';
    t.style.cssText = 'margin:8px 0;font-size:13px;opacity:.7;text-align:center';
    g.replaceWith(t);
  }
  function deplier(g){
    var tr = g.closest('tr'); if (!tr || !tr.parentElement) return false;
    var nx = tr.nextElementSibling;
    if (nx && nx.classList.contains('qr-detail')){ nx.remove(); g.textContent = g._lab || 'Afficher'; g.setAttribute('aria-expanded', 'false'); return true; }
    var tb = tr.closest('table'), ths = tb ? tb.querySelectorAll('thead th') : [];
    var d = el('tr', 'qr-detail'), td = el('td'), dl = el('dl'); td.colSpan = tr.cells.length || 1;
    Array.prototype.forEach.call(tr.cells, function(c, i){
      if (c.contains(g)) return;
      var v = (c.textContent || '').replace(/\s+/g, ' ').trim(); if (!v) return;
      var h = ths[i] ? (ths[i].textContent || '').replace(/[↑↓↕]/g, '').replace(/\s+/g, ' ').trim() : '';
      dl.appendChild(el('dt', '', h || '—')); dl.appendChild(el('dd', '', v)); });
    td.appendChild(dl); d.appendChild(td); tr.parentElement.insertBefore(d, tr.nextSibling);
    g._lab = g.textContent; g.textContent = 'Masquer'; g.setAttribute('aria-expanded', 'true'); return true;
  }
  function gestes(t, e){
    var g = t.closest('[data-essai="affichage"],[data-essai="sans-effet"]');
    var oe = D.querySelector('.qr-entete'); if (oe && !oe.contains(t) && !(oe._g && oe._g.contains(t)) && !oe.matches('.ov')) fermerEntete();
    var vi = D.getElementById('qr-info'); if (vi && vi.contains(t)) return true; if (vi && (!g || vi._g !== g)) info(null);
    if (!g) return false;
    if (g.getAttribute('data-essai') === 'sans-effet'){ e.preventDefault(); return true; }
    var tag = g.tagName.toLowerCase(), da = g.getAttribute('data-a') || '', role = g.getAttribute('role') || '';
    if (/^(umenu|notifs|palette)$/.test(da)){ e.preventDefault(); return entete(g, da); }
    if (g.closest('.qr-menu')){ e.preventDefault(); fermerEntete(); return true; }
    if (/^clmenu2?$/.test(da) || (g.getAttribute('aria-haspopup') && !g.getAttribute('aria-controls') && tag !== 'summary' && /^(⋯|…|\.\.\.)$/.test((g.textContent || '').trim()))){ e.preventDefault(); return menuLigne(g); }
    if (g.closest('.p26-nt') && g.classList.contains('x')){ e.preventDefault(); var art = g.closest('.p26-nt'), pile = art.parentElement; art.remove(); if (pile && !pile.querySelector('.p26-nt')) fermerEntete(); return true; }
    if (g.closest('.qr-entete.ov') && (g.matches('[data-a="mclose"]') || t === g && g.matches('.ov'))){ e.preventDefault(); fermerEntete(); return true; }
    if (tag === 'summary' || tag === 'label' || tag === 'select' || tag === 'details' || (tag === 'input' && !/^(button|submit|reset|image)$/i.test(g.type))) return false;
    if (g.matches('.ham,[data-a="nav"],[data-a="navclose"],.scrim')) return false;
    if (g.matches('.voile,.ov,.pile-m__voile,.modal-fige,[data-a="mclose-bg"],[data-a="m1fermerfenetre-fond"]')){
      if (t === g){ e.preventDefault(); fermerFenetre(g); }
      return true;
    }
    e.preventDefault();
    var fen = g.closest('.voile,.ov,.pile-m__voile,[role="dialog"]'), lab = texte(g);
    if (fen && FERMER.test(lab)){ fermerFenetre(fen); return true; }
    if (g.hasAttribute('data-t')){ info(g, g.getAttribute('data-t')); return true; }
    if (da === 'theme'){ var rt = D.documentElement, sombre = rt.getAttribute('data-theme') === 'dark' || (!rt.getAttribute('data-theme') && matchMedia('(prefers-color-scheme: dark)').matches); rt.setAttribute('data-theme', sombre ? 'light' : 'dark'); return true; }
    if (/tri$/.test(da) || (g.closest('th') && g.querySelector('span[aria-hidden]'))){ if (trier(g)) return true; }
    if (da === 'grretire' || da === 'grmonte' || da === 'grdesc'){
      var c = g.closest('[data-k]:not(button)') || g.closest('.pg-carte,.gr-carte,.db-card,.carte,article,section,li');
      if (c){ if (da === 'grretire') c.hidden = true; else if (da === 'grmonte' && c.previousElementSibling) c.parentElement.insertBefore(c, c.previousElementSibling); else if (da === 'grdesc' && c.nextElementSibling) c.parentElement.insertBefore(c.nextElementSibling, c); }
      return true;
    }
    if ((/cols$/.test(da) || /^colonnes$/i.test(lab)) && colonnes(g)) return true;
    if (/voir$/.test(da) && chiffres(g)) return true;
    if (/^tout sélectionner/i.test(lab)) return toutCocher(g, true);
    if (/^tout désélectionner/i.test(lab)) return toutCocher(g, false);
    var did = g.getAttribute('data-id'), cible = did && D.getElementById(did);
    if (cible && !g.closest('tr')){ var lg = groupeDe(g); if (lg.length > 1) activer(g, lg); cible.scrollIntoView({ behavior: 'smooth', block: 'start' }); return true; }
    if (/^(supprimer|retirer)\b/i.test(lab) && /del$|x$|^crefx$/.test(da) && retirerLigne(g)) return true;
    if (/^ajouter\b/i.test(lab) && /add$|^pvprod$|^pvserv$|^achlot$/.test(da) && ajouterLigne(g)) return true;
    if (role === 'switch' || g.hasAttribute('aria-checked')){ var v = g.getAttribute('aria-checked') === 'true'; g.setAttribute('aria-checked', v ? 'false' : 'true'); g.classList.toggle('on', !v); return true; }
    if ((role === 'tab' || (da === 'go' && g.closest('[role="tablist"],.tabs,.onglets,.fi-tabs,.cx-tabs'))) && !g.getAttribute('aria-controls') && !estActif(g)){
      bulle('Cet écran n’est pas encore dessiné.', 2400); return true; }
    var l = groupeDe(g);
    if (role === 'tab' || g.hasAttribute('aria-pressed') || g.hasAttribute('aria-selected') || g.hasAttribute('aria-current') || estActif(g) || (l.length > 1 && l.some(estActif)) || /filt|^lxt$|^clf$|^chlm$|^lpsel$|page$|^dlracc$/.test(da)){
      if (l.length > 1) activer(g, l); else if (g.hasAttribute('aria-pressed')) g.setAttribute('aria-pressed', g.getAttribute('aria-pressed') === 'true' ? 'false' : 'true');
      return true;
    }
    if (/^(choisir (un|des|le|les)? ?fichiers?|joindre|ajouter (un|des) fichiers?|parcourir|importer un fichier)/i.test(lab)){
      var fi = el('input'); fi.type = 'file'; fi.multiple = /fichiers|joindre/i.test(lab); fi.style.display = 'none'; g.parentElement.appendChild(fi);
      fi.addEventListener('change', function(){ var n = Array.prototype.map.call(fi.files, function(f){ return f.name; }).join(', ');
        if (!n) return; var o = g.parentElement.querySelector('.qr-fichier') || el('span', 'qr-fichier'); o.textContent = n; o.style.cssText = 'margin-left:8px;font-size:13px';
        if (!o.parentElement) g.parentElement.insertBefore(o, g.nextSibling); });
      fi.click(); return true; }
    if (/^(afficher|masquer)$/i.test(lab) && g.closest('tr') && deplier(g)) return true;
    if (/^(afficher|voir) (les )?[\d\s\u202f]+ ?(de plus|autres)$|^(voir tout|afficher plus)$/i.test(lab)){ plusDeLignes(g, lab); return true; }
    if (/copier/i.test(lab)){ bulle('Lien copié.', 1800); return true; }
    if (/imprimer/i.test(lab)){ bulle('Impression lancée.', 1800); return true; }
    if (/télécharger|exporter|\b(pdf|csv|xlsx)\b/i.test(lab)){ bulle('Fichier téléchargé.', 1800); return true; }
    return true;
  }
