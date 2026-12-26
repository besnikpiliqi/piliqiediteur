# W30 · cabinet gratuit, commission de 0,20 € HT par paiement Stripe, paiement par lien au forfait : relevé des règles touchées

Lu au commit `3ca2e9b3` (23/12/2026), dépôt sans changement local dans `.claude/` ni `CLAUDE.md`. Périmètre : `CLAUDE.md`, `.claude/rules/*.md` (hors `laravel-boost/`) et `.claude/feuille-de-route.md`. Les numéros de ligne peuvent bouger si W29 écrit avant : se fier à l'extrait cité, que `outils/releve_regles_w30.py` a vérifié mot pour mot dans sa ligne. Relevé seulement : rien n'est modifié, Claude décidera.

## Décision et sens retenu

Texte de l'éditeur, mot pour mot :

> ecoute pour le comptable je pense laisser tout gratuite pour toujours mais au moins il doit inviter un client et ce client est abonnée, donc il peux avoir d'autres client qui sont hors piliqi et les geres dans piliqi, c'est le client (la societe) qui paye deja 15€ht. Mais peut je doit appliquer une commission de 0.20€ht ( et tous ces comission doit etre afficher dans l'escpace editeur) par transaction avec stripe à part les comission de stripe pour le comptable pour les clients qui sont dehors piliqi. Et je pense enlever les paiments par stripe de la formule dans la carte qui est 20€ht, de mettre dans le forfait inclus mais de mettre une note dans la bulle à cote pour dire que chaque transaction coute 0.20€ht, donc au niveau de paiment pas stripe c 'est 0.20€ht pour tout le monde.

Sens retenu pour ce relevé (les prix sont ceux de l'éditeur, non discutés) :

1. **Cabinet gratuit (G)** : un cabinet d'expertise comptable a PILIQI gratuit pour toujours, à condition d'avoir invité au moins un client, société abonnée qui paie « Votre comptable » (15 € HT) ; il gère aussi dans PILIQI ses clients qui n'y sont pas (dossiers non liés, déjà prévus).
2. **Commission (C)** : 0,20 € HT par paiement réussi par Stripe, en plus des frais de Stripe, pour toute société, cabinet compris ; chaque commission se lit dans l'espace de l'éditeur, qui n'en garde que la société, la date, le montant et l'identifiant du paiement, jamais le client ni la facture.
3. **Forfait (F)** : « Paiement par lien » (20 € HT) sort de la carte et entre au forfait ; une bulle à côté dit que chaque paiement coûte 0,20 € HT.

Fait à savoir sans discuter les prix : la carte compte huit fonctions (TVA en temps réel 8, Charges 8, Chiffres clés 5, Trésorerie 5, Stockage 5, Devis en ligne 8, Comptabilité 15, Votre comptable 15 = 69 €) ; avec le forfait (13 €), 82 € HT ; s'il en manque une seule, 77 € au plus. Le plafond de 79 € ne joue plus que pour une société qui prend tout, pour 3 € au plus ; 805,80 € à l'année ne change pas. Le prix de « Stockage » (5 €) est encore une proposition de Claude.

## Comptes

| Groupe | Lignes |
|---|---|
| A. Lignes directes | 45 |
| B. Lignes indirectes dont le texte change (listes, renvois, prix datés, lectures, tables) | 42 |
| C. Ricochets | 63 |
| **Touchées (A + B + C)** | **150** |
| D. Vérifiées, laissées (balayage, lignes voisines, trois fichiers lus en entier) | 224 |

Lignes touchées aussi par W29 : 1. Lignes que W29 a vérifiées et laissées et que W30 touche : 3.

Par fichier (lignes touchées) :

| Fichier | A | B | C | Total | Taille (`wc -m`) |
|---|---|---|---|---|---|
| `CLAUDE.md` | 1 | 3 | 4 | 8 | 22 308 |
| `.claude/feuille-de-route.md` | 2 | 1 | 0 | 3 | 23 329 |
| `.claude/rules/abonnements-formules.md` | 8 | 4 | 5 | 17 | 34 475 |
| `.claude/rules/abonnements.md` | 10 | 9 | 17 | 36 | 33 176 |
| `.claude/rules/activites-et-limites.md` | 1 | 0 | 0 | 1 | 12 088 |
| `.claude/rules/administration-de-l-editeur.md` | 4 | 2 | 2 | 8 | 31 528 |
| `.claude/rules/cabinets.md` | 3 | 2 | 5 | 10 | 39 471 (marge 529) |
| `.claude/rules/charges-et-tva.md` | 1 | 1 | 1 | 3 | 27 360 |
| `.claude/rules/comptabilite-cloture-banque-et-tresorerie.md` | 0 | 1 | 0 | 1 | 24 172 |
| `.claude/rules/conservation-et-effacements.md` | 0 | 2 | 0 | 2 | 13 181 |
| `.claude/rules/demonstration.md` | 1 | 0 | 0 | 1 | 5 697 |
| `.claude/rules/donnees-personnelles.md` | 1 | 1 | 0 | 2 | 18 678 |
| `.claude/rules/ecrans.md` | 0 | 0 | 3 | 3 | 35 427 |
| `.claude/rules/emails-audit-fichiers.md` | 0 | 1 | 2 | 3 | 33 557 |
| `.claude/rules/facture-electronique.md` | 0 | 0 | 1 | 1 | 35 759 |
| `.claude/rules/integrations-et-paiement-en-ligne.md` | 7 | 2 | 10 | 19 | 34 792 |
| `.claude/rules/isolation-cabinets.md` | 0 | 1 | 0 | 1 | 28 977 |
| `.claude/rules/isolation-et-lectures.md` | 0 | 3 | 2 | 5 | 27 061 |
| `.claude/rules/lois-a-relire.md` | 1 | 3 | 1 | 5 | 38 108 (marge 1892) |
| `.claude/rules/nouveau-piliqi.md` | 0 | 1 | 1 | 2 | 15 848 |
| `.claude/rules/outillage.md` | 0 | 1 | 0 | 1 | 18 689 |
| `.claude/rules/paiements-et-avoirs.md` | 2 | 1 | 2 | 5 | 23 261 |
| `.claude/rules/place-des-documents.md` | 1 | 0 | 1 | 2 | 19 471 |
| `.claude/rules/societe-et-etablissements.md` | 1 | 0 | 1 | 2 | 34 290 |
| `.claude/rules/tableau-de-bord.md` | 0 | 0 | 2 | 2 | 26 697 |
| `.claude/rules/tables-de-la-base.md` | 0 | 2 | 1 | 3 | 37 448 (marge 2552) |
| `.claude/rules/vitesse-et-tables-de-totaux.md` | 1 | 1 | 2 | 4 | 37 810 (marge 2190) |

Un fichier de règles reste sous 40 000 caractères : la marge est dite pour ceux qui dépassent 36 000. `cabinets.md` ne peut presque rien recevoir : la gratuité du cabinet s'écrira plutôt dans `abonnements-formules.md`, avec un renvoi court.

## A. Lignes directes : le texte dit le contraire de la décision ou nomme ce qui change

#### La carte : « Paiement par lien » entre au forfait, huit fonctions, plafond

### A1 · `.claude/rules/abonnements-formules.md:19`

> « Votre comptable », 15 € ; « Paiement par lien », 20 € ;

> le forfait et les fonctions ne coûtent jamais plus de 79 € HT par mois

- Pourquoi : « Paiement par lien » sort de la carte et entre au forfait : il reste huit fonctions. Le plafond reste à 79 € (prix de l'éditeur), mais les huit fonctions et le forfait font 13 + 8 + 8 + 5 + 5 + 5 + 8 + 15 + 15 = 82 € ; s'il en manque une seule, 77 € au plus : le plafond ne joue plus que pour une société qui prend tout, pour 3 € au plus.
- À changer : Retirer « Paiement par lien », 20 € de la liste ; garder le plafond de 79 € tel que l'éditeur l'a fixé ; aucun autre prix ne change.
- W29 : non.

### A2 · `.claude/rules/abonnements-formules.md:20`

> - Dans le forfait : tout ce que la page des abonnements range « dans votre forfait » :

- Pourquoi : Le paiement d'une facture par un lien Stripe entre « dans votre forfait », avec une bulle à côté qui dit que chaque paiement coûte 0,20 € HT, en plus des frais de Stripe.
- À changer : Ajouter à la liste du forfait le paiement d'une facture par un lien Stripe et le contenu de sa bulle (0,20 € HT par paiement, en plus des frais de Stripe, payés par la société et jamais ajoutés au montant du client).
- W29 : W29 l'a vérifiée et laissée ; W30 la touche.

### A3 · `.claude/rules/abonnements-formules.md:26`

> « Paiement par lien » ajoute le paiement d'une facture par un lien avec Stripe, par carte, Apple Pay et Google Pay compris, sur le compte Stripe de la société

- Pourquoi : La phrase décrit une fonction qui n'existe plus.
- À changer : Déplacer ce que fait le paiement par lien vers « Dans le forfait » (l. 20) ; garder la phrase sur l'API, qui reste hors du forfait.
- W29 : non.

### A4 · `.claude/rules/abonnements-formules.md:44`

> sans « Paiement par lien », un lien de paiement déjà envoyé reste payable ;

- Pourquoi : On ne peut plus retirer le paiement par lien : ce cas n'existe plus.
- À changer : Retirer cette proposition de « Retirer une fonction n'efface rien ».
- W29 : non.

### A5 · `.claude/rules/abonnements-formules.md:54`

> le forfait, « Charges », « Comptabilité », « Votre comptable » et « Paiement par lien » (71 €) tout le mois, puis « TVA en temps réel » et « Trésorerie » ajoutées le 16 : lignes 71,00 + 4,00 + 2,50 = 77,50 €, plafond − 2,50 €, total 75,00 € HT.

- Pourquoi : Sans « Paiement par lien », la même société fait 51 € + 4,00 + 2,50 = 57,50 € : aucune ligne du plafond. Le calcul du plafond reste juste ; seul l'exemple tombe.
- À changer : Refaire l'exemple avec la seule configuration où le plafond joue (les huit fonctions, 82 €, ramenées à 79 €, ou une fonction ajoutée en cours de mois à une société qui avait déjà les sept autres).
- W29 : non.

### A6 · `.claude/rules/abonnements-formules.md:55`

> `tarifs_fonctions`, table du site, tient le prix daté de chaque fonction ;

> un cabinet d'expertise comptable suit sa page dédiée.

- Pourquoi : La commission est un prix de l'éditeur : comme toute case de l'abonnement, elle vit datée dans une table, jamais dans le code. La ligne de « Paiement par lien » se ferme à sa date. Le cabinet ne suit plus une page à venir.
- À changer : Dire où vit le prix daté de la commission (`tarifs_abonnement` ou une table à part) ; fermer à sa date la ligne de « Paiement par lien » de `tarifs_fonctions` et chaque période en cours de `fonctions_societe`, sans rien supprimer ni facturer de retrait ; remplacer « suit sa page dédiée » par la gratuité du cabinet.
- W29 : non.

### A7 · `.claude/rules/activites-et-limites.md:42`

> paiement d'une facture par un lien avec Stripe avec la fonction « Paiement par lien »

- Pourquoi : Le paiement par lien n'est plus une fonction.
- À changer : Le ranger avec ce qu'a tout établissement, dans le forfait, avec la commission de 0,20 € HT par paiement (ou un renvoi).
- W29 : non.

### A8 · `.claude/rules/integrations-et-paiement-en-ligne.md:34`

> Sans « Paiement par lien », le mode ne se montre pas ; avec elle et sans compte connecté, il se montre grisé

- Pourquoi : Le mode « Paiement en ligne » ne dépend plus d'une fonction. W29 touche la même ligne (A13 : qui crée et retire le lien).
- À changer : Le mode se montre toujours ; grisé tant qu'aucun compte n'est connecté. Écrire les deux changements en une seule passe avec W29.
- W29 : la même ligne est au relevé W29 ; écrire les deux en une passe.

#### Paiement en ligne : la commission prise sur chaque paiement

### A9 · `.claude/rules/integrations-et-paiement-en-ligne.md:16`

> elle paie elle-même ses commissions à Stripe et reçoit son argent sur son compte Stripe, qu'elle gère dans l'administration de Stripe ; PILIQI ne touche jamais l'argent.

> Ce compte de plateforme, au nom de l'éditeur, ne reçoit aucun paiement d'un client d'une société, seulement les abonnements à PILIQI (voir « Abonnements »), et un paiement ne porte ni frais de plateforme ni transfert

- Pourquoi : PILIQI prend désormais 0,20 € HT sur chaque paiement par Stripe, en plus des frais de Stripe : si Stripe la retient (frais de plateforme), elle arrive au compte de plateforme de l'éditeur.
- À changer : Écrire la commission : qui la paie (la société), combien, sur quel paiement, comment elle est prise (retenue par Stripe ou facture de PILIQI : point ouvert 2) ; « ne touche jamais l'argent » et « ni frais de plateforme » à réécrire ; garder « aucun paiement d'un client d'une société » et « ni transfert ».
- W29 : non.

### A10 · `.claude/rules/integrations-et-paiement-en-ligne.md:18`

> l'argent va du client au compte Stripe qui sert à l'établissement de la facture, toujours au nom de la société, jamais à un compte de l'éditeur

- Pourquoi : L'analyse « hors des services de paiement » (CMF, L. 314-1, III, 7°, et L. 521-2 ; directive (UE) 2015/2366, art. 3, j) suppose qu'aucune part du paiement ne va à l'éditeur. Un frais de plateforme retenu sur le compte de la société change les faits.
- À changer : Refaire l'analyse avec la retenue (point ouvert 2) ; garder ce qui reste vrai (le client paie sur la page du prestataire, PILIQI n'initie aucun paiement et ne voit aucune donnée de carte).
- W29 : non.

### A11 · `.claude/rules/integrations-et-paiement-en-ligne.md:20`

> et, pour chaque versement à la banque, sa référence, sa date, son net et, par paiement, remboursement ou contestation qu'il porte, sa référence, son montant et les frais retenus

- Pourquoi : PILIQI reçoit aussi, pour chaque paiement, le montant de la commission retenue, son identifiant chez Stripe et son remboursement éventuel ; les « frais retenus » d'un versement mêlent ceux de Stripe et ceux de PILIQI.
- À changer : Ajouter ce que PILIQI reçoit de la commission ; distinguer les frais de Stripe et la commission de PILIQI.
- W29 : non.

### A12 · `.claude/rules/integrations-et-paiement-en-ligne.md:21`

> Les conditions générales de PILIQI disent ce que PILIQI, plateforme Connect, lit et fait sur le compte Stripe connecté pour la société (créer les sessions de paiement ; lire les paiements, les remboursements, les contestations, les versements et l'état du compte), et l'y autorisent

- Pourquoi : PILIQI fait une chose de plus sur le compte connecté : y faire prélever sa commission.
- À changer : Ajouter à la clause le prélèvement de la commission (montant, TVA, sort au remboursement) ; Claude l'écrit, l'éditeur la valide.
- W29 : non.

### A13 · `.claude/rules/integrations-et-paiement-en-ligne.md:24`

> elle y paie ses frais et répond de ses pertes, et PILIQI n'en contrôle rien.

> Chaque paiement est une session de paiement que PILIQI crée sur ce compte (en-tête `Stripe-Account`), sans `application_fee_amount`, `transfer_data` ni `on_behalf_of`.

- Pourquoi : Prendre la commission sur le paiement se fait par `application_fee_amount` sur la session (paiement direct gardé).
- À changer : Si la commission est retenue : la session porte `application_fee_amount` (en centimes entiers, montant TTC ou HT : point ouvert 2), jamais `transfer_data` ni `on_behalf_of` ; dire que le tableau de bord Stripe de la société montre ce frais.
- W29 : non.

### A14 · `.claude/rules/integrations-et-paiement-en-ligne.md:48`

> les frais vers la charge du prestataire saisie par la société, ou en attente en `4711`, motif « Frais du prestataire, facture attendue »

- Pourquoi : Le net versé porte aussi la commission de PILIQI, retenue par Stripe ; l'affectation doit la séparer des frais de Stripe.
- À changer : Ajouter la part de la commission : vers la facture des commissions de PILIQI importée en charge, ou en attente en `4711` avec son propre motif ; l'écran nomme Stripe et PILIQI à part.
- W29 : non.

### A15 · `.claude/rules/paiements-et-avoirs.md:34`

> l'argent va directement à la société, jamais à l'éditeur

- Pourquoi : Avec la retenue, une part de chaque paiement revient à l'éditeur.
- À changer : Dire que le paiement du client va entier à la société et que la commission de PILIQI se prend ensuite (retenue par Stripe ou facture), selon le point ouvert 2.
- W29 : non.

### A16 · `.claude/rules/paiements-et-avoirs.md:38`

> La société paie les frais de Stripe sur son compte Stripe, ou celui que le propriétaire a branché pour l'établissement ; PILIQI ne prend rien sur les paiements. Le paiement s'enregistre pour la somme entière payée par le client ; les frais que retient le prestataire sont une charge de la société, jamais déduits du paiement

- Pourquoi : « PILIQI ne prend rien sur les paiements » devient faux.
- À changer : Écrire la commission de 0,20 € HT par paiement réussi ; garder « le paiement s'enregistre pour la somme entière » ; la commission est une charge de la société, jamais déduite du paiement de la facture ni ajoutée au montant du client.
- W29 : non.

#### L'argent de la commission : facture, TVA, charge et écriture de la société, conservation

### A17 · `.claude/rules/abonnements.md:45`

> Une ligne par prix : le forfait, avec l'établissement compris du mois nommé, avec ses jours ; chaque fonction, avec ses jours ; la ligne « Plafond de 79 € HT par mois », en négatif, quand elle s'applique

- Pourquoi : Lignes de la facture du mois : la commission n'y est pas ; la ligne « Paiement par lien » disparaît.
- À changer : Ajouter la ligne des commissions du mois (nombre de paiements × 0,20 € HT) ou dire qu'elles ont leur facture à part (point ouvert 2) ; la ligne du plafond ne s'imprime plus qu'avec les huit fonctions.
- W29 : non.

### A18 · `.claude/rules/abonnements.md:51`

> le forfait, les fonctions, la ligne du plafond, les comptes en plus et les factures en plus et au-delà prennent le territoire du siège : 20 % en métropole et en Corse ; 8,5 % en Guadeloupe, en Martinique et à La Réunion, due par l'éditeur ; aucune TVA en Guyane, à Mayotte, à Saint-Martin, à Saint-Barthélemy et à Saint-Pierre-et-Miquelon

- Pourquoi : TVA de la commission : territoire du siège ou de l'établissement du paiement ? 0,20 € HT font 0,24 € TTC à 20 %, 0,217 € à 8,5 % (pas un centime entier), 0,20 € sans TVA : une retenue par paiement en centimes ne tombe pas juste à 8,5 %.
- À changer : Dire le territoire de la ligne des commissions et comment se fait l'arrondi (TVA sur le total du mois, ou retenue HT et TVA facturée à part) : point ouvert 2.
- W29 : non.

### A19 · `.claude/rules/abonnements.md:91`

> La tâche de facturation du mois lit les abonnements en cours (société, état)

> jamais un document

- Pourquoi : La facture des commissions lit les commissions du mois de chaque société.
- À changer : Ajouter cette lecture (table des commissions de la société, par date), une société à la fois, sans document ni client.
- W29 : non.

#### Espace de l'éditeur : écran des commissions, tables, lectures

### A20 · `.claude/rules/administration-de-l-editeur.md:46`

> Hors d'une ouverture, rien de l'activité d'une société ne se lit, hors ses factures et avoirs de PILIQI

> jamais un montant, un nombre de documents, un client ni un produit

- Pourquoi : L'écran des commissions montre, par société, des montants et un nombre de paiements (donc de factures payées par lien).
- À changer : Ajouter l'exception : les commissions de chaque société (date, montant, identifiant du paiement, jamais le client ni la facture), et leurs totaux.
- W29 : non.

### A21 · `.claude/rules/administration-de-l-editeur.md:69`

> aucun nombre ne se montre ni ne se garde par société

- Pourquoi : L'écran des commissions et ses totaux sont par société.
- À changer : Ranger l'écran des commissions hors des statistiques, ou écrire l'exception.
- W29 : non.

### A22 · `.claude/rules/administration-de-l-editeur.md:73`

> l'argent d'une vente allant toujours au compte de la société, jamais à celui de l'éditeur ; le même compte reçoit les paiements des abonnements à PILIQI, seul argent qui y entre

- Pourquoi : Avec la retenue, les commissions entrent aussi au compte de plateforme.
- À changer : Ajouter les commissions à ce qui y entre ; dire si son tableau de bord sert à les lire (« jamais à lire ses paiements » reste pour les paiements des sociétés).
- W29 : non.

### A23 · `.claude/rules/administration-de-l-editeur.md:97`

> c'est la seule donnée de l'activité d'une société que l'éditeur lit hors d'une ouverture

- Pourquoi : Les commissions deviennent une deuxième donnée de l'activité d'une société lue hors d'une ouverture.
- À changer : Écrire l'écran des commissions (qui le lit, colonnes, totaux par société, par mois et en tout) et changer « la seule ».
- W29 : non.

### A24 · `.claude/rules/vitesse-et-tables-de-totaux.md:96`

> Espace de l'éditeur (décision de Claude ; voir « Administration de l'éditeur ») : aucune table de totaux

- Pourquoi : Les totaux de l'écran des commissions (par société, par mois, en tout) ne peuvent pas se compter sur toutes les lignes à chaque lecture.
- À changer : Ajouter l'index ou la table de totaux des commissions et son contrôle de chaque nuit.
- W29 : non.

#### Le cabinet gratuit

### A25 · `.claude/rules/abonnements-formules.md:27`

> Un cabinet d'expertise comptable a son abonnement à part, qui suit sa page dédiée : le forfait, les fonctions, le plafond et les options de ce fichier ne valent que pour une société « Entreprise » ; un cabinet n'a jamais « Votre comptable » ; ce que paie un cabinet et comment son abonnement se compte s'écrivent avec cette page, aux prix que décide l'éditeur

- Pourquoi : L'éditeur fixe l'abonnement du cabinet : gratuit pour toujours, s'il a invité au moins un client, société abonnée qui paie « Votre comptable » (15 € HT).
- À changer : Écrire la gratuité, sa condition, ce que le cabinet a (tout ce qui lui sert, paiement par lien compris, la commission restant due), ce qui arrive sans la condition (points ouverts 3, 4, 5) ; garder « un cabinet n'a jamais « Votre comptable » ».
- W29 : non.

### A26 · `.claude/rules/abonnements-formules.md:31`

> tant que la page dédiée de l'abonnement d'un cabinet d'expertise comptable ne fixe pas ce qu'il prend, ni cette garde, ni les menus, ni une règle qui dit « avec » ou « sans » une fonction ne refusent ni ne cachent à un cabinet ce qui lui sert

- Pourquoi : La page dédiée est fixée.
- À changer : Dire ce que la garde commune lit pour un cabinet (gratuit : tout ce qui lui sert ; condition perdue : point ouvert 3).
- W29 : non.

### A27 · `.claude/rules/abonnements.md:15`

> un cabinet d'expertise comptable suivant sa page dédiée (voir « Abonnements · forfait et fonctions », « Un cabinet d'expertise comptable a son abonnement à part », abonnements-formules.md)

> Le prestataire d'encaissement de l'éditeur est Stripe, sur son propre compte Stripe, celui de la plateforme

- Pourquoi : Le cabinet ne suit plus une page à venir ; le compte de plateforme reçoit aussi les commissions.
- À changer : Remplacer par la gratuité ; ajouter les commissions à ce que l'éditeur encaisse.
- W29 : non.

### A28 · `.claude/rules/abonnements.md:20`

> un cabinet d'expertise comptable suivant sa page dédiée (voir « Abonnements · forfait et fonctions », « Un cabinet d'expertise comptable a son abonnement à part »)

- Pourquoi : Étape 12 : ce qui se facture.
- À changer : Dire qu'un cabinet gratuit n'est pas facturé, hors ses commissions.
- W29 : non.

### A29 · `.claude/rules/abonnements.md:28`

> un cabinet d'expertise comptable suit sa page dédiée

- Pourquoi : Jours comptés : un cabinet gratuit n'a pas de jour compté.
- À changer : Remplacer ; dire ce qui se compte pour un cabinet qui perd sa condition (point ouvert 3).
- W29 : non.

### A30 · `.claude/rules/abonnements.md:32`

> Chaque société paie son propre abonnement : un cabinet le sien, selon sa page dédiée

- Pourquoi : Le cabinet ne paie plus d'abonnement, seulement ses commissions.
- À changer : Réécrire pour le cabinet ; garder « un client invité par lui, ou venu par la déclaration de son expert-comptable, paie le sien » et « aucune facture ne parle d'une autre société » (la facture du cabinet ne nomme pas le client qui remplit sa condition).
- W29 : non.

### A31 · `.claude/rules/abonnements.md:33`

> (celui d'un cabinet d'expertise comptable suivant sa page dédiée)

- Pourquoi : Écran « Votre abonnement commence » d'un cabinet.
- À changer : Dire ce qu'il montre à un cabinet nouveau, qui n'a encore invité personne (point ouvert 4).
- W29 : non.

### A32 · `.claude/rules/abonnements.md:38`

> le cabinet lié et l'expert-comptable déclaré ne voient rien de l'abonnement de leur client

> le cabinet a son propre abonnement, dans son espace, selon sa page dédiée.

- Pourquoi : La gratuité dépend de l'abonnement d'un client : le cabinet en apprend au moins que sa condition est remplie ou non ; avec un seul client invité, il sait lequel.
- À changer : Dire ce que le cabinet voit de sa condition (jamais un montant ni l'état de paiement d'un client) ; remplacer « selon sa page dédiée ».
- W29 : non.

### A33 · `.claude/rules/abonnements.md:92`

> d'un cabinet d'expertise comptable, elle ne lit que ce que dira sa page dédiée, jamais une table d'un lien ni rien d'un client

- Pourquoi : Établir la condition demande de lire les invitations ou les liens du cabinet et l'état des sociétés clientes.
- À changer : Écrire cette lecture, limitée (existence d'au moins un client qui remplit la condition), et retirer « jamais une table d'un lien ni rien d'un client » ou la borner.
- W29 : non.

### A34 · `.claude/rules/cabinets.md:97`

> L'abonnement d'un cabinet suit sa page dédiée (voir « Abonnements · forfait et fonctions », « Un cabinet d'expertise comptable a son abonnement à part ») ; chaque client, invité ou venu par la déclaration de son expert-comptable, paie le sien

- Pourquoi : Le cabinet est gratuit sous condition.
- À changer : Remplacer la première proposition ; garder le reste (chaque client paie le sien, lien et déclaration avec « Votre comptable »).
- W29 : non.

### A35 · `.claude/rules/cabinets.md:100`

> espèces, carte, chèque, virement, prélèvement et, selon son abonnement, paiement en ligne

- Pourquoi : Le paiement en ligne n'est plus « selon son abonnement » : il est au forfait, avec sa commission. W29 a vérifié et laissé cette ligne.
- À changer : Écrire « paiement en ligne » sans condition d'abonnement (commission due).
- W29 : W29 l'a vérifiée et laissée ; W30 la touche.

### A36 · `.claude/rules/cabinets.md:101`

> notes de frais et indemnités kilométriques selon son abonnement

> paiement en ligne selon son abonnement

- Pourquoi : « Laisser tout gratuit » : ce qui était « selon son abonnement » est tout ce qui sert à un cabinet.
- À changer : Retirer « selon son abonnement » des deux endroits, ou dire ce que la gratuité comprend (point ouvert 4).
- W29 : non.

### A37 · `.claude/rules/charges-et-tva.md:12`

> un cabinet d'expertise comptable suivant sa page dédiée

- Pourquoi : Le cabinet gratuit a « Charges » (tout ce qui lui sert).
- À changer : Remplacer par la gratuité.
- W29 : non.

### A38 · `.claude/rules/societe-et-etablissements.md:54`

> celui d'un cabinet d'expertise comptable suit sa page dédiée

- Pourquoi : Même raison.
- À changer : Remplacer par la gratuité, ou un renvoi.
- W29 : non.

### A39 · `.claude/rules/place-des-documents.md:25`

> tant que son abonnement ne fixe pas sa place comprise, aucun de ses envois ne se refuse faute de place et aucune alerte ne part

- Pourquoi : L'abonnement du cabinet est fixé, mais la décision ne dit rien de sa place.
- À changer : Dire la place d'un cabinet gratuit (sans limite, ou 1 Go et « Stockage » : point ouvert 9).
- W29 : non.

### A40 · `.claude/feuille-de-route.md:27`

> chaque société payant son propre abonnement, un cabinet d'expertise comptable selon sa page dédiée

- Pourquoi : Étape 12.
- À changer : Remplacer par la gratuité du cabinet et ajouter la facture des commissions.
- W29 : non.

#### Données personnelles, journaux, écrans de la société, démonstration

### A41 · `.claude/rules/donnees-personnelles.md:39`

> le compte Stripe de plateforme de l'éditeur ne sert qu'à connecter le compte de la société et à y agir pour elle

- Pourquoi : Avec la retenue, il reçoit aussi les commissions.
- À changer : Ajouter les commissions ; dire que la ligne de commission ne garde aucune donnée du payeur (ni nom, ni carte, ni client).
- W29 : non.

### A42 · `.claude/rules/demonstration.md:40`

> une société avec des fonctions dont le forfait et les fonctions dépassent 79 € HT, sa facture de PILIQI avec la ligne du plafond

- Pourquoi : La ligne du plafond n'existe plus qu'avec les huit fonctions ; la démonstration doit montrer la bulle de la commission et le cabinet gratuit.
- À changer : Une société avec les huit fonctions pour la ligne du plafond ; ajouter la bulle, une facture avec des commissions et un cabinet gratuit.
- W29 : non.

#### Sommaires, feuille de route, plan, outillage, lois à relire

### A43 · `CLAUDE.md:68`

> le forfait et les neuf fonctions, leurs liens et leur plafond, cabinet à part

- Pourquoi : Huit fonctions ; le cabinet n'a plus un abonnement « à part ».
- À changer : « huit fonctions » ; « cabinet gratuit » ; la commission si ce fichier la tient. Ce tableau du sommaire suit le fichier de règles.
- W29 : non.

### A44 · `.claude/feuille-de-route.md:26`

> PILIQI ne touchant jamais l'argent (`integrations-et-paiement-en-ligne.md`), avec la fonction « Paiement par lien » (`abonnements-formules.md`)

- Pourquoi : Étape 11 : les deux propositions tombent.
- À changer : Dans le forfait, avec la commission de 0,20 € HT par paiement prise par Stripe Connect pour l'éditeur.
- W29 : non.

### A45 · `.claude/rules/lois-a-relire.md:173`

> PILIQI reste hors des services de paiement seulement si l'argent va directement au compte de la société chez son prestataire

- Pourquoi : Avec un frais de plateforme, une part va à l'éditeur.
- À changer : Relire S282 avec la retenue (CMF, L. 314-1 et L. 521-2 ; directive (UE) 2015/2366, art. 3, b et j) ; `recherche.md`, § 4.
- W29 : non.

## B. Lignes indirectes dont le texte change (listes, renvois, prix datés, lectures, tables)

#### La carte : « Paiement par lien » entre au forfait, huit fonctions, plafond

### B1 · `.claude/rules/abonnements-formules.md:30`

> « Changer vos fonctions et vos options » montre chaque fonction avec ce qu'elle ajoute, son prix et ses liens avec les autres

- Pourquoi : La bulle demandée par l'éditeur se pose sur la carte, à côté du forfait.
- À changer : Dire que la carte montre, dans le forfait, le paiement par lien et sa bulle (0,20 € HT par paiement, en plus des frais de Stripe).
- W29 : non.

### B2 · `.claude/rules/abonnements-formules.md:47`

> la société garde, pour le forfait, chaque fonction, le plafond et chaque option, les prix en vigueur à sa validation

- Pourquoi : La commission est un nouveau prix de l'éditeur.
- À changer : Dire si la commission se garde douze mois comme les autres prix (point ouvert 12).
- W29 : non.

### B3 · `.claude/rules/abonnements-formules.md:48`

> à l'année, 15 % de moins sur tout, pris sur le forfait et les fonctions une fois ramenés au plafond et sur chaque option

- Pourquoi : « 15 % de moins sur tout » : la commission en fait-elle partie ? Elle se compte par paiement, pas par mois.
- À changer : Dire que la commission n'entre pas dans la remise de 15 % (ou l'inverse) et qu'elle se facture chaque mois même à l'année (point ouvert 12).
- W29 : non.

### B4 · `.claude/rules/abonnements-formules.md:53`

> disent dans leur partie « Abonnement » le forfait, chaque fonction et son prix HT, le plafond, les options

- Pourquoi : Les conditions générales doivent dire la commission avant tout paiement.
- À changer : Ajouter la commission (montant HT, ce qu'est un paiement, sa TVA, comment elle se prend et se facture, son sort au remboursement et à la contestation) et la gratuité du cabinet avec sa condition.
- W29 : non.

### B5 · `.claude/rules/abonnements.md:24`

> le forfait, chaque fonction, le plafond et chaque option ont, datés, leur prix mensuel HT

- Pourquoi : La commission est un prix daté, mais par paiement, pas mensuel.
- À changer : Ajouter la commission par paiement, datée, à la liste des prix.
- W29 : non.

### B6 · `.claude/rules/abonnements.md:25`

> Un nouveau prix du forfait, d'une fonction, du plafond ou d'une option

- Pourquoi : Une commission plus haute est une hausse.
- À changer : Ajouter la commission à ce qui fait une nouvelle ligne de prix datée et une hausse.
- W29 : non.

### B7 · `.claude/rules/abonnements.md:82`

> Changement de prix : une nouvelle ligne de prix datée (forfait, fonction, plafond ou option)

- Pourquoi : Le changement de la commission s'annonce trois mois avant, comme tout prix.
- À changer : Ajouter la commission à la liste ; dire aussi comment s'annonce sa première mise en place aux sociétés déjà abonnées (point ouvert 12).
- W29 : non.

### B8 · `.claude/rules/abonnements.md:95`

> La page publique des abonnements ne lit que les prix publics du forfait, des fonctions, du plafond et des options

- Pourquoi : La page publique montre la commission dans la bulle du forfait.
- À changer : Ajouter le prix public de la commission à ce qu'elle lit.
- W29 : non.

#### Paiement en ligne : la commission prise sur chaque paiement

### B9 · `.claude/rules/integrations-et-paiement-en-ligne.md:12`

> Ce que d'autres thèmes tiennent ne se répète pas ici :

- Pourquoi : En-tête : renvois vers les autres thèmes.
- À changer : Ajouter le renvoi vers le thème qui tiendra la facture et la TVA de la commission et vers l'écran des commissions de l'éditeur.
- W29 : non.

### B10 · `.claude/rules/integrations-et-paiement-en-ligne.md:31`

> Tests du compte Stripe (décision de Claude, option recommandée) : Stripe est simulé dans la CI, qui ne l'appelle jamais, et chaque cas a son test

- Pourquoi : Nouveaux cas à tester.
- À changer : Ajouter : montant de la commission envoyé à la session, aucune commission sur un passage non payé, une seule ligne de commission par paiement (concurrence de deux notifications), remboursement, contestation, versement net, isolation de la table des commissions.
- W29 : non.

### B11 · `.claude/rules/paiements-et-avoirs.md:40`

> Le compte Stripe de la société et celui d'un établissement, le lien et sa page, le passage, l'attente, le refus, le trop-perçu, la contestation tardive, le remboursement signalé et le versement : voir « Intégrations et paiement en ligne »

- Pourquoi : Liste des renvois.
- À changer : Y ajouter la commission.
- W29 : non.

#### L'argent de la commission : facture, TVA, charge et écriture de la société, conservation

### B12 · `.claude/rules/abonnements.md:43`

> pour son abonnement du mois et ses factures au-delà

- Pourquoi : La facture du mois porte aussi les commissions du mois, ou une facture à part part le même jour.
- À changer : Dire laquelle (point ouvert 2) ; « aucune facture sans jour compté » : une facture des commissions d'un cabinet gratuit n'a pas de jour compté.
- W29 : non.

### B13 · `.claude/rules/abonnements.md:54`

> le type « Abonnements et logiciels » proposé

- Pourquoi : La commission n'est pas un abonnement : son type de charge est à dire.
- À changer : Proposer pour la commission « Frais bancaires » (`627`) ou un autre type de la liste de PILIQI (voir `charges-et-tva.md:32`) ; dire si une facture qui mêle abonnement et commissions propose deux lignes de types différents.
- W29 : non.

### B14 · `.claude/rules/abonnements.md:55`

> les factures et avoirs de PILIQI, leurs paiements, leurs relances, l'abonnement, ses suspensions et les références d'un moyen de paiement sont

- Pourquoi : Les lignes des commissions sont des pièces de l'éditeur (base de ses factures) : dix ans.
- À changer : Ajouter les commissions (société, date, montant, identifiant du paiement) à ce que l'éditeur garde dix ans.
- W29 : non.

### B15 · `.claude/rules/abonnements.md:58`

> Recevoir ce qui lui est dû n'est pas un service de paiement ; il ne touche jamais l'argent d'une société pour un tiers

- Pourquoi : Reste vrai, mais l'éditeur encaisse désormais aussi par retenue de Stripe sur le compte connecté, et plus seulement par prélèvement ou carte sur son compte.
- À changer : Ajouter ce mode d'encaissement de la commission (point ouvert 2).
- W29 : non.

### B16 · `.claude/rules/charges-et-tva.md:32`

> La liste de PILIQI, datée, donne à chaque type son compte du PCG en vigueur

- Pourquoi : Type de charge et compte de la commission.
- À changer : Dire le type proposé (« Frais bancaires » `627` ou un compte `6278` à ajouter) et la TVA déductible de la commission.
- W29 : non.

### B17 · `.claude/rules/comptabilite-cloture-banque-et-tresorerie.md:37`

> ses parts remplies (`5118`, frais de Stripe ou `4711`)

- Pourquoi : Le versement porte une part de plus : la commission de PILIQI.
- À changer : Ajouter la part de la commission (vers la facture de PILIQI ou `4711`).
- W29 : non.

### B18 · `.claude/rules/isolation-et-lectures.md:42`

> son abonnement, ses fonctions prises, datées, ses réglages de l'abonnement (paiement, factures en plus), son forfait propre

- Pourquoi : Liste des données propres à une société (`BelongsToSociete`).
- À changer : Y ajouter ses commissions si la table est de la société (point ouvert 11).
- W29 : non.

### B19 · `.claude/rules/isolation-et-lectures.md:79`

> Abonnements (tâche de facturation du mois, notifications du prestataire d'encaissement

- Pourquoi : Liste des lectures de l'abonnement.
- À changer : Ajouter la lecture des commissions par la tâche de facturation et la lecture qui établit la gratuité d'un cabinet (voir T5).
- W29 : non.

### B20 · `.claude/rules/vitesse-et-tables-de-totaux.md:82`

> Paiement en ligne (voir « Intégrations et paiement en ligne ») (décision de Claude) : chaque lecture filtre par l'établissement

- Pourquoi : Lectures du module : la table des commissions a ses index (société et date ; identifiant du paiement).
- À changer : Ajouter ses index et dire qu'aucun écran d'un établissement ne la lit.
- W29 : non.

### B21 · `.claude/rules/tables-de-la-base.md:226`

> `tarifs_abonnement` et `tarifs_fonctions`, tables du site

- Pourquoi : Le prix daté de la commission et la table des commissions (fiche de création, niveau, clés composées, unicités, sécurité au niveau des lignes, droits).
- À changer : Ajouter le prix daté de la commission et la fiche de la table des commissions ; la ligne de « Paiement par lien » de `tarifs_fonctions` se ferme, jamais supprimée.
- W29 : non.

### B22 · `.claude/rules/conservation-et-effacements.md:48`

> les factures et avoirs de PILIQI, leurs paiements, leurs relances, l'abonnement, ses suspensions et les références d'un moyen de paiement de l'abonnement, dix ans

- Pourquoi : Les commissions sont des pièces de l'éditeur.
- À changer : Les ajouter, gardées dix ans, même après « Effacer maintenant ».
- W29 : non.

### B23 · `.claude/rules/conservation-et-effacements.md:52`

> PILIQI ne garde que ses propres pièces

- Pourquoi : Au départ d'une société, ses commissions restent à l'éditeur.
- À changer : Ajouter les commissions à « ses propres pièces » (sans le client ni la facture).
- W29 : non.

### B42 · `.claude/rules/abonnements.md:52`

> sa TVA est exigible à l'encaissement, et chaque paiement fait transmettre, par sa plateforme, le statut « Encaissée » de la facture, à sa date

- Pourquoi : Avec la retenue par Stripe, l'éditeur encaisse la commission à chaque paiement, avant toute facture : la TVA d'une prestation de services devient exigible à chaque retenue, et le statut « Encaissée » vise une facture qui n'existe pas encore.
- À changer : Dire l'exigibilité et le statut d'encaissement des commissions retenues (facture du mois portant des sommes déjà encaissées, ou facture à chaque paiement) : point ouvert 2.
- W29 : non.

#### Espace de l'éditeur : écran des commissions, tables, lectures

### B24 · `.claude/rules/administration-de-l-editeur.md:18`

> statistiques, journaux système

- Pourquoi : Citation de l'étape 13 de la feuille de route.
- À changer : Y ajouter l'écran des commissions, en même temps que `feuille-de-route.md:28`.
- W29 : non.

### B25 · `.claude/rules/tables-de-la-base.md:146`

> les lectures de l'espace de l'éditeur hors d'une ouverture (recherche d'une société, sa fiche, statistiques)

- Pourquoi : Fonctions de la base des lectures de l'éditeur.
- À changer : Ajouter la lecture des commissions.
- W29 : non.

### B26 · `.claude/rules/isolation-et-lectures.md:81`

> Éditeur (examen exceptionnel d'un SIREN, recherche et fiche d'une société, procédures, ouvertures, file « À traiter », journaux, statistiques

- Pourquoi : Liste des lectures de l'éditeur.
- À changer : Ajouter l'écran des commissions.
- W29 : non.

### B41 · `.claude/rules/administration-de-l-editeur.md:91`

> ne lisent que les codes saisis, les pièces, les procédures, les gestes et les alertes

- Pourquoi : Liste fermée de ce que lisent la file « À traiter », le tableau de bord et les alertes de l'éditeur : les commissions n'y sont pas.
- À changer : Dire si le tableau de bord ou une alerte de l'éditeur lit les commissions (total du mois, commission non retenue), sinon laisser l'écran des commissions hors de cette liste.
- W29 : non.

#### Le cabinet gratuit

### B27 · `.claude/rules/cabinets.md:30`

> inviter ses clients, composer l'équipe de chaque dossier

- Pourquoi : Inviter un client devient la condition de la gratuité.
- À changer : Dire, à l'étape « inviter ses clients », ce qu'elle ouvre (sans nommer un client).
- W29 : non.

### B28 · `.claude/rules/cabinets.md:35`

> (voir « Abonnements · forfait et fonctions », « Un cabinet d'expertise comptable a son abonnement à part »)

- Pourquoi : Renvoi vers une règle qui change de titre et de sens ; « cabinet actif » : la perte de la condition le rend-elle inactif ?
- À changer : Mettre à jour le renvoi ; dire si un cabinet sans condition reste actif (point ouvert 3).
- W29 : non.

### B29 · `.claude/rules/isolation-cabinets.md:33`

> lu dans `fonctions_societe` par le lien actif, jamais ses dates, ses prix, ses options, sa place des documents ni ses autres fonctions

- Pourquoi : La condition de la gratuité lit, pour chaque client invité, s'il est abonné et a « Votre comptable » : lecture nouvelle, du côté du cabinet.
- À changer : Écrire cette lecture (le seul fait qu'au moins un client remplit la condition, jamais lequel ni son état de paiement).
- W29 : non.

### B30 · `.claude/rules/lois-a-relire.md:203`

> honoraires exclusifs de toute rémunération indirecte d'un tiers

- Pourquoi : La gratuité du cabinet dépend de l'abonnement que paient les clients qu'il invite : avantage d'un tiers lié à ses clients (ordonnance n° 45-2138, art. 24 ; code de déontologie).
- À changer : Ajouter la règle de la gratuité aux « Règles » de W28-1 et la relire avec ces textes ; question écrite à l'Ordre proposée par `recherche.md`, § 5.4.
- W29 : non.

#### Données personnelles, journaux, écrans de la société, démonstration

### B31 · `.claude/rules/donnees-personnelles.md:50`

> il n'efface jamais les factures et avoirs de PILIQI, leurs paiements, leurs relances, l'abonnement, ses suspensions ni les références d'un moyen de paiement

- Pourquoi : « Effacer maintenant » garde les pièces de l'éditeur.
- À changer : Ajouter les commissions.
- W29 : non.

### B40 · `.claude/rules/emails-audit-fichiers.md:49`

> S'inscrivent aussi au journal d'audit de la société chaque geste de l'abonnement (moyen de paiement ajouté, changé ou retiré, facture due réglée, fonctions, options, nombre de factures ou paiement changés

- Pourquoi : Le journal d'audit de la société doit garder la gratuité du cabinet acquise ou perdue (un changement sans geste de la société) et, s'il y en a, le remboursement d'une commission ; « fonctions » ne compte plus « Paiement par lien ».
- À changer : Ajouter l'entrée « gratuité du cabinet acquise » ou « perdue », sans nommer le client qui la remplit, et, selon le point ouvert 7, le remboursement ou l'avoir d'une commission.
- W29 : non.

#### Sommaires, feuille de route, plan, outillage, lois à relire

### B32 · `CLAUDE.md:67`

> factures de PILIQI et leur TVA

- Pourquoi : Sommaire de `abonnements.md`.
- À changer : Y ajouter la facture et la TVA de la commission si ce fichier les tient.
- W29 : non.

### B33 · `CLAUDE.md:84`

> Paiement d'une facture par un lien Stripe : compte Stripe de la société connecté par Stripe Connect, compte de plateforme de l'éditeur, lien, passage, notifications, contestations, remboursements signalés, versements

- Pourquoi : Sommaire de `integrations-et-paiement-en-ligne.md`.
- À changer : Y ajouter « commission de PILIQI ».
- W29 : non.

### B34 · `CLAUDE.md:88`

> statistiques, journaux du système, sécurité de son espace, maintenances

- Pourquoi : Sommaire de `administration-de-l-editeur.md`.
- À changer : Y ajouter l'écran des commissions.
- W29 : non.

### B35 · `.claude/feuille-de-route.md:28`

> statistiques, journaux système

- Pourquoi : Étape 13.
- À changer : Y ajouter l'écran des commissions (avec `administration-de-l-editeur.md:18`).
- W29 : non.

### B36 · `.claude/rules/nouveau-piliqi.md:31`

> réécrit L82 (compte Stripe de la société, Stripe seul) et L83 (forfait, fonctions et plafond, options, factures comptées, place des documents déposés, paiement à l'année)

- Pourquoi : Relevé des lots.
- À changer : L82 gagne la commission ; L83 perd « Paiement par lien » ; un lot pour la facture des commissions, l'écran de l'éditeur et la gratuité du cabinet.
- W29 : non.

### B37 · `.claude/rules/outillage.md:28`

> Stripe (paiement d'une facture par un lien, par Stripe Connect, voir « Intégrations et paiement en ligne »

- Pourquoi : Stripe Connect sert désormais aussi à prélever la commission de l'éditeur.
- À changer : Le dire, avec ce que l'éditeur accepte de Stripe pour cela (frais de plateforme).
- W29 : non.

### B38 · `.claude/rules/lois-a-relire.md:176`

> **S257** · Conditions de Stripe Connect

- Pourquoi : Les conditions de Stripe Connect sur les frais de plateforme (qui les fixe, qui en répond, remboursement) sont à relire.
- À changer : Ajouter ces clauses à S257.
- W29 : non.

### B39 · `.claude/rules/lois-a-relire.md:183`

> contrat d'abonnement, prix, fin, paiement et conservation

- Pourquoi : La commission est un prix du contrat.
- À changer : Ajouter la commission et la gratuité du cabinet aux règles relues.
- W29 : non.

## C. Ricochets : le texte peut rester, son effet change ou dépend d'un point ouvert

#### La carte : « Paiement par lien » entre au forfait, huit fonctions, plafond

### C1 · `.claude/rules/abonnements-formules.md:15`

> Décisions de l'éditeur sur le forfait, les fonctions, leurs liens et leur plafond, les options

- Pourquoi : En-tête du fichier : ce qu'il tient.
- À changer : Y ajouter la commission par paiement et la gratuité du cabinet si ce fichier les tient.
- W29 : non.

### C2 · `.claude/rules/abonnements-formules.md:35`

> L'abonnement du mois : le forfait, les fonctions, ramenés au plafond, les établissements, les comptes et le nombre de factures choisis se paient chaque mois

- Pourquoi : La commission n'est pas dans cette liste.
- À changer : Dire si la commission fait partie de la facture du mois ou d'une facture à part (point ouvert 2).
- W29 : non.

### C3 · `.claude/rules/abonnements-formules.md:42`

> Le propriétaire choisit aux premières étapes les fonctions, le paiement et le nombre de factures

- Pourquoi : Les premières étapes montrent la carte : le paiement par lien y est dans le forfait, avec sa bulle.
- À changer : Vérifier à l'écriture que les premières étapes et la page de l'invitation montrent la bulle comme la carte.
- W29 : non.

### C4 · `.claude/rules/abonnements-formules.md:50`

> une fonction ajoutée se paie pour la hausse du prix du forfait et des fonctions ramené au plafond, rien quand le plafond est déjà atteint

- Pourquoi : Inchangé dans le texte ; « rien quand le plafond est déjà atteint » ne peut plus arriver qu'à la huitième fonction.
- À changer : Rien, sauf si l'exemple de la l. 54 est refait ici.
- W29 : non.

### C5 · `.claude/rules/paiements-et-avoirs.md:16`

> Le mode « Paiement en ligne » se choisit aussi dans la fenêtre du paiement d'une facture, sans rien y enregistrer

- Pourquoi : Le mode n'est plus soumis à une fonction (voir `integrations-et-paiement-en-ligne.md:34`).
- À changer : Vérifier qu'aucune condition de fonction n'y reste.
- W29 : non.

#### Paiement en ligne : la commission prise sur chaque paiement

### C6 · `.claude/rules/integrations-et-paiement-en-ligne.md:22`

> Les écrans nomment le prestataire partout où l'argent est en jeu ; PILIQI ne s'y présente jamais comme celui qui encaisse.

- Pourquoi : Reste vrai ; mais là où le net d'un versement se montre, la commission de PILIQI doit être nommée comme telle, à part des frais de Stripe.
- À changer : Vérifier à l'écriture.
- W29 : non.

### C7 · `.claude/rules/integrations-et-paiement-en-ligne.md:30`

> chaque écriture qu'elle fait est en plus unique, dans l'établissement, par l'objet de Stripe qu'elle traite et le type de l'événement

- Pourquoi : La ligne de la commission naît avec le paiement : elle doit être unique par paiement.
- À changer : Dire que la commission s'écrit dans la même transaction que le paiement, une fois, par l'identifiant du paiement (unicité : point ouvert 11).
- W29 : non.

### C8 · `.claude/rules/integrations-et-paiement-en-ligne.md:42`

> `account.updated` et `account.application.deauthorized`

- Pourquoi : Les événements des frais de plateforme (`application_fee.created`, `application_fee.refunded`) arrivent au compte de plateforme, pas aux comptes connectés.
- À changer : Si la commission se suit par ces événements, dire où ils se reçoivent ; sinon dire qu'elle se lit sur `checkout.session.completed` et sur les remboursements.
- W29 : non.

### C9 · `.claude/rules/integrations-et-paiement-en-ligne.md:45`

> Une contestation s'enregistre à toute date par la contre-passation que fait PILIQI, sans vendeur, motif « Paiement en ligne contesté »

- Pourquoi : Stripe ne rend pas de lui-même un frais de plateforme à une contestation.
- À changer : Dire le sort de la commission d'un paiement contesté, et d'un litige gagné (point ouvert 7).
- W29 : non.

### C10 · `.claude/rules/integrations-et-paiement-en-ligne.md:47`

> Un remboursement signalé par le prestataire n'enregistre rien

- Pourquoi : La société rembourse dans son tableau de bord Stripe : le frais de plateforme ne revient pas de lui-même (`refund_application_fee`). PILIQI ne rembourse rien lui-même.
- À changer : Dire si la commission d'un paiement remboursé, en tout ou en partie, se rend (remboursement du frais ou avoir sur la facture des commissions) ou se garde (point ouvert 7).
- W29 : non.

### C11 · `.claude/rules/integrations-et-paiement-en-ligne.md:62`

> puis le seul passage ou paiement que nomme la notification, par sa référence, dans cette société

- Pourquoi : La notification d'un paiement écrit aussi sa commission, dans la société : aucune lecture nouvelle tant que la commission se lit dans l'événement du paiement.
- À changer : Ajouter une lecture seulement si des événements `application_fee.*` du compte de plateforme sont retenus (ils nomment le compte connecté et le paiement).
- W29 : non.

### C12 · `.claude/rules/integrations-et-paiement-en-ligne.md:64`

> Les tâches planifiées (liens qui expirent, connexions en cours et comptes « à confirmer » expirés, état des comptes

- Pourquoi : Une tâche nouvelle : la facture mensuelle des commissions.
- À changer : La ranger ici ou dans « Abonnements » (`abonnements.md:91`), une société à la fois, depuis son contexte.
- W29 : non.

### C13 · `.claude/rules/paiements-et-avoirs.md:36`

> PILIQI enregistre seul le paiement en ligne, dès que le prestataire de paiement le confirme

- Pourquoi : La commission naît avec ce paiement.
- À changer : Rien, si la commission est dite dans `integrations-et-paiement-en-ligne.md`.
- W29 : non.

### C14 · `.claude/rules/abonnements.md:65`

> Une notification du prestataire d'encaissement s'enregistre une seule fois, l'identifiant de son événement servant de jeton

- Pourquoi : Vaut aussi pour un événement de commission reçu au compte de plateforme, s'il est retenu.
- À changer : Vérifier à l'écriture (point ouvert 2).
- W29 : non.

### C15 · `.claude/rules/abonnements.md:93`

> La réception des notifications du prestataire d'encaissement, à l'adresse de l'éditeur, vérifie la signature avant toute autre lecture, puis lit la seule facture ou le seul moyen de paiement que nomme la notification

- Pourquoi : Un événement `application_fee.*` arriverait à cette adresse et nommerait un paiement, ni une facture ni un moyen de paiement.
- À changer : Ajouter cette lecture seulement si ces événements sont retenus.
- W29 : non.

### C54 · `.claude/rules/integrations-et-paiement-en-ligne.md:39`

> fixe le montant au restant dû de ce moment et crée chez le prestataire une page valable une heure

- Pourquoi : C'est à ce passage que la session de paiement porterait la commission (`application_fee_amount`, voir la l. 24) ; le montant payé par le client reste le restant dû.
- À changer : Rien dans le texte si la l. 24 dit la commission ; sinon y dire que la page créée porte la commission de PILIQI.
- W29 : non.

### C55 · `.claude/rules/integrations-et-paiement-en-ligne.md:52`

> une notification se garde seulement, sans rien enregistrer

- Pourquoi : Un paiement qui arrive dans un établissement fermé ou après les clôtures finales : Stripe aurait déjà retenu la commission, alors que PILIQI n'enregistre rien.
- À changer : Dire si la commission de ce paiement s'écrit quand même dans la table des commissions (elle a été prise) ou se rend (points ouverts 2 et 7).
- W29 : non.

### C56 · `.claude/rules/integrations-et-paiement-en-ligne.md:68`

> un versement du compte de la société, avec ses paiements établissement par établissement

- Pourquoi : Le versement montre, par paiement, la commission de PILIQI à côté des frais de Stripe.
- À changer : Vérifier que la commission s'y lit par paiement, aux mêmes personnes, sans nommer de client.
- W29 : non.

#### L'argent de la commission : facture, TVA, charge et écriture de la société, conservation

### C16 · `.claude/rules/abonnements.md:44`

> payée à l'année, la facture de l'année part le premier jour de l'année payée

- Pourquoi : Une société payée à l'année a des commissions chaque mois.
- À changer : Dire que les commissions se facturent chaque mois même à l'année (point ouvert 12).
- W29 : non.

### C17 · `.claude/rules/abonnements.md:48`

> la catégorie « Prestations de services », la période comme date de la prestation

- Pourquoi : La commission est une prestation de services ; mentions inchangées, sauf si la facture dit les sommes déjà retenues (« acquittée »).
- À changer : Vérifier les mentions de la facture des commissions (point ouvert 2).
- W29 : non.

### C18 · `.claude/rules/abonnements.md:49`

> Échéance de toute facture de PILIQI : le 15 du mois de son émission

- Pourquoi : Une facture des commissions déjà retenues par Stripe est payée à son émission.
- À changer : Dire son échéance et son état « réglée » si la retenue la couvre.
- W29 : non.

### C19 · `.claude/rules/abonnements.md:53`

> Transmission : chaque facture et chaque avoir de PILIQI se déposent sur la plateforme agréée de l'éditeur

- Pourquoi : La facture des commissions est une facture de PILIQI : même plateforme, même e-reporting.
- À changer : Rien, si elle est une facture de PILIQI.
- W29 : non.

### C20 · `.claude/rules/abonnements.md:94`

> La tâche des relances et de la suspension pour impayé lit les factures de PILIQI dues par leur échéance

- Pourquoi : Une commission non retenue (versement en échec, compte coupé) laisse une somme due, même chez un cabinet gratuit.
- À changer : Dire si un impayé de commissions se relance et suspend comme l'abonnement (point ouvert 3).
- W29 : non.

### C21 · `.claude/rules/abonnements.md:96`

> La page « Abonnement » et « Factures de PILIQI » d'une société, et le PDF d'une facture ou d'un avoir, ne lisent que les lignes de cette société

- Pourquoi : La société lit ses commissions (liste ou total du mois).
- À changer : Ajouter ses commissions à ce que lit la page, filtrées par la société.
- W29 : non.

### C22 · `.claude/rules/abonnements.md:37`

> aucun écran d'un établissement ne montre l'abonnement, une facture de PILIQI ni le moyen de paiement

- Pourquoi : La commission est un prix de l'abonnement : elle ne se montre dans aucun écran d'un établissement, la bulle restant sur la carte de l'espace de la société.
- À changer : Vérifier à l'écriture (voir aussi `ecrans.md:96`).
- W29 : non.

### C23 · `.claude/rules/charges-et-tva.md:21`

> La pièce d'une charge née d'une facture de PILIQI, qui nomme chaque établissement compté

- Pourquoi : Si la facture des commissions nomme les établissements des paiements, la même règle vaut.
- À changer : Dire si la facture des commissions nomme les établissements (territoire de TVA : point ouvert 2).
- W29 : non.

### C24 · `.claude/rules/facture-electronique.md:50`

> c'est le cas de chaque facture de PILIQI, que seuls voient et importent le propriétaire et l'administrateur qui a accès à tous les établissements

- Pourquoi : La facture des commissions arrive par le même chemin.
- À changer : Rien, sauf le type proposé (voir `abonnements.md:54`).
- W29 : non.

### C25 · `.claude/rules/societe-et-etablissements.md:93`

> les lignes de la société d'une facture de PILIQI prennent le territoire du siège en vigueur le dernier jour de la période facturée

- Pourquoi : Selon le point ouvert 2, la ligne des commissions prend le territoire du siège ou celui de l'établissement du paiement.
- À changer : Vérifier à l'écriture.
- W29 : non.

### C26 · `.claude/rules/vitesse-et-tables-de-totaux.md:89`

> Abonnements (décision de Claude ; voir « Abonnements ») : aucune table de totaux

- Pourquoi : La facture des commissions compte les paiements du mois d'une société.
- À changer : Rien si elle les lit sur l'index (societe_id, date) de la table des commissions ; sinon une table de totaux à ajouter.
- W29 : non.

### C58 · `.claude/rules/abonnements.md:50`

> une erreur se corrige par un avoir de PILIQI

- Pourquoi : Rendre une commission facturée passe par un avoir de PILIQI.
- À changer : Rien, selon le point ouvert 7.
- W29 : non.

### C59 · `.claude/rules/abonnements.md:60`

> vaut notification préalable du prélèvement

- Pourquoi : Une facture de commissions déjà retenues par Stripe n'annonce aucun prélèvement.
- À changer : Dire ce que porte cette facture à la place (sommes déjà retenues, dates) selon le point ouvert 2.
- W29 : non.

### C60 · `.claude/rules/abonnements.md:61`

> Le paiement s'enregistre à la notification signée de sa réussite, à la date où les fonds sont à la disposition de l'éditeur

- Pourquoi : Pour une commission retenue, la date de disposition des fonds est celle du frais de plateforme chez Stripe ; une contestation du paiement du client ne rend pas le frais d'elle-même.
- À changer : Selon les points ouverts 2 et 7.
- W29 : non.

### C62 · `.claude/rules/abonnements.md:68`

> Une facture non payée à son échéance est en retard

- Pourquoi : Une facture de commissions non retenues peut rester due, même chez un cabinet gratuit.
- À changer : Dire si l'impayé de commissions suit la même relance et la même suspension (point ouvert 3).
- W29 : non.

#### Espace de l'éditeur : écran des commissions, tables, lectures

### C27 · `.claude/rules/administration-de-l-editeur.md:30`

> avoir de PILIQI

- Pourquoi : Rendre une commission (avoir ou remboursement du frais) serait un geste de l'éditeur sur l'argent.
- À changer : Dire s'il est un geste à deux, comme l'avoir de PILIQI (point ouvert 7).
- W29 : non.

### C28 · `.claude/rules/tables-de-la-base.md:31`

> - Éditeur : table de l'espace de l'éditeur, sans société en propre

- Pourquoi : La table des commissions est-elle de la société (lue par l'éditeur par exception) ou de l'éditeur ?
- À changer : Selon le point ouvert 11.
- W29 : non.

### C29 · `.claude/rules/vitesse-et-tables-de-totaux.md:18`

> Chaque table de totaux est une table d'établissement (`BelongsToEtablissement`, clés composées), sauf

- Pourquoi : Une table de totaux des commissions, si elle est retenue, serait de la société ou de l'éditeur.
- À changer : L'ajouter aux exceptions si elle naît.
- W29 : non.

### C30 · `.claude/rules/isolation-et-lectures.md:78`

> Paiement en ligne (page publique d'un lien, notifications d'un prestataire

- Pourquoi : Liste des lectures du paiement en ligne.
- À changer : Ajouter une lecture seulement si les événements `application_fee.*` sont retenus.
- W29 : non.

### C31 · `.claude/rules/isolation-et-lectures.md:91`

> identifiant d'un compte Stripe encore connecté à PILIQI)

- Pourquoi : L'étude W28 propose une unicité de la table des commissions sur l'identifiant du paiement Stripe : dans tout le logiciel, ce serait une nouvelle unicité voulue.
- À changer : Rien si l'unicité est (societe_id, identifiant) ; sinon l'ajouter ici et à `CLAUDE.md:9` (point ouvert 11).
- W29 : non.

### C32 · `CLAUDE.md:9`

> identifiant d'un compte Stripe encore connecté à PILIQI

- Pourquoi : Même liste fermée que `isolation-et-lectures.md:91`.
- À changer : Selon le point ouvert 11.
- W29 : non.

### C52 · `.claude/rules/administration-de-l-editeur.md:39`

> « Impayé »

- Pourquoi : Un acte de l'éditeur sur les commissions d'une société (avoir, remboursement du frais, relance d'un impayé de commissions d'un cabinet gratuit) s'inscrit à son journal d'audit avec une catégorie de motif.
- À changer : Rien si les catégories existantes suffisent (« Erreur à corriger », « À la demande de votre société », « Impayé ») ; selon les points ouverts 3 et 7.
- W29 : non.

### C63 · `.claude/rules/abonnements.md:85`

> l'avoir de PILIQI, la suspension par l'éditeur, la mise en demeure qui la précède et sa levée se font dans son espace par deux opérateurs

- Pourquoi : Rendre une commission (avoir ou remboursement du frais de plateforme) serait un geste de l'éditeur sur l'argent.
- À changer : Dire s'il se fait à deux opérateurs, comme l'avoir de PILIQI (point ouvert 7).
- W29 : non.

#### Le cabinet gratuit

### C33 · `.claude/rules/abonnements-formules.md:28`

> une société invitée par son cabinet a « Votre comptable » cochée d'office sur la page de son invitation

- Pourquoi : Le client invité qui garde « Votre comptable » remplit la condition de son cabinet.
- À changer : Rien dans le texte ; ne rien dire au client de la gratuité de son cabinet (choix de Claude à confirmer).
- W29 : non.

### C34 · `.claude/rules/abonnements.md:34`

> celle d'un établissement d'un cabinet d'expertise comptable ne montrant que ce que dit sa page dédiée

- Pourquoi : Création d'un établissement d'un cabinet : prix montré. W29 a vérifié et laissé cette ligne.
- À changer : Dire qu'elle ne montre aucun prix pour un cabinet gratuit (un établissement de plus est-il gratuit aussi ? point ouvert 4).
- W29 : W29 l'a vérifiée et laissée ; W30 la touche.

### C35 · `.claude/rules/cabinets.md:31`

> Un cabinet validé crée et travaille ses dossiers non liés avant sa vérification

- Pourquoi : Avant sa vérification, un cabinet ne peut inviter personne, donc pas remplir la condition ; ses clients hors de PILIQI (dossiers non liés) se gèrent déjà dans PILIQI.
- À changer : Dire ce qu'a un cabinet nouveau, ou sans client invité, avant de remplir la condition (point ouvert 4).
- W29 : non.

### C36 · `.claude/rules/cabinets.md:44`

> Il invite depuis le dossier du client, uniquement par son SIREN et l'adresse e-mail à laquelle part le lien

- Pourquoi : Quelle invitation compte : celle d'un SIREN libre acceptée, la demande de rattachement acceptée, la désignation par la société, la déclaration rattachée ?
- À changer : Définir « invité » (point ouvert 5).
- W29 : non.

### C37 · `.claude/rules/cabinets.md:52`

> Sans elle, la société est validée sans lien : l'invitation passe « En attente », sans expiration

- Pourquoi : Un client invité sans « Votre comptable » ne paie pas les 15 € HT : il ne remplit pas la condition.
- À changer : Le dire dans la définition de la condition (point ouvert 5).
- W29 : non.

### C38 · `.claude/rules/cabinets.md:99`

> aucun choix de son abonnement ne montre une fonction qui ne sert pas à un cabinet

- Pourquoi : Un cabinet gratuit a-t-il encore un « choix de son abonnement » ?
- À changer : Selon le point ouvert 4.
- W29 : non.

### C39 · `.claude/rules/cabinets.md:102`

> le choix de son abonnement ne lui montre jamais les devis, le stock et la fidélité

- Pourquoi : Même raison.
- À changer : Selon le point ouvert 4.
- W29 : non.

### C40 · `.claude/rules/place-des-documents.md:26`

> un cabinet d'expertise comptable au-delà de 1 Go dont chaque envoi est accepté

- Pourquoi : Test qui suit la l. 25.
- À changer : Le garder ou le changer selon la place décidée (point ouvert 9).
- W29 : non.

### C41 · `.claude/rules/tableau-de-bord.md:91`

> Dans un cabinet d'expertise comptable, les entrées de l'« À faire » de l'abonnement

- Pourquoi : Un cabinet gratuit n'a d'entrées d'abonnement que pour ses commissions et sa condition.
- À changer : Dire ses entrées (condition perdue, facture des commissions due).
- W29 : non.

### C42 · `.claude/rules/ecrans.md:100`

> sans les pages de gestion du propriétaire (nouveau dossier ou client, comptes des membres, journal d'audit du cabinet, abonnement, données personnelles, assistance)

- Pourquoi : La page « Abonnement » du cabinet change de contenu.
- À changer : Rien dans le texte ; la page se dessine (image à faire accepter).
- W29 : non.

### C43 · `.claude/rules/ecrans.md:102`

> « Données personnelles », « Abonnement » ni « Assistance de PILIQI », qui ne sont que dans l'espace du cabinet

- Pourquoi : Même page.
- À changer : Dire ce qu'elle montre : gratuit, condition remplie ou non, commissions et factures de PILIQI.
- W29 : non.

### C44 · `CLAUDE.md:48`

> Cabinets d'expertise comptable et expert-comptable déclaré, ce que voit un cabinet (seules les fonctions qui lui servent, jamais de caisse)

- Pourquoi : Sommaire du thème.
- À changer : Y ajouter la gratuité si `cabinets.md` la tient.
- W29 : non.

### C57 · `.claude/rules/abonnements.md:23`

> Chaque société a un abonnement, une seule ligne en cours, de sa validation à sa résiliation ou à sa révocation

- Pourquoi : Un cabinet gratuit garde-t-il une ligne d'abonnement (à 0 €) qui porte sa condition, ses commissions et sa résiliation ?
- À changer : Rien si la gratuité est un état de la ligne d'abonnement ; à dire avec les points ouverts 3 et 4.
- W29 : non.

### C61 · `.claude/rules/abonnements.md:63`

> Un mandat révoqué ou caduc, une carte expirée laissent la société sans moyen de paiement, ce que disent le bandeau, l'« À faire » et un e-mail

- Pourquoi : Un cabinet gratuit dont les commissions sont retenues par Stripe n'a pas besoin de moyen de paiement : le bandeau ne doit pas le lui réclamer.
- À changer : Dire quand un cabinet gratuit doit avoir un moyen de paiement (points ouverts 2 et 3).
- W29 : non.

#### Données personnelles, journaux, écrans de la société, démonstration

### C45 · `.claude/rules/emails-audit-fichiers.md:46`

> Une notification de Stripe s'y garde réduite (type, références, montant, état, dates)

- Pourquoi : Le montant du frais de plateforme fait partie de ce que garde la notification réduite.
- À changer : Vérifier que « montant » couvre la commission.
- W29 : non.

### C46 · `.claude/rules/emails-audit-fichiers.md:47`

> Une notification du prestataire d'encaissement de l'éditeur s'y garde de même, réduite, dans le journal de la société qu'elle concerne

- Pourquoi : Un événement `application_fee.*`, s'il est retenu, se garde de même.
- À changer : Selon le point ouvert 2.
- W29 : non.

### C47 · `.claude/rules/ecrans.md:96`

> « Paiement en ligne » du panneau d'un établissement se montre au propriétaire et au responsable

- Pourquoi : La commission ne se montre pas dans un établissement (`abonnements.md:37`).
- À changer : Vérifier que la page n'y montre ni prix ni bulle.
- W29 : non.

### C48 · `.claude/rules/tableau-de-bord.md:59`

> moyen de paiement à ajouter avant le 15, carte qui expire, mandat révoqué ou caduc, facture de PILIQI en retard

- Pourquoi : Entrées de l'abonnement : une facture des commissions en retard y entre ; un cabinet gratuit sans moyen de paiement n'a pas « moyen de paiement à ajouter ».
- À changer : Selon les points ouverts 2 et 3.
- W29 : non.

#### Sommaires, feuille de route, plan, outillage, lois à relire

### C49 · `CLAUDE.md:37`

> lectures de chaque module (ventes, cabinet, stock, comptabilité, paiement en ligne, abonnements, graphiques, espace de l'éditeur)

- Pourquoi : Les modules nommés couvrent déjà la commission.
- À changer : Rien, sauf si une table de totaux des commissions naît.
- W29 : non.

### C50 · `.claude/rules/lois-a-relire.md:182`

> chaque mention des factures de PILIQI, une par une

- Pourquoi : La facture des commissions est une facture de PILIQI.
- À changer : Rien, si elle l'est ; y ajouter la mention d'une facture déjà acquittée si la retenue la règle.
- W29 : non.

### C51 · `.claude/rules/nouveau-piliqi.md:37`

> le forfait, les fonctions et leurs prix

- Pourquoi : Le site public montre la bulle de la commission.
- À changer : Y ajouter la commission.
- W29 : non.

### C53 · `CLAUDE.md:86`

> cabinet, tests

- Pourquoi : Sommaire de `place-des-documents.md` : la place d'un cabinet gratuit y sera dite.
- À changer : Rien si le mot « cabinet » couvre la règle nouvelle (point ouvert 9).
- W29 : non.

## D. Lignes vérifiées, laissées

Chaque ligne trouvée par le balayage (`outils/balayage.json`, 283 couples) et chaque ligne non vide de `integrations-et-paiement-en-ligne.md`, `abonnements.md` et `abonnements-formules.md`, lus en entier, est classée : touchée plus haut ou laissée ici avec sa raison ; le script refuse toute ligne non classée et vérifie la liste W29 contre son relevé.

- `.claude/rules/abonnements-formules.md:13` : titre du fichier.
- `.claude/rules/abonnements-formules.md:21` : « Devis en ligne » : inchangé.
- `.claude/rules/abonnements-formules.md:23` : « Comptabilité » : inchangé.
- `.claude/rules/abonnements-formules.md:24` : « Chiffres clés » et « Trésorerie », ce qui reste dans le forfait : inchangé.
- `.claude/rules/abonnements-formules.md:25` : « Lien ouvert le … » d'un devis : sans rapport.
- `.claude/rules/abonnements-formules.md:29` : suspension et résiliation sans retrait de fonction : inchangé.
- `.claude/rules/abonnements-formules.md:32` : liens entre les fonctions : aucun ne cite « Paiement par lien ».
- `.claude/rules/abonnements-formules.md:33` : factures en plus à 0,20 € HT chacune : inchangé ; même montant que la commission, à distinguer dans les écrans (point ouvert 16).
- `.claude/rules/abonnements-formules.md:34` : devis au-delà de 500 factures : inchangé.
- `.claude/rules/abonnements-formules.md:36` : établissements du forfait : inchangé.
- `.claude/rules/abonnements-formules.md:37` : comptes du forfait : inchangé (W29 l'a vérifiée et laissée aussi).
- `.claude/rules/abonnements-formules.md:39` : factures comptées : les factures de PILIQI, donc celle des commissions, n'y comptent pas ; inchangé.
- `.claude/rules/abonnements-formules.md:45` : fin du lien au retrait de « Votre comptable » : inchangé (la condition du cabinet suit, voir T5).
- `.claude/rules/abonnements-formules.md:46` : reprise de « Votre comptable » : inchangé.
- `.claude/rules/abonnements-formules.md:51` : année payée et comptes ou établissements en plus : inchangé.
- `.claude/rules/abonnements-formules.md:56` : « Stockage » : inchangé.
- `.claude/rules/abonnements-formules.md:57` : ce qui ne sert pas à une société : aucune règle ne grise le paiement par lien.
- `.claude/rules/abonnements.md:19` : accord de l'éditeur sur le prestataire d'encaissement (Stripe) : inchangé.
- `.claude/rules/abonnements.md:29` : mois facturé : inchangé.
- `.claude/rules/abonnements.md:30` : jours du mois et plafond : inchangé.
- `.claude/rules/abonnements.md:31` : suspension sans faute : inchangé.
- `.claude/rules/abonnements.md:36` : lecture de l'abonnement par l'administrateur : inchangé.
- `.claude/rules/abonnements.md:41` : titre « Factures de PILIQI ».
- `.claude/rules/abonnements.md:42` : l'éditeur émet les factures de PILIQI en son nom : vaut pour la facture des commissions.
- `.claude/rules/abonnements.md:46` : arrondi d'une ligne : inchangé.
- `.claude/rules/abonnements.md:64` : renvois des gestes de l'abonnement : inchangé.
- `.claude/rules/abonnements.md:74` : résiliation : inchangé.
- `.claude/rules/abonnements.md:81` : réactivation : inchangé.
- `.claude/rules/abonnements.md:97` : renvoi vers `abonnements-formules.md` : inchangé.
- `.claude/rules/integrations-et-paiement-en-ligne.md:10` : titre du fichier.
- `.claude/rules/integrations-et-paiement-en-ligne.md:17` : moyens de paiement : inchangé.
- `.claude/rules/integrations-et-paiement-en-ligne.md:19` : Stripe.js : inchangé.
- `.claude/rules/integrations-et-paiement-en-ligne.md:23` : compte Stripe de la société et unicité de son identifiant : inchangé.
- `.claude/rules/integrations-et-paiement-en-ligne.md:25` : nom légal lu à la connexion : inchangé.
- `.claude/rules/integrations-et-paiement-en-ligne.md:26` : ce que PILIQI garde d'un compte connecté : inchangé.
- `.claude/rules/integrations-et-paiement-en-ligne.md:27` : états du compte : inchangé.
- `.claude/rules/integrations-et-paiement-en-ligne.md:28` : coupure et quinze mois : inchangé.
- `.claude/rules/integrations-et-paiement-en-ligne.md:29` : paiement enregistré dans l'établissement : inchangé.
- `.claude/rules/integrations-et-paiement-en-ligne.md:32` : titre « Le lien de paiement ».
- `.claude/rules/integrations-et-paiement-en-ligne.md:33` : conditions d'un lien : aucune fonction n'y est nommée ; inchangé.
- `.claude/rules/integrations-et-paiement-en-ligne.md:37` : page du lien : le client ne voit jamais la commission ; inchangé.
- `.claude/rules/integrations-et-paiement-en-ligne.md:40` : carte seule : inchangé.
- `.claude/rules/integrations-et-paiement-en-ligne.md:41` : enregistrement du paiement : inchangé.
- `.claude/rules/integrations-et-paiement-en-ligne.md:43` : trop-perçu : la commission est fixe par paiement ; inchangé.
- `.claude/rules/integrations-et-paiement-en-ligne.md:46` : « Contre-passer » : inchangé.
- `.claude/rules/integrations-et-paiement-en-ligne.md:49` : le lien ne propose que le restant dû, « ni frais de paiement » : la commission ne s'ajoute jamais au client (CMF, L. 112-12) ; inchangé.
- `.claude/rules/integrations-et-paiement-en-ligne.md:51` : société suspendue : aucun paiement, donc aucune commission ; inchangé.
- `.claude/rules/integrations-et-paiement-en-ligne.md:54` : cabinet lié et expert-comptable déclaré : ils lisent le versement affecté, commission comprise ; inchangé.
- `.claude/rules/integrations-et-paiement-en-ligne.md:61` : page publique d'un lien : inchangé.
- `.claude/rules/integrations-et-paiement-en-ligne.md:65` : procédure d'une violation : inchangé.
- `.claude/rules/integrations-et-paiement-en-ligne.md:66` : versements à affecter « sans le client ni la facture » : inchangé, et même règle pour la table des commissions.
- `.claude/rules/integrations-et-paiement-en-ligne.md:67` : page « Intégrations » : inchangé.
- `.claude/rules/integrations-et-paiement-en-ligne.md:69` : connexion au retour de Stripe : inchangé.
- `.claude/rules/paiements-et-avoirs.md:20` : paiement en ligne au-delà du restant dû : inchangé.
- `.claude/rules/paiements-et-avoirs.md:32` : titre « Paiement en ligne (étape 11) ».
- `.claude/rules/paiements-et-avoirs.md:35` : contestation : le sort de la commission se dit dans `integrations-et-paiement-en-ligne.md:45`.
- `.claude/rules/paiements-et-avoirs.md:55` : contre-passation d'un paiement en ligne : inchangé.
- `.claude/rules/paiements-et-avoirs.md:61` : PILIQI ne rembourse rien lui-même : inchangé.
- `.claude/rules/administration-de-l-editeur.md:32` : forfait propre d'une société : inchangé.
- `.claude/rules/administration-de-l-editeur.md:58` : suspension par l'éditeur : inchangé.
- `.claude/rules/administration-de-l-editeur.md:98` : liste des sociétés à prévenir d'une violation : inchangé.
- `.claude/rules/cabinets.md:15` : « Votre comptable » du client : c'est précisément ce que paie le client qui remplit la condition ; inchangé.
- `.claude/rules/cabinets.md:26` : fiche client tapée pour un client qui n'est pas sur PILIQI : existe déjà.
- `.claude/rules/cabinets.md:46` : invitation « En attente » : inchangé (voir `cabinets.md:52`).
- `.claude/rules/cabinets.md:48` : page de l'invitation : le client choisit ses fonctions ; inchangé.
- `.claude/rules/cabinets.md:54` : demande de rattachement sans « Votre comptable » : inchangé.
- `.claude/rules/cabinets.md:55` : désignation d'un cabinet : inchangé.
- `.claude/rules/cabinets.md:63` : partage de la banque : sans rapport.
- `.claude/rules/cabinets.md:66` : auteur « votre comptable » : sans rapport.
- `.claude/rules/cabinets.md:74` : déclaration de l'expert-comptable : inchangé.
- `.claude/rules/cabinet-hors-des-etablissements.md:40` : dossiers non liés : existent déjà.
- `.claude/rules/equipe-du-cabinet.md:60` : dossier non lié créé sans lire les sociétés : existe déjà.
- `.claude/rules/equipe-du-cabinet.md:61` : états d'un dossier : inchangé.
- `.claude/rules/equipe-du-cabinet.md:67` : honoraires de la lettre de mission : sans rapport.
- `.claude/rules/equipe-du-cabinet.md:69` : lettre signée hors de PILIQI par un client qui n'y est pas : existe déjà.
- `.claude/rules/missions-du-cabinet.md:18` : paie et juridique d'un dossier non lié : existent déjà.
- `.claude/rules/methodes-du-cabinet.md:21` : affectation dans un dossier non lié : sans rapport.
- `.claude/rules/production-comptable-du-cabinet.md:16` : comptabilité d'un client non lié : existe déjà.
- `.claude/rules/production-comptable-du-cabinet.md:23` : « Tenue par mon cabinet » : sans rapport.
- `.claude/rules/facture-electronique.md:28` : réception d'autres plateformes pour les dossiers non liés : existe déjà.
- `.claude/rules/facture-electronique.md:45` : « Importer en charge » : inchangé.
- `.claude/rules/facture-electronique.md:124` : « Charges » : inchangé.
- `.claude/rules/isolation-cabinets.md:83` : question du comptable dans un établissement : sans rapport.
- `.claude/rules/isolation-et-lectures.md:96` : contrôle d'une unicité voulue : inchangé (voir `isolation-et-lectures.md:91`).
- `.claude/rules/isolation-et-lectures.md:98` : liens secrets : inchangé.
- `.claude/rules/vitesse-et-tables-de-totaux.md:83` : paiements en ligne dans `totaux_encaissements_jour` : la commission n'est pas un encaissement ; inchangé.
- `.claude/rules/vitesse-et-tables-de-totaux.md:84` : `comptes_paiement_en_ligne` : inchangé.
- `.claude/rules/vitesse-et-tables-de-totaux.md:85` : `paiements_en_ligne_a_verser` : inchangé.
- `.claude/rules/vitesse-et-tables-de-totaux.md:86` : section « Paiement en ligne » d'une facture : inchangé.
- `.claude/rules/vitesse-et-tables-de-totaux.md:87` : versements à affecter : inchangé.
- `.claude/rules/vitesse-et-tables-de-totaux.md:88` : notification rangée puis traitée en tâche de fond : inchangé.
- `.claude/rules/vitesse-et-tables-de-totaux.md:91` : établissements comptés et montant prévu : inchangé.
- `.claude/rules/vitesse-et-tables-de-totaux.md:92` : `factures_editeur` : la facture des commissions y est une ligne de plus ; inchangé.
- `.claude/rules/vitesse-et-tables-de-totaux.md:93` : notification du prestataire d'encaissement : inchangé.
- `.claude/rules/tables-de-la-base.md:94` : corps d'une notification jamais gardé : inchangé.
- `.claude/rules/comptabilite.md:12` : fonction « Comptabilité » : inchangé.
- `.claude/rules/comptabilite.md:13` : export du cabinet : inchangé.
- `.claude/rules/comptabilite.md:17` : « Tenue par mon cabinet » : inchangé.
- `.claude/rules/comptabilite.md:43` : écriture d'un paiement `5118` : le paiement s'enregistre entier ; inchangé.
- `.claude/rules/comptabilite.md:62` : remboursement par `5118` : inchangé.
- `.claude/rules/comptabilite.md:67` : compte `5118` : inchangé.
- `.claude/rules/comptabilite-cloture-banque-et-tresorerie.md:50` : « Trésorerie » : inchangé.
- `.claude/rules/charges-et-tva.md:57` : charges renvoyées par le comptable : sans rapport.
- `.claude/rules/charges-et-tva.md:80` : taxe de séjour au forfait : « forfait » dans un autre sens.
- `.claude/rules/charges-et-tva.md:94` : fonction « Charges » : inchangé.
- `.claude/rules/conservation-et-effacements.md:47` : notifications de Stripe gardées un an : inchangé.
- `.claude/rules/donnees-personnelles.md:42` : avis d'une violation aux sociétés connectées : inchangé.
- `.claude/rules/emails-audit-fichiers.md:16` : reçu après un paiement en ligne : inchangé.
- `.claude/rules/emails-audit-fichiers.md:26` : PDF du reçu : inchangé.
- `.claude/rules/securite-du-code.md:18` : adresses qui reçoivent les avis signés : inchangé.
- `.claude/rules/securite-du-code.md:41` : pièces de l'éditeur chiffrées : la facture des commissions en est une ; inchangé.
- `.claude/rules/securite-du-code.md:48` : témoin `Lax` : sans rapport.
- `.claude/rules/connexion-et-securite.md:31` : témoin de session et retour de Stripe : sans rapport.
- `.claude/rules/connexion-et-securite.md:43` : double authentification pour le compte Stripe : inchangé.
- `.claude/rules/connexion-et-securite.md:44` : double authentification des gestes de l'abonnement : inchangé tant qu'un cabinet a une facture à régler.
- `.claude/rules/connexion-et-securite.md:51` : alerte du compte Stripe : inchangé.
- `.claude/rules/comptes-et-equipe.md:101` : gestes réservés de l'abonnement : inchangé tant qu'un cabinet a une facture à régler.
- `.claude/rules/demandes-repetees.md:14` : jeton d'un paiement en ligne : inchangé.
- `.claude/rules/demandes-repetees.md:31` : gestes du paiement en ligne : inchangé.
- `.claude/rules/demandes-repetees.md:32` : jetons des gestes de l'abonnement : inchangé.
- `.claude/rules/ecrans.md:41` : traceurs de Stripe : sans rapport.
- `.claude/rules/ecrans.md:44` : traceurs de Stripe : sans rapport.
- `.claude/rules/ecrans.md:55` : Stripe.js : sans rapport.
- `.claude/rules/ecrans.md:56` : politique de contenu : sans rapport.
- `.claude/rules/ecrans.md:58` : politique de contenu de la page du lien : sans rapport.
- `.claude/rules/ecrans.md:66` : pages ouvertes par un lien : sans rapport.
- `.claude/rules/ecrans.md:104` : « Questions de votre comptable » : sans rapport.
- `.claude/rules/tableau-de-bord.md:58` : entrées du paiement par lien de l'« À faire » : inchangé.
- `.claude/rules/tableau-de-bord.md:84` : fonction « Chiffres clés » : inchangé.
- `.claude/rules/place-des-documents.md:8` : renvoi vers `abonnements-formules.md` : inchangé.
- `.claude/rules/place-des-documents.md:12` : place comprise et « Stockage » : inchangé.
- `.claude/rules/place-des-documents.md:14` : factures de PILIQI hors de la place : inchangé.
- `.claude/rules/place-des-documents.md:20` : 1 Go du forfait : inchangé.
- `.claude/rules/place-des-documents.md:24` : retrait d'une fonction : inchangé.
- `.claude/rules/societe-et-etablissements.md:55` : renvoi vers « Abonnements » : inchangé.
- `.claude/rules/societe-et-etablissements.md:96` : établissement compris du forfait : inchangé.
- `.claude/rules/activites-et-limites.md:36` : « Devis en ligne » : inchangé.
- `.claude/rules/nouveau-piliqi.md:41` : fonctions écartées : seul le paiement par lien est retenu ; inchangé.
- `.claude/rules/outillage.md:55` : « Commission européenne » : sans rapport.
- `.claude/rules/lois-a-relire.md:29` : S014, articles du CIBS : inchangé.
- `.claude/rules/lois-a-relire.md:47` : « commission de la copie privée » : sans rapport.
- `.claude/rules/lois-a-relire.md:50` : « Remise de fidélité : dans le forfait » : sans rapport.
- `.claude/rules/achats-et-stock.md:113` : commande au fournisseur : sans rapport.
- `.claude/rules/api-et-webhooks.md:16` : API refusée : sans rapport.
- `.claude/rules/caisse-et-clotures.md:44` : paiement en ligne hors des caisses : inchangé.
- `.claude/rules/caisse-et-clotures.md:46` : après la clôture manuelle : sans rapport.
- `.claude/rules/caisse-et-clotures.md:58` : encaissements par mode : inchangé.
- `.claude/rules/caisse-et-clotures.md:119` : paiement noté hors de la caisse : sans rapport à W30 (W29 la touche).
- `.claude/rules/catalogue.md:48` : « forfait » dans un autre sens : sans rapport.
- `.claude/rules/catalogue.md:83` : « forfait » dans un autre sens : sans rapport.
- `.claude/rules/declaration-de-tva.md:22` : sans rapport.
- `.claude/rules/declaration-de-tva.md:32` : sans rapport.
- `.claude/rules/developpement.md:57` : sans rapport.
- `.claude/rules/devis.md:51` : sans rapport.
- `.claude/rules/devis.md:73` : sans rapport.
- `.claude/rules/documents-de-vente.md:116` : sans rapport.
- `.claude/rules/documents-de-vente.md:135` : sans rapport.
- `.claude/rules/echanges-cabinet-client.md:18` : « Votre comptable » côté échanges : inchangé.
- `.claude/rules/echanges-cabinet-client.md:26` : « Votre comptable » côté échanges : inchangé.
- `.claude/rules/guichet-unique-oss.md:34` : sans rapport.
- `.claude/rules/guichet-unique-oss.md:90` : sans rapport.
- `.claude/rules/guichet-unique-oss.md:103` : sans rapport.
- `.claude/rules/hebergement-chantiers-location.md:36` : « forfait » dans un autre sens : sans rapport.
- `.claude/rules/livre-de-police-et-occasion.md:69` : sans rapport.
- `.claude/rules/livre-de-police-et-occasion.md:75` : sans rapport.
- `.claude/rules/prix-et-tva.md:142` : sans rapport.
- `.claude/rules/prorata-et-credit-de-tva.md:22` : sans rapport.
- `.claude/rules/prorata-et-credit-de-tva.md:45` : sans rapport.
- `.claude/rules/regime-micro-et-reel.md:12` : sans rapport.
- `.claude/rules/regime-micro-et-reel.md:29` : sans rapport.
- `.claude/rules/tva-sur-la-marge.md:22` : sans rapport.
- `.claude/rules/tva-sur-la-marge.md:35` : sans rapport.
- `.claude/rules/production-comptable-du-cabinet.md:30` : prélèvement des honoraires hors de PILIQI : inchangé ; le paiement des honoraires par un lien suit `cabinets.md:101`.
- `.claude/rules/connexion-et-securite.md:52` : alerte au propriétaire quand le moyen de paiement change : inchangé.
- `.claude/rules/inscription-et-verification.md:38` : invitation acceptée d'un cabinet vérifié pour un SIREN libre : inchangé ; elle sert à définir « invité » (point ouvert 5).
- `.claude/rules/integrations-et-paiement-en-ligne.md:14` : titre « Décisions de l'éditeur ».
- `.claude/rules/integrations-et-paiement-en-ligne.md:35` : un lien ouvert par facture, son secret : inchangé.
- `.claude/rules/integrations-et-paiement-en-ligne.md:36` : durée et fermeture du lien : inchangé.
- `.claude/rules/integrations-et-paiement-en-ligne.md:38` : titre « Le passage et la confirmation ».
- `.claude/rules/integrations-et-paiement-en-ligne.md:44` : titre « Après le paiement ».
- `.claude/rules/integrations-et-paiement-en-ligne.md:50` : e-mails aux comptes de la société : inchangé.
- `.claude/rules/integrations-et-paiement-en-ligne.md:53` : « Couper le compte » pendant la suspension : inchangé.
- `.claude/rules/integrations-et-paiement-en-ligne.md:55` : connecteurs et API refusés : inchangé.
- `.claude/rules/integrations-et-paiement-en-ligne.md:57` : titre « Lectures permises hors portée ».
- `.claude/rules/integrations-et-paiement-en-ligne.md:59` : phrase d'en-tête des lectures : inchangé.
- `.claude/rules/integrations-et-paiement-en-ligne.md:63` : passage à la page du prestataire : inchangé.
- `.claude/rules/abonnements.md:13` : titre du fichier.
- `.claude/rules/abonnements.md:17` : titre « Décisions de l'éditeur ».
- `.claude/rules/abonnements.md:22` : titre « Abonnement ».
- `.claude/rules/abonnements.md:26` : titre « Jour compté ».
- `.claude/rules/abonnements.md:27` : jour compté d'un établissement en plus : inchangé (établissements d'un cabinet gratuit : point ouvert 4).
- `.claude/rules/abonnements.md:35` : titre « Qui voit quoi ».
- `.claude/rules/abonnements.md:39` : « À faire » de l'abonnement : inchangé.
- `.claude/rules/abonnements.md:47` : numéro des factures de PILIQI : la facture des commissions suit la même série ; inchangé.
- `.claude/rules/abonnements.md:57` : titre « Paiement ».
- `.claude/rules/abonnements.md:59` : PILIQI ne garde ni IBAN ni carte : inchangé.
- `.claude/rules/abonnements.md:62` : après un rejet : inchangé.
- `.claude/rules/abonnements.md:67` : titre « Impayé ».
- `.claude/rules/abonnements.md:69` : pénalités et indemnité : inchangé.
- `.claude/rules/abonnements.md:70` : levée de la suspension pour impayé : inchangé.
- `.claude/rules/abonnements.md:71` : bandeau de la suspension pour impayé : inchangé.
- `.claude/rules/abonnements.md:72` : résolution après trois mois : inchangé.
- `.claude/rules/abonnements.md:73` : fin d'un abonnement par l'éditeur : inchangé.
- `.claude/rules/abonnements.md:75` : e-mails de l'abonnement : inchangé.
- `.claude/rules/abonnements.md:77` : titre « Résiliation, réactivation et prix ».
- `.claude/rules/abonnements.md:78` : résiliation : inchangé.
- `.claude/rules/abonnements.md:79` : rétractation et reconduction : inchangé.
- `.claude/rules/abonnements.md:80` : réception après la résiliation : inchangé.
- `.claude/rules/abonnements.md:83` : export et départ : inchangé.
- `.claude/rules/abonnements.md:87` : titre « Lectures permises hors portée ».
- `.claude/rules/abonnements.md:89` : phrase d'en-tête des lectures : inchangé.
- `.claude/rules/abonnements.md:98` : place des documents : inchangé.
- `.claude/rules/abonnements-formules.md:17` : titre « Décisions de l'éditeur ».
- `.claude/rules/abonnements-formules.md:22` : « TVA en temps réel » : inchangé.
- `.claude/rules/abonnements-formules.md:38` : comptes comptés : inchangé.
- `.claude/rules/abonnements-formules.md:40` : compte des factures : inchangé.
- `.claude/rules/abonnements-formules.md:41` : alertes du nombre de factures : inchangé.
- `.claude/rules/abonnements-formules.md:43` : changer les fonctions et les options : les gestes ne changent pas ; « Paiement par lien » n'est plus un choix.
- `.claude/rules/abonnements-formules.md:49` : passer à l'année : inchangé.
- `.claude/rules/abonnements-formules.md:52` : rien remboursé à l'année : inchangé.
- `.claude/rules/comptes-et-equipe.md:99` : connexion du compte Stripe au propriétaire : inchangé ; W29 la touche (liens créés par qui encaisse).
- `.claude/rules/paiements-et-avoirs.md:31` : paiement en ligne au nom de l'établissement, sans vendeur : inchangé ; W29 la touche.
- `.claude/rules/production-comptable-du-cabinet.md:28` : honoraires à facturer : inchangé ; W29 la touche (qui facture).
- `.claude/rules/cabinets.md:25` : qui facture dans un cabinet : W29 la touche (A8) ; W30 n'y change rien, la commission suivant le paiement par lien et non la personne qui facture.

## Lignes communes avec W29

- `.claude/rules/integrations-et-paiement-en-ligne.md:34` (A) : W30 y retire la condition de la fonction ; W29 y change qui crée le lien.
- `.claude/rules/abonnements-formules.md:20` (A) : W29 l'a vérifiée et laissée, W30 la touche.
- `.claude/rules/cabinets.md:100` (A) : W29 l'a vérifiée et laissée, W30 la touche.
- `.claude/rules/abonnements.md:34` (C) : W29 l'a vérifiée et laissée, W30 la touche.
- `.claude/rules/caisse-et-clotures.md:119` : W29 la touche, W30 la laisse.
- `.claude/rules/comptes-et-equipe.md:99` : W29 la touche, W30 la laisse.
- `.claude/rules/paiements-et-avoirs.md:31` : W29 la touche, W30 la laisse.
- `.claude/rules/production-comptable-du-cabinet.md:28` : W29 la touche, W30 la laisse.
- `.claude/rules/cabinets.md:25` : W29 la touche, W30 la laisse.
- `CLAUDE.md:107` (rappel sur la vente du propriétaire) : W29 seulement ; W30 n'ajoute un rappel au sommaire que si l'éditeur veut que la commission vaille partout.

## À ajouter, sans ligne existante

- Une règle de la commission : ce qu'est un paiement (paiement réussi par un lien, payé par carte, Apple Pay ou Google Pay compris), son montant daté, qui la paie, comment elle se prend, son sort au remboursement et à la contestation, sa facture et sa TVA (`integrations-et-paiement-en-ligne.md` et `abonnements.md`).
- La table des commissions : fiche de création (`tables-de-la-base.md`), niveau, clés composées, unicité de l'identifiant du paiement, sécurité au niveau des lignes, droits du rôle de PILIQI, index, contrôle de chaque nuit, `app:verifier-isolation`, tests (isolation, concurrence, navigateur).
- L'écran des commissions de l'éditeur (`administration-de-l-editeur.md`) : liste, filtres, totaux par société, par mois et en tout ; qui le lit ; journal de l'éditeur ; image à faire accepter (point 8 du protocole).
- La gratuité du cabinet : sa condition, ce qu'elle comprend, sa perte et sa reprise, l'écran « Abonnement » du cabinet (image à faire accepter).
- `lois-a-relire.md` : TVA de la commission (CGI, art. 259, 1°, 294 et 296 ; facture récapitulative, art. 289) ; CMF, L. 112-12 (rien n'est ajouté au montant du client) ; ordonnance n° 45-2138, art. 24, et code de déontologie avec la gratuité (W28-1).

## Hors du périmètre

- « Paiement par lien » se lit aussi 110 fois dans 60 fichiers du plan (`plan-parties`) et 474 fois dans 122 fichiers de `maquette/maquette-et-cahier` (texte brut, `grep -o`) ; le relevé du cahier, du plan et de l'étude W28 est `releve-cahier-plan-etude.md`, celui des écrans `releve-ecrans.md`, la recherche des textes `recherche.md`, dans ce même dossier.

## Points ouverts

Les cinq premiers empêchent d'écrire les règles ; le sixième touche la légalité de la condition ; aucun n'est tranché ici.

1. **Champ de la commission.** « Pour le comptable pour les clients dehors piliqi » et « 0,20 € HT pour tout le monde » se recouvrent sauf sur un cas : les honoraires qu'un client abonné paie à son cabinet par un lien. Sens retenu : tout paiement réussi par Stripe, de toute société, cabinet compris. Un cabinet n'encaisse jamais pour le compte d'un client (`recherche.md`, § 5.5).
2. **Façon de la prendre et de la facturer.** Retenue par Stripe à chaque paiement (`application_fee_amount`) puis facture mensuelle de PILIQI déjà réglée, ou facture mensuelle prélevée comme l'abonnement. Avec la retenue : montant en centimes entiers, TTC ou HT (0,24 € à 20 %, 0,217 € à 8,5 %, 0,20 € sans TVA), territoire de la TVA (siège ou établissement du paiement), place de PILIQI vis-à-vis des services de paiement (CMF, L. 314-1 et L. 521-2), clause des conditions de Stripe Connect, et suivi par les événements `application_fee.*` du compte de plateforme ou par ceux des paiements des comptes connectés. Ligne de la facture du mois ou facture à part ; facture d'un cabinet gratuit qui n'a pas d'abonnement.
3. **Perte de la condition.** Que devient un cabinet qui n'a plus aucun client qui la remplit (client résilié, « Votre comptable » retirée, lien fini) : délai, accès réduit ou abonnement payant, rien effacé ; et un impayé de commissions chez un cabinet gratuit.
4. **Cabinet nouveau.** Avant sa vérification il ne peut inviter personne, et après, tant qu'aucun client invité n'est abonné : ce qu'il a, ce qu'il paie, ce que montre l'écran « Votre abonnement commence ». Ce que comprend « tout gratuit » : notes de frais, établissements, comptes et place sans limite ou non.
5. **La condition elle-même.** « Invité » : invitation d'un SIREN libre acceptée, demande de rattachement acceptée, désignation par la société, déclaration rattachée ? « Abonné » : lien actif avec « Votre comptable », ou facture payée ; un client suspendu ou résilié compte-t-il ? Ce que le cabinet en voit (jamais lequel, jamais son paiement : `abonnements.md:38`) ; lectures nouvelles (`abonnements.md:92`, `isolation-cabinets.md:33`).
6. **Déontologie de la condition.** La gratuité liée aux clients qu'un cabinet invite touche les honoraires « exclusifs de toute rémunération indirecte d'un tiers » (ordonnance n° 45-2138, art. 24) ; question à l'Ordre proposée par `recherche.md`, § 5.4.
7. **Paiement remboursé ou contesté.** La commission se rend-elle (Stripe ne rend pas de lui-même un frais de plateforme, `refund_application_fee`) ? Remboursement total ou partiel, fait par la société dans son tableau de bord Stripe ; litige gagné ; geste à deux de l'éditeur ?
8. **Plafond.** 79 € gardé : il ne joue plus qu'avec les huit fonctions ; exemples (`abonnements-formules.md:54`, `demonstration.md:40`) à refaire.
9. **Place d'un cabinet gratuit** (`place-des-documents.md:25`) et ses comptes et établissements.
10. **Espace de l'éditeur.** L'écran des commissions contredit `administration-de-l-editeur.md:46`, `:69`, `:97` et `vitesse-et-tables-de-totaux.md:96` : exception à écrire, totaux par index ou table de totaux.
11. **Table des commissions.** Niveau Société (lue par l'éditeur par exception) ou Éditeur ; unicité de l'identifiant du paiement Stripe dans la société, ou dans tout le logiciel (nouvelle unicité voulue : `CLAUDE.md:9`, `isolation-et-lectures.md:91`).
12. **Prix daté de la commission.** Table où il vit ; douze mois gardés après la validation ou non ; remise de 15 % à l'année ou non ; facturée chaque mois même à l'année ; annonce aux sociétés déjà abonnées et délai avant qu'elle s'applique.
13. **Conditions générales** et clause Connect (`abonnements-formules.md:53`, `integrations-et-paiement-en-ligne.md:21`).
14. **Données personnelles.** Le compte de plateforme reçoit de l'argent ; la table des commissions ne garde aucune donnée du payeur (`donnees-personnelles.md:39`).
15. **Charge et écriture chez la société.** Type et compte (`627` ou `6278`), TVA déductible, part du versement en `4711` en attendant la facture.
16. **Deux « 0,20 € HT ».** Les factures en plus coûtent aussi 0,20 € HT chacune (`abonnements-formules.md:33`) : les écrans et la bulle doivent les distinguer.
17. **Tailles.** `cabinets.md` à 529 caractères de la limite ; `lois-a-relire.md`, `vitesse-et-tables-de-totaux.md` et `tables-de-la-base.md` à moins de 2 600 : partage ou écriture ailleurs.
