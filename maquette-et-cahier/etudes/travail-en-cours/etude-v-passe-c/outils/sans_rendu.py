"""Passe C : mesure/sans-changement-rendu.txt (QM111), les pages de la passe (hors galeries) dont aucun texte rendu ne change de
couleur à l'état capturé (chargement de la page, 1 280 et 390 px, clair et sombre), même calcul que outils/lignes_exactes.py.

Section 1 : pages devenues sans changement rendu depuis la mesure précédente (passée en second argument), avec la raison ;
section 2 (lue par porte-recapture.py) : toutes, celles de FENETRES_C marquées « (fenêtre sous la bande) ».

Usage : python3 -I outils/sans_rendu.py <mesure-apres.json> [<mesure précédente.json> <raison des nouvelles>]
"""
import json
import sys

PC = '/tmp/claude-0/s/776445562285/scratchpad/etude-v/passe-c/'
sys.path.insert(0, PC)
import palette_c as C  # noqa: E402

PREF = 'maquette-et-cahier/en-cours/'


def sans(fichier):
    """(pages sans changement rendu, pages mesurées), hors galeries."""
    m = json.load(open(fichier, encoding='utf-8'))['mesures']
    out, tout = set(), set()
    for rel, v in m.items():
        if rel.endswith('/index.html'):
            continue
        tout.add(rel)
        vu = False
        for var, x in v.items():
            if not var.endswith(':diff'):
                continue
            for d in x.get('d', []):
                if d.get('desactive'):
                    continue
                if (d['fg_av'], d['bg_av']) != (d['fg_ap'], d['bg_ap']):
                    vu = True
        if not vu:
            out.add(rel)
    return out, tout


def main():
    if len(sys.argv) not in (2, 4):
        raise SystemExit(__doc__)
    toutes, mesurees = sans(sys.argv[1])
    nouv, raison, parties = [], '', []
    if len(sys.argv) == 4:
        avant, mesurees_avant = sans(sys.argv[2])
        raison = sys.argv[3]
        nouv = sorted(toutes - avant)
        parties = sorted(mesurees_avant - mesurees)
    abonnements = {x['page'] for x in C.liste().get('abonnements', [])}
    dans = sorted(toutes & abonnements)
    if dans:
        raise SystemExit('pages d’abonnement dans la mesure : ' + ', '.join(dans))
    toutes = sorted(toutes)
    fen = sorted(set(toutes) & set(C.FENETRES_C))
    lst = [l.strip() for l in open(PC + 'a-commiter-galeries-des-lots-v.txt', encoding='utf-8') if l.strip()]
    s = set(lst)
    sans_toutes = len(s - {PREF + p for p in toutes if p not in fen})
    with open(PC + 'mesure/sans-changement-rendu.txt', 'w', encoding='utf-8') as f:
        f.write('# Passe C : pages de la passe (hors galeries) sans aucun texte rendu dont la couleur change (QM111)\n\n')
        f.write('Mesure dans Chromium, 1 280 et 390 px, clair et sombre, état de la page au chargement (%s ; même calcul que '
                'outils/lignes_exactes.py) : %d pages sur %d. La passe y change des déclarations que l’écran capturé ne montre '
                'pas (survol, fenêtre fermée, état absent de la page : « .nd », « .ni__petit » au survol, « .palres .pr small », '
                '…). Parmi elles, %d pages de FENETRES_C, dont la fenêtre ouverte descend sous la bande (changement visible) : '
                '%s. Les pages d’abonnement (mesure/abonnements-exclus.txt) sont hors de la passe et hors de cette liste.\n\n'
                % (sys.argv[1].replace(PC, ''), len(toutes), len(mesurees), len(fen), ', '.join(fen) or 'aucune'))
        f.write('Leur image change pourtant : la ligne de la passe C s’ajoute à la fin de leur bande, que l’image montre '
                '(porte-recapture.py le vérifie sur un échantillon d’au moins 30 pages, capture neuve contre image existante).\n\n')
        f.write('Chemins à commiter (a-commiter-galeries-des-lots-v.txt) : %d ; sans les %d pages sans changement rendu hors '
                'fenêtres : %d.\n\n' % (len(lst), len(toutes) - len(fen), sans_toutes))
        if len(sys.argv) == 4:
            f.write('## 1. %d pages nouvelles depuis la mesure précédente (%s) : %s\n\n'
                    % (len(nouv), sys.argv[2].replace(PC, ''), raison))
            f.write(''.join('- %s\n' % p for p in nouv))
            autres = [p for p in parties if p not in abonnements]
            f.write('\nPages de la mesure précédente sorties de la passe : %d, dont %d pages d’abonnement%s.\n\n'
                    % (len(parties), len(parties) - len(autres), (' ; autres : ' + ', '.join(autres)) if autres else ''))
        f.write('## 2. Les %d pages sans changement rendu\n\n' % len(toutes))
        f.write(''.join('- %s%s\n' % (p, ' (fenêtre sous la bande)' if p in fen else '') for p in toutes))
    print('pages mesurées %d ; sans changement rendu %d (dont %d fenêtres) ; nouvelles %d ; sorties %d ; chemins %d ; sans elles %d'
          % (len(mesurees), len(toutes), len(fen), len(nouv), len(parties), len(lst), sans_toutes))


if __name__ == '__main__':
    main()
