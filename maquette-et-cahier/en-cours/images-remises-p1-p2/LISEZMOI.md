# Remise des écrans des parties 1 et 2 comme dans la maquette

Décision de l'éditeur du 13/12/2026 : les écrans venus avec la maquette unique ne se changent que si une règle l'exige. Ce dossier ne contient que des images et des pages HTML ; aucun code de PILIQI.

## Contenu

- 44 écrans : 20 de la partie 1, 24 de la partie 2. Pour chacun : `<écran>.html` (la page, sans script) et quatre images, `<écran>-<clair|sombre>-<1280|390>.webp` (WebP sans perte, facteur 2).
- `remise.json` : pour chaque écran, la liste des différences, chacune « remis comme dans la maquette » ou « gardé : règle <fichier> : <phrase courte> ».
- `avant-corriges/` : quatre captures de la maquette pour les comparaisons corrigées (fiche vue par L. Ferrand à Fort-de-France ; fenêtre « Rôle et autorisations » avec le rôle Observateur choisi).

## Fond : la maquette unique du 08/12

Toutes les images sont prises dans `piliqi-demo-avant.html` (maquette unique du 08/12/2026), celle qui reproduit les images acceptées de `modeles/`. Le fichier `maquette/piliqi-demo.html` du 09/12 est déjà la version rebranchée du module 1 (cartes, `Pont.regarder`) : ce n'est pas la maquette à reproduire. Rien n'a été modifié dans la maquette ni dans les images existantes.

## Méthode

1. Chaque différence entre la maquette et mon dessin a été cherchée dans `.claude/rules/` : fichier et phrase de la règle, ou « aucune règle ».
2. Sans règle : l'écran revient à la maquette (tableau et pied « Affichage de … », formulaire d'une page, boutons d'en-tête, « Sauvegarder les modifications » et « Annuler », « Responsable », « Tout cocher / Tout décocher », menu avec « établissement »).
3. Avec une règle, une modification reste à sa place dans l'aspect de la maquette ; un ajout est cerné d'un liseré pointillé étiqueté « Ajout ».
4. Ce qui est nouveau et permis par une règle (état, refus, fenêtre) est dessiné avec les composants de la maquette sur le fond remis.

## À savoir

- Sur téléphone (390 px), les listes d'un établissement (équipe, postes) passent en cartes avec le tri en pastilles : règle `ecrans.md`. À 1 280 px, ce sont les tableaux de la maquette. Les listes de la société (Établissements) défilent de côté, comme dans la maquette.
- La maquette ne montre que l'état « validée » sur la page Vérification, et refuse la page « Postes reconnus » à un administrateur : ces états sont nouveaux et dessinés sur le fond de la maquette (un administrateur autorisé à nommer les responsables est simulé ; ses responsables « qui attendent un poste » sont des données fictives).
- `PR1-postes-reconnus-bulle` a la même image que `PR1-postes-reconnus-proprietaire` : aucune règle ne demande la bulle « i ».
- `B-cocher-je-vends` et `C2-refus-mot-de-passe` sont des écrans nouveaux, leur fenêtre est inchangée ; seul le fond est remis.
- Défauts du mode sombre de la maquette, laissés tels quels : champs désactivés clairs, en-tête de tableau clair, bandeaux et pastilles clairs.
- Les images n'ont pas la barre noire de démonstration (règle `ecrans.md`) ; les polices Inter sont incluses dans chaque page.
- Fabrique : scripts de `scratchpad/rm/` (build.js, ecrans1.js, ecrans2.js, remise_data.py, conv.py, fin.py).
