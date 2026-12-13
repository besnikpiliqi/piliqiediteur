"""Ajoute les contradictions de la partie 12 comme questions à trancher :
C12.1 (rachat à un professionnel), C12.7 (régularisation annuelle du stock)
et C12.8 (durée de conservation de l'identité). C12.2 est tranchée par
l'éditeur (12/12/2026) ; C3 à C6 de l'étude se corrigent d'après les règles."""
import json

q = json.load(open('questions.json', encoding='utf-8'))
q = [x for x in q if not x['id'].startswith('C')]


def ajoute(cid, titre, ecrans, regle, loi, options, sans=None):
    q.append({
        'id': cid,
        'titre': titre,
        'contexte': ("**Écrans changés.** " + ecrans + "\n\n\n"
                     "- Votre règle : " + regle + "\n- " + loi + "\n"
                     "- " + (sans or "Sans réponse, votre règle reste en place et ces pages ne se codent pas.")),
        'options': [
            {'lettre': l, 'recommandee': i == 0, 'tete': t + (' (proposition de Claude)' if i == 0 else ''), 'detail': '  - ' + d}
            for i, (l, t, d) in enumerate(options)
        ],
    })


ajoute('C12.1', 'Le rachat à une société ou à un entrepreneur individuel : son représentant et sa pièce au livre ?',
       'C12.1 (fenêtre « Nouveau rachat » avec la qualité de la personne qui vend, et la ligne du livre d’un rachat à une société).',
       '(`livre-de-police-et-occasion.md`, `achats-et-stock.md`) l’identité et la pièce ne s’exigent qu’« à un particulier, et pour un dépôt au déposant » ; un rachat à un professionnel s’inscrit sur sa facture d’achat.',
       'La loi : pour une personne morale, le registre porte sa dénomination et son siège, et les nom, prénoms, qualité et domicile de son représentant présent, avec sa pièce d’identité ; pour une personne physique, entrepreneur individuel compris, son identité et sa pièce (code pénal, R. 321-3, 1° et 2°).',
       [('a', 'La qualité de la personne qui vend se choisit : « Particulier », « Entrepreneur individuel » ou « Société, association ou autre personne morale » ; une société s’inscrit avec sa dénomination, son siège, son représentant présent et la pièce de celui-ci ; un entrepreneur individuel avec sa propre identité et sa pièce ; la facture reste la pièce du prix.',
         'Conséquences : la ligne du livre est complète comme la loi le veut ; deux champs de plus à l’inscription d’un rachat à un professionnel.'),
        ('b', 'Garder votre règle : un rachat à un professionnel s’inscrit sur sa facture d’achat, sans représentant ni pièce.',
         'Conséquences : la ligne du livre n’a ni représentant ni pièce, ce que R. 321-3 exige.')])
ajoute('C12.7', 'Globalisation de la marge : la régularisation annuelle du stock va dans quel relevé ?',
       'C12.7 (relevés de décembre 2027 et de janvier 2028 selon le BOFiP) ; E12.5 est dessiné selon votre règle.',
       '(`prix-et-tva.md`) « le relevé de décembre comprend la régularisation annuelle du stock ».',
       'Le BOFiP (BOI-TVA-SECT-90-20-20, § 320, version du 14/05/2025, lu le 13/12/2026) : la régularisation porte sur la variation du stock entre le début et la fin de l’année ; une baisse « s’ajoute aux achats de l’année suivante », une hausse « vient réduire à due concurrence le montant des achats de l’année suivante » ; elle est indépendante du report de l’excédent d’achats.',
       [('a', 'Suivre le BOFiP : la variation du stock de l’année corrige les achats du premier relevé de l’année suivante ; le relevé de décembre ne la comprend pas.',
         'Conséquences : dans l’exemple, décembre 2027 donne 93,33 € de TVA et janvier 2028 152,50 € ; votre règle se corrige.'),
        ('b', 'Garder votre règle : le relevé de décembre comprend la régularisation.',
         'Conséquences : dans l’exemple, décembre 2027 donne 315,83 € de TVA et janvier 2028 reporte 420,00 € d’excédent ; la TVA est due un mois plus tôt que ce que dit le BOFiP.')],
       sans='Sans réponse, votre règle reste en place ; le calcul de la régularisation se relit de toute façon au lot qui le code.')
ajoute('C12.8', 'L’identité de la personne qui vend s’efface après dix ans comptés depuis quand ?',
       'C12.8 (fiche d’un rachat avec la date d’effacement de l’identité).',
       '(`livre-de-police-et-occasion.md`) l’identité s’efface le lendemain du dixième anniversaire de la clôture de l’exercice de l’inscription (un rachat du 15/03/2027 perd l’identité de son vendeur le 01/01/2038).',
       'La loi : « La durée de conservation des données est de dix ans à compter de leur enregistrement dans le traitement » (code pénal, R. 321-6-1, lu le 12/12/2026). Pour des données personnelles, garder plus longtemps que la durée fixée va contre le RGPD (art. 5, 1, e).',
       [('a', 'Dix ans comptés depuis l’inscription : un rachat du 26/11/2027 perd l’identité de son vendeur le 26/11/2037.',
         'Conséquences : la durée est celle de R. 321-6-1 ; chaque ligne a sa propre date d’effacement ; votre règle se corrige.'),
        ('b', 'Garder votre règle : le lendemain du dixième anniversaire de la clôture de l’exercice.',
         'Conséquences : une identité peut rester jusqu’à un an de plus que ce que fixe R. 321-6-1.')],
       sans='Sans réponse, votre règle reste en place.')
json.dump(q, open('questions.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', len(q), [x['id'] for x in q])
