# Vérification de la vague B, tour 2

Vérification indépendante et adverse de la préparation de la vague B, sans rien corriger. Règles lues au commit 348f0bf0 (`git show`), maquette à 28b7ae5c.

Tout ce que cette vérification a écrit est dans `/tmp/claude-0/s/776445562285/scratchpad/verif-vague-b-2/`, hors ce fichier :

- `regles/` : copie des règles ;
- `porte/` : sortie et copie des empreintes de la porte relancée ;
- `essai/` : faux cas, `resultats.txt` et `resultats2.txt` ;
- `outils/` : scripts (`completude.py`, `balayage.py`, `balayage2.py`, `sortantes.py`, `tirage.py`, `citations.py`, `figees.py`, `faux.py`) ;
- `tirage.txt` : les 25 entrées tirées au hasard (graine 1224).

## Verdict

**Pas prête : 3 défauts bloquants, 10 défauts non bloquants.**

Les six défauts bloquants du tour 1 sont bien corrigés. Le tour 2 en trouve trois nouveaux :

- un écran nouveau dont la consigne contredit la règle de la place ;
- une page de l'éditeur à qui il manque deux données des règles ;
- un état du PDF des commissions que l. 38 demande et que rien ne prévoit.

## 1. Complétude

**Pages de la vague B.**

- Le relevé compte 190 pages de vague B (`recouvrements.tsv`), et toutes sont dans `vague-b-table.tsv`, chacune avec une seule vague.
- La table a 199 lignes, sans doublon. Les 9 lignes de plus sont justifiées (Q42, Q48) : images-module-23/index, N9.6, images-module-09/index, SP3, SP4, SP5, SP7, SP11, SP12.
- 271 chemins au total dans les lots. Aucun n'est dans deux entrées, et chaque variante est dans le lot de sa page vivante.
- Les 18 pages qui sortent de B ont été relues (`sortantes.py`). Leur menu a déjà « Caisse » en tête de « Ventes », et elles ne portent ni formule, ni « Paiement par lien », ni commission, ni « Stockage ». Elles sortent à bon droit.

**Balayage de la maquette.** J'ai cherché moi-même : Paiement par lien, 20 €, carte, neuf fonctions, Stockage, place, 1 Go, abonnement, commission, trois mois offerts. Hors de la vague B, chaque touche est dans l'un de ces cas :

- un faux positif : formule d'hébergement, de menu ou d'inventaire ; « 20,00 € HT par mois » d'un établissement rouvert ; stockage de session ; « 128 Go » d'un téléphone ; commission OSS, de dépôt-vente, de banque ou de carte ;
- une variante figée de la vague A ;
- une page de vague C (SP6, SP8, fenêtres du cabinet, conditions générales vues par un cabinet).

**Pages du cabinet.** Aucune page du cabinet n'est dans B. Le faux cas m8 (page de vague C) et m14 (écran vu par un cabinet) sont refusés.

**Variantes figées.** Les 26 variantes figées ont un texte visible différent de leur page vivante. Les 23 variantes à corriger ont le même texte que la leur (`figees.py`).

**Écrans nouveaux** (41, relus un à un contre les règles) :

- **commission-paiement-en-ligne.md l. 38.** Sont prévus : la bulle, la case (W30-CASE-COCHEE), la page « Paiement en ligne » (pages de WBf, W30-PEL-SANS-TVA, W30-PEL-ZERO), la facture complémentaire, la phrase du trop retenu, « À traiter » avec « Marquer traitée », la note à deux et l'onglet « Commissions » (TOTAUX, LISTE, REFUS). **Manque** : la remise d'une hausse du taux sur le PDF (défaut bloquant 3).
- **place-des-documents.md l. 21 à l. 23.** Sont prévus : l'alerte à 80 % (C26, C24, EM-C1), la place pleine (EM-C2, W30-PLACE-COMPTABLE), la section « Abonnement » au forfait seul, au-delà et sans limite, le retrait et la fin de « Stockage ». **Le refus d'un dépôt (l. 18) est faux** (défaut bloquant 1).
- **administration-de-l-editeur.md.** Les fiches sont sans montant ni place (l. 46, l. 97). **Les statistiques (l. 69) sont incomplètes** (défaut bloquant 2).

## 2. Exactitude

**Montants recalculés à la main.** Les cas suivants sont justes, plafond du mois compris (ligne du plafond = montant plafonné moins la somme des lignes arrondies, l. 54) :

- **Abonnement par mois et premières étapes :**
  - ME-DEC, ME-NOV, ME-PRIX-FICTIF (258,00 €) ;
  - ME-SANS-STOCKAGE, ME-SANS-VC ;
  - AM-SEP, AM-NOV (plafond −1,32 €), AM-TOTAL ;
  - BQ-BRASSERIE-MOIS, BQ-BRASSERIE-1RE (26 jours sur 31, plafond −2,50 €), BQ-ETAPES ;
  - BDQ-*, SM-FENETRE.
- **Paiement à l'année :** HT-ANNEE (805,80 €) et HT-HAUSSE. La hausse passe de 20 à 30 factures en plus, puisque l'option commence à 30 (l. 33) : 30 × 0,20 × 0,85 × 12 = 61,20 € par an, puis 65/365 = 10,90 € HT. Suivent HT-ANNEE-APRES et HT-ETAT.
- **Commission :** ME-COM-NOV (42 paiements en métropole, 10 à Saint-Denis, 5 à Cayenne : 13,25 € dus, 13,28 € retenus, 0,03 € de trop), MF-COM-NOV, COM-NOV-TOUTES.
- **Versements de Stripe :** les cas VERS-*.

Les textes de la bulle, de la case, de la page « Paiement en ligne », du trop retenu et de la place sont mot pour mot ceux des règles. La porte le vérifie, et je l'ai relu.

**Corrections du tour 1, vérifiées :**

- ME-PRIX-FICTIF à 258,00 € (WBa-C16, WBd-C5) ;
- familles séparées (HT-ANNEE pour WBa-C7 et C13, AM-SEP pour WBa-C18 à C20), chacune avec la bonne société dans sa ligne « Changé » ;
- phrase du comptable sur WBa-C4 et C6 ;
- WBh-C7 et C11 sans aucun prix ;
- VERS-* (Q56) et WBh-C4 (Q55) ;
- citations mortes : 110 remplacements relevés dans les consignes, cibles non vides et justes sur l'échantillon relu ;
- W30-RETRAIT-STOCKAGE, W30-FIN-STOCKAGE et W30-RETRAIT-VC : textes de l. 23 et l. 45, effet au 01/01/2028 conforme à « chaque mois, le 1er du mois suivant » ;
- WBe-C10 (Q63) : conforme à abonnements.md l. 78 et abonnements-formules.md l. 48.

**Tirage de 25 entrées** (graine 1224, `tirage.txt`) :

- WBb-C7, C15, C3, C20, C12 ;
- WBi-C16, C11, C14 ;
- WBj-C3, C10, C7, C6 ;
- WBf-C2, C13, C14, C20 ;
- WBa-C9, C10 ;
- WBg-C15 ;
- WBe-C19, C5 ;
- WBd-C10, C8 ;
- WBh-C9, C6.

Pour chacune, les textes à ôter sont sur la page, aucun texte à faire apparaître n'y est déjà, et les montants viennent des cas. Deux défauts en sortent : citation d'un titre (non bloquant 4) et citation déplacée (non bloquant 5).

## 3. Outil

**Porte relancée.** Commande : `flock … python3 -I porte-vague-b.py --sortie … --empreintes …`, sur une copie des empreintes.

- Résultat : A 0, B 0, C 0, D 0, E 0 ; 244 à dessiner, F 1, G 32 ; total 277 ; code 1.
- C'est conforme à `reponses-vague-b-1.md`, et la copie des empreintes reste identique.

**27 faux cas**, sur des copies des lots et des calculs (`essai/`). **21 sont refusés** :

| Faux cas | Section qui le refuse |
|---|---|
| Bulle à 0,25 € | A et B |
| Ancien nom de formule | B |
| Commission sur la page d'un lien | B |
| Ligne « Changé » vers une ligne vide | B |
| Montant inventé | A |
| Page dans deux lots | B |
| Page de vague C | B |
| Variante figée oubliée | B |
| Cas de calcul faux | A |
| Menu sans « Caisse » | B |
| Texte à ôter absent de la page | B |
| État vide manquant | B |
| Écran vu par un cabinet | B |
| Texte « Paiement en ligne » sur « Abonnement » | B |
| Prix fictif faux | A, par le recalcul |
| « Paiement par lien » à 20 € | B |
| Page vivante sans lot | B |
| 0,22 € en métropole | B |
| Trop retenu faux | A |
| 812 Mo | B |
| Case de connexion fausse | B |

**Six passent sans aucun problème** (défaut non bloquant 1) : m4, m15, m18, m21, m24, m25.

## Défauts bloquants

1. **WBi C23 : le refus d'un dépôt faute de place met les chiffres de la place dans le panneau d'un établissement, et le refus du panneau n'est demandé nulle part.**
   - **Ce que dit la consigne.** C23 part de `images-module-1d/images-module-05-E5.6-fiche-achat.html` et prend pour modèle `images-module-05-E5.6-joindre-la-facture.html`. Ce sont deux pages du panneau d'un établissement (menu de Montreuil, « Responsable de l'établissement »). Son état rempli demande pourtant « Il reste 0 Mo ; cet envoi pèse 4,2 Mo. » et le bouton « Ajouter « Stockage » ».
   - **Ce que disent les règles.**
     - place-des-documents.md l. 18 et l. 22 : dans le panneau d'un établissement, aucun chiffre pour personne.
     - abonnements.md l. 37 : au propriétaire et à l'administrateur, le refus se montre sans chiffre ni bouton.
     - Le propriétaire lit « Ajoutez « Stockage » dans l'espace de la société, page « Abonnement ». », l'administrateur « Seul le propriétaire change les fonctions et les options. ».
   - **Ce qui manque.** Ces deux textes ne sont demandés par aucune entrée ni aucun écran : seule la liste des textes de `consignes-vague-b.md` (l. 161) les nomme. L'état « vide » de C23 dit « le même message, sans chiffre ni bouton », sans eux.
   - **Pourquoi la porte ne le voit pas.** Le faux cas m15, qui ajoute « Il reste 0 Mo … » à une page du panneau (WBi-C11), passe.
   - **Correction.** Faire deux écrans.
     - Le refus dans le panneau : fiche d'achat de Montreuil, sans chiffre ni bouton, avec « Ajoutez « Stockage » … » pour le propriétaire et les états de l'administrateur et des autres comptes.
     - Le refus dans l'espace de la société, avec « Il reste [x] Mo ; cet envoi pèse [y] Mo. » et le bouton : par exemple la pièce d'une charge, page « Charges ».
     - Ajouter à la porte le refus de tout chiffre de la place et de tout « Il reste … Mo » sur une page du panneau.
2. **WBh-C5 (`images-module-25/N25.18-statistiques-jour.html`) : il manque le total des commissions du mois et la place de toutes les sociétés.**
   - **Ce que dit la règle.** administration-de-l-editeur.md l. 69 demande deux choses :
     - le total des commissions de chaque mois, toutes les sociétés additionnées, lu dans `commissions_mois`, jamais par société (ajouté par W30 lot 1) ;
     - la place utilisée par toutes les sociétés, additionnée, montrée seulement à partir de 10 sociétés (ajoutée par la carte, 3ca2e9b3).
   - **Ce que fait l'entrée.** Elle n'ajoute que les huit fonctions. La page ne se redessine qu'une fois, et rien d'autre ne porte ces deux données.
   - **Correction.** Les ajouter à la consigne et aux textes à faire apparaître : le total de novembre 2027 du cas COM-NOV-TOUTES, et un total de place à fixer par une question Q64 « (décision de Claude, option recommandée) ».
3. **Le PDF de la facture des commissions n'a pas la remise d'une hausse du taux.**
   - **Ce que disent les règles.** commission-paiement-en-ligne.md l. 38 range parmi les images à faire accepter « le PDF de la facture des commissions (somme retenue, trop retenu à rendre, remise d'une hausse du taux) ». La l. 23 décrit cette remise : la plus petite remise HT en centimes qui ramène le TTC d'un taux à ce que Stripe a retenu, la TVA calculée sur la base remisée.
   - **Ce que font les lots.** W30-PDF-COMMISSIONS ne porte que la somme retenue et le trop retenu. Aucun écran, état, cas ni question ne parle de la remise : « hausse du taux » n'est dans aucun lot, ni dans les consignes, ni dans questions.md.
   - **Correction.** Ajouter un écran ou un état décrit, par exemple une hausse légale du taux d'un DOM qui dépasse les 0,22 € retenus. Lui donner son cas de calcul selon l. 23 et ses textes contrôlés par la porte.

## Défauts non bloquants

1. **Trous de la porte.** Six faux cas passent :
   - m4 : « 1,2 Go utilisés sur 1 Go inclus ». Le motif « [x] utilisés sur [1 Go] compris » et « 0 Mo restant » ne sont pas dans `TEXTES_REGLE` ni dans `DEBUT_PLACE`.
   - m21 : « -0,2 Go restant », alors que l. 22 dit « jamais un nombre négatif ».
   - m15 : chiffres de la place dans le panneau d'un établissement (voir le défaut bloquant 1).
   - m18 : bulle à 0,20 € sur la page de Logistique Rivage, dont le forfait propre met la commission à 0 € (Q37). `bulle_juste` ne connaît que 0,20 €.
   - m24 : « 255,00 € » sur la fiche d'une société vue par l'éditeur, que l. 46 et l. 97 interdisent.
   - m25 : « Plafond de 78 € HT par mois ». 78,00 € est admis comme prix des règles, parce qu'il est le total de l'exemple de l. 54.

   Les consignes actuelles sont justes sur ces points, hors C23. Correction : ajouter ces contrôles.
2. **490 et 510 factures sur les pages du forfait propre.** Ces nombres sont faux depuis 78026949 : la règle dit 480 en plus et 500 par mois, avec le sujet « Devis pour plus de 500 factures par mois » (abonnements-formules.md l. 33).
   - Pages : WBa-C11, WBb-C8, WBh-C6, WBh-C8, WBh-C9, WBh-C10, par exemple « au plus 490 factures en plus par mois », « Devis pour plus de 510 factures par mois », « Factures par mois 510, dont 20 comprises ».
   - Les lots réécrivent ces phrases (formule → forfait) sans corriger les nombres. Correction : les ajouter aux textes à ôter et à faire apparaître.
3. **WBa-C11 : la place de Logistique Rivage reste « [x] utilisés sur 1 Go compris ».** Q40 et Q54 ne la fixent pas, et un forfait propre peut fixer sa place comprise (Q53). Le dessinateur inventerait donc la valeur. Correction : la fixer par une question.
4. **WBi-C3 et WBi-C16 citent « guichet-unique-oss.md l. 12 »** dans leur raison et leur ligne « Changé ». Cette ligne est le titre « ## Décisions de l'éditeur » : non vide, la porte l'accepte. Correction : citer abonnements-formules.md l. 20 ou l. 22, ou la ligne du guichet unique qui dit son accès.
5. **WBi-C11 garde « abonnements-formules.md l. 36 »** dans la ligne de bande qu'il réécrit en « (le bon de commande est dans le forfait) ». La l. 36 parle des établissements du forfait. La porte ne voit que les citations vers une ligne vide, pas celles qui ont glissé. Correction : citer l. 20.
6. **Boulangerie des Quais a deux places.** Q40 la fixe à 819,2 Mo, mais C23, W30-PLACE-PLEINE (1,2 Go), W30-PLACE-COMPTABLE et EM-C2 la montrent pleine. Correction : dire dans Q40 que ces écrans montrent un état plus tard, et à quelle date.
7. **Place pleine après un envoi refusé.** Le texte « La place de vos documents déposés est pleine : un envoi a été refusé. … » n'est dessiné qu'en e-mail (EM-C2). l. 21 le veut aussi dans l'« À faire », la cloche et le bandeau de « Abonnement » ; W30-PLACE-PLEINE ne montre pas ce bandeau. Correction : l'y ajouter.
8. **Renvoi aux questions incomplet.** `vague-b.md` et `consignes-vague-b.md` renvoient à « questions.md (Q35 à Q53) », alors que les questions de la vague B vont jusqu'à Q63.
9. **N17.10 (vague C) : défaut de menu non noté.** `N17.10-noter-un-depot-fenetre-expert-comptable-declare` allume « TVA » au lieu de « Impôts et taxes ». Q44 nomme N17.10, mais ce défaut n'est pas écrit dans la liste du reste de la vague C (`vague-b.md`). Correction : l'y écrire.
10. **Lot 1 bis (remarque hors du périmètre).** La liste des tâches de la session dit le lot 1 bis de W30 en cours : commission à 0,22 € TTC partout, plus de remboursement du trop retenu. S'il est commité avant le dessin, les entrées de la commission de la vague B sont à reprendre : les textes à 0,24 €, W30-TROP-RETENU, W30-NOTE-A-DEUX et les cas ME-COM-NOV et VERS-*.
