# Partage de caisse-et-clotures.md et de developpement.md (19/12/2026), à la méthode de tva-sur-la-marge.md :
# un bloc de lignes contiguës part, tel quel, dans un fichier nouveau ; une ligne de renvoi prend sa place ;
# les anciennes lignes « inchangée » qui partent deviennent « déplacée » (S partage), les autres gardent leur état et gagnent « partage » ;
# chaque entrée de journal qui vise une ligne du fichier partagé est renumérotée ; le fichier nouveau a son journal (en-tête « partage »).
# usage : python3 -I partager.py <avant> <après> [--ecrire]   (dossiers relatifs à reponses-19-12/travail/)
import json, os, sys

R = '/tmp/claude-0/s/776445562285/scratchpad/consolidation/'
TRAV = R + 'reponses-19-12/travail/'
avant, apres = sys.argv[1], sys.argv[2]
ecrire = '--ecrire' in sys.argv
AV_N, AV_J = TRAV + avant + '/nouveau/', TRAV + avant + '/journal/'
AP_N, AP_J = TRAV + apres + '/nouveau/', TRAV + apres + '/journal/'
NOUV, JOUR = R + 'nouveau/', R + 'journal/'
lire = lambda p: open(p, encoding='utf-8').read()

INTRO = ("Suite de « {theme} » (`{source}`), partagée le 19/12/2026 pour rester sous 40 000 caractères : les références à ce thème "
         "valent pour les deux fichiers, et ses règles sont de celles-là. {decisions}")

PARTAGES = [
    {
        'source': 'caisse-et-clotures.md', 'cible': 'conservation-et-effacements.md',
        'debut': 111, 'fin': 148,
        'premiere': "  - Conservation et effacements :",
        'derniere': "      - après la livraison de l'export complet d'une société ou d'un cabinet qui part, ses données",
        'renvoi': ["  - Conservation et effacements : voir « Conservation et effacements » (`conservation-et-effacements.md`)."],
        'paths': ['  - "app/Domain/CaisseSecurisee/**"', '  - "tests/Feature/CaisseSecurisee/**"',
                  '  - "**/*{Caisse,Cloture,TicketZ,Registre,Journal,Signature,Chain,Archive,Exercice,Integrite}*"',
                  '  - "**/*{Caisse,Cloture,TicketZ,Registre,Journal,Signature,Chain,Archive,Exercice,Integrite}*/**"'],
        'titre': '# Conservation et effacements', 'theme': 'Caisse et clôtures',
        'decisions': "Décisions de l'éditeur : elles s'appliquent à tout le code ; une nouvelle décision de ce thème s'ajoute ici, courte et "
                     "claire, sans la discussion qui l'a amenée.",
        'apres_intro': ['## Décisions de l\'éditeur', '', '- Caisse et clôtures, suite :'],
    },
    {
        'source': 'developpement.md', 'cible': 'vitesse-et-tables-de-totaux.md',
        'debut': 36, 'fin': 118,
        'premiere': "- Chaque geste de PILIQI est très rapide : aucun écran ne lit plus que ce qu'il montre.",
        'derniere': "  - Espace de l'éditeur (décision de Claude du 13/12/2026 ; voir « Administration de l'éditeur ») : aucune table de totaux",
        'renvoi': ["- Vitesse, tables de totaux et index : voir « Vitesse et tables de totaux » (`vitesse-et-tables-de-totaux.md`)."],
        'paths': ['  - "app/**"', '  - "database/**"', '  - "resources/**"', '  - "tests/**"'],
        'titre': '# Vitesse et tables de totaux', 'theme': 'Développement',
        'decisions': "Décisions de l'éditeur sur l'écriture du code : elles s'appliquent à tout le code ; une nouvelle décision de ce thème "
                     "s'ajoute ici, courte et claire, sans la discussion qui l'a amenée.",
        'apres_intro': ["## Vitesse (décision de l'éditeur du 09/12/2026)", ''],
    },
]

textes = {}
journaux = {}
for jf in sorted(os.listdir(AV_J)):
    t = lire(AV_J + jf)
    journaux[jf] = {'j': json.loads(t), 'nl': t.endswith('\n')}
touches = set()
rapport = []

for P in PARTAGES:
    F, G = P['source'], P['cible']
    if os.path.exists(AV_N + G) or os.path.exists(NOUV + G) or (G + '.json') in journaux:
        print('ARRÊT : le fichier nouveau existe déjà', G); sys.exit(1)
    t = lire(AV_N + F)
    if not t.endswith('\n'):
        print('ARRÊT : fin de ligne', F); sys.exit(1)
    L = t[:-1].split('\n')
    a, b = P['debut'], P['fin']
    if L[a - 1] != P['premiere'] or not L[b - 1].startswith(P['derniere']):
        print('ARRÊT : bornes inattendues', F, L[a - 1][:80], '|', L[b - 1][:80]); sys.exit(1)
    bloc = L[a - 1:b]
    tete = ['---', 'paths:'] + P['paths'] + ['---', P['titre'], '',
                                             INTRO.format(theme=P['theme'], source=F, decisions=P['decisions']), ''] + P['apres_intro']
    nouveauF = L[:a - 1] + P['renvoi'] + L[b:]
    nouveauG = tete + bloc
    textes[F] = '\n'.join(nouveauF) + '\n'
    textes[G] = '\n'.join(nouveauG) + '\n'
    dec = (b - a + 1) - len(P['renvoi'])

    def cible(i):
        if i < a:
            return f'{F}:{i}'
        if i > b:
            return f'{F}:{i - dec}'
        return f'{G}:{len(tete) + i - a + 1}'

    # contrôle : chaque ligne garde son texte à sa nouvelle place
    for i, l in enumerate(L, 1):
        c = cible(i)
        f2, n2 = c.rsplit(':', 1)
        lignes2 = nouveauF if f2 == F else nouveauG
        assert lignes2[int(n2) - 1] == l, (F, i)

    n_dep = n_re = n_aj = 0
    for jf, d in journaux.items():
        for k in ('anciennes', 'nouvelles_sans_ancienne'):
            for e in d['j'].get(k, []):
                n = e.get('nouvelle')
                if not n or not n.startswith(F + ':'):
                    continue
                i = int(n.rsplit(':', 1)[1])
                c = cible(i)
                if c == n:
                    continue
                e['nouvelle'] = c
                touches.add(jf)
                if c.startswith(G + ':'):
                    if k == 'anciennes' and e['etat'] == 'inchangée':
                        e['etat'] = 'déplacée'
                        e['S'] = ['partage']
                        n_dep += 1
                    else:
                        S = e.setdefault('S', []) or []
                        if 'partage' not in S:
                            S.append('partage')
                        e['S'] = S
                        n_re += 1
                else:
                    n_aj += 1
    # la ligne de renvoi, au journal du fichier partagé
    jfF = F + '.json'
    for k in range(len(P['renvoi'])):
        journaux[jfF]['j'].setdefault('nouvelles_sans_ancienne', []).append(
            {'nouvelle': f'{F}:{a + k}', 'S': ['partage'], 'origine': f'renvoi vers {G}, né du partage'})
    touches.add(jfF)
    # le journal du fichier nouveau : son en-tête
    jG = {'fichier': G, 'anciennes': [], 'nouvelles_sans_ancienne': [],
          'note': f'Fichier né du partage de {F} (19/12/2026) ; ses lignes venues de {F} sont dites « déplacée » (ou gardent leur état, '
                  f'avec « partage ») dans les journaux qui les réclament.',
          f'lignes_venues_de_{F[:-3].replace("-", "_")}': len(bloc)}
    for k, l in enumerate(tete, 1):
        orig = 'front matter repris de ' + F if 1 <= k <= len(P['paths']) + 3 else 'en-tête du fichier né du partage'
        jG['nouvelles_sans_ancienne'].append({'nouvelle': f'{G}:{k}', 'S': ['partage'], 'origine': orig})
    journaux[G + '.json'] = {'j': jG, 'nl': True}
    touches.add(G + '.json')
    rapport.append(f'{F} : {len(L)} -> {len(nouveauF)} lignes, {len(t)} -> {len(textes[F])} caractères ; {G} : {len(nouveauG)} lignes, '
                   f'{len(textes[G])} caractères ; {n_dep} déplacées, {n_re} autres entrées venues, {n_aj} renumérotées sur place')

print('\n'.join(rapport))
for f, t in textes.items():
    if len(t) >= 37000:
        print('ARRÊT : moins de 3 000 caractères de marge', f, len(t)); sys.exit(1)
if not ecrire:
    print('contrôle seulement : rien écrit'); sys.exit(0)

for f in textes:
    if os.path.exists(NOUV + f) and lire(NOUV + f) != lire(AV_N + f) if os.path.exists(AV_N + f) else False:
        print('ARRÊT : changé depuis la sauvegarde', f); sys.exit(1)
for jf in touches:
    if os.path.exists(AV_J + jf) and lire(JOUR + jf) != lire(AV_J + jf):
        print('ARRÊT : journal changé depuis la sauvegarde', jf); sys.exit(1)
os.makedirs(AP_N, exist_ok=True); os.makedirs(AP_J, exist_ok=True)
for f, t in textes.items():
    for p in (NOUV + f, AP_N + f):
        open(p, 'w', encoding='utf-8').write(t)
for jf in touches:
    d = journaux[jf]
    t = json.dumps(d['j'], ensure_ascii=False, indent=1) + ('\n' if d['nl'] else '')
    json.loads(t)
    for p in (JOUR + jf, AP_J + jf):
        open(p, 'w', encoding='utf-8').write(t)
print('écrit :', len(textes), 'fichiers,', len(touches), 'journaux')
