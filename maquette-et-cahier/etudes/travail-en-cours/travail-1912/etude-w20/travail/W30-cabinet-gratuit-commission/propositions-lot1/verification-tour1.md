# W30 · lot 1 · vérification indépendante du tour 1

Rôle : vérifier les 28 corrections du tour 1, refaire les contrôles mécaniques par un script à moi, chercher les défauts nouveaux. Rien n'est corrigé ici. Dépôt lu : commit 84734c3d (arbre propre). Proposition lue : `proposition.json` (137 entrées), `proposition.md`, `questions-lot1.md`, `reponses-tour1.md`.

Les numéros de ligne cités sont ceux des fichiers **après** application des entrées. Dans `commission-paiement-en-ligne.md` (« commission l. n ») : 20 Commission, 21 Naissance, 22 Montant et retenue, 23 Facture du mois, 24 Arrondi et trop retenu, 25 TVA et territoire, 26 Remboursement, 27 Prix, 28 Annonce, 29 Tables de la commission, 30 Tables du trop retenu, 31 Base des tables, 32 Lecture de l'éditeur, 33 Rapprochement, 34 Lectures hors portée, 35 Comptes de la société, 36 Cabinet, 37 Tests, 38 Écrans.

**Verdict : aucun défaut bloquant.** Les six défauts bloquants du tour 1 sont corrigés. Il reste neuf défauts non bloquants (N1 à N9), dont huit viennent des corrections elles-mêmes.

## 1. Contrôles mécaniques (script à moi)

Scripts : `/tmp/claude-0/s/776445562285/scratchpad/verif-w30-t1/verif.py` et `/tmp/claude-0/s/776445562285/scratchpad/verif-w30-t1/scan.py`. Le premier applique les entrées à `git show HEAD:<fichier>` et écrit l'état final dans `/tmp/claude-0/s/776445562285/scratchpad/verif-w30-t1/full/`.

| Contrôle | Résultat |
|---|---|
| « avant » égal, mot pour mot, à la ligne du dépôt à son numéro (135 entrées numérotées) | 0 écart |
| Doublon (fichier, ligne), « fin » ou « nouveau » avec un « avant » non vide, fichier nouveau qui existe déjà | 0 |
| Ligne vidée ou ligne vide remplie, saut de ligne hors du tableau de CLAUDE.md, retrait ou puce changés, « apres » égal à « avant », raison vide | 0 |
| Taille finale, len() du texte UTF-8 (30 fichiers touchés) | tous sous 40 000 ; les plus proches : lois-a-relire.md 39 657, vitesse 39 516, cabinets.md 39 452 ; commission 34 439 ; chiffres identiques au tableau de `proposition.md` |
| « neuf fonctions », « Paiement par lien » à 20 € ou comme fonction de la carte, « trois mois offerts », dans tout l'arbre final (CLAUDE.md et .claude) | 0 |
| Adresse e-mail, identifiant de modèle d'IA (entrées, raisons, questions, `proposition.md`, réponses) | 0 |
| Texte ajouté : date jour/mois, « décision de l'éditeur du … », code de l'étude (P, Q, K, PO, C, N, B, E, G…), « par transaction », mots de l'éditeur (5 mots de suite tirés de ses phrases « mot pour mot ») | 0 (un seul « devient », commission l. 24, qui n'est pas un historique) |
| QW30-n cité dans un « apres » ou une raison : défini dans `questions-lot1.md`, avec une option a) recommandée, et présent dans la liste « questions » de l'entrée | 4 questions, 0 écart |
| Marque perdue (« décision de » dans « avant », plus rien dans « apres ») | 0 |
| Chaque puce du fichier nouveau `commission-paiement-en-ligne.md` porte sa marque | oui |
| Clé `paths` des deux fichiers nouveaux ; ligne de chacun dans le tableau de CLAUDE.md ; `lois-a-relire-suite.md` dans la phrase « au début de chaque lot » (CLAUDE.md l. 22) | oui ; aucun autre fichier ne nomme `lois-a-relire.md` (`git grep`) |
| `lois-a-relire.md` : aucune entrée « fin », une seule ligne remplacée sur place (l. 203), aucun identifiant perdu | oui |
| Chaque « apres » de `proposition.json` présent dans `proposition.md` | 137/137 |
| `python3 -I outils/controle.py proposition.json` (outil de l'auteur, relancé) | « AUCUNE ERREUR » |

## 2. Les 28 défauts du tour 1

| # | Gravité | Correction vérifiée (ligne finale lue) | Verdict |
|---|---|---|---|
| 1 | bloquant | commission l. 28 : la phrase finale vise seulement un texte montré à une société ou au public, ou le sommaire CLAUDE.md, qui dit PILIQI gratuit pour un cabinet. Elle ne vise plus « Devis gratuit » ni l'« acquisition gratuite ». Toutes les occurrences de « gratuit » sur PILIQI disent la commission : CLAUDE.md l. 48, 68 et 92, abonnements.md l. 15 et 38, abonnements-formules.md l. 27, 31 et 53, cabinets.md l. 97, feuille de route l. 27, W30-8. C. conso., L. 121-4, 19°, et L. 121-5 sont relus dans LEGI par l'étude de déontologie (D14) et repris en W30-6. | corrigé |
| 2 | bloquant | QW30-2 est posée, son option a recommandée et appliquée. Elle est cohérente avec les mots de l'éditeur (« le client peux pas mettre trop de document si la limite atteint »). Lignes vérifiées : pd13 (comptent), pd14 (retirée de « ne comptent jamais »), pd25 (hors de la place du cabinet), pd26 (test inversé), ic58 (taille écrite dans la place de la société, dans son contexte, avant toute ligne du cabinet), vt97 (somme de la nuit par la ligne d'envoi) et ce41 (ligne d'envoi gardée). Aucune ligne ne contredit cela : pd15, pd17 à pd20 et pd24 ont été relues ; le message de refus de l'espace de la société existe (pd18). Restent des manques, sans contradiction : N6, N7 et N8. | corrigé |
| 3 | non bloquant | commission l. 20 : marques séparées, mot pour mot. | corrigé |
| 4 | non bloquant | integrations l. 47 : la phrase finit par « (décision de l'éditeur) ». | corrigé |
| 5 | non bloquant | activites-et-limites l. 42, paiements-et-avoirs l. 38, abonnements-formules l. 20 : « sauf forfait propre ; voir « Commission du paiement en ligne » ». CLAUDE.md, ligne nouvelle du tableau : « sauf forfait propre ». | corrigé |
| 6 | non bloquant | Raisons de ab23, ab33 et ab63 appuyées sur C13 et sur la gratuité ; la part de K5 reste au lot 2. | corrigé |
| 7 | non bloquant | Raisons de vt97, af56 et ab98 : « précision de la décision de l'éditeur » au lieu de K8. | corrigé |
| 8 | non bloquant | commission l. 28 : « paiement en ligne » ou « paiement réussi par un lien », jamais « transaction ». | corrigé |
| 9 | non bloquant | pd22 : la phrase du trop retenu est retirée ; commission l. 24 la porte seule. | corrigé |
| 10 | non bloquant | af27 et af53 : « hors ce qui ne compte jamais ». | corrigé |
| 11 | bloquant | Voir commission l. 21, 29, 33 et 34, et vt88. La commission naît sans appel à Stripe, avec le `payment_intent` et le compte connecté. Elle est unique sur (societe_id, payment_intent) et sur (etablissement_id, paiement_en_ligne_id). `application_fee.created` et le rapprochement la retrouvent par `fee_`, sinon par la `charge` lue sur le compte connecté, puis par son `payment_intent`, et ne créent jamais de doublon. Sans passage, rien ne naît et l'écart va à « À traiter ». Les tests demandés sont ajoutés (l. 37). Documentation de Stripe relue (§ 4) : l'objet `application_fee` porte `account` et `charge`, sans `payment_intent` ; le filtre `payment_intent` de la liste des sessions existe. Restent N3 et N4. | corrigé |
| 12 | bloquant | Voir commission l. 22, 23 et 37. La ligne se facture au prix HT figé au passage et au taux du jour du paiement. Une hausse du taux donne une remise HT au niveau de la facture, de sorte que le TTC ne dépasse jamais le total retenu. Le test est corrigé et le point soumis (QW30-3). Calcul refait : 20,00 € HT passant de 20 % à 21 %, avec 24,00 € retenus. Avec une remise de 0,17 €, la base est de 19,83 €, la TVA de 4,1643 €, arrondie à 4,16 €, et le TTC de 23,99 €. Avec 0,16 €, la base est de 19,84 €, la TVA de 4,17 € et le TTC de 24,01 €. La remise de 0,17 € est donc bien la plus petite. Reste N2 (facture à plusieurs taux). | corrigé |
| 13 | bloquant | commission l. 24 et 37, demandes-repetees l. 31 : relecture `GET /v1/application_fees/{id}` avant chaque tentative, une clé par (facture, commission, rang), une tentative à la fois sous verrou, « Trop retenu à rendre », jamais « rendu ». Les tests demandés sont ajoutés. Documentation de Stripe relue (§ 4) : la première réponse est rejouée, même une 500, et la clé est retirée au bout d'au moins 24 h. Reste N5 (cas en marge). | corrigé |
| 14 | bloquant | Voir commission l. 30 et 31, tables-de-la-base l. 226 et conservation l. 48. Les deux tables `trop_retenus_commissions` et `trop_retenus_mouvements` ont leurs clés composées, contraintes, unicités, index de la file, RLS, droits, déclencheurs, `app:verifier-isolation` et tests de concurrence. Reste N1 (`commissions_mois` et le virement). | corrigé |
| 15 | non bloquant | commission l. 29 : unicités (societe_id, id) de `commissions_mois` et (etablissement_id, uuid) ; index (societe_id, etablissement_id) et (societe_id, facture_editeur_id) ; l'unicité (etablissement_id, paiement_en_ligne_id) indexe sa clé (tables l. 100). | corrigé |
| 16 | non bloquant | Index (mois, date, id) et (societe_id, mois, date, id) : commission l. 29 et 32, vt89 et vt96. | corrigé |
| 17 | non bloquant | commission l. 29, 31 et 32 : déclencheurs nommés, écriture unique de `ch_`, `fee_` et `facture_editeur_id`, état qui ne fait qu'avancer, contrôle « facturée ⇒ facture non nulle ». La fonction appartient au rôle des migrations, a son `search_path` fixé et ses politiques `FOR SELECT`, et refuse un compte limité à l'approbation. | corrigé |
| 18 | non bloquant | W30-4 : CGI, art. 261 C, 1°, d, et l'article du CIBS qui le reprend ; C-607/14 (Bookit) ; C-5/17 (DPAS). | corrigé |
| 19 | non bloquant | W30-8 : mention retirée ; ordonnance, art. 22 et 24 ; décret, art. 145, 146 et 155 à 157 ; question écrite à l'Ordre conseillée. Les articles sont relus dans LEGI par l'étude de déontologie (D1, D2, D4, D5, D7). | corrigé |
| 20 | non bloquant | W30-3 : paquet v3.3, annexe 7 « Règles de gestion » V2.0 ; de même dans QW30-1. | corrigé |
| 21 | non bloquant | integrations l. 42 et abonnements l. 93 : adresse de la plateforme à part, abonnée sans les comptes connectés, avec son propre secret. Documentation de Connect relue (§ 4). | corrigé |
| 22 | non bloquant | commission l. 25 et abonnements l. 52 : un statut « Encaissée » par jour de retenue, avec le montant par taux ; la somme de ces statuts fait le TTC. Cohérent avec facture-electronique l. 54 (statut 212). | corrigé |
| 23 | non bloquant | commission l. 21, 23 et 25 : calendrier de Paris (outillage l. 47 : « l'éditeur et les tâches techniques suivent l'heure de Paris »), marqué « décision de Claude » ; à relire au lot (W30-2, W30-4) ; un test le couvre. | corrigé |
| 24 | non bloquant | W30-4 : ligne d'un établissement de Guyane, de Mayotte ou d'une collectivité de l'art. 74 ; facture électronique ou e-reporting ; à relire au lot. | corrigé |
| 25 | non bloquant | commission l. 21 et 34, abonnements l. 93, emails l. 46 : l'identifiant du compte connecté est gardé ; recherche par une fonction nommée ; « la dernière connexion » retirée. | corrigé |
| 26 | non bloquant | commission l. 27 et 28 : un prix de 0 € qui prend fin est une hausse, annoncée trois mois avant ; l'annonce tient lieu d'acceptation ; la case vaut pour tout compte connecté ensuite. | corrigé |
| 27 | non bloquant | Soumis à l'éditeur (QW30-4), voie que le défaut laissait ouverte. Le refus d'inventer un seuil est fondé : sa décision exclut tout refus, et une alerte serait une lecture nouvelle de l'activité d'une société (administration l. 46). pd16 rappelle les limites de chaque envoi (10 Mo, dix fichiers ; emails l. 99 et 101). | refus fondé |
| 28 | non bloquant | ic33 : le dépôt de l'expert-comptable déclaré s'ajoute de même, dans le contexte de la société, par la même fonction. | corrigé |

### Les trois écarts annoncés dans `reponses-tour1.md`

- **Remise calculée sur la base (défaut 12).** Fondé. BR-CO-17 calcule la TVA d'un taux sur la base de ce taux, et une remise du document (BG-20, avec sa catégorie et son taux) baisse cette base. Une remise retirée après la TVA laisserait une TVA qui ne répond plus à BR-CO-17. Le calcul est juste (tableau, ligne 12).
- **Recherche d'abord par `fee_` (défaut 11).** Fondé. `fee_` est unique chez Stripe ; l'unicité (societe_id, `fee_`) et l'index partiel (compte, `fee_`) le permettent.
- **Pas de seuil nouveau (défaut 27).** Fondé (tableau, ligne 27).

## 3. Défauts nouveaux ou restants (tous non bloquants)

**N1 · `commissions_mois` et le virement (commission l. 24, 29 et 30).**
- Le défaut :
  - un virement noté écrit `commissions_mois` (l. 24), mais un virement n'a pas de commission (l. 30, « sans commission ») ;
  - or `commissions_mois` se recompte chaque nuit « contre ses commissions » (l. 29) ;
  - la somme rendue par virement n'est dans aucune commission : chaque nuit, la vérification la retire de `commissions_mois` et écrit un faux écart aux journaux ;
  - le mois que le virement touche n'est pas dit ;
  - l'onglet de l'éditeur montre la somme rendue d'un mois sans qu'aucune commission ne la porte.
- Correction : écrire l'une de ces deux règles :
  - soit la somme rendue de `commissions_mois` se recompte avec les virements notés des factures de ce mois (celui de la facture) ;
  - soit le virement n'écrit pas `commissions_mois`, et la somme rendue de `commissions_mois` ne compte que les remboursements faits chez Stripe.

  Ajouter le test « virement noté, puis vérification de la nuit sans écart ».

**N2 · Remise d'une hausse sur une facture à plusieurs taux (commission l. 22 et 23).**
- Le défaut :
  - la remise se décide en comparant le TTC de toute la facture au total retenu de toute la facture ;
  - le trop retenu d'un taux compense donc le manque d'un autre. Exemple : 100 lignes à 8,5 % laissent 0,30 € de trop retenu, et 100 lignes passées de 20 % à 21 % manquent de 0,20 € ;
  - il n'y a alors aucune remise, et seulement 0,10 € est rendu ;
  - la société paie ainsi la hausse sur ce qu'on lui devait. Cela s'accorde mal avec « un taux plus haut ne se réclame jamais à la société » et avec « sur ce taux ».
- Correction : comparer taux par taux (TTC d'un taux face au total retenu de ses lignes), ou dire la compensation en clair et l'ajouter à l'exemple de QW30-3. Ajouter le test d'une facture à deux taux.

**N3 · Écart du rapprochement sans passage, ou compte qui ne se lit plus (commission l. 33 et 34).**
- Le défaut :
  - l'entrée de « À traiter » doit dire la société (uuid, SIREN) et un numéro de facture ou une référence PILIQI ;
  - pour une commission sans passage, ni la fonction de « Naissance » ni celle du rapprochement ne rendent de société ni de référence : l'entrée ne peut pas se remplir telle qu'elle est écrite ;
  - rien n'est dit quand la `charge` ne peut plus se lire sur le compte connecté (compte déconnecté entre le paiement et la nuit).
- Correction : dire le contenu de cette entrée (date, somme, société trouvée par la seule fonction qui cherche un compte connecté sur l'unicité de son identifiant, sinon « compte inconnu »). Dire qu'une commission dont le paiement ne se lit plus va à « À traiter » de même, sans rien créer. Ajouter les deux tests.

**N4 · « Prochain essai de la notification » (commission l. 21).**
- Le défaut :
  - la réponse 2xx part dès que la notification est rangée (integrations l. 42), et Stripe ne la renvoie plus ;
  - « au prochain essai de la notification » n'a donc pas de sens défini ;
  - rien ne sépare une commission « pas encore née », à reprendre, d'une « référence inconnue », à ignorer.
- Correction : dire que la tâche de fond reprend la notification après un délai (nombre d'essais et délai nommés), puis la laisse au rapprochement de la nuit ; ou retirer « au prochain essai » et ne garder que le rapprochement. Dire quand une référence est « inconnue ».

**N5 · Remboursement fait hors de PILIQI avant l'émission de la facture (commission l. 24).**
- Le défaut :
  - un tel remboursement « ne devient jamais un mouvement » et va à « À traiter » ;
  - mais la relecture qui précède chaque tentative « note une seule fois chaque remboursement déjà fait (`fr_`) » ; elle verra ce `fr_` après l'émission ;
  - s'il est noté, la règle se contredit ; s'il ne l'est pas et que le reste se lit sur l'en-tête, la tâche rend tout le trop retenu en plus de ce remboursement.
- Correction : un `fr_` déjà mis à « À traiter » n'est jamais noté. Chaque tentative rembourse au plus le plus petit de deux montants : le reste de l'en-tête, et ce que Stripe peut encore rendre sur les commissions de la facture (montant moins `amount_refunded`). Tout `fr_` inconnu trouvé à la relecture suspend les tentatives jusqu'à la décision de l'éditeur. Ajouter le test.

**N6 · Vie de la ligne d'envoi gardée (conservation l. 41, pd17, ic58, pd26).**
- Le défaut :
  - rien ne dit qui efface cette ligne de la société, ni quand (les échanges se gardent dix ans à compter de leur écriture, echanges l. 27), ni qu'elle rend sa place ;
  - pd17, liste fermée des baisses de la place, ne la nomme pas ;
  - conservation l. 41 : l'exception insérée sépare « la ligne d'un envoi … après 30 jours » de « avec le fichier accepté qui n'a rejoint aucune pièce … sa place rendue ». La phrase peut se lire comme si ce fichier orphelin se gardait aussi ;
  - pd26 n'a ni le test de cette ligne gardée au-delà de 30 jours, ni celui des limites d'envoi du comptable (pd16).
- Correction :
  - dire qu'elle s'efface dix ans après son écriture, par la fonction unique des effacements, dans le contexte de la société, sa place rendue, sans rien lire chez le cabinet ;
  - ajouter ce cas à pd17 ;
  - mettre l'exception en fin de phrase dans conservation l. 41 ;
  - ajouter les deux tests à pd26.

**N7 · Échange « Paie » (pd13 et pd14).**
- Le défaut :
  - pd13 compte toute pièce jointe qu'un compte de la société met dans un échange du dossier de son cabinet ;
  - pd14 dit que la « paie » ne compte jamais ;
  - le propriétaire écrit dans un échange « Paie » (ic57 et ic58). La règle qui l'emporte n'est pas dite. Avant le tour 1, ces pièces jointes ne comptaient jamais : l'ambiguïté vient de la correction.
- Correction : dire si la pièce jointe d'un échange « Paie » compte (pd13) ou non (pd14), et ajouter son test.

**N8 · QW30-2 ne dit pas la suite à la fin du lien (`questions-lot1.md`).**
- Le défaut :
  - avec l'option a, les pièces jointes de la société restent chez le cabinet ;
  - la copie de la fin du lien ne reprend que les pièces que le cabinet lui avait jointes (echanges l. 29) ;
  - la société paie donc, pendant dix ans, la place de fichiers qu'elle ne lit plus ;
  - la question présente « rien ne change à la fin du lien » comme un avantage, sans dire cette conséquence.
- Correction : dire cette conséquence dans QW30-2, pour que l'éditeur décide en la connaissant (la copie de la fin du lien relève du lot 2).

**N9 · Marques d'une décision de l'éditeur sous une marque de Claude.**
- Le défaut :
  - abonnements l. 82 : la commission ajoutée au changement de prix (douze mois gardés, annonce trois mois avant) est une décision de l'éditeur, mais elle est couverte par la seule marque « (décision de Claude, option recommandée) » de la ligne ;
  - commission l. 27 dit la même chose, marquée « décision de l'éditeur » ;
  - de même, pd21 : les alertes de la place du client comptent les dépôts de son comptable (décision de l'éditeur), sous la marque de Claude de la ligne.
- Correction : séparer les marques dans ces deux lignes.

## 4. Stripe relu sur sa documentation officielle (requêtes génériques, sans nom du projet)

- `GET /v1/checkout/sessions` accepte `payment_intent` (« Only return the Checkout Session for the PaymentIntent specified »). La recherche du passage du rapprochement est donc possible.
- L'objet `application_fee` porte `account` (« ID of the Stripe account this fee was taken from ») et `charge`, sans `payment_intent`. Ses remboursements sont des `fee_refund` (`fr_`), avec `amount_refunded` et `refunds`. Le chemin `fee_` → `charge` lue sur le compte connecté → `payment_intent` est donc juste.
- Idempotence (API v1) : la première réponse est rejouée, même une 500 ; les clés sont retirées au bout d'au moins 24 h, et une clé reprise ensuite donne une demande neuve. QW30-1 et commission l. 24 le disent bien.
- Portée des notifications de Connect : les ressources du compte de la plateforme ont la portée « Your account ». Les paiements directs, leurs remboursements et leurs contestations ont la portée « Connected accounts », avec l'attribut `account`. Cela s'accorde avec integrations l. 42 et abonnements l. 93. La page ne nomme pas `application_fee.*` : leur portée « Your account » est déduite de l'objet, qui vit sur la plateforme ; le reste se relit au lot (W30-1).
