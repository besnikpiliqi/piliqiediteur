# Données fixes des images

Ce fichier complète les données fixes de la maquette pour les images, sans changer sa base : `maquette/demo/fictif/m01.js` reste tel qu'il est (`nouveau-piliqi.md` l. 15 : « elle ne s'étend plus et reste telle qu'elle est »). Les images de la maquette montrent les comptes et les établissements de cette base, complétés des valeurs ci-dessous (`nouveau-piliqi.md` l. 34 : « Les données fixes des images sont celles de la base arrêtée, que `maquette-et-cahier/en-cours/donnees-fixes-des-images.md` complète sans la changer (cases cochées, activités) »).

Les cases portent leur libellé du référentiel (`maquette/demo/base/referentiels.js`, l. 40-62). Chaque ligne ajoute une case cochée par le propriétaire, une activité cochée ou un établissement d'exemple ; aucune ne retire rien de la base, et aucune ne crée de compte.

Décision de Claude (option recommandée), 14/12/2026.

## Établissements

| Établissement | Base (`m01.js`) | Complété pour les images | Règle |
|---|---|---|---|
| Montreuil · Croix-de-Chavaux (MTR), SAS Mobile Express | activité « Revente d'articles » (l. 98) | activités « Revente d'articles » et « Objets d'occasion » | `ecrans.md` l. 69 : le menu d'un établissement ne montre les écrans d'une activité que s'il l'a cochée ; les images de Montreuil montrent « Livre de police » et les rachats d'occasion |

## Établissements d'exemple

Les images d'une activité ou d'un territoire que la base n'a pas pour SAS Mobile Express montrent un établissement d'exemple de cette société, comme le fait la maquette unique (E8.1 à E8.11 : « Vannes · Hôtel du Golfe », « Rennes · Rénovation »). Chacun garde partout le même nom et le même code ; son responsable montré est H. Perrin (« Responsable de l'établissement <nom> »), comme dans la maquette unique, et son menu est celui du responsable (`comptes-et-equipe.md` l. 50) pour les activités de l'établissement (`ecrans.md` l. 69).

| Nom | Code | Territoire ou activité |
|---|---|---|
| Vannes · Hôtel du Golfe | VGO | Hébergement |
| Rennes · Rénovation | RRN | Chantiers |
| Lorient · Location | LOR | Location |
| Lyon · Presqu’île | LYP | Restauration |
| Nantes · Commerce | NCO | Revente d'articles |
| Saint-Denis · Centre | SDE | La Réunion |
| Marigot · Rue de la République | MAR | Saint-Martin |
| Cayenne · Centre | CAY | Guyane |
| Ajaccio · Cours Napoléon | AJA | Corse |

Une image qui montre un établissement d'exemple sous le code ou le nom d'un autre (« Marigot · Rue de la République » sous « MOBILE EXPRESS · MTR », « Cayenne · Place des Palmistes ») s'aligne sur ce tableau (« Données fixes »).

## Comptes

| Compte | Base (`m01.js`) | Cases cochées en plus pour les images | Règle |
|---|---|---|---|
| H. Perrin, responsable de Montreuil | aucune case en plus (l. 125) | « Documents : télécharger les documents par période (ZIP ou CSV) », « Charges : ajouter (déposer leurs pièces et écrire leurs chiffres, sans les valider) » | `comptes-et-equipe.md` l. 50 (le téléchargement des documents par période, que seul le propriétaire lui coche) ; l. 58 (« Charges : ajouter », cochée par le propriétaire à un responsable) ; `emails-audit-fichiers.md` l. 70 |
| T. Girard, vendeur de Vincennes | « Livre de police : inscrire un rachat » (l. 126) | « Avoirs : voir » | `comptes-et-equipe.md` l. 55 (le propriétaire coche toutes les autorisations) et l. 56 (pour un vendeur, le rôle n'est qu'un modèle) |
| R. Diallo, vendeur de Montreuil | modèle du vendeur seul (l. 129) | « Avoirs : voir » | `comptes-et-equipe.md` l. 55 et l. 56 |
| L. Robin, observatrice de Nantes | modèle de l'observateur seul (l. 134) | « Avoirs : voir », « Paiements : voir », « Clôture de caisse : voir celles de toute l’équipe », « Caisse sécurisée : consulter le registre et exporter le journal des événements » | `comptes-et-equipe.md` l. 55 et l. 56 ; `caisse-et-clotures.md` l. 83 (« Les caisses » pour qui voit les relevés de toute l'équipe) |
| M. Joseph, responsable de Lyon (Maison Ferrand) | « Documents : télécharger les documents par période (ZIP ou CSV) » (l. 137) | « Charges : ajouter (déposer leurs pièces et écrire leurs chiffres, sans les valider) » | `comptes-et-equipe.md` l. 58 ; `charges-et-tva.md` l. 12 (« Charges de l'établissement » pour un responsable) |

## Ce que ces lignes changent dans les images

- Montreuil montre « Livre de police » et les écrans des objets d'occasion à qui y a la case ; 11 images qui ne donnent que « Revente d'articles » dans la liste de ses activités s'alignent : E9.12 (2 images), C19.12, E19.10 (2), E19.9 (2), F19.1, N19.10 (3).
- H. Perrin voit « Charges de l'établissement » et « Télécharger les documents » ; la cellule « Autorisations » de E22.8 donne ses deux cases.
- T. Girard, R. Diallo et L. Robin voient « Avoirs » ; L. Robin voit aussi « Paiements », « Les caisses », « Clôtures de caisse » et « Caisse sécurisée ». La case « Avoirs : voir » de T. Girard se coche dans B-autorisations-vendeur-occasion.
- M. Joseph voit « Charges de l'établissement ».
- Les tests arrêtés de la maquette (`tests/auts.js`, `tests/gestes-montres.js`, `tests/livre.js`, `tests/occasion.js`, `tests/comptes.js`, `tests/etab-routes.js`) ne se relancent pas et ne changent pas.
