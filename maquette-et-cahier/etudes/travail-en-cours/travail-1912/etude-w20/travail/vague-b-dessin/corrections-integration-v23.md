# Corrections après la vérification de l'intégration de la vague B, version 23

Résultat : le seul bloquant (porte, section G à 23) n'est **pas corrigé** ; aucun travail permis ne peut le faire descendre
à 0. Porte : A à F à 0, « Reste à dessiner » 0, G à 23, code 1. Le critère « A à G à 0 » n'est pas tenu. La maquette
cliquable, les listes de publication et de commit ne changent pas. Rien n'est commité, poussé ni publié.

Sorties de cette reprise : `maquette-cliquable/essai-v23/reprise-corrections/`.

## Bloquant 1 : porte à 23 (section G) : écarté, à trancher par qui tient la porte

Cause, dans la porte elle-même (`verif/porte-vague-b.py`) :

- lignes 1543 et 1548 : toute entrée valide de `lots/WB-liens.json` entre dans « Reste à relier », sans lire le moteur ;
- lignes 1553 à 1557 : retirer l'entrée d'un écran nouveau dont la page de départ est dans le moteur fait un problème en B ;
- `LIENS` est un chemin fixe (ligne 78) : aucune option ne change la liste lue.

Aucun travail sur le moteur ne change donc G. Vider ou déformer `WB-liens.json`, changer les pages de départ des lots ou
toucher à la porte serait l'affaiblir : rien de cela n'est fait.

Preuves, relevées à cette reprise :

- porte relancée (`flock verif/porte.lock python3 -I`) : sortie identique à la précédente, code 1 ; sha256 36e6954c… avant
  et après ; les 23 lignes de G sont toutes des entrées « WB-liens » ;
- `integration/verif_wb_liens.py` (lecture seule) relancé, sortie identique à `o-verif-wb-liens-2.txt`
  (`reprise-corrections/verif-wb-liens.txt`) : 23 liens, 5 portés par leur page de départ, 18 sans geste sur elle
  (5 atteints par des gestes depuis une autre
  page ; 13 par « Tous les écrans » seulement, dont 4 liés entre écrans eux-mêmes non atteints).

À trancher :

1. La porte doit-elle cesser de compter un lien posé (5 entrées) ? Cela seul donne G à 18, pas à 0.
2. Les 18 états d'écran sans geste sur leur page de départ, dont 13 n'ont aujourd'hui que « Tous les écrans » comme
   accès : cet accès suffit-il, ou faut-il un bouton, donc des pages à redessiner ?

L'autre choix est d'accepter G à 23 tel quel.

## Non bloquants

| N° | Sort | Comment, ou pourquoi |
|---|---|---|
| 1 | fait | `fenetres` (1 054 pages, aucune erreur), `gestes` (181 réagissent, 118 rien, 81 introuvables, 0 erreur, comme avant) et `entete` (0 erreur JavaScript) rejoués sur l'assemblage actuel ; `publie-tout` identique avant et après. `tout` et `menu` y avaient été rejoués par la vérification. |
| 2 | écarté | 29 écrans à relier : boutons à ajouter aux pages, pas une ligne. |
| 3 | écarté | 20 boutons « à dessiner » et 2 « sans cible » : écrans à dessiner. |
| 4 | écarté | Les listes de la version 22 ne contiennent pas non plus la page (`index.html`, `page.html`) ; elle part avec la moitié 2 : publier par les deux moitiés. |
| 5 | écarté | `essai.html`, qui simule l'enveloppe de l'hébergeur et déclare l'encodage, est juste ; même assembleur que la version 22 en ligne. Changer la page obligerait à réassembler et à refaire la liste. À regarder en ligne à la publication. |
| 6 | écarté | Trois cibles à choisir et la chaîne à refaire, pas une ligne ; déjà ainsi en version 22. |
| 7 | écarté | Cible marquée « Autre exemple » : pas un défaut à corriger. |
| 8 | écarté | Aucune page « Factures de PILIQI » au compte de l'administratrice dans la partie 24 (l'inventaire n'a que celles de propriétaires) : écran à dessiner. |
| 9 | écarté | Lien à choisir et chaîne à refaire, pas une ligne. |
| 10 | écarté | Fichiers hors de l'intégration, dans des dossiers où rien ne s'écrit. |

## Inchangés (sha256)

| Fichier | Début du sha256 |
|---|---|
| `a-publier-v23.json` | ac8eb564d9f30084 |
| `a-publier-v23-1.json` | fdf3b8ea00063df7 |
| `a-publier-v23-2.json` | 35662e1ddeaca4d1 |
| `a-retirer-v23.json` | 7698b37add9f1875 |
| `a-commiter-integration.txt` | 3abe7341c78658e9 |
| `lots/WB-liens.json` | ae2d69dc9da68510 |

La chaîne n'est pas relancée : ni le moteur, ni les galeries, ni l'assemblage ne changent.
