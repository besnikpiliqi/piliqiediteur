"""Fusion des propositions G1 et G2 du lot 2 de W30 en proposition.json.

Usage : python3 -I fusionner.py
  Lit proposition-G1.json et proposition-G2.json (dossier parent), sans les changer, et écrit proposition.json.
  Les deux groupes ne touchent aucun fichier commun : la fusion garde G1 puis G2, dans leur ordre
  (le titre « Décisions de l'éditeur (suite) » de donnees-personnelles.md reste avant « Clients d'un cabinet »,
  et le titre de lois-a-relire-suite.md avant W30-9 à W30-12).
  Quatre besoins des deux groupes se rejoignent, chacun réglé dans les lignes qu'il touche ; chaque remplacement
  est exact et unique, et la raison de l'entrée changée le dit (« À la fusion : … »).
"""

import json
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
DOSSIER = os.path.dirname(ICI)
G1 = os.path.join(DOSSIER, 'proposition-G1.json')
G2 = os.path.join(DOSSIER, 'proposition-G2.json')
SORTIE = os.path.join(DOSSIER, 'proposition.json')


def trouver(entrees, fichier, ligne):
    vus = [e for e in entrees if e['fichier'] == fichier and e['ligne'] == ligne]
    if len(vus) != 1:
        sys.exit(f'entrée introuvable ou en double : {fichier}:{ligne} ({len(vus)})')
    return vus[0]


def remplacer(entree, ancien, nouveau):
    n = entree['apres'].count(ancien)
    if n != 1:
        sys.exit(f"{entree['fichier']}:{entree['ligne']} : « {ancien[:60]}… » trouvé {n} fois")
    entree['apres'] = entree['apres'].replace(ancien, nouveau)


def ajouter_raison(entree, texte):
    entree['raison'] = entree['raison'].rstrip() + ' ' + texte


def ajouter_question(entree, code):
    if code not in entree['questions']:
        entree['questions'].append(code)


def main():
    g1 = json.load(open(G1, encoding='utf-8'))
    g2 = json.load(open(G2, encoding='utf-8'))
    cles = {}
    for e in g1 + g2:
        if isinstance(e['ligne'], int) or e['ligne'] == 'nouveau':
            cle = (e['fichier'], e['ligne'])
            if cle in cles:
                sys.exit(f'deux entrées pour {cle}')
            cles[cle] = True
    entrees = [dict(e, questions=list(e.get('questions', []))) for e in g1 + g2]

    # 1. Crédit après la fin du lien : equipe-du-cabinet.md l. 72 (G2) suit cabinets-suite.md,
    #    tables-de-la-base-suite.md (G1) et « Fin du lien et honoraires » (G2) : imputation et remboursement noté.
    eq72 = trouver(entrees, '.claude/rules/equipe-du-cabinet.md', 72)
    remplacer(
        eq72,
        "et, sur une provision non imputée, la note de sa répartition, l'avoir d'acompte de sa part rendue "
        "et le remboursement noté de son crédit ;",
        "sur une provision non imputée, la note de sa répartition et l'avoir d'acompte de sa part rendue, "
        "et, sur un crédit, son imputation et son remboursement noté ;")
    ajouter_raison(
        eq72,
        "À la fusion : les gestes permis sur un crédit après la fin du lien sont ceux de `cabinets-suite.md` "
        "(« Restent permis, même le lien fini »), de la garde de `tables-de-la-base-suite.md` et de la ligne "
        "« Fin du lien et honoraires » : son imputation sur une facture encore due et son remboursement noté, "
        "pour tout crédit du client ; la ligne ne nommait que le remboursement noté du crédit de la provision, "
        "ce qui aurait refusé l'imputation que les trois autres règles demandent.")

    # 2. Vigilance au départ ou à la révocation du cabinet : la société du cabinet passe en lecture seule au jour
    #    où les liens finissent ; personne ne peut plus noter la fin de la relation (eq76, G2), et les cinq ans
    #    de l'effacement par PILIQI ne partiraient jamais. La date de la fin du lien en tient lieu (QW30-8, option a :
    #    « à son terme »).
    suite = trouver(entrees, '.claude/rules/cabinets-suite.md', 'nouveau')
    remplacer(
        suite,
        "- L'export complet porte la vigilance de chaque dossier, avec ses dates, que le cabinet garde lui-même "
        "cinq ans après la fin de la relation ou le refus de la mission (CMF, L. 561-12) "
        "(décision de Claude, option recommandée, QW30-8).",
        "- L'export complet porte la vigilance de chaque dossier, avec ses dates, que le cabinet garde lui-même "
        "cinq ans après la fin de la relation ou le refus de la mission (CMF, L. 561-12) ; au départ comme à la "
        "révocation du cabinet, qui met sa société en lecture seule, la date où le lien prend fin tient lieu, "
        "pour l'effacement de la vigilance que garde PILIQI, de la fin de la relation que personne n'a notée "
        "(voir « Équipe et dossiers du cabinet ») (décision de Claude, option recommandée, QW30-8).")

    # 3. Radiation de l'Ordre : la société du cabinet radié n'est pas en lecture seule (seuls le départ et la
    #    révocation l'y mettent) ; l'« À faire » de la provision ou du crédit naît donc, et les gestes qui le
    #    ferment restent permis dans ses propres établissements.
    remplacer(
        suite,
        "- Restent permis, même le lien fini : sur une facture déjà émise,",
        "- Restent permis, même le lien fini, y compris au cabinet radié de l'Ordre ou qui n'est plus vérifié, "
        "tant que sa société n'est pas en lecture seule : sur une facture déjà émise,")

    # Tests de ces deux points, dans la liste « Tests » du fichier nouveau.
    remplacer(
        suite,
        "le départ ou la révocation du cabinet avec une provision non imputée, sans note ni « À faire », "
        "la liste du départ la montrant avant ;",
        "le départ ou la révocation du cabinet avec une provision non imputée, sans note ni « À faire », "
        "la liste du départ la montrant avant ; après le départ ou la révocation, la vigilance d'un dossier sans "
        "fin de la relation notée gardée la veille des cinq ans comptés depuis la fin du lien et effacée le jour "
        "même, celle d'un dossier dont la fin est notée comptée depuis cette date ; après la radiation, la note "
        "de la répartition, l'avoir d'acompte et l'imputation ou le remboursement noté d'un crédit permis, "
        "l'« À faire » né puis fermé ;")
    ajouter_raison(
        suite,
        "À la fusion : (1) départ et révocation du cabinet : sa société passe en lecture seule au jour où les liens "
        "finissent, si bien que personne ne peut plus noter la fin de la relation que demande `equipe-du-cabinet.md` "
        "(l. 76, G2) ; sans date, l'effacement de la vigilance par PILIQI « à son terme » (QW30-8, option a) "
        "n'aurait jamais lieu ; la date où le lien prend fin en tient lieu pour PILIQI, le cabinet gardant "
        "lui-même la vigilance de son export cinq ans après la fin réelle de la relation ; (2) radiation de l'Ordre : "
        "la société du cabinet radié n'est pas en lecture seule (« Fin du lien et honoraires » ne vise que le "
        "départ et la révocation), l'« À faire » de la provision ou du crédit y naît donc, et la puce des gestes "
        "permis dit qu'ils le restent dans ses établissements ; `cabinets.md` l. 35, qui ne laissait au cabinet "
        "qui n'est plus vérifié que la fin de ses liens et le retrait de ses invitations, y renvoie maintenant ; "
        "(3) les tests de ces deux points s'ajoutent à la liste « Tests ».")

    # Radiation, suite : cabinets.md l. 35 (G1) ne laissait au cabinet qui n'est pas actif ou pas vérifié que la fin
    # de ses liens et le retrait de ses invitations ; les gestes permis le lien fini, sur ses propres factures,
    # s'y ajoutent par un renvoi.
    cb35 = trouver(entrees, '.claude/rules/cabinets.md', 35)
    remplacer(
        cb35,
        "son propriétaire ne fait plus que mettre fin à ses liens et retirer ses invitations et demandes de lien "
        "encore ouvertes (ci-dessus, « Un cabinet validé »)",
        "son propriétaire ne fait plus que mettre fin à ses liens, retirer ses invitations et demandes de lien "
        "encore ouvertes (ci-dessus, « Un cabinet validé ») et faire sur ses factures les gestes permis le lien "
        "fini (voir `cabinets-suite.md`, « Seulement ses clients liés »)")
    ajouter_raison(
        cb35,
        "À la fusion : un cabinet radié de l'Ordre n'est plus vérifié, et ses liens prennent fin ; sa société n'est "
        "pas en lecture seule (« Fin du lien et honoraires » ne vise que le départ et la révocation), l'« À faire » "
        "de la provision ou du crédit y naît donc ; la ligne, qui ne lui laissait que la fin de ses liens et le "
        "retrait de ses invitations, aurait refusé les gestes qui le ferment (note de la répartition, avoir "
        "d'acompte, imputation et remboursement noté d'un crédit), que `cabinets-suite.md` laisse permis ; elle y "
        "renvoie, sous la même marque, qui reste celle du lot 1.")

    eq76 = trouver(entrees, '.claude/rules/equipe-du-cabinet.md', 76)
    remplacer(
        eq76,
        "met fin au lien et fait partir les cinq ans de sa date (CMF, L. 561-12 ;",
        "met fin au lien et fait partir les cinq ans de sa date ; au départ ou à la révocation du cabinet, voir "
        "`cabinets-suite.md`, « Départ d'un cabinet » (CMF, L. 561-12 ;")
    ajouter_question(eq76, 'QW30-8')
    ajouter_raison(
        eq76,
        "À la fusion : renvoi vers `cabinets-suite.md`, « Départ d'un cabinet », où la date de la fin du lien tient "
        "lieu, pour l'effacement de la vigilance par PILIQI, de la fin de la relation que personne ne peut plus "
        "noter quand le départ ou la révocation met la société du cabinet en lecture seule (QW30-8, option a).")

    # 4. Écrans en attente d'image : la ligne de G2 (nouveau-piliqi.md, fin) nomme aussi les écrans que demandent
    #    les règles de G1 (cabinets-suite.md) et les siennes, qu'elle ne nommait pas.
    np = [e for e in entrees if e['fichier'] == '.claude/rules/nouveau-piliqi.md' and e['ligne'] == 'fin']
    if len(np) != 1:
        sys.exit('ligne de fin de nouveau-piliqi.md introuvable')
    remplacer(
        np[0],
        "« Quitter PILIQI » avec sa liste de ce qui reste à régler et son e-mail aux clients : aucun",
        "« Quitter PILIQI » avec sa liste de ce qui reste à régler et son e-mail aux clients, l'avis du départ "
        "dans l'« À faire » de chaque client, la note du refus de la mission, le dossier qui naît d'un lien, "
        "« Depuis un dossier », seul choix de « Nouveau client » dans un établissement du cabinet, et "
        "« Effacer maintenant » d'un cabinet parti : aucun")
    ajouter_raison(
        np[0],
        "À la fusion : la liste nomme aussi les écrans que demandent `cabinets-suite.md` (avis du départ au client, "
        "refus de la mission, « Depuis un dossier ») et les lignes de G2 (dossier qui naît d'un lien, "
        "« Effacer maintenant » d'un cabinet parti, `donnees-personnelles.md` l. 49), qu'elle ne nommait pas.")

    json.dump(entrees, open(SORTIE, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    open(SORTIE, 'a', encoding='utf-8').write('\n')
    print(f'{len(entrees)} entrées écrites dans {SORTIE}')


if __name__ == '__main__':
    main()
