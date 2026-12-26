"""Écrit proposition.md (lot 2 de W30) depuis proposition.json, le plan, la copie des règles et questions-lot2.md.

Usage : python3 -I ecrire_proposition_md.py SORTIE_DU_CONTROLE
  SORTIE_DU_CONTROLE : le texte que rend controle.py sur proposition.json (cité tel quel dans le document).
Les parties rédigées (sens du lot, points à signaler, écrans, tables et tests) sont dans textes_proposition.py.
"""

import collections
import difflib
import json
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
DOSSIER = os.path.dirname(ICI)
DEPOT = '/tmp/claude-0/s/776445562285/scratchpad/regles-w30'
sys.path.insert(0, ICI)
import textes_proposition as T  # noqa: E402
import textes_tour1 as T1  # noqa: E402
import textes_tour2 as T2  # noqa: E402
import textes_tour3 as T3  # noqa: E402
import textes_tour4 as T4  # noqa: E402
import textes_tour5 as T5  # noqa: E402
import textes_tour6 as T6  # noqa: E402
import textes_tour7 as T7  # noqa: E402

PROPOSITION = os.path.join(DOSSIER, 'proposition.json')
PLAN = os.path.join(DOSSIER, 'plan-lot2.json')
QUESTIONS = os.path.join(DOSSIER, 'questions-lot2.md')
SORTIE = os.path.join(DOSSIER, 'proposition.md')
G1 = os.path.join(DOSSIER, 'proposition-G1.json')
G2 = os.path.join(DOSSIER, 'proposition-G2.json')


def lire_depot(rel):
    chemin = os.path.join(DEPOT, rel)
    if not os.path.isfile(chemin):
        return None
    texte = open(chemin, encoding='utf-8').read()
    return texte


def blocs(texte):
    return '\n'.join('> ' + l if l else '>' for l in texte.split('\n'))


def marques(texte):
    """Chaque parenthèse (équilibrée) qui porte une marque de décision."""
    sortie = []
    pile = []
    for i, c in enumerate(texte):
        if c == '(':
            pile.append(i)
        elif c == ')' and pile:
            debut = pile.pop()
            if not pile:
                contenu = texte[debut:i + 1]
                if 'décision de' in contenu or 'précisée par Claude' in contenu:
                    sortie.append(contenu)
    return sortie


def changements(avant, apres):
    a = avant.split(' ')
    b = apres.split(' ')
    sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
    ops = [list(o) for o in sm.get_opcodes()]
    # fusion des changements séparés par deux mots égaux au plus
    fusion = []
    for op in ops:
        if fusion and op[0] != 'equal' and len(fusion) >= 2 and fusion[-1][0] == 'equal' \
                and fusion[-2][0] != 'equal' and (fusion[-1][2] - fusion[-1][1]) <= 2:
            eg = fusion.pop()
            prec = fusion.pop()
            fusion.append(['replace', prec[1], op[2], prec[3], op[4]])
        else:
            fusion.append(op)
    lignes = []
    for tag, i1, i2, j1, j2 in fusion:
        if tag == 'equal':
            continue
        contexte = ' '.join(a[max(0, i1 - 6):i1])
        retire = ' '.join(a[i1:i2])
        ajoute = ' '.join(b[j1:j2])
        morceaux = []
        if retire:
            morceaux.append(f'− « {retire} »')
        if ajoute:
            morceaux.append(f'+ « {ajoute} »')
        tete = f'après « …{contexte} »' if contexte else 'au début'
        lignes.append(f'- {tete} : ' + ' ; '.join(morceaux))
    return lignes


def ordre_fichier(rel):
    if rel == 'CLAUDE.md':
        return (0, rel)
    if rel.startswith('.claude/rules/'):
        return (2, rel)
    return (1, rel)


def main():
    controle = open(sys.argv[1], encoding='utf-8').read().strip() if len(sys.argv) > 1 else ''
    entrees = json.load(open(PROPOSITION, encoding='utf-8'))
    plan = json.load(open(PLAN, encoding='utf-8'))
    g1 = json.load(open(G1, encoding='utf-8'))
    g1_cles = {(e['fichier'], str(e['ligne']), e['apres'][:40]) for e in g1}

    # point du plan de chaque entrée
    point = {}
    fins_plan = collections.defaultdict(list)
    for x in plan:
        if isinstance(x['ligne'], int):
            point[(x['fichier'], x['ligne'])] = x['id']
        elif str(x['ligne']).startswith('nouveau'):
            point[(x['fichier'], 'nouveau')] = x['id']
        else:
            fins_plan[x['fichier']].append(x['id'])
    rang_fin = collections.Counter()
    ids = []
    for e in entrees:
        if e['ligne'] == 'fin':
            liste = fins_plan[e['fichier']]
            if e['fichier'] == '.claude/rules/donnees-personnelles.md' and e['apres'].startswith('## '):
                ids.append('titre ajouté par G2 (hors plan)')
                continue
            k = rang_fin[e['fichier']]
            rang_fin[e['fichier']] += 1
            ids.append(liste[k] if k < len(liste) else 'hors plan')
        elif e['raison'].startswith('Tour 1'):
            ids.append('correction du tour 1, hors plan')
        elif e['raison'].startswith('Tour 6'):
            ids.append('correction du tour 6, hors plan')
        elif e['raison'].startswith('Tour 7'):
            ids.append('correction du tour 7, hors plan')
        else:
            ids.append(point.get((e['fichier'], e['ligne']), 'hors plan'))

    par_fichier = collections.OrderedDict()
    for e, pid in sorted(zip(entrees, ids), key=lambda t: (ordre_fichier(t[0]['fichier']),
                                                           0 if isinstance(t[0]['ligne'], int) else 1,
                                                           t[0]['ligne'] if isinstance(t[0]['ligne'], int) else 0)):
        par_fichier.setdefault(e['fichier'], []).append((e, pid))
    # garder l'ordre des « fin » de chaque fichier tel qu'il est dans proposition.json
    for rel, lst in par_fichier.items():
        fins = [(e, p) for e, p in zip(entrees, ids) if e['fichier'] == rel and e['ligne'] == 'fin']
        autres = [(e, p) for e, p in lst if e['ligne'] != 'fin']
        par_fichier[rel] = autres + fins

    # tailles
    tailles = []
    for rel, lst in par_fichier.items():
        texte = lire_depot(rel)
        if texte is None:
            final = [e for e, _ in lst if e['ligne'] == 'nouveau'][0]['apres']
            tailles.append((rel, len(lst), None, len(final)))
            continue
        fin_nl = texte.endswith('\n')
        lignes = texte.split('\n')
        if fin_nl:
            lignes = lignes[:-1]
        rempl = {e['ligne']: e['apres'] for e, _ in lst if isinstance(e['ligne'], int)}
        out = [rempl.get(i, l) for i, l in enumerate(lignes, 1)] + [e['apres'] for e, _ in lst if e['ligne'] == 'fin']
        final = '\n'.join(out) + ('\n' if fin_nl else '')
        tailles.append((rel, len(lst), len(texte), len(final)))

    n_rempl = sum(1 for e in entrees if isinstance(e['ligne'], int))
    n_fin = sum(1 for e in entrees if e['ligne'] == 'fin')
    n_nouv = sum(1 for e in entrees if e['ligne'] == 'nouveau')
    n_fichiers = len(par_fichier)
    n_g1 = len(g1)
    n_g2 = len(json.load(open(G2, encoding='utf-8')))
    n_t6 = sum(1 for e in entrees if e['raison'].startswith('Tour 6'))
    n_t7 = sum(1 for e in entrees if e['raison'].startswith('Tour 7'))
    n_t1 = len(entrees) - n_g1 - n_g2 - n_t6 - n_t7

    def nb(n):
        return f'{n:,}'.replace(',', '\u202f')

    o = []
    w = o.append
    w(T.TITRE)
    w('')
    w('## Le sens du lot')
    w('')
    w(T.SENS)
    w('')
    w('## Comment lire ce document')
    w('')
    w(f'- **{len(entrees)} entrées sur {n_fichiers} fichiers.**')
    w(f'  - {n_rempl} lignes remplacées sur place, dont deux lignes du tableau de `CLAUDE.md` (l. 38 et 48) qui restent telles quelles et reçoivent, juste après elles, la ligne d\'un fichier nouveau.')
    w(f'  - {n_fin} lignes ajoutées à la fin d\'un fichier : cinq dans `lois-a-relire-suite.md` (un titre et W30-9 à W30-12), deux dans `donnees-personnelles.md` (un titre et « Clients d\'un cabinet »), une dans `production-comptable-du-cabinet.md` (« Fin du lien et honoraires ») et une dans `nouveau-piliqi.md` (écrans en attente d\'image).')
    w(f'  - {n_nouv} fichiers nouveaux : `cabinets-suite.md` et `tables-de-la-base-suite.md`.')
    w(f'  - Parmi les lignes remplacées, {n_t1} sont des entrées ajoutées par les corrections du tour 1, hors plan (voir « Corrections du tour 1 »), {n_t6} par la correction du tour 6 (`isolation-et-lectures.md` l. 51, voir « Corrections du tour 6 ») et {n_t7} par la correction du tour 7 (`isolation-cabinets.md` l. 44, voir « Corrections du tour 7 »).')
    w('  - Aucune ligne n\'est retirée ni ajoutée au milieu d\'un fichier de `.claude/rules/` : chaque ligne « à retirer » est remplacée sur place par la règle qui la remplace.')
    w('- **Source.** Le fichier exact est `proposition.json`, dans le même dossier. Chaque « avant » y est la ligne de la copie des règles au commit `348f0bf0` (lot 1 de W30 compris), mot pour mot. Rien n\'est encore écrit dans le dépôt.')
    w('- **Contrôle.** `python3 -I outils/controle.py proposition.json`, sans option de groupe, répond :')
    w('')
    w('  ```')
    for l in controle.split('\n'):
        w('  ' + l)
    w('  ```')
    w('')
    w('  Il vérifie notamment chaque « avant », les tailles (toutes sous 40 000 caractères), qu\'il ne reste ni dossier non lié, ni « Inviter sur PILIQI », ni « Nouveau dossier », ni lettre « signée hors de PILIQI », ni « Je vends moi-même », ni « trois mois offerts », ni lien qui continue dans une société résiliée, ni foyer fiscal tenu à part ; les marques, les dates, les codes de l\'étude et les citations de l\'éditeur ; chaque renvoi ; les lignes du tableau de `CLAUDE.md` des deux fichiers nouveaux.')
    w(T.FUSION.format(n_g1=n_g1, n_g2=n_g2))
    w(T.COUVERTURE)
    w(T.ECARTS)
    w(T.CODES)
    w('')
    w('## À signaler à l\'éditeur')
    w('')
    cab = [x for x in tailles if x[0] == '.claude/rules/cabinets.md'][0]
    w(T.SIGNALER.format(cabinets_apres=nb(cab[3]), cabinets_marge=nb(40000 - cab[3])))
    w('')
    w('## Corrections du tour 1')
    w('')
    w(T1.CORRECTIONS_TOUR1)
    w('')
    w('## Corrections du tour 2')
    w('')
    w(T2.CORRECTIONS_TOUR2)
    w('')
    w('## Corrections du tour 3')
    w('')
    w(T3.CORRECTIONS_TOUR3)
    w('')
    w('## Corrections du tour 4')
    w('')
    w(T4.CORRECTIONS_TOUR4)
    w('')
    w('## Corrections du tour 5')
    w('')
    w(T5.CORRECTIONS_TOUR5)
    w('')
    w('## Corrections du tour 6')
    w('')
    w(T6.CORRECTIONS_TOUR6)
    w('')
    w('## Corrections du tour 7')
    w('')
    w(T7.CORRECTIONS_TOUR7)
    w('')
    w('## Tailles des fichiers touchés')
    w('')
    w('| Fichier | Entrées | Avant (caractères) | Après (caractères) | Marge |')
    w('|---|---|---|---|---|')
    for rel, n, av, ap in tailles:
        w(f'| `{rel}` | {n} | {"nouveau" if av is None else nb(av)} | {nb(ap)} | {nb(40000 - ap)} |')
    w('')
    w('## Les changements, fichier par fichier')
    w('')
    w('Pour chaque ligne, dans l\'ordre :')
    w('')
    w('1. **Ce qui change** : chaque passage retiré (−) et ajouté (+), avec les mots qui le précèdent.')
    w('2. **Avant** et **Après** : les deux lignes entières.')
    w('3. **Raison** : pourquoi la ligne change, avec la décision ou l\'option suivie ; « À la fusion : … » dit ce que la fusion des deux groupes y a ajouté, « Tour 1 : … » ce que la correction du tour 1 y a changé (défauts T1-1 à T1-31), « Tour 2 : … » ce que la correction du tour 2 y a changé (défauts T2-1 à T2-8), « Tour 3 : … » ce que la correction du tour 3 y a changé (défauts T3-1 à T3-7), « Tour 4 : … » ce que la correction du tour 4 y a changé (défauts T4-1 à T4-3), « Tour 5 : … » ce que la correction du tour 5 y a changé (défauts T5-1 à T5-3), « Tour 6 : … » ce que la correction du tour 6 y a changé ou ajouté (défauts T6-1 à T6-6), « Tour 7 : … » ce que la correction du tour 7 y a changé ou ajouté (défauts T7-1 à T7-4).')
    w('')
    w('Pour un fichier nouveau, son contenu entier est donné. Le point du plan (`plan-lot2.json`) est noté entre crochets.')
    w('')
    for rel, lst in par_fichier.items():
        w(f'### `{rel}`')
        w('')
        for e, pid in lst:
            qs = ', '.join(e['questions'])
            suffixe = f' — questions : {qs}' if qs else ''
            if e['ligne'] == 'nouveau':
                w(f'#### Fichier nouveau [{pid}]{suffixe}')
                w('')
                contenu = e['apres']
                m = re.match(r'^(---\n.*?\n---\n)(.*)$', contenu, re.S)
                tete, corps = (m.group(1), m.group(2)) if m else ('', contenu)
                if tete:
                    w('En-tête (clé `paths`) :')
                    w('')
                    w('```yaml')
                    w(tete.rstrip('\n'))
                    w('```')
                    w('')
                w('Contenu :')
                w('')
                w(blocs(corps.rstrip('\n')))
                w('')
            elif e['ligne'] == 'fin':
                w(f'#### Ligne ajoutée à la fin du fichier [{pid}]{suffixe}')
                w('')
                w('**Après**')
                w('')
                w(blocs(e['apres']))
                w('')
            else:
                w(f'#### Ligne {e["ligne"]} [{pid}]{suffixe}')
                w('')
                w('**Ce qui change**')
                w('')
                if '\n' in e['apres'] and e['apres'].startswith(e['avant'] + '\n'):
                    w('- la ligne reste telle quelle ; + la ligne du tableau ajoutée juste après elle (voir « Après »).')
                else:
                    for l in changements(e['avant'], e['apres']):
                        w(l)
                w('')
                w('**Avant**')
                w('')
                w(blocs(e['avant']))
                w('')
                w('**Après**')
                w('')
                w(blocs(e['apres']))
                w('')
            w(f'**Raison** : {e["raison"]}')
            w('')

    # Les marques
    w('## Les marques')
    w('')
    w(T.MARQUES_INTRO)
    w('')
    w('| Fichier, ligne (ou section d\'un fichier nouveau) | Marque ajoutée ou changée |')
    w('|---|---|')
    for rel, lst in par_fichier.items():
        court = rel.split('/')[-1]
        for e, pid in lst:
            if e['ligne'] == 'nouveau':
                section = ''
                for l in e['apres'].split('\n'):
                    if l.startswith('## '):
                        section = l[3:]
                    for mq in marques(l):
                        debut = ' '.join(l.lstrip('- ').split(' ')[:7])
                        w(f'| `{court}`, « {section} » : « {debut}… » | {mq} |')
                continue
            ajoutees = collections.Counter(marques(e['apres'])) - collections.Counter(marques(e['avant']))
            ou = 'fin' if e['ligne'] == 'fin' else e['ligne']
            for mq in ajoutees.elements():
                w(f'| `{court}` : {ou} | {mq} |')
    w('')

    # Les questions
    w('## Les questions')
    w('')
    texte_q = open(QUESTIONS, encoding='utf-8').read()
    corps_q = texte_q.split('\n', 1)[1].lstrip('\n')
    w(T.QUESTIONS_INTRO)
    w('')
    citees = collections.defaultdict(list)
    for e in entrees:
        codes = set(e['questions']) | set(re.findall(r'QW30-\d+', e['apres']))
        for c in sorted(codes):
            citees[c].append(f"`{e['fichier'].split('/')[-1]}` {'fin' if e['ligne'] == 'fin' else ('(nouveau)' if e['ligne'] == 'nouveau' else 'l. ' + str(e['ligne']))}")
    w('| Question | Entrées qui l\'appliquent ou la citent |')
    w('|---|---|')
    for c in sorted(citees, key=lambda s: (s[0] != 'Q', int(re.sub(r'\D', '', s) or 0))):
        w(f'| {c} | {", ".join(sorted(set(citees[c])))} |')
    w('')
    w(corps_q.rstrip('\n'))
    w('')

    # Écrans, tables et tests
    w('## Écrans, tables et tests que ces règles demanderont')
    w('')
    w(T.ECRANS_TABLES_TESTS)
    w('')
    open(SORTIE, 'w', encoding='utf-8').write('\n'.join(o))
    print(f'{SORTIE} : {len(o)} lignes')


if __name__ == '__main__':
    main()
