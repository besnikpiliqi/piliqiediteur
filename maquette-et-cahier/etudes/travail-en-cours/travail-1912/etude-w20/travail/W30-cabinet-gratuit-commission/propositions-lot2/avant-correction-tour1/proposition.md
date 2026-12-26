# W30 · lot 2 · proposition de règles : le cabinet seulement avec ses clients liés, la fin du lien et le départ d'un cabinet

## Le sens du lot

1. Un cabinet d'expertise comptable ne travaille et ne facture dans PILIQI qu'avec ses clients liés : aucun dossier, aucune fiche client, aucune facture ni provision ne naît pour un client hors de PILIQI, que le cabinet gère et facture ailleurs. Le « dossier non lié » disparaît de toutes les règles où il se disait.
2. Un dossier n'a plus que deux états, « lié » et « au lien terminé ». Il naît seulement dans la transaction d'un lien (invitation acceptée avec « Votre comptable », demande acceptée, rattachement d'une déclaration), jamais à la main ; l'ancien dossier du même SIREN est relié et redevient « lié ». Le foyer fiscal d'un dirigeant se rattache au dossier d'un client lié et suit son lien.
3. Le cabinet invite par « Inviter un client » : SIREN, adresse e-mail, établissement de facturation, établissements et activités lus au seul répertoire Sirene, sans téléphone ni dossier. La page de l'invitation dit au client que le cabinet a PILIQI gratuit, hors la commission de ses propres paiements en ligne, et ce que coûte « Votre comptable », chaque prix lu au moment de l'affichage.
4. Garde « client lié » : dans un établissement du cabinet, une fiche client ne naît que « Depuis un dossier » lié, sans saisie à la main ni import, et toute nouvelle facture exige la fiche d'un dossier dont le lien n'a pas pris fin. Le serveur la relit sous verrou, la base la garantit, et le refus dit toujours la même phrase, sans rien révéler.
5. Le cabinet facture ses honoraires à ses seuls clients liés. Une facture tapée (débours, travail ponctuel) se fait sans lettre de mission signée dans PILIQI ; « Honoraires à facturer » et la provision demandent la lettre signée des deux côtés dans PILIQI. Une lettre papier se signe de nouveau dans « Mon cabinet » et se dépose comme pièce, sans valoir signature.
6. Un lien prend fin aussi par la résiliation de la société cliente, la résolution de son contrat pour impayé, la fin de son abonnement par l'éditeur, la clôture de son inscription, le refus de la mission et le départ du cabinet, chacun le jour où il prend effet. La suspension du client garde le lien ; la déclaration d'un expert-comptable hors de PILIQI continue en lecture dans une société résiliée.
7. À la fin du lien, le dossier passe « au lien terminé », en lecture seule, gardé dix ans, et aucune facture ne naît plus (version stricte, question E1). Les factures déjà émises restent corrigeables par avoir, payables et relançables. La provision non imputée se répartit, notée une fois : la part rendue par un avoir d'acompte, la part gardée pour le travail d'avant la fin, facturé hors de PILIQI ; un « À faire » suit ce qui reste jusqu'au solde.
8. La fin de la relation se note en deux choix (« La relation a pris fin le JJ/MM/AAAA » ou « La relation continue hors de PILIQI ») ; la vigilance anti-blanchiment se garde cinq ans après elle ou après le refus de la mission. La copie des échanges remise au client porte aussi les pièces que ses comptes y avaient jointes.
9. Un cabinet quitte PILIQI par « Quitter PILIQI », qui remplace pour lui « Résilier » : il voit ce qui reste à régler, ses liens durent jusqu'à la date d'effet, puis finissent tous, chaque client prévenu. Sa société passe en lecture seule, son export porte la vigilance de chaque dossier, et « Effacer maintenant » attend que chaque client ait reçu sa copie.
10. Deux fichiers naissent, `cabinets-suite.md` et `tables-de-la-base-suite.md`, `cabinets.md` et `tables-de-la-base.md` étant pleins ; quatre lois à relire (W30-9 à W30-12) vont dans `lois-a-relire-suite.md` ; chaque écran de ces règles attend son image acceptée.

## Comment lire ce document

- **84 entrées sur 29 fichiers.**
  - 73 lignes remplacées sur place, dont deux lignes du tableau de `CLAUDE.md` (l. 38 et 48) qui restent telles quelles et reçoivent, juste après elles, la ligne d'un fichier nouveau.
  - 9 lignes ajoutées à la fin d'un fichier : cinq dans `lois-a-relire-suite.md` (un titre et W30-9 à W30-12), deux dans `donnees-personnelles.md` (un titre et « Clients d'un cabinet »), une dans `production-comptable-du-cabinet.md` (« Fin du lien et honoraires ») et une dans `nouveau-piliqi.md` (écrans en attente d'image).
  - 2 fichiers nouveaux : `cabinets-suite.md` et `tables-de-la-base-suite.md`.
  - Aucune ligne n'est retirée ni ajoutée au milieu d'un fichier de `.claude/rules/` : chaque ligne « à retirer » est remplacée sur place par la règle qui la remplace.
- **Source.** Le fichier exact est `proposition.json`, dans le même dossier. Chaque « avant » y est la ligne de la copie des règles au commit `348f0bf0` (lot 1 de W30 compris), mot pour mot. Rien n'est encore écrit dans le dépôt.
- **Contrôle.** `python3 -I outils/controle.py proposition.json`, sans option de groupe, répond :

  ```
  AUCUNE ERREUR
  ```

  Il vérifie notamment chaque « avant », les tailles (toutes sous 40 000 caractères), qu'il ne reste ni dossier non lié, ni « Inviter sur PILIQI », ni « Nouveau dossier », ni lettre « signée hors de PILIQI », ni « Je vends moi-même », ni « trois mois offerts », ni lien qui continue dans une société résiliée, ni foyer fiscal tenu à part ; les marques, les dates, les codes de l'étude et les citations de l'éditeur ; chaque renvoi ; les lignes du tableau de `CLAUDE.md` des deux fichiers nouveaux.
- **Fusion des deux groupes.**
  - Le groupe G1 (cabinets et leur suite, invitation, fin du lien et départ, isolation, abonnements, inscription, tables de la base, `CLAUDE.md`, lois à relire) apporte 41 entrées. Le groupe G2 (équipe et dossiers, production, missions, échanges, conservation, données personnelles, place des documents, catalogue, paiements, documents de vente, demandes répétées, e-mails, facture électronique, déclaration de TVA, méthodes, tableau de bord, écrans, nouveau PILIQI) en apporte 43.
  - Les deux groupes ne touchent aucun fichier commun : aucune ligne n'avait deux entrées. Les entrées gardent l'ordre de leur groupe ; les deux lignes de fin de `donnees-personnelles.md` restent dans l'ordre titre, puis règle.
  - Quatre points où les besoins des deux groupes se rejoignent sont réglés dans les lignes qu'ils touchent. La raison de chaque ligne touchée le dit (« À la fusion : … ») :
    1. **Crédit après la fin du lien.** `equipe-du-cabinet.md` l. 72 (G2) ne permettait que le remboursement noté du crédit de la provision. `cabinets-suite.md`, `tables-de-la-base-suite.md` (G1) et « Fin du lien et honoraires » (G2) permettent l'imputation et le remboursement noté de tout crédit. La ligne 72 dit maintenant les deux.
    2. **Vigilance au départ ou à la révocation du cabinet.** La fin de la relation se note dans le dossier (`equipe-du-cabinet.md` l. 76, G2). Or le départ et la révocation mettent la société du cabinet en lecture seule au jour où ses liens finissent (G1 et G2) : personne ne pouvait plus la noter, et l'effacement de la vigilance par PILIQI « à son terme » (QW30-8) n'avait pas de date. `cabinets-suite.md` (« Départ d'un cabinet ») dit maintenant que la date de la fin du lien en tient lieu pour PILIQI ; la ligne 76 y renvoie ; l'option a de QW30-8 le dit aussi dans `questions-lot2.md` (copie d'avant dans `avant-fusion/`). `conservation-et-effacements.md` l. 34, qui donne l'échéance de cet effacement (« cinq ans après la fin de la relation avec le client ou le refus de la mission, notée dans le dossier »), renvoie déjà à « Équipe et dossiers du cabinet » : elle reste telle quelle, la date de la fin du lien y tenant lieu de la fin de la relation par la ligne 76.
    3. **Radiation de l'Ordre.** « Fin du lien et honoraires » (G2) ne met en lecture seule que la société d'un cabinet parti ou révoqué. Chez un cabinet radié, l'« À faire » de la provision ou du crédit naît donc. `cabinets-suite.md` dit que les gestes qui le ferment lui restent permis dans ses établissements. `cabinets.md` l. 35, qui ne laissait au cabinet qui n'est pas actif ou pas vérifié que la fin de ses liens et le retrait de ses invitations, ajoute « et faire sur ses factures les gestes permis le lien fini », avec son renvoi.
    4. **Écrans en attente d'image.** La ligne de fin de `nouveau-piliqi.md` (G2) nomme aussi l'avis du départ dans l'« À faire » du client, la note du refus de la mission, le dossier qui naît d'un lien, « Depuis un dossier » et « Effacer maintenant » d'un cabinet parti.
  - Les tests de `cabinets-suite.md` couvrent aussi les points 2 et 3.
  - Les trois points que G2 laissait à régler hors de son groupe (`notes-G2.md`) le sont : la fin de la relation au départ (point 2), la radiation (point 3), et le passage « Close » des lignes d'« Honoraires à facturer », que le déclencheur de `tables-de-la-base-suite.md` laisse déjà passer dans la transaction de la fin du lien. Aucune règle n'écrit encore les états d'une telle ligne : la contrainte de ces états nommera « Close » (voir « Tables et base », plus bas).
  - La fusion se refait par `travail/fusionner.py`, qui lit `proposition-G1.json` et `proposition-G2.json` sans les changer, et ce document par `travail/ecrire_proposition_md.py`.
- **Couverture.** `couverture-lot2.tsv` a 986 lignes, chacune avec son point ou sa raison : 676 lignes « laissée », chacune avec sa raison, et 310 lignes qui citent un ou plusieurs points du plan.
  - Chacun des 83 points du plan est cité et a son entrée. L'entrée en plus est le titre « Décisions de l'éditeur (suite) » de `donnees-personnelles.md` : sans lui, la règle « Clients d'un cabinet », ajoutée à la fin, se lirait dans la section des lectures permises hors portée.
  - Aucune ligne « laissée » ne vise une ligne que la proposition change, et chaque ligne changée est citée par la couverture.
  - La fusion ne touche que des lignes déjà changées par le lot (`cabinets.md` l. 35, `equipe-du-cabinet.md` l. 72 et 76, `cabinets-suite.md`, la fin de `nouveau-piliqi.md`).
- **Écarts au plan.** Ceux qui sont voulus sont dits dans la raison de chaque entrée et listés dans `notes-G1.md` et `notes-G2.md`. Les principaux :
  - « Aucune nouvelle fiche ni facture sans dossier lié » (`equipe-du-cabinet.md` l. 65) et « une fiche ne naît que du dossier d'un client lié » (`catalogue.md` l. 75) portent « décision de l'éditeur » : c'est sa décision, déjà marquée ainsi dans `cabinets.md` l. 26.
  - La marque de Claude n'est posée que sur la partie nouvelle d'une ligne, pour qu'une ligne restée décision de l'éditeur ne se lise pas comme une règle de Claude.
  - `equipe-du-cabinet.md` l. 63 : pour le rattachement d'une déclaration, l'établissement de facturation est le siège du cabinet s'il est ouvert, sinon « le plus ancien de ses établissements ouverts » ; un dossier relié dont l'établissement est fermé prend celui du nouveau lien.
  - `cabinets-suite.md` marque à part les causes nouvelles de la fin d'un lien ; la révocation de la société n'y est que rappelée, `cabinets.md` l. 95 la disant déjà.
  - `tables-de-la-base-suite.md` déclare lui-même l'index des factures encore dues et celui des acomptes au reste non imputé, par établissement, que « Vitesse et tables de totaux » n'a pas.
- **Codes cités dans les raisons.** Ils n'apparaissent jamais dans les règles, hors QW30-6 à QW30-10 et W30-9 à W30-12, qui y sont des renvois.
  - Points du plan, par fichier : `ab` abonnements, `af` abonnements-formules, `ca` catalogue, `cb` cabinets, `CL` CLAUDE.md, `co` conservation-et-effacements, `dp` donnees-personnelles, `dr` demandes-repetees, `dt` declaration-de-tva, `dv` documents-de-vente, `ek` ecrans, `em` emails-audit-fichiers, `eq` equipe-du-cabinet, `ex` echanges-cabinet-client, `fe` facture-electronique, `hc` cabinet-hors-des-etablissements, `ic` isolation-cabinets, `il` isolation-et-lectures, `iv` inscription-et-verification, `ls` lois-a-relire-suite, `me` methodes-du-cabinet, `mi` missions-du-cabinet, `np` nouveau-piliqi, `pa` paiements-et-avoirs, `pd` place-des-documents, `pr` production-comptable-du-cabinet, `td` tableau-de-bord ; `NEW-…` : fichier nouveau ; `-fin-` : ligne ajoutée à la fin.
  - K1 à K7 : options a de Claude sur la fin du lien, l'invitation, l'établissement de facturation, le départ, la fiche reliée au dossier et les honoraires après la fin (`decisions-de-claude.md`, qui prime sur les relevés).
  - Q8 à Q11 : options a de Claude sur la naissance du dossier, la fin du lien, le foyer fiscal et « déjà sur PILIQI ».
  - C1 à C23 : points de la critique de la partie cabinet ; E1, E3 et E4 : ses questions encore ouvertes (E2 relève du lot 1).
  - PO1 à PO15, N1 à N10, A1 à A55 et B1 à B13 du relevé des règles du cabinet ; A1, A2 et B1 à B13 de la critique du plan (dite « critique du plan ») ; § 2.1 à 2.9 : critique du relevé.
  - DROIT-a à DROIT-e : points de droit du plan (fin du lien et honoraires, résiliation, vigilance, départ, données personnelles).
  - QW30-6 à QW30-10 : questions nouvelles de ce lot, chacune avec son option a, appliquée en attendant la réponse ; QW30-1 à QW30-5 sont celles du lot 1.
  - W30-9 à W30-12 : lois à relire, dans `lois-a-relire-suite.md`.

## À signaler à l'éditeur

Les questions ouvertes sont plus bas (« Les questions »). Ces points-ci se lisent avec les règles proposées.

- **Honoraires après la fin du lien (E1).** La version stricte est écrite, conforme à votre décision : aucune facture après la fin du lien. Le cabinet facture hors de PILIQI le travail fait avant la fin et y déduit la part de la provision qu'il garde ; seule la part qui n'est pas due se rend (Code civil, art. 1302, à relire : W30-10). L'option d'une seule dernière facture, après la fin, des honoraires d'avant la fin n'est pas écrite : elle changerait votre décision.
- **Facture d'un client lié sans lettre signée dans PILIQI (QW30-10).** Une facture tapée (débours, travail ponctuel) est permise à tout client lié ; seuls « Honoraires à facturer » et la provision attendent la lettre signée des deux côtés dans PILIQI.
- **Lettre de mission papier (E3).** Le client la signe de nouveau dans « Mon cabinet » ; l'ancienne se dépose comme pièce, sans valoir signature, et aucun honoraire ne se propose avant la nouvelle signature.
- **Départ d'un cabinet (E4, QW30-7, QW30-8).** « Quitter PILIQI » remplace « Résilier », avec les mêmes gardes. Ce qui reste à régler se liste sans bloquer ; jusqu'à la date d'effet, le cabinet règle tout par les gestes ordinaires ; ensuite sa société est en lecture seule et le reste se règle hors de PILIQI. Son export porte la vigilance, qu'il garde lui-même cinq ans ; dans PILIQI, faute de fin de la relation notée, la date de la fin du lien en tient lieu (fusion, point 2), de même à la révocation du cabinet ; l'échéance de `conservation-et-effacements.md` l. 34 reste telle quelle et y mène par son renvoi.
- **Cabinet radié de l'Ordre.** Ses liens finissent, mais sa société n'est pas en lecture seule : il note la répartition de ses provisions et solde ses crédits comme tout cabinet dont un lien a pris fin ; `cabinets.md` l. 35 le dit par un renvoi (fusion, point 3).
- **Foyer fiscal (QW30-9).** Il se rattache au dossier d'un client lié dont le dirigeant est celui du foyer, suit son lien et passe en lecture seule à sa fin ; seul le propriétaire du cabinet le rattache à un autre dossier lié. Il n'a ni fiche ni facture.
- **Pièces de la société dans la copie des échanges (QW30-6).** La copie remise à la fin du lien les porte ; elle ne compte jamais dans la place, et les pièces de la société restent comptées par leur ligne d'envoi jusqu'à leur effacement.
- **Deux fichiers nouveaux.** `cabinets.md` aura 39 950 caractères après le lot (50 de marge) : toute nouvelle règle du cabinet ira dans `cabinets-suite.md`. `tables-de-la-base.md` (39 991) ne prend plus rien : `tables-de-la-base-suite.md` le continue.
- **Lois à relire (W30-9 à W30-12).** Code monétaire et financier (L. 561-5, L. 561-8, L. 561-12), Code civil (art. 1302 à 1302-3, 1352 à 1352-9), Code de commerce (L. 123-22), livre des procédures fiscales (L. 102 B, dont la version en vigueur au 01/01/2027 n'est pas encore lue), RGPD (art. 5, 14, 17 et 28) et décret n° 2012-432 (art. 156, 157, 158, 163 et 168), chacun à relire sur sa source officielle avant le lot qui le code (L47, L48, L69, L70, L80 et L83).
- **Laissé tel quel.** `isolation-cabinets.md` l. 21 garde « l'état de suspension ou de résiliation » d'une société pour une CA3 : une résiliation à venir existe tant que le lien dure. La recopie du SIREN corrigé dans les dossiers liés s'inscrit dans la lecture déjà permise de `isolation-cabinets.md` l. 77, sans ligne de plus.
- **Maquette.** Le dossier BNC du Dr A. K., « non lié » dans la maquette, devient un client lié ou ses écrans passent à un autre dossier BNC lié, à la vague C. Un établissement du cabinet n'a pas de devis (`cabinets.md` l. 100) : le bouton « Nouveau devis » de son établissement s'ôte.

## Tailles des fichiers touchés

| Fichier | Entrées | Avant (caractères) | Après (caractères) | Marge |
|---|---|---|---|---|
| `CLAUDE.md` | 4 | 23 362 | 24 187 | 15 813 |
| `.claude/rules/abonnements-formules.md` | 3 | 37 173 | 37 519 | 2 481 |
| `.claude/rules/abonnements.md` | 1 | 38 202 | 38 412 | 1 588 |
| `.claude/rules/cabinet-hors-des-etablissements.md` | 2 | 17 114 | 17 382 | 22 618 |
| `.claude/rules/cabinets-suite.md` | 1 | nouveau | 13 288 | 26 712 |
| `.claude/rules/cabinets.md` | 12 | 39 452 | 39 950 | 50 |
| `.claude/rules/catalogue.md` | 3 | 31 932 | 32 343 | 7 657 |
| `.claude/rules/conservation-et-effacements.md` | 1 | 13 849 | 13 971 | 26 029 |
| `.claude/rules/declaration-de-tva.md` | 1 | 25 385 | 25 167 | 14 833 |
| `.claude/rules/demandes-repetees.md` | 3 | 21 417 | 21 848 | 18 152 |
| `.claude/rules/documents-de-vente.md` | 1 | 32 790 | 32 999 | 7 001 |
| `.claude/rules/donnees-personnelles.md` | 3 | 18 952 | 20 298 | 19 702 |
| `.claude/rules/echanges-cabinet-client.md` | 1 | 9 886 | 10 047 | 29 953 |
| `.claude/rules/ecrans.md` | 1 | 35 636 | 35 662 | 4 338 |
| `.claude/rules/emails-audit-fichiers.md` | 1 | 34 115 | 34 139 | 5 861 |
| `.claude/rules/equipe-du-cabinet.md` | 12 | 25 610 | 29 432 | 10 568 |
| `.claude/rules/facture-electronique.md` | 1 | 36 126 | 36 214 | 3 786 |
| `.claude/rules/inscription-et-verification.md` | 1 | 16 004 | 16 029 | 23 971 |
| `.claude/rules/isolation-cabinets.md` | 8 | 30 488 | 32 580 | 7 420 |
| `.claude/rules/isolation-et-lectures.md` | 3 | 30 006 | 30 010 | 9 990 |
| `.claude/rules/lois-a-relire-suite.md` | 5 | 5 559 | 7 801 | 32 199 |
| `.claude/rules/methodes-du-cabinet.md` | 1 | 19 442 | 19 423 | 20 577 |
| `.claude/rules/missions-du-cabinet.md` | 2 | 20 088 | 20 350 | 19 650 |
| `.claude/rules/nouveau-piliqi.md` | 1 | 17 477 | 18 483 | 21 517 |
| `.claude/rules/paiements-et-avoirs.md` | 1 | 23 639 | 23 791 | 16 209 |
| `.claude/rules/place-des-documents.md` | 2 | 25 537 | 25 772 | 14 228 |
| `.claude/rules/production-comptable-du-cabinet.md` | 7 | 18 019 | 20 313 | 19 687 |
| `.claude/rules/tableau-de-bord.md` | 1 | 27 073 | 27 403 | 12 597 |
| `.claude/rules/tables-de-la-base-suite.md` | 1 | nouveau | 7 035 | 32 965 |

## Les changements, fichier par fichier

Pour chaque ligne, dans l'ordre :

1. **Ce qui change** : chaque passage retiré (−) et ajouté (+), avec les mots qui le précèdent.
2. **Avant** et **Après** : les deux lignes entières.
3. **Raison** : pourquoi la ligne change, avec la décision ou l'option suivie ; « À la fusion : … » dit ce que la fusion des deux groupes y a ajouté.

Pour un fichier nouveau, son contenu entier est donné. Le point du plan (`plan-lot2.json`) est noté entre crochets.

### `CLAUDE.md`

#### Ligne 38 [CL38]

**Ce qui change**

- la ligne reste telle quelle ; + la ligne du tableau ajoutée juste après elle (voir « Après »).

**Avant**

> | Tables de la base, suite de « Développement » : fiche de création de chaque table, niveaux, clés composées, unicités, contraintes de contrôle, index, sécurité au niveau des lignes (RLS), rôles et droits de la base, déclencheurs, ordre de création, tests de chaque table, champs remplissables des modèles | `tables-de-la-base.md` |

**Après**

> | Tables de la base, suite de « Développement » : fiche de création de chaque table, niveaux, clés composées, unicités, contraintes de contrôle, index, sécurité au niveau des lignes (RLS), rôles et droits de la base, déclencheurs, ordre de création, tests de chaque table, champs remplissables des modèles | `tables-de-la-base.md` |
> | Tables de la base, suite : fiche client d'un cabinet reliée à son dossier, garde « client lié », dossier au lien terminé, dossiers et invitations du cabinet, foyer fiscal rattaché, répartition d'une provision à la fin du lien, lectures de la fin du lien et du départ d'un cabinet | `tables-de-la-base-suite.md` |

**Raison** : Fichier nouveau tables-de-la-base-suite.md : sa ligne du tableau, juste après celle de tables-de-la-base.md, qui reste telle quelle (une ligne du tableau qui devient deux).

#### Ligne 48 [CL48]

**Ce qui change**

- la ligne reste telle quelle ; + la ligne du tableau ajoutée juste après elle (voir « Après »).

**Avant**

> | Cabinets d'expertise comptable et expert-comptable déclaré, PILIQI gratuit, sans condition ni limite, hors la commission de chaque paiement en ligne, ce que voit un cabinet (seules les fonctions qui lui servent, jamais de caisse) | `cabinets.md` |

**Après**

> | Cabinets d'expertise comptable et expert-comptable déclaré, PILIQI gratuit, sans condition ni limite, hors la commission de chaque paiement en ligne, ce que voit un cabinet (seules les fonctions qui lui servent, jamais de caisse) | `cabinets.md` |
> | Cabinets d'expertise comptable, suite : seulement ses clients liés et leur garde, invitation d'un client et sa page, causes, messages et effets de la fin d'un lien, départ d'un cabinet (« Quitter PILIQI »), tests | `cabinets-suite.md` |

**Raison** : Fichier nouveau cabinets-suite.md : sa ligne du tableau, juste après celle de cabinets.md (texte du lot 1), qui reste telle quelle (une ligne du tableau qui devient deux).

#### Ligne 98 [CL98]

**Ce qui change**

- après « …un établissement, où il facture ses » : − « honoraires, et qui suit ses clients » ; + « honoraires à ses seuls clients liés, et qui ne suit que ses clients liés, »

**Avant**

> - Logiciel indépendant (SaaS) vendu à des entreprises — sociétés ou entrepreneurs individuels, un SIREN chacune, appelées « sociétés » dans le logiciel — pour leurs établissements (un SIRET chacun), chacune du type choisi à son inscription, « Entreprise » ou « Cabinet d'expertise comptable », chaque établissement d'une entreprise avec les activités qu'il coche, celui d'un cabinet sans aucune : son créateur en est l'éditeur, il n'a ni société ni établissement. Un cabinet d'expertise comptable y est une société de type « Cabinet d'expertise comptable », qui a, comme toute société, au moins un établissement, où il facture ses honoraires, et qui suit ses clients sans jamais ouvrir leurs établissements (voir « Cabinets d'expertise comptable »).

**Après**

> - Logiciel indépendant (SaaS) vendu à des entreprises — sociétés ou entrepreneurs individuels, un SIREN chacune, appelées « sociétés » dans le logiciel — pour leurs établissements (un SIRET chacun), chacune du type choisi à son inscription, « Entreprise » ou « Cabinet d'expertise comptable », chaque établissement d'une entreprise avec les activités qu'il coche, celui d'un cabinet sans aucune : son créateur en est l'éditeur, il n'a ni société ni établissement. Un cabinet d'expertise comptable y est une société de type « Cabinet d'expertise comptable », qui a, comme toute société, au moins un établissement, où il facture ses honoraires à ses seuls clients liés, et qui ne suit que ses clients liés, sans jamais ouvrir leurs établissements (voir « Cabinets d'expertise comptable »).

**Raison** : Décision de l'éditeur : un cabinet ne travaille et ne facture qu'avec ses clients liés (B1) ; sommaire, sans marque.

#### Ligne 109 [CL109]

**Ce qui change**

- après « …les autorisations des autres comptes (`comptes-et-equipe.md`, » : − « `cabinets.md`). » ; + « `cabinets.md`) ; un cabinet ne travaille et ne facture dans PILIQI qu'avec ses clients liés par « Votre comptable » : aucun dossier, aucune fiche ni aucune facture ne naît pour un client hors de PILIQI (`cabinets-suite.md`, `equipe-du-cabinet.md`). »

**Avant**

> - Le propriétaire vend, facture et encaisse d'office dans chaque établissement de sa société, sans rien cocher (dans un cabinet, il y facture, sans caisse personnelle, son registre sécurisé et ses clôtures restant), et coche les autorisations des autres comptes (`comptes-et-equipe.md`, `cabinets.md`).

**Après**

> - Le propriétaire vend, facture et encaisse d'office dans chaque établissement de sa société, sans rien cocher (dans un cabinet, il y facture, sans caisse personnelle, son registre sécurisé et ses clôtures restant), et coche les autorisations des autres comptes (`comptes-et-equipe.md`, `cabinets.md`) ; un cabinet ne travaille et ne facture dans PILIQI qu'avec ses clients liés par « Votre comptable » : aucun dossier, aucune fiche ni aucune facture ne naît pour un client hors de PILIQI (`cabinets-suite.md`, `equipe-du-cabinet.md`).

**Raison** : C2, option a : le rappel « seulement ses clients liés » se fond dans la ligne du propriétaire, sans ajouter de ligne ; décision de l'éditeur ; rappel du sommaire, sans marque.

### `.claude/rules/abonnements-formules.md`

#### Ligne 28 [af28]

**Ce qui change**

- après « …jour où le retrait prend effet, » : − « le cabinet gardant son dossier, sans lien » ; + « son dossier chez le cabinet passant « au lien terminé » »

**Avant**

> - « Votre comptable » ajoute le cabinet lié ou l'expert-comptable déclaré, ce qu'il voit, choisi par la société, les échanges (messages, questions sur une pièce, demandes de documents, avis par la cloche et par e-mail, « À faire », copie à la fin du lien) et « Mon cabinet » (livrables, échéances, lettre de mission) ; sans elle, ni lien ni déclaration : la société donne à son comptable ses documents et ses écritures exportés, et déclare sa TVA elle-même ; avec elle, ce que le comptable lit ou fait suit les autres fonctions prises (ci-dessous, « Liens entre les fonctions ») ; une société qui la retire voit son lien ou sa déclaration finir le jour où le retrait prend effet, le cabinet gardant son dossier, sans lien ; une société invitée par son cabinet a « Votre comptable » cochée d'office sur la page de son invitation ; si elle la décoche, elle est validée sans lien, son invitation « En attente », sans expiration, le cabinet la voyant « En attente », sans la raison, jusqu'à ce qu'elle ajoute « Votre comptable », qui fait naître le lien, ou que l'invitation prenne fin (voir « Cabinets d'expertise comptable », « Sur la page de son invitation ») (décision de l'éditeur, précisée par Claude, option recommandée).

**Après**

> - « Votre comptable » ajoute le cabinet lié ou l'expert-comptable déclaré, ce qu'il voit, choisi par la société, les échanges (messages, questions sur une pièce, demandes de documents, avis par la cloche et par e-mail, « À faire », copie à la fin du lien) et « Mon cabinet » (livrables, échéances, lettre de mission) ; sans elle, ni lien ni déclaration : la société donne à son comptable ses documents et ses écritures exportés, et déclare sa TVA elle-même ; avec elle, ce que le comptable lit ou fait suit les autres fonctions prises (ci-dessous, « Liens entre les fonctions ») ; une société qui la retire voit son lien ou sa déclaration finir le jour où le retrait prend effet, son dossier chez le cabinet passant « au lien terminé » ; une société invitée par son cabinet a « Votre comptable » cochée d'office sur la page de son invitation ; si elle la décoche, elle est validée sans lien, son invitation « En attente », sans expiration, le cabinet la voyant « En attente », sans la raison, jusqu'à ce qu'elle ajoute « Votre comptable », qui fait naître le lien, ou que l'invitation prenne fin (voir « Cabinets d'expertise comptable », « Sur la page de son invitation ») (décision de l'éditeur, précisée par Claude, option recommandée).

**Raison** : Point af28 laissé par le lot 1 : décision de l'éditeur, option A (un dossier naît d'un lien et passe « au lien terminé » à sa fin) ; A49, C33 du relevé général ; le reste de la ligne (invitation « En attente ») et sa marque ne changent pas.

#### Ligne 29 [af29]

**Ce qui change**

- après « …résiliation ne retirent aucune fonction : » : + « dans une société suspendue, »
- après « …hors des établissements de son client » : + « ») ; la résiliation, le jour où elle prend effet, met fin au lien, la déclaration continuant en lecture (voir `cabinets-suite.md`, « Causes de la fin d'un lien »

**Avant**

> - La suspension et la résiliation ne retirent aucune fonction : le lien ou la déclaration qui dure continue en lecture (voir « Le cabinet hors des établissements de son client ») ; une société résiliée ne déclare plus, ne désigne plus et n'accepte plus de demande ; une société sans « Votre comptable » qui veut désigner un cabinet voit « « Votre comptable » n'est pas dans votre abonnement. », le propriétaire y voyant « Ajouter cette fonction » ; une demande de rattachement qu'elle reçoit propose « Ajouter « Votre comptable » et accepter », un seul geste (voir « Cabinets d'expertise comptable », « Une demande de rattachement reçue ») ; la demande reste ouverte pendant son délai (décision de Claude, option recommandée).

**Après**

> - La suspension et la résiliation ne retirent aucune fonction : dans une société suspendue, le lien ou la déclaration qui dure continue en lecture (voir « Le cabinet hors des établissements de son client ») ; la résiliation, le jour où elle prend effet, met fin au lien, la déclaration continuant en lecture (voir `cabinets-suite.md`, « Causes de la fin d'un lien ») ; une société résiliée ne déclare plus, ne désigne plus et n'accepte plus de demande ; une société sans « Votre comptable » qui veut désigner un cabinet voit « « Votre comptable » n'est pas dans votre abonnement. », le propriétaire y voyant « Ajouter cette fonction » ; une demande de rattachement qu'elle reçoit propose « Ajouter « Votre comptable » et accepter », un seul geste (voir « Cabinets d'expertise comptable », « Une demande de rattachement reçue ») ; la demande reste ouverte pendant son délai (décision de Claude, option recommandée).

**Raison** : K1, option a : la résiliation d'une société met fin au lien le jour où elle prend effet, la déclaration d'un expert-comptable hors de PILIQI continuant en lecture ; la marque de la ligne, décision de Claude, option recommandée, couvre l'ajout.

#### Ligne 46 [af46]

**Ce qui change**

- après « …revivre ni lien, ni déclaration, ni » : − « tenue » ; + « tenue, et réactiver une société résiliée ne fait revivre aucun lien »
- après « …ou d'une déclaration, relie le dossier » : − « existant du cabinet » ; + « au lien terminé de ce SIREN dans le cabinet, s'il en a un, qui redevient « lié » avec son historique, »

**Avant**

> - Reprendre « Votre comptable » ou « Comptabilité » ne fait revivre ni lien, ni déclaration, ni tenue : un nouveau lien naît d'une invitation, d'une demande ou d'une déclaration, relie le dossier existant du cabinet et part de pièces « À traiter », hors celles des exercices clos ; un exercice passé « Tenue hors de PILIQI » par le retrait le reste jusqu'à sa clôture (décision de Claude, option recommandée).

**Après**

> - Reprendre « Votre comptable » ou « Comptabilité » ne fait revivre ni lien, ni déclaration, ni tenue, et réactiver une société résiliée ne fait revivre aucun lien : un nouveau lien naît d'une invitation, d'une demande ou d'une déclaration, relie le dossier au lien terminé de ce SIREN dans le cabinet, s'il en a un, qui redevient « lié » avec son historique, et part de pièces « À traiter », hors celles des exercices clos ; un exercice passé « Tenue hors de PILIQI » par le retrait le reste jusqu'à sa clôture (décision de Claude, option recommandée).

**Raison** : A50, PO10 a, C9 a : la réactivation d'une société résiliée ne fait revivre aucun lien, et le nouveau lien relie le dossier au lien terminé du même SIREN (equipe-du-cabinet.md, point eq61). La réactivation ne vise que le lien : la déclaration continue en lecture dans une société résiliée (K1), elle n'a donc pas à revivre. La marque de la ligne, décision de Claude, option recommandée, couvre l'ajout.

### `.claude/rules/abonnements.md`

#### Ligne 78 [ab78] — questions : E4

**Ce qui change**

- après « …qu'une fois la résiliation prise effet » : − « (décision » ; + « ; pour un cabinet, le geste s'appelle « Quitter PILIQI » et met fin à tous ses liens (voir `cabinets-suite.md`, « Départ d'un cabinet ») (« Quitter PILIQI » : décision de Claude, option recommandée ; le reste : décision »

**Avant**

>   - La société résilie à tout moment, en ligne, sans frais ni préavis : le propriétaire seul, la double authentification redemandée, le nom de la société retapé ; payée chaque mois, la résiliation prend effet à la fin du jour qu'il choisit, aujourd'hui ou plus tard, les jours comptés s'arrêtant ce jour-là, et la dernière facture part le 1er du mois suivant ; payée à l'année, elle prend effet à la fin de l'année payée, tout restant ouvert jusque-là, ou plus tôt, au jour qu'il choisit, sans remboursement des jours qui restent ; une résiliation à venir s'annule jusqu'à sa date ; un e-mail la confirme, avec la date de fin et ses effets ; l'export complet se demande à tout moment ; le départ (« Effacer maintenant » ou « Garder jusqu'aux délais légaux », voir « Données personnelles », « Départ ») ne s'ouvre qu'une fois la résiliation prise effet (décision de l'éditeur, précisée par Claude, option recommandée).

**Après**

>   - La société résilie à tout moment, en ligne, sans frais ni préavis : le propriétaire seul, la double authentification redemandée, le nom de la société retapé ; payée chaque mois, la résiliation prend effet à la fin du jour qu'il choisit, aujourd'hui ou plus tard, les jours comptés s'arrêtant ce jour-là, et la dernière facture part le 1er du mois suivant ; payée à l'année, elle prend effet à la fin de l'année payée, tout restant ouvert jusque-là, ou plus tôt, au jour qu'il choisit, sans remboursement des jours qui restent ; une résiliation à venir s'annule jusqu'à sa date ; un e-mail la confirme, avec la date de fin et ses effets ; l'export complet se demande à tout moment ; le départ (« Effacer maintenant » ou « Garder jusqu'aux délais légaux », voir « Données personnelles », « Départ ») ne s'ouvre qu'une fois la résiliation prise effet ; pour un cabinet, le geste s'appelle « Quitter PILIQI » et met fin à tous ses liens (voir `cabinets-suite.md`, « Départ d'un cabinet ») (« Quitter PILIQI » : décision de Claude, option recommandée ; le reste : décision de l'éditeur, précisée par Claude, option recommandée).

**Raison** : K5 et E4, option a appliquée en attendant la réponse : pour un cabinet, sans prix ni moyen de paiement, « Résilier » devient « Quitter PILIQI », qui met fin à tous ses liens ; une seule marque partagée, la partie nouvelle étant de Claude et le reste gardant sa marque de l'éditeur.

### `.claude/rules/cabinet-hors-des-etablissements.md`

#### Ligne 33 [hc33]

**Ce qui change**

- après « …questions continuent dans une société suspendue » : − « ou » ; + « et, pour la seule déclaration, dans une société »
- après « …bandeau disant son état (décision de » : − « Claude). » ; + « Claude) ; la résiliation de la société met fin à son lien le jour où elle prend effet (voir `cabinets-suite.md`, « Causes de la fin d'un lien ») (décision de Claude, option recommandée). »

**Avant**

>     - Tant que le lien ou la déclaration dure, la lecture, le suivi et les questions continuent dans une société suspendue ou résiliée, un bandeau disant son état (décision de Claude).

**Après**

>     - Tant que le lien ou la déclaration dure, la lecture, le suivi et les questions continuent dans une société suspendue et, pour la seule déclaration, dans une société résiliée, un bandeau disant son état (décision de Claude) ; la résiliation de la société met fin à son lien le jour où elle prend effet (voir `cabinets-suite.md`, « Causes de la fin d'un lien ») (décision de Claude, option recommandée).

**Raison** : K1, option a de Claude : la résiliation d'une société cliente met fin au lien le jour où elle prend effet ; la suspension garde le lien en lecture ; la déclaration d'un expert-comptable hors de PILIQI continue en lecture dans une société résiliée. Le bandeau reste attaché à la société suspendue ou résiliée, la marque existante reste, la partie nouvelle porte sa marque.

#### Ligne 40 [hc40]

**Ce qui change**

- après « …la comptabilité de ses dossiers : » : − « dossiers non liés et »
- après « …« Tenue par mon cabinet » » : − « d'un client lié » ; + « de ses clients liés, gardés en lecture seule quand le dossier est au lien terminé »

**Avant**

>     - En « Tenue dans PILIQI », les écritures que le cabinet passe sont celles de la société, dans sa comptabilité (`comptabilite.md`), jamais une production du cabinet ; la production comptable du cabinet est la comptabilité de ses dossiers : dossiers non liés et exercices « Tenue par mon cabinet » d'un client lié (décision de Claude).

**Après**

>     - En « Tenue dans PILIQI », les écritures que le cabinet passe sont celles de la société, dans sa comptabilité (`comptabilite.md`), jamais une production du cabinet ; la production comptable du cabinet est la comptabilité de ses dossiers : exercices « Tenue par mon cabinet » de ses clients liés, gardés en lecture seule quand le dossier est au lien terminé (décision de Claude).

**Raison** : Décision de l'éditeur, option A : plus de dossier « non lié » (A32) ; un dossier au lien terminé est en lecture seule (Q9, equipe-du-cabinet.md, point eq72).

### `.claude/rules/cabinets-suite.md`

#### Fichier nouveau [NEW-cabinets-suite] — questions : QW30-7, QW30-8, QW30-10, E1, E4

En-tête (clé `paths`) :

```yaml
---
paths:
  - "app/Domain/Cabinets/**"
  - "app/Filament/Cabinet/**"
  - "tests/Feature/Cabinets/**"
  - "**/*{Cabinet,ExpertComptable,Comptable,Ordre,Invitation,Rattachement,Dossier,Qualite,Vigilance,Signataire}*"
  - "**/*{Cabinet,ExpertComptable,Comptable,Ordre,Invitation,Rattachement,Dossier,Qualite,Vigilance,Signataire}*/**"
---
```

Contenu :

> # Cabinets d'expertise comptable, suite
>
> Suite de « Cabinets d'expertise comptable » (`cabinets.md`), mise à part pour rester sous 40 000 caractères : ses règles sont de celles-là, avec la même priorité ; une nouvelle décision de ce thème s'écrit ici, à la place de celle qu'elle change.
>
> ## Seulement ses clients liés
>
> - Un cabinet ne travaille et ne facture dans PILIQI qu'avec ses clients liés : aucun dossier, aucune fiche client, aucune facture ni aucune provision ne naît pour un client hors de PILIQI (décision de l'éditeur).
> - Un client lié est une société dont le lien avec le cabinet, né par « Votre comptable » ou du rattachement d'une déclaration, n'a pas pris fin ; un client suspendu reste lié et se facture, seule la fin du lien l'empêche ; d'un ancien client restent au cabinet son dossier au lien terminé, sa fiche et ses factures déjà émises (voir « Équipe et dossiers du cabinet ») (décision de Claude, option recommandée).
> - Le moteur de vente d'un établissement du cabinet n'encaisse que les factures du cabinet, jamais pour le compte d'un client (décision de Claude, option recommandée).
> - Garde « client lié » : dans un établissement d'un cabinet, toute nouvelle fiche client exige un dossier dont le lien n'a pas pris fin, et toute nouvelle facture, quel que soit son chemin (« Honoraires à facturer », facture tapée, facture ou reçu d'acompte de la provision), une fiche reliée à un tel dossier ; la fiche naît seulement par « Depuis un dossier », sans saisie à la main ni import (décision de Claude, option recommandée).
> - Un dossier lié a sa fiche et ses factures tapées sans lettre de mission signée dans PILIQI ; seuls « Honoraires à facturer » et la provision demandent la lettre signée des deux côtés dans PILIQI (décision de Claude, option recommandée, QW30-10).
> - Le serveur relit la garde dans la transaction de l'écriture, la ligne du lien verrouillée en partage, par la seule lecture que permet `isolation-cabinets.md`, et la base la garantit (voir « Tables de la base, suite ») ; la garde ne lit que les dossiers et les liens du cabinet, jamais une société inscrite (décision de Claude, option recommandée).
> - Le refus de la garde dit toujours « Seul un client lié à votre cabinet a une fiche et des factures ici. », quel que soit le motif (pas de dossier, lien fini, SIREN inscrit ou non, SIREN d'un cabinet), sans nommer la société ni son état (décision de Claude, option recommandée).
> - Restent permis, même le lien fini, y compris au cabinet radié de l'Ordre ou qui n'est plus vérifié, tant que sa société n'est pas en lecture seule : sur une facture déjà émise, l'avoir, le paiement noté, le lien de paiement et la relance ; sur une provision non imputée, la note de sa répartition et l'avoir d'acompte de la part rendue ; sur un crédit, son imputation et son remboursement noté (voir « Production comptable du cabinet ») (décision de Claude, option recommandée).
>
> ## Invitation d'un client
>
> - La fenêtre « Inviter un client » demande le SIREN, l'adresse e-mail à laquelle part le lien, l'établissement de facturation du cabinet, proposé d'office quand le cabinet n'en a qu'un, et les établissements et leurs activités, choisis dans la liste lue au seul répertoire Sirene, puis redemande le mot de passe ; elle est la même que le SIREN soit inscrit ou non et ne demande aucun téléphone (décision de Claude, option recommandée).
> - Son aide dit qu'une invitation refusée, retirée ou expirée ne laisse aucun dossier, et que la vigilance déjà faite reste alors au cabinet, qui la garde lui-même cinq ans (décision de Claude, option recommandée).
> - La liste des invitations montre les invitations ouvertes et « En attente », sans dossier ; aucun dossier ne se crée à la main : un dossier naît seulement dans la transaction d'un lien (voir « Équipe et dossiers du cabinet ») (décision de Claude, option recommandée).
> - Une invitation ouverte d'un SIREN qui s'inscrit lui-même avant de l'accepter devient, à la validation de la société, une demande de rattachement, comme si le SIREN était inscrit à l'envoi, sans les établissements choisis par le cabinet ; l'établissement de facturation choisi reste à l'invitation (décision de Claude, option recommandée).
> - Au-dessus du bouton de la page de l'invitation, un texte informe le client : « [Cabinet] utilise PILIQI gratuitement, hors une commission de [prix] HT sur chacun de ses propres paiements en ligne, et ne reçoit rien de l'éditeur pour vous inviter. Vous payez votre abonnement, dont « Votre comptable » ([prix] HT par mois). Vous pouvez refuser. Si vous retirez « Votre comptable » ou changez de cabinet, vous gardez votre compte et vos données. » ; chaque prix est lu au moment de l'affichage, jamais écrit dans le code (voir « Commission du paiement en ligne », « Annonce ») (décision de Claude, option recommandée).
>
> ## Causes de la fin d'un lien
>
> - Un lien prend fin par le geste du propriétaire du client ou de celui du cabinet, le lien ou la déclaration d'un autre cabinet, le retrait de « Votre comptable » (voir « Abonnements · forfait et fonctions »), la clôture de l'inscription d'une société non validée, la révocation de la société, la révocation ou la radiation du cabinet (voir `cabinets.md`), le refus de la mission, le départ du cabinet (ci-dessous), et la résiliation de la société cliente, la résolution de son contrat pour impayé et la fin de son abonnement par l'éditeur sans faute de sa part (voir « Abonnements »), chacune le jour où elle prend effet, dans la transaction de la tâche qui l'applique, comme le retrait de la fonction (résiliation, résolution, fin par l'éditeur, clôture de l'inscription, refus de la mission et départ : décision de Claude, option recommandée ; les autres causes : voir leur règle).
> - La résiliation, la résolution du contrat, la fin de l'abonnement par l'éditeur et la clôture de l'inscription de la société cliente ont, comme sa révocation (voir `cabinets.md`), les effets d'une fin décidée du côté du client ; le message au cabinet suit la puce ci-dessous (décision de Claude, option recommandée).
> - Le refus de la mission, noté dans le dossier par le propriétaire ou le signataire du cabinet, met fin au lien : le dossier passe « au lien terminé » et les cinq ans de la vigilance partent de la date du refus (décision de Claude, option recommandée).
> - Dans une société cliente suspendue, pour impayé ou par l'éditeur, le lien dure, la lecture, le suivi et les questions continuant, un bandeau disant son état (voir « Le cabinet hors des établissements de son client ») ; la déclaration d'un expert-comptable hors de PILIQI n'est pas un lien et continue en lecture dans une société résiliée (décision de Claude, option recommandée).
> - Le propriétaire du cabinet reçoit le message « à l'initiative du client » (voir `cabinets.md`, « À toute fin d'un lien décidée du côté du client ») pour le geste du propriétaire du client, le retrait de « Votre comptable », la résiliation que la société a demandée et le lien ou la déclaration d'un autre cabinet ; il reçoit « Le lien avec [dénomination] (SIREN [SIREN]) a pris fin le JJ/MM/AAAA. » pour la révocation de la société, la résolution de son contrat pour impayé, la fin de son abonnement par l'éditeur sans faute de sa part et la clôture de l'inscription d'une société non validée (décision de Claude, option recommandée).
>
> ## Effets de la fin d'un lien
>
> - À la fin d'un lien, le dossier passe « au lien terminé », la fin de la relation se note et la vigilance se garde (voir « Équipe et dossiers du cabinet ») ; les honoraires, la provision et le crédit suivent « Production comptable du cabinet » ; la société reçoit la copie de ses échanges (voir « Échanges entre le comptable et la société ») ; ni la réactivation d'une société résiliée ni la reprise de « Votre comptable » ne fait revivre un lien (décision de Claude, option recommandée).
>
> ## Départ d'un cabinet
>
> - Un cabinet quitte PILIQI par « Quitter PILIQI », qui remplace pour lui « Résilier », avec les gardes de la résiliation : son propriétaire seul, la double authentification redemandée, le nom du cabinet retapé ; le départ prend effet à la fin du jour choisi, aujourd'hui ou plus tard, s'annule jusque-là, et l'export complet se demande à tout moment (décision de Claude, option recommandée).
> - Avant la confirmation, et dans l'e-mail qui la confirme, PILIQI liste sans bloquer le départ les provisions non imputées, les crédits de clients, les factures encore dues et les invitations et demandes ouvertes, chacun lu sur son index (voir « Tables de la base, suite ») (décision de Claude, option recommandée, QW30-7).
> - Jusqu'à la date d'effet, les liens durent : le cabinet facture et impute ses provisions, ou les constate par un avoir d'acompte, et impute ou rembourse les crédits, par les gestes ordinaires ; au jour où le départ prend effet, sa société passe en lecture seule et ce qui reste se règle hors de PILIQI, sans note de répartition ni « À faire » (décision de Claude, option recommandée, QW30-7).
> - L'export complet porte la vigilance de chaque dossier, avec ses dates, que le cabinet garde lui-même cinq ans après la fin de la relation ou le refus de la mission (CMF, L. 561-12) ; au départ comme à la révocation du cabinet, qui met sa société en lecture seule, la date où le lien prend fin tient lieu, pour l'effacement de la vigilance que garde PILIQI, de la fin de la relation que personne n'a notée (voir « Équipe et dossiers du cabinet ») (décision de Claude, option recommandée, QW30-8).
> - Au jour où le départ prend effet, dans la transaction de la tâche qui l'applique, chaque lien finit avec les effets d'une fin décidée du côté du cabinet, chaque invitation et demande ouverte passe « Close », et le propriétaire de chaque client lit dans son « À faire » et par e-mail « Votre cabinet [dénomination] a quitté PILIQI : votre lien avec lui a pris fin le JJ/MM/AAAA. Vous gardez vos pièces, votre comptabilité tenue dans PILIQI, les livrables remis et les CA3 déposées pour vous. » (décret n° 2012-432, art. 156) (décision de Claude, option recommandée).
> - Après son effet, la société du cabinet est « Résiliée », en lecture seule comme toute société résiliée ; « Effacer maintenant » ne s'ouvre qu'une fois toutes les copies de fin de lien remises (voir « Données personnelles », « Départ »), et un cabinet réactivé ne retrouve aucun lien (décret n° 2012-432, art. 163, dernier alinéa ; RGPD, art. 28, § 3, g) (décision de Claude, option recommandée).
>
> ## Tests
>
> - Chaque règle de ce fichier a ses tests ciblés (décision de Claude, option recommandée) :
>   - chaque cause de la fin d'un lien et son message, la résolution pour impayé, la fin de l'abonnement par l'éditeur et le refus de la mission compris ;
>   - la garde « client lié » : fiche et facture permises pour un client lié, suspendu compris, et refusées sans dossier, lien fini, SIREN inscrit, non inscrit ou d'un cabinet, toujours avec le même message ; « Nouveau client » d'un établissement du cabinet sans saisie à la main ni import ; une fiche et une facture tapée d'un dossier lié sans lettre signée, « Honoraires à facturer » et la provision refusés sans elle ;
>   - la répartition d'une provision non imputée : part rendue et part gardée dont la somme égale le reste, refus d'une somme différente d'un centime de part et d'autre, d'une part négative et d'une seconde note ; avoir d'acompte de la part rendue ; crédit imputé ou remboursé ; « À faire » fermé quand tout est noté et le crédit soldé, ouvert tant qu'il reste un centime ;
>   - l'invitation d'un SIREN qui s'inscrit avant de l'accepter, devenue demande de rattachement, et la page de l'invitation, chaque prix lu au moment de l'affichage ;
>   - les limites du jour d'effet d'une résiliation et d'un départ : dernier instant du jour et premier du lendemain, en instants UTC, au calendrier du siège ;
>   - le départ : sa liste, son annulation avant la date d'effet, chaque lien fini, chaque invitation et demande « Close », chaque client prévenu ; le départ ou la révocation du cabinet avec une provision non imputée, sans note ni « À faire », la liste du départ la montrant avant ; après le départ ou la révocation, la vigilance d'un dossier sans fin de la relation notée gardée la veille des cinq ans comptés depuis la fin du lien et effacée le jour même, celle d'un dossier dont la fin est notée comptée depuis cette date ; après la radiation, la note de la répartition, l'avoir d'acompte et l'imputation ou le remboursement noté d'un crédit permis, l'« À faire » né puis fermé ;
>   - la concurrence (groupe `concurrence`) : fin du lien et émission d'une facture, fin du lien et note de la répartition, en même temps ;
>   - l'isolation : fiche d'un autre établissement du cabinet, dossier d'un autre cabinet, client d'un autre cabinet ;
>   - en navigateur (`tests/Browser`), chaque geste de la fenêtre « Inviter un client », de la liste des invitations, de la page de l'invitation, de la répartition d'une provision et de « Quitter PILIQI ».

**Raison** : Fichier nouveau, suite de cabinets.md (39 836 caractères après le lot, trop plein pour ces règles) : clé paths identique à celle de cabinets.md, ligne du tableau de CLAUDE.md (point CL48). Contenu : première puce, décision de l'éditeur (option A : le cabinet ne travaille et ne facture qu'avec ses clients liés, rien ne naît pour un client hors de PILIQI) ; le reste, options a de Claude marquées « option recommandée » : définition du client lié et client suspendu (Q11, C2, N5), garde « client lié » et son refus (N3, C4, C17, PO14, critique-du-releve § 2.6), fiche et facture tapée sans lettre signée (QW30-10, option a), fenêtre « Inviter un client » et invitation d'un SIREN qui s'inscrit (K3, K4, N2, PO2 a, C19, C23), texte de la page de l'invitation avec la commission et chaque prix lu à l'affichage (C12, étude de déontologie § 4.3), causes et messages de la fin d'un lien (K1, K2, C6 à C9, critique du plan B7), effets par renvois (N10), départ d'un cabinet (K5, E4 option a, QW30-7 et QW30-8 options a ; DROIT-a et DROIT-d : décret n° 2012-432, art. 156 et 163, RGPD, art. 28, § 3, g), tests de toutes ces règles (protocole n° 3). Aucun prix écrit : chaque prix est lu à l'affichage. À la fusion : (1) départ et révocation du cabinet : sa société passe en lecture seule au jour où les liens finissent, si bien que personne ne peut plus noter la fin de la relation que demande `equipe-du-cabinet.md` (l. 76, G2) ; sans date, l'effacement de la vigilance par PILIQI « à son terme » (QW30-8, option a) n'aurait jamais lieu ; la date où le lien prend fin en tient lieu pour PILIQI, le cabinet gardant lui-même la vigilance de son export cinq ans après la fin réelle de la relation ; (2) radiation de l'Ordre : la société du cabinet radié n'est pas en lecture seule (« Fin du lien et honoraires » ne vise que le départ et la révocation), l'« À faire » de la provision ou du crédit y naît donc, et la puce des gestes permis dit qu'ils le restent dans ses établissements ; `cabinets.md` l. 35, qui ne laissait au cabinet qui n'est plus vérifié que la fin de ses liens et le retrait de ses invitations, y renvoie maintenant ; (3) les tests de ces deux points s'ajoutent à la liste « Tests ».

### `.claude/rules/cabinets.md`

#### Ligne 17 [cb17]

**Ce qui change**

- après « …établissements de son client : voir » : − « `cabinet-hors-des-etablissements.md`, où ce fichier s'est partagé le 15/12/2026 pour rester sous 40 000 caractères. » ; + « `cabinet-hors-des-etablissements.md` ; seulement ses clients liés, invitation d'un client, fin d'un lien et départ d'un cabinet : voir `cabinets-suite.md`. »

**Avant**

> - Le cabinet hors des établissements de son client : voir `cabinet-hors-des-etablissements.md`, où ce fichier s'est partagé le 15/12/2026 pour rester sous 40 000 caractères.

**Après**

> - Le cabinet hors des établissements de son client : voir `cabinet-hors-des-etablissements.md` ; seulement ses clients liés, invitation d'un client, fin d'un lien et départ d'un cabinet : voir `cabinets-suite.md`.

**Raison** : Renvoi seul vers le fichier nouveau cabinets-suite.md (règle des fichiers sous 40 000 caractères : renvoi seulement s'il y a la place) ; la phrase d'historique (date du partage) se retire, aucun fichier ne gardant d'historique ; « Le cabinet hors des établissements de son client : voir `cabinet-hors-des-etablissements.md` » reste mot pour mot. Texte exact du plan (écart +40).

#### Ligne 24 [cb24]

**Ce qui change**

- après « …activité, et y facture ses honoraires » : + « à ses seuls clients liés »

**Avant**

>   - Établissement et honoraires : comme toute société, un cabinet naît avec au moins un établissement (son siège, et ses bureaux s'il en a plusieurs), sans aucune activité, et y facture ses honoraires comme le font les experts-comptables, avec le même moteur que toute vente de PILIQI (numérotation de l'établissement, calcul ligne par ligne, avoirs, paiements, relances, caisse sécurisée et clôtures, facture électronique par sa plateforme agréée), sans caisse ni rien de ce que lui retire « Ce que voit un cabinet », ci-dessous (décision de l'éditeur, précisée par Claude, option recommandée).

**Après**

>   - Établissement et honoraires : comme toute société, un cabinet naît avec au moins un établissement (son siège, et ses bureaux s'il en a plusieurs), sans aucune activité, et y facture ses honoraires à ses seuls clients liés comme le font les experts-comptables, avec le même moteur que toute vente de PILIQI (numérotation de l'établissement, calcul ligne par ligne, avoirs, paiements, relances, caisse sécurisée et clôtures, facture électronique par sa plateforme agréée), sans caisse ni rien de ce que lui retire « Ce que voit un cabinet », ci-dessous (décision de l'éditeur, précisée par Claude, option recommandée).

**Raison** : Décision de l'éditeur : le cabinet facture ses honoraires à ses seuls clients liés (B2, C2) ; la marque de la ligne, décision de l'éditeur précisée par Claude, couvre l'ajout ; « Établissement et honoraires » reste. Texte exact du plan (écart +25).

#### Ligne 26 [cb26] — questions : QW30-10

**Ce qui change**

- après « …La fiche client de son établissement » : − « se crée depuis la lettre de mission du dossier, » ; + « ne naît que du dossier d'un client lié (décision de l'éditeur), »
- après « …client (dénomination, SIREN, adresse) lue dans » : − « le dossier et, pour un client lié, dans son identité légale, ou se tape pour un client qui n'est pas sur PILIQI. Dans un établissement du cabinet, » ; + « son identité légale ; »
- après « …du cabinet, « Nouveau client » » : − « propose d'abord » ; + « n'y propose que »
- après « …d'abord « Depuis un dossier », » : − « la » ; + « sans »
- après « …», la saisie à la main » : − « restant possible » ; + « ni import (voir `cabinets-suite.md`) »
- après « …restant possible (décision de Claude, option » : − « recommandée). » ; + « recommandée, QW30-10). »

**Avant**

>     - La fiche client de son établissement se crée depuis la lettre de mission du dossier, avec l'identité du client (dénomination, SIREN, adresse) lue dans le dossier et, pour un client lié, dans son identité légale, ou se tape pour un client qui n'est pas sur PILIQI. Dans un établissement du cabinet, « Nouveau client » propose d'abord « Depuis un dossier », la saisie à la main restant possible (décision de Claude, option recommandée).

**Après**

>     - La fiche client de son établissement ne naît que du dossier d'un client lié (décision de l'éditeur), avec l'identité du client (dénomination, SIREN, adresse) lue dans son identité légale ; « Nouveau client » n'y propose que « Depuis un dossier », sans saisie à la main ni import (voir `cabinets-suite.md`) (décision de Claude, option recommandée, QW30-10).

**Raison** : Décision de l'éditeur, option A : aucune fiche hors des clients liés (la fiche ne naît que du dossier d'un client lié) ; QW30-10, option a : la fiche naît du dossier, sans lettre de mission signée dans PILIQI ; la saisie à la main et l'import disparaissent (A1, C3, N3). Texte exact du plan (écart -78).

#### Ligne 31 [cb31]

**Ce qui change**

- après « …  - Un cabinet validé » : − « crée et travaille ses dossiers non liés avant sa vérification » ; + « n'a, avant sa première vérification, ni dossier ni client lié »

**Avant**

>   - Un cabinet validé crée et travaille ses dossiers non liés avant sa vérification ; tant qu'il n'est pas validé, contrôlé 69.20Y ou 69.20Z, vérifié à l'Ordre et actif, il n'invite, ne lie ni ne lit aucun client, et son propriétaire peut seulement mettre fin à ses liens et retirer ses invitations et demandes de lien encore ouvertes. Suspendu ou fermé, il suit aussi les règles de la suspension et de la fermeture d'une société.

**Après**

>   - Un cabinet validé n'a, avant sa première vérification, ni dossier ni client lié ; tant qu'il n'est pas validé, contrôlé 69.20Y ou 69.20Z, vérifié à l'Ordre et actif, il n'invite, ne lie ni ne lit aucun client, et son propriétaire peut seulement mettre fin à ses liens et retirer ses invitations et demandes de lien encore ouvertes. Suspendu ou fermé, il suit aussi les règles de la suspension et de la fermeture d'une société.

**Raison** : Décision de l'éditeur, option A : aucun dossier hors d'un lien, et aucun lien avant la vérification (même ligne) ; « première » couvre la vérification refaite après une correction du SIREN, ses liens restant (l. 33) ; « Un cabinet validé », cité par la l. 35, reste (A3, PO6, critique du plan B1). Texte exact du plan (écart 0).

#### Ligne 34 [cb34] — questions : E4

**Ce qui change**

- après « …et cabinet prévenus ; sa suspension » : − « ou sa résiliation suspend seulement l'accès. » ; + « suspend seulement l'accès ; son départ met fin à tous ses liens (voir `cabinets-suite.md`) (décision de Claude, option recommandée). »

**Avant**

>   - Sa révocation, ou sa radiation de l'Ordre constatée par l'éditeur, met fin à tous ses liens, clients et cabinet prévenus ; sa suspension ou sa résiliation suspend seulement l'accès.

**Après**

>   - Sa révocation, ou sa radiation de l'Ordre constatée par l'éditeur, met fin à tous ses liens, clients et cabinet prévenus ; sa suspension suspend seulement l'accès ; son départ met fin à tous ses liens (voir `cabinets-suite.md`) (décision de Claude, option recommandée).

**Raison** : K5 et E4, option a appliquée en attendant la réponse : le cabinet n'a plus de « Résilier » ; son départ (« Quitter PILIQI ») met fin à tous ses liens, le détail étant dans cabinets-suite.md, « Départ d'un cabinet » ; sa suspension suspend seulement l'accès, comme avant. Texte exact du plan (écart +88).

#### Ligne 35 [cb35]

**Ce qui change**

- après « …plus que mettre fin à ses » : − « liens et » ; + « liens, »
- après « …ouvertes (ci-dessus, « Un cabinet validé » : − « crée et travaille » ; + « ») et faire sur ses factures les gestes permis le lien fini (voir `cabinets-suite.md`, « Seulement ses clients liés »

**Avant**

>     - Un lien est actif de sa naissance (acceptation d'une invitation ou d'une demande, rattachement d'une déclaration, ajout de « Votre comptable » par une société dont l'invitation est « En attente ») à sa fin ; un cabinet est actif quand il n'est ni suspendu, ni résilié, ni révoqué, ni clos, ni effacé, le seul fait qu'aucun de ses établissements n'est ouvert ne le rendant jamais inactif (voir « Abonnements · forfait et fonctions », « Un cabinet d'expertise comptable ») ; une lecture ou un geste du cabinet chez son client exige un lien actif et un cabinet actif, et un signataire valable du dossier pour ceux que les règles en font dépendre (voir « Équipe et dossiers du cabinet », « Signataire » et « Sans signataire valable ») ; d'un cabinet qui n'est pas actif ou pas vérifié, envers ses clients, son propriétaire ne fait plus que mettre fin à ses liens et retirer ses invitations et demandes de lien encore ouvertes (ci-dessus, « Un cabinet validé crée et travaille ») (décision de Claude, option recommandée).

**Après**

>     - Un lien est actif de sa naissance (acceptation d'une invitation ou d'une demande, rattachement d'une déclaration, ajout de « Votre comptable » par une société dont l'invitation est « En attente ») à sa fin ; un cabinet est actif quand il n'est ni suspendu, ni résilié, ni révoqué, ni clos, ni effacé, le seul fait qu'aucun de ses établissements n'est ouvert ne le rendant jamais inactif (voir « Abonnements · forfait et fonctions », « Un cabinet d'expertise comptable ») ; une lecture ou un geste du cabinet chez son client exige un lien actif et un cabinet actif, et un signataire valable du dossier pour ceux que les règles en font dépendre (voir « Équipe et dossiers du cabinet », « Signataire » et « Sans signataire valable ») ; d'un cabinet qui n'est pas actif ou pas vérifié, envers ses clients, son propriétaire ne fait plus que mettre fin à ses liens, retirer ses invitations et demandes de lien encore ouvertes (ci-dessus, « Un cabinet validé ») et faire sur ses factures les gestes permis le lien fini (voir `cabinets-suite.md`, « Seulement ses clients liés ») (décision de Claude, option recommandée).

**Raison** : Seul le renvoi final change, parce que la l. 31 change (point cb31) : « (ci-dessus, « Un cabinet validé ») » ; la part du lot 1 et les marques restent (A4). Texte exact du plan (écart -18). À la fusion : un cabinet radié de l'Ordre n'est plus vérifié, et ses liens prennent fin ; sa société n'est pas en lecture seule (« Fin du lien et honoraires » ne vise que le départ et la révocation), l'« À faire » de la provision ou du crédit y naît donc ; la ligne, qui ne lui laissait que la fin de ses liens et le retrait de ses invitations, aurait refusé les gestes qui le ferment (note de la répartition, avoir d'acompte, imputation et remboursement noté d'un crédit), que `cabinets-suite.md` laisse permis ; elle y renvoie, sous la même marque, qui reste celle du lot 1.

#### Ligne 39 [cb39]

**Ce qui change**

- après « …compris : ses dossiers, liés ou » : − « non, » ; + « au lien terminé, »

**Avant**

>   - L'espace du cabinet est un panneau à lui, distinct de l'espace d'administration d'une société et du panneau d'un établissement, le sien compris : ses dossiers, liés ou non, avec leur production et, pour un client lié, ses pièces dans « Ventes et achats » ; un tableau de bord qui réunit ses clients liés dans la limite de ce que chacun autorise ; son équipe ; ses invitations et ses liens. Il n'ouvre jamais un établissement d'un client.

**Après**

>   - L'espace du cabinet est un panneau à lui, distinct de l'espace d'administration d'une société et du panneau d'un établissement, le sien compris : ses dossiers, liés ou au lien terminé, avec leur production et, pour un client lié, ses pièces dans « Ventes et achats » ; un tableau de bord qui réunit ses clients liés dans la limite de ce que chacun autorise ; son équipe ; ses invitations et ses liens. Il n'ouvre jamais un établissement d'un client.

**Raison** : Décision de l'éditeur, option A : plus de dossier « non lié » ; un dossier est lié ou au lien terminé (A5, N4). Texte exact du plan (écart +12).

#### Ligne 43 [cb43]

**Ce qui change**

- après « …demande et met fin à un » : − « lien. » ; + « lien, que le signataire finit aussi par le refus de la mission (voir `cabinets-suite.md`) (décision de Claude, option recommandée). »

**Avant**

>   - Du côté du cabinet, seul son propriétaire voit les invitations et les demandes, invite, demande, accepte, refuse, retire une invitation ou une demande et met fin à un lien.

**Après**

>   - Du côté du cabinet, seul son propriétaire voit les invitations et les demandes, invite, demande, accepte, refuse, retire une invitation ou une demande et met fin à un lien, que le signataire finit aussi par le refus de la mission (voir `cabinets-suite.md`) (décision de Claude, option recommandée).

**Raison** : K2, option a : le refus de la mission, noté par le propriétaire ou le signataire, met fin au lien ; les causes de la fin et leurs messages sont dans cabinets-suite.md, « Causes de la fin d'un lien ». Texte exact du plan (écart +126).

#### Ligne 44 [cb44]

**Ce qui change**

- après « …  - Il invite » : − « depuis le dossier du client, » ; + « par « Inviter un client », »
- après « …dossier du client, uniquement par son » : − « SIREN et » ; + « SIREN, »
- après « …l'adresse e-mail à laquelle part le » : − « lien, » ; + « lien et l'établissement de facturation de son futur dossier (décision de l'éditeur, précisée par Claude, option recommandée), »

**Avant**

>   - Il invite depuis le dossier du client, uniquement par son SIREN et l'adresse e-mail à laquelle part le lien, en redonnant son mot de passe ; l'e-mail nomme le cabinet qui invite, et la personne qui reçoit le lien accepte ou refuse. Un cabinet a au plus une invitation ouverte par SIREN, sans aucune unicité dans tout le logiciel.

**Après**

>   - Il invite par « Inviter un client », uniquement par son SIREN, l'adresse e-mail à laquelle part le lien et l'établissement de facturation de son futur dossier (décision de l'éditeur, précisée par Claude, option recommandée), en redonnant son mot de passe ; l'e-mail nomme le cabinet qui invite, et la personne qui reçoit le lien accepte ou refuse. Un cabinet a au plus une invitation ouverte par SIREN, sans aucune unicité dans tout le logiciel.

**Raison** : Décision de l'éditeur (aucun dossier avant le lien), précisée par Claude (K3, K4, PO2 a, N2) : on invite par « Inviter un client », par le SIREN, l'adresse e-mail et l'établissement de facturation du futur dossier ; « uniquement » reste ; le reste du détail (proposé d'office, même fenêtre, aucun téléphone) est dans cabinets-suite.md. Texte exact du plan (écart +116).

#### Ligne 51 [cb51]

**Ce qui change**

- après « …», décision de Claude, option recommandée). » : − « L'e-mail et le téléphone que le cabinet a saisis dans son dossier ne remplissent que ce que ces registres ne donnent pas » ; + « L'adresse de l'invitation ne remplit que l'adresse e-mail »
- après « …ne donnent pas ; la personne » : − « les » ; + « la »
- après « …voit à l'activation, et le propriétaire » : − « les » ; + « la »
- après « …où il complète ce qui manque » : − « encore. » ; + « encore (décision de l'éditeur, précisée par Claude, option recommandée). »

**Avant**

>     - Les données légales de la société (dénomination, forme juridique, capital, immatriculation, adresse du siège, représentant légal, n° de TVA calculé depuis le SIREN) sont lues au registre national des entreprises (INPI) au moment de l'acceptation ou, quand il ne connaît pas l'entreprise, au répertoire Sirene, un registre injoignable faisant seulement réessayer plus tard (« Le registre des entreprises ne répond pas : rien n’a été créé. Réessayez plus tard. », décision de Claude, option recommandée). L'e-mail et le téléphone que le cabinet a saisis dans son dossier ne remplissent que ce que ces registres ne donnent pas ; la personne les voit à l'activation, et le propriétaire les corrige ensuite dans sa société, où il complète ce qui manque encore.

**Après**

>     - Les données légales de la société (dénomination, forme juridique, capital, immatriculation, adresse du siège, représentant légal, n° de TVA calculé depuis le SIREN) sont lues au registre national des entreprises (INPI) au moment de l'acceptation ou, quand il ne connaît pas l'entreprise, au répertoire Sirene, un registre injoignable faisant seulement réessayer plus tard (« Le registre des entreprises ne répond pas : rien n’a été créé. Réessayez plus tard. », décision de Claude, option recommandée). L'adresse de l'invitation ne remplit que l'adresse e-mail ; la personne la voit à l'activation, et le propriétaire la corrige ensuite dans sa société, où il complète ce qui manque encore (décision de l'éditeur, précisée par Claude, option recommandée).

**Raison** : Décision de l'éditeur (aucun dossier avant le lien), précisée par Claude (K3, PO7 a) : l'invitation ne porte plus de téléphone, seule son adresse remplit l'adresse e-mail de la société ; la marque du message du registre reste (A7). Texte exact du plan (écart 0).

#### Ligne 71 [cb71] — questions : E1

**Ce qui change**

- après « …comme toute facture, dans l'établissement du » : − « cabinet » ; + « cabinet, même après la fin du lien (décision de Claude, option recommandée) »

**Avant**

>     - Aucun geste de PILIQI ne lie un accès, une remise, une copie ni la fin d'un lien au paiement des honoraires : une facture d'honoraires impayée se relance comme toute facture, dans l'établissement du cabinet ; la rétention de ses travaux faute de paiement, que le cabinet ne peut envisager qu'après en avoir informé le président du conseil régional de l'ordre (décret n° 2012-432, art. 168), se règle hors de PILIQI (décision de Claude).

**Après**

>     - Aucun geste de PILIQI ne lie un accès, une remise, une copie ni la fin d'un lien au paiement des honoraires : une facture d'honoraires impayée se relance comme toute facture, dans l'établissement du cabinet, même après la fin du lien (décision de Claude, option recommandée) ; la rétention de ses travaux faute de paiement, que le cabinet ne peut envisager qu'après en avoir informé le président du conseil régional de l'ordre (décret n° 2012-432, art. 168), se règle hors de PILIQI (décision de Claude).

**Raison** : Fin du lien et honoraires (K7, E1 version stricte, option a de Claude) : une facture déjà émise reste relançable après la fin du lien ; la marque existante reste en fin de ligne (A10). Texte exact du plan (écart +68).

#### Ligne 101 [cb101]

**Ce qui change**

- après « …  - Il garde : » : − « clients, » ; + « clients liés, »

**Avant**

>   - Il garde : clients, factures d'honoraires et provisions sur honoraires, avoirs, paiements (espèces notées depuis la facture, sous leurs plafonds, dans « Hors des caisses »), relances, débours, services, « Factures d'achat » réduite aux factures reçues, notes de frais et indemnités kilométriques, caisse sécurisée (« Registre sécurisé ») et « Clôtures » faites d'elles-mêmes, e-reporting, facture électronique, paiement en ligne, « Équipe de l'établissement », « Réglages des factures » (les paramètres « Factures et devis » de tout établissement, sans ce qui touche aux devis), « Télécharger les documents » (factures, avoirs, paiements, clôtures, factures reçues) et « Données personnelles » ; la loi lui garde le registre et les clôtures dès qu'il note le paiement d'un particulier (CGI, art. 286, I, 3° bis) et les espèces, qu'il ne peut refuser (code pénal, R. 642-3).

**Après**

>   - Il garde : clients liés, factures d'honoraires et provisions sur honoraires, avoirs, paiements (espèces notées depuis la facture, sous leurs plafonds, dans « Hors des caisses »), relances, débours, services, « Factures d'achat » réduite aux factures reçues, notes de frais et indemnités kilométriques, caisse sécurisée (« Registre sécurisé ») et « Clôtures » faites d'elles-mêmes, e-reporting, facture électronique, paiement en ligne, « Équipe de l'établissement », « Réglages des factures » (les paramètres « Factures et devis » de tout établissement, sans ce qui touche aux devis), « Télécharger les documents » (factures, avoirs, paiements, clôtures, factures reçues) et « Données personnelles » ; la loi lui garde le registre et les clôtures dès qu'il note le paiement d'un particulier (CGI, art. 286, I, 3° bis) et les espèces, qu'il ne peut refuser (code pénal, R. 642-3).

**Raison** : Décision de l'éditeur : le cabinet ne facture que ses clients liés (B3, C2, C18 a) ; la phrase de la loi (registre, clôtures, espèces) reste, un entrepreneur individuel lié pouvant payer comme particulier. Texte exact du plan (écart +5).

### `.claude/rules/catalogue.md`

#### Ligne 75 [ca75]

**Ce qui change**

- après « …vente, dans une fenêtre, sans la » : − « quitter. » ; + « quitter, hors un établissement d'un cabinet d'expertise comptable, où une fiche ne naît que du dossier d'un client lié (voir « Cabinets d'expertise comptable ») (décision de l'éditeur, précisée par Claude, option recommandée). »

**Avant**

>   - Toute l'équipe qui en a le droit crée un client depuis la vente, dans une fenêtre, sans la quitter.

**Après**

>   - Toute l'équipe qui en a le droit crée un client depuis la vente, dans une fenêtre, sans la quitter, hors un établissement d'un cabinet d'expertise comptable, où une fiche ne naît que du dossier d'un client lié (voir « Cabinets d'expertise comptable ») (décision de l'éditeur, précisée par Claude, option recommandée).

**Raison** : Plan ca75 (C3, option a ; décision de l'éditeur, option A : aucune fiche hors des clients liés). Écart avec la marque du plan : la naissance de la fiche du seul dossier d'un client lié est la décision de l'éditeur (cabinets.md, cb26) ; Claude en règle le chemin. Le début de la ligne, sans marque, reste décision de l'éditeur.

#### Ligne 76 [ca76]

**Ce qui change**

- après « …les règles des fichiers reçus ; » : + « dans un établissement d'un cabinet d'expertise comptable, seuls les services s'importent, jamais les clients ; »

**Avant**

>   - Import (décision de Claude, option recommandée) : les clients et les services s'importent par un fichier CSV dans un établissement, les fournisseurs dans l'espace de la société, par qui peut les créer : un modèle à télécharger, un aperçu ligne par ligne, les doublons signalés comme à la saisie, les lignes en erreur écartées avec leur raison, puis « Importer » ; le fichier suit les règles des fichiers reçus ; un produit suivi en stock ne s'importe jamais.

**Après**

>   - Import (décision de Claude, option recommandée) : les clients et les services s'importent par un fichier CSV dans un établissement, les fournisseurs dans l'espace de la société, par qui peut les créer : un modèle à télécharger, un aperçu ligne par ligne, les doublons signalés comme à la saisie, les lignes en erreur écartées avec leur raison, puis « Importer » ; le fichier suit les règles des fichiers reçus ; dans un établissement d'un cabinet d'expertise comptable, seuls les services s'importent, jamais les clients ; un produit suivi en stock ne s'importe jamais.

**Raison** : Plan ca76 (B13 ; C3, option a ; même règle que cabinets.md, cb26 : « Nouveau client » sans saisie à la main ni import). La marque de tête « (décision de Claude, option recommandée) » couvre la ligne.

#### Ligne 80 [ca80]

**Ce qui change**

- après « …le client s'y recrée ou s'y » : − « importe » ; + « importe, et, dans un établissement d'un cabinet, ne s'y recrée que depuis son dossier lié »

**Avant**

>   - Une fiche de client ne se copie jamais d'un établissement à un autre : le client s'y recrée ou s'y importe (décision de Claude, option recommandée).

**Après**

>   - Une fiche de client ne se copie jamais d'un établissement à un autre : le client s'y recrée ou s'y importe, et, dans un établissement d'un cabinet, ne s'y recrée que depuis son dossier lié (décision de Claude, option recommandée).

**Raison** : Plan ca80 (C3, option a ; D21). « ne s'y recrée que » plutôt que « se recrée » : l'import n'y est pas permis (ca76). La ligne entière est déjà « (décision de Claude, option recommandée) ».

### `.claude/rules/conservation-et-effacements.md`

#### Ligne 52 [co52] — questions : E4

**Ce qui change**

- après « …d'une société ou d'un cabinet qui » : − « part, » ; + « part (pour un cabinet, une fois tous ses liens finis et la copie de fin de lien remise à chaque client), »
- après « …: décision de Claude ; réception » : + « et départ d'un cabinet »

**Avant**

>       - après la livraison de l'export complet d'une société ou d'un cabinet qui part, ses données : aussitôt sur son instruction écrite, qui se donne une fois finie la réception de ses factures après la résiliation (voir « Abonnements »), sinon chacune au terme de son délai légal, gardée jusque-là en lecture seule ; PILIQI ne garde que ses propres pièces (factures et avoirs de PILIQI avec leurs paiements, leurs relances, l'abonnement, ses suspensions et les références d'un moyen de paiement, comptabilité, attestation de l'éditeur délivrée, attestation de départ), et la ligne de la société et celles de ses établissements, vidées comme le dit « Données personnelles », « Départ » (ligne gardée et pièces de PILIQI : décision de Claude ; réception : décision de Claude, option recommandée).

**Après**

>       - après la livraison de l'export complet d'une société ou d'un cabinet qui part (pour un cabinet, une fois tous ses liens finis et la copie de fin de lien remise à chaque client), ses données : aussitôt sur son instruction écrite, qui se donne une fois finie la réception de ses factures après la résiliation (voir « Abonnements »), sinon chacune au terme de son délai légal, gardée jusque-là en lecture seule ; PILIQI ne garde que ses propres pièces (factures et avoirs de PILIQI avec leurs paiements, leurs relances, l'abonnement, ses suspensions et les références d'un moyen de paiement, comptabilité, attestation de l'éditeur délivrée, attestation de départ), et la ligne de la société et celles de ses établissements, vidées comme le dit « Données personnelles », « Départ » (ligne gardée et pièces de PILIQI : décision de Claude ; réception et départ d'un cabinet : décision de Claude, option recommandée).

**Raison** : Plan co52 (K5 ; E4, option a, « Quitter PILIQI », en attendant la réponse ; B23 ; DROIT-d). Marque existante étendue à la seule partie nouvelle.

### `.claude/rules/declaration-de-tva.md`

#### Ligne 32 [dt32]

**Ce qui change**

- après « …le dit à son propriétaire ; » : − « la CA3 d'un dossier non lié se prépare dans la comptabilité du dossier et se valide comme toute CA3, puis se dépose hors de PILIQI par la voie du cabinet, jamais par le partenaire EDI de PILIQI faute d'accord du client dans PILIQI, et le cabinet en note le dépôt et l'accusé » ; + « aucune CA3 ne se prépare pour un dossier au lien terminé »

**Avant**

>       - Le cabinet ne prépare pas la CA3 d'un client lié dont il ne voit pas la TVA de la société (voir « Page « TVA » ») : l'onglet « TVA » du dossier dit « Le lien ne vous ouvre pas toute la TVA de la société : la CA3 ne se prépare pas ici. Seul le propriétaire de [client] peut l'ouvrir. », et la page « TVA » de la société le dit à son propriétaire ; la CA3 d'un dossier non lié se prépare dans la comptabilité du dossier et se valide comme toute CA3, puis se dépose hors de PILIQI par la voie du cabinet, jamais par le partenaire EDI de PILIQI faute d'accord du client dans PILIQI, et le cabinet en note le dépôt et l'accusé (décision de Claude, option recommandée).

**Après**

>       - Le cabinet ne prépare pas la CA3 d'un client lié dont il ne voit pas la TVA de la société (voir « Page « TVA » ») : l'onglet « TVA » du dossier dit « Le lien ne vous ouvre pas toute la TVA de la société : la CA3 ne se prépare pas ici. Seul le propriétaire de [client] peut l'ouvrir. », et la page « TVA » de la société le dit à son propriétaire ; aucune CA3 ne se prépare pour un dossier au lien terminé (décision de Claude, option recommandée).

**Raison** : Plan dt32 (A41 ; N4 ; décision de l'éditeur, option A). La marque existante reste.

### `.claude/rules/demandes-repetees.md`

#### Ligne 23 [dr23]

**Ce qui change**

- après « …aussi celui du client) : la » : − « création » ; + « composition de l'équipe »
- après « …: la création d'un dossier d'un » : − « cabinet, la composition de son équipe » ; + « cabinet »
- après « …des partages, la fin d'un lien » : + « ; la note de la répartition d'une provision non imputée à la fin du lien, l'avoir d'acompte de sa part rendue portant le jeton de son émission, « Quitter PILIQI » et son annulation (répartition et départ : décision de Claude, option recommandée) »
- après « …d'une déclaration (un lien actif par » : − « société) » ; + « société), la naissance d'un dossier (unicité (cabinet, SIREN), dans la transaction du lien) »

**Avant**

>   - Portent aussi chacun leur jeton unique, lié au contenu de la demande, et s'inscrivent au journal d'audit de la société où ils se font (celui du cabinet et, pour un geste sur un lien, aussi celui du client) : la création d'un dossier d'un cabinet, la composition de son équipe et chaque rôle donné ou retiré (remplacements faits au retrait d'un membre compris), le changement de son établissement de facturation, la note de la fin de sa mission ; l'envoi d'une invitation ou d'une demande de lien et leur retrait, l'acceptation ou le refus de l'une ou de l'autre, le réglage des cases, des établissements ouverts et des partages, la fin d'un lien ; la création d'un membre du cabinet, sa suspension, sa réactivation, son retrait et sa réintégration ; la déclaration d'une qualité et la décision sur sa vérification ; la désignation du responsable du dispositif ; la déclaration de l'expert-comptable d'une société et chaque geste sur les comptes de ses personnes ; sont protégés par leur unicité ou leur état le « J'ai lu » du rappel du secret (un par compte et par version du texte), la case de l'information du confrère (une par lettre de mission), le rattachement d'une déclaration (un lien actif par société) et la caducité d'une invitation (par son état) (décision de Claude).

**Après**

>   - Portent aussi chacun leur jeton unique, lié au contenu de la demande, et s'inscrivent au journal d'audit de la société où ils se font (celui du cabinet et, pour un geste sur un lien, aussi celui du client) : la composition de l'équipe d'un dossier d'un cabinet et chaque rôle donné ou retiré (remplacements faits au retrait d'un membre compris), le changement de son établissement de facturation, la note de la fin de sa mission ; l'envoi d'une invitation ou d'une demande de lien et leur retrait, l'acceptation ou le refus de l'une ou de l'autre, le réglage des cases, des établissements ouverts et des partages, la fin d'un lien ; la note de la répartition d'une provision non imputée à la fin du lien, l'avoir d'acompte de sa part rendue portant le jeton de son émission, « Quitter PILIQI » et son annulation (répartition et départ : décision de Claude, option recommandée) ; la création d'un membre du cabinet, sa suspension, sa réactivation, son retrait et sa réintégration ; la déclaration d'une qualité et la décision sur sa vérification ; la désignation du responsable du dispositif ; la déclaration de l'expert-comptable d'une société et chaque geste sur les comptes de ses personnes ; sont protégés par leur unicité ou leur état le « J'ai lu » du rappel du secret (un par compte et par version du texte), la case de l'information du confrère (une par lettre de mission), le rattachement d'une déclaration (un lien actif par société), la naissance d'un dossier (unicité (cabinet, SIREN), dans la transaction du lien) et la caducité d'une invitation (par son état) (décision de Claude).

**Raison** : Plan dr23 (A43 ; N1 ; K5 ; critique du plan, défaut A2) : aucun dossier ne se crée à la main, sa naissance est protégée par son unicité ; « la composition de l'équipe d'un dossier d'un cabinet » redonne leur sens à « son établissement » et « sa mission » qui suivent. La marque « (décision de Claude) » reste ; départ et répartition : marque nommée, décision de Claude, option recommandée.

#### Ligne 26 [dr26] — questions : E3

**Ce qui change**

- après « …le client, et le dépôt d'une » : − « lettre signée hors de PILIQI » ; + « ancienne lettre de mission papier comme pièce du dossier »

**Avant**

>   - Portent aussi chacun leur jeton unique, lié au contenu de la demande, et s'inscrivent au journal d'audit de la société où ils se font (celui du cabinet et, pour un geste sur un lien, aussi celui du client) : chaque geste du circuit d'une CA3, sa reprise après un rejet, son remplacement et sa rectificative ; l'enregistrement, le changement et le retrait d'un compte de paiement des impôts ; la signature d'une lettre de mission, par le signataire ou par le client, et le dépôt d'une lettre signée hors de PILIQI ; la saisie, la correction et le retrait d'un temps passé ; « Mettre de côté » une ligne d'« Honoraires à facturer », la facture émise depuis elle portant le jeton de son émission ; une échéance marquée « sans objet » et la note d'un dépôt ; la signature de l'attestation et « Remettre au client » ; sont protégés par leur unicité une ligne d'« Honoraires à facturer » par lettre, mission, nature et période, une copie dans la société par livrable remis et par CA3 acceptée, et une seule CA3 acceptée en vigueur par période de la société (décision de Claude).

**Après**

>   - Portent aussi chacun leur jeton unique, lié au contenu de la demande, et s'inscrivent au journal d'audit de la société où ils se font (celui du cabinet et, pour un geste sur un lien, aussi celui du client) : chaque geste du circuit d'une CA3, sa reprise après un rejet, son remplacement et sa rectificative ; l'enregistrement, le changement et le retrait d'un compte de paiement des impôts ; la signature d'une lettre de mission, par le signataire ou par le client, et le dépôt d'une ancienne lettre de mission papier comme pièce du dossier ; la saisie, la correction et le retrait d'un temps passé ; « Mettre de côté » une ligne d'« Honoraires à facturer », la facture émise depuis elle portant le jeton de son émission ; une échéance marquée « sans objet » et la note d'un dépôt ; la signature de l'attestation et « Remettre au client » ; sont protégés par leur unicité une ligne d'« Honoraires à facturer » par lettre, mission, nature et période, une copie dans la société par livrable remis et par CA3 acceptée, et une seule CA3 acceptée en vigueur par période de la société (décision de Claude).

**Raison** : Plan dr26 (A44 ; E3, option a). Aucune marque nouvelle.

#### Ligne 27 [dr27] — questions : QW30-9

**Ce qui change**

- après « …création d'un dossier de foyer fiscal » : + « depuis le dossier d'un client lié, le changement de son dossier de rattachement »
- après « …ou d'une échéance dans ce dossier » : + « de foyer »

**Avant**

>   - Portent aussi chacun leur jeton unique, lié au contenu de la demande, et s'inscrivent au journal d'audit de la société où ils se font (celui du cabinet et, pour un geste sur un lien, aussi celui du client) : le dépôt des pièces de paie d'un mois et son remplacement, l'envoi des variables du mois, la note du dépôt d'une DSN ou de son rejet, la saisie d'un associé ou d'un réglage juridique, le dépôt d'une décision des associés, la note d'une distribution, d'un paiement à un associé, d'une dispense de prélèvement et d'une 2777, la note d'une formalité, la préparation, l'enregistrement et la remise d'une estimation de l'impôt sur les sociétés et la note de celle de l'expert-comptable déclaré, la note d'un paiement fait sous mandat, la création d'un dossier de foyer fiscal et le dépôt d'une pièce, d'une note ou d'une échéance dans ce dossier ; la copie dans la société d'une estimation, d'une note de conseil ou d'un projet remis est protégée par l'unicité de sa source, et une distribution par sa décision (voir « Autres missions du cabinet ») (décision de Claude). Portent de même leur jeton et s'inscrivent au journal d'audit du cabinet : la création, le changement, la désactivation et la réactivation d'une méthode du cabinet ou d'une règle d'affectation d'un dossier, et le changement de l'ordre des règles ; dans un dossier, le brouillard créé depuis un modèle, la validation d'une proposition d'une règle, la fixation du seuil de signification, la justification d'une ligne d'une feuille maîtresse, l'explication d'un contrôle, la marque d'une diligence, la question posée depuis une feuille, sa conclusion, chaque visa, la réouverture d'une feuille, la préparation d'une lettre de mission, chaque changement de ses textes et « Repartir du modèle » ; une version visée d'une feuille est protégée par son unicité (feuille, niveau, version) (voir « Méthodes du cabinet ») (décision de Claude, d'après la pratique des cabinets et NP 2300, A8).

**Après**

>   - Portent aussi chacun leur jeton unique, lié au contenu de la demande, et s'inscrivent au journal d'audit de la société où ils se font (celui du cabinet et, pour un geste sur un lien, aussi celui du client) : le dépôt des pièces de paie d'un mois et son remplacement, l'envoi des variables du mois, la note du dépôt d'une DSN ou de son rejet, la saisie d'un associé ou d'un réglage juridique, le dépôt d'une décision des associés, la note d'une distribution, d'un paiement à un associé, d'une dispense de prélèvement et d'une 2777, la note d'une formalité, la préparation, l'enregistrement et la remise d'une estimation de l'impôt sur les sociétés et la note de celle de l'expert-comptable déclaré, la note d'un paiement fait sous mandat, la création d'un dossier de foyer fiscal depuis le dossier d'un client lié, le changement de son dossier de rattachement et le dépôt d'une pièce, d'une note ou d'une échéance dans ce dossier de foyer ; la copie dans la société d'une estimation, d'une note de conseil ou d'un projet remis est protégée par l'unicité de sa source, et une distribution par sa décision (voir « Autres missions du cabinet ») (décision de Claude). Portent de même leur jeton et s'inscrivent au journal d'audit du cabinet : la création, le changement, la désactivation et la réactivation d'une méthode du cabinet ou d'une règle d'affectation d'un dossier, et le changement de l'ordre des règles ; dans un dossier, le brouillard créé depuis un modèle, la validation d'une proposition d'une règle, la fixation du seuil de signification, la justification d'une ligne d'une feuille maîtresse, l'explication d'un contrôle, la marque d'une diligence, la question posée depuis une feuille, sa conclusion, chaque visa, la réouverture d'une feuille, la préparation d'une lettre de mission, chaque changement de ses textes et « Repartir du modèle » ; une version visée d'une feuille est protégée par son unicité (feuille, niveau, version) (voir « Méthodes du cabinet ») (décision de Claude, d'après la pratique des cabinets et NP 2300, A8).

**Raison** : Plan dr27 (A45 ; C16, option a ; QW30-9, option a). « dans ce dossier de foyer » évite l'ambiguïté avec le dossier du client. Aucune marque nouvelle (le rattachement est marqué dans missions-du-cabinet.md).

### `.claude/rules/documents-de-vente.md`

#### Ligne 109 [dv109] — questions : E1

**Ce qui change**

- après « …devis, l'acompte est la provision sur » : − « honoraires » ; + « honoraires, reçue pour un dossier lié seulement »
- après « …déduit la facture de la période » : + « ; à la fin du lien, la provision non imputée se répartit entre une part rendue et une part gardée (voir « Production comptable du cabinet », « Fin du lien et honoraires ») »

**Avant**

>     - Tout acompte reçu avant la facture s'enregistre, dans la caisse sécurisée de l'établissement qui l'encaisse, et désigne toujours le devis qu'il paie, fait au besoin le jour de sa saisie pour un paiement reçu avant tout document de sa vente (voir « Paiements et avoirs, demandes répétées », « Acompte »). Dans un établissement d'un cabinet d'expertise comptable, qui n'a pas de devis, l'acompte est la provision sur honoraires : il désigne la version signée de la lettre de mission du dossier, donnée de la société du cabinet visée par sa clé composée (societe_id, …), se propose dans « Honoraires à facturer » et donne la même facture ou le même reçu d'acompte, que déduit la facture de la période (décision de Claude, option recommandée).

**Après**

>     - Tout acompte reçu avant la facture s'enregistre, dans la caisse sécurisée de l'établissement qui l'encaisse, et désigne toujours le devis qu'il paie, fait au besoin le jour de sa saisie pour un paiement reçu avant tout document de sa vente (voir « Paiements et avoirs, demandes répétées », « Acompte »). Dans un établissement d'un cabinet d'expertise comptable, qui n'a pas de devis, l'acompte est la provision sur honoraires, reçue pour un dossier lié seulement : il désigne la version signée de la lettre de mission du dossier, donnée de la société du cabinet visée par sa clé composée (societe_id, …), se propose dans « Honoraires à facturer » et donne la même facture ou le même reçu d'acompte, que déduit la facture de la période ; à la fin du lien, la provision non imputée se répartit entre une part rendue et une part gardée (voir « Production comptable du cabinet », « Fin du lien et honoraires ») (décision de Claude, option recommandée).

**Raison** : Plan dv109 (B12 ; N3 ; E1, version stricte ; critique du plan, défaut A2 : seule la part non due se rend). La marque existante couvre l'ajout.

### `.claude/rules/donnees-personnelles.md`

#### Ligne 49 [dp49] — questions : QW30-8, E4

**Ce qui change**

- après « …légaux », le choix par défaut » : + « ; un cabinet parti par « Quitter PILIQI » lit de même « Résiliée · conservation légale », son export complet porte la vigilance de chaque dossier, avec ses dates, qu'il garde lui-même cinq ans (CMF, L. 561-12), « Effacer maintenant » ne s'ouvre pour lui qu'une fois la copie de fin de lien remise à chaque client et sa confirmation lui rappelle cette garde (cabinet qui part : décision de Claude, option recommandée, QW30-8) »

**Avant**

> - Départ (décision de Claude) : la société résiliée lit « Résiliée · conservation légale » ; l'export complet livré (voir « Outillage », « Réversibilité »), son propriétaire choisit, par la double authentification et le nom de la société retapé, « Effacer maintenant », son instruction écrite, ou « Garder jusqu'aux délais légaux », le choix par défaut ; chaque choix s'inscrit au journal de l'éditeur ; effacée, la société garde sa ligne et celles de ses établissements, jamais supprimées, vidées de tout sauf le SIREN, les SIRET, les codes d'établissement et les dates d'inscription, de résiliation et d'effacement, pour qu'aucun numéro ne soit redonné (voir « Isolation des sociétés et des établissements, lectures permises hors portée ») ; PILIQI ne garde que ses propres pièces et les preuves de la vérification à leur terme (voir « Conservation et effacements ») ; l'attestation de départ se télécharge depuis l'e-mail qui l'annonce, par un lien désigné par son uuid, valable 30 jours (RGPD, art. 28, § 3, g ; décision d'exécution (UE) 2021/915, clause 10, d).

**Après**

> - Départ (décision de Claude) : la société résiliée lit « Résiliée · conservation légale » ; l'export complet livré (voir « Outillage », « Réversibilité »), son propriétaire choisit, par la double authentification et le nom de la société retapé, « Effacer maintenant », son instruction écrite, ou « Garder jusqu'aux délais légaux », le choix par défaut ; un cabinet parti par « Quitter PILIQI » lit de même « Résiliée · conservation légale », son export complet porte la vigilance de chaque dossier, avec ses dates, qu'il garde lui-même cinq ans (CMF, L. 561-12), « Effacer maintenant » ne s'ouvre pour lui qu'une fois la copie de fin de lien remise à chaque client et sa confirmation lui rappelle cette garde (cabinet qui part : décision de Claude, option recommandée, QW30-8) ; chaque choix s'inscrit au journal de l'éditeur ; effacée, la société garde sa ligne et celles de ses établissements, jamais supprimées, vidées de tout sauf le SIREN, les SIRET, les codes d'établissement et les dates d'inscription, de résiliation et d'effacement, pour qu'aucun numéro ne soit redonné (voir « Isolation des sociétés et des établissements, lectures permises hors portée ») ; PILIQI ne garde que ses propres pièces et les preuves de la vérification à leur terme (voir « Conservation et effacements ») ; l'attestation de départ se télécharge depuis l'e-mail qui l'annonce, par un lien désigné par son uuid, valable 30 jours (RGPD, art. 28, § 3, g ; décision d'exécution (UE) 2021/915, clause 10, d).

**Raison** : Plan dp49 (K5 ; E4, option a ; QW30-8, option a ; DROIT-d). Placé après les deux choix, et non après « Résiliée · conservation légale » comme le disait le plan, pour que « Effacer maintenant » soit nommé avant d'être repris ; « avec ses dates » vient de l'option a de QW30-8 ; la condition de la copie remise suit conservation-et-effacements.md (co52). La ligne est « (décision de Claude) » : marque nommée sur la seule partie nouvelle.

#### Ligne ajoutée à la fin du fichier [titre ajouté par G2 (hors plan)]

**Après**

> ## Décisions de l'éditeur (suite)

**Raison** : Titre de section ajouté juste avant la ligne nouvelle « Clients d'un cabinet » (plan dp-fin-1), qui ne s'ajoute qu'en fin de fichier : la dernière section de donnees-personnelles.md est « Lectures permises hors portée », dont chaque ligne est une lecture permise hors de l'établissement ou de la société ; sans ce titre, la règle des clients d'un cabinet s'y lirait comme une lecture hors portée. Même forme que le titre « (suite) » de lois-a-relire-suite.md ; une ligne de titre ajoutée en fin de fichier, comme le titre de section du plan ls-fin-0. Sans marque : titre, sans règle.

#### Ligne ajoutée à la fin du fichier [dp-fin-1]

**Après**

> - Clients d'un cabinet : PILIQI ne tient, pour un cabinet, de données que des sociétés qui sont ou ont été ses clients liés, et de leurs dossiers (décision de l'éditeur) ; avant l'acceptation, il n'en tient que le SIREN, l'adresse e-mail de l'invitation et les établissements et activités choisis au répertoire Sirene, effacés avec l'invitation (voir « Conservation et effacements ») ; l'e-mail de l'invitation nomme le cabinet, responsable de ces données, avec ses coordonnées, dit à quoi sert l'adresse, combien de temps elle se garde et les droits de la personne, et renvoie, pour ce que PILIQI traite pour le cabinet, à la politique de confidentialité de PILIQI ; hors son invitation, un cabinet n'ajoute dans PILIQI aucune donnée d'une société qui ne lui est pas liée (RGPD, art. 5, § 1, c et e, et 14, § 1, a et c, § 2, a et c, et § 3, b) (décision de Claude, option recommandée).

**Raison** : Plan dp-fin-1 (DROIT-e : RGPD, art. 5 et 14, texte officiel ; décision de l'éditeur, option A ; critique du plan, défaut B13). Ligne nouvelle, que cite lois-a-relire-suite.md (W30-12) par ses premiers mots « Clients d'un cabinet ». « et activités » suit la fenêtre « Inviter un client » (établissements et activités lus au répertoire Sirene) ; l'effacement de l'invitation est celui de conservation-et-effacements.md (invitations d'un cabinet). Marques : données des seuls clients liés : décision de l'éditeur ; le reste : décision de Claude, option recommandée. « sont ou ont été ses clients liés » garde dans la règle les dossiers au lien terminé, gardés dix ans (equipe-du-cabinet.md) ; la dernière phrase vise ce que le cabinet ajoute, hors son invitation, jamais ce qui se conserve.

### `.claude/rules/echanges-cabinet-client.md`

#### Ligne 29 [ex29] — questions : QW30-6

**Ce qui change**

- après « …pièces que le cabinet lui avait » : − « jointes), » ; + « jointes et celles que ses propres comptes y avaient jointes, toutes copiées), »
- après « …confirmation de la fin le dit » : − « (décision » ; + « (pièces jointes par ses comptes : décision de Claude, option recommandée, QW30-6 ; le reste : décision »

**Avant**

>   - À la fin du lien, une tâche de PILIQI, lancée dans la transaction de la fin, remet à la société une copie figée de ses échanges, un PDF « Échanges avec [dénomination du cabinet] du JJ/MM/AAAA au JJ/MM/AAAA » (fils et messages, demandes et questions du dossier avec leurs réponses et leurs dates, liste des dépôts, pièces que le cabinet lui avait jointes), rangée comme un livrable remis et gardée dix ans ; les échanges « Paie » vont dans une copie à part, lue par les seuls comptes de la société qui lisent la paie ; la confirmation de la fin le dit (décision de Claude, option recommandée).

**Après**

>   - À la fin du lien, une tâche de PILIQI, lancée dans la transaction de la fin, remet à la société une copie figée de ses échanges, un PDF « Échanges avec [dénomination du cabinet] du JJ/MM/AAAA au JJ/MM/AAAA » (fils et messages, demandes et questions du dossier avec leurs réponses et leurs dates, liste des dépôts, pièces que le cabinet lui avait jointes et celles que ses propres comptes y avaient jointes, toutes copiées), rangée comme un livrable remis et gardée dix ans ; les échanges « Paie » vont dans une copie à part, lue par les seuls comptes de la société qui lisent la paie ; la confirmation de la fin le dit (pièces jointes par ses comptes : décision de Claude, option recommandée, QW30-6 ; le reste : décision de Claude, option recommandée).

**Raison** : Plan ex29 (QW30-6, option a, suite de QW30-2 ; point de la fusion du lot 1) : rangées dans les tables du cabinet, les pièces que la société avait jointes ne lui seraient plus lisibles après la fin du lien ; la copie les porte. Elle ne compte pas dans la place (place-des-documents.md, pd14). Marque étendue avec le renvoi à la question ouverte.

### `.claude/rules/ecrans.md`

#### Ligne 100 [ek100]

**Ce qui change**

- après « …les pages de gestion du propriétaire » : − « (nouveau dossier ou client, » ; + « (invitations et demandes, avec « Inviter un client », »

**Avant**

>   - Dans l'espace du cabinet, le menu est le même pour chaque membre, sans les pages de gestion du propriétaire (nouveau dossier ou client, comptes des membres, journal d'audit du cabinet, abonnement, données personnelles, assistance) ; chaque page, « Portefeuille » et « Télécharger les documents » compris, n'y montre que les dossiers où ses rôles l'ouvrent, et « Membres et équipes » et « Identité du cabinet » s'y lisent sans aucun geste (voir « Équipe et dossiers du cabinet ») (décision de Claude, option recommandée). « Portefeuille » liste les seuls dossiers où le membre tient lui-même un rôle, chacun avec son rôle et ce que lit la liste « Dossiers » (voir « Isolation : lectures permises aux cabinets et entre cabinets et sociétés »), sans autre chiffre ; « Dossiers » reste la liste de tous les dossiers qu'il ouvre, tous pour le propriétaire, et les deux entrées restent au menu (décision de Claude, option recommandée).

**Après**

>   - Dans l'espace du cabinet, le menu est le même pour chaque membre, sans les pages de gestion du propriétaire (invitations et demandes, avec « Inviter un client », comptes des membres, journal d'audit du cabinet, abonnement, données personnelles, assistance) ; chaque page, « Portefeuille » et « Télécharger les documents » compris, n'y montre que les dossiers où ses rôles l'ouvrent, et « Membres et équipes » et « Identité du cabinet » s'y lisent sans aucun geste (voir « Équipe et dossiers du cabinet ») (décision de Claude, option recommandée). « Portefeuille » liste les seuls dossiers où le membre tient lui-même un rôle, chacun avec son rôle et ce que lit la liste « Dossiers » (voir « Isolation : lectures permises aux cabinets et entre cabinets et sociétés »), sans autre chiffre ; « Dossiers » reste la liste de tous les dossiers qu'il ouvre, tous pour le propriétaire, et les deux entrées restent au menu (décision de Claude, option recommandée).

**Raison** : Plan ek100 (A48 ; N2) : aucun dossier ne se crée à la main ; la page de gestion du propriétaire devient celle des invitations et des demandes ; « abonnement » reste. Aucune marque nouvelle.

### `.claude/rules/emails-audit-fichiers.md`

#### Ligne 86 [em86] — questions : E3

**Ce qui change**

- après « …EDI d'une CA3 (rejet ou accusé), » : − « la » ; + « l'ancienne »
- après « …ou accusé), la lettre de mission » : − « signée hors de PILIQI » ; + « papier déposée comme pièce du dossier »

**Avant**

>   - Sont aussi des fichiers reçus, contrôlés de même, le compte rendu du partenaire EDI d'une CA3 (rejet ou accusé), la lettre de mission signée hors de PILIQI et l'accusé ou le récépissé d'un dépôt noté (liasse, déclaration de résultats, comptes déposés au greffe) (décision de Claude).

**Après**

>   - Sont aussi des fichiers reçus, contrôlés de même, le compte rendu du partenaire EDI d'une CA3 (rejet ou accusé), l'ancienne lettre de mission papier déposée comme pièce du dossier et l'accusé ou le récépissé d'un dépôt noté (liasse, déclaration de résultats, comptes déposés au greffe) (décision de Claude).

**Raison** : Plan em86 (A46 ; E3, option a). Aucune marque nouvelle.

### `.claude/rules/equipe-du-cabinet.md`

#### Ligne 16 [eq16]

**Ce qui change**

- après « …donne et retire tous les rôles, » : − « crée les dossiers et »
- après « …les dossiers et compose l'équipe de » : − « chacun » ; + « chaque dossier, né d'un lien »

**Avant**

>   - Le propriétaire seul crée, suspend, réactive, retire et réintègre les comptes des membres du cabinet et leur redonne l'accès, selon les règles des comptes de PILIQI (identifiant de 8 chiffres ; le membre choisit toujours son mot de passe en sa présence, sur l'écran du propriétaire, à la création de son compte ou quand celui-ci lui redonne l'accès, et n'ouvre jamais son compte avec son identifiant). Il déclare la qualité de chacun, donne et retire tous les rôles, crée les dossiers et compose l'équipe de chacun ; aucun rôle ne donne de rôle.

**Après**

>   - Le propriétaire seul crée, suspend, réactive, retire et réintègre les comptes des membres du cabinet et leur redonne l'accès, selon les règles des comptes de PILIQI (identifiant de 8 chiffres ; le membre choisit toujours son mot de passe en sa présence, sur l'écran du propriétaire, à la création de son compte ou quand celui-ci lui redonne l'accès, et n'ouvre jamais son compte avec son identifiant). Il déclare la qualité de chacun, donne et retire tous les rôles, compose l'équipe de chaque dossier, né d'un lien ; aucun rôle ne donne de rôle.

**Raison** : Plan eq16 (A11 ; N1) : aucun dossier ne se crée à la main, il naît dans la transaction d'un lien (option A de l'éditeur : seulement ses clients liés) ; le propriétaire en compose l'équipe. Aucune marque nouvelle : la ligne ne change que qui fait quoi.

#### Ligne 30 [eq30]

**Ce qui change**

- après « …l'identification et le niveau de risque » : − « enregistrés. » ; + « enregistrés ; la vigilance du premier contact, faite avant l'invitation, s'enregistre dans le dossier né du lien avec sa date réelle, saisie, la date de l'enregistrement restant notée à part ; une invitation refusée, retirée ou expirée ne laisse aucun dossier, et le cabinet garde lui-même cette vigilance (vigilance du premier contact : décision de Claude, option recommandée). »

**Avant**

>     - Il tient la vigilance anti-blanchiment du dossier : identification du client et de son bénéficiaire effectif, niveau de risque, décision d'accepter ou de garder la mission ; la lettre de mission ne se signe qu'une fois l'identification et le niveau de risque enregistrés. Pour une personne politiquement exposée ou un pays listé, accepter ou garder la mission demande en plus l'accord du responsable du dispositif ou du propriétaire, inscrit au journal du dossier. Le niveau de risque se choisit, sans valeur précochée, parmi « Faible », « Moyen » et « Élevé » ; PILIQI montre à côté, sans choix, la vigilance qui en suit : « Vigilance standard » pour « Faible » et « Moyen », « Vigilance renforcée » pour « Élevé » et, quel que soit le niveau, pour une personne politiquement exposée ou un pays listé ; un niveau changé à une revue demande un motif, gardé avec elle ; PILIQI n'a ni vigilance simplifiée, ni grille de critères, ni score : le signataire choisit le niveau et consigne ses diligences dans la vigilance du dossier (NPLAB, § 21, 22, 35, 36 et 41, A20 et A22 ; code monétaire et financier, L. 561-10 et L. 561-10-1) (décision de Claude, option recommandée).

**Après**

>     - Il tient la vigilance anti-blanchiment du dossier : identification du client et de son bénéficiaire effectif, niveau de risque, décision d'accepter ou de garder la mission ; la lettre de mission ne se signe qu'une fois l'identification et le niveau de risque enregistrés ; la vigilance du premier contact, faite avant l'invitation, s'enregistre dans le dossier né du lien avec sa date réelle, saisie, la date de l'enregistrement restant notée à part ; une invitation refusée, retirée ou expirée ne laisse aucun dossier, et le cabinet garde lui-même cette vigilance (vigilance du premier contact : décision de Claude, option recommandée). Pour une personne politiquement exposée ou un pays listé, accepter ou garder la mission demande en plus l'accord du responsable du dispositif ou du propriétaire, inscrit au journal du dossier. Le niveau de risque se choisit, sans valeur précochée, parmi « Faible », « Moyen » et « Élevé » ; PILIQI montre à côté, sans choix, la vigilance qui en suit : « Vigilance standard » pour « Faible » et « Moyen », « Vigilance renforcée » pour « Élevé » et, quel que soit le niveau, pour une personne politiquement exposée ou un pays listé ; un niveau changé à une revue demande un motif, gardé avec elle ; PILIQI n'a ni vigilance simplifiée, ni grille de critères, ni score : le signataire choisit le niveau et consigne ses diligences dans la vigilance du dossier (NPLAB, § 21, 22, 35, 36 et 41, A20 et A22 ; code monétaire et financier, L. 561-10 et L. 561-10-1) (décision de Claude, option recommandée).

**Raison** : Plan eq30 (A13 ; C23, option a ; Q8) : sans dossier avant le lien, la vigilance faite avant l'invitation entre dans le dossier né du lien avec sa date réelle ; l'ordre « vigilance, puis signature » reste. Marque nommée sur la seule partie nouvelle, placée au milieu de la ligne ; la marque de fin de ligne reste.

#### Ligne 44 [eq44]

**Ce qui change**

- après « …factures d'honoraires de ce client dans » : − « l'établissement de facturation » ; + « chaque établissement du cabinet où le dossier a une fiche »
- après « …autres documents ni la caisse de » : − « cet établissement » ; + « ces établissements »

**Avant**

>     - Dans l'onglet « Mission » du dossier, le signataire et le chef de mission lisent aussi les factures d'honoraires de ce client dans l'établissement de facturation (numéro, date, montant, restant dû, retard), sans que cela leur ouvre les autres documents ni la caisse de cet établissement (voir « Isolation : lectures permises aux cabinets et entre cabinets et sociétés ») (décision de Claude).

**Après**

>     - Dans l'onglet « Mission » du dossier, le signataire et le chef de mission lisent aussi les factures d'honoraires de ce client dans chaque établissement du cabinet où le dossier a une fiche (numéro, date, montant, restant dû, retard), sans que cela leur ouvre les autres documents ni la caisse de ces établissements (voir « Isolation : lectures permises aux cabinets et entre cabinets et sociétés ») (décision de Claude).

**Raison** : Plan eq44 (critique du plan, défaut B8 ; K6, option a) : un dossier peut avoir une fiche dans plusieurs établissements de facturation (historique, l. 64) ; l'onglet « Mission » les lit toutes, comme isolation-cabinets.md (ic40). La marque « (décision de Claude) » reste.

#### Ligne 59 [eq59] — questions : QW30-9

**Ce qui change**

- après « …Dossiers du cabinet : un cabinet » : − « tient ses dossiers par SIREN, liés ou non, et, à part, » ; + « ne tient de dossier que d'une société qui est ou a été son client lié, un par SIREN, « lié » ou « au lien terminé » (décision de l'éditeur) ; aucun dossier ne se crée à la main : il naît seulement dans la transaction d'un lien (décision de Claude, option recommandée) ; »
- après « …à part, le foyer fiscal d'un » : − « dirigeant, avec sa propre équipe ; seul le propriétaire crée un dossier. » ; + « dirigeant se rattache au dossier d'un client lié (voir « Autres missions du cabinet ») (décision de Claude, option recommandée, QW30-9). »

**Avant**

> - Dossiers du cabinet : un cabinet tient ses dossiers par SIREN, liés ou non, et, à part, le foyer fiscal d'un dirigeant, avec sa propre équipe ; seul le propriétaire crée un dossier. Le SIREN d'un dossier est unique dans le cabinet seulement, jamais dans tout le logiciel. Aucun dossier ne se crée au SIREN du cabinet lui-même, dont la comptabilité se tient dans l'espace de sa société (voir « Comptabilité de la société ») (décision de Claude, option recommandée).

**Après**

> - Dossiers du cabinet : un cabinet ne tient de dossier que d'une société qui est ou a été son client lié, un par SIREN, « lié » ou « au lien terminé » (décision de l'éditeur) ; aucun dossier ne se crée à la main : il naît seulement dans la transaction d'un lien (décision de Claude, option recommandée) ; le foyer fiscal d'un dirigeant se rattache au dossier d'un client lié (voir « Autres missions du cabinet ») (décision de Claude, option recommandée, QW30-9). Le SIREN d'un dossier est unique dans le cabinet seulement, jamais dans tout le logiciel. Aucun dossier ne se crée au SIREN du cabinet lui-même, dont la comptabilité se tient dans l'espace de sa société (voir « Comptabilité de la société ») (décision de Claude, option recommandée).

**Raison** : Plan eq59 (décision de l'éditeur, option A : aucun dossier, aucune fiche, aucune facture hors des clients liés ; A14 ; N5 ; N6 ; C16) : « liés ou non », le foyer « à part » et « seul le propriétaire crée un dossier » disparaissent ; « Dossiers du cabinet », l'unicité du SIREN dans le cabinet seulement et le refus du SIREN du cabinet restent mot pour mot. Marques : décision de l'éditeur sur les seuls clients liés ; naissance par le lien (Q8) et foyer rattaché (QW30-9, option a) : décision de Claude, option recommandée ; la marque de fin reste.

#### Ligne 60 [eq60]

**Ce qui change**

- après « …  - » : − « Créer un dossier ne lit jamais les sociétés inscrites : le dossier naît non lié et ne contient que ce que le cabinet saisit. Seul le geste « Inviter sur PILIQI » apprend » ; + « Seul l'envoi d'une invitation par « Inviter un client » apprend au cabinet »
- après « …être invité par votre cabinet. » » : − « et le dossier reste non lié. » ; + « ; une invitation refusée, retirée ou expirée ne fait naître aucun dossier (invitation sans dossier : décision de Claude, option recommandée ; le reste : décision de l'éditeur). »

**Avant**

>   - Créer un dossier ne lit jamais les sociétés inscrites : le dossier naît non lié et ne contient que ce que le cabinet saisit. Seul le geste « Inviter sur PILIQI » apprend que le SIREN est inscrit, l'invitation devenant alors une demande de rattachement ; pour le SIREN d'une société inscrite comme cabinet, l'invitation reçoit le refus « Ce SIREN ne peut pas être invité par votre cabinet. » et le dossier reste non lié.

**Après**

>   - Seul l'envoi d'une invitation par « Inviter un client » apprend au cabinet que le SIREN est inscrit, l'invitation devenant alors une demande de rattachement ; pour le SIREN d'une société inscrite comme cabinet, l'invitation reçoit le refus « Ce SIREN ne peut pas être invité par votre cabinet. » ; une invitation refusée, retirée ou expirée ne fait naître aucun dossier (invitation sans dossier : décision de Claude, option recommandée ; le reste : décision de l'éditeur).

**Raison** : Plan eq60 (A15 ; N2 ; C23) : ligne « à retirer » (création d'un dossier non lié) remplacée sur place par la règle qui en reste : seul l'envoi de « Inviter un client » révèle un SIREN inscrit ; message de refus gardé mot pour mot. La ligne n'avait pas de marque, donc décision de l'éditeur, qui reste pour son début et se dit ; marque de Claude nommée sur la seule dernière phrase.

#### Ligne 61 [eq61]

**Ce qui change**

- après « …  - Un dossier est » : − « non lié, en invitation, lié ou au lien terminé. L'acceptation d'un lien et le » ; + « « lié » ou « au lien terminé ». Il naît, sans équipe, dans la transaction qui fait naître le lien : acceptation d'une invitation avec « Votre comptable », ajout de « Votre comptable » par une société dont l'invitation est « En attente », acceptation d'une demande ou »
- après « …lien et le rattachement d'une déclaration » : − « créent le dossier de ce SIREN, ou relient celui qui existe, sans équipe » ; + « ; un dossier au lien terminé du même SIREN y est relié et redevient « lié », avec son historique et ses travaux, sans jamais lire les données de l'ancienne société quand une nouvelle société du même SIREN s'est inscrite, son équipe se recomposant, l'identification du client se refaisant et une nouvelle lettre de mission se signant dans « Mon cabinet » ; aucun dossier ne naît d'une invitation envoyée, refusée, retirée ou expirée, ni d'une validation sans « Votre comptable » ; une invitation refusée par un ancien client laisse son dossier tel quel ; l'unicité (cabinet, SIREN) tient deux naissances en même temps (voir « Tables de la base, suite ») »
- après « …existe, sans équipe ; le propriétaire » : − « la compose. » ; + « compose l'équipe (deux états et équipe composée par le propriétaire : décision de l'éditeur ; le reste : décision de Claude, option recommandée). »

**Avant**

>   - Un dossier est non lié, en invitation, lié ou au lien terminé. L'acceptation d'un lien et le rattachement d'une déclaration créent le dossier de ce SIREN, ou relient celui qui existe, sans équipe ; le propriétaire la compose.

**Après**

>   - Un dossier est « lié » ou « au lien terminé ». Il naît, sans équipe, dans la transaction qui fait naître le lien : acceptation d'une invitation avec « Votre comptable », ajout de « Votre comptable » par une société dont l'invitation est « En attente », acceptation d'une demande ou rattachement d'une déclaration ; un dossier au lien terminé du même SIREN y est relié et redevient « lié », avec son historique et ses travaux, sans jamais lire les données de l'ancienne société quand une nouvelle société du même SIREN s'est inscrite, son équipe se recomposant, l'identification du client se refaisant et une nouvelle lettre de mission se signant dans « Mon cabinet » ; aucun dossier ne naît d'une invitation envoyée, refusée, retirée ou expirée, ni d'une validation sans « Votre comptable » ; une invitation refusée par un ancien client laisse son dossier tel quel ; l'unicité (cabinet, SIREN) tient deux naissances en même temps (voir « Tables de la base, suite ») ; le propriétaire compose l'équipe (deux états et équipe composée par le propriétaire : décision de l'éditeur ; le reste : décision de Claude, option recommandée).

**Raison** : Plan eq61 (N1 ; A16 ; PO10, option a ; C9, option a ; décision de l'éditeur, option A : plus d'état « non lié » ni « en invitation ») : le dossier naît dans la transaction du lien et un ancien dossier se relie. La ligne n'avait pas de marque : les deux états et l'équipe composée par le propriétaire restent décision de l'éditeur ; naissance, retour d'un ancien client, invitations sans dossier et unicité : décision de Claude, option recommandée, marque nommée pour ne pas changer celle du reste.

#### Ligne 63 [eq63]

**Ce qui change**

- après « …du cabinet, choisi par le propriétaire » : − « à la création du dossier, » ; + « dans « Inviter un client » ou, pour une demande de la société, dans la fenêtre où il l'accepte, »
- après « …d'office quand le cabinet n'en a » : − « qu'un, et que lui seul change » ; + « qu'un ; pour le rattachement d'une déclaration, le siège du cabinet s'il est ouvert, sinon le plus ancien de ses établissements ouverts ; un dossier relié garde le sien s'il est encore ouvert, sinon prend celui du nouveau lien ; lui seul le change, jamais sur un dossier au lien terminé »

**Avant**

>   - Chaque dossier porte un établissement de facturation du cabinet, choisi par le propriétaire à la création du dossier, proposé d'office quand le cabinet n'en a qu'un, et que lui seul change ; la fiche client et chaque facture d'honoraires du dossier se font dans cet établissement ; un changement vaut pour les factures suivantes, jamais pour une facture émise, et n'ouvre à aucun membre, à ce seul titre, la caisse ni les documents de cet établissement (décision de Claude, option recommandée).

**Après**

>   - Chaque dossier porte un établissement de facturation du cabinet, choisi par le propriétaire dans « Inviter un client » ou, pour une demande de la société, dans la fenêtre où il l'accepte, proposé d'office quand le cabinet n'en a qu'un ; pour le rattachement d'une déclaration, le siège du cabinet s'il est ouvert, sinon le plus ancien de ses établissements ouverts ; un dossier relié garde le sien s'il est encore ouvert, sinon prend celui du nouveau lien ; lui seul le change, jamais sur un dossier au lien terminé ; la fiche client et chaque facture d'honoraires du dossier se font dans cet établissement ; un changement vaut pour les factures suivantes, jamais pour une facture émise, et n'ouvre à aucun membre, à ce seul titre, la caisse ni les documents de cet établissement (décision de Claude, option recommandée).

**Raison** : Plan eq63 (K4, option a ; A17 ; PO2, option a ; C10, option a) : le dossier ne se crée plus à la main, l'établissement de facturation se choisit à l'invitation, à l'acceptation d'une demande ou d'office au rattachement d'une déclaration. « Premier établissement ouvert » du plan écrit « le plus ancien de ses établissements ouverts » pour être sans ambiguïté, et le dossier relié dont l'établissement est fermé prend celui du nouveau lien (même option). La ligne entière est déjà « (décision de Claude, option recommandée) », qui couvre l'ajout.

#### Ligne 64 [eq64]

**Ce qui change**

- après « …établissement ou reprend celle qui y » : − « existe » ; + « existe, chaque fiche portant la référence de son dossier (voir « Tables de la base, suite ») »
- après « …Mission » lit les factures de » : − « chaque ligne de l'historique, » ; + « toutes les fiches du dossier, »

**Avant**

>     - Le dossier garde l'historique de ses établissements de facturation, en ajout seul (établissement, fiche client visée par (etablissement_id, client_id), date) ; changer d'établissement crée, dans la même transaction, la fiche client dans le nouvel établissement ou reprend celle qui y existe ; l'onglet « Mission » lit les factures de chaque ligne de l'historique, chacune filtrée par son établissement et sa fiche (décision de Claude, option recommandée).

**Après**

>     - Le dossier garde l'historique de ses établissements de facturation, en ajout seul (établissement, fiche client visée par (etablissement_id, client_id), date) ; changer d'établissement crée, dans la même transaction, la fiche client dans le nouvel établissement ou reprend celle qui y existe, chaque fiche portant la référence de son dossier (voir « Tables de la base, suite ») ; l'onglet « Mission » lit les factures de toutes les fiches du dossier, chacune filtrée par son établissement et sa fiche (décision de Claude, option recommandée).

**Raison** : Plan eq64 (K6, option a ; D3) : la fiche client porte une référence composée vers son dossier ; l'onglet « Mission » lit toutes les fiches du dossier, comme isolation-cabinets.md (ic40). La ligne entière est déjà « (décision de Claude, option recommandée) ».

#### Ligne 65 [eq65]

**Ce qui change**

- après « …- La fiche client d'un dossier » : + « lié »
- après « …dans cet établissement, comme toute facture » : + « ; aucune nouvelle fiche ni facture sans dossier lié (voir `cabinets-suite.md`, « Seulement ses clients liés ») »
- après « …« Facturer » : décision de » : − « Claude). » ; + « Claude ; aucune fiche ni facture sans dossier lié : décision de l'éditeur). »

**Avant**

>     - La fiche client d'un dossier se crée par le propriétaire du cabinet ou par un membre de l'équipe du dossier qui a, dans l'établissement de facturation, l'autorisation de créer un client ; la facture d'honoraires s'émet par le propriétaire du cabinet ou par un membre à qui il coche « Facturer » dans cet établissement, comme toute facture (fiche client : décision de Claude, option recommandée ; « Facturer » : décision de Claude).

**Après**

>     - La fiche client d'un dossier lié se crée par le propriétaire du cabinet ou par un membre de l'équipe du dossier qui a, dans l'établissement de facturation, l'autorisation de créer un client ; la facture d'honoraires s'émet par le propriétaire du cabinet ou par un membre à qui il coche « Facturer » dans cet établissement, comme toute facture ; aucune nouvelle fiche ni facture sans dossier lié (voir `cabinets-suite.md`, « Seulement ses clients liés ») (fiche client : décision de Claude, option recommandée ; « Facturer » : décision de Claude ; aucune fiche ni facture sans dossier lié : décision de l'éditeur).

**Raison** : Plan eq65 (B5 ; N3 ; C4 ; décision de l'éditeur, option A : aucune fiche ni facture hors des clients liés). Écart avec la marque du plan : « aucune nouvelle fiche ni facture sans dossier lié » est la décision de l'éditeur (cabinets.md la marque ainsi, point cb26), d'où « décision de l'éditeur » sur cette seule partie ; « nouvelle » parce que les fiches et factures déjà nées restent après la fin du lien. Les marques existantes restent.

#### Ligne 69 [eq69] — questions : E3

**Ce qui change**

- après « …mission. ») ; un client qui » : − « n'est pas sur PILIQI la signe hors de PILIQI, le signataire déposant le PDF signé et la date de cette signature, et la page dit « Signée hors de PILIQI le JJ/MM/AAAA » » ; + « arrive avec une lettre de mission papier la signe de nouveau dans « Mon cabinet » ; l'ancienne lettre papier se dépose comme pièce du dossier, avec sa date, sans valoir signature, et aucun honoraire ne se propose avant la nouvelle signature (voir « Production comptable du cabinet ») »
- après « …le JJ/MM/AAAA » (signature du client » : + « et lettre papier »

**Avant**

>     - Le signataire signe d'abord, avec la double authentification redemandée, une fois enregistrés l'identification du client, son niveau de risque et la case de l'article 163 ; puis seul le propriétaire du client la signe, dans « Mon cabinet », avec la double authentification, son nom et sa qualité (président, gérant…) tapés (« Seul le propriétaire de la société signe la lettre de mission. ») ; un client qui n'est pas sur PILIQI la signe hors de PILIQI, le signataire déposant le PDF signé et la date de cette signature, et la page dit « Signée hors de PILIQI le JJ/MM/AAAA » (signature du client : décision de Claude, option recommandée).

**Après**

>     - Le signataire signe d'abord, avec la double authentification redemandée, une fois enregistrés l'identification du client, son niveau de risque et la case de l'article 163 ; puis seul le propriétaire du client la signe, dans « Mon cabinet », avec la double authentification, son nom et sa qualité (président, gérant…) tapés (« Seul le propriétaire de la société signe la lettre de mission. ») ; un client qui arrive avec une lettre de mission papier la signe de nouveau dans « Mon cabinet » ; l'ancienne lettre papier se dépose comme pièce du dossier, avec sa date, sans valoir signature, et aucun honoraire ne se propose avant la nouvelle signature (voir « Production comptable du cabinet ») (signature du client et lettre papier : décision de Claude, option recommandée).

**Raison** : Plan eq69 (A19 ; C11 ; E3, option a appliquée en attendant la réponse de l'éditeur) : le client hors de PILIQI n'existe plus ; la lettre papier d'un client lié se signe de nouveau dans « Mon cabinet ». La marque existante s'étend à la lettre papier, sans code de question.

#### Ligne 72 [eq72] — questions : E1

**Ce qui change**

- après « …aux partages du client : le » : − « cabinet garde en lecture son dossier de révision et ses livrables, et » ; + « dossier passe « au lien terminé », en lecture seule, gardé dix ans, sans plus aucune facture (décision de l'éditeur) ; son équipe le lit selon ses rôles, dossier de révision, production, livrables, FEC, téléchargements et export compris ; ses mois se figent encore d'eux-mêmes et l'exercice inachevé se termine hors de PILIQI ; s'y refusent tout geste de production, toute échéance nouvelle, toute ligne d'« Honoraires à facturer », facture, provision, dépôt, question ou lettre de mission et tout changement d'établissement de facturation ; restent permis la note de la fin de la relation, sur une facture déjà émise l'avoir, le paiement noté, le lien de paiement et la relance, sur une provision non imputée, la note de sa répartition et l'avoir d'acompte de sa part rendue, et, sur un crédit, son imputation et son remboursement noté ; le dossier ne fait plus naître d'entrée dans l'« À faire » de l'espace du cabinet, hors la fin de la relation à noter et la provision ou le crédit à régler (voir « Production comptable du cabinet ») (décision de Claude, option recommandée) ; »

**Avant**

>   - À la fin d'un lien, le dossier et son équipe restent au cabinet, sans plus aucun accès aux pièces ni aux partages du client : le cabinet garde en lecture son dossier de révision et ses livrables, et le client garde les livrables qui lui ont été remis et les CA3 déposées pour lui (voir « Déclaration de TVA »).

**Après**

>   - À la fin d'un lien, le dossier et son équipe restent au cabinet, sans plus aucun accès aux pièces ni aux partages du client : le dossier passe « au lien terminé », en lecture seule, gardé dix ans, sans plus aucune facture (décision de l'éditeur) ; son équipe le lit selon ses rôles, dossier de révision, production, livrables, FEC, téléchargements et export compris ; ses mois se figent encore d'eux-mêmes et l'exercice inachevé se termine hors de PILIQI ; s'y refusent tout geste de production, toute échéance nouvelle, toute ligne d'« Honoraires à facturer », facture, provision, dépôt, question ou lettre de mission et tout changement d'établissement de facturation ; restent permis la note de la fin de la relation, sur une facture déjà émise l'avoir, le paiement noté, le lien de paiement et la relance, sur une provision non imputée, la note de sa répartition et l'avoir d'acompte de sa part rendue, et, sur un crédit, son imputation et son remboursement noté ; le dossier ne fait plus naître d'entrée dans l'« À faire » de l'espace du cabinet, hors la fin de la relation à noter et la provision ou le crédit à régler (voir « Production comptable du cabinet ») (décision de Claude, option recommandée) ; le client garde les livrables qui lui ont été remis et les CA3 déposées pour lui (voir « Déclaration de TVA »).

**Raison** : Plan eq72 (décision de l'éditeur : dossier au lien terminé en lecture seule, aucune nouvelle facture ; A20 ; N4 ; PO15, option a ; C8, option a ; C10, option a ; E1, version stricte en attendant la réponse ; critique du plan, défaut A2). Gardés : « sans plus aucun accès aux pièces ni aux partages du client », le dossier de révision et les livrables en lecture, et « le client garde les livrables qui lui ont été remis et les CA3 déposées pour lui (voir « Déclaration de TVA ») », qui reste sans marque (décision de l'éditeur). L'« À faire » est limité à l'espace du cabinet : les factures émises restent relançables (pr30). Marques : lecture seule et aucune facture : décision de l'éditeur ; lecture par l'équipe, figement, gestes refusés et permis, « À faire » : décision de Claude, option recommandée. À la fusion : les gestes permis sur un crédit après la fin du lien sont ceux de `cabinets-suite.md` (« Restent permis, même le lien fini »), de la garde de `tables-de-la-base-suite.md` et de la ligne « Fin du lien et honoraires » : son imputation sur une facture encore due et son remboursement noté, pour tout crédit du client ; la ligne ne nommait que le remboursement noté du crédit de la provision, ce qui aurait refusé l'imputation que les trois autres règles demandent.

#### Ligne 76 [eq76] — questions : QW30-8

**Ce qui change**

- après « …demande à la fin d'un lien » : + « en deux choix, « La relation a pris fin le JJ/MM/AAAA » ou « La relation continue hors de PILIQI » ; dans le second, les cinq ans ne partent pas, les revues s'arrêtent et la note reste possible plus tard sur le dossier au lien terminé ; le refus de la mission, noté par le propriétaire ou le signataire, met fin au lien et fait partir les cinq ans de sa date ; au départ ou à la révocation du cabinet, voir `cabinets-suite.md`, « Départ d'un cabinet » »

**Avant**

>     - La vigilance anti-blanchiment d'un dossier (identification du client et de son bénéficiaire effectif, copies et extraits, niveau de risque, revues, décisions, accords du responsable du dispositif) se garde cinq ans après la fin de la relation avec le client ou le refus de la mission, puis s'efface ; la fin de la relation est la date que le propriétaire ou le signataire note dans le dossier, et que l'« À faire » du propriétaire lui demande à la fin d'un lien (CMF, L. 561-12 ; règlement (UE) 2024/1624, art. 77, à partir du 10/07/2027 ; RGPD, art. 5, § 1, e) (décision de Claude, option recommandée).

**Après**

>     - La vigilance anti-blanchiment d'un dossier (identification du client et de son bénéficiaire effectif, copies et extraits, niveau de risque, revues, décisions, accords du responsable du dispositif) se garde cinq ans après la fin de la relation avec le client ou le refus de la mission, puis s'efface ; la fin de la relation est la date que le propriétaire ou le signataire note dans le dossier, et que l'« À faire » du propriétaire lui demande à la fin d'un lien en deux choix, « La relation a pris fin le JJ/MM/AAAA » ou « La relation continue hors de PILIQI » ; dans le second, les cinq ans ne partent pas, les revues s'arrêtent et la note reste possible plus tard sur le dossier au lien terminé ; le refus de la mission, noté par le propriétaire ou le signataire, met fin au lien et fait partir les cinq ans de sa date ; au départ ou à la révocation du cabinet, voir `cabinets-suite.md`, « Départ d'un cabinet » (CMF, L. 561-12 ; règlement (UE) 2024/1624, art. 77, à partir du 10/07/2027 ; RGPD, art. 5, § 1, e) (décision de Claude, option recommandée).

**Raison** : Plan eq76 (K2, option a ; A21, « retirer le refus » écarté par K2 ; C7, option a ; PO15, option a ; DROIT-c : CMF, L. 561-12, cinq ans après la cessation de la relation). « se garde cinq ans après la fin de la relation avec le client ou le refus de la mission », cité par lois-a-relire.md, reste mot pour mot. « Revues annuelles » du plan devient « les revues » : leur délai se règle en mois par le cabinet, sans défaut (l. 51). La ligne entière est déjà « (décision de Claude, option recommandée) ». À la fusion : renvoi vers `cabinets-suite.md`, « Départ d'un cabinet », où la date de la fin du lien tient lieu, pour l'effacement de la vigilance par PILIQI, de la fin de la relation que personne ne peut plus noter quand le départ ou la révocation met la société du cabinet en lecture seule (QW30-8, option a).

### `.claude/rules/facture-electronique.md`

#### Ligne 28 [fe28]

**Ce qui change**

- après « …  - Le cabinet » : − « peut recevoir, pour ses dossiers non liés, les factures d'une ou de plusieurs autres plateformes agréées (UBL, CII, Factur-X). » ; + « ne reçoit, pour ses clients, aucune facture d'une autre plateforme agréée : il ne lit les factures d'un client lié que par ce que le lien lui ouvre (voir « Cabinets d'expertise comptable ») (décision de l'éditeur). »

**Avant**

>   - Le cabinet peut recevoir, pour ses dossiers non liés, les factures d'une ou de plusieurs autres plateformes agréées (UBL, CII, Factur-X).

**Après**

>   - Le cabinet ne reçoit, pour ses clients, aucune facture d'une autre plateforme agréée : il ne lit les factures d'un client lié que par ce que le lien lui ouvre (voir « Cabinets d'expertise comptable ») (décision de l'éditeur).

**Raison** : Plan fe28 (A40 ; décision de l'éditeur, option A : plus de dossier non lié) : ligne « à retirer » remplacée sur place par la règle qui en reste. Limité aux factures du client : le cabinet dépose aussi lui-même des pièces dans un dossier (relevé importé, lettre papier). Marque « (décision de l'éditeur) » ajoutée, comme le demande le plan, la ligne n'en ayant pas.

### `.claude/rules/inscription-et-verification.md`

#### Ligne 71 [iv71]

**Ce qui change**

- après « …activité, et y facture ses honoraires » : + « à ses seuls clients liés »

**Avant**

>   - Un cabinet d'expertise comptable a ses établissements, créés à l'inscription comme ceux de toute société, sans aucune activité, et y facture ses honoraires avec le moteur de vente de toutes les sociétés (numérotation de l'établissement, calcul ligne par ligne, avoirs, paiements, relances, caisse sécurisée et clôtures, facture électronique) ; sa page du lien d'inscription ne montre ni activité, ni caisse, ni étape de vente, son propriétaire facturant d'office dans chaque établissement du cabinet, et qui facture dans ces établissements suit « Cabinets d'expertise comptable » et « Comptes et équipe » (décision de l'éditeur, précisée par Claude, option recommandée).

**Après**

>   - Un cabinet d'expertise comptable a ses établissements, créés à l'inscription comme ceux de toute société, sans aucune activité, et y facture ses honoraires à ses seuls clients liés avec le moteur de vente de toutes les sociétés (numérotation de l'établissement, calcul ligne par ligne, avoirs, paiements, relances, caisse sécurisée et clôtures, facture électronique) ; sa page du lien d'inscription ne montre ni activité, ni caisse, ni étape de vente, son propriétaire facturant d'office dans chaque établissement du cabinet, et qui facture dans ces établissements suit « Cabinets d'expertise comptable » et « Comptes et équipe » (décision de l'éditeur, précisée par Claude, option recommandée).

**Raison** : Décision de l'éditeur : le cabinet facture ses honoraires à ses seuls clients liés (B4) ; la marque de la ligne couvre l'ajout ; le reste (W29) ne change pas.

### `.claude/rules/isolation-cabinets.md`

#### Ligne 33 [ic33]

**Ce qui change**

- après « …de la société d'un client lié » : − « (active, suspendue, résiliée, close), » ; + « (active ou suspendue), »

**Avant**

>     - dans l'espace du cabinet (accueil, liste des dossiers, dossier et sa comptabilité), pour le propriétaire et les membres de l'équipe du dossier, le seul état de la société d'un client lié (active, suspendue, résiliée, close), lu dans la société par le lien actif (décision de Claude), et, pour régler ce que le cabinet y voit et y fait, le seul fait qu'elle a pris ce jour-là « Comptabilité », « Charges » ou « TVA en temps réel », lu dans `fonctions_societe` par le lien actif, jamais ses dates, ses prix, ses options, sa place des documents ni ses autres fonctions (décision de Claude, option recommandée) ; le cabinet écrit aussi, par le lien actif, dans la place des documents de la société d'un client lié, la seule taille d'un fichier qu'il dépose chez elle et qui y compte (pièce d'une charge ou d'une note de frais ; voir « Place des documents déposés »), par la seule fonction de la base `SECURITY DEFINER` qui ajoute un envoi, appelée dans le contexte de cette société que pose son geste, après la relecture sous verrou du lien actif et du cabinet actif ; elle ne lui rend que l'acceptation de l'envoi, jamais la place, un pourcentage ni un seuil, et l'envoi s'inscrit au journal d'audit de la société ; le dépôt de l'expert-comptable déclaré, fait dans l'espace de la société, s'ajoute de même à `place_documents` de cette société, dans son contexte, par la même fonction, sans jamais s'y refuser (dépôt compté chez le client : décision de l'éditeur ; le reste : décision de Claude, option recommandée) ;

**Après**

>     - dans l'espace du cabinet (accueil, liste des dossiers, dossier et sa comptabilité), pour le propriétaire et les membres de l'équipe du dossier, le seul état de la société d'un client lié (active ou suspendue), lu dans la société par le lien actif (décision de Claude), et, pour régler ce que le cabinet y voit et y fait, le seul fait qu'elle a pris ce jour-là « Comptabilité », « Charges » ou « TVA en temps réel », lu dans `fonctions_societe` par le lien actif, jamais ses dates, ses prix, ses options, sa place des documents ni ses autres fonctions (décision de Claude, option recommandée) ; le cabinet écrit aussi, par le lien actif, dans la place des documents de la société d'un client lié, la seule taille d'un fichier qu'il dépose chez elle et qui y compte (pièce d'une charge ou d'une note de frais ; voir « Place des documents déposés »), par la seule fonction de la base `SECURITY DEFINER` qui ajoute un envoi, appelée dans le contexte de cette société que pose son geste, après la relecture sous verrou du lien actif et du cabinet actif ; elle ne lui rend que l'acceptation de l'envoi, jamais la place, un pourcentage ni un seuil, et l'envoi s'inscrit au journal d'audit de la société ; le dépôt de l'expert-comptable déclaré, fait dans l'espace de la société, s'ajoute de même à `place_documents` de cette société, dans son contexte, par la même fonction, sans jamais s'y refuser (dépôt compté chez le client : décision de l'éditeur ; le reste : décision de Claude, option recommandée) ;

**Raison** : K1 : la résiliation et la clôture d'une société cliente mettent fin au lien, qui ne lit donc plus qu'une société active ou suspendue (D4 passé « à changer ») ; le reste de la ligne, dont le texte du lot 1 sur la place, ne change pas.

#### Ligne 39 [ic39] — questions : QW30-10

**Ce qui change**

- après « …fiche client d'un client lié depuis » : − « la lettre de mission de »
- après « …la reprendre (décision de Claude, option » : − « recommandée), » ; + « recommandée, QW30-10), »
- après « …l'équipe de ce dossier qui le » : − « fait » ; + « fait, et, pour la garde « client lié », le seul état du lien du dossier de la fiche, relu dans le cabinet sous verrou partagé dans la transaction de l'écriture, jamais rien d'une société inscrite (voir `cabinets-suite.md`, « Seulement ses clients liés ») (décision de Claude, option recommandée) »

**Avant**

>     - dans un établissement du cabinet, pour créer la fiche client d'un client lié depuis la lettre de mission de son dossier, ou la reprendre (décision de Claude, option recommandée), son identité légale (dénomination, SIREN, n° de TVA, adresse du siège), copiée dans la fiche au moment du geste, pour le propriétaire et le membre de l'équipe de ce dossier qui le fait ;

**Après**

>     - dans un établissement du cabinet, pour créer la fiche client d'un client lié depuis son dossier, ou la reprendre (décision de Claude, option recommandée, QW30-10), son identité légale (dénomination, SIREN, n° de TVA, adresse du siège), copiée dans la fiche au moment du geste, pour le propriétaire et le membre de l'équipe de ce dossier qui le fait, et, pour la garde « client lié », le seul état du lien du dossier de la fiche, relu dans le cabinet sous verrou partagé dans la transaction de l'écriture, jamais rien d'une société inscrite (voir `cabinets-suite.md`, « Seulement ses clients liés ») (décision de Claude, option recommandée) ;

**Raison** : QW30-10, option a : la fiche naît du dossier, sans lettre de mission signée dans PILIQI (même règle que cabinets.md, point cb26) ; lecture de la garde « client lié » (B10, N3, critique-du-releve § 2.6), marquée sur la seule partie nouvelle.

#### Ligne 40 [ic40] — questions : QW30-7

**Ce qui change**

- après « …mission, les factures d'honoraires de ce » : − « client dans l'établissement de facturation du dossier » ; + « client, de toutes les fiches du dossier, dans chaque établissement de facturation qu'il a eu »
- après « …dû, retard), lues par une requête » : − « filtrée par cet » ; + « filtrée, pour chaque fiche, par son »
- après « …par cet établissement et par la » : − « fiche client du dossier, » ; + « fiche, que la référence de la fiche vers le dossier désigne, »
- après « …autres documents ni la caisse de » : − « cet établissement (décision de Claude). » ; + « ces établissements (décision de Claude) ; de même, dans l'espace du cabinet, pour son propriétaire, l'« À faire » « [Client] : [montant] de provision ou de crédit reste à régler depuis la fin du lien. », qui lit le seul montant que le dossier en garde, et la liste de « Quitter PILIQI », qui lit dans chaque établissement du cabinet, l'un après l'autre, les provisions non imputées, les crédits et les factures encore dues de ses clients, sur leurs index (voir « Tables de la base, suite »), sans ouvrir les autres documents ni la caisse (décision de Claude, option recommandée). »

**Avant**

>     - dans l'onglet « Mission » d'un dossier, pour le propriétaire, le signataire et le chef de mission, les factures d'honoraires de ce client dans l'établissement de facturation du dossier (numéro, date, montant, restant dû, retard), lues par une requête filtrée par cet établissement et par la fiche client du dossier, sur l'index (etablissement_id, client_id, date) et dans `totaux_a_encaisser`, sans ouvrir à ce titre les autres documents ni la caisse de cet établissement (décision de Claude).

**Après**

>     - dans l'onglet « Mission » d'un dossier, pour le propriétaire, le signataire et le chef de mission, les factures d'honoraires de ce client, de toutes les fiches du dossier, dans chaque établissement de facturation qu'il a eu (numéro, date, montant, restant dû, retard), lues par une requête filtrée, pour chaque fiche, par son établissement et par la fiche, que la référence de la fiche vers le dossier désigne, sur l'index (etablissement_id, client_id, date) et dans `totaux_a_encaisser`, sans ouvrir à ce titre les autres documents ni la caisse de ces établissements (décision de Claude) ; de même, dans l'espace du cabinet, pour son propriétaire, l'« À faire » « [Client] : [montant] de provision ou de crédit reste à régler depuis la fin du lien. », qui lit le seul montant que le dossier en garde, et la liste de « Quitter PILIQI », qui lit dans chaque établissement du cabinet, l'un après l'autre, les provisions non imputées, les crédits et les factures encore dues de ses clients, sur leurs index (voir « Tables de la base, suite »), sans ouvrir les autres documents ni la caisse (décision de Claude, option recommandée).

**Raison** : K6, option a : l'onglet « Mission » lit les factures de toutes les fiches du dossier, chacune dans son établissement (D5 passé « à changer », même règle que equipe-du-cabinet.md, points eq44 et eq64) ; lectures de l'« À faire » de la provision ou du crédit et de la liste de « Quitter PILIQI » (critique du plan, défaut B10 ; QW30-7, option a), marquées sur la seule partie nouvelle ; la marque existante reste.

#### Ligne 49 [ic49]

**Ce qui change**

- après « …est inscrit (nul sinon), sens, état, » : − « dates » ; + « dates, adresse e-mail de l'invitation, établissement de facturation choisi (clé composée (societe_id, etablissement_id) vers un établissement du cabinet), établissements et activités choisis au répertoire Sirene, sans téléphone ni dossier »

**Avant**

>   - Les invitations et demandes de lien sont une table du cabinet (`BelongsToSociete` sur le cabinet) : SIREN invité, `client_societe_id` quand ce SIREN est inscrit (nul sinon), sens, état, dates ; la société lit et répond aux siennes par une requête filtrée explicitement par `client_societe_id` égal à la société active, limitée aux colonnes de « Pour le propriétaire d'une société » ; au plus une demande ouverte par (cabinet, SIREN), par un index unique partiel (décision de Claude, option recommandée).

**Après**

>   - Les invitations et demandes de lien sont une table du cabinet (`BelongsToSociete` sur le cabinet) : SIREN invité, `client_societe_id` quand ce SIREN est inscrit (nul sinon), sens, état, dates, adresse e-mail de l'invitation, établissement de facturation choisi (clé composée (societe_id, etablissement_id) vers un établissement du cabinet), établissements et activités choisis au répertoire Sirene, sans téléphone ni dossier ; la société lit et répond aux siennes par une requête filtrée explicitement par `client_societe_id` égal à la société active, limitée aux colonnes de « Pour le propriétaire d'une société » ; au plus une demande ouverte par (cabinet, SIREN), par un index unique partiel (décision de Claude, option recommandée).

**Raison** : K3, K4, PO2 a, PO7 a (A33) : colonnes de l'invitation sans dossier ni téléphone ; la lecture de la société reste limitée aux colonnes nommées et l'index unique partiel (cabinet, SIREN) reste ; la marque de la ligne, décision de Claude, option recommandée, couvre l'ajout.

#### Ligne 54 [ic54] — questions : QW30-9

**Ce qui change**

- après « …jamais le foyer fiscal d'un dirigeant, » : − « dossier du cabinet sans lien avec la société » ; + « donnée du cabinet rattachée au dossier »
- après « …(voir « Autres missions du cabinet » : − « ») » ; + « », QW30-9) »

**Avant**

>     - les données de paie, pour les seuls comptes que désigne « Comptes et équipe » ; jamais le foyer fiscal d'un dirigeant, dossier du cabinet sans lien avec la société (voir « Autres missions du cabinet ») (décision de Claude, option recommandée) ;

**Après**

>     - les données de paie, pour les seuls comptes que désigne « Comptes et équipe » ; jamais le foyer fiscal d'un dirigeant, donnée du cabinet rattachée au dossier (voir « Autres missions du cabinet », QW30-9) (décision de Claude, option recommandée) ;

**Raison** : QW30-9, option a : le foyer fiscal d'un dirigeant se rattache au dossier d'un client lié et reste une donnée du cabinet, que la société ne lit jamais (A34, N6, C16 a) ; la marque existante reste ; le renvoi à la question reste tant qu'elle est ouverte.

#### Ligne 77 [ic77]

**Ce qui change**

- après « …d'un lien décidée du côté du » : − « client, » ; + « client ou née d'une cause qui touche sa société (résiliation, résolution du contrat pour impayé, fin de l'abonnement par l'éditeur, clôture de l'inscription, révocation), »
- après « …du cabinet qu'il relie (identifiant seulement), » : − « marqué « » ; + « passé « au »
- après « …» depuis le contexte du cabinet » : − « ; » ; + « (causes qui touchent sa société : décision de Claude, option recommandée) ; de même, à la correction du SIREN d'une société par la procédure de l'éditeur, le dossier de chaque cabinet dont le lien avec elle n'a pas pris fin (identifiant et SIREN seulement), lu sur l'index partiel (client_societe_id) des dossiers liés et mis au nouveau SIREN depuis le contexte de ce cabinet, filtré par lui (voir « Tables de la base, suite ») (décision de Claude, option recommandée) ; »

**Avant**

>     - à la fin d'un lien décidée du côté du client, le dossier du cabinet qu'il relie (identifiant seulement), marqué « lien terminé » depuis le contexte du cabinet ;

**Après**

>     - à la fin d'un lien décidée du côté du client ou née d'une cause qui touche sa société (résiliation, résolution du contrat pour impayé, fin de l'abonnement par l'éditeur, clôture de l'inscription, révocation), le dossier du cabinet qu'il relie (identifiant seulement), passé « au lien terminé » depuis le contexte du cabinet (causes qui touchent sa société : décision de Claude, option recommandée) ; de même, à la correction du SIREN d'une société par la procédure de l'éditeur, le dossier de chaque cabinet dont le lien avec elle n'a pas pris fin (identifiant et SIREN seulement), lu sur l'index partiel (client_societe_id) des dossiers liés et mis au nouveau SIREN depuis le contexte de ce cabinet, filtré par lui (voir « Tables de la base, suite ») (décision de Claude, option recommandée) ;

**Raison** : K1, option a, et critique du plan B7 : la résiliation, la résolution du contrat, la fin de l'abonnement par l'éditeur, la clôture et la révocation de la société cliente finissent aussi le lien (A36) ; « passé « au lien terminé » » nomme l'état du dossier (equipe-du-cabinet.md, l. 61, N4) ; la partie nouvelle porte sa marque. La même ligne inscrit la lecture hors portée de la recopie du SIREN corrigé dans les dossiers liés (tables-de-la-base-suite.md, point de la critique du plan sur le SIREN corrigé), seule lecture nouvelle de cette règle, sans ligne de plus : la liste ne permet que les lectures qu'elle nomme.

#### Ligne 78 [ic78] — questions : QW30-6

**Ce qui change**

- après « …liste des dépôts, pièces jointes du » : − « cabinet), » ; + « cabinet et celles que les comptes de la société y ont mises), »
- après « …à part (décision de Claude, option » : − « recommandée) » ; + « recommandée, QW30-6 pour les pièces jointes de la société) »

**Avant**

>     - à la fin d'un lien, la copie figée des échanges du dossier (fils et messages, demandes et questions du dossier avec leurs réponses, liste des dépôts, pièces jointes du cabinet), lue dans le cabinet, filtrée par le dossier et le lien, et écrite dans la société cliente comme un livrable remis, depuis son contexte, par une tâche de PILIQI, jamais par un geste du cabinet, les échanges « Paie » dans une copie à part (décision de Claude, option recommandée) ;

**Après**

>     - à la fin d'un lien, la copie figée des échanges du dossier (fils et messages, demandes et questions du dossier avec leurs réponses, liste des dépôts, pièces jointes du cabinet et celles que les comptes de la société y ont mises), lue dans le cabinet, filtrée par le dossier et le lien, et écrite dans la société cliente comme un livrable remis, depuis son contexte, par une tâche de PILIQI, jamais par un geste du cabinet, les échanges « Paie » dans une copie à part (décision de Claude, option recommandée, QW30-6 pour les pièces jointes de la société) ;

**Raison** : QW30-6, option a (suite de QW30-2) : la copie de fin de lien porte aussi les pièces que les comptes de la société avaient jointes ; elle ne compte pas dans la place (place-des-documents.md, point pd14 du groupe G2).

#### Ligne 81 [ic81] — questions : E4

**Ce qui change**

- après « …à la révocation d'un cabinet par » : − « l'éditeur ou » ; + « l'éditeur, »
- après « …au constat de sa radiation de » : − « l'Ordre, » ; + « l'Ordre ou au jour où son départ (« Quitter PILIQI ») prend effet, »
- après « …ses liens actifs et, à sa » : − « révocation, » ; + « révocation ou à son départ, »
- après « …client, état, origine), pour y mettre » : − « fin. » ; + « fin, et le propriétaire de chaque client, pour le prévenir, depuis le contexte de sa société (départ et client prévenu : décision de Claude, option recommandée). »

**Avant**

>     - à la révocation d'un cabinet par l'éditeur ou au constat de sa radiation de l'Ordre, ses liens actifs et, à sa révocation, ses demandes de lien en cours (identifiant, client, état, origine), pour y mettre fin.

**Après**

>     - à la révocation d'un cabinet par l'éditeur, au constat de sa radiation de l'Ordre ou au jour où son départ (« Quitter PILIQI ») prend effet, ses liens actifs et, à sa révocation ou à son départ, ses demandes de lien en cours (identifiant, client, état, origine), pour y mettre fin, et le propriétaire de chaque client, pour le prévenir, depuis le contexte de sa société (départ et client prévenu : décision de Claude, option recommandée).

**Raison** : K5 et E4, option a appliquée en attendant la réponse : au jour où le départ prend effet, tous les liens finissent, les invitations et demandes ouvertes passent « Close » (cabinets-suite.md, « Départ d'un cabinet ») et chaque client est prévenu ; la ligne n'avait pas de marque : seule la partie nouvelle porte la sienne.

### `.claude/rules/isolation-et-lectures.md`

#### Ligne 36 [il36]

**Ce qui change**

- après « …dispositif anti-blanchiment, ses dossiers, liés ou » : − « non, » ; + « au lien terminé, »

**Avant**

>   - du côté d'un cabinet : sa vérification à l'Ordre, ses invitations, la qualité de ses membres, son responsable du dispositif anti-blanchiment, ses dossiers, liés ou non, leurs équipes et leurs rôles, la vigilance anti-blanchiment et les signatures de chaque dossier, et toute sa production (exercices, écritures, révision, livrables, honoraires, temps passé, questions, demandes de documents, messages), la base refusant chacune de ces lignes dans une société qui n'est pas un cabinet ;

**Après**

>   - du côté d'un cabinet : sa vérification à l'Ordre, ses invitations, la qualité de ses membres, son responsable du dispositif anti-blanchiment, ses dossiers, liés ou au lien terminé, leurs équipes et leurs rôles, la vigilance anti-blanchiment et les signatures de chaque dossier, et toute sa production (exercices, écritures, révision, livrables, honoraires, temps passé, questions, demandes de documents, messages), la base refusant chacune de ces lignes dans une société qui n'est pas un cabinet ;

**Raison** : Décision de l'éditeur, option A : plus de dossier « non lié » (A37).

#### Ligne 72 [il72]

**Ce qui change**

- après « …activités que le cabinet a choisis) » : − « et, de son dossier, le seul e-mail et le seul téléphone saisis par le cabinet, copiés » ; + « et la seule adresse e-mail de l'invitation, copiée »

**Avant**

>     - l'invitation d'un cabinet que désigne son lien (le cabinet qui invite, le SIREN, les établissements et les activités que le cabinet a choisis) et, de son dossier, le seul e-mail et le seul téléphone saisis par le cabinet, copiés à l'activation dans la société qui naît ; à l'activation, le seul fait que l'adresse de l'invitation est déjà l'adresse de connexion d'un propriétaire, qui la fait refuser sans rien dire d'autre ;

**Après**

>     - l'invitation d'un cabinet que désigne son lien (le cabinet qui invite, le SIREN, les établissements et les activités que le cabinet a choisis) et la seule adresse e-mail de l'invitation, copiée à l'activation dans la société qui naît ; à l'activation, le seul fait que l'adresse de l'invitation est déjà l'adresse de connexion d'un propriétaire, qui la fait refuser sans rien dire d'autre ;

**Raison** : Décision de l'éditeur (aucun dossier avant le lien) et K3, PO7 a : l'invitation n'a plus de téléphone, seule son adresse e-mail se copie à l'activation (A38 ; même règle que cabinets.md, point cb51).

#### Ligne 83 [il83]

**Ce qui change**

- après « …le cabinet qui invite ce SIREN » : − « (jamais quand il crée un dossier, qui ne lit aucune société inscrite) » ; + « (seulement à l'envoi par « Inviter un client », dont la fenêtre ne lit que le répertoire Sirene) »

**Avant**

>     - l'existence d'une autre inscription (sans jamais son identité), y compris pour le cabinet qui invite ce SIREN (jamais quand il crée un dossier, qui ne lit aucune société inscrite) et pour la personne qui reçoit le lien de sa demande de rattachement, la demande allant alors au propriétaire de la société inscrite, sans que le cabinet en apprenne rien d'autre tant que le lien n'est pas actif ;

**Après**

>     - l'existence d'une autre inscription (sans jamais son identité), y compris pour le cabinet qui invite ce SIREN (seulement à l'envoi par « Inviter un client », dont la fenêtre ne lit que le répertoire Sirene) et pour la personne qui reçoit le lien de sa demande de rattachement, la demande allant alors au propriétaire de la société inscrite, sans que le cabinet en apprenne rien d'autre tant que le lien n'est pas actif ;

**Raison** : Décision de l'éditeur (aucun dossier avant le lien) : aucun dossier ne se crée à la main ; seul l'envoi de l'invitation apprend que le SIREN est inscrit (A39, C17, K3) ; le reste de l'exception, ses limites et ses mots restent.

### `.claude/rules/lois-a-relire-suite.md`

#### Ligne ajoutée à la fin du fichier [ls-fin-0]

**Après**

> ### Cabinet : seulement ses clients liés, fin du lien et départ (lots L47, L48, L69, L70, L80 et L83)

**Raison** : Titre de la section des entrées nouvelles, en fin de lois-a-relire-suite.md (lois-a-relire.md ne prend plus rien) ; lots du plan de construction (cahier/5) : L47 équipe, L48 dossiers, invitations et liens, L69 honoraires et provision, L70 fin de liaison, L80 données personnelles et conservation, L83 abonnements et départ (critique du plan, défaut B4).

#### Ligne ajoutée à la fin du fichier [ls-fin-9]

**Après**

> - **W30-9** · Code monétaire et financier, L. 561-5, L. 561-8 et L. 561-12, et décret n° 2012-432, art. 156 et 157 : identification avant la relation, refus ou fin de la relation faute d'identification ou par conflit, cinq ans de conservation à compter de la cessation de la relation, la date du refus servant de départ pour un refus de la mission. Lots L47, L48, L69 et L70. Règles : `equipe-du-cabinet.md`, « se garde cinq ans après la fin » ; `cabinets-suite.md`, « Causes de la fin d'un lien ».

**Raison** : DROIT-b et DROIT-c (CMF, L. 561-5, L. 561-8, L. 561-12 ; décret n° 2012-432, art. 156 et 157, lus dans l'archive LEGI de la DILA) ; critique-du-releve § 2.4 ; critique du plan, défaut B4 : à relire sur sa source officielle avant les lots qui codent la vigilance et le refus de la mission.

#### Ligne ajoutée à la fin du fichier [ls-fin-10]

**Après**

> - **W30-10** · Code civil, art. 1302 à 1302-3 et 1352 à 1352-9 (restitution de ce qui a été reçu sans être dû, intérêts d'une somme rendue), et décret n° 2012-432, art. 156, 158 et 168 : mission interrompue, honoraires libres, rétention des travaux faute de paiement, provision non imputée à la fin du lien dont seule la part non due se rend, et fondement de cette restitution (contrat ou paiement de l'indu). Lots L69 et L70. Règle : `production-comptable-du-cabinet.md`, « Fin du lien et honoraires ».

**Raison** : DROIT-a (C. civ., art. 1302, 1302-3, 1352-6 ; décret n° 2012-432, art. 156, 158 et 168) ; critique du plan, défauts A2 et B4 : le fondement de la restitution de la part non due de la provision reste à relire avant les lots L69 et L70.

#### Ligne ajoutée à la fin du fichier [ls-fin-11]

**Après**

> - **W30-11** · Code de commerce, L. 123-22 (dix ans des documents comptables et des pièces justificatives : la durée du dossier au lien terminé), livre des procédures fiscales, L. 102 B (six ans dans la version lue, en vigueur au 24/12/2026 ; la version en vigueur au 01/01/2027, non lue, se relit : la durée du dossier se revoit si elle dépasse dix ans), et RGPD, art. 5, § 1, e, et 17, § 3, b et e : dix ans des écritures et pièces d'un dossier au lien terminé, cinq ans de la vigilance, effacements à leur terme. Lots L70 et L80. Règles : `equipe-du-cabinet.md`, « Dossiers, équipes, rôles et leur historique » ; `conservation-et-effacements.md`.

**Raison** : DROIT-b (C. com., L. 123-22 ; LPF, L. 102 B, version du 01/01/2027 non lue ; RGPD, art. 5 et 17) ; critique du plan, défauts B4 et B12 : la version à venir de L. 102 B se relit avant les lots L70 et L80.

#### Ligne ajoutée à la fin du fichier [ls-fin-12]

**Après**

> - **W30-12** · RGPD, art. 5, § 1, c, 14, § 1, a et c, § 2, a et c, et § 3, b, 17, § 1, a, et 28, § 3, g, et décret n° 2012-432, art. 163, dernier alinéa : données des seuls clients liés, adresse de l'invitation et information à la première communication (le cabinet, responsable, et ses coordonnées), départ d'un cabinet (rendre ou effacer). Lots L48, L80 et L83. Règles : `donnees-personnelles.md`, « Départ » et « Clients d'un cabinet » ; `cabinets-suite.md`, « Départ d'un cabinet ».

**Raison** : DROIT-d et DROIT-e (RGPD, art. 5, 14, 17 et 28 ; décret n° 2012-432, art. 163) ; critique du plan, défauts B4 et B13.

### `.claude/rules/methodes-du-cabinet.md`

#### Ligne 21 [me21]

**Ce qui change**

- après « …que dans la comptabilité d'un dossier » : − « (client non lié, ou exercice » ; + « (exercice »

**Avant**

>   - Les modèles d'écritures et les règles d'affectation ne valent que dans la comptabilité d'un dossier (client non lié, ou exercice « Tenue par mon cabinet »), jamais dans celle d'une société, en « Tenue dans PILIQI » comme ailleurs ; la révision vaut pour chaque exercice dont le cabinet tient la comptabilité dans PILIQI, celle de son dossier ou celle de la société ; aucune méthode n'existe pour l'expert-comptable déclaré (décision de Claude, option recommandée, d'après la pratique des cabinets et PCG, art. 1121-1).

**Après**

>   - Les modèles d'écritures et les règles d'affectation ne valent que dans la comptabilité d'un dossier (exercice « Tenue par mon cabinet »), jamais dans celle d'une société, en « Tenue dans PILIQI » comme ailleurs ; la révision vaut pour chaque exercice dont le cabinet tient la comptabilité dans PILIQI, celle de son dossier ou celle de la société ; aucune méthode n'existe pour l'expert-comptable déclaré (décision de Claude, option recommandée, d'après la pratique des cabinets et PCG, art. 1121-1).

**Raison** : Plan me21 (A42 ; décision de l'éditeur, option A). Aucune marque nouvelle.

### `.claude/rules/missions-du-cabinet.md`

#### Ligne 18 [mi18]

**Ce qui change**

- après « …sa production, remise en copie ; » : − « pour un dossier non lié, la paie et » ; + « un dossier au lien terminé ne lit plus rien de la paie ni de »
- après « …la paie et la vie sociale » : − « sont des données du cabinet, avec les mêmes gestes, sans remise. » ; + « de la société, le cabinet gardant en lecture ses propres travaux. »

**Avant**

> - Où vivent la paie et la vie sociale (décision de Claude, option recommandée) : les faits de la société (pièces de paie, montants de chaque salarié, totaux du mois, DSN et leurs états, associés, décisions des associés, distributions et leurs 2777) sont des lignes de la société cliente ; le propriétaire, l'expert-comptable déclaré dans l'espace de la société et, par le lien actif, le cabinet lié sous les partages « paie » et « juridique » les déposent et les notent, la société les gardant à la fin du lien ou de la déclaration (voir « Isolation : lectures permises aux cabinets et entre cabinets et sociétés »). Les travaux du cabinet (estimations de l'impôt sur les sociétés, projets d'actes, notes de conseil) sont sa production, remise en copie ; pour un dossier non lié, la paie et la vie sociale sont des données du cabinet, avec les mêmes gestes, sans remise.

**Après**

> - Où vivent la paie et la vie sociale (décision de Claude, option recommandée) : les faits de la société (pièces de paie, montants de chaque salarié, totaux du mois, DSN et leurs états, associés, décisions des associés, distributions et leurs 2777) sont des lignes de la société cliente ; le propriétaire, l'expert-comptable déclaré dans l'espace de la société et, par le lien actif, le cabinet lié sous les partages « paie » et « juridique » les déposent et les notent, la société les gardant à la fin du lien ou de la déclaration (voir « Isolation : lectures permises aux cabinets et entre cabinets et sociétés »). Les travaux du cabinet (estimations de l'impôt sur les sociétés, projets d'actes, notes de conseil) sont sa production, remise en copie ; un dossier au lien terminé ne lit plus rien de la paie ni de la vie sociale de la société, le cabinet gardant en lecture ses propres travaux.

**Raison** : Plan mi18 (décision de l'éditeur, option A ; A28) : plus de dossier non lié ; la phrase dit ce qui reste au dossier au lien terminé, sans le « en » ambigu du plan. La marque de tête « (décision de Claude, option recommandée) » couvre la ligne.

#### Ligne 46 [mi46] — questions : QW30-9

**Ce qui change**

- après « …; ce que tient son dossier » : + « et son rattachement »
- après « …dossier : décision de Claude, option » : − « recommandée) » ; + « recommandée, QW30-9) »
- après « …recommandée) : le dossier du foyer, » : − « que le cabinet tient à part de ses dossiers par SIREN, avec sa propre équipe » ; + « rattaché au dossier d'un client lié dont le dirigeant est celui du foyer, a sa propre équipe, que le rattachement n'élargit pas ; seul le propriétaire du cabinet le rattache à un autre dossier lié ; il suit le lien de son dossier de rattachement et passe en lecture seule à sa fin »
- après « …cabinet », « Dossiers du cabinet » : − « »), » ; + « ») ; il »

**Avant**

> - Foyer fiscal d'un dirigeant (décision de Claude ; ce que tient son dossier : décision de Claude, option recommandée) : le dossier du foyer, que le cabinet tient à part de ses dossiers par SIREN, avec sa propre équipe (voir « Équipe et dossiers du cabinet », « Dossiers du cabinet »), est une donnée du cabinet ; il se lit par les membres de cette équipe selon leurs rôles et par le propriétaire du cabinet, chaque consultation inscrite au journal d'audit du cabinet, et rien de la société ne s'y lit.

**Après**

> - Foyer fiscal d'un dirigeant (décision de Claude ; ce que tient son dossier et son rattachement : décision de Claude, option recommandée, QW30-9) : le dossier du foyer, rattaché au dossier d'un client lié dont le dirigeant est celui du foyer, a sa propre équipe, que le rattachement n'élargit pas ; seul le propriétaire du cabinet le rattache à un autre dossier lié ; il suit le lien de son dossier de rattachement et passe en lecture seule à sa fin (voir « Équipe et dossiers du cabinet », « Dossiers du cabinet ») ; il est une donnée du cabinet ; il se lit par les membres de cette équipe selon leurs rôles et par le propriétaire du cabinet, chaque consultation inscrite au journal d'audit du cabinet, et rien de la société ne s'y lit.

**Raison** : Plan mi46 (Q10, option a ; QW30-9, option a, en attendant la réponse ; A29 ; N6 ; C16, option a ; PO9, option a ; critique du plan, défaut B11) : le foyer n'est plus tenu à part, il se rattache au dossier d'un client lié et en suit le lien. Gardés : « Foyer fiscal d'un dirigeant », la marque existante, « est une donnée du cabinet » (ici « il est une donnée du cabinet ») et la phrase des lectures, « rien de la société ne s'y lit » ; le renvoi « Équipe et dossiers du cabinet », « Dossiers du cabinet » se lit encore (eq59).

### `.claude/rules/nouveau-piliqi.md`

#### Ligne ajoutée à la fin du fichier [np-fin-1]

**Après**

> - Écrans du cabinet seulement avec ses clients liés en attente d'image : la fenêtre « Inviter un client » et la liste des invitations, la fenêtre d'acceptation d'une demande avec l'établissement de facturation, le texte d'information de la page de l'invitation, le refus de la garde « client lié », le dossier au lien terminé (bandeau, gestes refusés), l'« À faire » à deux choix de la fin de la relation et celui de la provision ou du crédit à régler, la fenêtre de la répartition d'une provision non imputée, le dépôt d'une ancienne lettre papier, le changement du dossier de rattachement d'un foyer fiscal, « Quitter PILIQI » avec sa liste de ce qui reste à régler et son e-mail aux clients, l'avis du départ dans l'« À faire » de chaque client, la note du refus de la mission, le dossier qui naît d'un lien, « Depuis un dossier », seul choix de « Nouveau client » dans un établissement du cabinet, et « Effacer maintenant » d'un cabinet parti : aucun ne se code avant son image acceptée par l'éditeur.

**Raison** : Plan np-fin-1 (C21 ; N2 ; N10 ; protocole de rigueur, n° 8 : un écran ne se code qu'une fois son image acceptée). Règle d'organisation, sans marque, sur le modèle de la ligne des écrans de la commission (lot 1). Fichier non nommé dans la tâche, rangé dans G2 par le plan. À la fusion : la liste nomme aussi les écrans que demandent `cabinets-suite.md` (avis du départ au client, refus de la mission, « Depuis un dossier ») et les lignes de G2 (dossier qui naît d'un lien, « Effacer maintenant » d'un cabinet parti, `donnees-personnelles.md` l. 49), qu'elle ne nommait pas.

### `.claude/rules/paiements-et-avoirs.md`

#### Ligne 48 [pa48] — questions : E1

**Ce qui change**

- après « …devis, la provision sur honoraires se » : − « reçoit » ; + « reçoit, pour un dossier lié seulement, »
- après « …la version en vigueur, signée, de » : − « la » ; + « sa »
- après « …signée, de la lettre de mission » : − « du dossier »
- après « …de vente », « Acomptes ») » : + « ; à la fin du lien, la provision non imputée se répartit (voir « Production comptable du cabinet », « Fin du lien et honoraires ») »

**Avant**

>     - Un acompte ne se reçoit que sur un devis émis ou accepté, ni refusé, ni expiré, ni rétracté, ni remplacé, ni transformé : « Ce devis ne peut plus recevoir d'acompte : il est [état]. » ; le devis fait pour un paiement reçu avant tout document s'émet (« Émettre ») dans le même geste que l'enregistrement de l'acompte, avec toutes les mentions d'un devis, et son acceptation se note ensuite comme toute réponse notée (décision de Claude, option recommandée). Dans un établissement d'un cabinet d'expertise comptable, qui n'a pas de devis, la provision sur honoraires se reçoit sur la version en vigueur, signée, de la lettre de mission du dossier ; une version remplacée la refuse : « Cette lettre de mission est remplacée : la provision se reçoit sur sa version en vigueur. » (voir « Documents de vente », « Acomptes ») (décision de Claude, option recommandée).

**Après**

>     - Un acompte ne se reçoit que sur un devis émis ou accepté, ni refusé, ni expiré, ni rétracté, ni remplacé, ni transformé : « Ce devis ne peut plus recevoir d'acompte : il est [état]. » ; le devis fait pour un paiement reçu avant tout document s'émet (« Émettre ») dans le même geste que l'enregistrement de l'acompte, avec toutes les mentions d'un devis, et son acceptation se note ensuite comme toute réponse notée (décision de Claude, option recommandée). Dans un établissement d'un cabinet d'expertise comptable, qui n'a pas de devis, la provision sur honoraires se reçoit, pour un dossier lié seulement, sur la version en vigueur, signée, de sa lettre de mission ; une version remplacée la refuse : « Cette lettre de mission est remplacée : la provision se reçoit sur sa version en vigueur. » (voir « Documents de vente », « Acomptes ») ; à la fin du lien, la provision non imputée se répartit (voir « Production comptable du cabinet », « Fin du lien et honoraires ») (décision de Claude, option recommandée).

**Raison** : Plan pa48 (B11 ; N3 ; E1, version stricte ; décision de l'éditeur : honoraires aux seuls clients liés). La marque existante couvre l'ajout.

### `.claude/rules/place-des-documents.md`

#### Ligne 14 [pd14] — questions : QW30-6

**Ce qui change**

- après « …exports, export complet du départ) ; » : + « la copie figée des échanges remise à la fin d'un lien, pièces jointes copiées comprises, celles de la société restant comptées par leur ligne d'envoi (QW30-6) ; »

**Avant**

>   - Ne comptent jamais dans la place de la société, même déposés par son cabinet lié ou son expert-comptable déclaré, et ne s'y refusent donc jamais faute de place : les documents faits par PILIQI et leurs copies (PDF, copie nettoyée d'une photo, JPEG d'un HEIC, PDF des photos d'une facture papier ou d'un envoi « Une seule pièce », état d'un trajet) ; les factures électroniques reçues et les fichiers de la plateforme, même devenus la pièce d'une charge, et les factures de PILIQI ; la pièce d'un avoir sur une charge validée et la pièce lisible que joint « Corriger » (voir « Charges et TVA ») ; la pièce jointe à une charge déjà enregistrée avec l'autoliquidation, lue sur la charge enregistrée à la réception du fichier, jamais sur le formulaire ; les fichiers prêts à télécharger (documents par période, exports, export complet du départ) ; les fichiers d'import et les relevés bancaires ; les pièces de la vérification de la société ; tout autre fichier reçu (livre de police, bon de rachat signé compris, même devenu la pièce de l'achat du rachat, contrat de dépôt, casse et don, assurance, chantiers, devis et rétractation, carte grise, logo, preuve d'exportation, pièce d'un réglage fiscal, fichier joint à une écriture, déclarations et accusés, pièces de paie (bulletins, journal de paie, DSN et son compte rendu), jamais la pièce jointe qu'un compte de la société met dans un échange « Paie », qui compte (ci-dessus, « Comptent, seuls »), décisions des associés) (décision de Claude, option recommandée).

**Après**

>   - Ne comptent jamais dans la place de la société, même déposés par son cabinet lié ou son expert-comptable déclaré, et ne s'y refusent donc jamais faute de place : les documents faits par PILIQI et leurs copies (PDF, copie nettoyée d'une photo, JPEG d'un HEIC, PDF des photos d'une facture papier ou d'un envoi « Une seule pièce », état d'un trajet) ; les factures électroniques reçues et les fichiers de la plateforme, même devenus la pièce d'une charge, et les factures de PILIQI ; la pièce d'un avoir sur une charge validée et la pièce lisible que joint « Corriger » (voir « Charges et TVA ») ; la pièce jointe à une charge déjà enregistrée avec l'autoliquidation, lue sur la charge enregistrée à la réception du fichier, jamais sur le formulaire ; les fichiers prêts à télécharger (documents par période, exports, export complet du départ) ; la copie figée des échanges remise à la fin d'un lien, pièces jointes copiées comprises, celles de la société restant comptées par leur ligne d'envoi (QW30-6) ; les fichiers d'import et les relevés bancaires ; les pièces de la vérification de la société ; tout autre fichier reçu (livre de police, bon de rachat signé compris, même devenu la pièce de l'achat du rachat, contrat de dépôt, casse et don, assurance, chantiers, devis et rétractation, carte grise, logo, preuve d'exportation, pièce d'un réglage fiscal, fichier joint à une écriture, déclarations et accusés, pièces de paie (bulletins, journal de paie, DSN et son compte rendu), jamais la pièce jointe qu'un compte de la société met dans un échange « Paie », qui compte (ci-dessus, « Comptent, seuls »), décisions des associés) (décision de Claude, option recommandée).

**Raison** : Plan pd14 (point de la fusion du lot 1 : copie de fin de lien non nommée ; QW30-6, option a) : la copie est un document copié par PILIQI, qui ne compte jamais ; les pièces de la société restent comptées par leur ligne d'envoi (QW30-2, l. 13). La ligne entière est déjà « (décision de Claude, option recommandée) » : seul le renvoi à la question ouverte s'ajoute.

#### Ligne 24 [pd24]

**Ce qui change**

- après « …en lecture seule, ne dépose plus » : − « rien » ; + « rien, ni par elle-même ni par son cabinet lié ou son expert-comptable déclaré, »

**Avant**

> - La place suit la société (décision de Claude, option recommandée) : les fichiers d'un établissement fermé, cédé ou passé à la cession restent à la société et restent comptés, rien ne passant à l'acquéreur ; une société suspendue ou résiliée, en lecture seule, ne dépose plus rien et reçoit toujours ses factures électroniques ; le retrait d'une fonction n'efface jamais rien (voir « Abonnements · forfait et fonctions », « Retirer une fonction n'efface rien ») ; « Effacer maintenant » remet la place à zéro sans supprimer sa ligne, gardée comme celle de la société (voir « Données personnelles », « Départ ») ; avec « Garder jusqu'aux délais légaux », chaque effacement à son terme la baisse.

**Après**

> - La place suit la société (décision de Claude, option recommandée) : les fichiers d'un établissement fermé, cédé ou passé à la cession restent à la société et restent comptés, rien ne passant à l'acquéreur ; une société suspendue ou résiliée, en lecture seule, ne dépose plus rien, ni par elle-même ni par son cabinet lié ou son expert-comptable déclaré, et reçoit toujours ses factures électroniques ; le retrait d'une fonction n'efface jamais rien (voir « Abonnements · forfait et fonctions », « Retirer une fonction n'efface rien ») ; « Effacer maintenant » remet la place à zéro sans supprimer sa ligne, gardée comme celle de la société (voir « Données personnelles », « Départ ») ; avec « Garder jusqu'aux délais légaux », chaque effacement à son terme la baisse.

**Raison** : Plan pd24 (point de la fusion du lot 1 : dépôt du cabinet chez un client suspendu ; K1 : la suspension garde le lien en lecture). La marque de tête « (décision de Claude, option recommandée) » couvre la ligne.

### `.claude/rules/production-comptable-du-cabinet.md`

#### Ligne 16 [pr16]

**Ce qui change**

- après « …dans le dossier la comptabilité d'un » : − « client non lié et, pour un client lié, celle d'un »
- après « …« Tenue par mon cabinet » » : + « d'un client lié »

**Avant**

>   - Le cabinet tient dans le dossier la comptabilité d'un client non lié et, pour un client lié, celle d'un exercice « Tenue par mon cabinet » ; en « Tenue dans PILIQI », il tient la comptabilité de la société, sans copie de travail dans le dossier (voir « Comptabilité de la société ») ; la copie du rattachement d'un expert-comptable déclaré n'en est qu'une archive en lecture seule (voir « Cabinets d'expertise comptable ») ; en « Tenue hors de PILIQI par mon expert-comptable », il n'en tient aucune (voir « Comptabilité de la société »).

**Après**

>   - Le cabinet tient dans le dossier la comptabilité d'un exercice « Tenue par mon cabinet » d'un client lié ; en « Tenue dans PILIQI », il tient la comptabilité de la société, sans copie de travail dans le dossier (voir « Comptabilité de la société ») ; la copie du rattachement d'un expert-comptable déclaré n'en est qu'une archive en lecture seule (voir « Cabinets d'expertise comptable ») ; en « Tenue hors de PILIQI par mon expert-comptable », il n'en tient aucune (voir « Comptabilité de la société »).

**Raison** : Plan pr16 (décision de l'éditeur, option A : plus de client non lié ; A22). Aucune marque nouvelle.

#### Ligne 27 [pr27]

**Ce qui change**

- après « …validé par un rôle qui valide » : + « ; ses lignes viennent du partage de la banque du client lié ou, sans ce partage, d'un relevé importé dans le dossier, seul cas où un dossier importe un relevé (source des lignes : décision de Claude, option recommandée) »

**Avant**

> - « Recettes et dépenses » d'un dossier au régime de la déclaration contrôlée est un outil du cabinet pour préparer la déclaration de résultats : il classe les lignes de banque, chaque classement proposé par PILIQI et validé par un rôle qui valide ; il n'est jamais le livre-journal de l'article 99 du CGI, que le client tient, et la page le dit : « Ce relevé ne remplace pas votre livre-journal des recettes et des dépenses : il ne dit ni l'identité de chaque client ni la forme de chaque versement. » ; PILIQI n'y reçoit jamais l'identité d'un patient ni d'un client du professionnel ; le document des immobilisations et des amortissements se garde dans le dossier, avec ses pièces (CGI, art. 99) (décision de Claude).

**Après**

> - « Recettes et dépenses » d'un dossier au régime de la déclaration contrôlée est un outil du cabinet pour préparer la déclaration de résultats : il classe les lignes de banque, chaque classement proposé par PILIQI et validé par un rôle qui valide ; ses lignes viennent du partage de la banque du client lié ou, sans ce partage, d'un relevé importé dans le dossier, seul cas où un dossier importe un relevé (source des lignes : décision de Claude, option recommandée) ; il n'est jamais le livre-journal de l'article 99 du CGI, que le client tient, et la page le dit : « Ce relevé ne remplace pas votre livre-journal des recettes et des dépenses : il ne dit ni l'identité de chaque client ni la forme de chaque versement. » ; PILIQI n'y reçoit jamais l'identité d'un patient ni d'un client du professionnel ; le document des immobilisations et des amortissements se garde dans le dossier, avec ses pièces (CGI, art. 99) (décision de Claude).

**Raison** : Plan pr27 (PO8, option a ; A24) : l'import d'un relevé dans un dossier servait au client non lié ; il ne reste que pour « Recettes et dépenses » d'un client lié sans partage de la banque. La ligne est « (décision de Claude) » : marque nommée sur la seule partie nouvelle.

#### Ligne 28 [pr28] — questions : E1, E3

**Ce qui change**

- après « …» de l'espace du cabinet propose, » : + « pour un dossier lié seulement, »
- après « …propose, depuis chaque lettre de mission » : − « signée, » ; + « signée des deux côtés dans PILIQI, »
- après « …Équipe et dossiers du cabinet ») » : + « ; à la fin du lien, voir ci-dessous, « Fin du lien et honoraires » »

**Avant**

> - Honoraires du cabinet (décision de Claude, option recommandée) : la page « Honoraires à facturer » de l'espace du cabinet propose, depuis chaque lettre de mission signée, le forfait de chaque période (au montant et à la date, début ou fin de la période, que fixe la lettre, PILIQI ne le partageant jamais ; chaque mensualité est une facture ordinaire qui imprime sa période « du … au … » (CGI, ann. II, art. 242 nonies A) ; facturée au début de sa période, elle suit la période à échoir d'une facture répétée (voir « Documents de vente », « Factures répétées »), sa TVA, sous l'option pour les débits, étant exigible au mois de sa facture (voir « TVA exigible et régimes de TVA »)), la provision que prévoit la lettre, le temps passé d'une mission au temps, le travail en plus convenu par écrit avec le client et l'honoraire complémentaire lié à un résultat fixé d'avance que la lettre prévoit, ces deux derniers saisis par « Ajouter des honoraires » par le propriétaire, le signataire ou le chef de mission du dossier, avec la date et la pièce de l'accord écrit, et inscrits au journal du dossier ; l'honoraire lié à un résultat ne se propose ni ne se saisit jamais sur une mission de tenue, centralisation, ouverture, arrêté, surveillance, redressement ou consolidation des comptabilités, de révision ou d'attestation des comptes, ni sur une mission qui participe à la détermination de l'assiette fiscale ou sociale du client (ordonnance n° 45-2138, art. 2 et 24) ; « Émettre » ouvre la facture préremplie dans l'établissement de facturation du dossier, qu'émet un compte autorisé à y facturer, jamais seule, plusieurs factures prêtes pouvant s'émettre d'un geste, chacune avec son jeton ; « Mettre de côté » demande un motif, et la ligne passe dans l'onglet « Mises de côté », d'où « Remettre à facturer » la rend ; une ligne au temps passé reste « À préciser » jusqu'à ce que « Préciser et émettre » confirme ses heures, lues dans les saisies de temps de la période, au taux de la lettre de mission ; l'onglet « Rentabilité » montre la rentabilité de chaque dossier, à qui peut la lire (voir « Équipe et dossiers du cabinet ») (onglets et noms : décision de Claude, option recommandée).

**Après**

> - Honoraires du cabinet (décision de Claude, option recommandée) : la page « Honoraires à facturer » de l'espace du cabinet propose, pour un dossier lié seulement, depuis chaque lettre de mission signée des deux côtés dans PILIQI, le forfait de chaque période (au montant et à la date, début ou fin de la période, que fixe la lettre, PILIQI ne le partageant jamais ; chaque mensualité est une facture ordinaire qui imprime sa période « du … au … » (CGI, ann. II, art. 242 nonies A) ; facturée au début de sa période, elle suit la période à échoir d'une facture répétée (voir « Documents de vente », « Factures répétées »), sa TVA, sous l'option pour les débits, étant exigible au mois de sa facture (voir « TVA exigible et régimes de TVA »)), la provision que prévoit la lettre, le temps passé d'une mission au temps, le travail en plus convenu par écrit avec le client et l'honoraire complémentaire lié à un résultat fixé d'avance que la lettre prévoit, ces deux derniers saisis par « Ajouter des honoraires » par le propriétaire, le signataire ou le chef de mission du dossier, avec la date et la pièce de l'accord écrit, et inscrits au journal du dossier ; l'honoraire lié à un résultat ne se propose ni ne se saisit jamais sur une mission de tenue, centralisation, ouverture, arrêté, surveillance, redressement ou consolidation des comptabilités, de révision ou d'attestation des comptes, ni sur une mission qui participe à la détermination de l'assiette fiscale ou sociale du client (ordonnance n° 45-2138, art. 2 et 24) ; « Émettre » ouvre la facture préremplie dans l'établissement de facturation du dossier, qu'émet un compte autorisé à y facturer, jamais seule, plusieurs factures prêtes pouvant s'émettre d'un geste, chacune avec son jeton ; « Mettre de côté » demande un motif, et la ligne passe dans l'onglet « Mises de côté », d'où « Remettre à facturer » la rend ; une ligne au temps passé reste « À préciser » jusqu'à ce que « Préciser et émettre » confirme ses heures, lues dans les saisies de temps de la période, au taux de la lettre de mission ; l'onglet « Rentabilité » montre la rentabilité de chaque dossier, à qui peut la lire (voir « Équipe et dossiers du cabinet ») ; à la fin du lien, voir ci-dessous, « Fin du lien et honoraires » (onglets et noms : décision de Claude, option recommandée).

**Raison** : Plan pr28 (B7 ; N3 ; E3, option a : aucun honoraire ne se propose avant la signature dans PILIQI ; E1, version stricte) : honoraires aux seuls clients liés (décision de l'éditeur). Le reste de la ligne (texte de W29) ne change pas ; sa marque de tête « (décision de Claude, option recommandée) » couvre l'ajout. Le renvoi vise la ligne nouvelle de ce fichier (pr-fin-1).

#### Ligne 30 [pr30] — questions : E1

**Ce qui change**

- après « …relance comme toute facture de l'établissement, » : + « même après la fin du lien (décision de Claude, option recommandée), »

**Avant**

>   - Un cabinet qui prélève ses honoraires le fait hors de PILIQI, par sa banque : PILIQI note le paiement reçu au mode « prélèvement » (voir « Paiements et avoirs, demandes répétées ») ; une facture impayée se relance comme toute facture de l'établissement, sans rien bloquer (voir « Cabinets d'expertise comptable ») (décision de Claude).

**Après**

>   - Un cabinet qui prélève ses honoraires le fait hors de PILIQI, par sa banque : PILIQI note le paiement reçu au mode « prélèvement » (voir « Paiements et avoirs, demandes répétées ») ; une facture impayée se relance comme toute facture de l'établissement, même après la fin du lien (décision de Claude, option recommandée), sans rien bloquer (voir « Cabinets d'expertise comptable ») (décision de Claude).

**Raison** : Plan pr30 (B8 ; Q9 et E1, version stricte : les factures déjà émises restent relançables). Le plan ne demandait pas de marque ; la relance après la fin du lien est l'option recommandée d'une question sans réponse, marquée comme dans cabinets.md (cb71) ; la marque « (décision de Claude) » de la ligne reste.

#### Ligne 31 [pr31]

**Ce qui change**

- après « …création de chaque exercice d'après ses » : − « régimes » ; + « régimes, jamais pour un dossier au lien terminé, »

**Avant**

> - Échéances d'un dossier (décision de Claude) : chaque dossier a ses échéances fiscales et juridiques, nées à la création de chaque exercice d'après ses régimes et datées par le calendrier fiscal, référentiel du site par millésime (voir « Outillage », « Référentiels du site »), jamais par une date écrite dans le code ; tant que le calendrier de l'année n'est pas publié, l'échéance dit « date légale : JJ/MM/AAAA, à confirmer au calendrier fiscal [année] » ; la CA3 garde sa règle (voir « Déclaration de TVA », « Échéance »). La déclaration du guichet unique (OSS) d'un client inscrit est une échéance du dossier, au dernier jour du mois qui suit chaque trimestre, « faite » à son dépôt noté (voir « Guichet unique OSS ») (décision de Claude, option recommandée).

**Après**

> - Échéances d'un dossier (décision de Claude) : chaque dossier a ses échéances fiscales et juridiques, nées à la création de chaque exercice d'après ses régimes, jamais pour un dossier au lien terminé, et datées par le calendrier fiscal, référentiel du site par millésime (voir « Outillage », « Référentiels du site »), jamais par une date écrite dans le code ; tant que le calendrier de l'année n'est pas publié, l'échéance dit « date légale : JJ/MM/AAAA, à confirmer au calendrier fiscal [année] » ; la CA3 garde sa règle (voir « Déclaration de TVA », « Échéance »). La déclaration du guichet unique (OSS) d'un client inscrit est une échéance du dossier, au dernier jour du mois qui suit chaque trimestre, « faite » à son dépôt noté (voir « Guichet unique OSS ») (décision de Claude, option recommandée).

**Raison** : Plan pr31 (A25 ; N4 ; décision de l'éditeur : dossier au lien terminé en lecture seule). Aucune marque nouvelle.

#### Ligne 33 [pr33]

**Ce qui change**

- après « …  - Passée sans dépôt, » : + « hors celle d'un dossier au lien terminé, qui s'arrête, »

**Avant**

>   - Passée sans dépôt, elle entre dans l'« À faire » du chef de mission du dossier, et sans lui du signataire (voir « Vendeurs et tableau de bord ») ; celles d'un client lié se remettent à sa société, qui les lit dans « Impôts et taxes » et dans « Déclarations » de « Mon cabinet », marquées « remise par [cabinet] ».

**Après**

>   - Passée sans dépôt, hors celle d'un dossier au lien terminé, qui s'arrête, elle entre dans l'« À faire » du chef de mission du dossier, et sans lui du signataire (voir « Vendeurs et tableau de bord ») ; celles d'un client lié se remettent à sa société, qui les lit dans « Impôts et taxes » et dans « Déclarations » de « Mon cabinet », marquées « remise par [cabinet] ».

**Raison** : Plan pr33 (A26 ; C8, option a). Aucune marque nouvelle.

#### Ligne ajoutée à la fin du fichier [pr-fin-1] — questions : E1, QW30-7

**Après**

> - Fin du lien et honoraires (aucune facture après la fin du lien : décision de l'éditeur ; départ ou révocation du cabinet : décision de Claude, option recommandée, QW30-7 ; le reste : décision de Claude, option recommandée) : après la fin du lien, aucune facture d'honoraires, facture ou reçu d'acompte, provision ni ligne d'« Honoraires à facturer » ne naît plus pour le dossier, et ses lignes à facturer, « À préciser » ou « Mises de côté » passent « Close » ; pour chaque provision non imputée, le propriétaire du cabinet ou un membre qui a « Facturer » dans l'établissement de l'acompte note une seule fois, depuis sa facture ou son reçu d'acompte, avec la date et l'auteur, la part que le cabinet rend et celle qu'il garde, dont la somme est le reste non imputé ; la part rendue se constate par un avoir d'acompte (voir « Prix et TVA des ventes », « Acomptes »), dont le crédit, comme tout crédit du client, s'impute sur ses factures encore dues ou se rembourse, le remboursement noté (voir « Paiements et avoirs, demandes répétées ») ; la part gardée, pour des honoraires d'avant la fin facturés hors de PILIQI, reste sur sa facture ou son reçu d'acompte, que la facture tenue hors de PILIQI déduit ; un crédit ne se garde jamais : il s'impute ou se rembourse ; tant qu'une répartition reste à noter ou un crédit à solder, l'« À faire » du propriétaire du cabinet dit « [Client] : [montant] de provision ou de crédit reste à régler depuis la fin du lien. » ; les factures déjà émises restent corrigeables par avoir, payables et relançables ; quand le lien prend fin par le départ ou la révocation du cabinet, sa société passe au même instant en lecture seule : rien ne se note, aucune entrée de l'« À faire » n'en naît et ce qui reste se règle hors de PILIQI (voir `cabinets-suite.md`, « Départ d'un cabinet »).

**Raison** : Plan pr-fin-1 (K7 corrigé ; E1, version stricte en attendant la réponse de l'éditeur ; C6, option a ; B11 ; B12 ; DROIT-a : C. civ., art. 1302, seul ce qui n'est pas dû se rend ; critique du plan, défaut A2 ; QW30-7, option a, pour le départ). Ligne nouvelle en fin de fichier, que citent pr28, pa48, dv109 et lois-a-relire-suite.md (W30-10) par ses premiers mots « Fin du lien et honoraires ». Qui note la répartition (propriétaire ou membre qui a « Facturer » dans l'établissement de l'acompte) suit la règle de toute facture du cabinet (equipe-du-cabinet.md, l. 65). Les états « À préciser » et « Mises de côté » sont ceux de l'onglet de « Honoraires à facturer » ; « à facturer » reste sans guillemets, faute d'onglet de ce nom. Marques : aucune facture après la fin : décision de l'éditeur ; le reste : décision de Claude, option recommandée. La phrase des factures déjà émises précède celle du départ ou de la révocation, qui met la société du cabinet en lecture seule et l'emporte donc sur elle.

### `.claude/rules/tableau-de-bord.md`

#### Ligne 50 [td50]

**Ce qui change**

- après « …h sur [n] h. ») ; » : + « un dossier au lien terminé n'en fait plus naître aucune : de lui, le propriétaire du cabinet ne lit plus que la fin de la relation à noter (voir « Équipe et dossiers du cabinet ») et la provision ou le crédit à régler (voir « Production comptable du cabinet ») (dossier au lien terminé : décision de Claude, option recommandée) ; »

**Avant**

>   - Production du cabinet, dans l'« À faire » (décision de Claude) : au tableau de bord du cabinet, le chef de mission d'un dossier, et sans lui son signataire, lit chaque échéance passée sans dépôt (« [Déclaration] de [période] : l'échéance du JJ/MM est passée et aucun dépôt n'est enregistré. »), chaque CA3 rejetée, la lettre de mission non signée des deux côtés, que lisent aussi le signataire et le propriétaire du cabinet, et le temps passé d'un exercice qui dépasse le budget de sa lettre (« Le temps passé de l'exercice [AAAA] dépasse le budget de la lettre de mission : [n] h sur [n] h. ») ; dans l'espace de la société, le propriétaire d'un client lié lit la lettre de mission à signer et la CA3 rejetée dont son accord sera redemandé.

**Après**

>   - Production du cabinet, dans l'« À faire » (décision de Claude) : au tableau de bord du cabinet, le chef de mission d'un dossier, et sans lui son signataire, lit chaque échéance passée sans dépôt (« [Déclaration] de [période] : l'échéance du JJ/MM est passée et aucun dépôt n'est enregistré. »), chaque CA3 rejetée, la lettre de mission non signée des deux côtés, que lisent aussi le signataire et le propriétaire du cabinet, et le temps passé d'un exercice qui dépasse le budget de sa lettre (« Le temps passé de l'exercice [AAAA] dépasse le budget de la lettre de mission : [n] h sur [n] h. ») ; un dossier au lien terminé n'en fait plus naître aucune : de lui, le propriétaire du cabinet ne lit plus que la fin de la relation à noter (voir « Équipe et dossiers du cabinet ») et la provision ou le crédit à régler (voir « Production comptable du cabinet ») (dossier au lien terminé : décision de Claude, option recommandée) ; dans l'espace de la société, le propriétaire d'un client lié lit la lettre de mission à signer et la CA3 rejetée dont son accord sera redemandé.

**Raison** : Plan td50 (A52 ; N4 ; C6 ; C7 ; critique du plan, défaut A2). La ligne est « (décision de Claude) » : marque nommée sur la seule partie nouvelle.

### `.claude/rules/tables-de-la-base-suite.md`

#### Fichier nouveau [NEW-tables-de-la-base-suite] — questions : E1, QW30-9

En-tête (clé `paths`) :

```yaml
---
paths:
  - "app/**"
  - "config/database.php"
  - "database/**"
  - "tests/**"
---
```

Contenu :

> # Tables de la base, suite
>
> Suite de « Tables de la base » (`tables-de-la-base.md`), mise à part pour rester sous 40 000 caractères : ses règles sont de celles-là, avec la même priorité ; une nouvelle décision de ce thème s'écrit ici, à la place de celle qu'elle change.
>
> ## Cabinet : seulement ses clients liés
>
> - Fiche client : elle porte `societe_id`, `type_societe` et `dossier_id` ; la clé (societe_id, type_societe) → societes (id, type), vers l'unicité (id, type) de `societes`, comme une table d'un seul type de société (voir « Tables de la base », « Niveaux ») ; la clé composée (societe_id, dossier_id) → dossiers (societe_id, id), référence vers une table de la même société depuis une table d'un établissement ; la contrainte de contrôle nommée « (type_societe = 'cabinet') = (dossier_id IS NOT NULL) », qui exige la référence dans un établissement d'un cabinet et l'interdit partout ailleurs ; l'unicité (etablissement_id, dossier_id), un dossier ayant au plus une fiche par établissement du cabinet ; la référence ne se montre jamais, la fiche et le dossier se désignant à l'écran par leur uuid (décision de Claude, option recommandée).
> - Garde « client lié » : un déclencheur nommé refuse, dans un établissement d'un cabinet, toute nouvelle fiche client et toute nouvelle facture, facture d'acompte ou reçu d'acompte dont le dossier a un lien qui a pris fin, en relisant la ligne du lien sous verrou partagé, la fin du lien la verrouillant en écriture ; restent permis l'avoir, avoir d'acompte de la part rendue compris, le paiement, le lien de paiement, la relance, l'imputation et le remboursement noté d'un crédit, et la note de la répartition d'une provision non imputée (décision de Claude, option recommandée).
> - Dossier au lien terminé : un déclencheur nommé refuse toute écriture dans les tables de production du dossier et du foyer fiscal qui lui est rattaché (écritures, révision, échéances, honoraires à facturer, livrables, dépôts, questions, lettres de mission), hors la note de la fin de la relation ou du refus de la mission, le passage « Close » de ses honoraires à facturer dans la transaction de la fin du lien, le figement de ses mois, qui se fait de lui-même, la tenue de son montant à régler (ci-dessous), sa reliaison à un nouveau lien, le rattachement de son foyer fiscal à un autre dossier lié par le propriétaire du cabinet et les effacements à leur terme (décision de Claude, option recommandée).
> - Dossiers du cabinet : une contrainte de contrôle nommée n'admet que deux états, « lié » et « au lien terminé » ; l'unicité (societe_id, siren) tient deux naissances du même SIREN en même temps ; les colonnes `lien_id` et `client_societe_id`, jamais nulles, le dossier naissant dans la transaction de son lien, ont la clé (societe_id, lien_id, client_societe_id) → liens_cabinet (cabinet_id, id, societe_id) ; un dossier au lien terminé garde son dernier lien, et un dossier relié prend le nouveau dans la même transaction ; l'établissement de facturation, par (societe_id, etablissement_id) → etablissements (societe_id, id), est exigé dès la naissance (décision de Claude, option recommandée).
> - Le SIREN d'un dossier lié suit celui de sa société : la correction d'un SIREN par la procédure de l'éditeur le recopie, dans sa transaction et depuis le contexte de chaque cabinet (voir `isolation-cabinets.md`, « à la correction du SIREN d'une société »), dans chaque dossier dont le lien avec cette société n'a pas pris fin, lu sur l'index partiel (client_societe_id) des dossiers liés ; l'unicité (societe_id, siren) refuse une collision, que la procédure dit à l'éditeur ; un dossier au lien terminé garde son SIREN, sans rien apprendre de la société (décision de Claude, option recommandée).
> - Invitations et demandes de lien du cabinet : elles ont les colonnes de l'adresse e-mail de l'invitation, de l'établissement de facturation choisi, par (societe_id, etablissement_id) → etablissements (societe_id, id), un établissement du cabinet, et des établissements et activités choisis au répertoire Sirene ; aucune colonne de téléphone ni de dossier (décision de Claude, option recommandée).
> - Foyer fiscal d'un dirigeant : il se rattache au dossier d'un client lié par la clé composée (societe_id, dossier_id) → dossiers (societe_id, id), jamais nulle ; un déclencheur nommé refuse qu'il naisse sur un dossier au lien terminé ou y passe (décision de Claude, option recommandée, QW30-9).
> - Répartition d'une provision non imputée à la fin du lien : une table de niveau Établissement du cabinet, une ligne par acompte, par la clé composée (etablissement_id, acompte_id) → (etablissement_id, id) de l'acompte et l'unicité (etablissement_id, acompte_id) ; la part rendue et la part gardée en centimes, chacune positive ou nulle par une contrainte nommée ; la date et l'auteur ; un déclencheur nommé refuse la ligne quand le lien du dossier n'a pas pris fin, quand la société du cabinet est en lecture seule, ou quand la somme des deux parts n'est pas le reste non imputé de l'acompte, relu sous verrou dans la transaction de la note (décision de Claude, option recommandée).
> - Lectures de la fin du lien, chacune sur son index : un index partiel (etablissement_id, client_id) des seuls acomptes au reste non imputé non nul ; sur le dossier, la colonne du montant à régler depuis la fin du lien (provisions dont la répartition reste à noter et crédits de ses fiches), en centimes, positive ou nulle par une contrainte nommée, tenue dans la transaction de chaque geste qui la change (fin du lien, note de la répartition, avoir, imputation, remboursement noté), laissée à zéro quand la fin du lien vient du départ ou de la révocation du cabinet et contrôlée chaque nuit comme une table de totaux, avec un index partiel (societe_id) de ses seules lignes non nulles, que lit l'« À faire » « [Client] : [montant] de provision ou de crédit reste à régler depuis la fin du lien. » ; les crédits de chaque fiche, lus dans `totaux_avoirs_ouverts` (décision de Claude, option recommandée).
> - Liste de « Quitter PILIQI » : chaque établissement du cabinet se lit l'un après l'autre, les acomptes au reste non imputé sur l'index partiel ci-dessus, les crédits dans `totaux_avoirs_ouverts`, les factures encore dues sur un index partiel (etablissement_id, client_id) des seules factures au reste dû non nul, et les invitations et demandes ouvertes sur (societe_id, etat, expire_le) (décision de Claude, option recommandée).
> - `app:verifier-isolation` contrôle chacune de ces clés, contraintes et références ; la garde lit le dossier par l'unicité (societe_id, id) et le lien par l'unicité (cabinet_id, id, societe_id), qui lui sert d'index ; chaque clé, contrainte, déclencheur et index a ses tests (permis, refusé, limites de part et d'autre, concurrence dans le groupe `concurrence`), et chaque lecture de la fin du lien et du départ le sien, qui vérifie qu'elle passe par son index (décision de Claude, option recommandée).

**Raison** : Fichier nouveau, suite de tables-de-la-base.md (39 991 caractères, plein) : clé paths identique, ligne du tableau de CLAUDE.md (point CL38). Options a de Claude marquées « option recommandée » : référence composée de la fiche client d'un cabinet vers son dossier, unique par établissement, avec type_societe et la contrainte nommée (K6, critique du plan B6) ; déclencheur de la garde « client lié », version stricte d'E1 (aucune facture après la fin du lien, sans « la seule facture ») ; déclencheur du dossier au lien terminé, avec les écritures que les autres règles demandent (clôture des honoraires à facturer, montant à régler, reliaison, figement) ; dossiers, leurs deux états, leur lien et le SIREN suivi depuis le contexte de chaque cabinet (C5, N9, N1, critique du plan B5) ; colonnes des invitations (K3, K4) ; foyer fiscal rattaché (QW30-9, option a ; N6, C16) ; répartition d'une provision non imputée (K7 corrigé, critique du plan A2) ; lectures de la fin du lien et du départ, chacune sur son index nommé, l'index des factures dues par établissement étant déclaré ici faute d'index par établissement dans « Vitesse et tables de totaux » (critique du plan B10) ; contrôles de app:verifier-isolation et tests (protocole n° 2 et 3). Le déclencheur du dossier au lien terminé laisse le propriétaire rattacher son foyer fiscal à un autre dossier lié (missions-du-cabinet.md, point du groupe G2 sur le foyer) ; la recopie du SIREN renvoie à la lecture que isolation-cabinets.md permet (point ic77).

## Les marques

Une marque qui ne dit que « (décision de l'éditeur) » porte votre décision : le cabinet ne travaille et ne facture qu'avec ses clients liés, et un client hors de PILIQI n'a rien dans PILIQI (ni dossier, ni fiche, ni facture).

Les options de Claude sont marquées de deux façons :

- « (décision de Claude, option recommandée) » pour une question restée sans réponse ;
- « (décision de Claude) » pour un choix de Claude.

Sur une ligne qui mêle les deux, la marque se partage : « ([partie] : décision de l'éditeur ; le reste : décision de Claude…) ». Les lignes du tableau de `CLAUDE.md`, les titres, les entrées des lois à relire et les lignes qui ne disent que des renvois n'ont pas de marque.

Voici, ligne par ligne, chaque marque que la proposition ajoute ou change. Pour un fichier nouveau, elles y sont toutes, avec le début de leur règle et sa section.

| Fichier, ligne (ou section d'un fichier nouveau) | Marque ajoutée ou changée |
|---|---|
| `abonnements.md` : 78 | (« Quitter PILIQI » : décision de Claude, option recommandée ; le reste : décision de l'éditeur, précisée par Claude, option recommandée) |
| `cabinet-hors-des-etablissements.md` : 33 | (décision de Claude, option recommandée) |
| `cabinets-suite.md`, « Seulement ses clients liés » : « Un cabinet ne travaille et ne facture… » | (décision de l'éditeur) |
| `cabinets-suite.md`, « Seulement ses clients liés » : « Un client lié est une société dont… » | (décision de Claude, option recommandée) |
| `cabinets-suite.md`, « Seulement ses clients liés » : « Le moteur de vente d'un établissement du… » | (décision de Claude, option recommandée) |
| `cabinets-suite.md`, « Seulement ses clients liés » : « Garde « client lié » : dans… » | (décision de Claude, option recommandée) |
| `cabinets-suite.md`, « Seulement ses clients liés » : « Un dossier lié a sa fiche et… » | (décision de Claude, option recommandée, QW30-10) |
| `cabinets-suite.md`, « Seulement ses clients liés » : « Le serveur relit la garde dans la… » | (décision de Claude, option recommandée) |
| `cabinets-suite.md`, « Seulement ses clients liés » : « Le refus de la garde dit toujours… » | (décision de Claude, option recommandée) |
| `cabinets-suite.md`, « Seulement ses clients liés » : « Restent permis, même le lien fini, y… » | (décision de Claude, option recommandée) |
| `cabinets-suite.md`, « Invitation d'un client » : « La fenêtre « Inviter un client »… » | (décision de Claude, option recommandée) |
| `cabinets-suite.md`, « Invitation d'un client » : « Son aide dit qu'une invitation refusée, retirée… » | (décision de Claude, option recommandée) |
| `cabinets-suite.md`, « Invitation d'un client » : « La liste des invitations montre les invitations… » | (décision de Claude, option recommandée) |
| `cabinets-suite.md`, « Invitation d'un client » : « Une invitation ouverte d'un SIREN qui s'inscrit… » | (décision de Claude, option recommandée) |
| `cabinets-suite.md`, « Invitation d'un client » : « Au-dessus du bouton de la page de… » | (décision de Claude, option recommandée) |
| `cabinets-suite.md`, « Causes de la fin d'un lien » : « Un lien prend fin par le geste… » | (résiliation, résolution, fin par l'éditeur, clôture de l'inscription, refus de la mission et départ : décision de Claude, option recommandée ; les autres causes : voir leur règle) |
| `cabinets-suite.md`, « Causes de la fin d'un lien » : « La résiliation, la résolution du contrat, la… » | (décision de Claude, option recommandée) |
| `cabinets-suite.md`, « Causes de la fin d'un lien » : « Le refus de la mission, noté dans… » | (décision de Claude, option recommandée) |
| `cabinets-suite.md`, « Causes de la fin d'un lien » : « Dans une société cliente suspendue, pour impayé… » | (décision de Claude, option recommandée) |
| `cabinets-suite.md`, « Causes de la fin d'un lien » : « Le propriétaire du cabinet reçoit le message… » | (décision de Claude, option recommandée) |
| `cabinets-suite.md`, « Effets de la fin d'un lien » : « À la fin d'un lien, le dossier… » | (décision de Claude, option recommandée) |
| `cabinets-suite.md`, « Départ d'un cabinet » : « Un cabinet quitte PILIQI par « Quitter… » | (décision de Claude, option recommandée) |
| `cabinets-suite.md`, « Départ d'un cabinet » : « Avant la confirmation, et dans l'e-mail qui… » | (décision de Claude, option recommandée, QW30-7) |
| `cabinets-suite.md`, « Départ d'un cabinet » : « Jusqu'à la date d'effet, les liens durent… » | (décision de Claude, option recommandée, QW30-7) |
| `cabinets-suite.md`, « Départ d'un cabinet » : « L'export complet porte la vigilance de chaque… » | (décision de Claude, option recommandée, QW30-8) |
| `cabinets-suite.md`, « Départ d'un cabinet » : « Au jour où le départ prend effet,… » | (décision de Claude, option recommandée) |
| `cabinets-suite.md`, « Départ d'un cabinet » : « Après son effet, la société du cabinet… » | (décision de Claude, option recommandée) |
| `cabinets-suite.md`, « Tests » : « Chaque règle de ce fichier a ses… » | (décision de Claude, option recommandée) |
| `cabinets.md` : 26 | (décision de l'éditeur) |
| `cabinets.md` : 26 | (décision de Claude, option recommandée, QW30-10) |
| `cabinets.md` : 34 | (décision de Claude, option recommandée) |
| `cabinets.md` : 43 | (décision de Claude, option recommandée) |
| `cabinets.md` : 44 | (décision de l'éditeur, précisée par Claude, option recommandée) |
| `cabinets.md` : 51 | (décision de l'éditeur, précisée par Claude, option recommandée) |
| `cabinets.md` : 71 | (décision de Claude, option recommandée) |
| `catalogue.md` : 75 | (décision de l'éditeur, précisée par Claude, option recommandée) |
| `conservation-et-effacements.md` : 52 | (ligne gardée et pièces de PILIQI : décision de Claude ; réception et départ d'un cabinet : décision de Claude, option recommandée) |
| `demandes-repetees.md` : 23 | (répartition et départ : décision de Claude, option recommandée) |
| `donnees-personnelles.md` : 49 | (cabinet qui part : décision de Claude, option recommandée, QW30-8) |
| `donnees-personnelles.md` : fin | (décision de l'éditeur) |
| `donnees-personnelles.md` : fin | (décision de Claude, option recommandée) |
| `echanges-cabinet-client.md` : 29 | (pièces jointes par ses comptes : décision de Claude, option recommandée, QW30-6 ; le reste : décision de Claude, option recommandée) |
| `equipe-du-cabinet.md` : 30 | (vigilance du premier contact : décision de Claude, option recommandée) |
| `equipe-du-cabinet.md` : 59 | (décision de l'éditeur) |
| `equipe-du-cabinet.md` : 59 | (décision de Claude, option recommandée) |
| `equipe-du-cabinet.md` : 59 | (décision de Claude, option recommandée, QW30-9) |
| `equipe-du-cabinet.md` : 60 | (invitation sans dossier : décision de Claude, option recommandée ; le reste : décision de l'éditeur) |
| `equipe-du-cabinet.md` : 61 | (deux états et équipe composée par le propriétaire : décision de l'éditeur ; le reste : décision de Claude, option recommandée) |
| `equipe-du-cabinet.md` : 65 | (fiche client : décision de Claude, option recommandée ; « Facturer » : décision de Claude ; aucune fiche ni facture sans dossier lié : décision de l'éditeur) |
| `equipe-du-cabinet.md` : 69 | (signature du client et lettre papier : décision de Claude, option recommandée) |
| `equipe-du-cabinet.md` : 72 | (décision de l'éditeur) |
| `equipe-du-cabinet.md` : 72 | (décision de Claude, option recommandée) |
| `facture-electronique.md` : 28 | (décision de l'éditeur) |
| `isolation-cabinets.md` : 39 | (décision de Claude, option recommandée, QW30-10) |
| `isolation-cabinets.md` : 40 | (décision de Claude, option recommandée) |
| `isolation-cabinets.md` : 77 | (causes qui touchent sa société : décision de Claude, option recommandée) |
| `isolation-cabinets.md` : 77 | (décision de Claude, option recommandée) |
| `isolation-cabinets.md` : 78 | (décision de Claude, option recommandée, QW30-6 pour les pièces jointes de la société) |
| `isolation-cabinets.md` : 81 | (départ et client prévenu : décision de Claude, option recommandée) |
| `missions-du-cabinet.md` : 46 | (décision de Claude ; ce que tient son dossier et son rattachement : décision de Claude, option recommandée, QW30-9) |
| `production-comptable-du-cabinet.md` : 27 | (source des lignes : décision de Claude, option recommandée) |
| `production-comptable-du-cabinet.md` : 30 | (décision de Claude, option recommandée) |
| `production-comptable-du-cabinet.md` : fin | (aucune facture après la fin du lien : décision de l'éditeur ; départ ou révocation du cabinet : décision de Claude, option recommandée, QW30-7 ; le reste : décision de Claude, option recommandée) |
| `tableau-de-bord.md` : 50 | (dossier au lien terminé : décision de Claude, option recommandée) |
| `tables-de-la-base-suite.md`, « Cabinet : seulement ses clients liés » : « Fiche client : elle porte `societe_id`, `type_societe`… » | (décision de Claude, option recommandée) |
| `tables-de-la-base-suite.md`, « Cabinet : seulement ses clients liés » : « Garde « client lié » : un… » | (décision de Claude, option recommandée) |
| `tables-de-la-base-suite.md`, « Cabinet : seulement ses clients liés » : « Dossier au lien terminé : un déclencheur… » | (décision de Claude, option recommandée) |
| `tables-de-la-base-suite.md`, « Cabinet : seulement ses clients liés » : « Dossiers du cabinet : une contrainte de… » | (décision de Claude, option recommandée) |
| `tables-de-la-base-suite.md`, « Cabinet : seulement ses clients liés » : « Le SIREN d'un dossier lié suit celui… » | (décision de Claude, option recommandée) |
| `tables-de-la-base-suite.md`, « Cabinet : seulement ses clients liés » : « Invitations et demandes de lien du cabinet… » | (décision de Claude, option recommandée) |
| `tables-de-la-base-suite.md`, « Cabinet : seulement ses clients liés » : « Foyer fiscal d'un dirigeant : il se… » | (décision de Claude, option recommandée, QW30-9) |
| `tables-de-la-base-suite.md`, « Cabinet : seulement ses clients liés » : « Répartition d'une provision non imputée à la… » | (décision de Claude, option recommandée) |
| `tables-de-la-base-suite.md`, « Cabinet : seulement ses clients liés » : « Lectures de la fin du lien, chacune… » | (décision de Claude, option recommandée) |
| `tables-de-la-base-suite.md`, « Cabinet : seulement ses clients liés » : « Liste de « Quitter PILIQI » :… » | (décision de Claude, option recommandée) |
| `tables-de-la-base-suite.md`, « Cabinet : seulement ses clients liés » : « `app:verifier-isolation` contrôle chacune de ces clés, contraintes… » | (décision de Claude, option recommandée) |

## Les questions

Cinq questions nouvelles (QW30-6 à QW30-10) et trois questions de la critique du cabinet (E1, E3 et E4) restent ouvertes. Chacune a l'option que les règles appliquent en attendant votre réponse, marquée « (décision de Claude, option recommandée) ». La fusion a précisé l'option a de QW30-8 : faute de fin de la relation notée, la date de la fin du lien tient lieu de fin pour l'effacement de la vigilance par PILIQI.

Le tableau dit quelles entrées appliquent chaque question ; le texte qui suit est celui de `questions-lot2.md`.

| Question | Entrées qui l'appliquent ou la citent |
|---|---|
| QW30-6 | `echanges-cabinet-client.md` l. 29, `isolation-cabinets.md` l. 78, `place-des-documents.md` l. 14 |
| QW30-7 | `cabinets-suite.md` (nouveau), `isolation-cabinets.md` l. 40, `production-comptable-du-cabinet.md` fin |
| QW30-8 | `cabinets-suite.md` (nouveau), `donnees-personnelles.md` l. 49, `equipe-du-cabinet.md` l. 76 |
| QW30-9 | `demandes-repetees.md` l. 27, `equipe-du-cabinet.md` l. 59, `isolation-cabinets.md` l. 54, `missions-du-cabinet.md` l. 46, `tables-de-la-base-suite.md` (nouveau) |
| QW30-10 | `cabinets-suite.md` (nouveau), `cabinets.md` l. 26, `isolation-cabinets.md` l. 39 |
| E1 | `cabinets-suite.md` (nouveau), `cabinets.md` l. 71, `documents-de-vente.md` l. 109, `equipe-du-cabinet.md` l. 72, `paiements-et-avoirs.md` l. 48, `production-comptable-du-cabinet.md` fin, `production-comptable-du-cabinet.md` l. 28, `production-comptable-du-cabinet.md` l. 30, `tables-de-la-base-suite.md` (nouveau) |
| E3 | `demandes-repetees.md` l. 26, `emails-audit-fichiers.md` l. 86, `equipe-du-cabinet.md` l. 69, `production-comptable-du-cabinet.md` l. 28 |
| E4 | `abonnements.md` l. 78, `cabinets-suite.md` (nouveau), `cabinets.md` l. 34, `conservation-et-effacements.md` l. 52, `donnees-personnelles.md` l. 49, `isolation-cabinets.md` l. 81 |

Cinq questions nouvelles restent ouvertes pour le lot 2 (QW30-6 à QW30-10). Chacune a son option a, recommandée, que les propositions appliquent en attendant la réponse, marquée « (décision de Claude, option recommandée) ». Les questions E1, E3 et E4 de la critique du cabinet restent posées, avec ce que les propositions écrivent en attendant ; E2 appartient au lot 1.

### QW30-6 · Les pièces jointes de la société dans la copie des échanges remise à la fin du lien

**Le fait.** À la fin d'un lien, la société reçoit une copie figée de ses échanges avec le cabinet (messages, demandes de documents, questions du dossier). Les règles disent qu'elle porte les pièces que le cabinet lui avait jointes. Elles ne disent rien des pièces que les comptes de la société avaient elles-mêmes jointes : rangées dans les tables du cabinet, elles ne lui seraient plus lisibles après la fin du lien. Au lot 1, QW30-2 compte ces pièces dans la place de la société, par leur ligne d'envoi, et renvoie au lot 2 la question de leur copie.

**Options.**

- **a) (recommandée)** La copie porte aussi les pièces que les comptes de la société avaient jointes. La copie entière est un document copié par PILIQI et ne compte jamais dans la place ; les pièces de la société restent comptées par leur ligne d'envoi jusqu'à leur effacement, à dix ans, comme le dit QW30-2. La société garde ainsi tout ce qu'elle a échangé, sans payer deux fois la même place.
- **b)** La copie ne porte que les pièces du cabinet, comme aujourd'hui. La société perd l'accès aux pièces qu'elle a jointes elle-même, alors qu'elle les a payées dans sa place.
- **c)** La copie porte les pièces de la société et compte dans sa place, à la place de leurs lignes d'envoi. Le compte de la place change alors à la fin de chaque lien, sans geste de la société, ce que les règles de la place évitent partout ailleurs.

### QW30-7 · Ce qui reste à régler quand un cabinet quitte PILIQI

**Le fait.** Un cabinet quitte PILIQI par « Quitter PILIQI » (question E4). À ce moment, il peut lui rester des provisions non imputées, des crédits de clients, des factures d'honoraires encore dues, des invitations ou des demandes ouvertes. Après le départ, sa société passe en lecture seule, comme une société résiliée : il ne peut plus noter de remboursement ni de paiement dans PILIQI.

**Options.**

- **a) (recommandée)** Avant la confirmation, la fenêtre de « Quitter PILIQI » liste ces éléments, sans bloquer le départ, et l'e-mail qui confirme le départ les redit. Jusqu'à la date d'effet, qu'il choisit, ses liens durent : il règle ces éléments par les gestes ordinaires (facture qui impute une provision, avoir d'acompte, crédit imputé ou remboursement noté). Ce qui reste au jour du départ se règle hors de PILIQI, sans note dans PILIQI ; après le départ, tout se lit encore, en lecture seule, jusqu'à « Effacer maintenant » ou la fin de la conservation légale.
- **b)** Refuser le départ tant qu'il reste une provision, un crédit ou une facture due. Le cabinet ne pourrait pas partir tant qu'un client ne paie pas une facture, ce qui le retiendrait dans PILIQI contre son gré, sans rien gagner pour le client.
- **c)** Ne rien dire. Le cabinet risque d'oublier une provision ou un crédit à régler, et le client n'a plus rien dans PILIQI qui la rappelle.

### QW30-8 · La vigilance des dossiers quand un cabinet quitte PILIQI

**Le fait.** Le cabinet doit garder cinq ans, après la fin de la relation avec chaque client ou le refus de la mission, les documents de son identification et de sa vigilance (Code monétaire et financier, L. 561-12, à relire sur sa source officielle avant le lot qui le code). Dans PILIQI, ils sont rangés dans le dossier de chaque client. Quand le cabinet quitte PILIQI, il peut demander « Effacer maintenant » après l'export complet (« Données personnelles », « Départ »).

**Options.**

- **a) (recommandée)** L'export complet du départ porte la vigilance de chaque dossier, avec ses dates ; la confirmation de « Effacer maintenant » dit au cabinet qu'il garde lui-même ces documents cinq ans. PILIQI n'efface la vigilance qu'à la demande du cabinet, après la remise de l'export, ou à son terme. Comme la société du cabinet passe en lecture seule au jour du départ, personne ne peut plus y noter la fin de la relation : pour l'effacement par PILIQI, la date où le lien prend fin en tient lieu, de même à la révocation du cabinet, le cabinet gardant lui-même son export cinq ans après la fin réelle de la relation.
- **b)** Refuser « Effacer maintenant » tant qu'une vigilance n'a pas atteint ses cinq ans. PILIQI garderait alors pour le cabinet, contre son gré, des données qu'il a le droit de reprendre et de garder lui-même.
- **c)** Effacer la vigilance avec le reste, sans rien dire. Le cabinet pourrait perdre des documents qu'il doit garder.

### QW30-9 · Le foyer fiscal d'un dirigeant

**Le fait.** Le cabinet peut tenir dans PILIQI le foyer fiscal d'un dirigeant : ses pièces, ses notes et ses échéances, la lettre de mission et les honoraires de cette mission restant hors de PILIQI. Le dirigeant est une personne privée, qui n'est pas une société sur PILIQI. Votre décision : le cabinet ne travaille dans PILIQI qu'avec ses clients déjà sur PILIQI.

**Options.**

- **a) (recommandée)** Le foyer se rattache au dossier d'un client lié dont il est le dirigeant ; il suit le lien de ce dossier et passe en lecture seule quand ce lien prend fin ; il n'a ni fiche ni facture. Le cabinet garde, pour la société cliente, le suivi personnel de son dirigeant, qui sert souvent la même mission (rémunération, dividendes), sans aucun client hors de PILIQI.
- **b)** Retirer le foyer fiscal de PILIQI : le cabinet le tient entièrement hors de PILIQI.

### QW30-10 · Facturer un client lié avant que sa lettre de mission soit signée dans PILIQI

**Le fait.** Un client lié peut ne pas avoir encore signé sa lettre de mission dans PILIQI, par exemple quand sa lettre papier attend la nouvelle signature (question E3). Les règles laissent le cabinet facturer des débours « que le client ait ou non une lettre de mission », alors que la fiche client de l'établissement du cabinet se créait depuis la lettre de mission.

**Options.**

- **a) (recommandée)** Tout dossier lié peut avoir sa fiche client, créée depuis le dossier, et recevoir une facture tapée à la main (débours, travail ponctuel), sans lettre signée dans PILIQI ; seuls « Honoraires à facturer » et la provision demandent la lettre signée dans PILIQI. La lettre de mission est un contrat qui peut exister hors de PILIQI, et rien ne justifie d'empêcher la facture d'un client lié.
- **b)** Ni fiche ni facture avant la lettre signée dans PILIQI : le cabinet facture hors de PILIQI le travail d'avant cette signature.

### E1 · Les honoraires après la fin du lien

**Le fait.** Votre décision : aucune facture hors des clients liés. À la fin d'un lien, le cabinet peut avoir fait un travail qu'il n'a pas encore facturé, et une provision qu'il n'a pas encore imputée.

**La conséquence.** Sans facture après la fin du lien, cette provision ne peut plus s'imputer sur une facture de PILIQI. Or la loi n'oblige à rendre que ce qui n'est pas dû (Code civil, art. 1302) : une partie de la provision peut payer un travail fait avant la fin. Rendre toute la provision ferait rendre au cabinet une somme qui lui est due, ou noter un remboursement qui n'a pas eu lieu.

**Ce que les propositions écrivent en attendant votre réponse.** Aucune facture après la fin du lien. Le cabinet note, avec la date, comment se répartit la provision non imputée :
- la part qu'il rend se constate par un avoir d'acompte, dont le crédit s'impute sur les factures encore dues ou se rembourse, le remboursement noté ;
- la part qu'il garde pour le travail d'avant la fin reste sur sa facture ou son reçu d'acompte, et la facture qu'il tient hors de PILIQI la déduit.

Son « À faire » se ferme quand tout est noté et le crédit soldé. Les factures déjà émises restent corrigeables par avoir, payables et relançables.

**Options.**

- **a)** Permettre une seule dernière facture, après la fin du lien, des honoraires dus pour la période et le travail d'avant la fin, qui impute la provision ; aucune autre facture ni provision ensuite. C'était l'option a de la critique ; elle n'est pas écrite, parce qu'elle change votre décision.
- **b) (écrite en attendant)** La version stricte ci-dessus : le cabinet facture ce travail hors de PILIQI, en déduisant la part de la provision qu'il garde.

### E3 · Un client qui arrive avec une lettre de mission papier

**Le fait.** Un cabinet qui arrive dans PILIQI avec ses clients a souvent une lettre de mission signée sur papier. Les règles permettaient de la déposer comme « Signée hors de PILIQI », pour un client qui n'était pas sur PILIQI ; ce client n'existe plus.

**Options.**

- **a) (recommandée, écrite en attendant)** Le client lié signe de nouveau sa lettre dans « Mon cabinet » ; l'ancienne lettre papier se dépose comme pièce du dossier, avec sa date, sans valoir signature ; aucun honoraire ne se propose avant cette signature.
- **b)** L'ancienne lettre papier, déposée, vaut signature pour un client lié. Les honoraires se proposeraient alors sur un document que le client n'a jamais vu dans PILIQI, et deux sortes de lettres signées coexisteraient.

### E4 · Comment un cabinet quitte PILIQI

**Le fait.** Un cabinet n'a plus de prix ni de moyen de paiement : « Résilier » ne veut plus rien dire pour lui. La règle disait aussi que sa résiliation suspendait seulement l'accès, ses liens restant.

**Options.**

- **a) (recommandée, écrite en attendant)** Une ligne d'abonnement sans prix ; un geste « Quitter PILIQI », avec les gardes de la résiliation (propriétaire seul, double authentification redemandée, nom du cabinet retapé) et l'export complet ; au jour où le départ prend effet, tous ses liens finissent, chaque client prévenu dans son « À faire » et par e-mail.
- **b)** Garder « Résilier » et laisser ses liens en lecture. Les clients garderaient un lien avec un cabinet qui n'a plus accès à rien, jusqu'à ce qu'ils y mettent fin eux-mêmes, et rien ne les en préviendrait.

## Écrans, tables et tests que ces règles demanderont

Rien n'est dessiné ici. Chaque écran nouveau ou changé attend son image acceptée par l'éditeur avant d'être codé (protocole n° 8 ; ligne de fin de `nouveau-piliqi.md`). Chaque geste a son test en navigateur (protocole n° 3). Les pages de la maquette sont nommées d'après `releve-ecrans-cabinet.md` ; là où ce relevé et `decisions-de-claude.md` diffèrent, les décisions priment.

### Écrans

**Espace du cabinet : invitations et naissance du dossier**

- Le menu de l'espace du cabinet perd « Nouveau dossier » ; la page de gestion du propriétaire « Invitations et demandes » porte « Inviter un client » (`ecrans.md` l. 100).
- La fenêtre « Inviter un client », ouverte depuis la liste, sans dossier : SIREN, adresse e-mail, établissement de facturation (proposé d'office quand le cabinet n'en a qu'un), établissements et activités choisis dans la liste lue au seul répertoire Sirene, mot de passe redemandé ; la même fenêtre que le SIREN soit inscrit ou non ; son aide (une invitation refusée, retirée ou expirée ne laisse aucun dossier ; la vigilance faite reste au cabinet, cinq ans) ; le refus « Ce SIREN ne peut pas être invité par votre cabinet. » pour un SIREN de cabinet.
- La liste des invitations et demandes : ouvertes, « En attente », « Close », sans dossier ; retirer une invitation, accepter ou refuser une demande ; la vue d'un membre, sans ces gestes.
- La fenêtre d'acceptation d'une demande de la société, avec le choix de l'établissement de facturation.
- Le dossier qui naît d'un lien : vide, équipe à composer, vigilance du premier contact à enregistrer avec sa date réelle, lettre de mission à signer ; le dossier relié d'un ancien client, avec son historique, son équipe à recomposer et son identification à refaire.
- L'accueil et la liste d'un cabinet sans aucun client lié, état vide qui mène à « Inviter un client ».
- Le foyer fiscal : sa création depuis le dossier d'un client lié, le changement de son dossier de rattachement par le propriétaire, sa lecture seule à la fin du lien.

**Établissement du cabinet et honoraires**

- « Nouveau client » n'offre que « Depuis un dossier » (ni saisie à la main, ni import) ; l'import n'y prend que des services ; le choix du client d'une facture ne propose que les fiches des dossiers liés.
- Le refus de la garde « client lié » : « Seul un client lié à votre cabinet a une fiche et des factures ici. », toujours le même.
- « Honoraires à facturer » : seuls les dossiers liés dont la lettre est signée des deux côtés dans PILIQI ; les lignes d'un dossier au lien terminé passées « Close ».
- La facture d'un client au lien terminé : avoir, paiement noté, lien de paiement et relance permis ; « Nouvelle facture » refusée avec son alerte.
- La fenêtre de la répartition d'une provision non imputée, depuis sa facture ou son reçu d'acompte : part rendue, part gardée, leur somme égale au reste ; puis l'avoir d'acompte de la part rendue, l'imputation ou le remboursement noté du crédit.
- Le dépôt de l'ancienne lettre de mission papier comme pièce du dossier, avec sa date, sans valoir signature ; la lettre à signer de nouveau dans « Mon cabinet ».
- L'onglet « Mission » du dossier : les factures de toutes les fiches du dossier, dans chaque établissement de facturation qu'il a eu.

**Fin du lien**

- Le dossier au lien terminé : bandeau « Lien terminé » (jamais « Client non lié »), lecture seule selon les rôles, gestes refusés (production, échéance, honoraires, facture, provision, dépôt, question, lettre de mission, changement d'établissement) ; les onglets qui n'ont pas encore de dessin (Fiche, Pièces, Charges, Banque, Contrôles, Mission, Conseil et IS).
- La note du refus de la mission, par le propriétaire ou le signataire, qui met fin au lien.
- L'« À faire » du propriétaire du cabinet : la fin de la relation en deux choix (« La relation a pris fin le JJ/MM/AAAA », « La relation continue hors de PILIQI ») ; « [Client] : [montant] de provision ou de crédit reste à régler depuis la fin du lien. »
- Les deux messages au cabinet : « à l'initiative du client », et « Le lien avec [dénomination] (SIREN [SIREN]) a pris fin le JJ/MM/AAAA. » (révocation, résolution, fin par l'éditeur, clôture de l'inscription).
- Ce que voit le cabinet d'un client suspendu (bandeau, lien qui dure) et d'un client résilié ou qui a retiré « Votre comptable » (dossier au lien terminé).

**Départ d'un cabinet**

- « Quitter PILIQI » sur la page « Abonnement » du cabinet, à la place de « Résilier » : jour d'effet, double authentification, nom du cabinet retapé, liste de ce qui reste à régler (provisions non imputées, crédits, factures encore dues, invitations et demandes ouvertes), annulation jusqu'à la date d'effet ; l'e-mail qui confirme le départ, avec la même liste.
- L'avis du départ dans l'« À faire » de chaque client et son e-mail : « Votre cabinet [dénomination] a quitté PILIQI : votre lien avec lui a pris fin le JJ/MM/AAAA. … »
- Après le départ : « Résiliée · conservation légale » ; « Effacer maintenant » ouvert seulement quand chaque client a reçu sa copie de fin de lien, sa confirmation rappelant que le cabinet garde lui-même la vigilance cinq ans.

**Côté société**

- La page de l'invitation : le texte d'information au-dessus du bouton (gratuité du cabinet hors la commission de ses paiements en ligne, « Votre comptable » à son prix, refus possible, compte et données gardés), chaque prix lu au moment de l'affichage.
- La copie des échanges à la fin du lien, avec les pièces que ses comptes y avaient jointes.

**Pages de la maquette à retirer ou à récrire** (relevé des écrans du cabinet, groupes (a) à (d))

- À retirer : la fenêtre « Nouveau dossier » (R13.3) ; le dossier qui « reste non lié » après le refus d'une demande (N13.1) ; la demande de lien refusée sur un dossier non lié (N16.1) ; la lettre de mission signée hors de PILIQI (N17.6, R17.4) ; pour le cabinet, les fenêtres « changer votre formule » et « passer à l'année » (N24.1).
- À récrire : la fenêtre de résiliation du cabinet en « Quitter PILIQI » (N24.1) ; la liste des dossiers sans compteur « Non liés » ; la mise en place du dossier, qui commence à l'acceptation (F9.4, R9.4) ; le dossier juste après l'acceptation (N13.1) ; le retrait d'une invitation (N13.3, N24.1) ; « Honoraires à facturer » sans la ligne du dossier non lié (N17.5) ; le menu de l'établissement du cabinet (REF-13) et son panneau (N26.1), sans « Nouveau devis » ; l'en-tête « Lien terminé » des onglets du dossier au lien terminé (R18.1, F26.22).
- À garder : les écrans du dossier au lien terminé déjà en lecture seule et la fin du lien vue par la société (groupe (d)).

### Tables et base

- **Fiche client d'un établissement du cabinet** (`clients`) : `societe_id`, `type_societe`, `dossier_id` ; clé (societe_id, type_societe) vers l'unicité (id, type) de `societes` ; clé composée (societe_id, dossier_id) vers `dossiers_cabinet` (societe_id, id) ; contrainte nommée « (type_societe = 'cabinet') = (dossier_id IS NOT NULL) » ; unicité (etablissement_id, dossier_id) ; la référence jamais montrée, uuid seulement à l'écran.
- **Garde « client lié »** : déclencheur nommé sur les fiches, les factures, les factures d'acompte et les reçus d'acompte d'un établissement du cabinet, qui relit la ligne du lien sous verrou partagé (la fin du lien la verrouille en écriture) ; il laisse passer l'avoir (avoir d'acompte compris), le paiement, le lien de paiement, la relance, l'imputation et le remboursement noté d'un crédit, et la note de la répartition.
- **`dossiers_cabinet`** : deux états seulement, « lié » et « au lien terminé » (contrainte nommée ; les états `non_lie` et `invitation_en_cours` du cahier disparaissent) ; unicité (societe_id, siren) ; `lien_id` et `client_societe_id` jamais nuls, clé (societe_id, lien_id, client_societe_id) vers `liens_cabinet` (cabinet_id, id, societe_id) ; établissement de facturation exigé dès la naissance, par (societe_id, etablissement_id) ; historique des établissements de facturation en ajout seul ; colonne du montant à régler depuis la fin du lien, en centimes, positive ou nulle, tenue dans la transaction de chaque geste qui la change, contrôlée chaque nuit, avec l'index partiel (societe_id) de ses seules lignes non nulles ; index partiel (client_societe_id) des dossiers liés, pour la recopie du SIREN corrigé.
- **Dossier au lien terminé** : déclencheur nommé qui refuse toute écriture dans les tables de production du dossier et de son foyer fiscal, hors la note de la fin de la relation ou du refus de la mission, le passage « Close » de ses lignes d'« Honoraires à facturer » dans la transaction de la fin du lien, le figement de ses mois, la tenue du montant à régler, sa reliaison à un nouveau lien, le rattachement du foyer à un autre dossier lié et les effacements à leur terme.
- **`honoraires_a_facturer`** : aucune règle n'écrit la liste des états d'une ligne ; le cahier la tient (`2-base-de-donnees/honoraires_a_facturer.md` : `a_emettre`, `emise`, `mise_de_cote`, contrainte `honoraires_a_facturer_etat_connu`). Cette contrainte et celles qui en dépendent (motif, ligne traitée) recevront l'état « Close », écrit seulement dans la transaction de la fin du lien ; le déclencheur du cahier perd « ou par le client hors de PILIQI » et refuse toute ligne nouvelle après la fin du lien.
- **`invitations_cabinet`** et ses établissements : adresse e-mail de l'invitation, établissement de facturation choisi (clé composée vers un établissement du cabinet), établissements et activités choisis au répertoire Sirene ; plus de `dossier_id` ni de téléphone ; index (societe_id, etat, expire_le) ; au plus une invitation ouverte par (cabinet, SIREN), index unique partiel.
- **`foyers_fiscaux`** : clé composée (societe_id, dossier_id) vers le dossier d'un client lié, jamais nulle ; déclencheur nommé qui refuse sa naissance sur un dossier au lien terminé ou son passage vers lui.
- **Répartition d'une provision non imputée** (table nouvelle, de niveau Établissement du cabinet) : une ligne par acompte, clé composée (etablissement_id, acompte_id), unicité (etablissement_id, acompte_id) ; part rendue et part gardée en centimes, chacune positive ou nulle ; date et auteur ; déclencheur nommé qui la refuse quand le lien n'a pas pris fin, quand la société du cabinet est en lecture seule, ou quand la somme des parts n'est pas le reste non imputé, relu sous verrou.
- **Index des lectures de la fin du lien et du départ** : index partiel (etablissement_id, client_id) des acomptes au reste non imputé non nul ; index partiel (etablissement_id, client_id) des factures au reste dû non nul ; crédits lus dans `totaux_avoirs_ouverts`.
- **Colonnes `dossier_id` retirées** (relevé du cahier) de `dsn_societe`, `reglages_missions_societe`, `totaux_paie_mois`, `associes`, `decisions_associes` et `distributions` : la paie et la vie sociale vivent toujours dans la société cliente ; `etablissement_id` y devient obligatoire là où le relevé le dit ; `pieces_dossier.origine` perd `plateforme_agreee`.
- **Vigilance** : son effacement, par une seule fonction, filtrée par cabinet, cinq ans après la fin de la relation notée ou le refus de la mission, ou, au départ et à la révocation du cabinet, après la date de la fin du lien quand rien n'est noté.
- **Journaux et jetons** : la note de la répartition, « Quitter PILIQI » et son annulation, la création d'un foyer depuis le dossier d'un client lié et le changement de son dossier de rattachement, le dépôt d'une ancienne lettre papier ; la naissance d'un dossier protégée par l'unicité (societe_id, siren), dans la transaction du lien.
- **`app:verifier-isolation`** : chaque clé, contrainte et référence nouvelle ci-dessus.

### Tests

Ils reprennent les listes « Tests » de `cabinets-suite.md` et de `tables-de-la-base-suite.md`, et les règles de G2 qu'elles ne couvrent pas.

- **Naissance du dossier** : dans la transaction de chaque sorte de lien ; aucune naissance d'une invitation envoyée, refusée, retirée ou expirée, ni d'une validation sans « Votre comptable » ; reliaison d'un dossier au lien terminé du même SIREN, sans rien lire de l'ancienne société quand une nouvelle s'est inscrite ; deux naissances du même SIREN en même temps (groupe `concurrence`) ; l'établissement de facturation de chaque cas (choisi, siège ouvert, plus ancien établissement ouvert, dossier relié qui garde le sien ou prend le nouveau) ; la vigilance du premier contact avec sa date réelle et sa date d'enregistrement.
- **Invitation** : la fenêtre identique pour un SIREN inscrit ou non ; le SIREN d'un cabinet refusé ; un SIREN qui s'inscrit avant d'accepter, devenu demande de rattachement ; la page de l'invitation, chaque prix lu au moment de l'affichage.
- **Garde « client lié »** : fiche et facture permises pour un client lié, suspendu compris ; refusées sans dossier, lien fini, SIREN inscrit, non inscrit ou d'un cabinet, toujours avec le même message ; « Nouveau client » sans saisie ni import ; import de clients refusé, de services permis ; facture tapée sans lettre signée permise ; « Honoraires à facturer » et provision refusés sans lettre signée des deux côtés.
- **Fin du lien** : chaque cause et son message ; le jour d'effet d'une résiliation et d'un départ, dernier instant du jour et premier du lendemain, en UTC, au calendrier du siège ; les lignes d'« Honoraires à facturer » passées « Close » ; chaque geste refusé et chaque geste permis sur le dossier au lien terminé ; aucune échéance née ni d'« À faire » d'une échéance passée ; aucune CA3 préparée ; la paie et la vie sociale plus lues ; la copie des échanges avec les pièces de la société, hors de la place.
- **Provision et crédit** : répartition dont la somme égale le reste, refus d'un centime de part et d'autre, d'une part négative et d'une seconde note ; avoir d'acompte de la part rendue ; crédit imputé ou remboursé ; « À faire » fermé au dernier centime soldé, ouvert tant qu'il en reste un ; contrôle de nuit du montant à régler.
- **Fin de la relation et vigilance** : les deux choix de l'« À faire » ; « La relation continue hors de PILIQI » sans départ des cinq ans, revues arrêtées, note possible plus tard ; refus de la mission qui fait partir les cinq ans de sa date ; effacement la veille gardé, le jour même fait.
- **Lettre papier** : dépôt comme pièce, contrôlé comme tout fichier reçu, sans valoir signature ; honoraires refusés avant la nouvelle signature.
- **Foyer fiscal** : création sur un dossier lié, refusée sur un dossier au lien terminé ; rattachement changé par le seul propriétaire ; lecture seule à la fin du lien ; équipe que le rattachement n'élargit pas.
- **Départ et révocation du cabinet** : liste du départ, annulation avant la date d'effet, chaque lien fini, chaque invitation et demande « Close », chaque client prévenu ; une provision non imputée sans note ni « À faire » ; « Effacer maintenant » fermé tant qu'une copie de fin de lien manque ; vigilance sans fin de la relation notée effacée cinq ans après la fin du lien.
- **Radiation** : note de la répartition, avoir d'acompte, imputation ou remboursement noté d'un crédit permis ; « À faire » né puis fermé.
- **Place des documents** : aucun dépôt du cabinet lié ni de l'expert-comptable déclaré chez une société suspendue ou résiliée.
- **Isolation** : fiche d'un autre établissement du cabinet, dossier d'un autre cabinet, client d'un autre cabinet ; recopie du SIREN corrigé seulement dans les dossiers liés de chaque cabinet, depuis son contexte ; à la fin d'un lien côté client, l'identifiant du dossier seul ; « Inviter un client » qui ne lit que le répertoire Sirene ; chaque lecture de la fin du lien et du départ sur son index.
- **Concurrence** (groupe `concurrence`) : fin du lien et émission d'une facture ; fin du lien et note de la répartition ; deux naissances du même SIREN ; départ et facture au jour d'effet.
- **Navigateur** (`tests/Browser`) : chaque geste de chaque écran ci-dessus, dont « Inviter un client », la liste des invitations, la page de l'invitation, la répartition d'une provision, l'« À faire » à deux choix, le refus de la mission, le dépôt d'une lettre papier, le rattachement d'un foyer, « Quitter PILIQI » et « Effacer maintenant » d'un cabinet parti.

### Lots du plan touchés

D'après le relevé du cahier et du plan (`releve-cahier-plan-cabinet.md`) et les lois à relire : L38 et L56 (autres plateformes pour les dossiers non liés, retirées), L47 et L48 (vigilance, dossiers et invitations), L53 (fiche du dossier, sans l'assistant de création), L61 (immobilisations du dossier), L69 et L70 (honoraires et fin du lien), L72 et L74 (missions et foyer fiscal rattaché), L80 (conservation), L83 et L90 (abonnement et départ du cabinet), CT3 (tests transverses : un dossier au lien terminé à la place d'un dossier d'un client hors de PILIQI).
