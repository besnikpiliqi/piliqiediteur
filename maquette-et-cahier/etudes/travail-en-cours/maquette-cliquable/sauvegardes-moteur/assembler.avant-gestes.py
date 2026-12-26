"""Assemble les parties construites en UNE maquette cliquable publiable sous un seul lien (Artifact claude.ai).

Une page en ligne ne peut pas tenir 2 800 fichiers : chaque partie devient un seul fichier compressé
(`donnees/NN.json`, pages en gzip + base64), et la page d'entrée ouvre les pages dans le navigateur :
adresse `#p-NN-i` (page i de la partie NN), `#partie-NN` (sommaire, à la carte de la partie).
Les feuilles de style partagées (`sortie/styles/`) sont copiées une fois dans `styles/`.

Usage :  python3 -I assembler.py <dossier de publication> [<NN> …]
         sans NN : toutes les parties dont `verifier.py` a construit la sortie (parties/NN/sortie/index.html)
Écrit :  <dossier>/page.html, manifeste.json, donnees/NN.json, styles/*.css, fichiers.json (liste pour `files`)
"""
import base64
import gzip
import html as htmllib
import json
import os
import re
import shutil
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
GAL = os.path.join(os.path.dirname(os.path.dirname(ICI)), 'maquette', 'maquette-et-cahier', 'en-cours')
TITRES = {'1c': 'Partie 1 (suite) · menus selon les autorisations', 'roles': 'Rôles · menu complet de chaque compte'}

# Entrée par rôle (demande de l'éditeur du 20/12/2026) : la barre « Qui regarde » de chaque écran, comme dans la maquette
# unique. Chaque rôle ouvre sa page de référence (menu complet) ; l'éditeur et le visiteur, leur premier écran.
# (id, groupe, libellé, partie, page)
ROLES = [
    ('r1', 'Espace de la société', 'S. Haddad · propriétaire · SAS Mobile Express', 'roles', 'REF-1-menu-proprietaire-espace-de-la-societe'),
    ('r2', 'Espace de la société', 'J. Morel · propriétaire, avec son cabinet · SAS Atelier Morel', 'roles', 'REF-2-menu-proprietaire-espace-client-propose'),
    ('r3', 'Espace de la société', 'L. Fontaine · administratrice de tous les établissements', 'roles', 'REF-3-menu-administratrice-de-tous-les-etablissements'),
    ('r4', 'Espace de la société', 'A. Morel · administrateur d’une sélection d’établissements', 'roles', 'REF-4-menu-administrateur-d-une-selection'),
    ('r5', 'Espace de la société', 'Jean P. · expert-comptable déclaré (Cabinet Voisin)', 'roles', 'REF-5-menu-expert-comptable-declare'),
    ('r6', 'Panneau d’un établissement', 'S. Haddad · propriétaire · Montreuil', 'roles', 'REF-6-menu-proprietaire-panneau-de-montreuil'),
    ('r7', 'Panneau d’un établissement', 'L. Fontaine · administratrice · Montreuil', 'roles', 'REF-7-menu-administratrice-panneau-de-montreuil'),
    ('r8', 'Panneau d’un établissement', 'H. Perrin · responsable · Montreuil', 'roles', 'REF-8-menu-responsable-panneau-de-montreuil'),
    ('r9', 'Panneau d’un établissement', 'R. Diallo · vendeur · Montreuil', 'roles', 'REF-9-menu-vendeur-panneau-de-montreuil'),
    ('r10', 'Panneau d’un établissement', 'L. Robin · observateur · Nantes', 'roles', 'REF-10-menu-observateur-panneau-de-nantes'),
    ('r11', 'Cabinet d’expertise comptable', 'Claire D. · propriétaire du cabinet · espace du cabinet', 'roles', 'REF-11-menu-proprietaire-espace-du-cabinet'),
    ('r12', 'Cabinet d’expertise comptable', 'Paul R. · chef de mission · espace du cabinet', 'roles', 'REF-12-menu-membre-chef-de-mission-espace-du-cabinet'),
    ('r13', 'Cabinet d’expertise comptable', 'Claire D. · propriétaire · panneau du cabinet', 'roles', 'REF-13-menu-proprietaire-panneau-du-cabinet'),
    ('r14', 'Cabinet d’expertise comptable', 'Claire D. · propriétaire · administration du cabinet', 'roles', 'REF-14-menu-proprietaire-administration-du-cabinet'),
    ('e1', 'Éditeur de PILIQI', 'Opérateur A · administrateur de l’éditeur', '25', 'N25.2-tableau-de-bord-administrateur'),
    ('e2', 'Éditeur de PILIQI', 'Opérateur B · opérateur', '25', 'N25.2-tableau-de-bord-operateur'),
    ('v1', 'Sans compte', 'Visiteur · se connecter', '2', 'C1-connexion'),
    ('v2', 'Sans compte', 'Visiteur · inscrire sa société', '2', 'A1-inscription-type'),
]

BARRE_CSS = (
    '#qr-bande{position:sticky;top:0;z-index:61;display:flex;align-items:center;gap:10px;height:36px;box-sizing:border-box;'
    'padding:0 max(16px,env(safe-area-inset-right,0px)) 0 max(16px,env(safe-area-inset-left,0px));background:#0f1a16;color:#e9f2ee;'
    'font:500 12.5px/1.2 system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;min-width:0;overflow:hidden}'
    '#qr-bande .qr-dot{width:8px;height:8px;border-radius:50%;background:#5cdca8;box-shadow:0 0 0 3px rgba(92,220,168,.22);flex:none}'
    '#qr-bande .qr-nom{white-space:nowrap;font-weight:700;color:#fff}'
    '#qr-bande .qr-t{color:#a9bcb4;white-space:nowrap}'
    '#qr-bande .qr-qui{display:flex;align-items:center;gap:6px;min-width:0;flex:0 1 auto;color:#a9bcb4;white-space:nowrap}'
    '#qr-bande select{height:26px;max-width:360px;min-width:0;border-radius:13px;border:1px solid rgba(255,255,255,.3);background:#18271f;'
    'color:#fff;font:600 12.5px system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;padding:0 8px;cursor:pointer}'
    '#qr-bande select:focus-visible,#qr-bande a:focus-visible{outline:2px solid #5cdca8;outline-offset:2px}'
    '#qr-bande .qr-autre{color:#f2c46d;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0;flex:1 1 auto}'
    '#qr-bande a.qr-b{display:inline-flex;align-items:center;height:26px;padding:0 10px;border-radius:13px;border:1px solid rgba(255,255,255,.3);'
    'color:#e9f2ee;text-decoration:none;white-space:nowrap;flex:none}'
    '#qr-bande a.qr-b:hover{background:rgba(255,255,255,.1)}'
    '#qr-bande .qr-c{display:none}'
    '@media (max-width:900px){#qr-bande .qr-t{display:none}}'
    '@media (max-width:720px){#qr-bande .qr-nom,#qr-bande .qr-autre{display:none}#qr-bande .qr-qui>span{display:none}'
    '#qr-bande select{max-width:none;flex:1 1 auto}#qr-bande .qr-qui{flex:1 1 auto}#qr-bande .qr-l{display:none}#qr-bande .qr-c{display:inline}}'
)

# Fenêtres (demande de l'éditeur du 20/12/2026, « Régime de TVA ») : les pages dessinées posent leur fenêtre dans la page
# entière, pour la capture ; dans la maquette cliquable seulement, une fenêtre ouverte reste fixe à l'écran sous la barre
# « Qui regarde » (36 px) : plus haute que l'écran, elle défile en elle-même et la page derrière ne bouge pas (ecrans.md).
# Sortes de fenêtres des pages : .voile (--centre, --grande, --maquette), .ov (seule, dans #modal.modal-fige ou #app),
# .pile-m__voile.modal-m (son .ov reste dans le voile, qui défile).
FENETRES_CSS = (
    'html:has(.voile,.ov,.pile-m__voile){overflow:hidden!important}'
    ':root body :is(.voile,.ov,.pile-m__voile){position:fixed!important;inset:36px 0 0 0!important;min-height:0!important;'
    'height:auto!important;max-height:none!important;overflow-x:hidden!important;overflow-y:auto!important;'
    'overscroll-behavior:contain!important;grid-area:auto!important}'
    ':root body .modal-m>.ov{position:static!important;inset:auto!important;overflow:visible!important}'
    # un cadre intérieur sans défilement propre (corps de fenêtre « overscroll-behavior:contain ») ne doit pas retenir la molette
    ':root body :is(.voile,.ov,.pile-m__voile) *{overscroll-behavior:auto!important}'
    # champs cachés à l'œil (radios des tuiles, classe .sr) : hors du défilement du voile, qui sinon s'allonge sous la fenêtre
    ':root body :is(.voile,.ov,.pile-m__voile) input.sr{position:fixed!important;top:0!important;left:0!important}'
    ':root body .modal-fige{position:static!important;inset:auto!important}'
    ':root body .voile--grande{align-items:safe center!important}'
    ':root body .voile--grande>.fenetre--grande{max-height:calc(100dvh - 100px)!important}'
    '@media (max-width:640px){:root body .voile--grande>.fenetre--grande{height:calc(100dvh - 36px)!important;max-height:none!important}}'
    # Aspect normal (demande de l'éditeur du 20/12/2026) : aucune marque de travail visible sur les écrans (pointillés bleus,
    # grisé, tirets orange, pointillés rouges) ; un bouton sans écran le dit d'une bulle quand on le touche.
    ':root body :is(.essai-manque,.essai-exemple,.essai-adecider){outline:none!important}'
    ':root body .essai-hors{opacity:1!important}'
    '#charge{position:fixed;left:50%;top:44px;transform:translateX(-50%);max-width:calc(100vw - 32px);box-sizing:border-box;'
    'background:#0f172a;color:#fff;font:600 13px/1.3 system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;padding:9px 14px;'
    'border-radius:999px;z-index:2147483647;text-align:center}'
)


def roles_des_pages(parties):
    """Rôle (id de ROLES) de chaque page, et le compte pour lequel elle est dessinée quand ce n'est pas celui du rôle."""
    sys.path.insert(0, ICI)
    from commun import meme_compte, norm  # noqa: E402
    from relier import sorte, cote  # noqa: E402
    inv = {}
    for nn in set(parties) | {r[3] for r in ROLES}:
        f = os.path.join(ICI, 'parties', nn, 'inventaire.json')
        if os.path.isfile(f):
            with open(f, encoding='utf8') as o:
                inv[nn] = {p['page']: (p.get('sp') or '', p.get('compte') or '') for p in json.load(o)['pages']}
    comptes = {}
    for rid, _g, _l, nn, page in ROLES:
        if nn in inv and page in inv[nn] and norm(inv[nn][page][1]):
            comptes[rid] = inv[nn][page]

    def role_de(sp, compte):
        if not norm(compte):
            return ''
        for rid, (rsp, rc) in comptes.items():
            if rsp == sp and meme_compte(compte, rc):
                return rid
        s = sorte(compte)
        if s == 'editeur':
            return 'e1' if 'administrateur' in compte.lower() else 'e2'
        if not s:
            return ''
        if s == 'administrateur' and sp == 'soc' and 'sélection' in compte.lower():
            return 'r4'
        for rid, (rsp, rc) in comptes.items():
            if rid[0] == 'r' and rsp == sp and sorte(rc) == s and cote(rc) == cote(compte):
                return rid
        return ''

    def autre(rid, compte):
        if not norm(compte) or (rid in comptes and meme_compte(compte, comptes[rid][1])):
            return ''
        return re.sub(r'^[A-ZÉÈ]{1,3} ', '', norm(compte))

    out = {}
    for nn, pages in inv.items():
        for page, (sp, compte) in pages.items():
            rid = role_de(sp, compte)
            out[(nn, page)] = (rid, autre(rid, compte))
    return out


def lire(p):
    with open(p, encoding='utf8') as f:
        return f.read()


def cle_tri(nn):
    m = re.match(r'(\d+)(.*)', nn)
    return (int(m.group(1)), m.group(2)) if m else (999, nn)


def titre_partie(nn):
    if nn in TITRES:
        return TITRES[nn]
    p = os.path.join(GAL, 'images-module-%s' % nn, 'index.html')
    if os.path.isfile(p):
        m = re.search(r'<h1[^>]*>(.*?)</h1>', lire(p), re.S)
        if m:
            t = re.sub(r'<[^>]+>', '', m.group(1))
            return htmllib.unescape(re.sub(r'\s+', ' ', t)).strip()
    return 'Partie %s' % nn


def lire_index(nn):
    """Ordre des écrans et des pages, titres et page « Commencer », depuis sortie/index.html (construire.py)."""
    s = lire(os.path.join(ICI, 'parties', nn, 'sortie', 'index.html'))
    m = re.search(r'<a class="go" href="([^"]+)\.html">Commencer</a>', s)
    commencer = htmllib.unescape(m.group(1)) if m else None
    pages = []
    for c in re.finditer(r'<div class="card"><h3><span class="c">(.*?)</span> · (.*?)</h3><ul class="s">(.*?)</ul></div>', s, re.S):
        code = htmllib.unescape(c.group(1))
        for a in re.finditer(r'<li><a href="([^"]+)\.html">(.*?)</a></li>', c.group(3)):
            pages.append([htmllib.unescape(a.group(1)), htmllib.unescape(a.group(2)), code])
    if not pages:
        raise SystemExit('Partie %s : index.html sans pages' % nn)
    return pages, commencer


CSS = """
/* VOICE travail · IDEA un sommaire de classeur : chaque partie un intercalaire · PICTURE la grille des parties
   COLOUR fond blanc, encre sombre, vert PILIQI, bleu des « Autre exemple » · TYPE système · LAYOUT titre, légende, grille */
:root{--bg:#fff;--fg:#14202b;--mut:#5b6876;--card:#f6f8f7;--ln:#dde3ea;--ac:#0f6e56;--acbg:#e6f4ef;--warn:#b45309;--ex:#2563eb}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#0f151b;--fg:#e8edf2;--mut:#a3afbb;--card:#18212a;--ln:#2a3641;--ac:#5fd0ad;--acbg:#12342b;--warn:#f2a54a;--ex:#7aa7ff}}
:root[data-theme="dark"]{--bg:#0f151b;--fg:#e8edf2;--mut:#a3afbb;--card:#18212a;--ln:#2a3641;--ac:#5fd0ad;--acbg:#12342b;--warn:#f2a54a;--ex:#7aa7ff}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.5 system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif}
.w{max-width:1240px;margin:0 auto;padding:28px max(5vw,16px,env(safe-area-inset-right,0px)) 64px max(5vw,16px,env(safe-area-inset-left,0px))}
h1{font-size:40px;line-height:1.05;letter-spacing:-.02em;margin:0 0 8px}
p{margin:6px 0}.m{color:var(--mut)}
.chiffres{display:flex;flex-wrap:wrap;gap:8px 28px;margin:14px 0 6px}
.chiffres b{display:block;font-size:28px;line-height:1.1}
.leg{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:8px 18px;border-top:1px solid var(--ln);border-bottom:1px solid var(--ln);padding:12px 0;margin:16px 0 20px;font-size:14px}
.leg span{display:inline-block;padding:2px 8px;border-radius:6px;margin-right:6px;font-weight:600}
.k-l{background:var(--acbg);color:var(--fg)}.k-x{outline:2px dotted var(--ex);outline-offset:1px}
.k-h{opacity:.45;border:1px solid var(--ln)}.k-d{outline:2px dashed var(--warn);outline-offset:1px}
.parties{display:grid;grid-template-columns:repeat(auto-fill,minmax(290px,1fr));gap:12px}
.carte{background:var(--card);border:1px solid var(--ln);border-radius:12px;padding:14px 16px;min-width:0;display:flex;flex-direction:column;gap:6px;scroll-margin-top:16px}
.carte:target{border-color:var(--ac);box-shadow:0 0 0 2px var(--ac)}
.carte .n{font:700 13px/1 system-ui;color:var(--ac);letter-spacing:.02em}
.carte h2{font-size:17px;line-height:1.25;margin:0}
.go{align-self:flex-start;display:inline-block;margin-top:4px;padding:9px 16px;background:var(--ac);color:var(--bg);font-weight:700;border-radius:9px;text-decoration:none}
details{font-size:14px}summary{cursor:pointer;color:var(--mut)}
details ul{list-style:none;margin:8px 0 0;padding:0;max-height:320px;overflow:auto}
details li{margin:0 0 4px}details a{color:var(--fg)}
.attente{grid-column:1/-1;color:var(--mut);font-size:14px}
#charge{position:fixed;left:50%;top:12px;transform:translateX(-50%);background:#0f172a;color:#fff;font:600 13px/1 system-ui;padding:9px 14px;border-radius:999px;z-index:2147483647}
"""

JS = r"""
(function(){
  var D = document, PM = null, MAN = null, cache = {}, accueil = D.documentElement, cur = null, jeton = 0;
  var ROLES = @@ROLES@@, BARRE_CSS = @@BARRE_CSS@@, PAR_ID = {}, CLE = 'piliqi-maquette-role';
  ROLES.forEach(function(r){ PAR_ID[r.id] = r; });
  var roleCourant = ROLES[0].id, roleChoisi = false;
  try { var rs = localStorage.getItem(CLE); if (rs && PAR_ID[rs]){ roleCourant = rs; roleChoisi = true; } } catch (e) {}
  // seuls « Qui regarde » et une adresse #role-… changent le rôle ; une page ouverte ne le change pas
  function garder(id){ if (!PAR_ID[id]) return; roleCourant = id; roleChoisi = true; try { localStorage.setItem(CLE, id); } catch (e) {} }
  function el(nom, classe, texte){ var x = D.createElement(nom); if (classe) x.className = classe; if (texte != null) x.textContent = texte; return x; }
  function barre(autre){
    var vieux = D.getElementById('qr-bande'); if (vieux) vieux.remove();
    if (!D.getElementById('qr-style')){ var st = el('style'); st.id = 'qr-style'; st.textContent = BARRE_CSS; (D.head || D.documentElement).appendChild(st); }
    var r = PAR_ID[roleCourant] || ROLES[0], b = el('div');
    b.id = 'qr-bande'; b.setAttribute('role', 'navigation'); b.setAttribute('aria-label', 'Maquette de PILIQI : qui regarde');
    b.appendChild(el('span', 'qr-dot')); b.appendChild(el('b', 'qr-nom', 'Maquette de PILIQI')); b.appendChild(el('span', 'qr-t', 'données fictives'));
    var lab = el('label', 'qr-qui'); lab.htmlFor = 'qr-role'; lab.appendChild(el('span', '', 'Qui regarde'));
    var sel = el('select'), grp = null, gnom = null; sel.id = 'qr-role';
    ROLES.forEach(function(x){
      if (x.g !== gnom){ grp = el('optgroup'); grp.label = x.g; sel.appendChild(grp); gnom = x.g; }
      var o = el('option', '', x.t); o.value = x.id; grp.appendChild(o);
    });
    sel.value = r.id; lab.appendChild(sel); b.appendChild(lab);
    var au = el('span', 'qr-autre', autre ? 'Écran dessiné pour ' + autre : '');
    if (autre) au.title = 'Le même écran, dessiné pour un autre compte : les données d’exemple changent d’un écran à l’autre.';
    b.appendChild(au);
    var m1 = el('a', 'qr-b'); m1.href = '#role-' + r.id;
    m1.appendChild(el('span', 'qr-l', r.ref ? 'Menu complet' : 'Premier écran')); m1.appendChild(el('span', 'qr-c', 'Menu'));
    var m2 = el('a', 'qr-b'); m2.href = '#parties';
    m2.appendChild(el('span', 'qr-l', 'Tous les écrans')); m2.appendChild(el('span', 'qr-c', 'Écrans'));
    b.appendChild(m1); b.appendChild(m2);
    var corps = D.body || D.documentElement; corps.insertBefore(b, corps.firstChild);
  }
  // une fenêtre posée bas dans la page pour la capture (padding du haut calculé sur la page) s'ouvre en haut de l'écran
  function fenetres(){
    D.querySelectorAll('.voile,.ov,.pile-m__voile').forEach(function(v){
      if (v.matches('.modal-m>.ov')) return;
      var p = parseFloat(getComputedStyle(v).paddingTop) || 0;
      if (p > 160) v.style.setProperty('padding-top', v.classList.contains('ov') ? (innerWidth <= 640 ? '4vh' : '7vh') : (innerWidth <= 640 ? '72px' : '120px'), 'important');
    });
  }
  function manifeste(){
    if (!PM) PM = fetch('manifeste.json').then(function(r){ if (!r.ok) throw new Error('manifeste'); return r.json(); }).then(function(j){
      j.idx = {}; Object.keys(j.parties).forEach(function(nn){ var t = {}; j.parties[nn].pages.forEach(function(p, i){ t[p[0]] = i; }); j.idx[nn] = t; });
      MAN = j; return j; });
    PM.catch(function(){ PM = null; });
    return PM; }
  function partie(nn){
    if (!cache[nn]) cache[nn] = manifeste().then(function(m){ if (!m.parties[nn]) throw new Error('partie'); return fetch(m.parties[nn].fichier); }).then(function(r){ if (!r.ok) throw new Error('donnees'); return r.json(); }).then(function(j){
      var s = atob(j.z), b = new Uint8Array(s.length); for (var k = 0; k < s.length; k++) b[k] = s.charCodeAt(k);
      return new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).json(); });
    cache[nn].catch(function(){ delete cache[nn]; });
    return cache[nn];
  }
  var minuteur = null;
  function bulle(t, ms){ clearTimeout(minuteur); var e = D.getElementById('charge'); if (!t){ if (e) e.remove(); return; } if (!e){ e = D.createElement('div'); e.id = 'charge'; (D.body || D.documentElement).appendChild(e); } e.textContent = t; if (ms) minuteur = setTimeout(function(){ bulle(''); }, ms); }
  function remplacer(racine){
    var th = D.documentElement.getAttribute('data-theme');
    if (th) racine.setAttribute('data-theme', th); else racine.removeAttribute('data-theme');
    D.replaceChild(racine, D.documentElement); }
  function montrerAccueil(ancre){
    cur = null; jeton++;
    if (accueil && D.documentElement !== accueil) remplacer(accueil);
    var cb = accueil && accueil.querySelector('body'); if (cb) cb.style.visibility = '';
    D.title = accueil ? (accueil.querySelector('title') || {}).textContent || D.title : D.title;
    barre('');
    var c = ancre && D.getElementById(ancre); if (c) c.scrollIntoView(); else window.scrollTo(0, 0);
  }
  function montrerPage(nn, i, roleForce){
    var n = ++jeton; bulle('Ouverture…');
    partie(nn).then(function(pages){
      if (n !== jeton) return;
      var h = pages[i]; if (h == null){ montrerAccueil(null); bulle('Cette page n’existe pas dans la maquette.', 3500); return; }
      var doc = new DOMParser().parseFromString(h, 'text/html');
      remplacer(D.importNode(doc.documentElement, true));
      cur = { nn: nn, i: i };
      var meta = MAN && MAN.parties[nn] && MAN.parties[nn].pages[i], autre = '';
      if (roleForce) garder(roleForce);
      else if (meta){
        if (!roleChoisi && meta[3]) garder(meta[3]);
        autre = meta[4] || (meta[3] && meta[3] !== roleCourant && PAR_ID[meta[3]] ? PAR_ID[meta[3]].t : '');
      }
      barre(autre); fenetres(); window.scrollTo(0, 0);
    }).catch(function(){ if (n === jeton){ montrerAccueil(null); bulle('Cette page n’a pas pu s’ouvrir.', 3500); } });
  }
  function ouvrirRole(id){
    var r = PAR_ID[id] || PAR_ID[roleCourant] || ROLES[0];
    manifeste().then(function(j){
      var i = j.idx[r.nn] && j.idx[r.nn][r.p];
      if (i == null){ montrerAccueil(null); bulle('Cette page n’est pas dans la maquette.', 3500); return; }
      montrerPage(r.nn, i, r.id);
    }).catch(function(){ montrerAccueil(null); bulle('La maquette n’a pas pu s’ouvrir.', 3500); });
  }
  function route(){
    var h = location.hash, m = /^#p-(.+)-(\d+)$/.exec(h);
    if (m) return montrerPage(m[1], +m[2]);
    m = /^#role-(.+)$/.exec(h);
    if (m || !h || h === '#') return ouvrirRole(m ? m[1] : roleCourant);
    m = /^#partie-(.+)$/.exec(h);
    montrerAccueil(m ? 'partie-' + m[1] : null);
  }
  D.addEventListener('change', function(e){
    var t = e.target; if (t && t.id === 'qr-role' && PAR_ID[t.value]) location.hash = '#role-' + t.value;
  });
  D.addEventListener('click', function(e){
    var t = e.target; if (!t || !t.closest) return;
    var s = D.getElementById('side'), hm = t.closest('.ham');
    if (hm && s){ s.classList.toggle('open'); D.body.classList.toggle('nav-open'); return; }
    if (t.closest('.scrim') && s){ s.classList.remove('open'); D.body.classList.remove('nav-open'); }
    var x = t.closest('[data-essai="hors"],[data-essai="manque"],[data-essai="a-decider"]');
    if (x){ e.preventDefault(); bulle(x.getAttribute('data-essai') === 'hors' ? 'Cet écran n’est pas encore relié dans la maquette.' : 'Cet écran n’est pas encore dessiné.', 2400); return; }
    var a = t.closest('a'); if (!a) return;
    var href = a.getAttribute('href'); if (!href) return;
    if (/^(https?:|mailto:|tel:)/.test(href)) return;
    if (href.charAt(0) === '#'){
      if (/^#(p-|partie-|role-|parties$)/.test(href)) return;
      e.preventDefault(); var el = href.length > 1 && D.getElementById(href.slice(1)); if (el) el.scrollIntoView(); return;
    }
    e.preventDefault();
    var m = /^(?:\.\.\/([^\/]+)\/)?([^\/#?]+)\.html$/.exec(href); if (!m) return;
    var nn = m[1] || (cur && cur.nn), nom = m[2]; if (!nn) return;
    if (nom === 'index' || nom === 'sommaire'){ location.hash = '#partie-' + nn; return; }
    manifeste().then(function(j){ var i = j.idx[nn] && j.idx[nn][nom];
      if (i != null) location.hash = '#p-' + nn + '-' + i;
      else bulle(j.parties[nn] ? 'Cette page n’est pas dans la maquette.' : 'Cette partie n’est pas encore dans la maquette.', 2600); });
  }, true);
  function listes(){
    manifeste().then(function(j){
      accueil.querySelectorAll('details[data-nn]').forEach(function(d){
        var nn = d.getAttribute('data-nn'), ul = d.querySelector('ul'), vu = {};
        if (!j.parties[nn] || ul.childNodes.length) return;
        j.parties[nn].pages.forEach(function(p, i){
          var li = D.createElement('li'), a = D.createElement('a');
          a.href = '#p-' + nn + '-' + i; a.textContent = (vu[p[2]] ? '' : p[2] + ' · ') + p[1]; vu[p[2]] = 1;
          li.appendChild(a); ul.appendChild(li);
        });
      });
    });
  }
  window.addEventListener('hashchange', route);
  if (!/^#(partie|p-)/.test(location.hash) && D.body) D.body.style.visibility = 'hidden';
  listes(); route();
})();
"""


def main():
    if len(sys.argv) < 2:
        raise SystemExit('usage : python3 -I assembler.py <dossier> [<NN> …]')
    dest = os.path.abspath(sys.argv[1])
    parties = sys.argv[2:] or sorted([d for d in os.listdir(os.path.join(ICI, 'parties'))
                                      if os.path.isfile(os.path.join(ICI, 'parties', d, 'sortie', 'index.html'))], key=cle_tri)
    parties = sorted(parties, key=cle_tri)
    if os.path.isdir(dest):
        shutil.rmtree(dest)
    os.makedirs(os.path.join(dest, 'donnees'))
    os.makedirs(os.path.join(dest, 'styles'))
    man = {'ordre': parties, 'parties': {}}
    fichiers = ['manifeste.json']
    n_pages = 0
    rp = roles_des_pages(parties)
    for nn in parties:
        src = os.path.join(ICI, 'parties', nn, 'sortie')
        pages, commencer = lire_index(nn)
        pages = [p + list(rp.get((nn, p[0]), ('', ''))) for p in pages]
        noms = [p[0] for p in pages]
        htmls = [lire(os.path.join(src, n + '.html')) for n in noms]
        z = gzip.compress(json.dumps(htmls, ensure_ascii=False).encode('utf8'), 9, mtime=0)
        f = 'donnees/%s.json' % nn
        with open(os.path.join(dest, f), 'w', encoding='utf8') as o:
            json.dump({'partie': nn, 'z': base64.b64encode(z).decode('ascii')}, o)
        fichiers.append(f)
        for c in os.listdir(os.path.join(src, 'styles')):
            q = os.path.join(dest, 'styles', c)
            if not os.path.isfile(q):
                shutil.copy2(os.path.join(src, 'styles', c), q)
                fichiers.append('styles/' + c)
        man['parties'][nn] = {'titre': titre_partie(nn), 'fichier': f, 'pages': pages,
                              'commencer': noms.index(commencer) if commencer in noms else 0,
                              'ecrans': len({p[2] for p in pages})}
        n_pages += len(pages)
    with open(os.path.join(dest, 'manifeste.json'), 'w', encoding='utf8') as o:
        json.dump(man, o, ensure_ascii=False, separators=(',', ':'))
    esc = htmllib.escape
    cartes = []
    for nn in parties:
        p = man['parties'][nn]
        cartes.append('<div class="carte" id="partie-%s"><span class="n">PARTIE %s</span><h2>%s</h2>'
                      '<p class="m">%d écrans · %d pages</p><a class="go" href="#p-%s-%d">Commencer</a>'
                      '<details data-nn="%s"><summary>Tous les écrans</summary><ul></ul></details></div>'
                      % (esc(nn), esc(nn.upper()), esc(p['titre']), p['ecrans'], len(p['pages']), esc(nn), p['commencer'], esc(nn)))
    idx_roles = {}
    for nn in parties:
        idx_roles[nn] = {p[0]: i for i, p in enumerate(man['parties'][nn]['pages'])}
    roles_js = []
    for rid, g, lib, nn, pg in ROLES:
        if nn not in idx_roles or pg not in idx_roles[nn]:
            raise SystemExit('Rôle %s : page %s absente de la partie %s' % (rid, pg, nn))
        roles_js.append({'id': rid, 'g': g, 't': lib, 'nn': nn, 'p': pg, 'ref': nn == 'roles'})
    js = (JS.replace('@@ROLES@@', json.dumps(roles_js, ensure_ascii=False).replace('<', '\\u003c'))
          .replace('@@BARRE_CSS@@', json.dumps(BARRE_CSS + FENETRES_CSS, ensure_ascii=False).replace('<', '\\u003c')))
    page = ('<title>Maquette cliquable PILIQI</title>\n<meta name="claude:viewport-fit-sides" content="cover">\n<style>%s</style>\n'
            '<div class="w"><h1>Tous les écrans, par partie</h1>'
            '<p class="m">Pour suivre PILIQI comme un compte, choisissez-le dans « Qui regarde », en haut : son menu complet s’ouvre, '
            'et chaque entrée mène à son écran. Ici, les écrans dessinés et acceptés sont rangés par partie.</p>'
            '<div class="chiffres"><div><b>%d</b><span class="m">parties prêtes</span></div><div><b>%d</b><span class="m">pages</span></div></div>'
            '<div class="leg"><div>Chaque bouton relié mène à l’écran de son résultat, parfois dessiné pour une autre société ou un autre compte.</div>'
            '<div>Un bouton dont l’écran n’est pas encore dessiné ou relié ne change rien et le dit d’une courte bulle.</div>'
            '<div>Une fenêtre plus haute que l’écran défile en elle-même ; la page derrière ne bouge pas.</div></div>'
            '<div class="parties">%s</div>'
            '<p class="m" style="margin-top:18px">En bas de chaque page, « ← Index » revient ici ; le bouton « Précédent » du navigateur revient à la page d’avant.</p></div>\n'
            '<script>%s</script>\n' % (CSS, len(parties), n_pages, '\n'.join(cartes), js))
    with open(os.path.join(dest, 'page.html'), 'w', encoding='utf8') as o:
        o.write(page)
    with open(os.path.join(dest, 'fichiers.json'), 'w', encoding='utf8') as o:
        json.dump([{'path': f} for f in fichiers], o, ensure_ascii=False)
    taille = sum(os.path.getsize(os.path.join(dest, f)) for f in fichiers) + os.path.getsize(os.path.join(dest, 'page.html'))
    print('%s : %d parties, %d pages, %d fichiers, %.1f Mo' % (dest, len(parties), n_pages, len(fichiers) + 1, taille / 1e6))


if __name__ == '__main__':
    main()
