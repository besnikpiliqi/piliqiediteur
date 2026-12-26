# Porte du lot W26b : les 104 boutons restants du relevé 6.
#
#   flock /tmp/claude-0/s/776445562285/scratchpad/etude-w20/verif/porte.lock \
#     python3 -I /tmp/claude-0/s/776445562285/scratchpad/etude-w20/verif/porte-lot-w26b.py [--dessin]
#
# --dessin : seulement les parties A, B, C et D (ce que le dessinateur doit mener à 0 problème) ;
# sans option : aussi la partie E (reliure effective dans la maquette cliquable, après l'intégration faite par Claude).
#
# A. Décisions : chacun des 104 a une décision (travail/W26/decisions-w26b.json), du bon élément, d'une sorte connue.
# B. Cibles et droits : chaque cible existe (page de la maquette cliquable, ou page nouvelle du lot), un lien « hors » vise
#    une autre partie servie, le lien est permis (même compte, autre exemple du même côté, passage entre les deux espaces de
#    Claire D. ; jamais cabinet ↔ société, jamais éditeur ↔ autre compte), et relier.py le relierait (niveau 0 à 2).
# C. Pages nouvelles : les contrôles de consignes-w20.md (porte-w20.py) : fichier, <title>, bande « Nouvel écran » qui cite
#    une règle, aucune marque de travail ni étiquette à l'écran, quatre images plus récentes que la page, aucune alerte
#    « contraste » ou « TROP HAUTE », liens du lot (lots/W26b-liens.json) et liens attendus, page d'après ouverte par un lien,
#    LISEZMOI ; en plus : ni « magasin », ni citation de règle ou de question (« .md », « (Q12.3) ») hors de la bande.
# D. Pages corrigées : état noté avant le dessin (travail/W26b/reindexer.py --noter : empreintes des pages de départ et des
#    pages à corriger), copie d'avant gardée (travail/W26/avant/W26b/) égale à la page notée, page changée, ce qui doit disparaître a disparu, ce qui
#    doit apparaître est là, quatre images plus récentes, aucune marque de travail ni citation hors de la bande, ligne du
#    LISEZMOI ; liens des pages corrigées (lots/W26b-liens-pages-corrigees.json, une entrée par bouton) ; pages de départ
#    égales à l'état noté ; fichiers suivis : aucun fichier depart-*, m01.js, piliqi-demo.html, maquette/ ni cahier 6 ou 7 changé.
# E. Reliure (sans --dessin) : pages nouvelles et corrigées dans l'inventaire et la galerie de leur partie, inventaire à jour
#    des corrections, aucune erreur du moteur sur une page du lot, décisions d'avant des pages corrigées recalées et
#    appliquées (reindexer.py --recaler), index de chaque décision égal à celui de son bouton (sinon : reindexer.py --ecrire),
#    décision appliquée dans le moteur (decisions.json fusionné et _reliure.json) et lien effectif ; aucun bouton des pages
#    nouvelles et corrigées sans écran (« à dessiner », ou « hors » sans lien).
#
# Écrit verif/o-porte-lot-w26b.txt. Code de sortie 1 s'il reste un problème.
import html
import json
import os
import re
import subprocess
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
W = R + 'etude-w20/'
M = R + 'maquette-cliquable/moteur/'
LOT = 'W26b'
DECISIONS = W + 'travail/W26/decisions-w26b.json'
LES104 = W + 'travail/W26b/les-104.json'
RELEVE6 = W + 'travail/W25/releve-6.json'
AVANT = W + 'travail/W26/avant/W26b/'
RESOLUES = W + 'travail/W26/decisions-w26b-resolues.json'
RECALEES = W + 'travail/W26/decisions-w26b-recalees.json'
NOTE = W + 'travail/W26b/avant-dessin.json'
SORTES = {'page', 'hors', 'affichage', 'sans_effet', 'laisser'}

sys.path.insert(0, M)
from bs4 import BeautifulSoup  # noqa: E402
from commun import (norm, meme_compte, autre_exemple, menu_autre_exemple, passage_entre_espaces, corps_seul,  # noqa: E402
                    extraire, PARTIE_ROLES)
import decisions as DEC  # noqa: E402
from assembler import lire_index  # noqa: E402
from relier import repli_permis, CARTE  # noqa: E402
import importlib.util  # noqa: E402

_spec = importlib.util.spec_from_file_location('reindexer', W + 'travail/W26b/reindexer.py')
REIDX = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(REIDX)

MARQ = re.compile(r'class="([^"]*)"')
MAUV = {'ajout', 'ajout-col', 'ajout-ligne', 'correction', 'correction--ligne', 'correction--bloc', 'correction--suite'}
BANDE = re.compile(r'<aside\b[^>]*\bclass="annotation"[^>]*>.*?</aside>', re.S)


def lire_json(f):
    with open(f, encoding='utf8') as h:
        return json.load(h)


def lire(f):
    with open(f, encoding='utf-8') as h:
        return h.read()


_inv, _fin, _serv, _src, _err = {}, {}, {}, {}, {}


def inventaire(nn):
    if nn not in _inv:
        f = M + 'parties/%s/inventaire.json' % nn
        _inv[nn] = {p['page']: p for p in lire_json(f)['pages']} if os.path.isfile(f) else {}
    return _inv[nn]


def final(nn):
    if nn not in _fin:
        inv, dec = DEC.charger(nn)
        _fin[nn], _err[nn], _ = DEC.fusionner(inv, dec)
    return _fin[nn]


def servies(nn):
    if nn not in _serv:
        try:
            _serv[nn] = {p[0] for p in lire_index(nn)[0]}
        except (OSError, SystemExit):
            _serv[nn] = set()
    return _serv[nn]


def sources(nn):
    if nn not in _src:
        f = M + 'parties/%s/sources.json' % nn
        _src[nn] = lire_json(f) if os.path.isfile(f) else {}
    return _src[nn]


def texte_visible(s):
    """Texte de l'écran, sans la bande, ni script, ni style, ni le <head>."""
    b = s[s.find('<body'):] if '<body' in s else s
    b = BANDE.sub(' ', b)
    b = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', b, flags=re.S)
    return norm(html.unescape(re.sub(r'<[^>]+>', ' ', b)))


def elements_du_fichier(f):
    """Éléments cliquables de la page (même lecture que inventaire.py), sans ceux de la bande."""
    soup = BeautifulSoup(corps_seul(lire(f)), 'html.parser')
    return [{'zone': e['zone'], 'libelle': e['libelle']} for e in extraire(soup) if e['zone'] != 'note']


def localiser(x, elements):
    """Index actuels du bouton d'une décision (même recherche que travail/W26b/reindexer.py : zone, libellé, contexte, rang)."""
    return REIDX.localiser(x, elements)


def niveau(a, b):
    """Niveau du lien de relier.py d'un compte a vers une page du compte b (3 : refusé)."""
    if not norm(a) or not norm(b) or meme_compte(a, b) or passage_entre_espaces(a, b):
        return 0
    if repli_permis(a, b, True):
        return 1
    if repli_permis(a, b, False):
        return 2
    return 3


def main():
    dessin_seul = '--dessin' in sys.argv
    probs = {k: [] for k in 'ABCDE'}
    avert = []
    lot = lire_json(W + 'lots/%s.json' % LOT)
    ecrans = lot['ecrans']
    corriger = lot['pages_a_corriger']
    nouvelles = {(e['partie'], e['page_nouvelle']): e for e in ecrans}
    par_id = {e['id']: e for e in ecrans}
    a_corriger = {'%s:%s' % (c['partie'], c['page']): c for c in corriger}

    def compte_de(nn, pg):
        """Compte d'une page : inventaire, sinon le compte prévu d'une page nouvelle du lot."""
        p = inventaire(nn).get(pg)
        if p is not None:
            return p['compte']
        e = nouvelles.get((nn, pg))
        return e['who'] if e else None

    # ------------------------------------------------------------------ A. décisions
    les = lire_json(LES104)
    rel = {(x['partie'], x['page'], x['i'], norm(x['libelle'])) for x in lire_json(RELEVE6)}
    if len(les) != 104:
        probs['A'].append('les-104.json : %d boutons au lieu de 104' % len(les))
    for k, e in enumerate(les):
        if (e['partie'], e['page'], e['i'], norm(e['libelle'])) not in rel:
            probs['A'].append('#%d %s:%s #%d : absent du relevé 6' % (k, e['partie'], e['page'], e['i']))
    try:
        dec = lire_json(DECISIONS)
    except (OSError, ValueError) as ex:
        probs['A'].append('décisions illisibles : %s' % ex)
        dec = []
    try:
        resolues = lire_json(RESOLUES) if os.path.isfile(RESOLUES) else []
    except ValueError as ex:
        probs['A'].append('décisions résolues illisibles : %s' % ex)
        resolues = []
    par_n = {}
    for x in dec + resolues:
        par_n.setdefault(x.get('n'), []).append(x)
    for x in resolues:
        if x.get('decision') != 'laisser' or x.get('resolue_par') not in a_corriger:
            probs['A'].append('#%s : décision résolue qui n’est pas un « laisser » d’une page à corriger' % x.get('n'))
    for k, e in enumerate(les):
        xs = par_n.get(k)
        if not xs:
            probs['A'].append('#%d %s:%s #%d « %s » : aucune décision' % (k, e['partie'], e['page'], e['i'], e['libelle']))
            continue
        for x in xs:
            ou = '#%d %s:%s « %s »' % (k, e['partie'], e['page'], e['libelle'][:50])
            zx = e['zone'] if x.get('toutes_occurrences') else x.get('zone')
            if (x.get('partie'), x.get('page'), zx, norm(x.get('libelle'))) != (e['partie'], e['page'], e['zone'], norm(e['libelle'])):
                probs['A'].append('%s : la décision ne porte pas sur ce bouton' % ou)
            if x.get('decision') not in SORTES:
                probs['A'].append('%s : décision inconnue %s' % (ou, x.get('decision')))
            if not norm(x.get('raison')):
                probs['A'].append('%s : raison absente' % ou)
            if x.get('decision') == 'laisser' and x.get('corriger') not in a_corriger:
                probs['A'].append('%s : « laisser » sans page à corriger du lot' % ou)
            if x.get('dessin') and x['dessin'] not in par_id:
                probs['A'].append('%s : dessin %s inconnu du lot' % (ou, x['dessin']))
    for n in par_n:
        if not isinstance(n, int) or not 0 <= n < len(les):
            probs['A'].append('décision de numéro inconnu : %s' % n)

    # ------------------------------------------------------------------ B. cibles et droits
    for x in dec:
        d = x.get('decision')
        if d not in ('page', 'hors'):
            continue
        nn, pg = x['partie'], x['page']
        ou = '#%s %s:%s « %s »' % (x.get('n'), nn, pg, x['libelle'][:50])
        if d == 'page':
            mm, cible = nn, x.get('cible') or ''
            if cible == pg:
                probs['B'].append('%s : lien vers la page elle-même' % ou)
                continue
        else:
            if ':' not in (x.get('cible_hors') or ''):
                probs['B'].append('%s : cible_hors absente' % ou)
                continue
            mm, cible = x['cible_hors'].split(':', 1)
            if mm == nn:
                probs['B'].append('%s : cible_hors dans la même partie' % ou)
            if mm == PARTIE_ROLES:
                probs['B'].append('%s : une page de référence (roles) n’est jamais une arrivée' % ou)
        nouvelle = (mm, cible) in nouvelles
        if x.get('dessin'):
            e = par_id.get(x['dessin'])
            if not e or (e['partie'], e['page_nouvelle']) != (mm, cible):
                probs['B'].append('%s : la cible %s:%s n’est pas la page nouvelle %s' % (ou, mm, cible, x['dessin']))
        b = compte_de(mm, cible)
        if b is None:
            probs['B'].append('%s : page cible introuvable %s:%s' % (ou, mm, cible))
            continue
        if not nouvelle:
            src = sources(mm).get(cible)
            if not src or not os.path.isfile(src):
                probs['B'].append('%s : fichier de la page cible absent %s:%s' % (ou, mm, cible))
            if d == 'hors' and cible not in servies(mm):
                probs['B'].append('%s : %s:%s n’est pas dans la galerie de sa partie (relier.py l’ignore)' % (ou, mm, cible))
        a = compte_de(nn, pg) or x.get('compte') or ''
        zone = x['zone']
        if d == 'page':
            ok = (not norm(b) or meme_compte(a, b) or menu_autre_exemple(a, b)) if zone in ('menu', 'entete') \
                else autre_exemple(a, b) is not None
            if not ok:
                probs['B'].append('%s : lien refusé de « %s » vers « %s » (%s:%s)' % (ou, a, b, mm, cible))
        else:
            if zone == 'menu' and not CARTE.search(x['libelle']):
                ok = not norm(b) or meme_compte(a, b) or menu_autre_exemple(a, b)
            else:
                ok = niveau(a, b) < 3
            if not ok:
                probs['B'].append('%s : relier.py refuserait le lien de « %s » vers « %s » (%s:%s)' % (ou, a, b, mm, cible))
            elif autre_exemple(a, b) is None:
                probs['B'].append('%s : lien entre un compte de cabinet et un compte de société (%s:%s)' % (ou, mm, cible))

    # ------------------------------------------------------------------ C. pages nouvelles (contrôles de porte-w20.py)
    pages = {}
    for e in ecrans:
        d = EC + e['dossier'] + '/'
        if not os.path.isfile(d + e['page_nouvelle'] + '.html'):
            probs['C'].append('%s : page nouvelle à dessiner : %s/%s.html' % (e['id'], e['dossier'], e['page_nouvelle']))
            continue
        pages[e['page_nouvelle']] = (e['dossier'], e)
        for f in sorted(os.listdir(d)):
            if f.startswith(e['page_nouvelle'] + '-apres') and f.endswith('.html'):
                pages[f[:-5]] = (e['dossier'], e)
    try:
        rap = lire_json(R + 'dessin-1d/ECH-%s/rapport-cumule.json' % LOT)
    except (OSError, ValueError):
        rap = {}

    def controle_ecran(n, f, s, nouvelle, gr):
        hors = BANDE.sub('', s)
        for c in MARQ.findall(hors):
            mauv = MAUV & set(c.split())
            if mauv:
                probs[gr].append('%s : marque de travail à l’écran : class="%s"' % (n, c))
                break
        if re.search(r'data-etiquette="(Ajout|Correction proposée|Nouvel écran|Nouveau|Changé|Retiré)"', hors):
            probs[gr].append('%s : étiquette de travail (data-etiquette) à l’écran' % n)
        vis = texte_visible(s)
        if re.search(r'\bmagasins?\b', vis, re.I):
            probs[gr].append('%s : le mot « magasin » à l’écran' % n)
        if re.search(r'\.md\b|\(Q\d+(\.\d+)*\)|\bQW?\d+-\d+\b', vis):
            probs[gr].append('%s : citation de règle ou de question à l’écran (hors de la bande)' % n)
        for v in ('clair-1280', 'clair-390', 'sombre-1280', 'sombre-390'):
            im = os.path.join(os.path.dirname(f), '%s-%s.webp' % (n, v))
            if not os.path.isfile(im):
                probs[gr].append('%s : image absente %s' % (n, v))
            elif os.path.getmtime(im) + 2 < os.path.getmtime(f):
                probs[gr].append('%s : image %s plus vieille que la page (recapturer)' % (n, v))
        for a in rap.get(n, []):
            if 'contraste' in a or 'TROP HAUTE' in a:
                probs[gr].append('%s : alerte %s' % (n, a[:160]))

    for n, (dos, e) in pages.items():
        f = EC + dos + '/' + n + '.html'
        s = lire(f)
        dep = EC + e['depart']['chemin']
        t = re.search(r'<title>(.*?)</title>', s, re.S)
        if not t:
            probs['C'].append('%s : pas de <title>' % n)
        elif os.path.isfile(dep):
            t0 = re.search(r'<title>(.*?)</title>', lire(dep), re.S)
            if t0 and t0.group(1).strip() == t.group(1).strip():
                probs['C'].append('%s : <title> resté celui de la page de départ' % n)
        m = BANDE.search(s)
        if not m:
            probs['C'].append('%s : pas de bande <aside class="annotation">' % n)
        else:
            lis = re.findall(r'<li>(.*?)</li>', m.group(0), re.S)
            if not lis or 'marque--nouveau' not in lis[0] or 'Nouvel écran' not in lis[0]:
                probs['C'].append('%s : la première ligne de la bande n’est pas « Nouvel écran »' % n)
            elif not re.search(r'\.md l\. \d', m.group(0)):
                probs['C'].append('%s : la bande ne cite aucune règle (fichier .md l. n)' % n)
        nom = norm(e['who']).split(' ', 1)[1] if ' ' in norm(e['who']) else e['who']
        personne = ' '.join(nom.split()[:2])
        if personne not in texte_visible(s):
            probs['C'].append('%s : le compte « %s » ne se lit pas à l’écran' % (n, personne))
        controle_ecran(n, f, s, True, 'C')
    corr_l = {c_['page']: c_ for c_ in corriger}
    cibles = set()
    tous_liens = {}
    for fichier, gr, admis, requis in (('%s-liens.json' % LOT, 'C', pages, True),
                                       ('%s-liens-pages-corrigees.json' % LOT, 'D', corr_l, True)):
        try:
            liens = lire_json(W + 'lots/' + fichier)
            if not isinstance(liens, list):
                probs[gr].append('%s : pas un tableau' % fichier)
                liens = []
        except FileNotFoundError:
            if requis:
                probs[gr].append('liens : fichier lots/%s à écrire' % fichier)
            liens = []
        except ValueError as ex:
            probs[gr].append('%s : JSON illisible (%s)' % (fichier, ex))
            liens = []
        tous_liens[fichier] = liens
        for i, l in enumerate(liens):
            ou = '%s[%d]' % (fichier, i)
            if not isinstance(l, dict) or not {'page', 'libelle', 'cible'} <= set(l):
                probs[gr].append('%s : il faut page, libelle, cible' % ou)
                continue
            if l['page'] not in admis:
                probs[gr].append('%s : page %s hors de ce fichier (%s)' % (ou, l['page'],
                                 'pages nouvelles seulement' if gr == 'C' else 'pages corrigées seulement'))
                continue
            chemin = pages[l['page']][0] + '/' + l['page'] + '.html' if gr == 'C' else corr_l[l['page']]['chemin']
            if not os.path.isfile(EC + chemin):
                continue
            s = lire(EC + chemin)
            lib = l['libelle'].strip()
            if lib and html.escape(lib, quote=False) not in s and lib not in s and html.escape(lib) not in s:
                probs[gr].append('%s : libellé « %s » absent de %s' % (ou, lib[:60], l['page']))
            c = l['cible']
            if c in ('depart', 'affichage'):
                continue
            if ':' not in c:
                probs[gr].append('%s : cible mal écrite %s' % (ou, c))
                continue
            cn, cp = c.split(':', 1)
            if cp == l['page']:
                probs[gr].append('%s : lien vers la page elle-même (écrire "affichage")' % ou)
                continue
            if (cn, cp) not in nouvelles and compte_de(cn, cp) is None:
                probs[gr].append('%s : cible introuvable %s (%s)' % (ou, c, l['libelle']))
                continue
            cibles.add(cp)
            a = pages[l['page']][1]['who'] if gr == 'C' else corr_l[l['page']]['who']
            if autre_exemple(a, compte_de(cn, cp)) is None:
                probs[gr].append('%s : lien entre cabinet et société %s' % (ou, c))
    for e in ecrans + corriger:
        pg_ = e.get('page_nouvelle') or e['page']
        fichier = '%s-liens.json' % LOT if 'page_nouvelle' in e else '%s-liens-pages-corrigees.json' % LOT
        if 'page_nouvelle' in e and pg_ not in pages:
            continue
        for la in e.get('liens_attendus', []):
            if not any(isinstance(l, dict) and l.get('page') == pg_ and norm(l.get('libelle')) == norm(la['libelle'])
                       and l.get('cible') == la['cible'] for l in tous_liens.get(fichier, [])):
                probs['C' if 'page_nouvelle' in e else 'D'].append('%s : lien attendu absent de %s : « %s » → %s'
                                                                   % (e['id'], fichier, la['libelle'], la['cible']))
    for n in pages:
        if re.search(r'-apres(-\d+)?$', n) and n not in cibles and n != pages[n][1]['page_nouvelle']:
            probs['C'].append('%s : page d’après qu’aucun lien du lot n’ouvre' % n)
    lz = EC + 'images-module-1d/LISEZMOI-ECH-%s.md' % LOT
    lz_t = lire(lz) if os.path.isfile(lz) else None
    if lz_t is None:
        probs['C'].append('LISEZMOI-ECH-%s.md à écrire' % LOT)
    else:
        if '| Id | Dossier | Page | Titre | Compte | Sorte | Ce qui se montre | Règles |' not in lz_t:
            probs['C'].append('LISEZMOI : en-tête du tableau inexact')
        for n in list(pages) + [c['page'] for c in corriger]:
            if not re.search(r'\|\s*%s\s*\|' % re.escape(n), lz_t):
                probs['C'].append('LISEZMOI : pas de ligne pour %s' % n)

    # ------------------------------------------------------------------ D. pages corrigées
    # integrer.py corrigees donne la k-ième entrée d'un libellé au k-ième bouton de ce libellé : une entrée par bouton
    for l_page, c_ in corr_l.items():
        lz_ = [l for l in tous_liens.get('%s-liens-pages-corrigees.json' % LOT, []) if isinstance(l, dict) and l.get('page') == l_page]
        if not lz_ or not os.path.isfile(EC + c_['chemin']):
            continue
        els_ = elements_du_fichier(EC + c_['chemin'])
        for lib in {norm(l.get('libelle')) for l in lz_}:
            n_l = sum(1 for l in lz_ if norm(l.get('libelle')) == lib)
            n_e = sum(1 for e in els_ if norm(e['libelle']) == lib)
            if n_l != n_e:
                probs['D'].append('%s : « %s » : %d lien%s pour %d bouton%s de ce libellé (une entrée par bouton, dans l’ordre de la page)'
                                  % (l_page, lib[:50], n_l, '' if n_l < 2 else 's', n_e, '' if n_e < 2 else 's'))
    try:
        note = lire_json(NOTE) if os.path.isfile(NOTE) else None
    except ValueError as ex:
        probs['D'].append('état d’avant le dessin illisible : %s' % ex)
        note = None
    if note is None:
        probs['D'].append('état d’avant le dessin à noter (après l’intégration de W26, avant le dessin) : '
                          'python3 -I %stravail/W26b/reindexer.py --noter' % W)
    else:
        for e in ecrans:
            ch = e['depart']['chemin']
            if ch not in note.get('departs', {}):
                probs['D'].append('%s : page de départ %s absente de l’état noté' % (e['id'], ch))
            elif os.path.isfile(EC + ch) and REIDX.empreinte(EC + ch) != note['departs'][ch]:
                probs['D'].append('%s : page de départ changée depuis l’état noté : %s' % (e['id'], ch))
        for c in corriger:
            k_ = '%s:%s' % (c['partie'], c['page'])
            if k_ not in note.get('pages', {}):
                probs['D'].append('%s : page à corriger absente de l’état noté' % c['id'])
            elif os.path.isfile(AVANT + c['chemin'].replace('/', '__')) \
                    and REIDX.empreinte(AVANT + c['chemin'].replace('/', '__')) != note['pages'][k_]['sha256']:
                probs['D'].append('%s : la copie d’avant n’est pas la page notée avant le dessin' % c['id'])
    for c in corriger:
        f = EC + c['chemin']
        n = c['page']
        if not os.path.isfile(f):
            probs['D'].append('%s : page absente %s' % (c['id'], c['chemin']))
            continue
        copie = AVANT + c['chemin'].replace('/', '__')
        s = lire(f)
        if not os.path.isfile(copie):
            probs['D'].append('%s : %s à corriger (copie d’avant à garder dans travail/W26/avant/W26b/)' % (c['id'], n))
            continue
        if lire(copie) == s:
            probs['D'].append('%s : %s pas encore corrigée' % (c['id'], n))
            continue
        els = elements_du_fichier(f)
        vis = texte_visible(s)
        for q in c.get('doit_disparaitre', []):
            if 'texte' in q and norm(q['texte']) in vis:
                probs['D'].append('%s : %s montre encore « %s »' % (c['id'], n, q['texte']))
            if 'libelle' in q and any(e['zone'] == q['zone'] and norm(e['libelle']) == norm(q['libelle']) for e in els):
                probs['D'].append('%s : %s garde le bouton « %s » (%s)' % (c['id'], n, q['libelle'], q['zone']))
        for q in c.get('doit_apparaitre', []):
            if 'texte' in q and norm(q['texte']) not in vis:
                probs['D'].append('%s : %s ne montre pas « %s »' % (c['id'], n, q['texte']))
            if 'libelle' in q and not any(e['zone'] == q['zone'] and norm(e['libelle']) == norm(q['libelle']) for e in els):
                probs['D'].append('%s : %s n’a pas « %s » (%s)' % (c['id'], n, q['libelle'], q['zone']))
        m = BANDE.search(s)
        if not m or 'Changé' not in m.group(0):
            avert.append('%s : la bande de %s ne dit pas ce qui a changé (ligne « Changé »)' % (c['id'], n))
        controle_ecran(n, f, s, False, 'D')
    st = subprocess.run(['git', '-C', R + 'maquette', 'status', '--porcelain'], capture_output=True, text=True).stdout
    corr = {'maquette-et-cahier/en-cours/' + c['chemin'] for c in corriger}
    for l in st.splitlines():
        p = l[3:].strip().strip('"')
        if '/depart-' in p or os.path.basename(p).startswith('depart-') or p.endswith('m01.js') or p.endswith('piliqi-demo.html') \
                or p.startswith('maquette-et-cahier/maquette/') or re.search(r'cahier/(6|7)-', p):
            probs['D'].append('fichier interdit changé : %s' % p)
        elif l.startswith('??'):
            continue
        elif p not in corr:
            avert.append('fichier suivi changé (peut-être un autre lot) : %s' % p)

    # ------------------------------------------------------------------ E. reliure effective (après l'intégration)
    if not dessin_seul:
        reliure = lire_json(M + '_reliure.json').get('liens', {})
        for (nn, pg), e in nouvelles.items():
            if pg not in inventaire(nn):
                probs['E'].append('%s : %s:%s pas encore dans l’inventaire (integrer.py galeries %s, preparer %s)' % (e['id'], nn, pg, LOT, LOT))
            elif pg not in servies(nn):
                probs['E'].append('%s : %s:%s pas dans la galerie de sa partie' % (e['id'], nn, pg))
        for c in corriger:
            p = inventaire(c['partie']).get(c['page'])
            if p is None:
                probs['E'].append('%s : %s:%s absente de l’inventaire' % (c['id'], c['partie'], c['page']))
                continue
            for q in c.get('doit_disparaitre', []):
                if 'libelle' in q and any(e['zone'] == q['zone'] and norm(e['libelle']) == norm(q['libelle']) for e in p['elements']):
                    probs['E'].append('%s : l’inventaire de %s garde « %s » (refaire l’inventaire de la partie %s)' % (c['id'], c['page'], q['libelle'], c['partie']))
        for x in dec:
            nn, pg = x['partie'], x['page']
            ou = '#%s %s:%s « %s »' % (x.get('n'), nn, pg, x['libelle'][:50])
            p = inventaire(nn).get(pg)
            if p is None:
                probs['E'].append('%s : page absente de l’inventaire' % ou)
                continue
            ici = localiser(x, p['elements'])
            if x['decision'] == 'laisser':
                if ici:
                    probs['E'].append('%s : le bouton est encore sur la page (page %s à corriger)' % (ou, x.get('corriger')))
                continue
            if not ici:
                probs['E'].append('%s : bouton introuvable sur la page (zone %s, rang %s)' % (ou, x['zone'], x.get('rang')))
                continue
            if not x.get('toutes_occurrences') and x['index'] != ici[0]:
                probs['E'].append('%s : index %s devenu %s (travail/W26b/reindexer.py --ecrire)' % (ou, x['index'], ici[0]))
            if x.get('toutes_occurrences'):
                notes = {y['index'] for y in dec if y.get('n') == x.get('n')}
                if notes != set(ici):
                    probs['E'].append('%s : occurrences %s notées, %s sur la page (travail/W26b/reindexer.py --ecrire)' % (ou, sorted(notes), ici))
            for i in ([x['index']] if x['index'] in ici else ici[:1]):
                fz = final(nn).get(pg, {}).get(i)
                if fz is None:
                    probs['E'].append('%s : aucune décision finale dans le moteur' % ou)
                    continue
                act = fz.get('action')
                lien = reliure.get(nn, {}).get(pg, {}).get(str(i))
                if x['decision'] == 'page':
                    if act != 'page' or fz.get('cible') != x['cible']:
                        probs['E'].append('%s : décision pas encore appliquée (moteur : %s %s)' % (ou, act, fz.get('cible') or ''))
                elif x['decision'] == 'hors':
                    if act != 'hors':
                        probs['E'].append('%s : décision pas encore appliquée (moteur : %s)' % (ou, act))
                    elif not lien:
                        probs['E'].append('%s : « hors » sans lien dans _reliure.json (relancer relier.py)' % ou)
                    elif not (x['zone'] == 'menu' and CARTE.search(x['libelle'])) and lien.split('|')[0] != x['cible_hors']:
                        avert.append('%s : relier.py mène à %s au lieu de %s' % (ou, lien, x['cible_hors']))
                elif x['decision'] in ('affichage', 'sans_effet') and act != x['decision']:
                    probs['E'].append('%s : décision pas encore appliquée (moteur : %s)' % (ou, act))
        pages_lot = list(nouvelles) + [(c['partie'], c['page']) for c in corriger]
        for nn in sorted({nn for nn, _ in pages_lot}):
            final(nn)
            for m in _err.get(nn, []):
                if any(('« %s »' % pg) in m or ('(%s #' % pg) in m for nn2, pg in pages_lot if nn2 == nn):
                    probs['E'].append('moteur, partie %s : %s' % (nn, m[:200]))
        if note and note.get('pages'):
            try:
                rec = lire_json(RECALEES) if os.path.isfile(RECALEES) else None
            except ValueError:
                rec = None
            if rec is None:
                probs['E'].append('décisions des pages corrigées à recaler : python3 -I %stravail/W26b/reindexer.py --recaler --ecrire, '
                                  'puis controle-propositions.py et reporter-propositions.py sur %s' % (W, RECALEES))
            else:
                for y in rec:
                    fz = final(y['partie']).get(y['page'], {}).get(y['index'], {})
                    ok = fz.get('action') == y['decision'] and (y['decision'] != 'page' or fz.get('cible') == y['cible']) \
                        and (y['decision'] != 'hors' or fz.get('cible_hors') == y.get('cible_hors'))
                    if not ok:
                        probs['E'].append('%s:%s #%d « %s » : décision recalée pas appliquée (moteur : %s)'
                                          % (y['partie'], y['page'], y['index'], y['libelle'][:40], fz.get('action')))
        reste = []
        for (nn, pg) in pages_lot:
            p = inventaire(nn).get(pg)
            if p is None:
                continue
            for e in p['elements']:
                if e['zone'] == 'note' or (p.get('a_fenetre') and e['zone'] != 'fenetre'):
                    continue
                fz = final(nn).get(pg, {}).get(e['i'], {})
                act = fz.get('action')
                if act == 'a_dessiner' or (act == 'hors' and not reliure.get(nn, {}).get(pg, {}).get(str(e['i']))):
                    reste.append('%s:%s #%d « %s » (%s)' % (nn, pg, e['i'], e['libelle'][:40], act))
        for r_ in reste:
            probs['E'].append('bouton sans écran sur une page du lot : %s' % r_)

    total = sum(len(v) for k, v in probs.items() if not (dessin_seul and k == 'E'))
    titres = {'A': 'décisions', 'B': 'cibles et droits', 'C': 'pages nouvelles', 'D': 'pages corrigées',
              'E': 'reliure dans la maquette cliquable'}
    lignes = ['Porte du lot %s%s : %d décisions pour %d boutons, %d pages nouvelles dessinées sur %d, %d pages à corriger'
              % (LOT, ' (dessin seul)' if dessin_seul else '', len(dec), len(les), len([e for e in ecrans if e['page_nouvelle'] in pages]),
                 len(ecrans), len(corriger))]
    for k in 'ABCDE':
        if dessin_seul and k == 'E':
            continue
        lignes.append('%s. %s : %d problème%s' % (k, titres[k], len(probs[k]), '' if len(probs[k]) < 2 else 's'))
        lignes += ['PROBLÈME : ' + m for m in probs[k]]
    lignes += ['avertissement : ' + m for m in avert[:60]]
    lignes.append('%d problème%s, %d avertissement%s' % (total, '' if total < 2 else 's', len(avert), '' if len(avert) < 2 else 's'))
    print('\n'.join(lignes))
    with open(W + 'verif/o-porte-lot-w26b.txt', 'w', encoding='utf8') as h:
        h.write('\n'.join(lignes) + '\n')
    return 1 if total else 0


if __name__ == '__main__':
    sys.exit(main())
