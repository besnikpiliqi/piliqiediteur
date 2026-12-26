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
#    Claire D. ; jamais cabinet ↔ société, jamais éditeur ↔ autre compte), et relier.py le relierait (niveau 0 à 2). Une page
#    d'un autre compte est "au_plus_proche", jamais prise quand le compte a la sienne ; un libellé qui est aussi une entrée
#    du menu de la page mène où elle mène.
# C. Pages nouvelles : les contrôles de consignes-w20.md (porte-w20.py) : fichier, <title>, bande « Nouvel écran » qui cite
#    une règle, aucune marque de travail ni étiquette à l'écran, quatre images plus récentes que la page, aucune alerte
#    « contraste » ou « TROP HAUTE », liens du lot (lots/W26b-liens.json) et liens attendus, page d'après ouverte par un lien,
#    LISEZMOI ; en plus : ni « magasin », ni citation de règle ou de question (« .md », « (Q12.3) ») hors de la bande, les textes
#    exigés et interdits de chaque page (CONTENU) ; alertes « défilement de côté » et « hors de l'écran » refusées à 1280.
# D. Pages corrigées : état noté avant le dessin (travail/W26b/reindexer.py --noter : empreintes des pages de départ et des
#    pages à corriger), copie d'avant gardée (travail/W26/avant/W26b/) égale à la page notée, page changée, ce qui doit disparaître a disparu, ce qui
#    doit apparaître est là, quatre images plus récentes, aucune marque de travail ni citation hors de la bande, ligne du
#    LISEZMOI ; liens des pages corrigées (lots/W26b-liens-pages-corrigees.json, une entrée par bouton) ; pages de départ
#    égales à l'état noté ; fichiers suivis : aucun fichier depart-*, m01.js, piliqi-demo.html, maquette/ ni cahier 6 ou 7 changé ;
#    ligne « Changé » avec sa règle en tête de bande, menu ouvert de C1, menu de REF-5 et reste inchangé (C2 à C6), compteurs
#    (C7 à C10) ; avec --dessin : galeries, plan, données fixes et moteur inchangés depuis l'état noté.
# E. Reliure (sans --dessin) : pages nouvelles et corrigées dans l'inventaire et la galerie de leur partie, inventaire à jour
#    des corrections, aucune erreur du moteur sur une page du lot, décisions d'avant des pages corrigées recalées et
#    appliquées (reindexer.py --recaler), index de chaque décision égal à celui de son bouton (sinon : reindexer.py --ecrire),
#    décision appliquée dans le moteur (decisions.json fusionné et _reliure.json) et lien effectif ; aucun bouton des pages
#    nouvelles et corrigées sans écran (« à dessiner », ou « hors » sans lien).
# F. Finitions après la relecture finale (travail/W26/finitions/finitions.py) : chaque page changée par les finitions est
#    exactement sa copie d'avant les finitions plus leurs seules étapes (finitions.verifier) ; les contrôles d'égalité de C
#    et D (page de départ notée, « changé ailleurs que dans son menu ») portent sur cette copie d'avant ; en plus : textes
#    de B1 (pas de cabinet lié pour l'expert-comptable déclaré), B5 (C3), B10 (W26b-1), B13 (pas de « Question envoyée au
#    client. » derrière W26b-4 et W26b-5), B2 (W26b-2), compteurs des contrôles = lignes montrées (C7 à C10 : 5 · 2 · 0),
#    menu de REF-5 sur chaque page de Jean P. que les finitions changent (B4), rachat 2027-147 avec sa pièce (B9), onglet
#    « Livre de police » sans nombre sur les pages B9 et, sur toute page de la maquette, nombre de cet onglet égal aux
#    rachats sans pièce d'identité du livre (tour 4), profil
#    de J. Lambert (B8) ; une page des finitions (et ses images recapturées après elle) n'est plus un avertissement « autre
#    lot » de D : elle est vérifiée exactement par F.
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
EC_REEL = EC  # la référence des menus se lit toujours dans la maquette (un essai tourne EC vers des copies)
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

sys.path.insert(0, W + 'travail/W26/finitions')
import finitions as FIN  # noqa: E402

MARQ = re.compile(r'class="([^"]*)"')
MAUV = {'ajout', 'ajout-col', 'ajout-ligne', 'correction', 'correction--ligne', 'correction--bloc', 'correction--suite'}
BANDE = re.compile(r'<aside\b[^>]*\bclass="annotation"[^>]*>.*?</aside>', re.S)


def image_de_finitions(p):
    """Image d'une page des finitions, capturée après elle."""
    m_ = re.match(r'(.*)-(clair|sombre)-(1280|390)\.webp$', p)
    if not m_ or m_.group(1) + '.html' not in FIN.PAGES:
        return False
    return os.path.getmtime(EC + p) + 2 >= os.path.getmtime(EC + m_.group(1) + '.html')


# contenu exigé de chaque page nouvelle : (lu dans la fenêtre ?, textes exigés, textes interdits), hors de la bande
CONTENU = {
    'W26b-1': (True, ['JSON', 'PDF', 'Mot de passe actuel', 'Afficher le mot de passe', 'Annuler', 'Télécharger'], []),
    'W26b-2': (False, ['Déposée le 12/05/2028 par Jean P.', 'Dépôt noté : liasse fiscale 2027.'], ['(Q17.2)']),
    'W26b-3': (False, ['Charge validée : Transport de marchandises, Fret Express (FE-27-4410).', '51 884,40',
                       '117 charges validées', '9 537,43'], ['51 699,40', '116 charges', '9 500,43']),
    'W26b-4': (True, ['Carte bancaire du 23/11/2027', 'TROC MULTIMÉDIA', 'Nantes · Talensac', 'Journée du 23/11/2027',
                      'TK-NTE-2027-008041', '189,00 €', '1 paiement', 'Traitée', 'Remettre à traiter', 'Poser une question',
                      'Fermer'], ['LEBRUN', 'TK-LYN', 'Guillotière', '249,00', 'Marquer traitée', 'À traiter Lecture']),
    'W26b-5': (True, ['DV-NTE-2027-0031', 'Étienne Gaillard', '360,00 €', 'facture du dépôt-vente', 'Contrat de dépôt',
                      'Virement', '08/11/2027', 'CA-VIR-NTE', 'À traiter', 'Marquer traitée', 'Poser une question', 'Fermer'],
               ['Distrib', 'F-2027-0988', 'Léa Dupuy', 'RB-NTE', 'pièce d’identité', 'ivre de police', 'CA-ESP',
                'Clôture de caisse', '210,00']),
}
C_MENU = ('W26b-C2', 'W26b-C3', 'W26b-C4', 'W26b-C5', 'W26b-C6')
C_LIVRE = ('W26b-C7', 'W26b-C8', 'W26b-C9', 'W26b-C10')
NAV = re.compile(r'<nav\b[^>]*\bid="side"[^>]*>.*?</nav>', re.S)
REF5 = 'images-module-1d/REF-5-menu-expert-comptable-declare.html'


def espaces(t):
    return norm(re.sub(r'[\u00a0\u202f]', ' ', t or ''))


def sans_marques(s):
    """La page sans les marques de travail hors de la bande (même retrait que dessiner.py), pour comparer deux états."""
    m = BANDE.search(s)
    corps = s.find('<body')
    a, z = (m.start(), m.end()) if m else (len(s), len(s))

    def net(t):
        def classes(c):
            gardees = [x for x in c.group(1).split()
                       if x not in ('ajout', 'ajout-col', 'ajout-ligne', 'correction') and not x.startswith('correction--')]
            return ' class="%s"' % ' '.join(gardees) if gardees else ''
        t = re.sub(r'\sclass="([^"]*)"', classes, t)
        t = re.sub(r'\sdata-etiquette="[^"]*"', '', t)
        return re.sub(r'\sstyle="outline:2px dashed[^"]*"', '', t)

    return s[:corps] + net(s[corps:a]) + net(s[z:])


def menu_de(s):
    """(libellés du menu de gauche dans l'ordre, entrées allumées)."""
    n = NAV.search(BANDE.sub('', s))
    if not n:
        return [], []
    libs = [espaces(html.unescape(x)) for x in re.findall(r'<span class="nl">([^<]*)', n.group(0))]
    on = re.findall(r'<button class="ni(?: ni--version)? on"[^>]*>(?:(?!</button>).)*?<span class="nl">([^<]*)',
                    n.group(0), re.S)
    return libs, [espaces(html.unescape(x)) for x in on]


def texte_fenetre(s):
    """(texte et aria-label de la fenêtre ouverte, la fenêtre) ; ('', None) s'il n'y a pas de fenêtre role="dialog"."""
    soup = BeautifulSoup(corps_seul(s), 'html.parser')
    voile = soup.find(class_='voile')
    if not voile or not voile.find(attrs={'role': 'dialog'}):
        return '', None
    t = [voile.get_text(' ')] + [e['aria-label'] for e in voile.find_all(attrs={'aria-label': True})]
    return espaces(' '.join(t)), voile


def controle_contenu(ident, n, s, probs):
    """Ce que la page nouvelle doit montrer, et ne pas montrer."""
    dans_fenetre, exige, interdit = CONTENU[ident]
    if dans_fenetre:
        t, voile = texte_fenetre(s)
        if voile is None:
            probs.append('%s : pas de fenêtre ouverte (role="dialog") sur la page' % n)
            return
    else:
        t = espaces(texte_visible(s))
    for x in exige:
        if espaces(x) not in t:
            probs.append('%s : « %s » ne se lit pas %s' % (n, x, 'dans la fenêtre' if dans_fenetre else 'à l’écran'))
    for x in interdit:
        if espaces(x) in t:
            probs.append('%s : « %s » ne doit pas se lire %s' % (n, x, 'dans la fenêtre' if dans_fenetre else 'à l’écran'))
    if ident == 'W26b-1' and len(voile.find_all('input', checked=True)) != 2:
        probs.append('%s : les deux formats (JSON, PDF) doivent être cochés, comme sur la fenêtre du profil' % n)
    if ident == 'W26b-2':
        ref, _ = menu_de(lire(EC_REEL + REF5))
        libs, on = menu_de(s)
        if libs != ref or on != ['Impôts et taxes']:
            probs.append('%s : le menu n’est pas celui de REF-5 avec « Impôts et taxes » allumée' % n)
        i = s.find('<b>Liasse fiscale 2027 (2065 et annexes)</b>')
        ligne = s[i:s.find('</li>', i)] if i >= 0 else ''
        if not re.search(r'>\s*Faite\s*<', ligne) or 'Planifié' in ligne:
            probs.append('%s : la ligne de la liasse n’est pas « Faite »' % n)
    if ident == 'W26b-3':
        soup = BeautifulSoup(corps_seul(s), 'html.parser')
        lignes = [tr for tr in soup.select('tr.chx-r') if 'FE-27-4410' in tr.get_text()]
        if len(lignes) != 1:
            probs.append('%s : ligne FE-27-4410 trouvée %d fois' % (n, len(lignes)))
        else:
            gestes = [espaces(b.get_text(' ')) for b in lignes[0].find_all(['button', 'a'])]
            if 'Corriger' not in gestes or set(gestes) & {'Valider', 'Modifier', 'Renvoyer au client', 'Renvoyer', 'Supprimer'}:
                probs.append('%s : la ligne validée doit porter « Corriger » seulement (lu : %s)' % (n, ', '.join(gestes)))
        if not re.search(r'data-total="a_valider">\s*<dt>À valider</dt>\s*<dd[^>]*>1</dd>', s):
            probs.append('%s : « À valider » ne compte pas 1' % n)


def controle_corrigee(c, s, copie, probs):
    """Ce que la correction doit donner, au-delà de doit_disparaitre et doit_apparaitre."""
    i, n = c['id'], c['page']
    m = BANDE.search(s)
    premier = re.search(r'<ul class="annotation__liste">\s*<li>(.*?)</li>', m.group(0), re.S) if m else None
    if not premier or not premier.group(1).startswith('<b>Changé</b>') or not re.search(r'\([a-z0-9-]+\.md l\. \d', premier.group(1)):
        probs.append('%s : la bande de %s ne commence pas par « Changé » avec sa règle (fichier .md l. n)' % (i, n))
    if i == 'W26b-C1':
        soup = BeautifulSoup(corps_seul(s), 'html.parser')
        pop = soup.find(id='pop')
        gestes = [espaces(b.get_text(' ')) for b in pop.find_all(['button', 'a'])] if pop else []
        if gestes != ['Télécharger mes données', 'Votre profil', 'Déconnexion']:
            probs.append('%s : le menu du compte ouvert doit avoir ses trois entrées (lu : %s)' % (i, ', '.join(gestes) or 'aucun menu'))
        for regle in ('#app:has(>#pop){position:relative}', '#app>#pop.pop{position:absolute}'):
            if regle not in s:
                probs.append('%s : le menu ouvert recouvre la bande : règle « %s » absente' % (i, regle))
    if i in C_MENU:
        ref, _ = menu_de(lire(EC_REEL + REF5))
        libs, on = menu_de(s)
        if libs != ref:
            probs.append('%s : le menu de %s n’est pas celui de REF-5, dans l’ordre' % (i, n))
        if on != menu_de(copie)[1]:
            probs.append('%s : l’entrée allumée de %s a changé' % (i, n))
        s_ = FIN.avant(c['chemin']) if c['chemin'] in FIN.PAGES else s
        if NAV.sub('', sans_marques(s_)) != NAV.sub('', sans_marques(copie)):
            probs.append('%s : %s a changé ailleurs que dans son menu' % (i, n))
    if i in C_LIVRE:
        # finitions (B12) : les compteurs comptent les sept lignes montrées (5 satisfaisantes, 2 à surveiller, 0 anomalie)
        corps_ = BANDE.sub('', s)
        lignes_ = {k: len(re.findall(r'class="liste13__icone liste13__icone--%s"' % k, corps_))
                   for k in ('ok', 'attention', 'danger')}
        for libelle, valeur, k in (('Satisfaisants', '5', 'ok'), ('À surveiller', '2', 'attention'), ('Anomalies', '0', 'danger')):
            if not re.search(r'<span class="chiffre__libelle">%s</span>\s*<span class="chiffre__valeur">%s</span>'
                             % (libelle, valeur), s):
                probs.append('%s : le compteur « %s » de %s ne dit pas %s' % (i, libelle, n, valeur))
            if lignes_[k] != int(valeur):
                probs.append('%s : %s montre %d lignes « %s » pour un compteur « %s » à %s' % (i, n, lignes_[k], k, libelle, valeur))
        if 'ivre de police' in texte_visible(NAV.sub('', s)):
            probs.append('%s : %s parle encore du livre de police' % (i, n))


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


def entrees_des_finitions():
    """Entrées « W26-finitions » des w20.json du moteur : {(partie, page, index): entrée} (la première d'un bouton gagne)."""
    out = {}
    for nn in sorted(os.listdir(M + 'parties')):
        f = M + 'parties/%s/w20.json' % nn
        if not os.path.isfile(f):
            continue
        for x in lire_json(f).get('entrees', []):
            if x.get('w20') == 'W26-finitions':
                out.setdefault((nn, x['page'], x['index']), x)
    return out


_LF = {}


def controle_entree_des_finitions(y, z, fz, reliure):
    """Problèmes d'une décision recalée remplacée par une entrée des finitions : entrée appliquée telle quelle dans le
    moteur, lien effectif égal, destination sans défaut aux tests absolus d'un onglet (liens_finitions.defauts)."""
    nn, pg, i = y['partie'], y['page'], y['index']
    out = []
    if fz.get('action') != z['decision'] or (z['decision'] == 'page' and fz.get('cible') != z.get('cible')) \
            or (z['decision'] == 'hors' and fz.get('cible_hors') != z.get('cible_hors')):
        out.append('entrée des finitions pas appliquée (moteur : %s)' % fz.get('action'))
        return out
    if z['decision'] == 'page':
        t = nn + ':' + z['cible']
    elif z['decision'] == 'hors':
        lien = reliure.get(nn, {}).get(pg, {}).get(str(i))
        if not lien or lien.replace('|x', '') != z.get('cible_hors'):
            out.append('lien effectif %s au lieu de %s (relancer relier.py)' % (lien, z.get('cible_hors')))
            return out
        t = z['cible_hors']
    else:
        out.append('entrée des finitions sans destination (%s)' % z['decision'])
        return out
    if 'lf' not in _LF:
        sys.path.insert(0, W + 'travail/W26/finitions')
        ici_ = os.getcwd()
        import liens_finitions as lf_  # noqa: E402  (il se place dans le dossier du moteur : on revient)
        os.chdir(ici_)
        _LF['lf'] = lf_
        _LF['pages'] = lf_.charger()[1]
    lf_, pages_ = _LF['lf'], _LF['pages']
    p_ = pages_.get(nn + ':' + pg)
    if p_ is None:
        out.append('page inconnue des inventaires')
        return out
    df = lf_.defauts(pages_, p_, t, lf_.dossier(p_), norm(y['libelle']))
    if df:
        out.append('destination %s : %s' % (t, ', '.join(df)))
    return out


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
    probs = {k: [] for k in 'ABCDEF'}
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
    reliure_b = lire_json(M + '_reliure.json').get('liens', {})

    def allumee_de(mm, cible):
        src = sources(mm).get(cible)
        on = menu_de(lire(src))[1] if src and os.path.isfile(src) else []
        return on[0] if len(on) == 1 else None

    def meme_compte_meme_entree(mm, a, entree):
        return [q for q, v in inventaire(mm).items() if meme_compte(a, v['compte']) and allumee_de(mm, q) == entree]

    def cible_du_menu(nn, pg, libelle):
        """Cibles effectives de l'entrée de menu de ce libellé sur la page (vide s'il n'y en a pas ou pas encore reliée)."""
        p = inventaire(nn).get(pg)
        res = set()
        for k, e_ in enumerate(p['elements'] if p else []):
            if e_['zone'] != 'menu' or norm(e_['libelle']) != norm(libelle):
                continue
            fz = final(nn).get(pg, {}).get(k, {})
            if fz.get('action') == 'page':
                res.add('%s:%s' % (nn, fz.get('cible')))
            elif fz.get('action') == 'hors':
                lien = reliure_b.get(nn, {}).get(pg, {}).get(str(k))
                if lien:
                    res.add(lien.split('|')[0])
        return res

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
        autre = norm(a) and norm(b) and not meme_compte(a, b) and not passage_entre_espaces(a, b)
        if autre and not x.get('au_plus_proche'):
            probs['B'].append('%s : page d’un autre compte sans "au_plus_proche" (%s:%s)' % (ou, mm, cible))
        if zone == 'contenu':
            du_menu = cible_du_menu(nn, pg, x['libelle'])
            if du_menu and '%s:%s' % (mm, cible) not in du_menu:
                probs['B'].append('%s : le même libellé dans le menu de la page mène à %s, pas à %s:%s'
                                  % (ou, ', '.join(sorted(du_menu)), mm, cible))
        if autre and not nouvelle:
            entree = allumee_de(mm, cible)
            if entree and norm(entree) == norm(x['libelle']):
                memes = meme_compte_meme_entree(mm, a, entree)
                if memes:
                    probs['B'].append('%s : une page du même compte existe pour « %s » : %s:%s (et non %s:%s)'
                                      % (ou, entree, mm, memes[0], mm, cible))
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
            partout = re.search(r'contraste|trop haute', a, re.I)
            large = re.search(r'défilement de côté|hors de l.écran', a, re.I) and re.match(r'\[(light|dark) 1280\]', a)
            if partout or large:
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
        if n == e['page_nouvelle']:
            if e['id'] in CONTENU:
                controle_contenu(e['id'], n, s, probs['C'])
            else:
                probs['C'].append('%s : aucun contenu exigé connu de la porte pour %s' % (n, e['id']))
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
            s = BANDE.sub('', s)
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
            elif ch in FIN.PAGES:
                if REIDX.empreinte(FIN.copie_de(ch)) != note['departs'][ch]:
                    probs['D'].append('%s : page de départ changée depuis l’état noté (copie d’avant les finitions) : %s' % (e['id'], ch))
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
        controle_corrigee(c, s, lire(copie), probs['D'])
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
        elif p.startswith('maquette-et-cahier/en-cours/') and (p[len('maquette-et-cahier/en-cours/'):] in FIN.PAGES
                                                              or image_de_finitions(p[len('maquette-et-cahier/en-cours/'):])):
            continue   # vérifié exactement en F (finitions)
        elif p not in corr:
            avert.append('fichier suivi changé (peut-être un autre lot) : %s' % p)

    # ------------------------------------------------------------------ F. finitions après la relecture finale
    for m_ in FIN.verifier():
        probs['F'].append('finitions : %s' % m_)

    def visible(chemin):
        return espaces(texte_visible(lire(EC + chemin)))
    B1_INTERDITS = ('que le cabinet lié remet', 'télétransmise après votre accord', 'préparée par le cabinet en janvier',
                    'Télétransmise par le cabinet')
    for chemin in [c_ for c_ in FIN.PAGES if any(d_ == 'B1' for d_, _ in FIN.PAGES[c_])]:
        t_ = visible(chemin)
        for x in B1_INTERDITS:
            if espaces(x) in t_:
                probs['F'].append('%s : « %s » à l’écran de l’expert-comptable déclaré (B1 ; cabinets.md l. 16)' % (chemin, x))
        if espaces('Ces échéances sont celles de la société ; vous les lisez et notez les dépôts que vous faites hors de PILIQI') not in t_:
            probs['F'].append('%s : la phrase des échéances de l’expert-comptable déclaré manque (B1)' % chemin)
    c3 = 'images-module-14/N14.2-tva-ca3-notee-vue-expert-comptable-declare.html'
    # tour 3 (relecture-finale/verification-tour2.md) : pages du lot figées sans fenêtre, et F21.1-077 au livre corrigé (B9)
    B6_TOUR3 = ['images-module-18/R18.1-onglets-paie-0702-sarah-v.html',
                'images-module-18/R18.1-onglets-role-sans-acces-conseil-0702-sarah-v.html',
                'images-module-18/R18.1-onglets-role-sans-acces-juridique-0702-sarah-v.html',
                'images-module-17/N17.12-fec-produit-dossier-telechargement-etat-fec-prod.html',
                'images-module-17/N17.12-fec-produit-remis-societe-etat-fec-remis.html',
                'images-module-17/N17.12-mois-novembre-fige-confirmation-etat-fige.html',
                'images-module-17/N17.12-saisie-ecriture-formulaire-nouvelle-ecriture-apres.html']
    F077 = 'images-module-21/F21.1-077-livre-de-police-completer-la-piece-d-identite.html'
    t_ = visible(c3)
    for x in ('CA3 trimestrielle, déposée par vous hors de PILIQI et notée ici.', 'Crédit de TVA saisi par la société'):
        if espaces(x) not in t_:
            probs['F'].append('%s : « %s » manque (B5)' % (c3, x))
    if re.search(r'<div class="pile-m__page" inert', lire(EC + c3)):
        probs['F'].append('%s : page figée (« inert ») sans fenêtre (B6)' % c3)
    # tour 3 : la fenêtre se cherche dans le HTML seul (hors <style> et <script>, où « pile-m__voile » est une règle)
    SANS_CSS_JS = re.compile(r'<style\b[^>]*>.*?</style>|<script\b[^>]*>.*?</script>', re.S)
    for c_ in FIN.PAGES:
        h_ = lire(EC + c_)
        hv_ = SANS_CSS_JS.sub('', BANDE.sub('', h_))
        if 'class="pile-m__page" inert' in h_ and ('pile-m__voile' not in h_ or not re.search(r'class="[^"]*\bpile-m__voile', hv_)):
            probs['F'].append('%s : page figée (« inert ») sans fenêtre (B6 ; ecrans.md l. 65)' % c_)
        # tour 3 : l'en-tête et le reste de la page figés (« inert ») sans fenêtre ouverte
        if re.search(r'<header class="top" inert(?:="")?>|<div class="shell" inert(?:="")?>', hv_) \
                and not re.search(r'role="dialog"|role="alertdialog"|class="voile|class="[^"]*\bpile-m__voile|<div class="ov"', hv_):
            probs['F'].append('%s : en-tête et page figés (« inert ») sans fenêtre (B6 ; ecrans.md l. 65)' % c_)
    # tour 3 (suite) : toute page de la maquette (hors depart-* et galeries) : aucune n'est figée sans fenêtre ouverte
    FIGEE_T = re.compile(r'<header class="top" inert(?:="")?>|<div class="shell" inert(?:="")?>|<div class="pile-m__page" inert(?:="")?>')
    FEN_T = re.compile(r'role="dialog"|role="alertdialog"|class="voile|class="[^"]*\bpile-m__voile|<div class="ov"')
    for d_ in sorted(os.listdir(EC)):
        if not d_.startswith('images-module-') or not os.path.isdir(EC + d_):
            continue
        for f_ in sorted(os.listdir(EC + d_)):
            if not f_.endswith('.html') or f_.startswith('depart-') or f_ == 'index.html':
                continue
            h_ = lire(EC + d_ + '/' + f_)
            if 'inert' not in h_:
                continue
            hv_ = SANS_CSS_JS.sub('', BANDE.sub('', h_))
            if FIGEE_T.search(hv_) and not FEN_T.search(hv_):
                probs['F'].append('%s/%s : page figée (« inert ») sans fenêtre ouverte (ecrans.md l. 65)' % (d_, f_))
    B6_AVANT_LOT = [
        'images-module-04/N4.7-modification-service-formulaire-nouveau-service.html',
        'images-module-07/N7.6-fiche-ticket-annulation-bordereau-notee.html',
        'images-module-1/N1-reactiver-compte-suspendu-confirmation-apres.html',
        'images-module-11/N11.9-liste-travaux-inventaire-apres-marquer-sans-obje.html',
        'images-module-11/N11.9-travail-inventaire-repris-sans-objet-faire-avant.html',
        'images-module-13/N13.1-fenetre-redonner-acces-membre-presence-membre-apres.html',
        'images-module-13/N13.2-fenetre-corriger-adresse-personne-invitee-expert-apres.html',
        'images-module-13/N13.2-nouveau-lien-envoye-personne-expert-comptable-de-apres.html',
        'images-module-13/N13.2-page-cabinet-comptable-apres-designation-autre-c.html',
        'images-module-13/N13.2-reactivation-personne-expert-comptable-declare-c-apres.html',
        'images-module-13/N13.2-reintegration-personne-retiree-expert-comptable-apres.html',
        'images-module-13/N13.2-retrait-personne-expert-comptable-declare-confir-apres.html',
        'images-module-13/N13.2-suspension-personne-expert-comptable-declare-con-apres.html',
        'images-module-17/N17.1-tva-dossier-non-lie-apres-note-depot-ca3-etat-de.html',
        'images-module-1b/N1.1-liste-etablissements-apres-changement-etablissem.html',
        'images-module-1b/N1.2-liste-etablissements-apres-changement-siret-lyon.html',
        'images-module-1b/N1.3-equipe-etablissement-apres-redonner-acces-vidal.html',
        'images-module-2/N2-profil-apres-retrait-appareil-confiance-ligne-di.html',
        'images-module-20/N20.1-fil-comptable-clos.html',
        'images-module-20/N20.1-relance-envoyee-demande-comptable.html',
        'images-module-20/N20.6-fenetre-corriger-charge-validee-motif-obligatoir-apres.html',
        'images-module-20b/N20.6-confirmation-suppression-charge-valider-apres.html',
        'images-module-20b/N20.6-fenetre-ecrire-chiffres-charge-deposee-sans-chif-apres.html',
        'images-module-23/N23.1-fiche-facture-avec-lien-retire-section-paiement.html',
        'images-module-23/N23.7-banque-societe-apres-affectation-versement-strip.html']
    for c_ in B6_TOUR3 + B6_AVANT_LOT:
        if c_ in B6_AVANT_LOT and not re.search(r'\binert\b', FIN.avant(c_)):
            probs['F'].append('%s : la copie d’avant n’était pas figée : rien à corriger (B6)' % c_)
        if not any(d_ == 'B6' for d_, _ in FIN.PAGES.get(c_, [])):
            probs['F'].append('%s : pas dans les finitions B6 (page figée sans fenêtre)' % c_)
        elif re.search(r'\binert\b', BANDE.sub('', lire(EC + c_))):
            probs['F'].append('%s : « inert » reste sur une page sans fenêtre (B6 ; ecrans.md l. 65)' % c_)
    for c_ in ('images-module-14/R14.1-fenetre-encaissements-carte-troc-nantes.html', 'images-module-14/R14.1-fenetre-reglement-du-deposant.html'):
        if 'Question envoyée au client.' in BANDE.sub('', lire(EC + c_)):
            probs['F'].append('%s : le fond montre encore « Question envoyée au client. » (B13)' % c_)
    w1 = lire(EC + 'images-module-2/X1-inscription-close-telecharger-mes-donnees.html')
    if 'comme la fenêtre du profil P16 (connexion-et-securite.md l. 59 ; inscription-et-verification.md l. 50)' not in w1:
        probs['F'].append('W26b-1 : la bande ne cite pas le modèle P16 et connexion-et-securite.md l. 59 (B10)')
    w2 = lire(EC + 'images-module-17/N17.10-impots-et-taxes-depot-note-expert-comptable-declare.html')
    if 'le dépôt du 12/05/2028 suit le modèle de J. Masson' not in w2:
        probs['F'].append('W26b-2 : la bande ne dit pas l’incohérence de date gardée (B2)')
    ref5, _ = menu_de(lire(EC_REEL + REF5))
    for c_ in [c_ for c_ in FIN.PAGES if any(d_ == 'B4' for d_, _ in FIN.PAGES[c_])]:
        libs_, on_ = menu_de(lire(EC + c_))
        if libs_ != ref5:
            probs['F'].append('%s : le menu de Jean P. n’est pas celui de REF-5 (B4)' % c_)
        if on_ != menu_de(FIN.avant(c_))[1]:
            probs['F'].append('%s : l’entrée allumée du menu a changé (B4)' % c_)
    for c_ in [c_ for c_ in FIN.PAGES if any(d_ == 'B9' for d_, _ in FIN.PAGES[c_])]:
        h_ = BANDE.sub('', lire(EC + c_))
        # tour 4 : le filtre « Pièce manquante » est refusé à tout nombre non nul (1 seulement avant)
        if 'chip bad s">Manquante' in h_ or 'data-a="lpid"' in h_ or re.search(r'Pièce manquante<span class="n">[1-9]', h_):
            probs['F'].append('%s : un rachat reste sans pièce d’identité, ou « Compléter » reste (B9 ; livre-de-police-et-occasion.md l. 34)' % c_)
        if 'sans pièce d’identité</b>' in h_:
            probs['F'].append('%s : l’alerte d’un rachat sans pièce d’identité reste (B9 ; livre-de-police-et-occasion.md l. 34)' % c_)
        # tour 4 : F21b.4 (« Stock et occasions », sans le livre) est dans B9 pour l'onglet seul
        if not re.search(r'''data-r='\{[^']*"x":"lp"[^']*\}'[^>]*>Livre de police</button>''', h_):
            probs['F'].append('%s : l’onglet « Livre de police » porte un nombre ou manque (B9 ; livre-de-police-et-occasion.md l. 34)' % c_)
    if not any(d_ == 'B9' for d_, _ in FIN.PAGES.get('images-module-22/F21b.4-stock-et-occasions-phrase-du-cabinet.html', [])):
        probs['F'].append('images-module-22/F21b.4-stock-et-occasions-phrase-du-cabinet.html : pas dans les finitions B9 (onglet « Livre de police 1 »)')
    # tour 4 (relecture-finale/verification-tour3.md) : sur toute page de la maquette (hors depart-* et galeries), le nombre
    # de l'onglet « Livre de police » est celui des rachats sans pièce d'identité du livre (démonstration gelée,
    # app-fin3.js l. 582) : le nombre du filtre « Pièce manquante » quand la page l'a, sinon les lignes du livre montrées
    # sans pièce ; aucun nombre quand il n'y en a pas, ni quand la page ne montre pas le livre
    ONGLET_LP = re.compile(r'''data-r='\{[^']*"x":"lp"[^']*\}'[^>]*>(Livre de police\b.*?)</button>''', re.S)
    FILTRE_LP = re.compile(r'data-k="e" data-v="pid"[^>]*>Pièce manquante<span class="n">(\d+)</span>')
    LIGNE_LP = re.compile(r'<tr(?: class="[^"]*"| )?><td class="lp-nc".*?</tr>', re.S)
    CELLULE_LP = re.compile(r'<td(?: class="")?\s+data-l="Pièce d’identité ou facture">(.*?)</td>', re.S)
    for d_ in sorted(os.listdir(EC)):
        if not d_.startswith('images-module-') or not os.path.isdir(EC + d_):
            continue
        for f_ in sorted(os.listdir(EC + d_)):
            if not f_.endswith('.html') or f_.startswith('depart-') or f_ == 'index.html':
                continue
            h_ = lire(EC + d_ + '/' + f_)
            if '"x":"lp"' not in h_:
                continue
            hv_ = SANS_CSS_JS.sub('', BANDE.sub('', h_))
            fl_ = FILTRE_LP.findall(hv_)
            if fl_:
                n_ = int(fl_[0])
            else:
                n_ = sum(1 for m_ in LIGNE_LP.finditer(hv_) for c2_ in [CELLULE_LP.search(m_.group(0))]
                         if c2_ and ('Manquante' in c2_.group(1) or 'data-a="lpid"' in c2_.group(1)))
            att_ = 'Livre de police' if n_ == 0 else 'Livre de police <span>%d</span>' % n_
            for m_ in ONGLET_LP.finditer(hv_):
                if ' '.join(m_.group(1).split()) != att_:
                    probs['F'].append('%s/%s : onglet « %s » au lieu de « %s » : son nombre est celui des rachats sans pièce '
                                      'd’identité (app-fin3.js l. 582 ; livre-de-police-et-occasion.md l. 34)'
                                      % (d_, f_, ' '.join(m_.group(1).split()), att_))
    # tour 3 : F21.1-077, fenêtre « Compléter la pièce d’identité » ouverte sur 2027-147, pour mémoire : la fenêtre reprend la
    # pièce du livre et son formulaire est vide, comme F21.1-206
    h_ = BANDE.sub('', lire(EC + F077))
    o_ = h_.find('aria-label="Compléter la pièce d’identité"')
    w_ = h_[o_:h_.find('</form>', o_)] if o_ >= 0 else ''
    for x_ in ('<input name="n" type="hidden" value="2027-147"/>', '<input autocomplete="off" name="num" value=""/>',
               '<input max="2027-12-03" name="dt" type="date" value=""/>',
               '<input name="aut" placeholder="Préfecture, mairie, consulat…" value=""/>',
               '<li><span>Pièce d’identité</span><span>Carte nationale d’identité<small class="blk muted">n° K4TR8N2PX · 09/05/2022 · Préfecture du Rhône</small></span></li>'):
        if x_ not in w_:
            probs['F'].append('%s : la fenêtre n’a pas « %s » (B9 : pièce du livre et formulaire vide)' % (F077, x_[:90]))
    # tour 3 : boutons principaux des deux E14.2 de module-14 au contraste AA en clair (T3c), galerie du module 15 (T3g)
    for c_ in ('images-module-14/E14.2-tva-credit-a-verifier.html', 'images-module-14/E14.2-noter-une-ca3.html'):
        css_ = ''.join(re.findall(r'<style[^>]*>(.*?)</style>', lire(EC + c_), re.S))
        if '.b.p{background:#047857;border-color:#047857}' not in css_ \
                or css_.rfind('.b.p{background:#047857;border-color:#047857}') < css_.rfind('{--ac:var(--p600)'):
            probs['F'].append('%s : « .b.p » n’est pas au vert 700 après le --ac vert 600 (contraste 3,77 ; ecrans.md l. 64)' % c_)
    g15_ = lire(EC + 'images-module-15/index.html')
    if 'où va chacune de ses 30 lignes' in g15_ or 'où va chacune de ses 29 lignes' not in g15_:
        probs['F'].append('images-module-15/index.html : la galerie ne dit pas les 29 lignes de « À traiter » (216)')
    for x_ in ('F4KZR29T7', '12/06/2019', 'Préfecture du Rhône"'):
        if x_ in h_:
            probs['F'].append('%s : la pièce préremplie reste (« %s ») (B9)' % (F077, x_))
    p3 = lire(EC + 'images-module-2/P3-profil-inscription-close.html')
    if 'Ferrand' in BANDE.sub('', p3) or 'id="side"' in p3 or 'J. Lambert' not in p3 or 'data-a="notifs"' in p3:
        probs['F'].append('P3-profil-inscription-close : n’est pas le profil de J. Lambert sur l’en-tête « Inscription close » (B8)')

    # avant l'intégration seulement : les galeries, le plan, les données fixes et le moteur sont ceux de l'état noté
    # (integrer.py et Claude les changent ensuite, d'où le seul mode --dessin)
    if dessin_seul and note is not None:
        if 'interdits' not in note:
            probs['D'].append('état noté sans les empreintes des fichiers interdits : reindexer.py --noter à refaire avant le dessin')
        else:
            maintenant = REIDX.empreintes_interdites()
            for p in sorted(set(maintenant) | set(note['interdits'])):
                if maintenant.get(p) != note['interdits'].get(p):
                    probs['D'].append('fichier interdit changé depuis l’état noté : %s' % p)
        t0 = os.path.getmtime(NOTE)
        neufs = []
        for racine, dossiers, noms in os.walk(M):
            dossiers[:] = [d_ for d_ in dossiers if d_ != '__pycache__']
            neufs += [os.path.join(racine, x_) for x_ in noms
                      if not x_.endswith('.pyc') and os.path.getmtime(os.path.join(racine, x_)) > t0]
        if neufs:
            probs['D'].append('moteur de la maquette cliquable changé depuis l’état noté (%d fichiers, dont %s)'
                              % (len(neufs), os.path.relpath(sorted(neufs)[0], M)))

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
                finit = entrees_des_finitions()
                for y in rec:
                    fz = final(y['partie']).get(y['page'], {}).get(y['index'], {})
                    z = finit.get((y['partie'], y['page'], y['index']))
                    if z is not None and z.get('libelle') == y['libelle']:
                        # finitions W26 (M6, M7) : une entrée « W26-finitions » de w20.json remplace la décision recalée ;
                        # elle doit être appliquée telle quelle, son lien effectif aussi, et sa destination passer les
                        # tests absolus d'un onglet (même compte, même dossier, onglet du libellé, sans fenêtre ni état d'après)
                        for m_ in controle_entree_des_finitions(y, z, fz, reliure):
                            probs['E'].append('%s:%s #%d « %s » : %s' % (y['partie'], y['page'], y['index'], y['libelle'][:40], m_))
                        continue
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
              'E': 'reliure dans la maquette cliquable', 'F': 'finitions après la relecture finale'}
    lignes = ['Porte du lot %s%s : %d décisions pour %d boutons, %d pages nouvelles dessinées sur %d, %d pages à corriger'
              % (LOT, ' (dessin seul)' if dessin_seul else '', len(dec), len(les), len([e for e in ecrans if e['page_nouvelle'] in pages]),
                 len(ecrans), len(corriger))]
    for k in 'ABCDEF':
        if dessin_seul and k == 'E':
            continue
        lignes.append('%s. %s : %d problème%s' % (k, titres[k], len(probs[k]), '' if len(probs[k]) < 2 else 's'))
        lignes += ['PROBLÈME : ' + m for m in probs[k]]
    lignes += ['avertissement : ' + m for m in avert[:60]]
    lignes.append('%d problème%s, %d avertissement%s' % (total, '' if total < 2 else 's', len(avert), '' if len(avert) < 2 else 's'))
    print('\n'.join(lignes))
    with open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W26/relecture-finale/verif-tour4/o-porte-w26b.txt', 'w', encoding='utf8') as h:
        h.write('\n'.join(lignes) + '\n')
    with open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W26/relecture-finale/verif-tour4/o-porte-w26b-avertissements.txt', 'w', encoding='utf8') as h:
        h.write('\n'.join(avert) + '\n')
    return 1 if total else 0


if __name__ == '__main__':
    sys.exit(main())
