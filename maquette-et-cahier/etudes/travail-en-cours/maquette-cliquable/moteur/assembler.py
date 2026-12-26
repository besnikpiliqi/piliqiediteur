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
    'html:has(:is(.voile,.ov,.pile-m__voile):not([hidden])){overflow:hidden!important}'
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
    # fenêtre fermée sur place, marques de revue des pages à part (« Ajout », « Correction proposée ») cachées, bulle d'aide
    ':root body .qr-ferme{display:none!important}'
    '#app:has(>.p26-pile){position:relative}'
    '.p26-pile{position:absolute;top:76px;right:16px;width:min(390px,calc(100vw - 24px));display:grid;gap:10px;z-index:30}'
    '@media (max-width:640px){.p26-pile{top:68px;right:12px;left:12px;width:auto}}'
    '.p26-nt{position:relative;border:1px solid var(--ln2);background:var(--sf);color:var(--tx);border-radius:14px;box-shadow:0 12px 32px rgba(15,23,42,.22);padding:14px 44px 18px 14px;display:grid;grid-template-columns:40px minmax(0,1fr);gap:12px;overflow:hidden}'
    '.p26-nt .ico{width:40px;height:40px;border-radius:50%;display:grid;place-items:center;background:var(--in50);color:var(--in700)}'
    '.p26-nt .ico.att{background:var(--wa50);color:var(--wa800)}'
    '.p26-nt b{display:block;font-size:15px;line-height:22px}'
    '.p26-nt p{margin:2px 0 10px;font-size:14px;line-height:20px;color:var(--tx2)}'
    '.p26-nt .btns{display:flex;gap:8px;flex-wrap:wrap}'
    '.p26-nt .x{position:absolute;top:8px;right:8px;display:grid;place-items:center;width:32px;height:32px;border:0;border-radius:8px;background:none;color:var(--tx3);cursor:pointer}'
    '.p26-nt .t{display:block;font-size:12.5px;line-height:18px;color:var(--tx3);margin-top:6px}'
    '@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .p26-nt .ico{background:rgba(99,102,241,.24);color:#c7d2fe}:root:not([data-theme="light"]) .p26-nt .ico.att{background:rgba(245,158,11,.18);color:#fcd34d}}'
    ':root[data-theme="dark"] .p26-nt .ico{background:rgba(99,102,241,.24);color:#c7d2fe}'
    ':root[data-theme="dark"] .p26-nt .ico.att{background:rgba(245,158,11,.18);color:#fcd34d}'
    '.qr-entete#pop{z-index:40}'
    ':root body [data-etiquette="Retiré"]{display:none!important}'
    '.qr-entete .pop-h{display:block!important}'
    ':root body .ajout[style*="margin:20px 0 8px"]{margin:0!important}'
    ':root body .ajout[style*="margin:30px 6px 12px"]{margin:0 6px!important}'
    ':root body .ajout[style="margin-top:34px"]{margin-top:0!important}'
    ':root body :is(.ajout,.ajout-col,.correction,tr.ajout-ligne,.p01-aj){outline:none!important}'
    # autres marques des lots (W21 à W24) : cadres en tirets posés par une classe ou par un style écrit sur l'élément,
    # étiquettes « Ajout » des colonnes et des lignes ajoutées (essai des marques visibles, version 18)
    ':root body :is(.p21-col,.p24-ligne-aj,tr.p23-aj,.p23-ajl,.p01-aj-select,.fi-ta.corrige),'
    ':root body :is([style*="outline:2px dashed"],[style*="outline: 2px dashed"],[style*="outline:2px dotted"],[style*="outline: 2px dotted"]){outline:none!important}'
    ':root body tr.p23-aj>td:first-child::before{content:none!important;display:none!important}'
    ':root body :is(.p21-tag,.etiq-aj){display:none!important}'
    # fenêtre d'une pièce (Suivi des pièces), sur téléphone seulement (son voile y a 24 px de marge en haut et en bas) :
    # sa hauteur tient sous la barre « Qui regarde » (36 px), la fenêtre défile en elle-même et le voile ne défile pas ;
    # sur ordinateur, la fenêtre garde la hauteur de son contenu et le voile défile
    '@media (max-width:640px){:root body .voile>.fenetre-doc{max-height:calc(100dvh - 84px)!important}}'
    ':root body :is(.ajout,.ajout-col,.p01-aj)::before,:root body th.ajout-col::before,:root body table tr.ajout-ligne>td:first-child::before{content:none!important;display:none!important}'
    ':root body :is(.correction,li.ajout)::after{content:none!important;display:none!important}'
    ':root body table tr.ajout-ligne>td{border-top-style:none!important;border-bottom:1px solid var(--ring2,var(--ring,rgba(15,23,42,.1)))!important}'
    '.qr-menu{position:absolute;z-index:2147483645;min-width:220px;max-width:min(300px,calc(100vw - 24px));box-sizing:border-box;display:flex;flex-direction:column;gap:2px;padding:6px;'
    'background:#fff;color:#0f172a;border:1px solid rgba(15,23,42,.12);border-radius:12px;box-shadow:0 12px 32px rgba(15,23,42,.18);font:500 14px/1.3 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}'
    '.qr-menu>a,.qr-menu>button{display:flex;align-items:center;gap:10px;width:100%;box-sizing:border-box;padding:9px 10px;border-radius:8px;color:inherit;text-decoration:none;background:none;border:0;font:inherit;text-align:left;cursor:pointer}'
    '.qr-menu>a:hover,.qr-menu>button:hover,.qr-menu>a:focus-visible,.qr-menu>button:focus-visible{background:rgba(15,23,42,.06);outline:none}'
    '.qr-menu svg{width:18px;height:18px;flex:none}.qr-menu .danger{color:#b42318}'
    ':root[data-theme="dark"] .qr-menu{background:#1e2533;color:#e5e7eb;border-color:rgba(255,255,255,.12)}:root[data-theme="dark"] .qr-menu .danger{color:#f97066}'
    ':root[data-theme="dark"] .qr-menu>a:hover,:root[data-theme="dark"] .qr-menu>button:hover{background:rgba(255,255,255,.08)}'
    '@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .qr-menu{background:#1e2533;color:#e5e7eb;border-color:rgba(255,255,255,.12)}:root:not([data-theme="light"]) .qr-menu .danger{color:#f97066}'
    ':root:not([data-theme="light"]) .qr-menu>a:hover,:root:not([data-theme="light"]) .qr-menu>button:hover{background:rgba(255,255,255,.08)}}'
    'tr.qr-detail>td{background:#f8fafc;padding:10px 14px}'
    'tr.qr-detail dl{display:grid;grid-template-columns:max-content 1fr;gap:4px 16px;margin:0;font-size:13px}'
    'tr.qr-detail dt{color:#64748b}tr.qr-detail dd{margin:0}'
    ':root[data-theme="dark"] tr.qr-detail>td{background:#1a2030}'
    '@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) tr.qr-detail>td{background:#1a2030}}'
    '#qr-info{position:absolute;z-index:2147483646;max-width:min(320px,calc(100vw - 32px));box-sizing:border-box;background:#0f172a;color:#fff;'
    'font:500 13px/1.45 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;padding:10px 12px;border-radius:10px;box-shadow:0 8px 24px rgba(15,23,42,.25)}'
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
      if (t === g){ e.preventDefault(); fermerFenetre(g); return true; }
      // un lien posé dans la fenêtre suit la navigation de la maquette (ci-dessous), jamais son href brut, hors de la
      // maquette (page 404) : le voile « affichage » ne vaut que pour un clic sur le voile lui-même
      var lv = t.closest('a[href]'); if (lv && lv !== g && g.contains(lv)) return false;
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
    var mot = /^retirer le mot-cl/i.test(lab) && g.closest('.pv-mot'); if (mot){ mot.remove(); return true; }
    if (da === 'ppadd'){ var sec = g.closest('section'), pals = sec ? sec.querySelectorAll('li.pv-pal:not(.fin)') : [];
      if (pals.length){ var dp = pals[pals.length - 1], cp = dp.cloneNode(true); cp.classList.remove('amots');
        cp.querySelectorAll('.pv-mot').forEach(function(x){ x.remove(); });
        cp.querySelectorAll('input').forEach(function(x){ x.value = ''; x.setAttribute('value', ''); });
        cp.querySelectorAll('[id]').forEach(function(x){ x.removeAttribute('id'); });
        dp.parentElement.insertBefore(cp, dp.nextSibling); return true; } }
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
  function manifeste(){
    if (!PM) PM = fetch('manifeste.json', {cache:'no-cache'}).then(function(r){ if (!r.ok) throw new Error('manifeste'); return r.json(); }).then(function(j){
      j.idx = {}; Object.keys(j.parties).forEach(function(nn){ var t = {}; j.parties[nn].pages.forEach(function(p, i){ t[p[0]] = i; }); j.idx[nn] = t; });
      MAN = j; return j; });
    PM.catch(function(){ PM = null; });
    return PM; }
  function partie(nn){
    if (!cache[nn]) cache[nn] = manifeste().then(function(m){ if (!m.parties[nn]) throw new Error('partie'); return fetch(m.parties[nn].fichier, {cache:'no-cache'}); }).then(function(r){ if (!r.ok) throw new Error('donnees'); return r.json(); }).then(function(j){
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
      barre(autre); fenetres(); nettoyer(); window.scrollTo(0, 0);
      // la page « Aide et contact » garde son propre programme (recherche, cartes, réponses) : il se relance à chaque ouverture
      var ap = D.getElementById('ai-prog'); if (ap){ var ns = D.createElement('script'); ns.textContent = ap.textContent; ap.replaceWith(ns); }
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
    if (enteteClic(t, e)) return;
    var x = t.closest('[data-essai="hors"],[data-essai="manque"],[data-essai="a-decider"]');
    if (x){ e.preventDefault(); bulle(x.getAttribute('data-essai') === 'hors' ? 'Cet écran n’est pas encore relié dans la maquette.' : 'Cet écran n’est pas encore dessiné.', 2400); return; }
    if (D.getElementById('ai-donnees') && t.closest('[data-rub],[data-q],[data-accueil],[data-ouvre],#ai-vider')) return;
    if (gestes(t, e)) return;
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
      if (i != null){ var h = '#p-' + nn + '-' + i;
        // lien vers la page affichée : l’adresse ne change pas ; si une fenêtre y a été fermée sur place, la page se
        // redessine et la fenêtre se rouvre
        if (h !== location.hash) location.hash = h; else if (D.querySelector('.qr-ferme')) montrerPage(nn, i); }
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
