"""Lots du plan (5-plan-de-construction.md, tableau 4.1) pour chaque partie proposée :
chaque section du tableau est retrouvée par son texte dans le fichier de règles, et prend la partie de sa ligne."""
import os, re, json, collections, unicodedata
ICI = os.path.dirname(os.path.abspath(__file__))
PLAN = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/5-plan-de-construction.md'
RULES = '/home/user/piliqiediteur/.claude/rules'
MANQUANTS = {  # fichiers absents du tableau 4.1 : lots nommés dans le texte du plan
    'guichet-unique-oss.md': ['L45'],
    'methodes-du-cabinet.md': ['L47', 'L55', 'L63'],
    'prorata-et-credit-de-tva.md': ['L35'],
    'regime-micro-et-reel.md': ['L105'],
}


def n(t):
    t = unicodedata.normalize('NFC', t)
    t = re.sub(r'[*`#>]', '', t)
    t = t.replace('’', "'")
    t = re.sub(r'^\s*-\s*', '', t)
    return re.sub(r'\s+', ' ', t).strip().lower()


def main():
    part_de = {}
    for l in open(os.path.join(os.path.dirname(ICI), 'regles-par-partie.tsv'), encoding='utf-8'):
        c = l.rstrip('\n').split('\t')
        if len(c) >= 3 and c[1].isdigit():
            part_de[(c[0], int(c[1]))] = c[2].replace('commun:', 'commun/', 1)
    plan = open(PLAN, encoding='utf-8').read().split('\n')
    debut = next(i for i, l in enumerate(plan) if l.startswith('### 4.1'))
    fin = next(i for i, l in enumerate(plan) if l.startswith('### 4.2'))
    fichier = None
    lots = collections.defaultdict(collections.Counter)
    trouve = manque = 0
    manques = []
    curseur = {}
    debuts = collections.defaultdict(list)
    for l in plan[debut:fin]:
        m = re.match(r'^#### `([^`]+)`', l)
        if m:
            fichier = m.group(1)
            continue
        m = re.match(r'^\| (\d+(?:\.\d+)?) \| (.+?) \| (L\d+|CT\d|—|[^|]*?) \|', l)
        if not m or not fichier:
            continue
        sec, lot = m.group(2), m.group(3).strip()
        if not re.match(r'^L\d+', lot):
            continue
        chemin = os.path.join(RULES, fichier) if not fichier.startswith(('CLAUDE', '.claude/')) else None
        if not chemin or not os.path.exists(chemin):
            continue
        lignes = open(chemin, encoding='utf-8').read().split('\n')
        cle = n(sec.replace('…', ''))
        cle = cle.rstrip(' .')
        pos = None
        dep = curseur.get(fichier, 0)
        for essai in (range(dep, len(lignes)), range(0, len(lignes))):
            for i in essai:
                if n(lignes[i]).startswith(cle[:60]):
                    pos = i
                    break
            if pos is not None:
                break
        if pos is None:
            manque += 1
            manques.append((fichier, sec))
            continue
        curseur[fichier] = pos + 1
        trouve += 1
        debuts[fichier].append((pos + 1, lot))
    for f, l in debuts.items():
        l = sorted(set(l))
        nb = max(i for (ff, i) in part_de if ff == f)
        for k, (debut, lot) in enumerate(l):
            fin = l[k + 1][0] - 1 if k + 1 < len(l) else nb
            vues = set()
            for i in range(debut, fin + 1):
                p = part_de.get((f, i))
                if p and p != 'en-tête' and p not in vues:
                    vues.add(p)
                    lots[p][lot] += 1
    for f, ls in MANQUANTS.items():
        for (ff, i), p in part_de.items():
            if ff == f and p != 'en-tête':
                for lot in ls:
                    lots[p][lot] += 0
                    lots[p][lot] = max(lots[p][lot], 1)
    json.dump({k: dict(v) for k, v in lots.items()}, open(os.path.join(ICI, 'lots.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    json.dump({'retrouvees': trouve, 'non_retrouvees': manque, 'liste': manques}, open(os.path.join(ICI, 'lots-controle.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print('sections retrouvées', trouve, 'non retrouvées', manque)
    for x in manques[:15]:
        print('  ', x)


if __name__ == '__main__':
    main()
