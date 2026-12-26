# Partie 09 · rapport

**Début** 02:38:36 UTC (20/12/2026) · **fin de la partie** ≈ 02:55 UTC · **durée** ≈ 17 min (partie 09 seule ; la 09-exemples suit dans son rapport).

## Chiffres (verifier.py : RÉSULTAT : OK, 0 à décider)
- 94 pages, 3 779 éléments cliquables : 2 693 décidés mécaniquement, 998 par règle (177 règles), 88 par élément, 0 à décider.
- Marques : 1 017 liens de page (dont 80 « Autre exemple »), 2 124 hors (autre partie), 89 boutons « Écran à dessiner » (15 écrans), 458 affichage, 11 sans effet. « Au plus proche » : 27.
- Atteignables depuis l'index : 95/95. **Depuis « Commencer » (`N9.1-plateforme-non-connectee`) : 52/94.**
- Les 42 pages non atteignables depuis « Commencer » sont des états alternatifs dont aucun dessin ne porte le lien (onglets « Plateforme / À attribuer / E-reporting / À rattraper » non cliquables sur les dessins, variantes d'erreur, F9.1–F9.4, variantes E9.1/E9.5/N9.6…).

## Contrôle visuel
- `controle_pixels` sur N9.1-plateforme-non-connectee et N9.1-connecter : 8 comparaisons, 2 « différents » (21 et 35 pixels, écart max 3, bande d'en-tête) : négligeable. Une seule capture de chaque côté gardée (1280 clair).
- Parcours Playwright cliqué (sous verrou), 7 pages : Commencer → Connecter → Aller chez SUPER PDP → Reprendre l'accord formel → Déconnecter → fenêtre Déconnecter → Tableau de bord de la société (E9.8 non connectée) : OK. Script : `outils/parcours.js`.

## Écrans à dessiner (page, bouton → écran manquant) — classement
Manque **pour le code** (la règle ne dit pas tout, à trancher avant de coder) :
- E9.7-charges-a-valider-d-une-facture-recue, « Ajouter un type » → fenêtre « Ajouter un type de charge » (les règles disent seulement que la société complète ses types ; champs de la fenêtre non décrits) ; « Supprimer un type » → confirmation (suppression d'un type non documentée).
- E9.7, ×6 « voir la pièce » → écran de lecture de la pièce d'une charge (`emails-audit-fichiers.md` : une pièce ne s'affiche jamais dans une page de PILIQI, sauf cas à relire : à confirmer).

Manque **pour la maquette seulement** (règle connue, écran jamais dessiné) :
- N9.6-e-reporting-detail-de-la-periode : accusé de réception d'une période (1).
- C9.3-*, N9.8-a-rattraper : la ligne ou la période rattrapée passe à « Transmise » (36 boutons).
- E9.7 : confirmation « Supprimer » une charge à valider (6).
- E9.8 (2 pages) : annulation de la nomination d'un administrateur (2), nomination gardée (2), création de la démonstration (2), chiffres détaillés d'un graphique (6) : mêmes écrans qu'en parties 23 et 24.
- E9.10 : fenêtre « Créer un administrateur » (1) ; fiche d'un compte vue du propriétaire (9).
- E9.12 : fiche de gestion d'un établissement « Gérer » (6) ; changement de SIRET (6) ; établissement indiqué comme principal (4). (Classement fait par recherche dans les règles, pas relu en entier.)

## Contradictions entre pages
- C9.3-tout-rattraper : coquille « Tout rattrapre (9) ».
- N9.1-declarer-la-taille est daté du 07/06/2027 alors que les autres pages N9.1 parlent d'une taille déclarée le 14/06/2027 (obligation au 01/09/2027) ; « Reprendre l'accord formel » mène à la page connectée datée du 14/06 alors que l'attente est du 07/06.
- E9.8 (carte établissement) annonce « 3 factures reçues à traiter » alors que la liste N9.3 en montre 11 à traiter ; la carte de la société dit 5 factures à traiter, le tableau par établissement n'additionne pas à 5.
- « Importer en charge » (N9.4) mène à une charge CPS-2027-1105 d'une autre facture : même écran, autre objet (marqué « Autre exemple »).

## Choix notables
- Menus : SH société → pages E9.8 (selon connectée ou non) ; SH établissement, LF et CD → toujours « hors » (règle 7, pas de page de ce compte dans la partie). HP : E-reporting, Factures, Factures d'achat → pages de la partie.
- Les liens de menu ou de « Fermer » « au plus proche » ne mènent jamais à une page d'erreur.
- Outils : `outils/gen.py` régénère `decisions.json` (`python3 -I parties/09/outils/gen.py`), plus `atteignables.py`, `chercher.py`, `global_menu.py`, `lignes.py`.

## Ce qui a gêné dans le moteur / la politique
- Les boutons de contenu situés sous une fenêtre ouverte (page à fenêtre) sont listés cliquables alors qu'un voile les recouvre : un vrai clic ne les atteint pas (voir 09-exemples) ; ils comptent pourtant dans l'inventaire et les « à décider ».
- « Fermer » d'une fenêtre dont le fond est une page d'une autre partie ne peut aller que « hors » ou « au plus proche » : la chaîne de clics s'arrête.
- Pas de moyen de dire « l'onglet courant mène à la page sœur » : les onglets d'un écran multi-états non cliquables au dessin restent sans lien, d'où 42 pages hors parcours.

## W16 (20/12/2026)

Liens des pages nouvelles et des pages à part posés par `outils/w16.py` (entrées marquées `"lot": "W16"`) ; détail dans `../../../RAPPORT-W16.md`.
