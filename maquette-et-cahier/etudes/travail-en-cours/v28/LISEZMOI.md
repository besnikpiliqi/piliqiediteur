# Maquette cliquable, version 28

Contenu : premier paiement jamais remboursé sans code, commission à 0,20 € TTC, estimation de l'impôt sur les sociétés (N10.12), un bouton par étape
de la clôture, CA3 à l'euro, immobilisations, trajets, livre-journal, bilan d'ouverture.

Reconstruire, dans l'ordre de `R/v27/LISEZMOI.md`, avec `python3 -I v28/relier.py --ecrit` juste après `v27/relier.py --ecrit` : il donne son écran à
chaque bouton ajouté (table en tête du fichier). `v26/reste.py` ne doit rien sortir.

- À dessiner : fenêtre « Valider » de l'impôt sur les sociétés, aux travaux d'inventaire (N11.9).
- En ligne : version du lien 1798247914-7a1b, 3 451 pages, 36 parties, 0 lien cassé, essais à 0 erreur (`bash v28/essais.sh`, résultats dans
  `maquette-cliquable/essai-v28`). L'arrêt de `liens_partis.py` dans `v26/tout2.sh` est sans effet : `v26/liens.py` fait ce contrôle.
