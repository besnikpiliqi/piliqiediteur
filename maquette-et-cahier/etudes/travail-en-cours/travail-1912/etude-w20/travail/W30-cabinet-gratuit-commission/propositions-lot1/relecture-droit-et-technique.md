# Relecture adversariale du lot 1 de W30 : droit et technique

## Ce que j'ai relu

- `proposition.json` en entier : 135 entrées sur 30 fichiers. Je l'ai appliqué à HEAD (84734c3d), puis relu ligne par ligne contre les règles en vigueur.
- `questions-lot1.md` en entier.
- `proposition.md` n'est qu'une mise en forme du JSON : je ne l'ai pas relu en détail.
- `plan-lot1.json` : j'ai vérifié sa forme (134 éléments) et ses seules mentions de `payment_intent`, qui sont `payment_intent_data`. Je ne l'ai pas relu en détail.
- Je n'ai rien corrigé.

Les numéros de ligne renvoient aux fichiers **après application** de la proposition. `commission-paiement-en-ligne.md` est l'entrée 75 de `proposition.json` (fichier nouveau).

**Verdict** : 4 défauts bloquants (B1 à B4) et 14 non bloquants (N1 à N14). **ok = faux.**

## 1. Contrôles mécaniques (tous réussis)

- Chaque « avant » est identique à la ligne de HEAD, et aucune ligne n'est visée deux fois.
- Chaque fichier reste sous 40 000 caractères après application :

  | Fichier | Caractères |
  |---|---|
  | `cabinets.md` | 39 452 |
  | `lois-a-relire.md` | 39 657 |
  | `vitesse-et-tables-de-totaux.md` | 39 337 |
  | `tables-de-la-base.md` | 38 307 |
  | `integrations-et-paiement-en-ligne.md` | 38 150 |
  | `abonnements.md` | 37 666 |
  | `abonnements-formules.md` | 37 070 |
  | `commission-paiement-en-ligne.md` | 20 385 |
  | `lois-a-relire-suite.md` | 3 863 |

- Chaque nouveau fichier a sa ligne au tableau de `CLAUDE.md` et sa clé `paths`. `lois-a-relire.md` n'est pas partagé ; ses nouveaux éléments vont dans `lois-a-relire-suite.md`.
- Aucune adresse e-mail ni aucun identifiant de modèle.
- Aucun ancien texte ne reste : « neuf fonctions », « page dédiée », « abonnement à part », « trois mois offerts », les 20 € de « Paiement par lien ». « neuf » devient bien « huit ».
- L'exemple du plafond est juste : 77,00 + 2,50 = 79,50 € ; plafonné à 78,00 € ; ligne de −1,50 €.
- Seul renvoi de question : QW30-1, qui est ouverte. Aucune date, aucune citation.

## 2. Sources relues

| Source | Où | Résultat |
|---|---|---|
| BOI-TVA-GEO-20-40, § 130 et § 230 | bofip.impots.gouv.fr (`dl/b-geo40`) | Conforme. Le lieu est celui du preneur. Il n'y a pas de TVA nationale quand le preneur est en Guyane ou à Mayotte. L'art. 283-2 ne joue pas entre la métropole et la Guadeloupe, la Martinique ou La Réunion, donc l'éditeur facture 8,5 %. |
| BOI-TVA-CHAMP-20-10, remarque 3 | bofip.impots.gouv.fr (`dl/b-champ`) | Conforme : pas de TVA à Saint-Martin, à Saint-Barthélemy ni à Saint-Pierre-et-Miquelon. |
| BOI-TVA-BASE-20-20 (exigibilité des services) | bofip.impots.gouv.fr (`dl/b-exig`) | Conforme : la TVA est exigible à l'encaissement (CGI, art. 269, 2, c). |
| BOI-TVA-DECLA-30-20-10-40, § 80 à 110 | bofip.impots.gouv.fr (`dl/b-period`) | Conforme. La facture périodique est émise au plus tard à la fin du mois, et son établissement matériel est admis quelques jours après. Elle ne réunit que des opérations exigibles dans le même mois civil. |
| BOI-TVA-DECLA-30-20-20-10, § 290 à 330 | bofip.impots.gouv.fr (`dl/b-mentions`) | Conforme : total HT et taxe par taux, taux légal appliqué au prix HT (CGI, ann. II, art. 242 nonies A, I, 11°). Le § 310 rappelle que la TVA mentionnée sur une facture est due du seul fait de cette mention (CGI, art. 283, 3) ; voir B2. |
| Spécifications externes de la facturation électronique, paquet v3.3, annexe 7 « Règles de gestion » V2.0, règle BR-CO-17 | impots.gouv.fr (`dl/annexe7-…`) | Conforme : la TVA de chaque taux est la base multipliée par le taux, arrondie à deux décimales. La tolérance d'un centime de G1.53 ne vaut que pour l'e-reporting. |
| C. conso., L. 121-4, 19°, et L. 121-5 | DILA, base LEGI (Légifrance refuse les accès automatisés) | Conforme : le « gratuit » trompeur est aussi interdit entre professionnels. |
| Ordonnance n° 45-2138, art. 22 et 24 ; décret n° 2012-432, art. 145, 146 et 155 à 157 | DILA, base LEGI | Lu. Le risque principal est l'art. 24 de l'ordonnance (voir N5). |
| Plan comptable général 2026 : `627`, `6278`, `6511`, `44566`, `471` à `473`, `4091` | ANC (`dl/pcg2026.txt`) | Les intitulés existent. `4711` est une subdivision de `471` (comptes d'attente). |
| Directive (UE) 2015/2366, art. 3, j) | EUR-Lex (`dl/psd2.txt`) | Conforme : exclusion du prestataire technique qui n'entre jamais en possession des fonds. |
| CJUE, C-607/14, Bookit | EUR-Lex (`dl/bookit2.txt`) | Le traitement d'un paiement par carte n'entre pas dans l'exonération de l'art. 135, § 1, d). La proposition ne le reprend pas (voir N4). |
| CGI, art. 259, 283, 289, 294 et 296 (texte même) | **Non relus.** Les copies de Légifrance (`dl/lf-*.html`) sont des pages de contrôle d'accès. | Leur contenu est confirmé indirectement par les BOFiP ci-dessus. Le texte même reste à relire au lot (W30-2 et W30-4). |
| CIBS, art. L. 211-92 | **Non relu.** Il ne figure pas dans les copies. | La mention est déjà celle de `documents-de-vente.md`. À relire au lot (W30-4). |
| CMF, L. 314-1 et L. 521-2 | **Non relus.** Les copies `dl/cmf-*.txt` sont des pages de refus de 777 octets. | Reste à relire au lot (W30-7). Je n'en tire aucun défaut. |
| Stripe : objets ApplicationFee et Charge, frais sur paiement direct, `application_fee.created` | docs.stripe.com | L'ApplicationFee porte `charge` (`ch_…`) et `account`. La Charge porte `payment_intent`. La session porte `payment_intent`. Voir B1. |
| Stripe : remboursement et litige | docs.stripe.com | Les frais de la plateforme ne sont jamais rendus d'office ; on les rembourse par `/v1/application_fees/{id}/refunds`. Conforme à « Remboursement et contestation ». |
| Stripe : portée des événements `application_fee.*` | docs.stripe.com | Ce sont des événements du compte de la plateforme : point de réception distinct, avec son propre secret (voir N7). |
| Stripe : requêtes idempotentes (API v1) | docs.stripe.com/api/idempotent_requests | La première réponse est gardée, une erreur 500 comprise, et rejouée. Les clés sont retirées au bout d'au moins 24 h ; une clé reprise ensuite crée une demande neuve. Voir B3. |

## 3. Défauts bloquants

### B1. La clé qui relie un paiement à sa commission chez Stripe n'est pas définie : un même paiement peut être facturé deux fois

**Où** : `commission-paiement-en-ligne.md`, l. 21 (« Naissance »), l. 29 (« Tables »), l. 31 (« Rapprochement ») ; `vitesse-et-tables-de-totaux.md`, l. 88.

**Le défaut.** La commission est unique sur (societe_id, « référence Stripe du paiement »), mais le texte ne dit pas quel identifiant c'est. Les deux sources de la commission ne portent pas le même :

- `checkout.session.completed` donne la session (`cs_…`) et son `payment_intent` (`pi_…`) ;
- l'ApplicationFee, que lisent `application_fee.created` et le rapprochement, ne porte que `charge` (`ch_…`) et `account`.

**Ce qui se passe.**

1. La commission naît de la session, avec `pi_…` ou `cs_…`, et un identifiant Stripe de commission vide.
2. La nuit, le rapprochement lit l'ApplicationFee et ne trouve rien par `ch_…`.
3. Il applique « une commission manquante se crée ». Aucune unicité ne l'en empêche : la première ligne n'a pas encore de `fee_…`.
4. Le paiement est facturé deux fois.

De son côté, `application_fee.created` ne retrouve jamais la commission (« une référence inconnue s'ignore »). Enfin, la ligne créée par le rapprochement n'a pas de règle pour retrouver son passage ni son établissement.

**Correction.** Ne pas lire `latest_charge` avant la transaction : `vitesse-et-tables-de-totaux.md`, l. 88, veut que l'écriture du paiement ne dépende jamais d'un appel au prestataire. Il faut inverser le sens de la recherche :

- **Naissance.** La commission naît avec le `payment_intent` déjà présent dans l'événement de la session. Elle porte aussi l'identifiant du compte connecté. Elle est unique sur (societe_id, payment_intent) et sur (etablissement_id, paiement_en_ligne_id) : une seule commission par passage.
- **Côté commission Stripe.** `application_fee.created` et le rapprochement lisent la Charge sur le compte connecté (en-tête `Stripe-Account`), prennent son `payment_intent` et cherchent la commission sur (societe_id, payment_intent). Ils complètent alors l'identifiant de la charge et celui de la commission.
- **Commission introuvable.** Le rapprochement cherche le passage par le `payment_intent`. S'il ne le trouve pas, il écrit à « À traiter » au lieu de créer une commission.
- **Tests à ajouter** :
  - la session puis le rapprochement donnent une seule commission ;
  - `application_fee.created` arrivée avant la session.

### B2. Après une hausse du prix ou du taux, la facture se dit payée pour plus que ce qui a été retenu

**Où** : `commission-paiement-en-ligne.md`, l. 22 (« Montant et retenue »), l. 24 et l. 35 (test « passage payé juste avant, facturé au jour du paiement »).

**Le défaut.** La somme retenue est fixée à la création de la session. La ligne, elle, se facture au prix HT et au taux du jour du paiement, et « un manque n'est jamais réclamé ». Pourtant la facture se dit payée (l. 24).

**Exemple.** Un passage est ouvert à 0,20 € HT. Le prix passe à 0,25 € HT avant que le client paie. Stripe retient 0,24 €, mais la ligne coûte 0,30 € TTC. Conséquences :

- la facture se dit payée pour un TTC qui n'a pas été encaissé ;
- la TVA mentionnée est due du seul fait de cette mention (CGI, art. 283, 3 ; BOI-TVA-DECLA-30-20-20-10, § 310) ;
- chez la société, le paiement « par la retenue » ne solde plus `4711`.

**Correction.**

- La ligne se facture au prix HT figé au passage, gardé sur le passage et sur la commission, et au taux du jour du paiement, que la loi impose.
- Si une hausse légale du taux porte le TTC au-delà de la somme retenue, la facture porte une remise HT. Cette remise se calcule au niveau de la facture, après le calcul de la TVA par taux, pour que son TTC ne dépasse jamais le total retenu.
- On peut aussi soumettre ce point à l'éditeur, puisqu'il touche un prix.
- Corriger le test.

### B3. Un trop retenu peut être rendu deux fois, ou une facture peut dire rendu ce qui ne l'a pas été

**Où** : `commission-paiement-en-ligne.md`, l. 24 (« Arrondi et trop retenu ») ; `demandes-repetees.md`, l. 31.

**Le défaut.** La règle prévoit une seule clé d'idempotence par facture et par commission, une nouvelle tentative chaque nuit pendant trente jours, et à chaque fois « au plus le reste », calculé par PILIQI. Or, d'après la documentation de Stripe (API v1) :

- pendant au moins 24 h, la clé rejoue la première réponse, même une erreur 500 : la tentative du lendemain peut relire la même erreur ;
- passé ce délai, la clé peut être retirée, et la reprendre crée une demande neuve.

Si le premier remboursement a réussi mais que sa réponse s'est perdue, la tentative suivante rembourse une seconde fois.

**Défaut lié.** La facture « dit … le trop retenu rendu » à son émission, alors qu'un remboursement en échec ne la retient pas. Une facture qui ne change plus pourrait donc dire rendu un remboursement qui n'a jamais eu lieu.

**Correction.**

- Avant chaque nouvelle tentative, relire la commission chez Stripe (`GET /v1/application_fees/{id}` : `amount_refunded` et `refunds`), noter ce qui est déjà rendu, puis ne rembourser que le reste.
- Prendre une clé par tentative : facture, commission et rang de la tentative.
- Sur la facture, écrire « trop retenu à rendre : [x] € », jamais « rendu ».
- Tests : réponse perdue puis nouvelle tentative, sans second remboursement ; erreur 500 rejouée.

### B4. Les remboursements du trop retenu et les virements de l'éditeur n'ont aucune table

**Où** : `commission-paiement-en-ligne.md`, l. 24 et l. 29 ; `conservation-et-effacements.md`, l. 48 ; `administration-de-l-editeur.md`, l. 30 et l. 91 ; `abonnements.md`, l. 85.

**Le défaut.** `conservation-et-effacements.md` garde dix ans « les remboursements de leur trop retenu ». La règle s'appuie aussi sur d'autres données, mais rien ne les range :

- le trop retenu de chaque facture ;
- chaque remboursement chez Stripe (`fr_…`, montant, date) ;
- les tentatives et la date du premier échec, qui fait courir les trente jours ;
- le reste dû, que reprend la phrase « [x] € … vous seront rendus » ;
- l'entrée « À traiter » ;
- le virement noté par deux opérateurs (montant, date, référence, opérateurs).

« Tables » ne prévoit qu'une « somme rendue » par commission, alors que `tables-de-la-base.md` exige la fiche de chaque table. Le lot qui code devrait donc inventer ces tables.

**Correction.** Ajouter deux tables de la société, un en-tête et ses mouvements :

- `trop_retenus_commissions` : une ligne par facture, avec trop retenu, rendu chez Stripe, rendu par virement, reste, date du premier échec, état et entrée « À traiter » ;
- `trop_retenus_mouvements` : une ligne par remboursement Stripe, par tentative en échec et par virement noté.

Chacune reçoit :

- ses clés composées (societe_id, …) vers `factures_editeur`, vers l'en-tête et vers `commissions_paiement_en_ligne` ;
- ses contraintes : jamais négatif, rendu au plus égal au trop retenu ;
- ses index, dont celui de la file « À traiter » ;
- sa sécurité au niveau des lignes, ses droits et ses déclencheurs ;
- son contrôle par `app:verifier-isolation` ;
- ses tests, concurrence comprise.

## 4. Défauts non bloquants

- **N1. Unicités et index manquants** (`commission-paiement-en-ligne.md`, l. 29 ; `tables-de-la-base.md`, l. 45, 62 et 100).
  - Il manque l'unicité (societe_id, id) de `commissions_mois` et l'unicité (etablissement_id, uuid) de `commissions_paiement_en_ligne`.
  - Il manque l'index de trois clés étrangères : (etablissement_id, paiement_en_ligne_id), (societe_id, etablissement_id) et (societe_id, facture_editeur_id). Aucun index existant ne commence par ces colonnes.
- **N2. Lecture par page sans départage** (l. 29 et l. 30 ; `tables-de-la-base.md`, l. 108). Il faut (mois, date, id) et (societe_id, mois, date, id), puisque plusieurs lignes partagent un même jour.
- **N3. Ce qui ne change plus** (l. 29 et l. 30 ; `tables-de-la-base.md`, l. 20 et 23).
  - Nommer les déclencheurs qui refusent de changer, après l'ajout, le prix HT, le taux, la somme retenue, les références, la date, le mois, l'établissement et le passage.
  - `facture_editeur_id` ne s'écrit qu'une fois, et l'état ne fait qu'avancer.
  - Ajouter le contrôle : un état « facturée » ou au-delà exige un `facture_editeur_id` non nul.
  - Pour la fonction `SECURITY DEFINER` de l'éditeur, nommer son propriétaire et ses politiques. Elle vérifie elle-même le contexte de l'espace de l'éditeur et refuse un compte limité à l'approbation.
- **N4. Exonération des opérations de paiement non examinée** (`lois-a-relire-suite.md`, l. 19 ; l. 25). Ajouter à W30-4 l'art. 261 C, 1°, d, du CGI, l'article du CIBS qui le reprend, et les arrêts CJUE C-607/14 (Bookit) et C-5/17 (DPAS). But : vérifier au lot que la commission est bien une prestation technique taxable.
- **N5. W30-8** (`lois-a-relire-suite.md`, l. 23).
  - « (source non officielle) » est inexact : Légifrance et la base LEGI de la DILA sont officielles.
  - L'indépendance relève des art. 145 et 146 du décret, alors que W30-8 cite les art. 150 à 157.
  - Le risque à surveiller est l'art. 24 de l'ordonnance. Garder le conseil d'une question écrite au Conseil de l'Ordre.
- **N6. W30-3** (`lois-a-relire-suite.md`, l. 18). Citer le paquet v3.3 des spécifications externes et son annexe 7 V2.0.
- **N7. Adresse des événements `application_fee.*`** (`integrations-et-paiement-en-ligne.md`, l. 42). Ajouter un renvoi à l'adresse distincte de la plateforme (`abonnements.md`, l. 93) : abonnement sans portée Connect, avec son propre secret.
- **N8. Statut « Encaissée »** (l. 25 ; `abonnements.md`, l. 52). Préciser, comme le fait `facture-electronique.md`, l. 54, que le statut 212 porte chaque jour de retenue et son montant par taux, et non la date d'émission.
- **N9. Mois de la commission et mois civil d'exigibilité** (l. 21 et l. 23). Le calendrier du territoire et le mois civil de l'éditeur peuvent diverger : un paiement fait le dernier jour du mois à 22 h en Guadeloupe tombe déjà le mois suivant à Paris. À trancher en relisant W30-2 et W30-4.
- **N10. Facture électronique ou e-reporting.** Une ligne pour un établissement de Guyane, de Mayotte ou d'une collectivité de l'art. 74 relève-t-elle de la facture électronique ou de l'e-reporting ? À ajouter à W30-4.
- **N11. Recherche du compte connecté** (l. 21). « La dernière [connexion] qui l'a porté » n'est pas une recherche sur une unicité. Si le compte a été reconnecté depuis à une autre société, la recherche donne la mauvaise.
  - Garder l'identifiant du compte connecté sur la commission.
  - Retrouver la commission par la clé de B1, (societe_id, payment_intent), et non par l'identifiant de la commission chez Stripe : `application_fee.created` est justement l'événement qui le fournit.
  - Toute recherche faite avant que le contexte de la société soit posé passe par une fonction nommée et limitée.
- **N12. Prix à 0 € qui devient payant** (l. 28). Sans case cochée à 0 €, aucune acceptation n'est gardée quand un forfait propre à 0 € prend fin ou change. Dire que l'annonce faite trois mois avant en tient lieu, ou faire cocher la case à la connexion suivante.
- **N13. Dépôts du cabinet sans plafond** (`place-des-documents.md`, l. 13 et 16 ; `vitesse-et-tables-de-totaux.md`, l. 97). Un cabinet peut remplir la place d'un client, et le client voit alors ses propres envois refusés. La décision de l'éditeur reste entière. Proposer une alerte à l'éditeur au-delà d'un volume anormal, et rappeler les limites de taille et de fréquence des envois. Sinon, soumettre le point à l'éditeur.
- **N14. Dépôts de l'expert-comptable déclaré** (`isolation-cabinets.md`, l. 33 ; `tables-de-la-base.md`, l. 127). Dire que le dépôt de l'expert-comptable déclaré, fait dans l'espace de la société, s'ajoute à `place_documents` dans le contexte de cette société et par la même fonction.

## 5. Points vérifiés et justes

- **Retenue par Stripe.** Elle se fait sur un paiement direct (`payment_intent_data[application_fee_amount]`, `Stripe-Account`, sans `transfer_data` ni `on_behalf_of`). Ce n'est jamais un prélèvement.
- **Commission maintenue.** Elle reste due après un remboursement ou un litige perdu.
- **Somme retenue.** 0,24 € à 20 %, 0,22 € à 8,5 % (arrondie au centime supérieur), 0,20 € sans TVA.
- **Calcul de la TVA.** La TVA se calcule par taux sur le total HT (BR-CO-17). L'exemple est juste : 22,00 € retenus pour 21,70 € facturés.
- **Date de la facture du mois.** Elle part le 1er à 7 h, heure de Paris : le mois est alors fini dans chaque territoire.
- **« Gratuit ».** Le mot est toujours accompagné de la commission (C. conso., L. 121-4, 19°, et L. 121-5).
- **Cabinet.** Il paie la commission de ses propres paiements, et sa gratuité n'est liée à aucun nombre de clients.
- **`commissions_mois`.** Aucun établissement ne la lit. Elle se verrouille en dernier et se recompte chaque nuit.
- **Tests.** Ils sont larges : territoires, 0 €, forfait propre, concurrence, navigateur, isolation.
