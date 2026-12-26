"""Essai de la porte des lots K sur une copie hors de la maquette (etude-caisses/essai-k/depot), sans capture d'écran.

  python3 -I essai_k.py preparer   clone partagé de scratchpad/maquette (git clone --shared --no-checkout), extraction partielle
                                   des pages de l'essai au commit 7464d804 ; rien n'est écrit dans scratchpad/maquette
  python3 -I essai_k.py positif    deux pages de K1 (E26.5-liste-registre-telephone et E26.5-liste-factures-telephone, pages à
                                   part de images-module-1d) et un écran nouveau de K3 (N10.7-tresorerie-semaines-a-venir-sans-releve)
                                   changés comme le plan le dit, lignes de bande du champ « bande » de plan.json, LISEZMOI des
                                   lots, rapport de capture d'essai, images
  python3 -I essai_k.py mesurer    lance c-compteurs, c-totaux et c-bande-ecran (contrôles d'une seule page, copies de controles/
                                   dans essai-k/controles/, dépôt de l'essai à la place de la maquette) sur les pages de l'essai, et
                                   écrit essai-k/resultats-essai/ : résultats de la porte de la passe C, ces trois contrôles remplacés
                                   par leur mesure sur l'essai
  python3 -I essai_k.py negatif    fautes voulues sur l'état « positif » (voir FAUTES), pour l'essai inverse

Les images de l'essai ne sont pas des captures (aucune capture d'écran ici) : ce sont les images de la page du registre au commit
de base, recopiées sous le nom de chaque page puis rajeunies (touch). Le rapport de capture de l'essai n'a aucune alerte. La porte
se lance ensuite avec --depot, --resultats (résultats de la porte de la passe C : les contrôles ne se relancent pas sur la copie),
--pages, --rapport et --sortie.
"""
import html as H
import json
import os
import re
import shutil
import subprocess
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'
ICI = R + 'etude-caisses/essai-k/'
DEPOT = ICI + 'depot'
PREF = 'maquette-et-cahier/en-cours/'
EC = DEPOT + '/' + PREF
BASE = '7464d804'
PLAN = json.load(open(R + 'etude-caisses/plan.json', encoding='utf-8'))
PAGES = {x['page']: x for xs in PLAN['lots'].values() for x in xs}
REG = 'images-module-1d/images-module-26-E26.5-liste-registre-telephone.html'
FAC = 'images-module-1d/images-module-26-E26.5-liste-factures-telephone.html'
N107 = 'images-module-10/N10.7-tresorerie-semaines-a-venir-sans-releve.html'
# deux pages de K1 qui portent des erreurs de la porte de la passe C : totaux (tuile active) et compteurs (pied)
CLO = 'images-module-1d/images-module-26-E26.5-liste-clotures-telephone.html'
RLV = 'images-module-1d/images-module-06-E6.6-releves-lecture-seule.html'
K1 = [REG, FAC, CLO, RLV]
DEPART = 'images-module-1d/images-module-10-E10.4-tresorerie.html'
QUATRE = ['clair-1280', 'sombre-1280', 'clair-390', 'sombre-390']
MOTIFS = [
    '/' + PREF + 'images-module-1d/images-module-26-E26.5-liste-registre-telephone*',
    '/' + PREF + 'images-module-26/E26.5-liste-registre-telephone*',
    '/' + PREF + 'images-module-1d/images-module-26-E26.5-liste-factures-telephone*',
    '/' + PREF + 'images-module-26/E26.5-liste-factures-telephone*',
    '/' + PREF + DEPART,
    '/' + PREF + 'images-module-1d/images-module-26-E26.5-liste-clotures-telephone*',
    '/' + PREF + 'images-module-26/E26.5-liste-clotures-telephone*',
    '/' + PREF + 'images-module-1d/images-module-06-E6.6-releves-lecture-seule*',
    '/' + PREF + 'images-module-06/E6.6-releves-lecture-seule*',
]
ENV = dict(os.environ, GIT_OPTIONAL_LOCKS='0')


def git(*a, cwd=None):
    r = subprocess.run(['git'] + list(a), capture_output=True, text=True, cwd=cwd, env=ENV)
    if r.returncode != 0:
        raise SystemExit('git %s : %s' % (' '.join(a[:3]), (r.stderr or r.stdout)[-400:]))
    return r.stdout


def lire(rel):
    return open(EC + rel, encoding='utf-8').read()


def ecrire(rel, t):
    os.makedirs(os.path.dirname(EC + rel), exist_ok=True)
    with open(EC + rel, 'w', encoding='utf-8') as f:
        f.write(t)


def un(t, a, b, debut=0):
    """Remplace a par b une seule fois, hors de la bande (après </aside> quand debut le dit) ; a doit s'y trouver."""
    i = t.find(a, debut)
    if i < 0:
        raise SystemExit('introuvable : ' + a[:120])
    return t[:i] + b + t[i + len(a):]


def apres_bande(t):
    return t.find('</aside>')


def ligne_de_bande(ch):
    etiquette, reste = ch['bande'].split(' · ', 1)
    return '<li><b>%s</b> · %s</li>' % (H.escape(etiquette, quote=False), H.escape(reste, quote=False))


def ajouter_lignes(t, lignes):
    """Ajoute les lignes à la fin de la liste de la bande (<ul class="annotation__liste"> de <aside class="annotation">)."""
    a = re.search(r'<aside\b[^>]*\bclass="annotation[^"]*"[^>]*>.*?</aside>', t, re.S)
    u = t.rfind('</ul>', a.start(), a.end())
    return t[:u] + ''.join(lignes) + t[u:]


def preparer():
    if os.path.exists(DEPOT):
        shutil.rmtree(DEPOT)
    git('clone', '--quiet', '--shared', '--no-checkout', R + 'maquette', DEPOT)
    git('-C', DEPOT, 'config', 'core.sparseCheckout', 'true')
    git('-C', DEPOT, 'config', 'core.sparseCheckoutCone', 'false')
    with open(DEPOT + '/.git/info/sparse-checkout', 'w', encoding='utf-8') as f:
        f.write('\n'.join(MOTIFS) + '\n')
    git('-C', DEPOT, 'checkout', '--quiet', '--detach', BASE)
    n = git('-C', DEPOT, 'ls-files', '-t', '--', PREF).splitlines()
    print('dépôt d’essai prêt : %s ; %d fichiers extraits (hors de la maquette)' % (DEPOT, sum(1 for l in n if l.startswith('H '))))


def images(rel):
    """Images de l'essai (pas des captures) : celles de la page du registre au commit de base, sous le nom de la page."""
    for v in QUATRE:
        src = EC + REG[:-5] + '-' + v + '.webp'
        dst = EC + rel[:-5] + '-' + v + '.webp'
        if os.path.abspath(src) != os.path.abspath(dst):
            shutil.copyfile(src, dst)
        os.utime(dst)


def registre():
    x = PAGES[REG]
    t = lire(REG)
    e = apres_bande(t)
    # 1. champ « Du » du filtre
    t = un(t, '<input data-c="regf" data-k="du" type="date" value=""/>', '<input data-c="regf" data-k="du" type="date" value="2027-12-03"/>', e)
    # 2. lignes d'avant le 03/12/2027 retirées
    e = apres_bande(t)
    arts = [m for m in re.finditer(r'<article class="p26-c">.*?</article>', t[e:], re.S)]
    for m in reversed(arts):
        if '<dd>02/12/2027' in m.group(0):
            t = t[:e + m.start()] + t[e + m.end():]
    # 3. suites renumérotées : la séquence de chaque ligne, lue dans les paires du plan
    for a, b in re.findall(r'«\s*([^«»]+?)\s*»\s*→\s*«\s*([^«»]+?)\s*»', x['changements'][2]['texte']):
        h = re.search(r'Horodatage (\d\d/\d\d/\d{4} à \d\d:\d\d:\d\d)', a).group(1)
        s_a = re.search(r'Séquence (.+?) Type', a).group(1)
        s_b = re.search(r'Séquence (.+?) Type', b).group(1)
        e = apres_bande(t)
        m = next(m for m in re.finditer(r'<article class="p26-c">.*?</article>', t[e:], re.S) if '<dd>%s</dd>' % h in m.group(0))
        art = m.group(0).replace('<dt>Séquence</dt><dd>%s</dd>' % s_a, '<dt>Séquence</dt><dd>%s</dd>' % s_b, 1)
        t = t[:e + m.start()] + art + t[e + m.end():]
    # 4. pied ; 5. phrase des 100 plus récents retirée
    e = apres_bande(t)
    t = un(t, '<span>Affichage de 1 à 100 sur 100 résultats</span>', '<span>Affichage de 1 à 5 sur 5 résultats</span>', e)
    t = un(t, '<p class="pg-gris pg-mt">Les 100 plus récents sur 1792 : affinez par la chaîne, la période ou le code.</p>', '', e)
    t = ajouter_lignes(t, [ligne_de_bande(ch) for ch in x['changements']])
    ecrire(REG, t)


def factures():
    x = PAGES[FAC]
    t = lire(FAC)
    e = apres_bande(t)
    i = t.find('<select class="cx-sel" data-c="lxs" data-k="per">', e)
    j = t.find('</select>', i)
    sel = t[i:j].replace('<option selected="" value="">Toutes les dates</option>', '<option value="">Toutes les dates</option>', 1)
    sel = sel.replace('<option value="mois">Ce mois-ci</option>', '<option selected="" value="mois">Ce mois-ci</option>', 1)
    t = t[:i] + sel + t[j:]
    t = un(t, 'Ventes</span><span class="v">872</span><span class="s">12 factures · 860 tickets</span>',
           'Ventes</span><span class="v">8</span><span class="s">2 factures · 6 tickets</span>', e)
    t = un(t, 'À encaisser</span><span class="v">7\u202f727,32 €</span><span class="s">7 factures ouvertes</span>',
           'À encaisser</span><span class="v">0,00 €</span><span class="s">Aucune facture ouverte</span>', e)
    t = un(t, 'En retard</span><span class="v">1\u202f353,20 €</span><span class="s">1 facture échue</span>',
           'En retard</span><span class="v">0,00 €</span><span class="s">Aucune facture échue</span>', e)
    t = un(t, 'type="button">Tout<span class="n">872</span>', 'type="button">Tout<span class="n">8</span>', e)
    t = un(t, 'type="button">Factures<span class="n">12</span>', 'type="button">Factures<span class="n">2</span>', e)
    t = un(t, 'type="button">Tickets<span class="n">860</span>', 'type="button">Tickets<span class="n">6</span>', e)
    t = un(t, '<span>Affichage de 1 à 25 sur 872 résultats</span>', '<span>Affichage de 1 à 8 sur 8 résultats</span>', e)
    t = un(t, 'Total TTC : <b>107\u202f017,91 €</b>', 'Total TTC : <b>945,90 €</b>', e)
    i = t.find('<nav aria-label="Pages" class="cx-pg">', e)
    j = t.find('</nav>', i) + len('</nav>')
    t = t[:i] + ('<nav aria-label="Pages" class="cx-pg"><button aria-current="page" class="on" data-a="lxpage" data-p="1" type="button">1</button>'
                 '<button class="" data-a="lxpage" data-p="2" disabled="" type="button">Suivant</button></nav>') + t[j:]
    t = ajouter_lignes(t, [ligne_de_bande(ch) for ch in x['changements']])
    ecrire(FAC, t)


def clotures():
    x = PAGES[CLO]
    t = lire(CLO)
    e = apres_bande(t)
    i = t.find('<select class="cx-sel" data-c="lxs" data-k="per">', e)
    j = t.find('</select>', i)
    sel = t[i:j].replace('<option selected="" value="">Toutes les dates</option>', '<option value="">Toutes les dates</option>', 1)
    sel = sel.replace('<option value="7j">7 derniers jours</option>', '<option selected="" value="7j">7 derniers jours</option>', 1)
    t = t[:i] + sel + t[j:]
    e = apres_bande(t)
    for m in reversed(list(re.finditer(r'<article\b.*?</article>', t[e:], re.S))):
        if any(z in m.group(0) for z in ('Z-MTR-2027-000252', 'Z-MTR-2027-000251', 'Z-MTR-2027-000250')):
            t = t[:e + m.start()] + t[e + m.end():]
    e = apres_bande(t)
    t = un(t, 'Clôtures</span><span class="v">258</span>', 'Clôtures</span><span class="v">6</span>', e)
    t = un(t, 'Clôtures automatiques</span><span class="v">11</span>', 'Clôtures automatiques</span><span class="v">3</span>', e)
    t = un(t, '<span>Affichage de 1 à 25 sur 54 résultats</span>', '<span>Affichage de 1 à 6 sur 6 résultats</span>', e)
    t = un(t, 'Total TTC : <b>105\u202f993,81 €</b>', 'Total TTC : <b>11\u202f446,65 €</b>', e)
    i = t.find('<nav aria-label="Pages" class="cx-pg">', e)
    j = t.find('</nav>', i) + len('</nav>')
    t = t[:i] + ('<nav aria-label="Pages" class="cx-pg"><button aria-current="page" class="on" data-a="lxpage" data-p="1" type="button">1</button>'
                 '<button class="" data-a="lxpage" data-p="2" disabled="" type="button">Suivant</button></nav>') + t[j:]
    t = ajouter_lignes(t, [ligne_de_bande(ch) for ch in x['changements']])
    ecrire(CLO, t)


def releves():
    x = PAGES[RLV]
    t = lire(RLV)
    t = un(t, '<span>Affichage de 1 à 14 sur 14 résultats</span>', '<span>Affichage de 1 à 4 sur 4 résultats</span>', apres_bande(t))
    t = ajouter_lignes(t, [ligne_de_bande(ch) for ch in x['changements']])
    ecrire(RLV, t)


def nouveau():
    x = PAGES[N107]
    t = git('-C', DEPOT, 'show', BASE + ':' + PREF + DEPART)   # page de départ au commit de base (changements de K2 à l'écran seulement)
    m = re.search(r'<aside\b[^>]*\bclass="annotation[^"]*"[^>]*>.*?</aside>', t, re.S)
    a = m.group(0)
    u1 = a.find('<ul class="annotation__liste">') + len('<ul class="annotation__liste">')
    u2 = a.rfind('</ul>')
    premiere = re.search(r'« (Nouvel écran · .*?) », puis', x['facon_texte']).group(1)
    tete, reste = premiere.split(' · ', 1)
    lignes = ['<li><b class="marque marque--nouveau">%s</b> · %s</li>' % (tete, H.escape(reste, quote=False))]
    lignes += [ligne_de_bande(ch) for ch in x['changements']]
    t = t[:m.start()] + a[:u1] + ''.join(lignes) + a[u2:] + t[m.end():]
    t = re.sub(r'<title>.*?</title>', '<title>N10.7 · Trésorerie, semaines à venir, sans relevé — PILIQI</title>', t, count=1, flags=re.S)
    e = apres_bande(t)
    i = t.find('</header>', t.find('<main class="main" id="main">', e)) + len('</header>')
    fin = t.find('</main>', i)
    note = t.rfind('<div', i, fin)
    corps = ('<nav aria-label="Trésorerie" class="seg"><button aria-pressed="false" type="button">Aujourd’hui</button>'
             '<button aria-pressed="true" class="on" type="button">Semaines à venir</button></nav>'
             '<section class="card"><div class="ch"><h3>Semaines à venir</h3></div>'
             '<p>Importez un relevé pour voir les semaines à venir.</p>'
             '<p><button class="btn" type="button">Importer un relevé</button></p></section>')
    t = t[:i] + corps + t[note:]
    ecrire(N107, t)


def lisezmoi(lot, pages):
    lz = ['# Échantillon %s (essai hors de la maquette)' % lot, '',
          'Essai de la porte des lots K : pages changées comme le plan le dit, images recopiées (pas des captures).', '',
          '| Dossier | Page | Compte | Façon | Ce qui change | Règles |', '|---|---|---|---|---|---|']
    for p in pages:
        x = PAGES[p]
        d, b = p[:-5].split('/', 1)
        lz.append('| %s | %s | %s | %s | %d changements | %s |' % (d, b, x['compte'], x['facon'], len(x['changements']),
                                                                 ' ; '.join(sorted({c['bande'].rsplit('(', 1)[-1].rstrip(')') for c in x['changements']}))[:200]))
    ecrire('images-module-1d/LISEZMOI-ECH-%s.md' % lot, '\n'.join(lz) + '\n')


def positif():
    registre()
    factures()
    clotures()
    releves()
    nouveau()
    for p in K1 + [N107]:
        images(p)
    lisezmoi('K1', K1)
    lisezmoi('K3', [N107])
    with open(ICI + 'rapport-essai.json', 'w', encoding='utf-8') as f:
        json.dump({p.split('/')[-1][:-5]: [] for p in K1 + [N107]}, f, ensure_ascii=False, indent=1)
    print('essai positif écrit dans', EC)


MESURES = ['compteurs', 'totaux', 'bande-ecran']


def mesurer():
    """Contrôles d'une seule page, lancés sur les pages de K1 de l'essai (copies de controles/, dépôt de l'essai)."""
    cc = ICI + 'controles/'
    os.makedirs(cc, exist_ok=True)
    for f in ['commun.py', 'outils_v.py', 'exceptions.json', 'registre.json'] + ['c-%s.py' % s for s in MESURES]:
        shutil.copyfile(R + 'controles/' + f, cc + f)
    c = open(cc + 'commun.py', encoding='utf-8').read()
    if c.count("DEPOT = R + 'maquette'\n") != 1:
        raise SystemExit('commun.py : ligne DEPOT introuvable')
    with open(cc + 'commun.py', 'w', encoding='utf-8') as f:
        f.write(c.replace("DEPOT = R + 'maquette'\n", "DEPOT = %r  # essai : dépôt de l'essai, hors de la maquette\n" % DEPOT))
    ps = json.load(open(R + 'controles/pages-suivies.json', encoding='utf-8'))
    ps['suivies'] = [x for x in ps['suivies'] if x['page'] in K1]
    if len(ps['suivies']) != len(K1):
        raise SystemExit('pages de l’essai absentes des pages suivies de controles/')
    ps['nombre_suivies'] = len(ps['suivies'])
    with open(cc + 'pages-suivies.json', 'w', encoding='utf-8') as f:
        json.dump(ps, f, ensure_ascii=False)
    res = ICI + 'resultats-essai/'
    if os.path.exists(res):
        shutil.rmtree(res)
    shutil.copytree(R + 'controles/resultats/porte-C', res)
    for s in MESURES:
        r = subprocess.run([sys.executable, '-I', '-B', cc + 'c-%s.py' % s, '--sortie', res + s + '.json'], cwd=cc, capture_output=True, text=True)
        if r.returncode != 0:
            raise SystemExit('c-%s : %s' % (s, (r.stderr or r.stdout)[-400:]))
        j = json.load(open(res + s + '.json', encoding='utf-8'))
        print('c-%s sur les %d pages de K1 de l’essai : %d erreur(s)%s' % (s, len(K1), j['nombre'], ''.join(
            '\n    %s · %s · %s' % (e['page'], e.get('genre'), str(e.get('ecran'))[:120]) for e in j['erreurs'])))


FAUTES = [
    'registre : pied remis à « Affichage de 1 à 100 sur 100 résultats » (changement oublié)',
    'registre : champ « Du » vidé',
    'factures : « 7 derniers jours » choisi au lieu de « Ce mois-ci »',
    'factures : première ligne de bande d’avant changée (un mot)',
    'page d’origine images-module-26/E26.5-liste-registre-telephone.html changée (hors plan)',
    'page hors plan ajoutée : images-module-26/E26.5-essai-hors-plan.html',
    'écran nouveau d’un plan AB ajouté (avertissement seulement)',
    'N10.7 : première ligne « Nouvel écran » retirée de la bande',
    'LISEZMOI-ECH-K1.md : ligne de la page des factures retirée',
]


def negatif():
    t = lire(REG)
    e = apres_bande(t)
    t = un(t, '<span>Affichage de 1 à 5 sur 5 résultats</span>', '<span>Affichage de 1 à 100 sur 100 résultats</span>', e)
    t = un(t, 'data-k="du" type="date" value="2027-12-03"', 'data-k="du" type="date" value=""', e)
    ecrire(REG, t)
    t = lire(FAC)
    e = apres_bande(t)
    i = t.find('<select class="cx-sel" data-c="lxs" data-k="per">', e)
    j = t.find('</select>', i)
    sel = t[i:j].replace('<option selected="" value="mois">Ce mois-ci</option>', '<option value="mois">Ce mois-ci</option>', 1)
    sel = sel.replace('<option value="7j">7 derniers jours</option>', '<option selected="" value="7j">7 derniers jours</option>', 1)
    t = t[:i] + sel + t[j:]
    a = re.search(r'<ul class="annotation__liste"><li>(.*?)</li>', t, re.S)
    mot = re.search(r'\b(\w{5,})\b', re.sub(r'<[^>]+>', ' ', a.group(1))).group(1)
    t = t[:a.start(1)] + a.group(1).replace(mot, mot.upper(), 1) + t[a.end(1):]
    ecrire(FAC, t)
    o = 'images-module-26/E26.5-liste-registre-telephone.html'
    t = lire(o)
    ecrire(o, un(t, '<span>Du</span>', '<span>Du </span>', apres_bande(t)))
    ecrire('images-module-26/E26.5-essai-hors-plan.html', '<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>essai</title></head><body><p>essai</p></body></html>\n')
    ab = json.load(open(R + 'etude-abonnements/plan.json', encoding='utf-8'))
    pab = next(n['page'] for n in ab['nouveaux_ecrans'] if subprocess.run(['git', '-C', DEPOT, 'cat-file', '-e', BASE + ':' + PREF + n['page']],
                                                                            capture_output=True, env=ENV).returncode != 0)
    ecrire(pab, '<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>essai AB</title></head><body><p>essai</p></body></html>\n')
    t = lire(N107)
    t = re.sub(r'<li><b class="marque marque--nouveau">Nouvel écran</b> · .*?</li>', '', t, count=1, flags=re.S)
    ecrire(N107, t)
    lz = lire('images-module-1d/LISEZMOI-ECH-K1.md')
    ecrire('images-module-1d/LISEZMOI-ECH-K1.md', '\n'.join(l for l in lz.splitlines() if 'E26.5-liste-factures-telephone' not in l) + '\n')
    print('fautes voulues :\n  ' + '\n  '.join(FAUTES) + '\n  (écran nouveau AB : %s)' % pab)


if __name__ == '__main__':
    etape = sys.argv[1] if len(sys.argv) > 1 else ''
    {'preparer': preparer, 'positif': positif, 'mesurer': mesurer, 'negatif': negatif}.get(etape, lambda: sys.exit(__doc__))()
