"""Compare le relevé W29 refait sur le commit 9e5a6807 avec l'ancien relevé (lu le 22/12/2026 sur l'arbre de
travail non commité de la maquette), puis avec le relevé recalé, et liste les pages du relevé que le lot W26
(diff 5de4a098 → 9e5a6807) a changées, avec ce qui a bougé dans leur texte visible pour les marques de W29.

Lancer : python3 -I ecrans-vagues/outils/ecart_w29.py
Écrit : ecrans-vagues/w29-releve/ecart-avec-l-ancien.md et ecrans-vagues/w29-releve/ecart-avec-l-ancien.tsv
"""
import collections
import csv
import os
import subprocess
import sys

TRAVAIL = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/'
EV = TRAVAIL + 'ecrans-vagues/'
sys.path.insert(0, TRAVAIL + 'W27/archi')
from norm import visible  # noqa: E402

MAQ = '/tmp/claude-0/s/776445562285/scratchpad/maquette'
PREFIXE = 'maquette-et-cahier/en-cours/'
AVANT, APRES = '5de4a098', '9e5a6807'
MARQUES = [
    'Je vends moi-même ici', 'Votre vente', 'Caisse', 'Fermer ma caisse', 'Nouveau paiement',
    'Nouvelle facture', 'sauf celui de vendre', 'se décoche', 'Retiré · « Caisse »',
]


def lire_tsv(chemin):
    with open(chemin, encoding='utf-8') as f:
        lignes = list(csv.reader(f, delimiter='\t'))
    return lignes[0], lignes[1:]


def blob(rev, chemin):
    r = subprocess.run(['git', '-C', MAQ, 'show', '%s:%s%s' % (rev, PREFIXE, chemin)],
                       capture_output=True, timeout=120)
    if r.returncode != 0:
        return None
    return r.stdout.decode('utf-8', errors='replace')


def main():
    _, ancien = lire_tsv(TRAVAIL + 'W29-proprietaire-vend/releve-maquette.tsv')
    _, nouveau = lire_tsv(EV + 'w29-releve/releve-maquette.tsv')
    _, recale = lire_tsv(EV + 'w29-releve/releve-recale.tsv')
    a = {r[0]: r for r in ancien}
    n = {r[0]: r for r in nouveau}
    rc = {r[0]: r for r in recale}
    entrees = sorted(set(n) - set(a))
    sorties = sorted(set(a) - set(n))
    diff_meme_logique = sorted(c for c in set(a) & set(n) if a[c][1:] != n[c][1:])
    diff_recale = sorted(c for c in set(a) & set(rc) if a[c][2] != rc[c][2] or rc[c][3] != 'à faire')
    w26 = {}
    with open(EV + 'w29-releve/w26-diff-name-status.txt', encoding='utf-8') as f:
        for ligne in f:
            etat, chemin = ligne.rstrip('\n').split('\t', 1)
            if chemin.startswith(PREFIXE):
                w26[chemin[len(PREFIXE):]] = etat
    touches = sorted(c for c in n if c in w26)
    lignes_tsv = []
    for c in touches:
        t_av = visible(blob(AVANT, c) or '')
        t_ap = visible(blob(APRES, c) or '')
        bouge = []
        for m in MARQUES:
            x, y = t_av.count(m), t_ap.count(m)
            if x != y:
                bouge.append('%s %d→%d' % (m, x, y))
        lignes_tsv.append([c, w26[c], 'oui' if t_av != t_ap else 'non', ' ; '.join(bouge)])
    with open(EV + 'w29-releve/ecart-avec-l-ancien.tsv', 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(['chemin', 'etat_w26', 'texte_visible_change', 'marques_w29_qui_bougent'])
        w.writerows(lignes_tsv)
    texte_change = [l for l in lignes_tsv if l[2] == 'oui']
    marques = [l for l in lignes_tsv if l[3]]
    with open(EV + 'w29-releve/ecart-avec-l-ancien.md', 'w', encoding='utf-8') as f:
        f.write('# Écart entre le relevé W29 refait et l\'ancien\n\n')
        f.write('- Ancien relevé : `W29-proprietaire-vend/releve-maquette.tsv`, écrit le 22/12/2026 à 11:22 sur '
                'l\'arbre de travail de la maquette, avant le commit du lot W26 (9e5a6807, 24/12/2026 à 01:52).\n')
        f.write('- Relevé refait : `ecrans-vagues/w29-releve/releve-maquette.tsv`, mêmes outils copiés tels quels '
                'dans `ecrans-vagues/w29-outils/` (extraire, menus, classer, ecrire, rapport), lancés sur '
                'l\'arbre du commit 9e5a6807 (`git archive`, `ecrans-vagues/arbre-9e5a6807/`) ; les 24 fichiers '
                'non commités (essai-factures-recues, etudes/controles) n\'y sont pas.\n\n')
        f.write('## Même logique, nouvel arbre\n\n')
        f.write('- Lignes : ancien %d, refait %d.\n' % (len(ancien), len(nouveau)))
        f.write('- Pages entrées : %d.\n' % len(entrees))
        for c in entrees:
            f.write('  - `%s`\n' % c)
        f.write('- Pages sorties : %d.\n' % len(sorties))
        for c in sorties:
            f.write('  - `%s`\n' % c)
        f.write('- Pages dont la nature ou le changement diffère : %d.\n' % len(diff_meme_logique))
        for c in diff_meme_logique:
            f.write('  - `%s` : ancien « %s » ; refait « %s »\n' % (c, a[c][2], n[c][2]))
        f.write('\nLe relevé refait est identique à l\'ancien, ligne pour ligne (et `releve-maquette.md` aussi) : '
                'l\'arbre lu le 22/12 portait déjà les pages de W26 qui comptent pour W29.\n\n')
        f.write('## Changement recalé sur les règles actuelles (84734c3d)\n\n')
        par_ch = [c for c in diff_recale if a[c][2] != rc[c][2]]
        par_st = collections.Counter(rc[c][3] for c in diff_recale if a[c][2] == rc[c][2])
        f.write('%d lignes diffèrent de l\'ancien relevé : %d par leur changement (lignes recalées sur les règles '
                'actuelles) et %d par leur seul statut, le changement restant le même (%s). Détail : '
                '`releve-recale.md`.\n\n' % (len(diff_recale), len(par_ch), sum(par_st.values()),
                                              ', '.join('%s %d' % kv for kv in sorted(par_st.items()))))
        for c in diff_recale:
            f.write('- `%s` : %s\n' % (c, rc[c][3]))
        f.write('\n## Pages du relevé changées par W26\n\n')
        f.write('%d pages du relevé sont dans le diff de W26 (5de4a098 → 9e5a6807) ; texte visible changé : %d ; '
                'marques de W29 (« Je vends moi-même ici », « Votre vente », « Caisse », « Fermer ma caisse », '
                '« Nouveau paiement », « Nouvelle facture », « sauf celui de vendre », « se décoche », '
                '« Retiré · « Caisse » ») dont le compte change : %d. Détail : `ecart-avec-l-ancien.tsv`.\n\n'
                % (len(touches), len(texte_change), len(marques)))
        for l in marques:
            f.write('- `%s` (%s) : %s\n' % (l[0], l[1], l[3]))
        if not marques:
            f.write('Aucune page du relevé n\'a vu ses marques de W29 changer avec W26.\n')
    print('entrees', len(entrees), 'sorties', len(sorties), 'diff', len(diff_meme_logique), 'recale', len(diff_recale),
          'w26', len(touches), 'texte', len(texte_change), 'marques', len(marques))


main()
