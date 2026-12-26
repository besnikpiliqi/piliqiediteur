"""Finitions du lot W26 : remet les index de parties/13/outils/contexte.txt après les changements de pages des finitions.

Usage :
  python3 -I reindexer_contexte.py            analyse : lignes remises, retirées, contrôles
  python3 -I reindexer_contexte.py --ecrire   écrit contexte.txt, TOUJOURS à partir de sa copie d'avant les finitions
                                              (avant-finitions/moteur/parties/13/outils/contexte.txt) : se relance sans effet

Pourquoi : le générateur de la partie 13 (parties/13/outils/generer.py, lancé par refaire.sh dans la chaîne) lit le texte
du bloc de chaque élément dans contexte.txt, par (page, index). Les finitions Q2 retirent une ligne (« 0633 Programmer
l'approbation des comptes 2027… ») des accueils de la propriétaire : sans remise des index, chaque élément qui suit la
ligne retirée prend le contexte de l'élément suivant (décisions décalées d'un rang : « 5 charges » vers le dossier d'à côté,
« Ouvrir » de 0731 vers l'écran de 0719…).

Carte des index : la même que reindexer_finitions.py (cartes() : appariement par zone, clé et contexte de la ligne).
Une ligne d'un élément disparu est retirée ; chaque ligne remise doit nommer, à son nouvel index, un élément de même zone
et de même libellé dans l'inventaire courant de la partie 13, sinon le fichier n'est pas écrit.
"""
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import reindexer_finitions as RF  # noqa: E402

SOURCE = RF.AV + 'moteur/parties/13/outils/contexte.txt'
CIBLE = RF.MOT + 'parties/13/outils/contexte.txt'
LIGNE = re.compile(r'^(\S+) #(\d+) \[(\w+)\] «(.*?)» :: (.*)$')


def main():
    ecrire = '--ecrire' in sys.argv
    if not os.path.isfile(SOURCE):
        print('PROBLÈME copie d’avant les finitions absente : %s' % SOURCE)
        return 1
    res, probs = RF.cartes()
    neufs = RF.inventaire(RF.MOT + 'parties/13/inventaire.json')
    lignes = open(SOURCE, encoding='utf-8').read().split('\n')
    sortie, remises, retirees, laissees, gardees = [], [], [], [], 0
    for ligne in lignes:
        m = LIGNE.match(ligne)
        if not m or ('13', m.group(1)) not in res:
            sortie.append(ligne)
            gardees += 1
            continue
        pg, i, zone, lab = m.group(1), int(m.group(2)), m.group(3), m.group(4)
        carte = res[('13', pg)]['carte']
        vieux = res[('13', pg)]['vieux']
        if i >= len(vieux) or vieux[i]['zone'] != zone or RF.norm(vieux[i]['libelle']) != RF.norm(lab):
            # ligne qui ne désignait déjà plus son élément avant les finitions (pages corrigées par W26a/W26b, dont les
            # boutons ont des entrées w20) : laissée telle quelle, notée
            sortie.append(ligne)
            laissees.append('%s #%d «%s»' % (pg, i, lab))
            continue
        if i not in carte:
            retirees.append('%s #%d «%s»' % (pg, i, lab))
            continue
        j = carte[i]
        e = neufs[pg][j] if j < len(neufs[pg]) else None
        if e is None or e['zone'] != zone or RF.norm(e['libelle']) != RF.norm(lab):
            probs.append('%s #%d -> #%d : l’élément d’après ne porte pas «%s» [%s]' % (pg, i, j, lab, zone))
            continue
        sortie.append('%s #%d [%s] «%s» :: %s' % (pg, j, zone, lab, m.group(5)))
        if j != i:
            remises.append('%s #%d -> #%d «%s»' % (pg, i, j, lab))
    print('lignes gardées : %d ; remises à un autre index : %d ; retirées (élément disparu) : %d ; laissées (déjà décalées '
          'avant les finitions) : %d' % (gardees, len(remises), len(retirees), len(laissees)))
    for x in retirees:
        print('  retirée', x)
    for p in probs:
        print('PROBLÈME', p)
    if probs:
        return 1
    texte = '\n'.join(sortie)
    if ecrire:
        if open(CIBLE, encoding='utf-8').read() != texte:
            with open(CIBLE, 'w', encoding='utf-8') as h:
                h.write(texte)
            print('écrit :', CIBLE)
        else:
            print('déjà à jour :', CIBLE)
    with open(ICI + '/reindex-contexte.txt', 'w', encoding='utf-8') as h:
        h.write('\n'.join(['remise ' + x for x in remises] + ['retirée ' + x for x in retirees]
                          + ['laissée (déjà décalée avant les finitions) ' + x for x in laissees]) + '\n')
    return 0


if __name__ == '__main__':
    sys.exit(main())
