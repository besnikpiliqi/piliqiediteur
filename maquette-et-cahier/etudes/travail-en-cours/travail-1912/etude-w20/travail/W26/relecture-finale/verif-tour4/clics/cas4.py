"""Cas des clics réels de la vérification du tour 4 (W26) : écrit cas4.json. Chaque cas : code, partie, page, étapes,
attendu. Une étape : ["voile"] (clic réel sur le voile, hors de la fenêtre) ou ["clic", sélecteur, texte exact ou null, rang]."""
import json
import sys

NAV = 'nav.side a, nav.side button'
ONG = '[data-r*=\'"t":"stock"\'][data-r*=\'"x":\']'
FEN = '[role=dialog] a[href], [role=dialog] button'
cas = []
# A. « Échanges » de Jean P. (expert-comptable déclaré) depuis neuf pages, dont une derrière une fenêtre fermée par le voile
for nn, p in [('14', 'E14.2-tva-credit-a-verifier'), ('03', 'N3.9-veille-et-mises-a-jour-vue-expert-comptable-declare'),
              ('14', 'E14.1-charges-expert-comptable'), ('18', 'N18.4-expert-comptable-variables-du-mois'),
              ('16', 'N16.1-justificatifs-expert-comptable-declare'), ('19', 'N19.1-comptages-et-casses-expert-comptable'),
              ('17', 'F17.12-E14.1-charges-expert-comptable'), ('15', 'N15.1-echanges-sans-echange')]:
    cas.append(['ECH-JP', nn, p, [['clic', NAV, 'Échanges', 0]], '15:N15.1-echanges-expert-comptable'])
cas.append(['ECH-JP-apres-voile', '14', 'E14.2-noter-une-ca3', [['voile'], ['clic', NAV, 'Échanges', 0]], '15:N15.1-echanges-expert-comptable'])
# B. onglets des 8 pages du tour 4
L = 'Livre de police'
for nn, p in [('22', 'F21b.3-livre-de-police-phrase-du-cabinet'), ('22', 'N21b.3-cloture-livre-police-etablissement-confirmation-apres'),
              ('22', 'F21b.4-stock-et-occasions-phrase-du-cabinet')]:
    for t, att in [('Registre des objets 18', 'F21b.4 (ou reste)'), (L, 'reste, ou F21b.3 depuis F21b.4'), ('TVA sur marge', '12:E12.5-globalisation (Autre exemple)')]:
        cas.append(['ONGLET', nn, p, [['clic', ONG, t, 0]], att])
for nn, p in [('21', 'F21.1-077-livre-de-police-completer-la-piece-d-identite'), ('21', 'N21.1-cloture-livre-police-etablissement'),
              ('22', 'N21b.3-apercu-recepisse-declaration-prealable-pdf-ou-ph'), ('22', 'N21b.3-cloture-livre-police-etablissement-confirmation'),
              ('21', 'F21.1-206-livre-de-police-completer-la-piece-d-identite')]:
    cas.append(['ONGLET-apres-voile', nn, p, [['voile'], ['clic', ONG, 'TVA sur marge', 0]], '12:E12.5-globalisation, ou bulle « hors » (206)'])
    cas.append(['ONGLET-apres-voile', nn, p, [['voile'], ['clic', ONG, L, 0]], 'reste sur la page, fenêtre fermée'])
# C. liens posés dans le voile d'une fenêtre (correction de gestes())
cas += [
    ['VOILE-LIEN', '21', 'F21.1-077-livre-de-police-completer-la-piece-d-identite', [['clic', '[role=dialog] a[aria-label=Fermer]', None, 0]], '12:E12.2-livre-societe'],
    ['VOILE-LIEN', '21', 'F21.1-077-livre-de-police-completer-la-piece-d-identite', [['clic', FEN, 'Annuler', 0]], '12:E12.2-livre-societe'],
    ['VOILE-LIEN', '21', 'F21.1-077-livre-de-police-completer-la-piece-d-identite', [['clic', FEN, 'Enregistrer', 0]], '12:E12.2-livre-societe'],
    ['VOILE-LIEN', '21', 'F21.1-206-livre-de-police-completer-la-piece-d-identite', [['clic', FEN, 'Annuler', 0]], '21:F21.1-206 (la page elle-même)'],
    ['VOILE-LIEN', '22', 'N21b.3-cloture-livre-police-etablissement-confirmation', [['clic', FEN, 'Annuler', 0]], '22:F21b.3-livre-de-police-phrase-du-cabinet'],
    ['VOILE-LIEN', '22', 'N21b.3-cloture-livre-police-etablissement-confirmation', [['clic', FEN, 'Clore le livre', 0]], '22:N21b.3-cloture-livre-police-etablissement-confirmation-apres'],
    ['VOILE-LIEN', '07', 'E7.2-devis-retirer-le-lien-confirmation', [['clic', FEN, 'Annuler', 0]], '07:E7.2-fiche-devis-envoye-envois'],
    ['VOILE-LIEN', '14', 'E14.1-fenetre-ajouter-une-charge-expert-comptable-declare', [['clic', FEN, 'Annuler', 0]], '14:E14.1-charges-expert-comptable'],
    ['VOILE-LIEN', '14', 'E14.1-fenetre-ajouter-une-charge-expert-comptable-declare', [['clic', FEN, 'Ajouter la charge', 0]], '14:E14.1-fenetre-ajouter-une-charge-expert-comptable-declare-apres'],
    ['VOILE-LIEN', '12', 'E12.1-fiche-rachat', [['clic', FEN, 'Imprimer le bon de rachat', 0]], '12:E12.1-bon-de-rachat'],
    ['VOILE-LIEN', '12', 'E12.6-facture-reprise', [['clic', FEN, 'Encaisser', 0]], '06:F6.16-fiche-facture-numero-du-recu'],
    ['VOILE-LIEN', '23', 'E23.3-facture-relancer-lien', [['clic', FEN, 'Relancer', 0]], '23:N23.3-fiche-facture-fac-mtr-2027-000391-apres-relance'],
    ['VOILE-LIEN', '2c', 'PR4-retirer', [['clic', FEN, 'Confirmer', 0]], '2c:PR1-postes-reconnus-responsable'],
    ['VOILE-LIEN', '04', 'E4.13-101-comptes-portee-et-autorisations-de-societe', [['clic', FEN, 'Enregistrer', 0]], '04:N4.13-fiche-administrateur-apres-enregistrement-sa-por'],
    ['VOILE-LIEN', '20', 'F20.2-E4.12-charges-fournisseur-de-la-societe-pieces', [['clic', FEN, 'Annuler', 0]], '10:E10.1-charges-entete-et-tva-du-mois'],
    ['VOILE-LIEN', '26', 'N26.8-palette-ctrl-k-ouverte-vue-m-joseph-responsable', [['clic', '.ov a[href]', 'Charges de l’établissement Lyon · Les Halles', 0]], '10:E10.2-charges-etablissement-ferme'],
]
# D. clic sur le voile lui-même : la fenêtre se ferme sur place
for nn, p in [('21', 'F21.1-077-livre-de-police-completer-la-piece-d-identite'), ('21', 'F21.1-206-livre-de-police-completer-la-piece-d-identite'),
              ('07', 'E7.2-devis-retirer-le-lien-confirmation'), ('14', 'E14.1-fenetre-ajouter-une-charge-expert-comptable-declare')]:
    cas.append(['VOILE-SEUL', nn, p, [['voile']], 'fenêtre fermée, même adresse'])
json.dump(cas, open(sys.argv[1], 'w', encoding='utf8'), ensure_ascii=False, indent=0)
print(len(cas), 'cas')
