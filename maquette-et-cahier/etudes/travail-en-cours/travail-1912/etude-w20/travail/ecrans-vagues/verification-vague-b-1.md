# Vérification de la vague B, tour 1

Vérification indépendante de la préparation de la vague B, faite sans rien corriger. Les règles sont lues au commit 348f0bf0 avec `git show` ; la maquette est lue à HEAD 28b7ae5c.

Tout ce que cette vérification a écrit se trouve dans `/tmp/claude-0/s/776445562285/scratchpad/verif-vague-b-1/` : copie des règles, copie de la porte, lots copiés pour les faux cas, tirage des 25 pages, relevé des citations mortes (`outils/mortes.py`), consignes dédoublonnées (`cqc-dedup.txt`). Le seul fichier écrit ailleurs est celui-ci.

**Verdict : pas prête.** Il y a 6 défauts bloquants et 8 non bloquants.

## Résultats

### 1. Complétude

- **Recouvrements et table.** Les 190 pages de vague B de `recouvrements.tsv` sont toutes dans `vague-b-table.tsv`, sans doublon. La table compte en plus 9 pages qui ne sont pas en B dans le relevé : N9.6 et l'index du module 09, l'index du module 23, SP3, SP4, SP5, SP7, SP11 et SP12. Chacune est justifiée par Q42 ou Q48.
- **Lots.** Il y a 203 entrées et 38 écrans nouveaux, tous distincts. Chaque page est dans un seul lot, celui que donne la table. Les 26 variantes figées ne se mêlent à aucune entrée.
- **Variantes.** Les 23 variantes à corriger ont le même texte visible que leur page vivante. Les 26 variantes figées en diffèrent toutes, ce qui confirme qu'elles doivent rester figées.
- **Pages de cabinet.** Aucune page de cabinet n'est en B. N13.5-invitation-du-cabinet, C14 et C16 vont en C (Q43, Q44).
- **Recherche propre dans la maquette.** J'ai parcouru 5 983 pages HTML, sans les `depart-*`, avec les termes : Paiement par lien, 20 €, carte, neuf fonctions, Stockage, place, 1 Go, abonnement, commission, trois mois offerts, comptes compris, « moi-même ici », Plafond et « Changer votre formule ».
  - Hors des vagues, il ne reste que des faux positifs : « Commission européenne », commissions bancaires ou de dépôt-vente, « formule à prix unique », 128 Go.
  - En vague A, les seules occurrences sont dans les figées de « Je vends moi-même ici ».
- **Écrans nouveaux de commission-paiement-en-ligne.md l. 38.** Tous sont prévus : bulle, case de la connexion, page « Paiement en ligne » (avec TVA, sans TVA et à 0 €), PDF de la facture des commissions et de la facture complémentaire, phrase du trop retenu, « À traiter » avec « Marquer traitée », note à deux opérateurs, onglet « Commissions ».
- **Écrans nouveaux de place-des-documents.md l. 18 à 22.** Sont prévus : alerte à 80 %, place pleine, refus faute de place et place pleine née d'un dépôt du comptable.
- **Ce qui manque.** Les écrans de la l. 23 ne sont pas prévus (défaut bloquant 6).

### 2. Exactitude

- **Lecture des consignes.** Les consignes de WBa, WBf, WBg et WBh ont été lues entrée par entrée. Celles de WBb, WBc, WBd, WBe, WBi et WBj ont été lues dédoublonnées, chaque modèle de consigne avec la liste des entrées qui le portent (`verif-vague-b-1/cqc-dedup.txt`). Chaque montant est rapporté à son cas.
- **Montants recalculés par moi** : ME-DEC, ME-NOV, ME-OCT, ME-30J, ME-31J, ME-130, ME-SANS-DEVIS, ME-ANNEE, ME-RESTE, AM-SEP, AM-OCT, AM-NOV, AM-TOTAL, BQ-BRASSERIE-MOIS et -1RE, les cas BDQ, SM-NOV et SM-FENETRE, les cas HT-*, LR-MOIS, TM-NOV, MF-NOV (TTC), ME-COM-NOV, MF-COM-NOV et COM-NOV-TOUTES. Tous sont justes.
  - Pour BDQ : 47,00 € pour le forfait et les cinq fonctions, plus l'établissement en plus à 20,00 €, soit 67,00 € ; avec « Votre comptable », 82,00 €.
  - Commissions retenues : 0,24 € en métropole, 0,22 € à La Réunion, 0,20 € en Guyane ; le trop retenu est de 0,03 €.
- **Faux.** ME-PRIX-FICTIF est faux (défaut bloquant 1).
- **Textes de règle.** Bulle, texte à 0 € (Logistique Rivage, WBa-C11 et WBb-C8, conforme à Q37), case, trois textes de la page « Paiement en ligne », phrases de la place : mot pour mot ceux de la règle.
  - La commission ne se montre, dans un établissement, qu'à « Paiement en ligne » et à ses onglets, au propriétaire et au responsable. E6.11 dit bien qu'elle ne s'y montre pas.
- **Disparitions et apparitions.** Chaque texte de « doit_disparaitre » est sur sa page, et aucun texte de « doit_apparaitre » n'y est déjà (porte, section B à 0).
- **Tirage de 25 pages relues à la main** (graine 20261224 ; `verif-vague-b-1/tirage-25.txt`) : WBb-C9, WBf-C3, WBj-C4, WBf-C29, WBg-C19, WBf-C35, WBd-C9, WBa-C8, WBe-C3, WBi-C3, WBi-C18, WBj-C7, WBc-C2, WBa-C1, WBg-C8, WBj-C2, WBc-C11, WBb-C1, WBc-C18, WBi-C7, WBe-C1, WBd-C16, WBf-C31, WBi-C15, WBh-C4.
  - Les textes à ôter sont présents, les menus sont justes et les montants viennent des cas.
  - Seule réserve : WBh-C4 (défaut bloquant 4).

### 3. Outil

- **Porte originale relancée** avec une sortie et des empreintes à part. Résultat : A 0, B 0, C 0, D 0, E 0, 241 à dessiner, F 1, G 30, total 272. La copie des empreintes est identique à l'original.
- **Faux cas sur les consignes.** Ils sont passés sur une copie de la porte (`verif-vague-b-1/essai/porte-copie.py`) et une copie des lots ; 14 cas (`verif-vague-b-1/outils/faux_cas.py`). Ils sont rangés ci-dessous par résultat.
  - **Refusés comme attendu (B)** : texte à ôter absent ; texte à faire apparaître déjà présent ; figée mise en correction ; ligne de règle au-delà de la fin ; menu sans « Caisse » ; page dans deux lots ; page oubliée ; page de cabinet dans un lot B.
  - **Refusés comme attendu (A)** : montant inventé ; calcul changé (24 problèmes).
  - **Refusé en A et en B** : bulle à 0,25 €.
  - **Non refusés (B 0)** : ancien nom de formule dans « doit_apparaitre » ; « Paiement par lien » à 20 € HT dans « ce_qui_change » ; texte de la commission d'un établissement sur une page de la société.
- **Faux dessin en section C.**
  - Il est refusé pour : ancien nom de formule, « Paiement par lien » vendu à 20 €, bulle à 0,25 € (A et C) et textes demandés absents.
  - Le montant inventé que j'y avais mis (251,00 €) est tombé dans la bande, que la section A ne lit pas ; il n'a donc pas été relevé. Ce n'est pas un défaut de la porte : la bande n'est pas la page.
  - Ce faux dessin a aussi montré que la porte refuse les citations mortes déjà dans la bande (défaut bloquant 5).

## Défauts bloquants

1. **ME-PRIX-FICTIF est faux.**
   - `vague-b-outils/calcul_vague_b.py` l. 194 à 196 calcule le cas comme ME-DEC + 5,00 € : 260,00 € HT, 45,70 € de TVA, 305,70 € TTC.
   - Mobile Express a le forfait et les huit fonctions, soit 82,00 € HT. Avec le plafond fictif porté de 79 à 84 € HT, elle paie 82,00 € : 3,00 € de plus, pas 5,00 €.
   - Le cas juste : 258,00 € HT ; TVA 45,30 € (43,60 € à 20 % et 1,70 € à 8,5 %) ; 303,30 € TTC.
   - Entrées touchées : WBa-C16 (`N24.1-abonnement-prix-annonce`, « 250,00 € » devient « 260,00 € ») et WBd-C5 (`EM24.11-email-le-prix-change`). La porte ne peut pas le voir : elle prend les cas pour justes.
   - Correction : calculer +3,00 € HT (82,00 − 79,00) et mettre 258,00 € dans ces deux entrées, ou choisir un exemple fictif qui touche vraiment la société.

2. **Consignes de Mobile Express recopiées sur d'autres sociétés.**
   - WBa-C7 et C13 (SARL Hôtel des Tilleuls, à l'année) et WBa-C18, C19 et C20 (SAS Atelier Morel) ont pour premier « ce_qui_change » « … à −3,00 € … chaque montant repris du cas ME-DEC ».
   - Leur ligne de bande proposée est « Changé · Page « Abonnement » de Mobile Express ».
   - WBa-C7 et C13 n'ont aucun cas. Leurs pages montrent 805,80 € HT à l'année et 67,15 € HT par mois, avec 20 factures et sans option. Ces montants restent justes à la carte : 79,00 × 12 × 0,85 = 805,80.
   - Pour WBa-C18 à C20, les « Montants » (AM-SEP, AM-NOV, AM-TOTAL) contredisent cette même consigne.
   - L'Hôtel des Tilleuls a un cabinet lié (dossier 0512, « Espace relié »). WBa-C7 et C13 demandent la phrase « Les documents que votre comptable dépose chez vous… » (place-des-documents.md l. 22), mais WBa-C4 et C6 ne la demandent pas.
   - Correction :
     - Pour WBa-C7 et C13 : forfait et huit fonctions ramenés au plafond, montants de l'Hôtel des Tilleuls gardés (805,80 € et 67,15 €, cas HT-ANNEE), sans les 30 factures en plus de WBa-C4.
     - Pour WBa-C18 à C20 : « cas AM-SEP, AM-NOV, AM-TOTAL ».
     - Partout : la bonne société dans la ligne « Changé ».
     - Ajouter la phrase du comptable à WBa-C4 et C6.

3. **Prix demandés sur la fiche de l'éditeur.**
   - WBh-C7 (`N25.21-fiche-abonnement-formule-propre-en-vigueur`) demande une « ligne « Commission » … à la fiche (Logistique Rivage : 0 € HT) ».
   - Ses « Montants » font devenir les lignes de la fiche « les lignes du forfait et des fonctions, chacune à son prix HT ».
   - Or administration-de-l-editeur.md l. 32 dit que « la fiche de l'éditeur le montre sans ses prix, qui se lisent dans le geste à deux », et l. 46 que la fiche ne montre « jamais un montant ». La page dit elle-même : « Cette fiche ne montre aucun prix ».
   - WBh-C11 (`N25.4-fiche-societe-validee-abonnement`, aucun montant sur la page) demande aussi des « montants recalculés ».
   - Correction : sur la fiche, nommer le forfait propre, ses fonctions et sa commission propre, sans aucun prix. Les prix restent aux écrans du geste à deux (WBh-C6, C9, C10) et dans « Factures de PILIQI ». Ôter « montants recalculés » de WBh-C11.

4. **Montants demandés sans cas.**
   - **Versements de Stripe.** WBg-C3, C4, C5, C6, C7 et C16 demandent que « le versement porte, par paiement, les frais de Stripe et la commission de PILIQI retenue ». Leur « calcul » est vide, et aucun cas de `calculs-vague-b.json` ne parle d'un versement.
     - Les pages montrent VERS-7Q2F-1202 : paiements 1 420,06 €, frais 28,60 €, net 1 391,46 €, et l'opération de banque de 1 391,46 € tirée du relevé.
     - Ajouter une commission oblige à inventer son montant et casse l'égalité paiements − frais − commission = net, ou bien la ligne du relevé et le solde.
     - WBf-C19 (onglet « Versements », colonnes Net et Frais) ne dit rien de la commission, alors que integrations-et-paiement-en-ligne.md l. 20 et l. 48 la gardent avec chaque versement.
   - **Vue du mois de l'éditeur.** WBh-C4 (`N25.16-vue-du-mois`) dit que les factures des commissions du Cabinet Exemple « apparaissent ». Aucun cas ne leur donne de montant, COM-NOV-TOUTES ne compte que Mobile Express et Maison Ferrand, et ME-COM-NOV (13,25 €) et MF-COM-NOV (6,00 €) n'y sont pas demandées.
   - Correction : ajouter les cas (nombre de paiements de chaque versement × 0,24 €, net recalculé ou frais séparés, et ce que devient la ligne du relevé ; commissions du Cabinet Exemple), ou écrire que ces pages ne montrent que ce que les cas donnent (pour N25.16, ME-COM-NOV et MF-COM-NOV seules). Dire aussi si l'onglet « Versements » montre la commission.

5. **Citations mortes des bandes laissées sans cible.**
   - 58 entrées de la vague B portent dans leur bande 101 citations vers une ligne vide ou au-delà de la fin d'un fichier au commit 348f0bf0, hors des 11 « developpement.md l. 35 » prévues et hors des lignes que les lots font réécrire. Ce sont, notamment :
     - api-et-webhooks.md l. 21 (42 fois ; le fichier a 16 lignes) ;
     - abonnements-formules.md l. 58, 60, 61 et 62 (31 fois ; 57 lignes) ;
     - abonnements.md l. 40, 56 et 66 (10 fois) ;
     - comptabilite.md l. 80, 91, 92, 96 et 103 (12 fois) ;
     - caisse-et-clotures.md l. 143 et 147 ;
     - achats-et-stock.md l. 118 ;
     - charges-et-tva.md l. 109 ;
     - societe-et-etablissements.md l. 134 ;
     - developpement.md l. 115.
   - Pages : WBa-C1 à C3, C5, C9, C10, C12, C14 à C21 ; WBb-C12 ; WBc-C1, C8 à C17 ; WBd-C13, C14 ; WBe-C3 à C5, C10 à C15, C17 à C19 ; WBg-C1 à C7, C15 ; WBh-C4 ; WBi-C7, C9 à C11 ; WBj-C3, C5, C6, C9 (liste dans `verif-vague-b-1/outils/mortes.py`, à relancer).
   - `consignes-vague-b.md` l. 130 et l. 204 admettent en exception la correction des « citations mortes de la bande ». Mais l. 206 n'en donne la cible que pour developpement.md l. 35, et sa dernière phrase dit : « Les autres citations des bandes restent telles quelles ».
   - Or la porte, section C, refuse toute citation morte de la bande d'une page corrigée : mon faux dessin de WBa-C5 est refusé pour « api-et-webhooks.md l. 21 » et « abonnements-formules.md l. 58 ».
   - Suivre la consigne laisse donc la section C au-dessus de 0 sur ces 58 pages, et la corriger oblige le dessinateur à choisir lui-même la ligne citée.
   - Correction : donner dans chaque entrée la ligne juste au commit 348f0bf0 de chacune de ces 101 citations, comme pour developpement.md, et corriger l. 206.

6. **Écrans de la fin de « Stockage » non prévus.**
   - place-des-documents.md l. 23 et abonnements-formules.md l. 56 demandent :
     - la confirmation du retrait de « Stockage » quand la place atteint 80 % : « Vos documents déposés occupent [900 Mo] sur le [1 Go] compris. Sans « Stockage »… » ;
     - la même confirmation à la place comprise ou au-delà : « … pour [1 Go] compris. Sans « Stockage », rien ne s'efface, mais vos nouveaux dépôts seront refusés à partir du JJ/MM/AAAA… » ;
     - l'alerte « « Stockage » a pris fin : vos documents déposés occupent [1,4 Go] pour [1 Go] compris ; vos nouveaux dépôts sont refusés. Rien ne s'efface. ».
   - W30 lot 1 a changé ce texte (« vos nouveaux dépôts seront refusés », dépôts du cabinet jamais refusés).
   - C06 (`N24.10-…-sous-la-complete`) est la confirmation générale du retrait d'une fonction, montrée sur « Devis en ligne » seulement. Aucun écran, aucune entrée ni aucune question ne porte ces textes, et « Stockage » n'est sur aucune page.
   - Correction : ajouter un écran nouveau (confirmation du retrait de « Stockage » pour Mobile Express à 1,4 Go) et l'alerte de fin, avec leurs textes dans la porte.

## Défauts non bloquants

1. **Formulation du plafond.** « (les huit fonctions font 82,00 €) » : c'est le forfait et les huit fonctions qui font 82,00 € ; les fonctions seules font 69,00 €.
2. **Données de place non décidées.** « 1,4 Go utilisés · sans limite avec « Stockage » » est repris pour l'Hôtel des Tilleuls et l'Atelier Morel, que Q40 ne nomme pas. Donnée fictive non décidée, à écrire dans questions.md.
3. **Confirmation du retrait de « Votre comptable ».** Elle porte « Le lien avec [cabinet] prendra fin le JJ/MM/AAAA. » (abonnements-formules.md l. 45) et n'est montrée nulle part.
   - Ce défaut n'est pas bloquant, au contraire du défaut 6 : la confirmation générale C06 la couvre, W30 lot 1 n'a pas changé ce texte, et le côté du cabinet va en C.
   - À écrire dans questions.md (variante de C06, ou vague C).
4. **Consigne générale mal placée.** La consigne « Montants des factures de PILIQI recalculés (cas … de la société montrée) », sans cas, est posée sur des pages sans montant de PILIQI : WBe-C1, C2 et C7, listes et fenêtres des établissements de Maison Ferrand, et l'index WBe-C20. Seul « votre formule » y change.
5. **MF-NOV.** Le cas porte HT et TVA à 0 et seulement le TTC (211,70 €). N25.16 ne montre que le TTC, mais un « 0,00 € » faux reste admis par la porte. Mieux vaut des valeurs nulles ou le calcul complet.
6. **Section B de la porte.** Elle ne refuse pas, dans les consignes, un ancien nom de formule, « Paiement par lien » à 20 €, ni un texte de commission demandé là où l. 28 ne le permet pas.
   - Les deux premiers seraient refusés en C après le dessin.
   - Le troisième ne l'est nulle part : aucun contrôle de la page ni du compte qui montre la commission.
7. **Cas non recalculés et textes manquants.**
   - La porte ne recalcule pas les cas depuis les règles, ce qui a laissé passer le défaut bloquant 1. Il faudrait un contrôle indépendant, au moins du plafond par jour (l. 54).
   - TEXTES_REGLE n'a pas les textes des refus faute de place (place l. 18), de l'alerte née d'un dépôt du comptable (l. 21) ni de la l. 23.
8. **Identifiants réutilisés.** C23 et C24 des lots sont réutilisés avec un autre sens que dans `ecrans-nouveaux.tsv` (« Stock »). Q43 le dit ; un renvoi dans `ecrans-nouveaux.tsv` éviterait la confusion.
