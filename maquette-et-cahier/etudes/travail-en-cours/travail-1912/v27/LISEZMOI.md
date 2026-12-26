# Maquette cliquable, version 27

Contenu : la page « Aide et contact » du logiciel (N26.23, huit écrans), vivante (cartes, réponses, recherche, « Ouvrir »), les textes d'écrans
accordés aux règles, 73 boutons reliés à un écran déjà dessiné.

Reconstruire, dans cet ordre : `moteur/index_global.py`, `moteur/inventaire.py <partie>` pour chaque partie changée, copie de
`moteur/parties/*/inventaire.json` et `decisions.json` d'avant dans `/dev/shm/v27-avant` (depuis `sauvegardes-moteur`), `v27/porter.py`,
`v27/relier.py --ecrit`, `v26/reste.py` (rien ne doit sortir), `v25/integration/refaire_v25.sh` pour une partie qui perd une page,
`v26/tout2.sh`, serveur 8765, `v27/essais.sh` et `node v27/essai-aide.js`, puis l'envoi.

- `porter.py` : reporte les décisions sur les pages changées, par zone et libellé.
- `relier.py` : menus du compte, menus de la page d'aide, « En savoir plus » d'E6.11, boutons dont l'écran existe.
- `textes_regles.py`, `charges_regles.py` : textes d'écrans accordés aux règles (déjà passés ; le second ne se relance pas).
- `fenetres.py`, `essai/` : six petites fenêtres dessinées, hors de la maquette tant que l'éditeur ne les a pas acceptées (F1) ; acceptées,
  elles se rangent dans `en-cours/images-module-1d/` (N18.7 équipe, E21.2 comptes, N26.21 clés), se capturent, et entrent dans les dossiers
  « Comptable », « Société » et « Éditeur ».
- Boutons sans écran : 125 visibles (« Caisse » du propriétaire 71, même écran que celle du responsable ; « Voir », « Retirer », « Marquer traitée », « Valider », documents cités par leur numéro) et 164 au fond d'une fenêtre ouverte.
