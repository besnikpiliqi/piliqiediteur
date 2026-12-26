#!/usr/bin/env python3
"""Contrôle du plan dans .claude/rules/<espace>/<partie>.md et sa suite .ecrans.md : python3 -I outils/partie_controle.py [partie…]
Rien à dire ; chaque bouton relevé dit ou rangé dans « Sans effet » ; chaque table citée existe ; chaque table de la partie écrite
par un bouton ou une tâche ; chaque règle citée existe ; chaque partie citée existe ; aucune phrase d'historique."""
import csv, glob, importlib.util, json, os, re, sys
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); R = '/home/user/piliqiediteur/.claude/rules/'
sp = importlib.util.spec_from_file_location('b', P + '/outils/partie_brouillon.py'); argv, sys.argv = sys.argv, ['b']; B = importlib.util.module_from_spec(sp); sp.loader.exec_module(B); sys.argv = argv
canon = {t['table']: t['partie'] for t in B.canon}; IDS = {i for f in glob.glob(R + '*/*.md') for i in re.findall(r'\[([A-Z]{3}\d+)\]', open(f, encoding='utf-8').read())}; CODES = {i[:3] for i in IDS}
COMPTE = {'pieces_fournisseur', 'pieces_de_charge', 'pieces_jointes_fournisseurs', 'pieces_deposees', 'documents_remis'}
CABINET = {'pieces_dossier', 'lettres_mission', 'vigilances_lcbft', 'honoraires_a_facturer', 'feuilles_travail', 'pieces_foyer', 'fichiers_en_controle_societe', 'pieces_deposees'}
HIST = re.compile(r"(n'est plus|ne .{1,30} plus jamais|remplac[ée]e? par|retiré du plan|ancien nom|avant :|désormais|décision du \d)", re.I)


def controle(pid):
    s = open(f'{R}{pid}.md', encoding='utf-8').read(); d = []; corps = s.split('\n---\n', 1)[1].split('\n## Règles\n')[0]; e = f'{R}{pid}.ecrans.md'; corps += '\n' + open(e, encoding='utf-8').read().split('\n---\n', 1)[1] if os.path.exists(e) else ''
    n = corps.count('À DIRE'); d += [f'{n} « À DIRE »'] if n else []
    if B.ENTETE not in corps: return d + ['en-tête du tableau des boutons changé']
    bloc = corps.split(B.ENTETE)[1].split('\n## ')[0]; lignes = [[x.strip() for x in re.split(r'(?<!\\)\|', l)[1:-1]] for l in bloc.split('\n') if l.startswith('| ') and not l.startswith('| ---')]
    d += ['ligne à ' + str(len(c)) + ' colonnes : ' + c[0][:60] for c in lignes if len(c) != 5]; lignes = [c for c in lignes if len(c) == 5]
    sans = set(re.findall(r'^- (.+)$', bloc.split('### Sans effet')[1], re.M)) if '### Sans effet' in bloc else set()
    f = f'{B.D}parties/{pid}.ecrans.json'; g = B.gestes_et_liens(json.load(open(f, encoding='utf-8'))['ecrans'], pid)[0] if os.path.exists(f) else {}
    noms = {c[0] for c in lignes} | {c[0].split(' (')[0] for c in lignes}; d += ['bouton sans ligne : ' + b for b in g if b not in noms and b not in sans and not any(x.startswith('Retirer l') and b.startswith(x + ' ') for x in sans)]
    taches = corps.split('\n## Tâches')[1].split('\n## ')[0] if '\n## Tâches' in corps else ''; ecrites = set(re.findall(r'`([a-z][a-z0-9_]+)`', taches))
    for c in lignes:
        t = set(re.findall(r'`([a-z][a-z0-9_]+)`', c[3])); ecrites |= t
        if not t and 'À DIRE' not in c[3] and c[3] != '—': d.append('aucune table entre accents graves (« — » si rien) : ' + c[0])
        d += [f'table inconnue ({c[0]}) : {x}' for x in t if x not in canon]
        if 'place_documents' in t and not t & COMPTE and not (pid.startswith('cabinet/') and t & CABINET) and not (pid == 'societe/charges' and 'fichiers_en_controle_societe' in t) and pid not in ('societe/abonnement', 'societe/verification', 'societe/cabinet-comptable', 'acces/inscription'): d.append('`place_documents` sans fichier qui compte (PLD13, PLD14) : ' + c[0])
        if 'À DIRE' not in c[4] and not re.search(r'\b[A-Z]{3}\d+', c[4]): d.append('bouton sans règle : ' + c[0])
    d += ['table jamais écrite : ' + t for t, p in canon.items() if p == pid and t not in ecrites]
    d += [f'règle absente : {c}{l}' for c, l in re.findall(r'\b([A-Z]{3})(\d+)\b', corps) if c in CODES and c + l not in IDS]
    d += ['partie inconnue : ' + x for x in re.findall(r'`((?:acces|etablissement|societe|cabinet|editeur|site-public|commun)/[a-z0-9-]+)`', corps) if x not in B.parties]
    return d + ['phrase d’historique ? « ' + corps[max(0, m.start() - 30):m.end() + 20].replace('\n', ' ') + ' »' for m in HIST.finditer(bloc + taches)]


ids = sys.argv[1:] or sorted(q for q in B.parties if os.path.exists(f'{R}{q}.md') and '\n## Écrans\n' in open(f'{R}{q}.md', encoding='utf-8').read() + (open(f'{R}{q}.ecrans.md', encoding='utf-8').read() if os.path.exists(f'{R}{q}.ecrans.md') else '')); nb = 0
for pid in ids:
    d = controle(pid); nb += bool(d)
    if d and len(ids) < 40: print(f'\n{pid} : {len(d)} défauts'); [print('  -', x) for x in d[:40]]
print(f'\n{len(ids)} parties, {nb} avec un défaut')
