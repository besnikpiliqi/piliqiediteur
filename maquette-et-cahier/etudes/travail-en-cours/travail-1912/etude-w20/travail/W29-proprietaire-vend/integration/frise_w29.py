"""Vague A : sur le parcours d'inscription d'une entreprise, les boutons qui ouvrent l'étape 3 mènent à la page dessinée à
5 étapes (2b:A3-inscription-proprietaire-v2) et non à l'ancienne (2:A3-inscription-proprietaire, 6 étapes avec « Votre
vente »). Le bouton « Continuer » du parcours d'un cabinet (2:A2-inscription-cabinet) garde l'ancienne page : ce parcours
reste à 6 étapes jusqu'à la vague C. Entrées marquées « W29 » dans w20.json et decisions.json des parties 2 et 2b ; se
relance sans effet. Usage : python3 -I frise_w29.py [--ecrire]"""
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
from caisses_w29 import MOT, lire, ecrire  # noqa: E402
from commun import norm  # noqa: E402

PARTIE, PAGE = '2b', 'A3-inscription-proprietaire-v2'
BOUTONS = [('2', 'A2-inscription-siren', 'Continuer', 'continuer : l’étape 3, le propriétaire'),
           ('2', 'A2-diffusion-partielle', 'Continuer', 'continuer : l’étape 3, le propriétaire'),
           ('2', 'A4-inscription-envoyee', 'recommencez la demande', 'recommencer la demande : l’étape 3'),
           ('2', 'L3-lien-confirmation', 'Modifier', 'modifier le propriétaire : la saisie de l’étape 3'),
           ('2', 'L3-lien-case-non-cochee', 'Modifier', 'modifier le propriétaire : la saisie de l’étape 3'),
           ('2', 'L3-lien-trop-de-courriers', 'Modifier', 'modifier le propriétaire : la saisie de l’étape 3'),
           ('2b', 'L3-lien-adresse-introuvable', 'Modifier', 'modifier le propriétaire : la saisie de l’étape 3')]


def main():
    faire = '--ecrire' in sys.argv
    cibles = {p['page'] for p in lire(MOT + 'parties/%s/inventaire.json' % PARTIE)['pages']}
    assert PAGE in cibles, PAGE
    par = {}
    for nn, page, libelle, raison in BOUTONS:
        inv = {p['page']: p['elements'] for p in lire(MOT + 'parties/%s/inventaire.json' % nn)['pages']}
        # le premier bouton de ce libellé du contenu : le premier « Modifier » de L3 est celui du propriétaire
        c = [e for e in inv[page] if norm(e['libelle']) == norm(libelle) and e['zone'] == 'contenu']
        assert c, (nn, page, libelle)
        e = c[0]
        d = {'decision': 'page', 'cible': PAGE} if nn == PARTIE else {'decision': 'hors', 'cible_hors': '%s:%s' % (PARTIE, PAGE)}
        d.update(raison='W29 : ' + raison + ' (frise à 5 étapes, sans « Votre vente »)', w20='W29', w16='nouveau', page=page,
                 index=e['i'], libelle=e['libelle'])
        par.setdefault(nn, []).append(d)
        print(nn, page, e['i'], e['libelle'], '->', PARTIE + ':' + PAGE)
    for nn, neuves in par.items():
        fd, fw = MOT + 'parties/%s/decisions.json' % nn, MOT + 'parties/%s/w20.json' % nn
        dec = lire(fd)
        w = lire(fw) if os.path.isfile(fw) else {'partie': nn, 'entrees': []}
        cles = {(d['page'], d['index']) for d in neuves}
        dec['elements'] = [x for x in dec.get('elements', []) if (x.get('page'), x.get('index')) not in cles] + neuves
        w['entrees'] = [x for x in w['entrees'] if (x['page'], x['index']) not in cles] + neuves
        if faire:
            ecrire(fd, dec)
            ecrire(fw, w)
    return 0


if __name__ == '__main__':
    sys.exit(main())
