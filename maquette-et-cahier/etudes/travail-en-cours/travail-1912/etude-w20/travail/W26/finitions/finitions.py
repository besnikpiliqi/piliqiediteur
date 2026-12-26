"""Finitions du lot W26 après la relecture finale (relecture-finale/constats.md) : les changements de pages, écrits
une seule fois ici, rejoués depuis la copie d'avant (travail/W26/avant-finitions/pages/), et vérifiables par les portes.

  python3 -I finitions.py appliquer   garde la copie d'avant de chaque page (si absente), écrit chaque page = copie + étapes
  python3 -I finitions.py verifier    chaque page = copie d'avant + ses étapes, exactement ; imprime les écarts
  python3 -I finitions.py liste       chemins des pages changées (un par ligne)

Les portes importent ce module : verifier() (page = copie + étapes), contenu(chemin, s) (les étapes hors bande appliquées
à une autre copie, pour les comparaisons « ailleurs que dans son menu ») et avant(chemin) (la copie d'avant).
"""
import collections, hashlib, json, os, re, shutil, sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = os.environ.get('W26_EC', R + 'maquette/maquette-et-cahier/en-cours/').rstrip('/') + '/'
EC_REEL = R + 'maquette/maquette-et-cahier/en-cours/'
T = R + 'etude-w20/travail/W26/'
COPIES = T + 'avant-finitions/pages/'
ICI = os.path.dirname(os.path.abspath(__file__)) + '/'
BANDE = re.compile(r'<aside\b[^>]*\bclass="annotation"[^>]*>.*?</aside>', re.S)


def lire(p):
    with open(p, encoding='utf-8', newline='') as f:
        return f.read()


def ecrire(p, s):
    with open(p, 'w', encoding='utf-8', newline='') as f:
        f.write(s)


def copie_de(chemin):
    return COPIES + chemin.replace('/', '__')


# tour 3 : une page encore égale à HEAD garde comme copie d'avant le blob de HEAD (git), noté dans avant-git.json, au
# lieu d'une copie sur le disque ; le contenu lu est le même, octet pour octet (vérifié à la prise par git hash-object)
AVANT_GIT = T + 'avant-finitions/avant-git.json'
DEPOT = R + 'maquette/'


def _avant_git():
    if os.path.isfile(AVANT_GIT):
        with open(AVANT_GIT, encoding='utf-8') as f:
            return json.load(f)
    return {}


def _git(*args):
    import subprocess
    r = subprocess.run(['git', '-C', DEPOT] + list(args), capture_output=True)
    if r.returncode != 0:
        raise Ecart('git %s : %s' % (' '.join(args), r.stderr.decode('utf-8', 'replace').strip()))
    return r.stdout


def a_copie(chemin):
    return os.path.isfile(copie_de(chemin)) or chemin in _avant_git()


def lire_copie(chemin):
    if os.path.isfile(copie_de(chemin)):
        return lire(copie_de(chemin))
    g = _avant_git()
    if chemin in g:
        b = _git('cat-file', 'blob', g[chemin]['blob'])
        if hashlib.sha256(b).hexdigest() != g[chemin]['sha256']:
            raise Ecart('%s : le blob %s n’a pas l’empreinte notée' % (chemin, g[chemin]['blob']))
        return b.decode('utf-8')
    raise Ecart('%s : copie d’avant les finitions absente' % chemin)


def garder_copie(chemin):
    """Garde la copie d'avant d'une page : le blob de HEAD si la page lui est égale (suivie, inchangée), sinon une copie."""
    rel = 'maquette-et-cahier/en-cours/' + chemin
    propre = EC == EC_REEL and not _git('status', '--porcelain', '--', rel).strip() \
        and _git('ls-files', '--', rel).strip()
    if propre:
        blob = _git('rev-parse', 'HEAD:' + rel).decode().strip()
        if _git('hash-object', '--', EC + chemin).decode().strip() == blob:
            g = _avant_git()
            g[chemin] = {'commit': _git('rev-parse', 'HEAD').decode().strip(), 'blob': blob,
                         'sha256': hashlib.sha256(open(EC + chemin, 'rb').read()).hexdigest()}
            with open(AVANT_GIT, 'w', encoding='utf-8') as f:
                json.dump(g, f, ensure_ascii=False, indent=1, sort_keys=True)
            return
    shutil.copy2(EC + chemin, copie_de(chemin))


class Ecart(Exception):
    pass


# ------------------------------------------------------------------ étapes
def rempl(ancien, nouveau, n=1):
    return ('rempl', ancien, nouveau, n)


def bande(texte, marque='Changé'):
    return ('bande', '<li><b>%s</b> · %s</li>' % (marque, texte))


def fn(nom, *args):
    return ('fn', nom) + args


def element_englobant(s, pos, ouvrant, fermant):
    """(début, fin) du plus petit élément <ouvrant …>…</fermant> qui contient pos (sans imbrication du même nom)."""
    a = s.rfind(ouvrant, 0, pos)
    b = s.find(fermant, pos)
    if a < 0 or b < 0 or s.find(fermant, a, pos) >= 0:
        raise Ecart('élément %s introuvable autour de %d' % (ouvrant, pos))
    return a, b + len(fermant)


def q2_retirer_programmer_0633(s):
    """Retire la ligne « 0633 Programmer l'approbation des comptes 2027 » de l'« À faire » du cabinet et baisse d'un ses
    compteurs : en-tête (verif-compte), « Tout », « Pour information », « Tous les dossiers », « Lebrun Mobile ».
    « Pour information » : les lignes à l'icône --info et les six « Programmer l'approbation » (8 + 6 = 14 sur la page de
    44 lignes) ; une ligne --info retirée (Café Rivoli) ou ajoutée (l'éditeur consulte) change ce seul compteur."""
    cle = '<span class="code13">0633</span> Programmer l’approbation des comptes 2027</span>'
    if s.count(cle) != 1:
        raise Ecart('ligne 0633 Programmer : %d occurrences' % s.count(cle))
    p = s.find(cle)
    a, b = element_englobant(s, p, '<li>', '</li>')
    ul = s.rfind('<ul class="liste13">', 0, a)
    tete = s.rfind('<div class="carte__tete">', 0, ul)
    if ul < 0 or tete < 0:
        raise Ecart('liste « À faire » introuvable')
    fin_ul = s.find('</ul>', ul)
    n = len(re.findall(r'<li[ >]', s[ul:fin_ul]))
    zone = s[tete:ul]
    attendus = [
        (r'(<span class="verif-compte">)(\d+)(</span>)', n),
        (r'(<button class="filtre filtre--actif">Tout<span class="filtre__nombre">)(\d+)(</span>)', n),
        (r'(<button class="filtre">Pour information<span class="filtre__nombre">)(\d+)(</span>)', None),
        (r'(<span class="on">Tous les dossiers<small>)(\d+)(</small>)', n),
        (r'(<span>Lebrun Mobile<small>)(\d+)(</small>)', None),
    ]
    for motif, total in attendus:
        m = list(re.finditer(motif, zone))
        if len(m) != 1:
            raise Ecart('compteur %s : %d occurrences' % (motif[:40], len(m)))
        v = int(m[0].group(2))
        if total is not None and v != total:
            raise Ecart('compteur %s = %d pour %d lignes' % (motif[:40], v, n))
        zone = zone[:m[0].start(2)] + str(v - 1) + zone[m[0].end(2):]
    s = s[:tete] + zone + s[ul:a] + s[b:]
    # tour 2 : la tuile « À faire » (hors de la carte) baisse d'un comme les autres compteurs ; elle valait le nombre de
    # lignes d'avant le retrait
    tuile = list(re.finditer(r'(<span class="chiffre__libelle">À faire</span><span class="chiffre__valeur">)(\d+)(</span>)', s))
    if len(tuile) != 1:
        raise Ecart('tuile « À faire » : %d occurrences' % len(tuile))
    if int(tuile[0].group(2)) != n:
        raise Ecart('tuile « À faire » = %s pour %d lignes' % (tuile[0].group(2), n))
    return s[:tuile[0].start(2)] + str(n - 1) + s[tuile[0].end(2):]


# Tour 2 : les nombres de l'« À faire » que disent les bandes des pages de Q2 comptaient la ligne « 0633 Programmer » :
# chacun baisse d'un (et ce qui en découle : « À traiter » 30 → 29, « À planifier » 11 → 10). Remplacements en une seule
# passe (une expression, les phrases les plus longues d'abord) : aucun nombre déjà baissé n'est rebaissé.
Q2_BANDES = [
    ('s’ajoute aux 43 lignes, dont les nombres passent à 44 (« À faire », « Tout », « Tous les dossiers »), 14 (« Pour '
     'information ») et 6 (« Lebrun Mobile »)',
     's’ajoute aux 42 lignes, dont les nombres passent à 43 (« À faire », « Tout », « Tous les dossiers »), 13 (« Pour '
     'information ») et 5 (« Lebrun Mobile »)'),
    ('« Accueil » marquée, les 43 lignes de l’accueil gardées', '« Accueil » marquée, les 42 lignes de l’accueil gardées'),
    ('« À faire » 44 (la tuile, la carte, « Tout » et « Tous les dossiers »), « Pour information » 14 et « Lebrun Mobile » 6',
     '« À faire » 43 (la tuile, la carte, « Tout » et « Tous les dossiers »), « Pour information » 13 et « Lebrun Mobile » 5'),
    ('la ligne de bande « les 43 lignes de l’accueil gardées » et les chiffres de 43 de la bande au-dessus',
     'la ligne de bande « les 42 lignes de l’accueil gardées » et les chiffres de 42 de la bande au-dessus'),
    ('passent à 44 entrées, dont 8 urgentes', 'passent à 43 entrées, dont 8 urgentes'),
    ('pour Claire D., propriétaire : 43 lignes, filtrées', 'pour Claire D., propriétaire : 42 lignes, filtrées'),
    ('la tuile « À faire » passe de 7 à 43', 'la tuile « À faire » passe de 7 à 42'),
    ('les chiffres de 43 que disent les lignes de la bande au-dessus', 'les chiffres de 42 que disent les lignes de la bande au-dessus'),
    ('pas plus que les « 43 lignes » de la première ligne : la tuile et la carte « À faire » disent 44',
     'pas plus que les « 42 lignes » de la première ligne : la tuile et la carte « À faire » disent 43'),
    ('le compteur « À faire » est celui de F18.2-R15.2-a-faire-du-cabinet : 44 entrées, dont 8 urgentes',
     'le compteur « À faire » est celui de F18.2-R15.2-a-faire-du-cabinet : 43 entrées, dont 8 urgentes'),
    ('devant les 44 lignes de F18.2-R15.2-a-faire-du-cabinet ; elles ne sont pas comptées dans les 44',
     'devant les 43 lignes de F18.2-R15.2-a-faire-du-cabinet ; elles ne sont pas comptées dans les 43'),
    ('ne sont pas comptées dans les 44', 'ne sont pas comptées dans les 43'),
    ('Les compteurs restent 44 : tuile « 44 · 8 urgentes », carte', 'Les compteurs restent 43 : tuile « 43 · 8 urgentes », carte'),
    ('tuile « 44 · 8 urgentes » → « 45 · 8 urgentes » ; carte « 44 » → « 45 » ; « Tout 44 » → « Tout 45 » ; « En attente 22 » '
     '→ « En attente 23 » ; « Tous les dossiers 44 » → « Tous les dossiers 45 » ; « Urgent 8 », « Pour information 14 » et',
     'tuile « 43 · 8 urgentes » → « 44 · 8 urgentes » ; carte « 43 » → « 44 » ; « Tout 43 » → « Tout 44 » ; « En attente 22 » '
     '→ « En attente 23 » ; « Tous les dossiers 43 » → « Tous les dossiers 44 » ; « Urgent 8 », « Pour information 13 » et'),
    ('Cette page montre 45 entrées, les 44 de F18.2-R15.2-a-faire-du-cabinet',
     'Cette page montre 44 entrées, les 43 de F18.2-R15.2-a-faire-du-cabinet'),
    ('tuile « 44 · 8 urgentes » → « 47 · 9 urgentes » ; carte « 44 » → « 47 » ; « Tout 44 » → « Tout 47 » ; « Urgent 8 » → '
     '« Urgent 9 » ; « En attente 22 » → « En attente 23 » ; « Pour information 14 » → « Pour information 15 » ; « Tous les '
     'dossiers 44 » → « Tous les dossiers 47 »',
     'tuile « 43 · 8 urgentes » → « 46 · 9 urgentes » ; carte « 43 » → « 46 » ; « Tout 43 » → « Tout 46 » ; « Urgent 8 » → '
     '« Urgent 9 » ; « En attente 22 » → « En attente 23 » ; « Pour information 13 » → « Pour information 14 » ; « Tous les '
     'dossiers 43 » → « Tous les dossiers 46 »'),
    ('Cette page montre 47 entrées, les 44 de F18.2-R15.2-a-faire-du-cabinet',
     'Cette page montre 46 entrées, les 43 de F18.2-R15.2-a-faire-du-cabinet'),
    ('« À faire » passe de 44 à 43 et « Pour information » de 14 à 13', '« À faire » passe de 43 à 42 et « Pour information » de 13 à 12'),
    ('« À faire » 44 devient 43, « Pour information » 14 devient 13', '« À faire » 43 devient 42, « Pour information » 13 devient 12'),
    ('ses 30 lignes deviennent des lignes de l’« À faire »', 'ses 29 lignes deviennent des lignes de l’« À faire »'),
    ('« À planifier » (11) de 216', '« À planifier » (10) de 216'),
]
# nombres d'avant qui ne doivent plus se lire dans une bande de Q2 (contrôle de q2_bandes)
Q2_RESTES = ['passent à 44 entrées', '« À faire » 44 (', 'tuile « 44 · 8 urgentes »', 'les 44 de F18.2', 'disent 44',
             'propriétaire : 43 lignes', 'passe de 7 à 43', 'dans les 44', 'restent 44', 'ses 30 lignes', '« À planifier » (11)',
             'passe de 44 à 43', '« À faire » 44 devient']


def q2_bandes(s):
    """Dans la bande seule, les nombres de l'« À faire » baissés d'un (Q2_BANDES, une seule passe)."""
    m = BANDE.search(s)
    if not m:
        raise Ecart('pas de bande')
    anciens = sorted((a for a, _ in Q2_BANDES), key=len, reverse=True)
    table = dict(Q2_BANDES)
    bloc = re.sub('|'.join(re.escape(a) for a in anciens), lambda x: table[x.group(0)], m.group(0))
    for r in Q2_RESTES:
        if r in bloc:
            raise Ecart('bande de Q2 : « %s » reste' % r)
    return s[:m.start()] + bloc + s[m.end():]


def retirer_ligne17(s, texte):
    """Retire la ligne <div class="ligne17">…</div> de l'« À faire du juridique » qui contient texte (une seule)."""
    if s.count(texte) != 1:
        raise Ecart('ligne « %s » : %d occurrences' % (texte[:50], s.count(texte)))
    p = s.find(texte)
    a = s.rfind('<div class="ligne17">', 0, p)
    # fin : la ligne a deux <span> de premier niveau puis </div>
    b = s.find('</span></span></div>', p)
    if a < 0 or b < 0:
        raise Ecart('ligne17 introuvable pour « %s »' % texte[:50])
    b += len('</span></span></div>')
    if s[a:b].count('<div class="ligne17">') != 1:
        raise Ecart('ligne17 mal délimitée pour « %s »' % texte[:50])
    return s[:a] + s[b:]


def retirer_rangee(s, debut):
    """Retire la rangée <div class="tab13__ligne" role="row">…</div> (un seul niveau de <div> imbriqués) qui commence par
    debut (le texte juste après l'ouverture de la rangée)."""
    ouv = '<div class="tab13__ligne" role="row">'
    cle = ouv + debut
    if s.count(cle) != 1:
        raise Ecart('rangée « %s » : %d occurrences' % (debut[:50], s.count(cle)))
    a = s.find(cle)
    prof, i = 0, a
    while True:
        o = s.find('<div', i)
        c = s.find('</div>', i)
        if c < 0:
            raise Ecart('rangée non fermée')
        if 0 <= o < c:
            prof += 1
            i = o + 4
        else:
            prof -= 1
            i = c + 6
            if prof == 0:
                return s[:a] + s[i:]


def nb(x):
    """« 27854,21 » → « 27\u202f854,21 » (espace fine insécable des milliers, comme les pages)."""
    e, d = x.split(',')
    g = []
    while len(e) > 3:
        g.insert(0, e[-3:])
        e = e[:-3]
    g.insert(0, e)
    return '\u202f'.join(g) + ',' + d


def kpi_estimation(s, montant, texte):
    """Tuile « TVA du mois (estimation) » : montant et phrase."""
    motif = r'(<dt>TVA du mois \(estimation\)</dt><dd class="v">)([^<]*)(</dd><dd class="s">)([^<]*)(</dd>)'
    m = list(re.finditer(motif, s))
    if len(m) != 1:
        raise Ecart('tuile « TVA du mois (estimation) » : %d occurrences' % len(m))
    m = m[0]
    v = re.sub(r'^[\d\u202f\u00a0 ]+,\d\d', nb(montant), m.group(2))
    if v == m.group(2):
        raise Ecart('tuile « TVA du mois (estimation) » : montant illisible')
    return s[:m.start()] + m.group(1) + v + m.group(3) + texte + m.group(5) + s[m.end():]


def ligne_estimee(s, *paires):
    """Dans la seule ligne « Estimation, avec les charges à valider » du tableau du report : (ancien, nouveau, n)."""
    m = list(re.finditer(r'<tr data-ligne-du-report="estimee">.*?</tr>', s, re.S))
    if len(m) != 1:
        raise Ecart('ligne « Estimation » : %d occurrences' % len(m))
    m = m[0]
    t = m.group(0)
    for ancien, nouveau, n in paires:
        a, b = '>' + nb(ancien) + '\u00a0€<', '>' + nb(nouveau) + '\u00a0€<'
        if t.count(a) != n:
            a, b = '>' + nb(ancien) + ' €<', '>' + nb(nouveau) + ' €<'
        if t.count(a) != n:
            raise Ecart('ligne « Estimation » : %s trouvé %d fois au lieu de %d' % (ancien, t.count(a), n))
        t = t.replace(a, b)
    return s[:m.start()] + t + s[m.end():]


FONCTIONS = {
    'kpi_estimation': kpi_estimation,
    'ligne_estimee': ligne_estimee,
    'q2': lambda s: q2_retirer_programmer_0633(s),
    'q2_bandes': lambda s: q2_bandes(s),
    'retirer_ligne17': retirer_ligne17,
    'retirer_rangee': retirer_rangee,
}


def appliquer_etapes(s, etapes, avec_bande=True, chemin=''):
    for e in etapes:
        if e[0] == 'rempl':
            _, ancien, nouveau, n = e
            k = s.count(ancien)
            if k != n:
                raise Ecart('%s : « %s » trouvé %d fois au lieu de %d' % (chemin, ancien[:80], k, n))
            s = s.replace(ancien, nouveau)
        elif e[0] == 'bande':
            if not avec_bande:
                continue
            m = BANDE.search(s)
            if not m:
                raise Ecart('%s : pas de bande' % chemin)
            ul = '<ul class="annotation__liste">'
            i = s.find(ul, m.start(), m.end())
            if i < 0:
                raise Ecart('%s : bande sans liste' % chemin)
            i += len(ul)
            # une page nouvelle garde « Nouvel écran » en première ligne : la ligne s'ajoute après elle
            if s.startswith('<li>', i) and 'marque--nouveau' in s[i:s.find('</li>', i)]:
                i = s.find('</li>', i) + len('</li>')
            s = s[:i] + e[1] + s[i:]
        elif e[0] == 'fn':
            s = FONCTIONS[e[1]](s, *e[2:])
        else:
            raise Ecart('étape inconnue %r' % (e[0],))
    return s


# ------------------------------------------------------------------ défauts
PAGES = collections.OrderedDict()   # chemin -> [(défaut, étape), …]


def ajouter(defaut, chemins, *etapes):
    for c in chemins:
        PAGES.setdefault(c, [])
        for e in etapes:
            PAGES[c].append((defaut, e))


def pages_du_motif(motif, dossiers=None):
    """Pages (hors depart-*) dont le texte contient motif, dans la maquette."""
    out = []
    for d in sorted(os.listdir(EC_REEL)):
        if not d.startswith('images-module-') or (dossiers and d not in dossiers):
            continue
        for f in sorted(os.listdir(EC_REEL + d)):
            if f.endswith('.html') and not f.startswith('depart-') and f != 'index.html':
                p = d + '/' + f
                if motif in lire(EC_REEL + p) or (a_copie(p) and motif in lire_copie(p)):
                    out.append(p)
    return out


DC = '(décision de Claude, option recommandée)'
# tour 2 : une seule paire de parenthèses (« (QW26a-1, (décision de Claude, …)) » était doublée)
DCQ = 'selon QW26a-1 %s' % DC

# Q1 : portefeuille juridique (Claire D., Marc L., copie F26.22) sans 0633
L_DIV_DECIDES = 'Dividendes décidés le 02/12/2027 : mise en paiement avant le 30/09/2028<small>0633 Lebrun Mobile</small>'
L_2777 = 'Dividendes payés le 02/12/2027 : déclaration 2777 au plus tard le 15/01/2028<small>0633 Lebrun Mobile</small>'
L_IFU = 'IFU 2027 à déposer au plus tard le 15/02<small>0633 Lebrun Mobile · rappel de janvier 2028</small>'
DF_ANCIEN = ('<li><b>Données fixes</b> · états illustratifs de l’« À faire » : dividendes de 0633 décidés le 02/12/2027, '
             'IFU rappelé en janvier 2028 ; aucune de ces lignes n’existe dans la maquette actuelle.</li>')
RANGEE_0633 = '<div data-l="Dossier" role="cell"><b>0633</b> SAS Lebrun Mobile</div>'
for c in ('images-module-18/R18.4-juridique-portefeuille-signataire.html',
          'images-module-26b/F26.22-R18.4-juridique-portefeuille-signataire.html'):
    ajouter('Q1', [c],
            fn('retirer_ligne17', L_DIV_DECIDES), fn('retirer_ligne17', L_2777),
            rempl(L_IFU, 'IFU 2027 à déposer au plus tard le 15/02<small>0655 Troc Multimédia · rappel de janvier 2028</small>'),
            fn('retirer_rangee', RANGEE_0633),
            rempl(DF_ANCIEN, '<li><b>Données fixes</b> · état illustratif de l’« À faire » : l’IFU 2027 de 0655 Troc '
                             'Multimédia, rappelé en janvier 2028, suit le dividende payé à J. Masson le 03/12/2027 '
                             '(donnees-fixes-des-images.md l. 164).</li>'),
            bande('0633 Lebrun Mobile retiré du portefeuille juridique : sa lettre de mission ne prévoit pas le juridique, '
                  '%s ; ses lignes « Dividendes décidés », « 2777 » et sa ligne du tableau sont retirées, et '
                  'l’IFU 2027 est celui de 0655 Troc Multimédia, dont le dividende a été payé le 03/12/2027 '
                  '(missions-du-cabinet.md l. 15 ; donnees-fixes-des-images.md l. 164).' % DCQ))
ajouter('Q1', ['images-module-18/R18.4-juridique-portefeuille-juriste.html'],
        fn('retirer_ligne17', L_DIV_DECIDES), fn('retirer_ligne17', L_2777), fn('retirer_ligne17', L_IFU),
        fn('retirer_rangee', RANGEE_0633),
        rempl(DF_ANCIEN, ''),
        # tour 2 : les lignes de bande qui comptaient 0633 (cinq dossiers ; 2777 et IFU à déposer) disent ce que montre la page
        rempl('vue par Marc L., juriste : cinq dossiers,', 'vue par Marc L., juriste : quatre dossiers,'),
        rempl('l’« À faire » du juridique : approbation à programmer, délai passé, 2777 et IFU à déposer (D3',
              'l’« À faire » du juridique : approbation à programmer et délai passé (D3'),
        bande('0633 Lebrun Mobile retiré du portefeuille juridique de Marc L. : sa lettre de mission ne prévoit pas le '
              'juridique, %s ; ses lignes « Dividendes décidés », « 2777 », « IFU » et sa ligne du tableau sont '
              'retirées ; Marc L. n’a pas de rôle dans 0655, dont l’IFU reste au portefeuille du signataire ; les lignes '
              '« Modernisé » et « Dernières actions » de cette bande disent donc quatre dossiers et un « À faire » du '
              'juridique sans 2777 ni IFU (missions-du-cabinet.md l. 15).' % DCQ))

# Q2 : « 0633 Programmer l'approbation des comptes 2027 » retiré des « À faire » du cabinet
Q2_PAGES = [l.strip() for l in open(T + 'relecture-finale/qw26a1-programmer-0633.txt') if l.strip()]
ajouter('Q2', Q2_PAGES, fn('q2'), fn('q2_bandes'),
        bande('la ligne « 0633 Programmer l’approbation des comptes 2027 » est retirée : la lettre de mission de 0633 ne '
              'prévoit pas le juridique, %s ; les compteurs « À faire » (la tuile et la carte), « Tout », « Pour '
              'information », « Tous les dossiers » et « Lebrun Mobile » baissent d’un, et les nombres de l’« À faire » que '
              'disent les autres lignes de cette bande sont ceux d’après ce retrait ; l’échéance « 0633 Approbation des '
              'comptes 2027 » reste à l’échéancier (missions-du-cabinet.md l. 15 ; production-comptable-du-cabinet.md '
              'l. 31).' % DCQ))

# Q2b (tour 2, suite de Q2, aucun bouton retiré) : les deux pages « À traiter » retiré : « Programmer l'approbation » sur 5 dossiers, sans 0633 ; 216 avait
# donc 29 lignes, dont 10 « À planifier »
ATR = ['images-module-15/R15.2-a-traiter-retire.html', 'images-module-18/F18.2-R15.2-a-traiter-retire.html']
ATR_ETAPES = [
    rempl('<span>« Programmer l’approbation des comptes 2027 » (6 dossiers)</span>',
          '<span>« Programmer l’approbation des comptes 2027 » (5 dossiers)</span>'),
    rempl('<span>Six lignes « Pour information ».</span>', '<span>Cinq lignes « Pour information ».</span>'),
    rempl('les 30 lignes de « À traiter » y sont', 'les 29 lignes de « À traiter » y sont'),
    rempl('<span class="verif-compte">30 lignes</span>', '<span class="verif-compte">29 lignes</span>'),
    rempl('(« Tous 30 », « Atelier Morel 5 », …)', '(« Tous 29 », « Atelier Morel 5 », …)'),
    rempl('« À planifier » (11)</span>', '« À planifier » (10)</span>'),
]
ATR_BANDE = bande('« Programmer l’approbation des comptes 2027 » : 5 dossiers et cinq lignes « Pour information », sans 0633 '
                  'Lebrun Mobile, dont la lettre de mission ne prévoit pas le juridique, %s ; « À traiter » (216) avait donc '
                  '29 lignes, dont 10 « À planifier » (« Tous 29 ») ; l’échéance « 0633 Approbation des comptes 2027 » reste à '
                  'l’échéancier (missions-du-cabinet.md l. 15 ; production-comptable-du-cabinet.md l. 31).' % DCQ)
ajouter('Q2b', ATR[:1], *ATR_ETAPES,
        rempl('l’écran 216 (30 lignes : Urgent 4, Cette semaine 15, À planifier 11)',
              'l’écran 216 (29 lignes : Urgent 4, Cette semaine 15, À planifier 10)'),
        ATR_BANDE)
ajouter('Q2b', ATR[1:], *ATR_ETAPES, ATR_BANDE)

# B1 : « Impôts et taxes » de l'expert-comptable déclaré (W26b-2 et ses fonds)
B1_PAGES = ['images-module-17/N17.10-impots-et-taxes-depot-note-expert-comptable-declare.html',
            'images-module-17/N17.10-impots-et-taxes-expert-comptable-declare.html',
            'images-module-17/N17.10-noter-un-depot-fenetre-expert-comptable-declare.html',
            'images-module-18/F18.8-N17.10-impots-et-taxes-expert-comptable-declare.html',
            'images-module-1d/images-module-17-N17.10-impots-et-taxes-expert-comptable-declare.html',
            'images-module-1d/images-module-17-N17.10-noter-un-depot-fenetre-expert-comptable-declare.html',
            'images-module-1d/images-module-18-F18.8-N17.10-impots-et-taxes-expert-comptable-declare.html']
ajouter('B1', B1_PAGES,
        rempl('Ces échéances sont celles que le cabinet lié remet à la société ; vous les lisez et vous notez les dépôts '
              'que vous faites', 'Ces échéances sont celles de la société ; vous les lisez et notez les dépôts que vous '
                                 'faites hors de PILIQI'),
        rempl('Estimation à date · préparée par le cabinet en janvier (octobre à décembre), télétransmise après votre '
              'accord<', 'Estimation à date · déposée par vous hors de PILIQI, à noter<'),
        bande('« Ces échéances sont celles que le cabinet lié remet à la société » devient « Ces échéances sont celles de '
              'la société ; vous les lisez et notez les dépôts que vous faites hors de PILIQI », et la CA3 du 4e trimestre '
              '« préparée par le cabinet en janvier …, télétransmise après votre accord » devient « déposée par vous hors '
              'de PILIQI, à noter » (et la liasse « Télétransmise par le cabinet » devient « À déposer par vous hors de '
              'PILIQI » là où elle n’est pas encore déposée) : la société n’a pas de cabinet lié, l’expert-comptable déclaré note ce qu’il dépose '
              'hors de PILIQI (cabinets.md l. 16 ; cabinets.md l. 83).'))

ajouter('B1', [c for c in B1_PAGES if 'depot-note' not in c],
        rempl('Télétransmise par le cabinet · délai jusqu’au 18/05/2028 en EDI',
              'À déposer par vous hors de PILIQI · délai jusqu’au 18/05/2028 en EDI'))

# B5 : C3, TVA vue par l'expert-comptable déclaré
C3 = 'images-module-14/N14.2-tva-ca3-notee-vue-expert-comptable-declare.html'
ajouter('B5', [C3],
        rempl('<p class="sub">SARL Troc Multimédia · CA3 trimestrielle, préparée par le cabinet, déposée après votre accord. '
              'Vous voyez le même écran que votre comptable.</p>',
              '<p class="sub">SARL Troc Multimédia · CA3 trimestrielle, déposée par vous hors de PILIQI et notée ici.</p>'),
        rempl('Crédit de TVA saisi : -600,00 € (déclaration du 3e trimestre 2027), à vérifier par votre comptable</p>',
              'Crédit de TVA saisi par la société : -600,00 € (déclaration du 3e trimestre 2027), à vérifier</p>'),
        rempl('<p>Il compte déjà dans votre TVA. Votre comptable le confirme ou le corrige.</p>',
              '<p>Il compte déjà dans la TVA de la société. Vous le confirmez ou le corrigez.</p>'),
        rempl('La déclaration sera préparée début janvier à partir d’octobre, novembre et décembre, puis vous sera envoyée '
              'pour accord et déposée avant le 19/01/2028.',
              'La déclaration porte sur octobre, novembre et décembre ; vous la déposez hors de PILIQI avant le 19/01/2028, '
              'puis vous la notez ici.'),
        bande('sous-titre « CA3 trimestrielle, préparée par le cabinet, déposée après votre accord. Vous voyez le même '
              'écran que votre comptable. » → « CA3 trimestrielle, déposée par vous hors de PILIQI et notée ici. » ; '
              'message « à vérifier par votre comptable … Votre comptable le confirme ou le corrige » → « Crédit de TVA '
              'saisi par la société … à vérifier … Vous le confirmez ou le corrigez » ; période en cours : déposée par '
              'l’expert-comptable déclaré hors de PILIQI, puis notée : il n’y a pas de cabinet lié (cabinets.md l. 16 ; '
              'cabinets.md l. 83).'))

# B6 : pages figées (« inert ») sans fenêtre ouverte
B6_PAGES = ['images-module-14/N14.2-fenetre-corriger-credit-tva-depart-avec-motif-ob-apres.html',
            'images-module-14/N14.2-tva-apres-confirmer-credit-bandeau-verifier-reti.html',
            C3,
            'images-module-17/N17.17-revision-vue-par-la-societe-aucune-revision.html',
            'images-module-17/N17.17-revision-vue-par-la-societe-lien-termine.html',
            'images-module-17/N17.17-revision-vue-par-la-societe-visee-niveau-3.html',
            'images-module-17/N17.17-revision-vue-par-la-societe.html',
            'images-module-17/N17.4-correction-credit-tva-depart-champ-edition-apres.html',
            'images-module-17/N17.4-modification-credit-tva-depart-expert-comptable-apres.html',
            'images-module-17/N17.7-comptes-arretes-apres-enregistrement-arrete-prop.html']
ajouter('B6', B6_PAGES,
        rempl('<div class="pile-m__page" inert>', '<div class="pile-m__page">'),
        bande('la page n’est plus figée (« inert ») : aucune fenêtre n’y est ouverte, tout s’y fait au clavier et à la '
              'souris ; rien d’autre ne change (ecrans.md l. 65).'))

# B6 (suite) : C3 n'étant plus figée, le contrôle des contrastes de la capture voit « Confirmer le crédit » : blanc sur le
# vert 600 (#059669) à 3,77:1 en clair ; le bouton prend le vert 700, comme « Noter la 2777 » de N18.6 (lot V6)
C3_BOUTON_AA = (
    '.piliqi-credit__actions .b.p{background:#047857;border-color:#047857}\n'
    '.piliqi-credit__actions .b.p:hover{background:#065F46;border-color:#065F46}\n'
    ':root[data-theme="dark"] .piliqi-credit__actions .b.p{background:var(--ac);border-color:var(--ac)}\n'
    ':root[data-theme="dark"] .piliqi-credit__actions .b.p:hover{background:var(--ac-h);border-color:var(--ac-h)}\n'
    '@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .piliqi-credit__actions .b.p{background:var(--ac);'
    'border-color:var(--ac)}:root:not([data-theme="light"]) .piliqi-credit__actions .b.p:hover{background:var(--ac-h);'
    'border-color:var(--ac-h)}}\n')
ajouter('B6', [C3],
        rempl('\n</style>\n</head>', '\n' + C3_BOUTON_AA + '</style>\n</head>'),
        bande('couleur de « Confirmer le crédit » au contraste AA, en clair : fond et bordure #059669 → #047857, survol '
              '#065F46 (3,77 → 5,48) ; le sombre garde sa couleur ; le défaut était caché au contrôle tant que la page '
              'était figée (ecrans.md l. 64 et l. 65).'))


# B3 : estimation de la TVA de novembre selon les charges à valider de chaque page
B3_BANDE = ('« TVA du mois (estimation) » refaite d’après les charges à valider de la page : %s ; elle valait 4 916,00 € '
            '(371,00 € de moins que la TVA réelle) quelles que soient les charges à valider (charges-et-tva.md l. 20 ; '
            'donnees-fixes-des-images.md l. %s).')
A_0427 = ['images-module-14/R14.2-charges-assistante.html', 'images-module-14/R14.2-fenetre-ajouter-une-charge-assistante.html']
A_0702 = ['images-module-14/R14.2-charges-sans-signataire.html',
          'images-module-14/R14.2-fenetre-ajouter-une-charge-sans-signataire.html']
A_0641 = ['images-module-14/R14.2-charges-sans-report-du-credit.html',
          'images-module-14/R14.2-fenetre-ajouter-une-charge-signataire.html']
A_0633 = ['images-module-14/R14.2-renvoyer-une-charge.html', 'images-module-17/F17.12-R14.2-charges-collaboratrice.html',
          'images-module-17/F17.12-R14.2-renvoyer-une-charge.html',
          'images-module-17/N17.12-modification-charge-formulaire-edition.html',
          'images-module-17/N17.12-modification-charge-formulaire-edition-apres.html']
W26B3 = 'images-module-17/N17.12-charge-validee-collaboratrice.html'
ajouter('B3', A_0427, fn('kpi_estimation', '5027,00', 'avec les 2 charges à valider'),
        fn('ligne_estimee', ('9396,00', '9285,00', 1), ('4916,00', '5027,00', 2)),
        bande(B3_BANDE % ('Bois du Jura BJ-44512 (TVA 204,00 €) et Fret Express FE-27-4488 (TVA 56,00 €), soit 5 287,00 − '
                          '260,00 = 5 027,00 € et une TVA déductible estimée de 9 285,00 €', '261')))
ajouter('B3', A_0702, fn('kpi_estimation', '5127,00', 'avec les 2 charges à valider'),
        fn('ligne_estimee', ('9396,00', '9185,00', 1), ('4916,00', '5127,00', 2)),
        bande(B3_BANDE % ('Emballages du Rhône ER-8812 (TVA 160,00 €) et Antilles Fret AF-27-0319 (TVA 0,00 €), soit '
                          '5 287,00 − 160,00 = 5 127,00 € et une TVA déductible estimée de 9 185,00 €', '261')))
ajouter('B3', A_0641, fn('kpi_estimation', '5067,00', 'avec la charge à valider'),
        bande(B3_BANDE % ('la seule charge à valider, Pro Mobile Distribution PMD-2210 (TVA 220,00 €), soit 5 287,00 − '
                          '220,00 = 5 067,00 €, « avec la charge à valider » et non plus « les 2 »', '264')))
ajouter('B3', A_0633, fn('kpi_estimation', '5250,00', 'avec 99,21\u00a0€ de TVA de charges à valider'),
        fn('ligne_estimee', ('27792,00', '27854,21', 1), ('18156,00', '17884,21', 1), ('9636,00', '9970,00', 2)),
        bande(B3_BANDE % ('Fret Express FE-27-4410 (TVA 37,00 €) et la commission de la place de marché PDM-COM-11-2027 '
                          '(TVA 62,21 €, autoliquidée : collectée et déductible), soit 5 287,00 − 37,00 = 5 250,00 € ; '
                          'au trimestre, collectée 27 854,21 €, déductible 17 884,21 €, TVA 9 970,00 €, comme le fait '
                          'R14.2-charges-collaboratrice', '227, l. 231 et l. 268')))
ajouter('B3', [W26B3], fn('kpi_estimation', '5250,00', 'avec 62,21\u00a0€ de TVA de charges à valider'),
        fn('ligne_estimee', ('27792,00', '27854,21', 1), ('18156,00', '17884,21', 1), ('9636,00', '9970,00', 2)),
        rempl('<li><b>Note</b> · l’estimation reprend celle de F17.12-R14.2 (écart de 371 € pour 99,21 € de TVA à valider), '
              'à revoir à part.</li>', ''),
        bande(B3_BANDE % ('la seule charge encore à valider, la commission de la place de marché PDM-COM-11-2027 (TVA '
                          '62,21 €, autoliquidée : collectée et déductible), qui ne change pas la TVA due : estimation '
                          '5 250,00 €, égale à la TVA réelle après la validation de Fret Express ; au trimestre, collectée '
                          '27 854,21 €, déductible 17 884,21 €, TVA 9 970,00 € ; la note « écart de 371 € … à revoir à '
                          'part » est retirée', '227, l. 231 et l. 268')))
DF = 'donnees-fixes-des-images.md'
ajouter('B3', [DF],
        rempl('- La TVA du mois de novembre 2027 garde ses quatre chiffres : collectée 14 312,00 €, déductible 9 025,00 €, '
              'réelle 5 287,00 €, estimée 4 916,00 € (« avec les 2 charges à valider »).',
              '- La TVA du mois de novembre 2027 des copies de cet écran (`F17.12-R14.2-charges-collaboratrice`, '
              '`F17.12-R14.2-renvoyer-une-charge`, `R14.2-renvoyer-une-charge`, `N17.12-modification-charge-formulaire-edition` '
              'et sa page « après ») : collectée 14 312,00 €, déductible 9 025,00 €, réelle 5 287,00 €, estimée 5 250,00 € '
              '(« avec 99,21 € de TVA de charges à valider ») : Fret Express FE-27-4410 (TVA 37,00 €) et la commission de la '
              'place de marché PDM-COM-11-2027 (TVA 62,21 €, autoliquidée, donc collectée et déductible), d’où 37,00 € de moins '
              'que la TVA réelle, comme sur l’écran lui-même, qui garde les chiffres de l’écran d’origine (collectée 5 879,28 €, '
              'réelle 1 264,48 €, estimée 1 227,48 €). Après la validation de Fret Express (`N17.12-charge-validee-collaboratrice`) : '
              'déductible 9 062,00 €, réelle 5 250,00 €, estimée 5 250,00 € (« avec 62,21 € de TVA de charges à valider »).'),
        rempl('- Ligne « Estimation, avec les charges à valider » : collectée 27 792,00 € ; déductible 18 156,00 € ; TVA du '
              'trimestre 9 636,00 € (4 720,00 + 4 916,00 = 27 792,00 − 18 156,00) ; crédit reporté 0,00 € ; TVA à payer 9 636,00 € ; '
              'crédit à reporter 0,00 €. L’écart avec la ligne réelle est de 371,00 €, celui de novembre (5 287,00 − 4 916,00).',
              '- Ligne « Estimation, avec les charges à valider » : collectée 27 854,21 € (27 792,00 + 62,21 autoliquidés) ; '
              'déductible 17 884,21 € (17 785,00 + 99,21) ; TVA du trimestre 9 970,00 € (4 720,00 + 5 250,00 = 27 854,21 − '
              '17 884,21) ; crédit reporté 0,00 € ; TVA à payer 9 970,00 € ; crédit à reporter 0,00 €. L’écart avec la ligne '
              'réelle est de 37,00 €, la TVA de Fret Express ; celle de la place de marché, autoliquidée, ne change pas la TVA due. '
              'Après la validation de Fret Express, la ligne réelle devient 27 792,00 € ; 17 822,00 € ; 9 970,00 €, et la ligne '
              'estimée reste 27 854,21 € ; 17 884,21 € ; 9 970,00 €.'),
        rempl('- Ligne « Estimation, avec les charges à valider » : collectée 14 312,00 € ; déductible 9 396,00 € (14 312,00 − '
              '4 916,00) ; TVA du mois 4 916,00 € ; crédit reporté 0,00 € ; TVA à payer 4 916,00 € ; crédit à reporter 0,00 €. '
              'L’écart avec la ligne réelle est de 371,00 €, celui de la page (5 287,00 − 4 916,00).',
              '- Ligne « Estimation, avec les charges à valider », faite des charges à valider de chaque page : pour 0427 (Bois du '
              'Jura BJ-44512, TVA 204,00 € ; Fret Express FE-27-4488, TVA 56,00 €), collectée 14 312,00 € ; déductible '
              '9 285,00 € ; TVA du mois 5 027,00 € ; pour 0702 (Emballages du Rhône ER-8812, TVA 160,00 € ; Antilles Fret '
              'AF-27-0319, TVA 0,00 €), collectée 14 312,00 € ; déductible 9 185,00 € ; TVA du mois 5 127,00 € ; crédit reporté '
              '0,00 € ; crédit à reporter 0,00 €. L’écart avec la ligne réelle est la TVA des charges à valider (260,00 € et '
              '160,00 €).'),
        rempl('« Estimation, avec les charges à valider » 27 792,00 € ; 18 156,00 € ; 9 636,00 € ; 0,00 € ; 9 636,00 € ; 0,00 €.',
              '« Estimation, avec les charges à valider » 27 854,21 € ; 17 884,21 € ; 9 970,00 € ; 0,00 € ; 9 970,00 € ; 0,00 € '
              '(Fret Express 37,00 € de TVA, place de marché 62,21 € autoliquidés).'),
        rempl('lien sur 2 des 3 établissements) : aucun chiffre ajouté ;',
              'lien sur 2 des 3 établissements) : aucun chiffre ajouté, hors la « TVA du mois (estimation) » : 5 067,00 € « avec '
              'la charge à valider » (Pro Mobile Distribution PMD-2210, TVA 220,00 € ; 5 287,00 − 220,00), comme sa fenêtre '
              '`R14.2-fenetre-ajouter-une-charge-signataire` ;'))


# ------------------------------------------------------------------ fonctions des défauts B2 à B14, Q3, Q8
def source_avant(chemin):
    """La copie d'avant d'une autre page (ou la page elle-même si elle n'a pas encore de copie)."""
    return lire_copie(chemin) if a_copie(chemin) else lire(EC_REEL + chemin)


def css_des_bandes():
    """Les règles .annotation de la page C1 (copie d'avant), avec leurs @media, pour une page qui n'avait pas de bande."""
    s = source_avant('images-module-2/X1-inscription-close-menu-du-compte.html')
    css = re.search(r'<style[^>]*>(.*?)</style>', s, re.S).group(1)
    out, i, n = [], 0, len(css)
    while i < n:
        a = css.find('{', i)
        if a < 0:
            break
        sel = css[i:a].strip()
        if sel.startswith('@media') or sel.startswith('@supports'):
            prof, j = 1, a + 1
            while prof:
                if css[j] == '{':
                    prof += 1
                elif css[j] == '}':
                    prof -= 1
                j += 1
            dedans = re.findall(r'[^{}]*\.annotation[^{}]*\{[^{}]*\}', css[a + 1:j - 1])
            if dedans:
                out.append(sel + '{' + ''.join(x.strip() for x in dedans) + '}')
            i = j
        else:
            b = css.find('}', a)
            if '.annotation' in sel:
                out.append(sel.split('*/')[-1].strip() + css[a:b + 1])
            i = b + 1
    if not out:
        raise Ecart('règles .annotation introuvables dans C1')
    return ''.join(out)


def bande_creee(s, *lignes):
    """Page sans bande : la bande (titre et lignes) se pose en tête du <body>, avec ses règles CSS."""
    if BANDE.search(s):
        raise Ecart('la page a déjà une bande')
    m = re.search(r'<body\b[^>]*>', s)
    if not m:
        raise Ecart('pas de <body>')
    titre = ('<aside class="annotation" aria-label="Annotation de maquette"><p class="annotation__titre">Annotation de '
             'maquette · ne se code pas</p><ul class="annotation__liste">%s</ul></aside>' % ''.join(lignes))
    s = s[:m.end()] + titre + s[m.end():]
    h = s.find('</head>')
    return s[:h] + '<style>' + css_des_bandes() + '</style>' + s[h:]


def retirer_alerte(s, texte):
    """Retire la seule alerte <div class="alerte …" role="status">…<p>texte</p></div></div> de la page."""
    m = list(re.finditer(r'<div class="alerte alerte--ok" role="status">(?:(?!<div class="alerte ).)*?<p>%s</p></div></div>'
                         % re.escape(texte), s, re.S))
    if len(m) != 1:
        raise Ecart('alerte « %s » : %d occurrences' % (texte, len(m)))
    return s[:m[0].start()] + s[m[0].end():]


def compteurs_controles(s, *valeurs):
    """Tuiles « Satisfaisants », « À surveiller », « Anomalies » : (libellé, ancien, nouveau)."""
    for libelle, ancien, nouveau in valeurs:
        motif = re.compile(r'(<span class="chiffre__libelle">%s</span><span class="chiffre__valeur">)%s(</span>)'
                           % (re.escape(libelle), ancien))
        s, k = motif.subn(lambda m: m.group(1) + nouveau + m.group(2), s)
        if k != 1:
            raise Ecart('compteur « %s » à %s : %d occurrences' % (libelle, ancien, k))
    return s


def rachat_avec_piece(s, numero, piece, toute_la_page=True):
    """Livre de police : la ligne du rachat `numero` reçoit sa pièce d'identité et l'état « Contrôlé » d'une ligne
    voisine contrôlée ; le filtre « Pièce manquante » passe à 0 et se grise comme les autres filtres à 0 ; l'alerte
    « 1 rachat sans pièce d'identité » du livre, qui ne compte plus rien, disparaît (tour 2). Le contrôle final porte sur
    toute la page, fenêtre comprise (sur F21.1-206, fenetre_piece_du_livre passe avant). Tour 3 : toute_la_page=False
    (F21.1-077, dont la fenêtre « Compléter la pièce d'identité » est ouverte sur ce même rachat) laisse la seule fenêtre
    hors de ce contrôle ; fenetre_piece_du_livre(numero, True), qui doit suivre, contrôle ensuite toute la page."""
    lignes = list(re.finditer(r'<tr(?: class="[^"]*"| )?><td class="lp-nc".*?</tr>', s, re.S))
    cible = [m for m in lignes if 'data-n="%s"' % numero in m.group(0)]
    if len(cible) != 1:
        raise Ecart('ligne du rachat %s : %d occurrences' % (numero, len(cible)))
    controle = None
    for m in lignes:
        c = re.search(r'<td(?: class="")?\s+data-l="Contrôle">(<span title="Contrôlé par le cabinet">.*?</span></span>)</td>', m.group(0), re.S)
        if c and 'data-n="%s"' % numero not in m.group(0):
            controle = c.group(1)
            break
    if controle is None:
        raise Ecart('aucune ligne contrôlée voisine du rachat %s' % numero)
    t = cible[0].group(0)
    t2, k = re.subn(r'(<td(?: class="")?\s+data-l="Pièce d’identité ou facture">)<span class="chip bad s">Manquante</span>(</td><td(?: class="")?\s+data-l="Contrôle">)'
                    r'.*?(</td>)', lambda m: m.group(1) + piece + m.group(2) + controle + m.group(3), t, count=1, flags=re.S)
    if k != 1:
        raise Ecart('rachat %s : cellule de la pièce introuvable' % numero)
    s = s[:cible[0].start()] + t2 + s[cible[0].end():]
    filtre = re.compile(r'(<button aria-pressed="false" class="lpfl-b" data-a="lpfilt" data-d="[^"]*" data-g="[^"]*" '
                        r'data-k="e" data-v="pid") (type="button">Pièce manquante<span class="n">)1(</span>)')
    s, k = filtre.subn(lambda m: m.group(1) + ' disabled="" ' + m.group(2) + '0' + m.group(3), s)
    if k != 1:
        raise Ecart('filtre « Pièce manquante » à 1 : %d occurrences' % k)
    alerte = re.compile(r'<div class="co bad"><svg aria-hidden="true" class="i" height="20" viewbox="0 0 24 24" width="20">'
                        r'<path d="M12 4 2\.5 20h19z"></path><path d="M12 10v4\.5M12 17\.5v\.5"></path></svg><div class="cot">'
                        r'<b>1\xa0rachat sans pièce d’identité</b><p>[^<]*</p></div></div>')
    s, k = alerte.subn('', s)
    if k != 1:
        raise Ecart('alerte « 1 rachat sans pièce d’identité » : %d occurrences' % k)
    vu = s
    if not toute_la_page:
        o = s.find('<div class="ov" data-a="mclose-bg"><div aria-label="Compléter la pièce d’identité"')
        if o < 0 or s.count('aria-label="Compléter la pièce d’identité"') != 1 or ('Rachat n° %s du' % numero) not in s[o:]:
            raise Ecart('fenêtre « Compléter la pièce d’identité » du rachat %s introuvable' % numero)
        vu = s[:o]
    if 'Manquante' in vu.replace('Pièce manquante<span class="n">0', '') or 'sans pièce d’identité</b>' in vu:
        raise Ecart('une pièce « Manquante » ou l’alerte d’un rachat sans pièce reste sur la page')
    return s


def fenetre_piece_du_livre(s, numero, toute_la_page=True):
    """Tour 2 (B9) : la fenêtre « Compléter la pièce d'identité », gardée pour mémoire, est ouverte sur le rachat `numero`,
    que le livre de la même page montre déjà avec sa pièce d'identité et « Contrôlé ». La ligne « Pièce d'identité » de la
    fenêtre reprend cette pièce, mot pour mot, au lieu de « Manquante » ; rien d'autre ne change. Contrôle : plus aucune
    pièce « Manquante » dans la fenêtre ; avec toute_la_page, plus aucune pièce « Manquante », ni « Compléter », ni filtre
    « Pièce manquante » à 1 sur la page, hors de la bande (sur F21.1-206, rachat_avec_piece suit et contrôle toute la page)."""
    o = s.find('<div class="ov" data-a="mclose-bg"><div aria-label="Compléter la pièce d’identité"')
    f = s.find('</form>', o)
    if o < 0 or f < 0 or s.count('aria-label="Compléter la pièce d’identité"') != 1:
        raise Ecart('fenêtre « Compléter la pièce d’identité » introuvable')
    fen = s[o:f]
    if ('Rachat n° %s du' % numero) not in fen:
        raise Ecart('la fenêtre n’est pas celle du rachat %s' % numero)
    lignes = [m for m in re.finditer(r'<tr(?: class="[^"]*"| )?><td class="lp-nc".*?</tr>', s, re.S)
              if 'data-n="%s"' % numero in m.group(0)]
    if len(lignes) != 1:
        raise Ecart('ligne du rachat %s : %d occurrences' % (numero, len(lignes)))
    t = lignes[0].group(0)
    p = re.search(r'<td(?: class="")?\s+data-l="Pièce d’identité ou facture">(.*?)</td>', t, re.S)
    if not p or 'Manquante' in p.group(1) or 'n° ' not in p.group(1):
        raise Ecart('rachat %s : le livre ne donne pas sa pièce d’identité' % numero)
    if not re.search(r'data-l="Contrôle">.*?Contrôlé', t, re.S):
        raise Ecart('rachat %s : la ligne du livre n’est pas contrôlée' % numero)
    puce = '<li><span>Pièce d’identité</span><span><span class="chip bad s">Manquante</span></span></li>'
    if fen.count(puce) != 1:
        raise Ecart('fenêtre du rachat %s : ligne « Pièce d’identité » « Manquante » trouvée %d fois' % (numero, fen.count(puce)))
    fen = fen.replace(puce, '<li><span>Pièce d’identité</span><span>%s</span></li>' % p.group(1))
    if 'Manquante' in fen:
        raise Ecart('fenêtre du rachat %s : une pièce « Manquante » reste' % numero)
    s = s[:o] + fen + s[f:]
    corps = BANDE.sub('', s)
    if toute_la_page and ('chip bad s">Manquante' in corps or 'data-a="lpid"' in corps
                          or 'Pièce manquante<span class="n">1' in corps):
        raise Ecart('une pièce « Manquante », « Compléter » ou le filtre « Pièce manquante 1 » reste sur la page')
    return s


# B5 (tour 2) : pages « TVA » de Jean P., expert-comptable déclaré (pas de cabinet lié) : rien ne s'adresse au propriétaire
TVA_ECD_REMPL = [
    ('<p class="sub">SARL Troc Multimédia · CA3 trimestrielle, préparée par le cabinet, déposée après votre accord. '
     'Vous voyez le même écran que votre comptable.</p>',
     '<p class="sub">SARL Troc Multimédia · CA3 trimestrielle, déposée par vous hors de PILIQI et notée ici.</p>'),
    ('<p>Il compte déjà dans votre TVA. Votre comptable le confirme ou le corrige.</p>',
     '<p>Il compte déjà dans la TVA de la société. Vous le confirmez ou le corrigez.</p>'),
    ('La déclaration sera préparée début janvier à partir d’octobre, novembre et décembre, puis vous sera envoyée '
     'pour accord et déposée avant le 19/01/2028.',
     'La déclaration porte sur octobre, novembre et décembre ; vous la déposez hors de PILIQI avant le 19/01/2028, '
     'puis vous la notez ici.'),
    ('<div class="ts">Préparée en janvier</div>', '<div class="ts">À déposer hors de PILIQI</div>'),
    ('Charges validées par le cabinet, règles de récupération appliquées', 'Charges validées, règles de récupération appliquées'),
    ('<h3>Votre crédit de TVA</h3>', '<h3>Crédit de TVA de départ de la société</h3>'),
    ('<p>Indiquez le crédit de TVA de l’une de vos déclarations déposées, du trimestre d’arrivée (1er trimestre 2027) ou '
     'd’un trimestre suivant. PILIQI calcule votre TVA à partir du trimestre qui suit celui de la déclaration.</p>',
     '<p>Le crédit de TVA de l’une des déclarations déposées de la société, du trimestre d’arrivée (1er trimestre 2027) ou '
     'd’un trimestre suivant. PILIQI calcule la TVA de la société à partir du trimestre qui suit celui de la déclaration.</p>'),
    ('<p class="piliqi-credit__titre">Faites vérifier ce montant par votre expert-comptable.</p>',
     '<p class="piliqi-credit__titre">Saisi par la société, ce montant est à vérifier : vous le confirmez ou le corrigez.</p>'),
    ('<p class="piliqi-credit__titre">Ce montant est vérifié par votre expert-comptable.</p>',
     '<p class="piliqi-credit__titre">Ce montant est vérifié.</p>'),
    ('<p>Il figure à la ligne « Crédit de TVA à reporter » de votre déclaration.',
     '<p>Il figure à la ligne « Crédit de TVA à reporter » de la déclaration de la société.'),
    ('<span class="fi-badge info">À vérifier par votre comptable</span>', '<span class="fi-badge info">À vérifier</span>'),
]
TVA_ECD_INTERDITS = ['votre comptable', 'Votre comptable', 'votre expert-comptable', 'Votre expert-comptable', 'Votre crédit',
                     'vos déclarations', 'votre TVA', 'votre accord', 'votre déclaration', 'préparée par le cabinet',
                     'Préparée en janvier', 'vous sera envoyée', 'par le cabinet', 'cabinet lié', 'même écran que votre',
                     'Faites vérifier', 'Votre cabinet', 'votre cabinet']


def tva_ecd(s):
    """Textes de la page « TVA » vus par l'expert-comptable déclaré : ni « votre comptable », ni cabinet lié ; le message
    de refus d'un solde positif, cité mot pour mot par sa règle, reste (prorata-et-credit-de-tva.md l. 38)."""
    for ancien, nouveau in TVA_ECD_REMPL:
        s = s.replace(ancien, nouveau)
    s = re.sub(r'(<p class="piliqi-credit__titre">Crédit de TVA saisi) : (-[0-9\u202f\u00a0 ]+,\d\d\u00a0?\s?€ \(déclaration du '
               r'3e trimestre 2027\)), à vérifier par votre comptable</p>', r'\1 par la société : \2, à vérifier</p>', s)
    corps = BANDE.sub('', s)
    corps = re.sub(r'<style.*?</style>|<script.*?</script>|<p class="pc-note">.*?</p>', '', corps, flags=re.S)
    restes = [x for x in TVA_ECD_INTERDITS if x in corps]
    if restes:
        raise Ecart('page « TVA » de l’expert-comptable déclaré : %s' % ', '.join(restes))
    return s


_W26B = None


def menu_ref5(s):
    """Le menu de gauche de la référence REF-5 de l'expert-comptable déclaré, l'entrée allumée gardée (fonction
    menu_reference du dessin de W26b, la même que pour C2 à C6)."""
    global _W26B
    if _W26B is None:
        import importlib.util
        spec = importlib.util.spec_from_file_location('w26b_dessiner', R + 'etude-w20/travail/W26b/dessiner.py')
        _W26B = importlib.util.module_from_spec(spec)
        argv = sys.argv
        sys.argv = [argv[0]]
        try:
            spec.loader.exec_module(_W26B)
        finally:
            sys.argv = argv
    try:
        return _W26B.menu_reference(EC_REEL, s, 'B4')
    except SystemExit as ex:
        raise Ecart(str(ex))


PROFIL_LAMBERT_ID = '61 304 728'


def profil_lambert(s):
    """B8 : P3-profil-inscription-close redessiné pour J. Lambert, SARL Garage Lambert, sur l'en-tête de la page
    « Inscription close » (C1, sans son menu ouvert) : ni menu de gauche, ni recherche, ni cloche."""
    c1 = source_avant('images-module-2/X1-inscription-close-menu-du-compte.html')
    tete = re.search(r'<header class="top">.*?</header>', c1, re.S).group(0)
    a = s.find('<div id="app"><header class="top">')
    b = s.find('<main class="main" id="main">')
    if a < 0 or b < 0 or s.count('<div class="shell">') != 1:
        raise Ecart('P3 : en-tête ou menu introuvable')
    s = s[:a] + '<div id="app">' + tete + s[b:]
    if not s.endswith('</main></div></div></body></html>') and '</main></div></div></body>' not in s:
        raise Ecart('P3 : fin de page inattendue')
    s = s.replace('</main></div></div></body>', '</main></div></body>', 1)
    for ancien, nouveau in (
            ('<p class="entete-page__sous-titre">Propriétaire · SAS Maison Ferrand</p>',
             '<p class="entete-page__sous-titre">Inscription close · SARL Garage Lambert</p>'),
            ('<span class="avatar avatar--grand avatar--proprietaire">CF</span>',
             '<span class="avatar avatar--grand avatar--proprietaire">JL</span>'),
            ('<p class="identite-profil__nom">C. Ferrand</p>', '<p class="identite-profil__nom">J. Lambert</p>'),
            ('<b class="nombre-fixe">47 026 851</b>', '<b class="nombre-fixe">%s</b>' % PROFIL_LAMBERT_ID),
            ('<b>02/12/2027 à 18:04</b>', '<b>05/12/2027 à 09:12</b>'),
            ('Modifié le 12/10/2027. Au moins 8 caractères',
             'Choisi le 05/11/2027, à l’inscription. Au moins 8 caractères')):
        if s.count(ancien) != 1:
            raise Ecart('P3 : « %s » trouvé %d fois' % (ancien[:60], s.count(ancien)))
        s = s.replace(ancien, nouveau)
    p6 = source_avant('images-module-2/P6-profil-codes-de-secours.html')
    i = p6.find('Double authentification : en service')
    carte = p6[p6.rfind('<section class="carte">', 0, i):p6.find('</section>', i) + len('</section>')]
    carte = re.sub(r'<div class="carte__pied">.*?</div>(?=</section>$)', '', carte, flags=re.S)
    carte = re.sub(r'<span class="etat-securite__detail">[^<]*</span>',
                   '<span class="etat-securite__detail">Application d’authentification réglée le 06/11/2027, à votre '
                   'première connexion : votre rôle l’exige. Codes de secours : 10 sur 10 disponibles.</span>', carte)
    if 'carte__pied' in carte or 'réglée le 06/11/2027' not in carte:
        raise Ecart('P3 : carte de la double authentification mal reprise')
    fin = '<a class="bouton bouton--secondaire" href="#">'
    k = s.find('Changer le mot de passe</a></div></section>')
    if k < 0:
        raise Ecart('P3 : carte du mot de passe introuvable')
    k = s.find('</section>', k) + len('</section>')
    s = s[:k] + carte + s[k:]
    if 'Ferrand' in BANDE.sub('', s) or 'class="side"' in s or 'data-a="notifs"' in s or 'data-a="palette"' in s:
        raise Ecart('P3 : il reste C. Ferrand, le menu, la cloche ou la recherche')
    if 'id="pop"' in s:
        raise Ecart('P3 : le menu du compte de C1 est resté ouvert')
    return s


def retirer_li(s, *extraits):
    """Retire de la bande chaque ligne <li> qui contient l'un des extraits (chacun exactement une fois)."""
    m = BANDE.search(s)
    if not m:
        raise Ecart('pas de bande')
    bloc = m.group(0)
    for x in extraits:
        lis = [l for l in re.finditer(r'<li\b[^>]*>.*?</li>', bloc, re.S) if x in l.group(0)]
        if len(lis) != 1:
            raise Ecart('ligne de bande « %s » trouvée %d fois' % (x[:60], len(lis)))
        bloc = bloc[:lis[0].start()] + bloc[lis[0].end():]
    return s[:m.start()] + bloc + s[m.end():]


FONCTIONS.update({
    'retirer_li': retirer_li,
    'bande_creee': bande_creee,
    'retirer_alerte': retirer_alerte,
    'compteurs_controles': compteurs_controles,
    'rachat_avec_piece': rachat_avec_piece,
    'fenetre_piece_du_livre': fenetre_piece_du_livre,
    'tva_ecd': tva_ecd,
    'menu_ref5': lambda s: menu_ref5(s),
    'profil_lambert': lambda s: profil_lambert(s),
})

# B2 : W26b-2, dépôt du 12/05/2028 sur une page du 03/12/2027
ajouter('B2', ['images-module-17/N17.10-impots-et-taxes-depot-note-expert-comptable-declare.html'],
        bande('le dépôt du 12/05/2028 suit le modèle de J. Masson ; les autres lignes restent celles du 03/12/2027 : '
              'incohérence de date gardée, à redessiner avec une page datée après le dépôt (cabinets.md l. 16).', 'Note'))

# B10 : W26b-1, citation du « mot de passe actuel »
ajouter('B10', ['images-module-2/X1-inscription-close-telecharger-mes-donnees.html'],
        rempl('demande le format et le mot de passe actuel (inscription-et-verification.md l. 50).',
              'demande le format et le mot de passe actuel, comme la fenêtre du profil P16 (connexion-et-securite.md '
              'l. 59 ; inscription-et-verification.md l. 50).'))

# B12 : C7 à C10, compteurs des contrôles = lignes montrées
ajouter('B12', ['images-module-13/N13.4-comptabilite-tenue-par-le-cabinet-controles.html',
                'images-module-16/F16.17-controles-ecart-du-rapprochement.html',
                'images-module-17/F17.7-F16.17-controles-ecart-du-rapprochement.html',
                'images-module-17/F17.7-N13.4-comptabilite-tenue-par-le-cabinet-controles.html'],
        fn('compteurs_controles', ('Satisfaisants', '8', '5'), ('À surveiller', '3', '2')),
        bande('les compteurs comptent les contrôles que la page montre : « Satisfaisants 5 · À surveiller 2 · Anomalies 0 », '
              'au lieu de « 8 · 3 · 0 » pour sept lignes (cinq satisfaisantes, deux à surveiller) '
              '(comptabilite-cloture-banque-et-tresorerie.md l. 47).'))

# B13 : W26b-4 et W26b-5, fond sans le bandeau d'après geste
ajouter('B13', ['images-module-14/R14.1-fenetre-encaissements-carte-troc-nantes.html',
                'images-module-14/R14.1-fenetre-reglement-du-deposant.html'],
        fn('retirer_alerte', 'Question envoyée au client.'),
        bande('le fond n’a plus le bandeau « Question envoyée au client. » : la fenêtre s’ouvre depuis le suivi des pièces, '
              'pas juste après l’envoi d’une question ; la question du 03/12 sur une autre pièce reste à sa ligne '
              '(cabinet-hors-des-etablissements.md l. 20).', 'Note'))

# B14 : nom de la société coupé dans le bouton du compte (pages « Inscription close »)
B14_LIGNE = ('le nom « Inscription close · SARL Garage Lambert » se lit entier dans le bouton du compte : sa largeur passe '
             'de 210 à 240 px ; aucun texte ne change (ecrans.md l. 65).')
ajouter('B14', ['images-module-2/X1-inscription-close-menu-du-compte.html',
                'images-module-2/X1-inscription-close-telecharger-mes-donnees.html',
                'images-module-1d/images-module-2-X1-inscription-close.html'],
        rempl('line-height:1.25;max-width:210px;white-space:nowrap', 'line-height:1.25;max-width:240px;white-space:nowrap'),
        bande(B14_LIGNE))
ajouter('B14', ['images-module-2/X1-inscription-close.html'],
        rempl('line-height:1.25;max-width:210px;white-space:nowrap', 'line-height:1.25;max-width:240px;white-space:nowrap'),
        fn('bande_creee', '<li><b>Changé</b> · %s</li>' % B14_LIGNE))

# B8 : « Votre profil » de J. Lambert (inscription close)
ajouter('B8', ['images-module-2/P3-profil-inscription-close.html'],
        fn('profil_lambert'),
        fn('bande_creee', '<li><b>Changé</b> · page redessinée pour J. Lambert, SARL Garage Lambert, inscription close, sur '
                          'l’en-tête de la page « Inscription close » : ni menu de gauche, ni recherche, ni cloche ; '
                          'identifiant, adresse de connexion retirée, mot de passe et double authentification en service '
                          '(inscription-et-verification.md l. 50 ; connexion-et-securite.md l. 34 et l. 53).</li>'
                          '<li><b>Données fixes</b> · identifiant 61 304 728, dernière connexion le 05/12/2027 à 09:12, '
                          'mot de passe choisi le 05/11/2027, double authentification réglée le 06/11/2027 : états '
                          'illustratifs de J. Lambert, au lieu de ceux de C. Ferrand.</li>',
                          '<li><b>Changé</b> · %s</li>' % B14_LIGNE),
        rempl('line-height:1.25;max-width:210px;white-space:nowrap', 'line-height:1.25;max-width:240px;white-space:nowrap'))

# B8 : la copie servie par la maquette cliquable (partie 2) reçoit le même redessin ; ses lignes de bande sur l'avatar
# « MA » du sélecteur de société de SAS Maison Ferrand ne valent plus (la page n'a plus de sélecteur)
ajouter('B8', ['images-module-1d/images-module-2-P3-profil-inscription-close.html'],
        fn('profil_lambert'),
        fn('retirer_li', 'L’avatar du sélecteur de société prend', 'avatar du sélecteur « MF » → « MA »'),
        bande(B14_LIGNE),
        bande('identifiant 61 304 728, dernière connexion le 05/12/2027 à 09:12, mot de passe choisi le 05/11/2027, double '
              'authentification réglée le 06/11/2027 : états illustratifs de J. Lambert, au lieu de ceux de C. Ferrand.',
              'Données fixes'),
        bande('page redessinée pour J. Lambert, SARL Garage Lambert, inscription close, sur l’en-tête de la page '
              '« Inscription close » : ni menu de gauche, ni recherche, ni cloche ; identifiant, adresse de connexion '
              'retirée, mot de passe et double authentification en service ; les lignes sur l’avatar « MA » du sélecteur '
              'de société sont retirées : la page n’a plus de sélecteur (inscription-et-verification.md l. 50 ; '
              'connexion-et-securite.md l. 34 et l. 53).'),
        rempl('line-height:1.25;max-width:210px;white-space:nowrap', 'line-height:1.25;max-width:240px;white-space:nowrap'))

# B9 : rachat 2027-147 avec sa pièce d'identité ; F21.1-077 pour mémoire
B9_PIECE = ('Carte nationale d’identité<small class="blk muted">n° K4TR8N2PX · 09/05/2022 · Préfecture du Rhône</small>')
ajouter('B9', ['images-module-21/N21.1-cloture-livre-police-etablissement.html',
               'images-module-22/F21b.3-livre-de-police-phrase-du-cabinet.html',
               'images-module-22/N21b.3-apercu-recepisse-declaration-prealable-pdf-ou-ph.html',
               'images-module-22/N21b.3-cloture-livre-police-etablissement-confirmation.html',
               'images-module-22/N21b.3-cloture-livre-police-etablissement-confirmation-apres.html'],
        fn('rachat_avec_piece', '2027-147', B9_PIECE),
        bande('le rachat 2027-147 de MULLER Gabriel a sa pièce d’identité (carte nationale d’identité n° K4TR8N2PX, '
              '09/05/2022, préfecture du Rhône) et est contrôlé ; « Compléter », le filtre « Pièce manquante 1 » et '
              'l’alerte « 1 rachat sans pièce d’identité » (qui demandait de l’ajouter en mention datée) disparaissent : '
              'un rachat sans pièce d’identité est refusé, une pièce oubliée ne se complète pas après coup '
              '(livre-de-police-et-occasion.md l. 34).'))
F21_077 = 'images-module-21/F21.1-077-livre-de-police-completer-la-piece-d-identite.html'
ajouter('B9', [F21_077],
        bande('pour mémoire, comme F21.1-198, -202 et -206 : la fenêtre « Compléter la pièce d’identité » ne se code pas, '
              'un rachat sans pièce d’identité est refusé et une pièce oubliée ne se complète pas après coup ; le livre '
              'donne au rachat 2027-147 sa pièce d’identité (livre-de-police-et-occasion.md l. 34).', 'Note'))

# B9 (tour 2) : F21.1-206 au livre des pages corrigées (rachat 2027-147 avec sa pièce, contrôlé, filtre à 0) ; F21.1-198 et
# -202 n'ont pas le rachat 2027-147 ni de filtre « Pièce manquante » à 1. Sur les trois, la fenêtre « Compléter la pièce
# d'identité » reste pour mémoire, comme F21.1-077, mais sa ligne « Pièce d'identité » reprend la pièce que le livre de la
# page donne au rachat ouvert (PAR-041, 2027-801, 2027-127) au lieu de « Manquante » ; le reste de ces pages ne change pas
F21_206 = 'images-module-21/F21.1-206-livre-de-police-completer-la-piece-d-identite.html'
B9_NOTE_FENETRE = ('pour mémoire, comme F21.1-077 : la fenêtre « Compléter la pièce d’identité » ne se code pas, un rachat sans '
                   'pièce d’identité est refusé et une pièce oubliée ne se complète pas après coup ; le reste de la page ne '
                   'change pas (livre-de-police-et-occasion.md l. 34).')
B9_FENETRE = ('la fenêtre « Compléter la pièce d’identité », gardée pour mémoire, est ouverte sur le rachat %s, que le livre '
              'de la page montre avec sa pièce d’identité (%s) et « Contrôlé » : sa ligne « Pièce d’identité » reprend cette '
              'pièce au lieu de « Manquante » ; aucun rachat de la page n’est sans pièce d’identité '
              '(livre-de-police-et-occasion.md l. 34).')
ajouter('B9', [F21_206],
        fn('fenetre_piece_du_livre', '2027-127', False),
        fn('rachat_avec_piece', '2027-147', B9_PIECE),
        fn('retirer_li', 'pastille « Pièce manquante », en rouge → en orange'),
        bande('le rachat 2027-147 de MULLER Gabriel a sa pièce d’identité (carte nationale d’identité n° K4TR8N2PX, '
              '09/05/2022, préfecture du Rhône) et est contrôlé, comme sur les pages du livre corrigées ; la pastille '
              '« Pièce manquante » de sa ligne, le filtre « Pièce manquante 1 » (le filtre passe à 0) et l’alerte « 1 rachat '
              'sans pièce d’identité » disparaissent, et la ligne de bande sur la couleur de cette pastille ne vaut plus : '
              'un rachat sans pièce d’identité est refusé '
              '(livre-de-police-et-occasion.md l. 34).'),
        bande(B9_FENETRE % ('2027-127 de MARTIN Hugo', 'carte nationale d’identité n° C0DZAFA0N, 03/01/2016, préfecture '
                            'du Rhône')),
        bande(B9_NOTE_FENETRE, 'Note'))
ajouter('B9', ['images-module-21/F21.1-198-livre-de-police-completer-la-piece-d-identite.html'],
        fn('fenetre_piece_du_livre', 'PAR-041'),
        bande(B9_FENETRE % ('PAR-041 de DAVID Amine', 'passeport n° PL5RZVPFE, 18/03/2021, préfecture de police de Paris')),
        bande(B9_NOTE_FENETRE, 'Note'))
ajouter('B9', ['images-module-21/F21.1-202-livre-de-police-completer-la-piece-d-identite.html'],
        fn('fenetre_piece_du_livre', '2027-801'),
        bande(B9_FENETRE % ('2027-801 de MARCHAND Nina', 'carte nationale d’identité n° E7TXA3R9D, 20/10/2017, préfecture '
                            'de la Loire-Atlantique')),
        bande(B9_NOTE_FENETRE, 'Note'))

# B5 (tour 2) : C3 et les autres pages « TVA » de Jean P. (point 6 de la vérification ; pas les copies depart-*, gelées)
TVA_ECD_PAGES = [
    C3,
    'images-module-14/E14.2-tva-credit-a-verifier.html', 'images-module-14/E14.2-noter-une-ca3.html',
    'images-module-14/N14.2-fenetre-corriger-credit-tva-depart-avec-motif-ob.html',
    'images-module-14/N14.2-fenetre-corriger-credit-tva-depart-avec-motif-ob-apres.html',
    'images-module-14/N14.2-tva-apres-confirmer-credit-bandeau-verifier-reti.html',
    'images-module-17/F17.4-E14.2-noter-une-ca3.html', 'images-module-17/F17.4-E14.2-tva-credit-a-verifier.html',
    'images-module-17/N17.4-correction-credit-tva-depart-champ-edition.html',
    'images-module-17/N17.4-correction-credit-tva-depart-champ-edition-apres.html',
    'images-module-17/N17.4-modification-credit-tva-depart-expert-comptable.html',
    'images-module-17/N17.4-modification-credit-tva-depart-expert-comptable-apres.html',
    'images-module-1d/images-module-14-E14.2-noter-une-ca3.html',
    'images-module-1d/images-module-14-E14.2-tva-credit-a-verifier.html',
    'images-module-1d/images-module-17-F17.4-E14.2-noter-une-ca3.html',
    'images-module-1d/images-module-17-F17.4-E14.2-tva-credit-a-verifier.html']
ajouter('B5', TVA_ECD_PAGES, fn('tva_ecd'),
        bande('textes vus par l’expert-comptable déclaré, qui n’a pas de cabinet lié : rien ne s’adresse au propriétaire ; '
              'sous-titre « CA3 trimestrielle, déposée par vous hors de PILIQI et notée ici » ; message du crédit « saisi par '
              'la société …, à vérifier … Vous le confirmez ou le corrigez » ; carte « Crédit de TVA de départ de la '
              'société », sur les déclarations de la société, avec « Saisi par la société, ce montant est à vérifier : vous '
              'le confirmez ou le corrigez » (ou « Ce montant est vérifié ») et l’état « À vérifier » au lieu de « À vérifier '
              'par votre comptable » ; tuile « À déposer hors de PILIQI » au lieu de « Préparée en janvier » ; période en '
              'cours déposée par lui hors de PILIQI, puis notée ; « Charges validées, règles de récupération appliquées » ; '
              'le message de refus d’un solde positif reste cité mot pour mot (cabinets.md l. 16 ; cabinets.md l. 83 ; '
              'declaration-de-tva.md l. 24 ; prorata-et-credit-de-tva.md l. 38, l. 43 et l. 45).'))

# Q8 : Marc L. juriste de 0633, la lettre sans juridique
ajouter('Q8', ['images-module-18/R18.1-onglets-lettre-de-mission-sans-juridique.html'],
        bande('le rôle de juriste reste nommé sur 0633 ; la lettre ne prévoyant pas le juridique, l’onglet le dit, '
              '%s (missions-du-cabinet.md l. 15).' % DCQ))

# B4 : menu de gauche de Jean P. = REF-5 (hors la page de la déclaration retirée, dont le menu réduit est voulu)
B4_PAGES = [l.split()[-1] for l in open(T + 'relecture-finale/menus-jean-p-hors-ref5.txt') if l.strip()]
B4_PAGES = [c for c in B4_PAGES if c != 'images-module-16/N16.1-pieces-declaration-retiree.html']
ajouter('B4', B4_PAGES, fn('menu_ref5'),
        bande('Menu de gauche de l’expert-comptable déclaré : celui de la référence REF-5, l’entrée allumée restant celle de '
              'la page ; « Factures reçues », « Paie » et « Juridique » disparaissent là où ils étaient, « Échanges », '
              '« Impôts et taxes », « Pièces », « Contrôles », « Rémunérations » et « Associés et dividendes » y sont '
              '(ecrans.md l. 99 ; cabinets.md l. 83 et l. 84).'))


# ------------------------------------------------------------------ tour 3 (relecture-finale/verification-tour2.md)
# B9 (tour 3) : F21.1-077 au livre des pages corrigées. Sa fenêtre « Compléter la pièce d'identité » est ouverte sur le
# rachat 2027-147 lui-même : la ligne du livre reçoit sa pièce (rachat_avec_piece, fenêtre hors de son contrôle), puis la
# fenêtre reprend la pièce du livre et toute la page est contrôlée (fenetre_piece_du_livre) ; le formulaire, gardé pour
# mémoire, est vide comme sur F21.1-206 (numéro, date « jj/mm/aaaa », autorité).
ajouter('B9', [F21_077],
        fn('rachat_avec_piece', '2027-147', B9_PIECE, False),
        fn('fenetre_piece_du_livre', '2027-147', True),
        rempl('<input autocomplete="off" name="num" value="F4KZR29T7"/>', '<input autocomplete="off" name="num" value=""/>'),
        rempl('<input max="2027-12-03" name="dt" type="text" value="12/06/2019"/>',
              '<input max="2027-12-03" name="dt" type="date" value=""/>'),
        rempl('<input name="aut" placeholder="Préfecture, mairie, consulat…" value="Préfecture du Rhône"/>',
              '<input name="aut" placeholder="Préfecture, mairie, consulat…" value=""/>'),
        fn('retirer_li', 'la nature de la pièce, le numéro et la date sont ceux que la maquette y met'),
        bande('le rachat 2027-147 de MULLER Gabriel a sa pièce d’identité (carte nationale d’identité n° K4TR8N2PX, '
              '09/05/2022, préfecture du Rhône) et est contrôlé, comme sur F21.1-206 et les autres pages du livre '
              'corrigées ; « Compléter », la pastille de sa ligne, le filtre « Pièce manquante 1 » (le filtre passe à 0) et '
              'l’alerte « 1 rachat sans pièce d’identité » disparaissent : un rachat sans pièce d’identité est refusé, une '
              'pièce oubliée ne se complète pas après coup (livre-de-police-et-occasion.md l. 34).'),
        bande(B9_FENETRE % ('2027-147 de MULLER Gabriel', 'carte nationale d’identité n° K4TR8N2PX, 09/05/2022, '
                            'préfecture du Rhône')),
        bande('le formulaire de la fenêtre est vide, comme sur F21.1-206 : numéro, date « jj/mm/aaaa » et autorité ; '
              'la pièce préremplie (n° F4KZR29T7, délivrée le 12/06/2019, préfecture du Rhône) et la ligne de bande qui la '
              'disait sont retirées (livre-de-police-et-occasion.md l. 34).'))

# Q2c (tour 3, suite de Q2) : les deux pages de l'« À faire » filtré sur 0427 gardent les compteurs non filtrés de
# R15.2-a-faire-du-cabinet, qui n'a plus la ligne « 0633 Programmer l'approbation des comptes 2027 » ; les 9 lignes de
# 0427, « Urgent 8 », « En attente 22 » et les autres puces ne changent pas.
FILTRE_0427 = ['images-module-15/R15.2-a-faire-filtre-par-dossier.html',
               'images-module-18/F18.2-R15.2-a-faire-filtre-par-dossier.html']
ajouter('Q2c', FILTRE_0427,
        rempl('<button class="filtre filtre--actif">Tout<span class="filtre__nombre">44</span></button>',
              '<button class="filtre filtre--actif">Tout<span class="filtre__nombre">43</span></button>'),
        rempl('<button class="filtre">Pour information<span class="filtre__nombre">14</span></button>',
              '<button class="filtre">Pour information<span class="filtre__nombre">13</span></button>'),
        rempl('<span>Tous les dossiers<small>44</small></span>', '<span>Tous les dossiers<small>43</small></span>'),
        rempl('<span>Lebrun Mobile<small>6</small></span>', '<span>Lebrun Mobile<small>5</small></span>'),
        rempl('« Tout » 44, « Tous les dossiers » 44, « Pour information » 14 et « Lebrun Mobile » 6, comme '
              'R15.2-a-faire-du-cabinet, qui a l’entrée « Pour information » de 0633 ; la page est filtrée sur 0427, la '
              'ligne de 0633 n’y paraît pas, et les chiffres de 43 que disent les lignes de la bande au-dessus sont ceux '
              'd’avant cette ligne (',
              '« Tout » 43, « Tous les dossiers » 43, « Pour information » 13 et « Lebrun Mobile » 5, comme '
              'R15.2-a-faire-du-cabinet, qui a l’entrée « Pour information » de 0633 (régime de TVA) et n’a plus la ligne '
              '« 0633 Programmer l’approbation des comptes 2027 » ; la page est filtrée sur 0427, aucune ligne de 0633 n’y '
              'paraît ('),
        bande('compteurs non filtrés de l’« À faire » alignés sur R15.2-a-faire-du-cabinet, d’où la ligne « 0633 Programmer '
              'l’approbation des comptes 2027 » est retirée, %s : « Tout » 44 → 43, « Tous les dossiers » 44 → 43, « Pour '
              'information » 14 → 13 et « Lebrun Mobile » 6 → 5 ; « Urgent 8 », « En attente 22 », les autres puces et les '
              '9 lignes de 0427 ne changent pas ; la ligne « compteurs seuls » de cette bande dit ces nombres '
              '(missions-du-cabinet.md l. 15 ; cabinets.md l. 90).' % DCQ))

# B6 (tour 3) : pages du lot figées sans fenêtre ouverte (« inert » sur l'en-tête et sur le reste de la page) : les trois
# pages de Sarah V. dessinées par W26a sur un cadre dont la fenêtre a été retirée, et les quatre pages N17.12 du lot
B6_TOUR3 = ['images-module-18/R18.1-onglets-paie-0702-sarah-v.html',
            'images-module-18/R18.1-onglets-role-sans-acces-conseil-0702-sarah-v.html',
            'images-module-18/R18.1-onglets-role-sans-acces-juridique-0702-sarah-v.html',
            'images-module-17/N17.12-fec-produit-dossier-telechargement-etat-fec-prod.html',
            'images-module-17/N17.12-fec-produit-remis-societe-etat-fec-remis.html',
            'images-module-17/N17.12-mois-novembre-fige-confirmation-etat-fige.html',
            'images-module-17/N17.12-saisie-ecriture-formulaire-nouvelle-ecriture-apres.html']
ajouter('B6', B6_TOUR3,
        rempl('<header class="top" inert>', '<header class="top">'),
        rempl('<div class="shell" inert>', '<div class="shell">'),
        bande('la page n’est plus figée (« inert ») : aucune fenêtre n’y est ouverte, l’en-tête, le menu et la page se '
              'cliquent et tout s’y fait au clavier ; rien d’autre ne change (ecrans.md l. 65).'))

# B6, tour 3 (suite) : les pages d'avant le lot figées sans fenêtre, dont l'« inert » est déjà dans HEAD (relecture du
# tour 2, « Liens inaccessibles ») ; l'attribut s'y écrit « inert » ou « inert="" »
B6_BANDE_PAGE = ('la page n’est plus figée (« inert ») : aucune fenêtre n’y est ouverte, l’en-tête, le menu et la page se '
                 'cliquent et tout s’y fait au clavier ; rien d’autre ne change (ecrans.md l. 65).')
B6_BANDE_ENTETE = ('l’en-tête n’est plus figé (« inert ») : aucune fenêtre n’y est ouverte, l’en-tête se clique et tout '
                   's’y fait au clavier ; rien d’autre ne change (ecrans.md l. 65).')
B6_AVANT_LOT_NU = ['images-module-07/N7.6-fiche-ticket-annulation-bordereau-notee.html',
                   'images-module-1/N1-reactiver-compte-suspendu-confirmation-apres.html',
                   'images-module-11/N11.9-liste-travaux-inventaire-apres-marquer-sans-obje.html',
                   'images-module-11/N11.9-travail-inventaire-repris-sans-objet-faire-avant.html',
                   'images-module-17/N17.1-tva-dossier-non-lie-apres-note-depot-ca3-etat-de.html',
                   'images-module-1b/N1.3-equipe-etablissement-apres-redonner-acces-vidal.html',
                   'images-module-2/N2-profil-apres-retrait-appareil-confiance-ligne-di.html']
B6_AVANT_LOT_VIDE = ['images-module-04/N4.7-modification-service-formulaire-nouveau-service.html',
                     'images-module-1b/N1.1-liste-etablissements-apres-changement-etablissem.html',
                     'images-module-1b/N1.2-liste-etablissements-apres-changement-siret-lyon.html',
                     'images-module-20/N20.1-fil-comptable-clos.html',
                     'images-module-20/N20.1-relance-envoyee-demande-comptable.html',
                     'images-module-20/N20.6-fenetre-corriger-charge-validee-motif-obligatoir-apres.html',
                     'images-module-20b/N20.6-confirmation-suppression-charge-valider-apres.html',
                     'images-module-20b/N20.6-fenetre-ecrire-chiffres-charge-deposee-sans-chif-apres.html',
                     'images-module-23/N23.1-fiche-facture-avec-lien-retire-section-paiement.html',
                     'images-module-23/N23.7-banque-societe-apres-affectation-versement-strip.html']
B6_AVANT_LOT_ENTETE_NU = ['images-module-13/N13.1-fenetre-redonner-acces-membre-presence-membre-apres.html']
B6_AVANT_LOT_ENTETE_VIDE = ['images-module-13/N13.2-fenetre-corriger-adresse-personne-invitee-expert-apres.html',
                            'images-module-13/N13.2-nouveau-lien-envoye-personne-expert-comptable-de-apres.html',
                            'images-module-13/N13.2-page-cabinet-comptable-apres-designation-autre-c.html',
                            'images-module-13/N13.2-reactivation-personne-expert-comptable-declare-c-apres.html',
                            'images-module-13/N13.2-reintegration-personne-retiree-expert-comptable-apres.html',
                            'images-module-13/N13.2-retrait-personne-expert-comptable-declare-confir-apres.html',
                            'images-module-13/N13.2-suspension-personne-expert-comptable-declare-con-apres.html']
B6_AVANT_LOT = B6_AVANT_LOT_NU + B6_AVANT_LOT_VIDE + B6_AVANT_LOT_ENTETE_NU + B6_AVANT_LOT_ENTETE_VIDE
ajouter('B6', B6_AVANT_LOT_NU,
        rempl('<header class="top" inert>', '<header class="top">'),
        rempl('<div class="shell" inert>', '<div class="shell">'),
        bande(B6_BANDE_PAGE))
ajouter('B6', B6_AVANT_LOT_VIDE,
        rempl('<header class="top" inert="">', '<header class="top">'),
        rempl('<div class="shell" inert="">', '<div class="shell">'),
        bande(B6_BANDE_PAGE))
ajouter('B6', B6_AVANT_LOT_ENTETE_NU,
        rempl('<header class="top" inert>', '<header class="top">'),
        bande(B6_BANDE_ENTETE))
ajouter('B6', B6_AVANT_LOT_ENTETE_VIDE,
        rempl('<header class="top" inert="">', '<header class="top">'),
        bande(B6_BANDE_ENTETE))

# T3m, tour 3 : forme des marques des décisions QW26a-1 et QW26a-2 dans la bande de W26a-26 et de la page « lien
# terminé » : la marque s'écrit seule entre ses parenthèses, sans mot devant
ajouter('T3m', ['images-module-18/R18.1-onglets-sans-mission-juridique-0633-claire-d.html'],
        rempl('la lettre de mission de 0633 ne prévoit pas le juridique (QW26a-1, décision de Claude, option '
              'recommandée) : les pages',
              'la lettre de mission de 0633 ne prévoit pas le juridique, selon QW26a-1 (décision de Claude, option '
              'recommandée) : les pages'))
ajouter('T3m', ['donnees-fixes-des-images.md'],
        *[rempl('(%s ; décision de Claude, option recommandée)' % x, '(%s) (décision de Claude, option recommandée)' % x)
          for x in ('N6.13, N6.14, N6.15', 'N6.13 à N6.15', 'N19.11 à N19.14', 'N10.7', 'N5.11 à N5.15', 'N7.10, N7.11',
                    'N10.8 à N10.11', 'N6.16', 'R26.1, NC1')])
ajouter('T3m', ['images-module-18/R18.1-onglets-lien-termine-paie-0731-claire-d.html'],
        rempl('la lettre de mission n’est plus en cause (QW26a-2, décision de Claude, option recommandée) '
              '(isolation-cabinets.md l. 77 ; missions-du-cabinet.md l. 15).',
              'la lettre de mission n’est plus en cause (isolation-cabinets.md l. 77 ; missions-du-cabinet.md l. 15), '
              'selon QW26a-2 (décision de Claude, option recommandée).'))

# T3c, tour 3 : contraste des boutons principaux des deux pages E14.2 de module-14 (relecture du tour 2, « Déjà dits ») :
# blanc sur le vert 600 (#059669, --ac de la société en clair) à 3,77:1 ; en clair, le bouton prend le vert 700, comme C3
E14_2 = ['images-module-14/E14.2-tva-credit-a-verifier.html', 'images-module-14/E14.2-noter-une-ca3.html']
E14_2_BOUTON_AA = (
    '.b.p{background:#047857;border-color:#047857}\n'
    '.b.p:hover{background:#065F46;border-color:#065F46}\n'
    ':root[data-theme="dark"] .b.p{background:var(--ac);border-color:var(--ac)}\n'
    ':root[data-theme="dark"] .b.p:hover{background:var(--ac-h);border-color:var(--ac-h)}\n'
    '@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .b.p{background:var(--ac);'
    'border-color:var(--ac)}:root:not([data-theme="light"]) .b.p:hover{background:var(--ac-h);'
    'border-color:var(--ac-h)}}\n')
ajouter('T3c', E14_2,
        rempl('\n</style>\n</head>', '\n' + E14_2_BOUTON_AA + '</style>\n</head>'),
        bande('couleur des boutons principaux au contraste AA, en clair : fond et bordure #059669 → #047857, survol '
              '#065F46 (3,77 → 5,48), comme « Confirmer le crédit » de N14.2 ; le sombre garde sa couleur '
              '(ecrans.md l. 64).'))

# T3g, tour 3 : la galerie du module 15 annonce les 29 lignes de « À traiter » (216), comme R15.2-a-traiter-retire
# (relecture du tour 2, « Déjà dits ») ; la galerie n'a ni bande ni capture
ajouter('T3g', ['images-module-15/index.html'],
        rempl('« À traiter » (216) retiré : où va chacune de ses 30 lignes',
              '« À traiter » (216) retiré : où va chacune de ses 29 lignes'))


# ------------------------------------------------------------------ tour 4 (relecture-finale/verification-tour3.md)
# B9 (tour 4) : l'onglet « Livre de police » porte le nombre des rachats sans pièce d'identité du livre, et aucun nombre
# quand il n'y en a pas (démonstration gelée, app-fin3.js l. 582, lue seulement). Le rachat 2027-147 ayant sa pièce, le
# livre de Lebrun Mobile n'a plus aucun rachat sans pièce : l'onglet perd son « 1 » sur les sept pages B9 qui montrent
# ce livre et sur F21b.4 (« Stock et occasions » de N. Lebrun, même société, onglet « Registre des objets » ouvert), comme
# sur F21.1-198 et F21.1-202. Rien d'autre ne change sur ces pages.
B9_ONGLET = ('l’onglet « Livre de police » n’a plus de nombre : ce nombre compte les rachats sans pièce d’identité, et le '
             'livre n’en a plus aucun, le rachat 2027-147 ayant sa pièce ; l’onglet s’écrit sans nombre, comme sur F21.1-198 '
             'et F21.1-202 (livre-de-police-et-occasion.md l. 34).')
B9_ONGLET_F21B4 = ('l’onglet « Livre de police » n’a plus de nombre : ce nombre compte les rachats sans pièce d’identité, et le '
                   'livre de Lebrun Mobile n’en a plus aucun, le rachat 2027-147 ayant sa pièce (carte nationale d’identité '
                   'n° K4TR8N2PX, 09/05/2022, préfecture du Rhône), comme sur les pages du livre corrigées ; l’onglet '
                   's’écrit sans nombre, comme sur F21.1-198 et F21.1-202 (livre-de-police-et-occasion.md l. 34).')
B9_ONGLET_PAGES = ['images-module-21/F21.1-077-livre-de-police-completer-la-piece-d-identite.html',
                   'images-module-21/F21.1-206-livre-de-police-completer-la-piece-d-identite.html',
                   'images-module-21/N21.1-cloture-livre-police-etablissement.html',
                   'images-module-22/F21b.3-livre-de-police-phrase-du-cabinet.html',
                   'images-module-22/N21b.3-apercu-recepisse-declaration-prealable-pdf-ou-ph.html',
                   'images-module-22/N21b.3-cloture-livre-police-etablissement-confirmation.html',
                   'images-module-22/N21b.3-cloture-livre-police-etablissement-confirmation-apres.html']
F21B4 = 'images-module-22/F21b.4-stock-et-occasions-phrase-du-cabinet.html'
ajouter('B9', B9_ONGLET_PAGES,
        rempl('>Livre de police <span>1</span></button>', '>Livre de police</button>'),
        bande(B9_ONGLET))
ajouter('B9', [F21B4],
        rempl('>Livre de police <span>1</span></button>', '>Livre de police</button>'),
        bande(B9_ONGLET_F21B4))


# ------------------------------------------------------------------ calcul, écriture, vérification
def etapes(chemin, avec_bande=True):
    return [e for _, e in PAGES.get(chemin, []) if avec_bande or e[0] != 'bande']


def avant(chemin):
    return lire_copie(chemin)


def attendu(chemin):
    return appliquer_etapes(avant(chemin), etapes(chemin), True, chemin)


def contenu(chemin, s):
    """Les étapes hors bande de chemin appliquées à s (une autre copie de la même page)."""
    return appliquer_etapes(s, etapes(chemin, False), False, chemin)


def verifier():
    """Problèmes : chaque page changée = sa copie d'avant + ses étapes, exactement."""
    probs = []
    for c in PAGES:
        if not a_copie(c):
            probs.append('%s : copie d’avant les finitions absente' % c)
            continue
        try:
            att = attendu(c)
        except Ecart as ex:
            probs.append('%s : étapes des finitions inapplicables à la copie d’avant (%s)' % (c, ex))
            continue
        if not os.path.isfile(EC + c) or lire(EC + c) != att:
            probs.append('%s : la page n’est pas la copie d’avant les finitions plus leurs seules étapes' % c)
    return probs


def defauts_de(chemin):
    return sorted({d for d, _ in PAGES.get(chemin, [])})


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'verifier'
    if cmd == 'essai':
        erreurs = 0
        for c in PAGES:
            try:
                appliquer_etapes(lire_copie(c) if a_copie(c) else lire(EC + c), etapes(c), True, c)
            except Ecart as ex:
                erreurs += 1
                print('ERREUR', ex)
        print('%d pages, %d erreur(s)' % (len(PAGES), erreurs))
        return 1 if erreurs else 0
    if cmd == 'liste':
        print('\n'.join(PAGES))
        return 0
    if cmd == 'appliquer':
        os.makedirs(COPIES, exist_ok=True)
        ecrites, erreurs = 0, []
        for c in PAGES:
            if not a_copie(c):
                garder_copie(c)
            try:
                att = attendu(c)
            except Ecart as ex:
                erreurs.append(str(ex))
                continue
            if lire(EC + c) != att:
                ecrire(EC + c, att)
                ecrites += 1
        reg = {c: {'defauts': defauts_de(c),
                   'copie': copie_de(c) if os.path.isfile(copie_de(c)) else 'git:' + _avant_git()[c]['blob'],
                   'sha256_copie': hashlib.sha256(lire_copie(c).encode('utf-8')).hexdigest()} for c in PAGES
               if a_copie(c)}
        json.dump(reg, open(ICI + 'registre.json', 'w'), ensure_ascii=False, indent=1)
        print('pages : %d ; écrites : %d ; erreurs : %d' % (len(PAGES), ecrites, len(erreurs)))
        for e in erreurs:
            print('ERREUR', e)
        return 1 if erreurs else 0
    probs = verifier()
    for p in probs:
        print('PROBLÈME', p)
    print('%d pages, %d problème(s)' % (len(PAGES), len(probs)))
    return 1 if probs else 0


if __name__ == '__main__':
    sys.exit(main())
