# Vérification indépendante de l'intégration de la vague A, maquette cliquable version 22 (vérification 3)

Vérificateur indépendant. Je n'ai rien corrigé, rien commité, rien poussé, rien publié. Je n'ai écrit que dans
`/tmp/claude-0/s/776445562285/scratchpad/verif-v22-3/` et dans ce fichier, avec une exception que je signale et que j'ai
réparée (section 9).

## Verdict

**Aucun défaut bloquant.** Six défauts non bloquants, listés en section 10. Aucun ne vient des corrections 2.

- La porte `porte-lot-w29.py` est à 0 de A à G.
- `controle-restauration.py` trouve 0 écart.
- Les essais relancés donnent 0 erreur. Leurs sorties sont identiques, fichier par fichier, à celles de la vérification 2.
- 45 parcours en navigateur depuis « Qui regarde » réussissent tous. Deux ont d'abord échoué par une faute de mon script, corrigée puis relancée (section 4.5).
- Les listes de publication sont exactes. `a-commiter-integration.txt` est exact : il est vide.
- Rien n'a été écrit hors des dossiers permis.

Depuis la vérification 2, l'intégration a changé 5 fichiers de `publie-tout` : `donnees/06.json`, `12.json`, `20.json`,
`essai.html` et `page.html`. Elle a aussi changé `moteur/assembler.py` et 5 décisions du moteur. Chacun de ces
changements a sa copie d'avant dans `sauvegardes-moteur/vague-a/avant-corrections-2/`. Je les ai tous essayés en navigateur.

## 1. Porte `porte-lot-w29.py`

Relancée sous `flock`, avec `--sortie` et `--empreintes` vers `verif-v22-3/porte/`.

- Résultat : A 0, B 0, C 0, D 0, E 0, reste 0, F 0, G 0, TOTAL 0, code de sortie 0.
- La sortie est identique à la sortie officielle `o-porte-lot-w29.txt` de 12:39:58.
- La copie des empreintes est identique au fichier officiel. Le fichier officiel n'a pas été touché.
- La porte elle-même n'a pas changé depuis la vérification 2 (sha256 `28ff9ea9…`).

## 2. `controle-restauration.py`

13 035 entrées, 0 écart, code de sortie 0. Le contrôle n'a pas changé (sha256 `a989876…`).

Répartition :

- 9 772 au même index ;
- 2 829 à un autre index ;
- 384 reprises par un lot postérieur ;
- 1 reprise par un fichier de liens ;
- 27 sur une page retirée ;
- 22 dont le bouton a disparu.

Face à la vérification 2, il n'y a que deux reprises de plus : « Fermer » et « Annuler » de
`N12.1-cloture-livre-police-etablissement`, maintenant W29 « affichage » (reprises W29 : 24).

## 3. Essais

Je les ai relancés sur des copies, avec mon propre serveur (port 8813), dans `verif-v22-3/essais/`.

| Essai | Résultat |
|---|---|
| `essai-tout.js` | code 0, aucune erreur ; `tout.txt` identique à la vérification 2 |
| `essai-fenetres.js` | code 0, aucune erreur (1 041 pages à fenêtre) ; sortie identique à la vérification 2 |
| `reagir/essai-menu.js` | code 0, 0 erreur JavaScript, sortie identique à la vérification 2. Les 8 délais dépassés sur « ⋯ » viennent de 8 pages des parties 04 et 19 (`N4.7-importer-des-clients-*` ×4, `E4.3-fiche-client-reprendre-l-identite`, `E19.11-clients-*` ×3). Chacune a une fenêtre ouverte (`role="dialog"`, `aria-modal`) qui couvre la liste : le clic sur « ⋯ » sous la fenêtre ne peut pas aboutir. Ce n'est pas une erreur |
| `reagir/essai-gestes.js` | code 0 : réagit 181, rien 118, introuvable 81, erreur 0 ; sortie identique à la vérification 2 |
| `reagir/essai-entete.js` | code 0, 0 erreur JavaScript ; sortie identique à la vérification 2 |
| `essai-liens-voile.js` (`essai.html` et `page.html`) | 266 liens essayés sur chacune (260 dans le voile, 6 dans la palette), 0 erreur ; sorties identiques à la vérification 2 |

## 4. La maquette assemblée (`maquette-cliquable/publie-tout`)

`publie-tout` compte 202 fichiers, soit 3 670 pages en 36 parties. Les sha256 de ses fichiers sont les mêmes au début et à la fin
de ma vérification (`sha-publie-tout-debut.txt`, `sha-publie-tout-fin.txt`).

### 4.1 Pages retirées

Il y a 16 pages retirées, sous 12 noms cherchés. On ne les trouve nulle part : ni dans les pages, ni dans les 166 autres fichiers
(`manifeste.json`, `fichiers.json`, `essai.html`, `page.html`, styles). J'ai compté 132 769 `a[href]` : 0 cassé, 0 vers une
page retirée.

### 4.2 Les 16 liens de `W29-liens.json`

Les 16 mènent à leur nouvelle cible. Les 5 liens des parties 08 et 12 sont marqués « Autre exemple ».

### 4.3 Boutons ôtés

- Sur les trois pages L3 et sur `2b:L3-lien-adresse-introuvable`, il reste deux « Modifier » au lieu de trois. Ils mènent à
  `2b:A3-…-v2` et à `2:L1-lien-etablissements`.
- `A-creation-etape-4` passe aussi de trois « Modifier » à deux, qui mènent à `A-creation-etape-1` et à `A-creation`.
- `B-equipe` n'a plus aucun `role="switch"` ni aucun « B-cocher ».

En navigateur, j'ai vérifié les parcours P13, P14, P19 et P20 et P10.

### 4.4 Rennes (`09-exemples:N9.8-ecran-rr-rennes-renovation-mobile-express-rrn-me`)

J'ai aligné tout le contenu de la v21 sur la v22 avec difflib. Voici ce que deviennent les 24 cibles « MTR » de la v21 :

- 9 mènent à une page de Rennes, toutes marquées « Autre exemple » :
  - E8.3 ;
  - E8.2 ;
  - E8.4, cinq fois : retenue échue deux fois, avoir de situation, facture de chantier deux fois ;
  - X9.8, deux fois.
- 15 sont « à dessiner » :
  - Facture d'achat ;
  - Les caisses ;
  - les cinq « Voir » : brouillon, devis deux fois, stock bas, caisses ;
  - les six tickets TK-RRN ;
  - Produits en stock bas ;
  - Carte microSD.
- 0 mène à Montreuil.
- « Caisse » est « à dessiner », dans le menu comme en raccourci.

En navigateur (P29), le tableau de bord de Rennes a 17 boutons « à dessiner » : les 15, plus « Caisse » dans le menu et dans le raccourci.
Les 17 portent `data-essai="manque"`. J'en ai cliqué trois : « Caisse » dans le menu, « Caisse » en raccourci et TK-RRN-2027-008192. Chacun donne la bulle « Cet écran n'est pas encore dessiné. » et reste sur la page.

Le tableau de bord a 11 liens de contenu vers une page, sans compter « Déconnexion ». J'ai cliqué les 11 : tous mènent à une page dont l'en-tête est
« RR Rennes · Rénovation MOBILE EXPRESS · RRN ». « Déconnexion » mène à `2b:C1-connexion-v2`, ce qui est juste.

Le menu de Rennes reste au compte de la page (règle 7), comme en v21 :

- « Factures » mène à `23:E23.6` (Montreuil) ;
- « Factures d'achat » mène à la facture reçue de Rennes, X9.8 ;
- le nom de l'établissement ramène au tableau de bord de Rennes.

J'ai cherché dans tout `publie-tout` une page de Rennes qui pourrait servir aux 15 boutons « à dessiner ». Il y en a environ 55 : partie 08, X9.8 et le tableau de bord.
Aucune ne montre une liste ou une fiche de devis, des brouillons, une caisse, « Les caisses », un ticket, un stock bas, la carte microSD
ou une nouvelle facture d'achat.

Le critère « les 24 cibles et Caisse mènent à Rennes » n'est donc pas rempli tel qu'il est écrit, comme à la vérification 2 (défaut 1).

### 4.5 Parcours en navigateur

Script : `verif-v22-3/parcours/parcours.js`, assemblé à partir de `aides.js.txt` et de `parcours-corps.js.txt`. Il tourne sous Playwright,
avec `chromium.launch()` sans option, sur mon serveur du port 8814, arrêté par son PID à la fin. Les sorties sont `o-parcours.txt` (P01 à P37), `o-parcours-reprise.txt`
(P28 et P29), `o-parcours-reprise2.txt` (P29) et `o-parcours-redessin.txt` (P38 à P45). Le fichier `resultats-parcours.json` est celui de la
dernière exécution.

Au premier passage, 35 parcours sur 37 ont réussi. Les deux échecs venaient de mon script, non de la maquette :

- P28 cherchait « Refuser » dans `main`, alors qu'il est dans la fenêtre ;
- P29 lisait le nom de l'établissement par une expression trop étroite, puis comptait « Déconnexion » parmi les liens de
  Rennes.

Après correction de mon script, P28 et P29 réussissent. **Au total, 45 parcours réussissent, avec 0 erreur JavaScript et 0 échec réseau.**

Tous partent de « Qui regarde ». Beaucoup gagnent ensuite leur première page par « Tous les écrans » (P18 à P20, P22 à P24, P26, P28 à P30, P32, P35 à P45) : ces pages n'ont pas de chemin de clic depuis un rôle, ou le chemin serait long.

| Parcours | Rôle | Ce que je vois |
|---|---|---|
| P01 | S. Haddad, Montreuil (r6) | Menu « Ventes » : Caisse, Clients, Devis, Factures, dans cet ordre ; aucun « Je vends moi-même ici » ; « Caisse » donne la bulle |
| P02 | r6 | E11.1 : raccourcis « Caisse », « Nouvelle facture », « Nouveau devis », « Facture d'achat » ; « Caisse » est le premier et donne la bulle ; « Nouvelle facture » mène à `06:E6.9` |
| P03 | r6 | Avoirs, Paiements, Les caisses, Clôtures de caisse, Caisse sécurisée : chaque page a Caisse en tête de Ventes et aucun « Je vends » |
| P04 | r6 | E-reporting : « Les totaux journaliers des ventes aux particuliers… », colonne « Journée », ni « par transaction » ni « Z de caisse » |
| P05 | r6 | Postes reconnus, puis « Retirer » vers `2c:PR1` |
| P06 | r6 | Menu « Factures » vers `23:E23.6` (Montreuil) ; Factures d'achat ; facture IR-2027-04418 signalée en doublon (X9.7) |
| P07 | r6 | Clients, Devis, Produits, Services, Coordonnées, Prix de vente, Relances : Caisse en tête de Ventes, à dessiner partout |
| P08 | r6, 390 px | Le bouton du menu ouvre le menu (300 px de large) ; Caisse en tête de Ventes, à dessiner |
| P09 | r6 | Livre de police ; le menu du compte s'ouvre sur place |
| P10 | L. Fontaine, administratrice (r7) | B-equipe : 0 interrupteur ; le propriétaire a « Tous les droits » ; pas de « Vous ne vendez pas ici » |
| P11 | R. Diallo, vendeur (r9) | F6.10 sans « Créer un avoir » ; menu sans Les caisses, Clôtures, Caisse sécurisée, Prix de vente, Relances ; « Ma caisse » marqué « Autre exemple » mène à `06:E6.6-ma-caisse-especes-a-part`, la bande dit « Écran dessiné pour T. Girard Vendeur · établissement Vincennes · Château » ; le rôle r9 est gardé |
| P12 | H. Perrin (r8) | E-reporting, Factures d'achat (E9.6), puis la facture reçue refusée (N9.4) |
| P13 | J. Morel (r2) | Création d'un établissement : étapes 1, 2 et 3 sur 3, sans « Votre vente » ; récapitulatif à deux « Modifier » ; « Retour » |
| P14 | S. Haddad, société (r1) | E8.8 en étape 2 sur 3, puis récapitulatif ; « Modifier » n° 1 vers `A-creation-etape-1`, n° 2 vers `A-creation` |
| P15 | r2 puis r1 | A-modification sans « Votre vente » ; N9.12 sans bouton « Équipe » |
| P16, P17 | r1, sur `essai.html` puis `page.html` | Livre de police de Nantes : « Clore » ouvre la fenêtre ; « Annuler » la ferme sur place (0 ouverte, 1 fermée) ; « Clore » la rouvre (même adresse, rôle r1 gardé) ; « Fermer » ferme ; « Clore » rouvre ; « Clore le livre » mène à `-apres` ; le retour du navigateur redonne la page de clôture avec sa fenêtre |
| P18 | Visiteur (v2) | La première page, A1, dit « Étape 1 sur 6 » (reste de la vague C, défaut 3) ; A2 en étape 2 sur 5 ; A3 v2 en étape 3 sur 5, sans « Votre vente » ; frise « Activité, Entreprise, Propriétaire, Établissements, Confirmation » ; A4 ; « recommencez la demande » ; « Retour » |
| P19 | v2 | L1 en étape 4 sur 5 ; L3 en étape 5 sur 5 avec deux « Modifier » (vers A3 v2 et L1) ; « Retour » ; « Confirmer et envoyer le courrier recommandé » vers V1, sans « Votre vente » |
| P20 | v2 | `2b:L3` adresse introuvable en étape 5 sur 5 avec deux « Modifier » ; L1 avec avertissement ; A2 en diffusion partielle (v2) en étape 2 sur 5, puis A3 v2 en étape 3 sur 5 |
| P21 | L. Fontaine, société (r3) | Impôts et taxes : « à partir des ventes de chaque journée » ; « Noter un dépôt », « Enregistrer le dépôt » ; jamais « Z de caisse » |
| P22 | r1 | E3.12, F10.12, F17.20-083 et F18.8 : « ventes de chaque journée », jamais « à partir des Z de caisse » |
| P23 | r3 | EM06, puis T1 (« vous aurez tous les droits dans la société et dans chacun de ses établissements, vente comprise »), puis T2 ; « Annuler » ramène à T1, « Accepter la propriété » mène à T3 |
| P24 | r3 puis r1 | T7 sans « Je vends » ; N4.13 « Transmettre la propriété » : fenêtre sans case de vente |
| P25 | r1 | Facture reçue : « Refuser » ouvre la fenêtre avec motif ; « Annuler » ; puis « Refuser la facture » mène à la facture refusée |
| P26 | r1 puis r6 | N9.4 « sans motif » : la fenêtre demande un motif et reste sur place ; X9.7, refus d'un doublon |
| P27 | r1 | Vérification, À faire, « Attribuer », « Annuler », « Ouvrir » vers N9.4 |
| P28 | r1 | Compte bancaire à confirmer : « Refuser » mène à `N20.3-refuser-le-compte-motif-obligatoire`, fenêtre du compte de Distrimobile France et non d'une facture ; « Annuler » ramène à la fiche ; même chose depuis `N20.3-confirmer-le-compte` ; « Refuser le compte » mène à `N20.3-compte-bancaire-refuse` |
| P29, P30 | r1 | Rennes (section 4.4) |
| P31 | r6 | Fournisseurs vers E4.7 (H. Perrin, « Autre exemple ») ; sa « Caisse » vers E6.1 |
| P32 | C. Ferrand (Lyon) | B-equipe : Caisse en tête de Ventes, à dessiner |
| P33 | r6 | Les caisses (N6.10) : « Fermer ma caisse » grisé |
| P34 | r1 | Intégrations, puis Établissements vers E23.9 |
| P35 | r1 | E12.6 et E12.1 sans « Je vends » |
| P36 | r1 | Lien vers la page affichée sans fenêtre fermée : la page reste la même, rien à redessiner, aucune erreur |
| P37 | r1 | N20.3 refus : deux fenêtres ouvertes ; voile sans geste d'affichage |
| P38 à P42 | r6 et r1, sur `essai.html` | Fenêtre fermée par le voile, puis lien vers la page affichée : la page se redessine et la fenêtre se rouvre, rôle gardé. Pages : `2c:PR4-retirer`, `07:E7.2-devis-retirer-le-lien-confirmation`, `12:E12.1-nouveau-rachat-achat`, `23:E23.3-facture-relancer-lien`, `21:N21.1-cloture-livre-police-etablissement` |
| P43 à P45 | r6, sur `page.html` | Même essai sur les trois premières pages : même résultat |

Pour P38 à P45, `scripts/auto_liens.py` a relevé les pages qui ont une fenêtre fermable sur place et un lien vers elles-mêmes. Il y en a 38
(`o-auto-liens.txt`). J'en ai essayé 5 en plus de N12.1.

J'ai regardé les captures P04, P16, P28 et P29 : elles montrent ce qu'en dit le tableau. Je les ai effacées ensuite.

### 4.6 Les 64 liens « Annuler », « Fermer », « × » qui mènent à une autre fenêtre

`scripts/fermer64.py` reprend le relevé de l'intégrateur : 64 liens sur 36 pages. Je les ai comparés à
`sauvegardes-moteur/vague-a/liens-effectifs-avant.json`, l'état d'avant la vague A : les 64 ont la même cible qu'en v21. Ce défaut est
donc antérieur à la vague A (défaut 4).

## 5. Listes de publication

J'ai recalculé les fichiers changés par leur sha256, face à `etat-publie-publie-tout.json` (`scripts/publier.py`, `o-publier.txt`).

- 41 fichiers ont changé ou sont nouveaux. 38 d'entre eux sont dans `a-publier-v22.json` ; ce sont tous ceux de `fichiers.json`.
  - La liste ne contient aucun fichier inchangé ni aucun fichier absent de `publie-tout`, et aucun doublon.
- Les 3 autres sont `page.html`, `essai.html` et `fichiers.json`, qui ne sont dans aucune liste :
  - `page.html` est la page de l'artefact et se publie comme page avec la dernière liste, comme le dit `integration-v22.md` ;
  - `essai.html` et `fichiers.json` ne sont pas dans l'état publié.
- Tailles :
  - liste entière : 38 fichiers, 47 592 128 octets ;
  - moitié 1 : 27 fichiers, 23 024 917 octets ;
  - moitié 2 : 11 fichiers, 24 567 211 octets, `manifeste.json` compris.
- Toutes les listes sont sous 60 Mo. Les deux moitiés sont disjointes et leur union est la liste entière.
- `donnees/06.json`, `12.json` et `20.json`, changés par les corrections 2, sont dans les listes. Les listes datent de 11:25 et n'avaient donc pas à changer, puisqu'elles
  ne donnent que des chemins. Les chiffres de `corrections-integration-2.md` (section 7) et de `integration-v22.md` sont
  les miens.
- 57 feuilles de style de l'état publié ne sont plus produites. Elles resteront en ligne sans être lues, comme le note `integration-v22.md`.

## 6. `a-commiter-integration.txt` et état de la maquette

- `a-commiter-integration.txt` fait 0 octet (09:57).
- Dans `/tmp/claude-0/s/776445562285/scratchpad/maquette`, HEAD est à `28b7ae5c` et la branche est `claude/sauvegarde-maquette-cahier`.
- `git --no-optional-locks status --porcelain` : aucun fichier suivi n'est modifié. Il y a 24 lignes de fichiers non suivis, aucune de l'intégration :
  - `en-cours/essai-factures-recues/` (31 fichiers du 13/12) : le prototype des factures reçues ;
  - `etudes/controles/__pycache__/` et `etudes/controles/cache/` (21/12) ;
  - `etudes/travail-en-cours/` : la copie de sauvegarde que refait `sauvegarder.sh` (son `LISEZMOI.md` le dit), mise à
    jour à 13:05.
- La liste vide est donc exacte et ne contient aucun fichier interdit.

## 7. Écritures hors des dossiers permis

- `plan-parties/`, `historique/` et `regles-w30/` : rien n'y a été écrit depuis 08:40.
- `notes/` : un seul fichier a changé, `notes/notes/REPRISE-2026-11-23.md` (13:05:50). C'est le commit `180155b1` de la branche
  `claude/pilotage-reprise`, « Reprise : question sur les pages refusées des onglets du dossier (W26) », fait par la session
  principale et non par l'intégration.
- Dans la maquette, aucun `depart-*`, `m01.js`, `piliqi-demo.html`, fichier de `maquette-et-cahier/maquette/` ni cahier n'a été écrit depuis 08:40.
- `/home/user/piliqiediteur` : `git status` est vide (HEAD `348f0bf0`, 07:41).
- Moteur, depuis 12:20 :
  - `assembler.py` a sa copie dans `avant-corrections-2/assembler.py` ;
  - les `w20.json` et `decisions.json` des parties 06, 12 et 20, ainsi que `_reliure.json`, sont dans `avant-corrections-2/moteur-donnees.tgz` ;
  - les fichiers de `parties/*/sortie/` sont produits par la chaîne.
- Les autres écritures vues pendant ma vérification (`etude-w20/lots/WB*.json` à 13:27, captures `reagir/captures/` de 12:45 à 12:53) sont celles
  de la vague B et des essais de l'intégrateur.

## 8. Changements depuis la vérification 2

Ils se limitent à ce que décrit `corrections-integration-2.md`.

- **Décisions** : 5 changements, comparés à `avant-corrections-2/moteur-donnees.tgz`.
  - 06 F6.10 #13 « Ma caisse » : de « à dessiner » à E6.6, « au plus proche » (W29).
  - 12 N12.1 #126 « Fermer » et #127 « Annuler » : de E12.1-nouveau-depot (W20n) à « affichage » (W29).
  - 20 N20.3 (deux pages) « Refuser » : de « hors » `X9.7-refuser-doublon` à `N20.3-refuser-le-compte-motif-obligatoire` (W29).
- **`assembler.py`** : un seul changement. Un lien vers la page affichée la redessine (`montrerPage`) si une fenêtre y a été
  fermée sur place ; sinon il ne fait rien.
  - Le redessin est prouvé par P16, P17 et P38 à P45, sur 6 pages et sur les deux entrées : la fenêtre se rouvre, le rôle est gardé, et le retour du navigateur marche (P16, P17).
  - P36 prouve que rien ne se passe quand aucune fenêtre n'est fermée.
  - P37 ne prouve rien : son voile n'a pas de geste d'affichage (`data-essai` vide), donc rien ne s'y est fermé.
- Les décisions des parties 13 et 24, `outils/classes.json` et `decisions.avant-reprise.json` sont identiques à leur copie.

## 9. Ce que j'ai écrit et effacé

- Une erreur de ma part : ma première exécution de `restauration_detail.py`, sans `-B`, a écrit
  `etude-w20/travail/W25/__pycache__/controle-restauration.cpython-313.pyc` (13:07:13). Je l'ai effacé aussitôt. Les trois
  autres `.pyc` de ce dossier datent du 21/12 et ne sont pas les miens. Ensuite, j'ai lancé tout Python avec `python3 -I -B`.
- J'ai effacé les 15 PNG des essais et les 12 JPEG des parcours, une fois regardés.
- J'ai arrêté mes deux serveurs par leur PID : 14856 sur le port 8813 (arrêté par `lancer.sh`) et 16535 sur le port 8814.
- Le disque avait 2,6 Go libres à la fin.

## 10. Défauts

Tous sont non bloquants. Aucun ne casse un lien, un essai, la porte ou le contrôle.

1. **Rennes : 9 cibles sur 24 seulement mènent à Rennes, et « Caisse » est à dessiner.**
   - Constat : 15 cibles, plus « Caisse » dans le menu et dans le raccourci, sont « à dessiner ». Aucune ne mène à Montreuil.
   - Pourquoi c'est non bloquant : aucune page de Rennes n'existe pour elles, et l'intégration ne dessine pas. `corrections-integration-1.md` et
     `corrections-integration-2.md` l'ont écarté pour cette vague, et `integration-v22.md` le note en décision de Claude.
   - Correction : dessiner dans une vague suivante les écrans de Rennes et les relier par
     `moteur/parties/09-exemples/decisions.json`. Il faut la caisse, « Les caisses », la liste des devis, les factures en brouillon, les fiches
     des tickets TK-RRN-2027-008187 à 008192, les produits en stock bas, la fiche « Carte microSD 128 Go » et la nouvelle facture d'achat.
     L'autre solution est que le coordinateur accepte « à dessiner » pour cette version.
2. **« Caisse » d'un propriétaire : 87 boutons « à dessiner »** (Montreuil 57, Lyon 17, Nantes 6, Rennes 3, Vincennes 3,
   Fort-de-France 1). Aucune caisse d'un propriétaire n'est dessinée. Correction : dessiner la caisse d'un propriétaire, puis relier ces 87 boutons.
   Sinon, le coordinateur choisit l'autre option que donne `integration-v22.md` : la caisse de H. Perrin, marquée « Autre exemple ».
3. **Restes des vagues B et C, encore à l'écran** (relus dans `publie-tout`, `o-restes.txt`).
   - « Je vends moi-même ici » sur deux pages : `24:E24.5-creation-derniere-etape-apres-la-validation` et `REF-13-menu-proprietaire-panneau-du-cabinet`.
   - « Votre vente » sur sept pages : A1 (trois états), A2 du cabinet (deux pages), `2:A3-inscription-proprietaire` et E24.5 « après ».
  - A1, première page que voit le visiteur, dit « Étape 1 sur 6 », puis A2 dit « Étape 2 sur 5 » (P18).
   - « à partir des Z de caisse » sur six pages : E3.13, F3.15, N17.10 de l'expert-comptable déclaré (trois pages) et F18.8-N17.10.
   - Ces pages sont rangées en vague B, en vague C ou en lot W28a, et notées dans les « Restes à dire » de `integration-v22.md`.
   - Correction : les redessiner dans leur vague.
4. **64 liens « Annuler », « Fermer » ou « × » de 36 pages mènent à une autre fenêtre.** Exemple : « Annuler » de
   `07:N7.4-noter-une-preuve` ouvre « Annuler la preuve ». Ces liens sont antérieurs à la vague A : les 64 ont la même cible qu'en v21
   (section 4.6). Correction : une passe de liens qui ferme chaque fenêtre sur place (règle 4), sauf quand la cible est la
   fenêtre du dessous.
5. **La bande de la page de Rennes dit « Écran dessiné pour S. Haddad · propriétaire · Montreuil ».**
   - Constat : la page `N9.8` est rangée sous le rôle r6. Quand on la regarde sous un autre rôle (P29, sous r1), la bande donne l'intitulé du rôle r6, qui
     nomme Montreuil, alors que la page montre Rennes.
   - Origine : antérieur à la vague A. Le diff complet de `sauvegardes-moteur/vague-a/moteur/assembler.py` (copie d'avant la
     vague A) contre `moteur/assembler.py` ne montre qu'un changement, le correctif du lien vers la page affichée (ligne 712). La bande et le rangement des pages par rôle n'ont pas changé.
   - Correction : donner à cette page un intitulé propre dans le cinquième champ de son entrée du manifeste (« qui »), par exemple
     « S. Haddad · propriétaire · Rennes ».

6. **`page.html` n'est dans aucune liste de publication.**
   - Constat : `page.html` a changé et porte le correctif des corrections 2 (« Clore » qui rouvre la fenêtre). Elle n'est ni dans `a-publier-v22.json` ni
     dans ses moitiés, parce qu'elle n'est pas dans `fichiers.json`.
   - Conséquence : publiée seule, la liste laisse en ligne l'ancienne page, et le correctif ne passe pas.
   - Correction : à la publication, envoyer `publie-tout/page.html` comme page de l'artefact, dans le même envoi que la dernière liste,
     comme le disent `integration-v22.md` et `corrections-integration-2.md`. Avec elle, l'envoi compte 39 fichiers et 47 654 363 octets.

Restent, déjà signalés et antérieurs à la vague A :

- les entrées du menu de Rennes mènent aux pages de Montreuil de S. Haddad (règle 7) ;
- « Équipe de l'établissement » de S. Haddad à Montreuil mène à une page de Vincennes ;
- les pages sans chemin de clic depuis un rôle (EM06 et sa suite, T7, L1, L3, V1, etc.) s'ouvrent par « Tous les écrans ».
