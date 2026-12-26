# Réponses à la vérification de la vague B, tour 2

Réponse à `verification-vague-b-2.md` et aux seize points de la demande du tour 2. Les règles sont lues au commit 348f0bf0 (`git show`). Rien n'est écrit dans la maquette.

Aucun défaut n'est jugé faux : chacun est corrigé ci-dessous.

## Ce qui a été refait

Avant tout changement, ces fichiers ont été copiés dans `copies-avant/tour2-vague-b/` :

- les lots `lots/WBa.json` à `lots/WBj.json` et `lots/WB-liens.json` ;
- `verif/porte-vague-b.py` et `consignes-vague-b.md` ;
- `questions.md`, `vague-b.md`, `vague-b-ecarts.md`, `vague-b-table.tsv` et `ecrans-nouveaux.tsv` ;
- les outils de `vague-b-outils/` et l'essai de la porte, `essai-porte-b/`.

Ils ont ensuite été refaits. Dans `questions.md`, Q64 à Q72 sont ajoutées à la suite, chacune marquée « (décision de Claude, option recommandée) », et Q40 est complétée.

Les changements de la porte sont dans `vague-b-outils/patchs/patch_porte_3.py`, `patch_porte_4.py` (place de Logistique Rivage) `patch_porte_5.py` (recalcul de COM-NOV-TOUTES) et `patch_porte_6.py` (« cet envoi pèse » dans un panneau). Ils sont marqués « TOUR 2 DE LA VAGUE B » dans la porte.

## Défauts bloquants de la vérification

1. **WBi C23 : refus d'un dépôt faute de place.** D'accord. Il y a maintenant deux écrans, tous deux de Boulangerie des Quais, le 10/01/2028 (Q66, Q70).
   - **C23, dans le panneau de « Boulangerie des Quais · Lyon 2e »** (`espace` « panneau »).
     - Pièce refusée : celle du fournisseur, sur une facture d'achat.
     - Règles citées : place-des-documents.md l. 18 et abonnements.md l. 37.
     - Le propriétaire voit « Ce fichier n'a pas été enregistré : la place des documents déposés de la société est pleine. Rien ne s'efface. » et « Ajoutez « Stockage » dans l'espace de la société, page « Abonnement ». ».
     - L'administrateur qui a accès à tous les établissements voit aussi « Seul le propriétaire change les fonctions et les options. ».
     - Tout autre compte voit le refus de place-des-documents.md l. 18 pour les autres comptes.
     - Aucun chiffre et aucun bouton. Le champ `doit_manquer` liste ce qui est interdit : « Il reste … », « utilisés sur », « Mo restant », « Ajouter « Stockage » » et « Vos documents déposés occupent ».
   - **C23b, dans l'espace de la société** (`espace` « societe »).
     - Pièce refusée : celle d'une charge.
     - Page de départ et modèle : `images-module-1d/images-module-10-E10.1-ajouter-une-charge-carburant.html`.
     - Textes : le refus, « Il reste 2,1 Mo ; cet envoi pèse 4,2 Mo. » et le bouton « Ajouter « Stockage » ».
     - L'administrateur voit le refus sans le bouton ; un autre compte voit le refus des autres comptes.
   - **Porte.**
     - Avant le dessin, un écran de panneau doit avoir dans `doit_manquer` au moins « Il reste » et « Ajouter « Stockage » ».
     - Aucun texte de `doit_manquer` ne peut être dans `doit_apparaitre`.
     - Aucune consigne d'une page de panneau ne peut demander un chiffre de la place, une alerte de la place ou ce bouton.
     - Une page de panneau est reconnue à l'en-tête « Établissement » de son texte visible. Pour un écran nouveau, elle est reconnue au champ `espace`, ou à l'en-tête de son modèle quand `espace` manque.
     - Une fois dessiné, aucun texte de `doit_manquer` ne peut être sur la page.
     - Les deux moitiés du refus de l'espace de la société, « Il reste [x] Mo » et « cet envoi pèse [y] Mo », sont refusées dans un panneau (`patch_porte_6.py`).
     - Le faux cas m15 est refusé (section B). L'essai a deux cas dessinés, `c23-juste` et `c23-chiffres`.
   - `ecrans-nouveaux.tsv` et la liste des écrans non dessinés renvoient à C23 et à C23b.

2. **WBh-C5 (`N25.18-statistiques-jour`) : statistiques de l'éditeur.** D'accord (Q64).
   - La page porte « Place utilisée par toutes les sociétés : 146,3 Go ».
   - Elle porte aussi « Commissions de novembre 2027, toutes les sociétés : 16,40 € HT (19,25 € TTC) », cas COM-NOV-TOUTES.
   - La porte recalcule ce cas depuis le texte des règles (`patch_porte_5.py`). C'est la somme des factures de novembre de Mobile Express (11,40 € HT, 13,25 € TTC) et de Maison Ferrand (5,00 € HT, 6,00 € TTC), chacune avec sa TVA. Le cas `a-recalcul-toutes` de l'essai le prouve.
   - Sa phrase dit qu'aucune société n'est nommée et que la place et les commissions sont additionnées.
   - Les citations glissées des lignes 66 et 90 sont remplacées par administration-de-l-editeur.md l. 69.
   - La ligne « Changé » cite les deux règles (abonnements-formules.md l. 19 ; administration-de-l-editeur.md l. 69).

3. **PDF des commissions : remise d'une hausse du taux.** D'accord (Q68).
   - Écran nouveau **W30-PDF-HAUSSE-TAUX** (WBc), `images-module-24/N24.6-facture-des-commissions-remise-hausse-du-taux.html`.
     - Modèle : N24.6-facture-de-piliqi-deux-territoires.
     - Règles citées : commission-paiement-en-ligne.md l. 23 et l. 38.
     - On y arrive par la ligne « Commissions de février 2028 » de N24.2.
   - Cas ME-COM-HAUSSE :
     - taux fictif de 10,5 % à La Réunion, contre 8,5 % retenus ;
     - « Remise d'une hausse du taux » de −0,01 € ;
     - 11,39 € HT, 1,89 € de TVA, 13,28 € TTC ;
     - 13,28 € retenus par Stripe, 0,00 € de trop retenu à rendre.
   - La porte recalcule ce cas depuis le texte des règles, remise comprise, et exige les textes de la remise sur tout écran de ce cas.

## Autres points bloquants de la demande

4. **Factures comptées de l'Hôtel des Tilleuls, payé à l'année.** D'accord (abonnements-formules.md l. 48, Q65). Le compte se fait sur l'année payée, du 06/02/2027 au 05/02/2028, jamais « sur 50 ».
   - **Cas HT-FACTURES-ANNEE.** Avant la hausse, 240 factures pour l'année. Après la hausse du 03/12/2027, 240 + ⌈30 × 12 × 65 / 365⌉ = 305, pour les 65 jours qui restent.
   - **Compteurs à chaque date.**

     | Date | Factures |
     |---|---|
     | 21/09 | 192 (alerte à 80 %) |
     | 26/10 | 241 |
     | 31/10 | 244 (4 au-delà en octobre) |
     | 30/11 | 251 (7 au-delà en novembre) |
     | 03/12 | 255 |
     | 07/01/2028 | 290 |

   - **Pages corrigées.** WBa-C4, C6, C7 et C13, WBb-C11 et C15, WBc-C18, WBe-C10, les vignettes de l'index du module 24 (WBe-C20), et les e-mails EM24.13 et EM24.14 (WBd-C17 et C18).
   - **Facture des factures au-delà** (WBc-C18, `N24.6-facture-factures-au-dela`).
     - Elle s'intitule « Factures au-delà du nombre de l'année, novembre 2027 ».
     - Sa ligne lit « 251 factures de l'année pour 240, dont 4 facturées en octobre ». Elle compte donc 7 factures en novembre, à 0,30 € HT la facture sans remise : 2,10 € HT, 0,42 € de TVA, 2,52 € TTC.
     - Elle a sa propre famille : aucune ligne du forfait, des fonctions ni du plafond, qui sont sur la facture de l'année. Avant, la famille commune des factures de PILIQI y demandait « Forfait » et « Plafond de 79 € HT par mois ».
     - La consigne de la carte (« Lignes : forfait… ») n'y est plus reprise : la page suit la seule consigne de la vague B.
   - **Facture de la hausse du 03/12/2027** (WBc-C19, `N24.6-facture-hausse-en-cours-d-annee`). Même correction que C18, faite pour la même raison.
     - Sa seule ligne est « Factures en plus de 20 à 50 par mois », du 03/12/2027 au 05/02/2028, 65 jours sur 365, 61,20 € pour un an, 15 % de moins compris.
     - Montants : 10,90 € HT, 2,18 € de TVA, 13,08 € TTC (cas HT-HAUSSE).
     - Elle a sa propre famille, sans forfait, fonctions ni plafond, et ne reprend plus la consigne de la carte.
   - **Même défaut sur l'avoir de Mobile Express** (WBc-C15, `N24.6-avoir-de-piliqi`).
     - Sa seule ligne négative est « Établissement en plus » : −20,00 € HT, −4,00 € de TVA, −24,00 € TTC. Le reste dû d'octobre passe de 306,00 € à 282,00 € TTC.
     - Il a sa propre famille (abonnements.md l. 50), sans forfait, fonctions ni plafond.
   - La facture de l'année (WBc-C16) garde le forfait, les fonctions et le plafond.
   - La facture au-delà est comptée à son prix public : « au prix de l'option » s'ôte de la bande de WBh-C8.
   - La porte recalcule ce cas. Elle refuse tout autre nombre de factures de l'année que 240 ou 305, et tout compteur au mois pour cette société.

5. **W30-A-TRAITER (administration-de-l-editeur.md l. 91).** D'accord (Q69).
   - L'état rempli a deux paiements illisibles, le 28/11 et le 29/11.
     - Le premier porte la liste des commissions possibles (PS-7Q2F-0B14 et PS-7Q2F-0B15, SAS Mobile Express) et le texte « vérifiez » de la l. 91.
     - Le second porte « Aucune commission possible… ».
   - L'état vide est la liste vide.
   - La porte exige les trois textes de la l. 91 sur l'écran. Ils sont dans `TEXTES_REGLE`, contrôlés contre la ligne de règle.

6. **490 et 510 factures.** D'accord (Q72).
   - Les pages du forfait propre et des factures en plus montrent 480 en plus et 500 par mois. Ce sont WBa-C11, WBb-C7, C8, C10, C11, C12 et C17, et WBh-C6, C8, C9 et C10.
   - « 490 » et « 510 » sont dans les textes et les lignes de bande à faire disparaître.
   - Le motif de la bande ne laissait pas passer « au plus 490 » ; il est corrigé.
   - La porte refuse « 490 » ou « 510 » dans tout texte à montrer.

7. **WBa-C11 : place de Logistique Rivage.** D'accord (Q67, « (décision de Claude, option recommandée) »).
   - Son forfait propre comprend 5 Go. La page porte « 3,1 Go utilisés sur 5 Go compris ».
   - La porte refuse « 1 Go compris » pour cette société, avant et après le dessin (`patch_porte_4.py`). Le cas `b-lr-place` de l'essai le prouve.

## Défauts non bloquants

1. **Trous de la porte.** D'accord. Contrôles ajoutés :
   - **m4.** `TEXTES_REGLE` reçoit « 1,2 Go utilisés sur 1 Go compris », « 37 Mo utilisés sur 1 Go compris », « 3,1 Go utilisés sur 5 Go compris », « 0 Mo restant » et « Il reste 2,1 Mo ; cet envoi pèse 4,2 Mo. ». `DEBUT_PLACE` reconnaît « [x] Mo utilisés sur », « [x] Mo restant » et « Il reste [x] Mo ». « 1 Go inclus » est donc refusé.
   - **m21.** Tout nombre négatif de la place est refusé (place-des-documents.md l. 22).
   - **m15.** Chiffres et bouton de la place refusés dans un panneau (bloquant 1).
   - **m18.** La bulle de la commission ne se met pas sur une société dont le forfait propre la met à 0 € (Logistique Rivage, Q37).
   - **m24.** Aucun montant sur la fiche d'une société vue par l'éditeur (`N25.4-fiche-societe`, `N25.21-fiche-abonnement`).
   - **m25.** Le plafond permis est 79 € HT, ou 84 € HT dans le cas ME-PRIX-FICTIF ; « 78 € » comme plafond est refusé.
   - **Autres contrôles.**
     - La porte refuse une citation qui tombe sur un titre au commit (point 4) et les citations glissées connues (point 5).
     - Elle refuse un compteur au mois pour l'Hôtel des Tilleuls (bloquant 4).
     - Elle refuse 490 et 510 (bloquant 6).
     - Elle refuse un écran de la l. 91 sans ses textes (bloquant 5) et un écran de remise sans ses textes (bloquant 3).
   - **Faux cas.** Les vingt-sept faux cas de `faux.py` (m1 à m27), lancés sur une copie et sur la porte finale, sont tous refusés (`tour2-vague-b/faux-sortie-4.txt`). Les six nommés le sont à la section B.

2. **490 et 510.** Voir le bloquant 6.

3. **Place de Logistique Rivage.** Voir le bloquant 7.

4. **WBi-C3 et WBi-C16 citaient guichet-unique-oss.md l. 12, un titre.** D'accord. Leur raison et leur ligne « Changé » citent guichet-unique-oss.md l. 90. La porte refuse maintenant toute citation qui tombe sur un titre.

5. **WBi-C11 citait abonnements-formules.md l. 36 pour le bon de commande.** D'accord. La ligne de bande cite abonnements-formules.md l. 20 (« le bon de commande est dans le forfait »), comme WBi-C9 et C10.

6. **Dates de la place de Boulangerie des Quais.** D'accord. Q40 est complétée et Q66 donne la date de chaque écran.

   | Date | Place | Écrans |
   |---|---|---|
   | 13/12/2027 | 819,2 Mo, l'alerte à 80 % | C26, EM-C1 et C24 |
   | 10/01/2028 | premier envoi refusé, « Il reste 2,1 Mo ; cet envoi pèse 4,2 Mo. » | C23, C23b, EM-C2 et C27 |
   | 20/01/2028 | 1,2 Go après des dépôts du comptable, jamais refusés | W30-PLACE-PLEINE |

   - W30-PLACE-COMPTABLE est marqué chemin illustratif du 10/01/2028.

7. **Bandeau de la place pleine après un envoi refusé.** D'accord.
   - W30-PLACE-PLEINE porte en haut le bandeau né du premier envoi refusé le 10/01/2028 (place-des-documents.md l. 21), avec « Ajouter « Stockage » ».
   - Pour l'administrateur, le bandeau est sans bouton, avec « Seul le propriétaire change les fonctions et les options. ».
   - EM-C2 porte le même texte.

8. **Renvoi aux questions.** D'accord. `consignes-vague-b.md`, `vague-b-ecarts.md` et `vague-b.md` écrivent « Q35 à Q72 ». Ce nombre est lu dans `questions.md` (dernière « ## Q »), jamais écrit à la main.

9. **N17.10 dans la vague C.** D'accord.
   - `images-module-1d/images-module-17-N17.10-noter-un-depot-fenetre-expert-comptable-declare.html` est dans la liste de la vague C de `vague-b.md`.
   - Son défaut y est noté : le menu de l'expert-comptable déclaré allume « TVA » au lieu de « Impôts et taxes » (questions.md Q44).
   - Ce défaut est vérifié sur la page : `class="ni on"` porte sur « TVA ». Sa page de fond, `impots-et-taxes-expert-comptable-declare`, l'a sur « Impôts et taxes ».

10. **Lot 1 bis de W30 (0,22 € TTC) : hors du périmètre.** Ce tour suit les règles au commit 348f0bf0, où la commission est de 0,20 € HT et le trop retenu se rend. Si le lot 1 bis est commité avant le dessin de la vague B, ces éléments sont à refaire depuis les nouvelles règles :
    - les textes de la commission à 0,24 € TTC ;
    - W30-TROP-RETENU et W30-NOTE-A-DEUX ;
    - les cas ME-COM-NOV, MF-COM-NOV et VERS-* ;
    - les écrans de ce tour, ME-COM-HAUSSE et W30-PDF-HAUSSE-TAUX ;
    - le total COM-NOV-TOUTES de WBh-C5 ;
    - le recalcul de la section A de la porte.

## Autres points de la demande

- **Q40.** Elle dit maintenant, pour chaque écran de Boulangerie des Quais, la date où il la montre (non bloquant 6).
- **Phrase de la place sur l'invitation d'un cabinet (place-des-documents.md l. 22).**
  - Elle va sur `images-module-13/N13.5-invitation-du-cabinet.html`, la page de l'invitation du cabinet vue par la société invitée (C14, cabinets.md l. 52, Q71).
  - La liste des écrans non dessinés et `vague-b.md` nomment cette page, laissée à la vague C.
- **C23 cite aussi abonnements.md l. 37.** Cette règle demande de montrer le refus au propriétaire et à l'administrateur sans chiffre ni bouton (bloquant 1).

## Contrôle

- **Porte de la vague B** (`flock verif/porte.lock python3 -I verif/porte-vague-b.py`), lancée après le dernier changement des lots, des consignes et de la porte : A 0, B 0, C 0, D 0, E 0.
  - 248 pages et écrans restent à dessiner. Ce sont eux, avec F 1 et G 34 (après le dessin), qui donnent le code de sortie 1.
  - 97 lignes de règle sont citées.
- **Faux cas** (`faux.py`, copie dans `tour2-vague-b/`, sur une copie des lots, avec la porte finale) : 27 sur 27 refusés, chacun avec au moins un problème aux sections A ou B (`tour2-vague-b/faux-sortie-4.txt`).
- **Essai de la porte** (`essai-porte-b/essai.py`, relancé en entier sur la porte et les lots finaux) : 66 cas justes sur 66, 0 échec (`essai-porte-b/o-essai.txt`).
  - Les cas nouveaux de ce tour y sont tous, entre autres `b-place-panneau`, `b-lr-place`, `b-ht-annee-faux`, `b-l91-oublie`, `b-remise-oubliee`, `b-citation-titre`, `a-recalcul-ht-annee`, `a-recalcul-toutes` et `a-recalcul-remise`.
  - Il y a aussi les deux cas dessinés de C23, `c23-juste` et `c23-chiffres`.
- **`vague-b.md`** est refait après l'essai : essai 66/66, « Q35 à Q72 », N17.10 dans la liste de la vague C.
- **Adresses e-mail.**
  - Aucune adresse dans les lots, les consignes, la porte, les questions, ces réponses, `vague-b.md`, les écarts, la table, `ecrans-nouveaux.tsv`, les outils, les patchs ni `essai.py`.
  - `vb_scan.py` masque maintenant chaque adresse de la maquette dans `vague-b-outils/scan-vague-b.json` (« [adresse masquée] »). Les lots, `consignes-vague-b.md` et `vague-b-ecarts.md` refaits après ce masque sont identiques à ceux d'avant.
  - Des copies gardent les adresses fictives de la maquette, car rien ne s'efface :
    - `copies-avant/tour1-vague-b/vague-b-outils/scan-vague-b.json` et `copies-avant/tour2-vague-b/vague-b-outils/scan-vague-b.json`, copies d'avant le masque ;
    - 7 copies de pages de la maquette sous `copies-avant/tour2-vague-b/essai-porte-b/cas/` ;
    - les copies de pages que l'essai refait à chaque passage sous `essai-porte-b/cas/`.
- **Identifiants de modèle d'IA** : aucun dans ces fichiers.
