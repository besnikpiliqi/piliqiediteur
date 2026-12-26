# Relevé « règles » : ce qui dépend des quatre formules

Source de vérité : `etude-w20/travail/carte/decision-editeur.md` et la page v8 (`carte-v8-texte.txt`). 522 éléments, dans 53 fichiers. Les lignes sont celles des fichiers au moment du relevé.

Les points tranchés par aucune décision portent « (décision de Claude, option recommandée) » et renvoient à une question QR ci-dessous. Tout ce qui touche l'abonnement d'un cabinet attend l'étude W28-abonnement : rien n'y est inventé. Les lignes « Caisse au comptoir » viennent des propositions de l'étude W27.

## Questions à poser à l'éditeur

- **QR1.** Les factures d'acompte comptent-elles dans les factures ? La règle actuelle les compte ; la carte (annotation du 19/12) dit qu'elles ne comptent pas et affirme à tort que `abonnements.md` le dit déjà. Recommandé : Ne plus les compter, comme la page. (décision de Claude, option recommandée) → Tranchée par l'éditeur : les factures d'acompte ne comptent pas (page v8).
- **QR2.** « 1 compte » du forfait : en plus de celui du propriétaire ? Recommandé : Oui : le propriétaire ne compte jamais, comme aujourd'hui (la comparaison de la page ne tombe juste qu'ainsi). (décision de Claude, option recommandée) → Tranchée par l'éditeur : oui (page v8).
- **QR3.** Plafond de 79 € sur un mois incomplet, une fonction ajoutée en cours de mois ou d'année ; comment la facture le montre. Recommandé : Plafond au prorata des mêmes jours ; une ligne en déduction « Plafond de 79 € HT » ; les 15 % de l'année sur le prix plafonné (la page le dit). (décision de Claude, option recommandée) → Voir `questions.md`, Q6.
- **QR4.** Les prix gardés douze mois après la validation valent-ils pour le forfait, chaque fonction, chaque option, la caisse et le plafond ? Recommandé : Oui. (décision de Claude, option recommandée) → Voir `questions.md`, Q12.
- **QR5.** Société invitée par son cabinet : quelles fonctions sont pré-cochées ? Recommandé : « Votre comptable » seul. (décision de Claude, option recommandée) → Voir `questions.md`, Q13.
- **QR6.** Textes des refus et des cases grisées. Recommandé : « [Fonction] n'est pas dans votre abonnement. » avec « Ajouter cette fonction » ; cases grisées « Hors de votre abonnement ». (décision de Claude, option recommandée) → Voir `questions.md`, Q18.
- **QR7.** Avec « Votre comptable » sans « Comptabilité », le comptable lié ou déclaré peut-il télécharger l'export des écritures ? Recommandé : Oui. (décision de Claude, option recommandée) → Voir `questions.md`, Q8.
- **QR8.** Pour préparer la CA3, le cabinet demande-t-il chez le client « TVA en temps réel », « Charges » et « Votre comptable » ? Sans « TVA en temps réel », ni page « TVA » ni CA3 notée ? Recommandé : Oui, comme la page. (décision de Claude, option recommandée) → Voir `questions.md`, Q16.
- **QR9.** Retirer « Comptabilité » en gardant « Votre comptable » : que deviennent le lien et l'exercice ? Recommandé : Le lien reste ; l'exercice devient « Tenue hors de PILIQI » au jour d'effet et « Tenue par mon cabinet » finit. (décision de Claude, option recommandée) → Voir `questions.md`, Q9.
- **QR10.** Une « formule propre » (devis au-delà de 500 factures) devient quoi ? Recommandé : Un « forfait propre » qui garde les fonctions prises ; les autres s'ajoutent au prix public. (décision de Claude, option recommandée) → Voir `questions.md`, Q10.
- **QR11.** Le mot « forfait » désigne la base à 13 € dans la carte, et tout ce qui est payé d'avance dans les règles actuelles (et, une fois, dans la page). Recommandé : « Forfait » : la base à 13 € ; le total payé d'avance : « abonnement du mois ». (décision de Claude, option recommandée) → Vocabulaire de la règle : « forfait » est la base à 13 €, le total payé « l'abonnement du mois » (abonnements-formules.md l. 35).
- **QR12.** La caisse sécurisée (registre signé, clôtures, ticket Z) reste-t-elle comprise partout, même sans l'option caisse ? (question de l'étude W27) Recommandé : Oui : l'obligation légale ne dépend pas de l'option. (décision de Claude, option recommandée) → Tranchée par l'éditeur : la caisse est dans le forfait (decision-editeur.md l. 55).

## Défaut déjà présent, à corriger en passant

- `administration-de-l-editeur.md`, ligne 32 : « au plus 480 factures en plus » et plus loin « au plus 490 en plus » (la règle est 480, devis au-delà de 500). Le plan de construction (lignes 2879 à 2906) porte encore « 30 à 490 » et « à partir de 500 » ou « plus de 510 ».

## Règles à ajouter (étude W27, aucune ligne existante à changer)

Textes proposés dans `etude-w20/travail/W27/propositions-regles.json` ; ils ne sont pas dans le JSON de ce relevé. À relire contre la carte (plafond de 79 € hors caisse, plus de formules).

- `abonnements-formules.md`, en fin de fichier : « Caisse en option », ses écrans, et « Ce qui ne sert pas à une société » (qui parle de formules : à réécrire avec les fonctions).
- `caisse-et-clotures.md` : le bloc « Caisse en option » et ses points.
- `demonstration.md` : la démonstration avec et sans caisse.
- `isolation-espace-de-la-societe.md` : la lecture de l’état de la caisse de chaque établissement.
- `lois-a-relire.md` : « Caisse en option (lot qui la code) », point W27-1.

## Fichiers du cabinet lus sans rien à relever

- `echanges-cabinet-client.md` et `missions-du-cabinet.md` : aucun passage ne suppose une fonction que le client pourrait ne pas avoir.

## Écartés du relevé (volontairement)

- `formules_abonnement.md`, lignes 41 à 49 : couvertes par l’entrée de la ligne 40.
- Lignes d’options et de sources des idées 114 et 400 à 410 : couvertes par l’entrée de leur idée.
- « formule » au sens d'un calcul, d'un tableur ou d'un hébergement (chambre et petit-déjeuner) : `prix-et-tva.md`, `hebergement-chantiers-location.md`, `catalogue.md` ligne 44, exports CSV et XLSX, barème du plan.
- « Complète » verbe (cahier des charges, « Complète l'idée N »).
- Les formules des logiciels concurrents dans les études de sites.
- Les chemins `paths` en tête des fichiers de règles (à revoir seulement si un fichier est renommé).

## Sommaire par fichier

| Fichier | Éléments |
| --- | --- |
| `/home/user/piliqiediteur/.claude/rules/abonnements-formules.md` | 52 |
| `/home/user/piliqiediteur/.claude/rules/abonnements.md` | 37 |
| `/home/user/piliqiediteur/.claude/rules/achats-et-stock.md` | 2 |
| `/home/user/piliqiediteur/.claude/rules/activites-et-limites.md` | 3 |
| `/home/user/piliqiediteur/.claude/rules/administration-de-l-editeur.md` | 9 |
| `/home/user/piliqiediteur/.claude/rules/cabinet-hors-des-etablissements.md` | 2 |
| `/home/user/piliqiediteur/.claude/rules/cabinets.md` | 17 |
| `/home/user/piliqiediteur/.claude/rules/caisse-et-clotures.md` | 10 |
| `/home/user/piliqiediteur/.claude/rules/catalogue.md` | 1 |
| `/home/user/piliqiediteur/.claude/rules/charges-et-tva.md` | 5 |
| `/home/user/piliqiediteur/.claude/rules/comptabilite-cloture-banque-et-tresorerie.md` | 3 |
| `/home/user/piliqiediteur/.claude/rules/comptabilite.md` | 11 |
| `/home/user/piliqiediteur/.claude/rules/comptes-et-equipe.md` | 3 |
| `/home/user/piliqiediteur/.claude/rules/connexion-et-securite.md` | 1 |
| `/home/user/piliqiediteur/.claude/rules/declaration-de-tva.md` | 4 |
| `/home/user/piliqiediteur/.claude/rules/demandes-repetees.md` | 2 |
| `/home/user/piliqiediteur/.claude/rules/devis.md` | 2 |
| `/home/user/piliqiediteur/.claude/rules/documents-de-vente.md` | 3 |
| `/home/user/piliqiediteur/.claude/rules/ecrans.md` | 2 |
| `/home/user/piliqiediteur/.claude/rules/emails-audit-fichiers.md` | 2 |
| `/home/user/piliqiediteur/.claude/rules/facture-electronique.md` | 2 |
| `/home/user/piliqiediteur/.claude/rules/guichet-unique-oss.md` | 1 |
| `/home/user/piliqiediteur/.claude/rules/hebergement-chantiers-location.md` | 2 |
| `/home/user/piliqiediteur/.claude/rules/inscription-et-verification.md` | 3 |
| `/home/user/piliqiediteur/.claude/rules/integrations-et-paiement-en-ligne.md` | 1 |
| `/home/user/piliqiediteur/.claude/rules/isolation-cabinets.md` | 1 |
| `/home/user/piliqiediteur/.claude/rules/isolation-espace-de-la-societe.md` | 3 |
| `/home/user/piliqiediteur/.claude/rules/isolation-et-lectures.md` | 2 |
| `/home/user/piliqiediteur/.claude/rules/livre-de-police-et-occasion.md` | 1 |
| `/home/user/piliqiediteur/.claude/rules/lois-a-relire.md` | 2 |
| `/home/user/piliqiediteur/.claude/rules/nouveau-piliqi.md` | 2 |
| `/home/user/piliqiediteur/.claude/rules/paiements-et-avoirs.md` | 6 |
| `/home/user/piliqiediteur/.claude/rules/production-comptable-du-cabinet.md` | 3 |
| `/home/user/piliqiediteur/.claude/rules/prorata-et-credit-de-tva.md` | 1 |
| `/home/user/piliqiediteur/.claude/rules/regime-micro-et-reel.md` | 7 |
| `/home/user/piliqiediteur/.claude/rules/societe-et-etablissements.md` | 3 |
| `/home/user/piliqiediteur/.claude/rules/tableau-de-bord.md` | 4 |
| `/home/user/piliqiediteur/.claude/rules/vitesse-et-tables-de-totaux.md` | 2 |
| `/home/user/piliqiediteur/CLAUDE.md` | 3 |
| `/home/user/piliqiediteur/.claude/feuille-de-route.md` | 2 |
| `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/2-base-de-donnees/formules_abonnement.md` | 15 |
| `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/2-base-de-donnees/0-controle-verifier-isolation.md` | 1 |
| `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/2-base-de-donnees/0-index.md` | 2 |
| `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/2-base-de-donnees/abonnements.md` | 5 |
| `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/2-base-de-donnees/etablissements.md` | 1 |
| `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/2-base-de-donnees/lignes_facture_editeur.md` | 6 |
| `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/2-base-de-donnees/partie-01-socle.md` | 1 |
| `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/2-base-de-donnees/partie-16-referentiels-du-site.md` | 1 |
| `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/5-plan-de-construction.md` | 158 |
| `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/9-site-public/etude-des-sites-caisse-et-metiers.md` | 4 |
| `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/9-site-public/etude-des-sites-gestion.md` | 3 |
| `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/9-site-public/idees-des-pages.json` | 51 |
| `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/9-site-public/idees-des-pages.md` | 52 |

## `/home/user/piliqiediteur/.claude/rules/abonnements-formules.md` (52)

- **ligne 13** : « # Abonnements · formules »
  - Titre du fichier : « Abonnements · la carte » (forfait et fonctions). Renvois « voir « Abonnements · formules » » à renommer partout.
- **ligne 15** : « Décisions de l'éditeur sur les quatre formules, leurs fonctions, leurs options, le forfait, le compte des factures, le changement de formule et le paiement à l'année ; elles s'appliquent à tout le cod »
  - Sommaire : forfait, fonctions à la carte, plafond de 79 €, options (établissements, comptes, factures, caisses) ; plus de « quatre formules » ni de « changement de formule ».
- **ligne 19** : « - Les quatre formules, prix HT par mois pour la société, chacune avec 1 établissement et 20 factures par mois compris, et ses comptes compris en plus de celui du propriétaire : Simple, 13 €, 1 compte »
  - Supprimer les quatre formules. Forfait 13 € HT/mois pour la société : 1 établissement, 1 compte en plus de celui du propriétaire (QR2) et 20 factures. Neuf fonctions : TVA en temps réel 8, Charges 8, Chiffres clés 5, Trésorerie 5, Stock et fidélité 5, Devis en ligne 8, Comptabilité 15, Votre comptable 15, Paiement par lien 20 ; forfait + fonctions au plus 79 € HT ; établissements, comptes, factures et caisses hors plafond.
- **ligne 20** : « - Dans chaque formule : tout ce que la page des formules range « dans chaque formule » (vendre, relances comprises, devis, acomptes et chantiers, encaisser, acheter et stocker, facture électronique, é »
  - « Dans votre forfait » : le contenu de « Dans votre forfait » de la v8 (vendre, devis, acomptes, chantiers, acheter, stocker, facture électronique, équipe, activité, garder) ; une fonction qu'aucune ligne ne range est dans le forfait.
- **ligne 20** : « (vendre, relances comprises, devis, acomptes et chantiers, encaisser, acheter et stocker, facture électronique, équipe et établissements, votre activité, garder) ; une fonction qu'aucune ligne ci-dess »
  - La caisse au comptoir sort de « Encaisser » : option 20 € HT par mois et par établissement dont la caisse est ouverte, hors forfait et hors plafond (W27) ; la caisse sécurisée (registre, clôtures, ticket Z) reste partout (W27, décision de Claude).
- **ligne 20** : « relances comprises, devis, acomptes et chantiers, encaisser, acheter et stocker, facture électronique, équipe et établissements, votre activité, garder) ; une fonction qu'aucune ligne ci-dessous ne ra »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : La caisse au comptoir n'est plus « dans chaque formule » : c'est une option payante. À écrire : texte proposé à cet endroit : « encaisser (la caisse au comptoir en option, ci-dessous, « Caisse en option »), ».
- **ligne 20** : « l'administrateur qui peut modifier les réglages fiscaux, même sans la page « TVA » (relances : décision de Claude, option recommandée ; réglages fiscaux : décision de Claude, option recommandée ; régi »
  - La page « TVA » vient avec la fonction « TVA en temps réel » ; réglages fiscaux, cumuls et OSS restent dans le forfait (« dans chaque formule » devient « dans le forfait »).
- **ligne 21** : « - L'Essentielle ajoute les devis en ligne : « Envoyer par e-mail » et le lien du devis, son acceptation et sa signature en ligne, et le contrat de location accepté par le même lien (voir « Devis ») ; »
  - Fonction « Devis en ligne » (8 € HT), seule, sans lien avec une autre ; les devis (émettre, accord, transformer) restent dans le forfait.
- **ligne 22** : « - L'Étendue ajoute la TVA en temps réel (TVA de chaque mois, crédit de TVA, CA3 déposée par la société hors de PILIQI, puis notée (voir « Déclaration de TVA », « CA3 notée »)), les charges (page « Cha »
  - Se scinde en cinq fonctions : « TVA en temps réel » (TVA du mois, crédit, CA3 notée ou préparée) ; « Charges » (page, exports, notes de frais, indemnités, « Importer en charge ») ; « Chiffres clés » (graphiques, marge, meilleurs produits) ; « Trésorerie » (et semaines à venir) ; « Stock et fidélité » (quantités proposées, remise). « Charges » s'ajoute d'elle-même avec « TVA en temps réel » ou « Comptabilité ».
- **ligne 23** : « - La Complète ajoute la comptabilité générale (écritures, lettrage, rapprochement bancaire, grand livre, balance, immobilisations, clôture, comptes annuels et liasse fiscale, FEC), le comptable (cabin »
  - Se scinde en trois fonctions : « Comptabilité » (15 €), « Votre comptable » (15 €), « Paiement par lien » (20 €), indépendantes ; sans « Votre comptable », pas de lien ni de déclaration d'expert-comptable.
- **ligne 23** : « ») et le paiement d'une facture par un lien avec Stripe ; sans elle, l'exercice est « Tenue hors de PILIQI par mon expert-comptable », les écritures se font toujours et s'exportent au format du FEC, l »
  - « Sans elle » = sans la fonction « Comptabilité » ; « après le régime micro, sa comptabilité suit la formule » devient « suit les fonctions prises » ; au régime micro (sans réel enregistré), « Comptabilité » est grisée avec sa raison (consigne formules inutiles).
- **ligne 24** : « bas, la remise de fidélité et les indemnités kilométriques sont dans l'Étendue et la Complète ; les factures récurrentes, les variantes, le bon de commande, le logo, le bon de livraison et « Écrire à »
  - Semaines à venir : « Trésorerie » ; quantités proposées et remise de fidélité : « Stock et fidélité » ; indemnités kilométriques : « Charges » ; récurrentes, variantes, BC, BL, logo, « Écrire à l'éditeur » : forfait.
- **ligne 24** : « » sont dans chaque formule, l'aide publique pour tous ; en descendant, une commande déjà faite reste lisible et se reprend dans une facture d'achat, et les remises faites restent sur leurs documents ( »
  - « En descendant » devient « en retirant une fonction ».
- **ligne 25** : « - « Lien ouvert le … » ne se fait dans aucune formule : la page du lien d'un devis ne relève pas l'ouverture du lien pour le vendeur, PILIQI ne mesurant aucune ouverture (voir « E-mails, journal d'aud »
  - « Aucune formule » : « ni dans le forfait ni dans une fonction ».
- **ligne 26** : « - L'API n'est dans aucune formule, l'éditeur ne la retenant pas ; le paiement d'une facture par un lien avec Stripe, que l'éditeur accepte, est dans la Complète seule (décision de Claude, option recom »
  - « L'API n'est ni dans le forfait ni dans une fonction » ; le paiement par lien est la fonction « Paiement par lien » (20 €), prise seule, et non « la Complète seule ».
- **ligne 27** : « - Un cabinet d'expertise comptable choisit l'une des quatre formules ; l'espace du cabinet est dans chaque formule, sans prix par dossier ni supplément ; chaque membre du cabinet est un compte du cabi »
  - Attend W28-abonnement (abonnement du cabinet à part, page dédiée) : ne rien écrire ici pour le cabinet d’ici là. Le cabinet ne choisit plus de formule ; jamais de caisse ni de « Votre comptable » ni « Stock et fidélité » ; « Espace du cabinet » et « paie s'il a un lien actif » à revoir avec la page dédiée.
- **ligne 27** : « d'expertise comptable choisit l'une des quatre formules ; l'espace du cabinet est dans chaque formule, sans prix par dossier ni supplément ; chaque membre du cabinet est un compte du cabinet ; sans ét »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : Un cabinet n'a jamais de caisse (demande de l'éditeur). À écrire : texte proposé à cet endroit : « formules, sans jamais l'option « Caisse au comptoir » ». Adapter « formule » à la carte.
- **ligne 28** : « - Le cabinet lié et l'expert-comptable déclaré ne sont que dans la Complète ; dans la Complète, la formule ne change jamais ce qu'ils lisent ou font ; une société qui quitte la Complète voit son lien »
  - Le cabinet lié et l'expert-comptable déclaré demandent la fonction « Votre comptable » du client ; avec elle, les autres fonctions du client bornent ce que le comptable lit et fait (Comptabilité, Charges, TVA), ce qui contredit « la formule ne change jamais ce qu'ils lisent ou font » : à réécrire.
- **ligne 28** : « la formule ne change jamais ce qu'ils lisent ou font ; une société qui quitte la Complète voit son lien ou sa déclaration finir le jour où la baisse prend effet, le cabinet gardant son dossier, sans l »
  - « Retirer « Votre comptable » » : le lien ou la déclaration finit le jour où le retrait prend effet (1er du mois suivant, ou fin de l'année payée), dossier gardé sans lien.
- **ligne 28** : « le cabinet la voyant « En attente », sans la raison, jusqu'à ce qu'elle prenne la Complète, qui fait naître le lien, ou que l'invitation prenne fin (voir « Cabinets d'expertise comptable », « Sur la p »
  - Invitation « En attente » tant que la société n'a pas pris « Votre comptable » ; fonction(s) pré-cochée(s) sur la page d'invitation : « Votre comptable » seul (décision de Claude, option recommandée) (QR5).
- **ligne 29** : « hors de la Complète qui veut désigner un cabinet voit « Le lien avec un cabinet est dans la Complète. » et « Passer à la Complète » ; une demande de rattachement qu'elle reçoit propose « Passer à la C »
  - Message « Le lien avec un cabinet demande « Votre comptable ». » avec « Ajouter « Votre comptable » » ; « Passer à la Complète et accepter » devient « Ajouter « Votre comptable » et accepter » (décision de Claude, option recommandée) (QR6).
- **ligne 30** : « de la société et celui d'un établissement ne montrent que les entrées des fonctions de la formule de l'abonnement en vigueur ce jour-là, comme ils ne montrent que les activités cochées et les autorisa »
  - Menus : entrées du forfait, des fonctions prises et, pour la caisse, des caisses ouvertes ; « Cabinet comptable » avec « Votre comptable » seulement ; « Changer votre formule et vos options » devient « Changer vos fonctions et vos options » et dit ce que chaque fonction ajoute.
- **ligne 31** : « vigueur ce jour-là, dans la transaction de son écriture : hors formule, une page rend « Cette fonction est dans la formule [nom]. », le propriétaire y voyant aussi « Changer votre formule et vos optio »
  - Garde par fonction (et non par formule) : page « [Fonction] n'est pas dans votre abonnement. » + « Ajouter cette fonction » pour le propriétaire (décision de Claude, option recommandée) (QR6) ; chaque route, action et tâche lit les fonctions en vigueur ce jour-là ; la garde de la caisse lit aussi la caisse ouverte de l'établissement.
- **ligne 31** : « enregistrées, sans effet, la fenêtre des autorisations les montrant grisées, « Hors de votre formule », et elles reprennent effet à la hausse (décision de Claude, option recommandée) ; la formule de l »
  - Cases grisées « Hors de votre abonnement » (décision de Claude, option recommandée), rendues à l'ajout de la fonction.
- **ligne 31** : « à la hausse (décision de Claude, option recommandée) ; la formule de la société et cette garde se codent dès le début du code, sans attendre l'accord sur la plateforme des factures de l'éditeur (Q24.5 »
  - « Les fonctions de la société et leur garde se codent dès le début » ; « chaque fonction d'une formule naît gardée » devient « chaque fonction à part naît gardée ».
- **ligne 32** : « - Sur l'écran de choix, la formule active est la formule proposée : la moins chère, parmi celle choisie et celles du dessus, qui a tout ce qui est coché dans « Ce qu'il vous faut » ; à prix égal, la p »
  - Supprimer « formule proposée » et « Ce qu'il vous faut » : on coche les fonctions, le total s'affiche en direct ; « Charges » s'ajoute d'elle-même (et ne se décoche pas tant que TVA ou Comptabilité est prise) ; chaque fonction qui ne sert pas à l'entreprise est grisée avec sa raison, et une fenêtre prévient avant un ajout qui sert peu, sans bloquer.
- **ligne 33** : « - Options, au même prix dans chaque formule : chaque établissement ouvert en plus de celui compris, 20 € HT par mois ; chaque compte en plus des comptes compris, 5 € HT par mois ; les factures en plus »
  - « Au même prix dans chaque formule » disparaît : options du forfait ; établissement 20 €, compte 5 €, facture 0,20 € par 10, au-delà 0,30 € ; ajouter la caisse 20 € HT par établissement dont la caisse est ouverte ; les options et la caisse hors du plafond de 79 € (la règle « 30 à 480 », devis au-delà de 500, reste).
- **ligne 33** : « compte en plus des comptes compris, 5 € HT par mois ; les factures en plus, par 10, de 30 à 480 par mois, 0,20 € HT chacune, un nombre tapé entre deux dizaines montant à la dizaine du dessus : le nomb »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : Nouvelle option demandée par l’éditeur. À écrire : ajouter aux options « la caisse au comptoir de chaque établissement où elle est active, 20 € HT par mois, aucune n’étant comprise, hors du plafond de 79 € » ; « au même prix dans chaque formule » disparaît.
- **ligne 34** : « le sujet « Devis pour plus de 500 factures par mois » ; le devis accepté devient une formule datée propre à cette société, écrite par deux opérateurs ; d'ici là, la société garde sa formule, au plus 4 »
  - La « formule propre » devient un « forfait propre » (prix, factures, fonctions) (décision de Claude, option recommandée) ; « la société garde sa formule » devient « garde son forfait et ses fonctions » (QR10).
- **ligne 35** : « - Forfait : la formule, les établissements, les comptes et le nombre de factures choisis se paient chaque mois, ou à l'année avec 15 % de moins sur tout, même si la société fait moins de factures ; ri »
  - Forfait payé = forfait 13 €, fonctions (plafonnées à 79 € avec lui), établissements, comptes, factures et caisses ouvertes ; au mois ou à l'année avec 15 % de moins sur tout, le plafond s'appliquant avant la remise (« les 15 % se prennent sur ce prix », v8).
- **ligne 35** : « - Forfait : la formule, les établissements, les comptes et le nombre de factures choisis se paient chaque mois, ou à l'année avec 15 % de moins sur tout, même si la société fait moins de factures ; ri »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : Les caisses entrent dans le montant payé et dans sa remise de 15 % à l'année. À écrire : texte proposé à cet endroit : « caisses actives, les comptes ».
- **ligne 37** : « ni un opérateur de l'éditeur ; le nombre ne descend jamais sous les comptes compris ; créer un compte l'ajoute le jour même, sans rien bloquer ; un compte retiré s'arrête après son dernier jour, à l'a »
  - « Comptes compris » = 1 en plus de celui du propriétaire (forfait), jamais descendu sous lui (décision de Claude, option recommandée) (QR2).
- **ligne 38** : « : « Un compte de plus : [n] comptes, dont [m] en plus de ceux compris. » (établissement fermé ou cédé : décision de l'éditeur ; compte suspendu : décision de l'éditeur ; compte de plusieurs établissem »
  - « en plus de ceux compris » : un seul compte compris ; « [m] en plus » se compte au-delà de 1.
- **ligne 39** : « émise (série « FAC », facture faite d'un ticket payé, facture d'acompte) le jour de son émission, au calendrier de son établissement, et chaque facture reçue par la plateforme le jour de sa réception, »
  - Contradiction : la carte (décision du 19/12, annotation v8) ne compte pas les factures d'acompte ; les retirer du compte, avec la facture faite d'un ticket ou non inchangée (décision de Claude, option recommandée) (QR1, à confirmer).
- **ligne 39** : « reçue un jour où la société est suspendue ou résiliée, ou un jour qui ne compte pas pour la formule (voir « Abonnements », « Jour compté ») ; le compte ne baisse jamais (décision de l'éditeur, précisé »
  - « pour la formule » devient « pour le forfait » ; ajouter l'acompte à la liste de ce qui ne compte jamais (QR1).
- **ligne 41** : « qui a accès à tous les établissements, sans bouton, avec « Seul le propriétaire change la formule et les options. », et à eux seuls ; rien n'attend de confirmation (décision de Claude, option recomman »
  - « Seul le propriétaire change les fonctions et les options. » ; l'alerte à 80 % lit le nombre de factures du forfait (20) plus les factures choisies.
- **ligne 42** : « - Le propriétaire choisit aux premières étapes la formule, le paiement et le nombre de factures, la Simple, « Chaque mois » et aucune facture en plus choisis d'office (20 factures par mois), rien coch »
  - Premières étapes : fonctions (aucune cochée d'office), paiement, nombre de factures (20 d'office), comptes, caisse ; plus de « la Simple choisie d'office » ; page d'invitation : « Votre comptable » pré-coché, au lieu de « la Complète proposée d'office » (QR5).
- **ligne 42** : « la formule, les options, le nombre de factures ») : monter ou prendre plus de factures prend effet le jour même ; baisser prend effet, chaque mois, le 1er du mois suivant, à l'année, à la fin de l'ann »
  - Ajouter une fonction, des comptes ou des factures : le jour même ; retirer : le 1er du mois suivant (à l'année, fin de l'année payée) ; « à la plus haute des deux formules » devient : la fonction ajoutée compte dès ce jour, la fonction retirée jusqu'à sa date.
- **ligne 42** : « baisser prend effet, chaque mois, le 1er du mois suivant, à l'année, à la fin de l'année payée, annulable jusque-là ; le jour d'une hausse compte à la plus haute des deux formules et le compte du mois »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : La caisse se compte par jour, comme un établissement en plus : sa désactivation ne suit pas la règle du 1er du mois. À écrire : texte proposé à cet endroit : « hors la désactivation d'une caisse au comptoir, à la fin de son jour (ci-dessous, « Caisse en option »), à ».
- **ligne 43** : « - Changer la formule, les options, le nombre de factures ou le paiement (chaque mois ou à l'année), et annuler une baisse à venir : le propriétaire seul, la double authentification redemandée même sur »
  - « Changer les fonctions, les options, le nombre de factures ou le paiement » ; mêmes gardes (propriétaire, double authentification, jeton, audit avant/après, e-mail).
- **ligne 44** : « - Baisser n'efface rien : ce que la nouvelle formule n'a pas se lit, se télécharge et s'exporte, sans geste nouveau ; un devis ou un contrat de location déjà envoyé par son lien reste acceptable jusqu »
  - « Ce que la fonction retirée faisait se lit, se télécharge et s'exporte » ; règle à écrire fonction par fonction (Comptabilité : lecture seule, écritures générées et export ; Votre comptable : lien fini ; Charges : charges lisibles).
- **ligne 44** : « mon expert-comptable » le jour où la baisse prend effet ; le lien du cabinet finit le jour où la baisse prend effet, avec la copie des échanges (voir « Échanges entre le comptable et la société ») ; u »
  - Seul le retrait de « Votre comptable » finit le lien ; retirer « Comptabilité » en le gardant : exercice « Tenue hors de PILIQI » le jour d'effet, « Tenue par mon cabinet » finie, lien conservé (décision de Claude, option recommandée) (QR9) ; « Comptabilité » retirée ne finit pas le lien.
- **ligne 45** : « - La fin du lien ou de la déclaration par une baisse se fait dans la transaction de la tâche qui applique la baisse, à 00:00 du jour où elle prend effet, au calendrier du siège de la société, avec tou »
  - Baisse = retrait de « Votre comptable » ; le message « Le lien avec [cabinet] prendra fin le JJ/MM/AAAA. » reste, à la confirmation du retrait.
- **ligne 46** : « - Revenir à la Complète ne fait revivre ni lien, ni déclaration, ni tenue : un nouveau lien naît d'une invitation, d'une demande ou d'une déclaration, relie le dossier existant du cabinet et part de p »
  - « Reprendre « Votre comptable » ne fait revivre ni lien ni déclaration » ; « reprendre « Comptabilité » ne fait revivre aucune tenue ».
- **ligne 47** : « douze mois qui suivent sa validation, la société garde, pour chaque formule et chaque option, les prix en vigueur à sa validation, même si elle change de formule ; une année payée garde ses prix jusqu »
  - Prix gardés douze mois pour le forfait, chaque fonction, chaque option, la caisse et le plafond (décision de Claude, option recommandée) (QR4) ; « même si elle change de formule » devient « même si elle change de fonctions ».
- **ligne 48** : « - Paiement chaque mois ou à l'année : à l'année, 15 % de moins sur chaque ligne du forfait, 12 mois payés d'avance et jamais remboursés ; baisser ou résilier prend effet à la fin de l'année payée, tou »
  - Lignes du forfait : forfait, chaque fonction, ligne de plafond, comptes, établissements, factures, caisses ; « monter » = ajouter ; la v8 dit 15 % sur le prix plafonné ; le compte à l'année des factures reste.
- **ligne 50** : « ÷ jours de l'année payée, arrondi une fois au centime ; une formule montée se paie pour la différence de prix (décision de Claude, option recommandée). »
  - Ajout en cours d'année : prix d'un an de la fonction ajoutée, moins 15 %, au prorata des jours ; au plafond, se paie la seule différence entre les deux totaux plafonnés (décision de Claude, option recommandée) (QR3).
- **ligne 51** : « - À l'année, l'abonnement paie pour l'année le plus grand nombre de comptes en plus et d'établissements en plus atteint : un compte créé ou un établissement ouvert qui ne dépasse pas ce nombre ne fait »
  - À l'année : aussi le plus grand nombre de caisses ouvertes ; une fonction ajoutée puis retirée reste payée jusqu'à la fin de l'année payée (décision de Claude, option recommandée).
- **ligne 51** : « paie pour l'année le plus grand nombre de comptes en plus et d'établissements en plus atteint : un compte créé ou un établissement ouvert qui ne dépasse pas ce nombre ne fait aucune facture, seul un d »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : À l'année, les caisses se paient comme les établissements en plus : le plus grand nombre atteint. À écrire : texte proposé à cet endroit : « plus, d'établissements en plus et de caisses actives atteint : un compte créé, un établissement ouvert ou une caisse activée ».
- **ligne 52** : « - À l'année, rien n'est remboursé quand la société baisse, résilie, ferme un établissement, retire un compte ou est suspendue pour impayé ou pour faute ; quand l'arrêt vient de l'éditeur sans faute de »
  - « Retire une fonction » et « ferme sa caisse » au nombre des cas sans remboursement.
- **ligne 52** : « quand la société baisse, résilie, ferme un établissement, retire un compte ou est suspendue pour impayé ou pour faute ; quand l'arrêt vient de l'éditeur sans faute de la société, il rembourse par un a »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : Désactiver une caisse payée à l'année ne rembourse rien. À écrire : texte proposé à cet endroit : « désactive une caisse, retire ».
- **ligne 53** : « acceptées avant la validation et avant tout paiement, disent dans leur partie « Abonnement » les formules et leurs prix HT, le forfait, les factures au-delà, le paiement à l'année d'avance et non remb »
  - Conditions générales : forfait, fonctions et leurs prix HT, plafond de 79 €, caisse 20 €, factures au-delà, acomptes non comptés, date d'effet de l'ajout (tout de suite) et du retrait (mois suivant ou fin d'année).

## `/home/user/piliqiediteur/.claude/rules/abonnements.md` (37)

- **ligne 15** : « celle qu'elle change, sans la discussion qui l'a amenée. Les formules, leurs prix et leurs options sont décidés par l'éditeur (voir « Abonnements · formules », abonnements-formules.md). Le prestataire »
  - « Le forfait, les fonctions, leurs prix et les options sont décidés » ; renvoi « Abonnements · formules » à renommer.
- **ligne 15** : « de l'éditeur, précisée par Claude, option recommandée) ; la formule de la société et la garde de ses fonctions n'en font pas partie et se codent dès le début du code (voir « Abonnements · formules »). »
  - « Les fonctions de la société et leur garde » (codées dès le début).
- **ligne 20** : « s'arrêtant à sa fermeture et reprenant à sa réouverture ; à l'année, un établissement fermé reste payé jusqu'à la fin de l'année payée, sans remboursement, et reprend sans nouveau prix s'il rouvre ava »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : L'étape 12 compte aussi les caisses. À écrire : texte proposé à cet endroit : « chaque caisse active se paie de même d'après ses périodes (voir « Abonnements · formules », « Caisse en option ») ; à ». Adapter « formule » à la carte.
- **ligne 24** : « - Formule (décision de Claude) : chaque formule, parmi celles que l'éditeur a acceptées (voir « Abonnements · formules »), a, datés, son prix mensuel HT pour la société, son établissement compris, s »
  - Référentiel daté : le forfait (prix, établissement, compte et factures compris, plafond de 79 €), chaque fonction (prix) et chaque option (dont la caisse) ; un nouveau prix, une nouvelle fonction ou moins de compris font une nouvelle version datée ; l'abonnement suit chaque jour les fonctions de la société et la version en vigueur.
- **ligne 25** : « - Un nouveau prix de formule ou d'option, ou moins de comptes ou de factures compris, est une nouvelle formule datée, annoncée comme un changement de prix (voir « Changement de prix ») ; un prix p »
  - « Nouveau prix du forfait, d'une fonction, d'une option ou du plafond » : nouvelle version datée, annoncée ; un plafond plus haut est une hausse (décision de Claude, option recommandée).
- **ligne 27** : « lui ne sont suspendus ce jour-là, quel que soit le motif ; »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : Compte par jour, comme un établissement en plus (consigne de l'éditeur). À écrire : texte proposé à cet endroit : « ; pour la caisse d'un établissement, un jour compte de même quand elle a été active à un moment de ce jour, l'établissement dans une période d'activité (décision de l'éditeur, précisée par Claude, option recommandée) ; ».
- **ligne 28** : « - pour la formule, les comptes et les factures en plus, un jour compte quand la société est validée, ni résiliée ni suspendue, quel que soit le motif, et qu'au moins un de ses établissements, non »
  - « Pour le forfait, les fonctions, les comptes et les factures » ; la fonction compte chaque jour où elle est prise ; la caisse : par jour comme un établissement (W27).
- **ligne 28** : « ouverts sont suspendus par l'éditeur sans faute, dont la part de la formule se rembourse (ci-dessous, « les jours entiers payés et non servis ») (décision de Claude, option recommandée ; suspension : »
  - « La part du forfait et des fonctions (plafonnés) se rembourse ».
- **ligne 29** : « - le mois facturé est celui du calendrier du siège pour la formule, les comptes et les factures, et celui de l'établissement pour sa ligne ; aucun jour ne compte après la révocation ; »
  - « Pour le forfait, les fonctions, les comptes et les factures » ; la ligne d'une caisse au calendrier de son établissement (W27).
- **ligne 30** : « du forfait d'un mois incomplet (validation, établissement ou compte ajouté ou arrêté, formule montée, suspension, résiliation) se paie prix × jours comptés ÷ jours du mois, arrondi une fois ; les fact »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : Une caisse activée ou désactivée en cours de mois se paie au prorata de ses jours. À écrire : texte proposé à cet endroit : « établissement, caisse au comptoir ».
- **ligne 30** : « (validation, établissement ou compte ajouté ou arrêté, formule montée, suspension, résiliation) se paie prix × jours comptés ÷ jours du mois, arrondi une fois ; les factures en plus se paient pour le »
  - Lignes d'un mois incomplet : forfait et chaque fonction au prorata de leurs jours ; plafond de 79 € proratisé de même (décision de Claude, option recommandée) (QR3) ; « formule montée » devient « fonction ajoutée ».
- **ligne 31** : « établissement suspendu (ligne d'un établissement en plus, ou part de la formule un jour où ses seuls établissements ouverts sont suspendus par l'éditeur sans faute) ; une suspension pour faute, comme »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : Les jours d'une caisse d'un établissement suspendu sans faute se remboursent comme ceux de l'établissement. À écrire : texte proposé à cet endroit : « ligne de sa caisse au comptoir, ou ».
- **ligne 31** : « suspendu (ligne d'un établissement en plus, ou part de la formule un jour où ses seuls établissements ouverts sont suspendus par l'éditeur sans faute) ; une suspension pour faute, comme une suspension »
  - Part du forfait et des fonctions (plafonnés) au lieu de la part de la formule.
- **ligne 32** : « - Chaque société paie son propre abonnement : un cabinet paie ses établissements ; un client invité par lui, ou venu par la déclaration de son expert-comptable, paie les siens, comme toute société ; »
  - Attend W28-abonnement (abonnement du cabinet à part, page dédiée) : ne rien écrire ici pour le cabinet d’ici là. La phrase « chaque société paie le sien » reste.
- **ligne 33** : « après l'écran « Votre abonnement commence », qui en montre la formule, le paiement, chaque ligne de prix HT et TTC par mois, ou pour l'année, les établissements et les comptes comptés dès ce jour et l »
  - Écran « Votre abonnement commence » : forfait, chaque fonction avec son prix, plafond, caisses, comptes et factures, total HT et TTC ; accusé par e-mail avec le même détail.
- **ligne 33** : « HT et TTC par mois, ou pour l'année, les établissements et les comptes comptés dès ce jour et la date de la première facture ; l'e-mail de la validation en accuse réception, avec ce prix et la version »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : L'écran « Votre abonnement commence » est l'endroit où la caisse se propose à la validation. À écrire : texte proposé à cet endroit : « établissements, les caisses ».
- **ligne 34** : « établissement dit ce qu'il coûtera dès son ouverture : « Compris dans votre formule » s'il devient l'établissement compris ; sinon le prix d'un établissement en plus dans la formule en vigueur (« 20 € »
  - « Compris dans votre forfait » ; « 20 € HT par mois dans les quatre formules d'aujourd'hui » devient « 20 € HT par mois » ; ajouter le prix de la caisse.
- **ligne 34** : « · formules », « À l'année, l'abonnement paie ») (décision de Claude, option recommandée). »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : La création d'un établissement dit déjà ce qu'il coûtera ; elle dit aussi le prix de la caisse. À écrire : texte proposé à cet endroit : « ; elle dit aussi le prix de sa caisse au comptoir, si le propriétaire l'active (« Caisse au comptoir : 20 € HT par mois, si vous l'activez ») (décision ».
- **ligne 38** : « pour tout compte qui ne voit pas tous les établissements ; le cabinet a son propre abonnement, dans son espace, aux mêmes règles. »
  - Attend W28-abonnement (abonnement du cabinet à part, page dédiée) : ne rien écrire ici pour le cabinet d’ici là. « Aux mêmes règles » n'est plus vrai : abonnement du cabinet à part.
- **ligne 43** : « de Paris, quand le mois est fini dans chaque territoire, pour son forfait et ses factures au-delà ; aucune facture sans jour compté ; cette prestation à décomptes successifs est réalisée à l'expiratio »
  - Le mot « forfait » désigne dans la carte la base à 13 € ; ici, il désigne tout ce que la société paie d'avance : écrire « pour son abonnement du mois (forfait, fonctions, options) » (décision de Claude, option recommandée) (QR11).
- **ligne 44** : « de l'année comptées le mois écoulé, seulement s'il y en a (voir « Abonnements · formules », « Paiement chaque mois ou à l'année ») (décision de l'éditeur, précisée par Claude, option recommandée). »
  - Renvoi à renommer ; à l'année, les fonctions et la caisse sont aussi payées pour douze mois.
- **ligne 45** : « - Une ligne par prix : la formule, avec chaque établissement compris du mois nommé, avec ses jours ; chaque établissement en plus (nom et code figés, du … au …, « n jours sur N ») ; les comptes en p »
  - Lignes : « Forfait » (établissement compris nommé, avec ses jours), une ligne par fonction, ligne « Plafond de 79 € HT » en déduction quand il joue (décision de Claude, option recommandée) (QR3), établissements, comptes, factures, factures au-delà, caisses par établissement.
- **ligne 45** : « plus (nom et code figés, du … au …, « n jours sur N ») ; les comptes en plus ; les factures en plus ; les factures au-delà ; chaque ligne porte sa quantité et son prix unitaire HT ; un mois incomplet »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : La facture de PILIQI porte une ligne par caisse. À écrire : texte proposé à cet endroit : « chaque caisse active (son établissement nommé, nom et code figés, du … au …, « n jours sur N ») ; les ».
- **ligne 46** : « - Un mois où la formule a changé a une ligne par formule, chacune avec ses jours (prix × jours ÷ jours du mois), arrondie une fois ; les factures au-delà s'impriment sur leur ligne, avec leur nombre »
  - « Un mois où les fonctions ont changé : une ligne par fonction avec ses jours » ; plus d'une ligne par formule.
- **ligne 51** : « - TVA : la ligne de chaque établissement en plus prend le territoire de cet établissement, lu sur sa fiche à la fin de la période facturée, l'établissement étant celui auquel le service est fourni ; »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : Le service de la caisse est fourni à l'établissement : sa TVA suit son territoire (CGI, art. 259, 1°). À écrire : texte proposé à cet endroit : « et celle de chaque caisse prennent le territoire de leur ».
- **ligne 51** : « l'établissement étant celui auquel le service est fourni ; la formule, les comptes en plus, les factures en plus et au-delà et la ligne « Espace du cabinet » prennent le territoire du siège : 20 % en »
  - TVA au territoire du siège pour le forfait, les fonctions, la ligne de plafond, les comptes et les factures ; au territoire de l'établissement pour sa ligne et sa caisse ; « Espace du cabinet » : attend W28-abonnement.
- **ligne 54** : « qui a accès à tous les établissements la voient ; dans l'Étendue et la Complète, ils l'importent en charge de « Toute la société », le type « Abonnements et logiciels » proposé (voir « Facture électro »
  - Import en charge avec « Charges » prise.
- **ligne 54** : « » proposé (voir « Facture électronique (SUPER PDP) ») ; dans la Simple et l'Essentielle, sans charges, elle se lit et se télécharge dans les factures reçues, « À attribuer » la montrant « Facture de P »
  - Sans « Charges » : « Facture de PILIQI · sans « Charges » dans votre forfait », sans bouton d'import.
- **ligne 64** : « ou retirer le moyen de paiement, régler une facture due, changer la formule, les options, le nombre de factures ou le paiement (chaque mois ou à l'année), annuler une baisse à venir, résilier, annuler »
  - « Changer les fonctions, les options (caisse comprise)… » ; mêmes gardes ; renvoi « Abonnements · formules » à renommer.
- **ligne 74** : « ni une suspension, ni le nombre de factures choisi, ni une baisse de formule ne bloque jamais : la clôture de caisse et le ticket Z, l'e-reporting, la réception des factures, l'accusé de réception d'u »
  - « Ni un retrait de fonction » ne bloque jamais (liste inchangée) ; le plafond de 79 € ne bloque rien.
- **ligne 81** : « factures échues payé, reprend son abonnement le jour même, dans la formule, avec les comptes et le nombre de factures qu'elle avait le dernier jour compté, payés chaque mois, au prix de la formule dat »
  - Réactivation : mêmes fonctions, comptes, factures et caisses qu'au dernier jour compté, au prix de la version en vigueur.
- **ligne 81** : « abonnement le jour même, dans la formule, avec les comptes et le nombre de factures qu'elle avait le dernier jour compté, payés chaque mois, au prix de la formule datée en vigueur ce jour-là, ses étab »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : La réactivation dit ce que deviennent les caisses : elles reprennent comme elles étaient. À écrire : texte proposé à cet endroit : « comptes, les caisses au comptoir actives ».
- **ligne 82** : « - Changement de prix : une nouvelle formule datée, annoncée au propriétaire par e-mail, par bandeau et dans l'« À faire » trois mois avant sa date ; jusque-là, la résiliation est sans frais ; aucune »
  - « Une nouvelle version datée des prix » (forfait, fonction, option, plafond) annoncée trois mois avant.
- **ligne 91** : « - La tâche de facturation du mois lit les abonnements en cours (société, formule, état) ; puis, une société à la fois, par l'identifiant de la société, les périodes d'activité de ses seuls établisseme »
  - Tâche du mois : lit aussi les fonctions datées et les caisses ouvertes de la société (lecture hors portée à nommer), au lieu de la seule formule.
- **ligne 91** : « les périodes d'activité de ses seuls établissements, leur nom, leur code, leur territoire, leur date de création dans PILIQI et lequel est le siège, le territoire du siège gardé daté sur la société, e »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : La tâche de facturation doit lire les périodes de caisse : lecture hors portée à nommer. À écrire : texte proposé à cet endroit : « établissements et les périodes actives de leur caisse, ».
- **ligne 95** : « - La page publique des abonnements ne lit que les formules publiques, en vigueur et à venir, jamais une formule propre à une société ni aucune donnée d'une société (décision de Claude, option recomman »
  - Page publique : forfait, fonctions et options publics en vigueur et à venir, jamais un forfait propre à une société.
- **ligne 97** : « - Les quatre formules, leurs fonctions, leurs options, le forfait, les établissements, les comptes et les factures du forfait, les alertes, le changement de formule, ce que cache une baisse, les prix »
  - « Le forfait, les fonctions, les options, le plafond, les caisses… » ; « changement de formule », « baisse » réécrits.

## `/home/user/piliqiediteur/.claude/rules/achats-et-stock.md` (2)

- **ligne 20** : « ; sans caisse ouverte, le rachat ne se paie pas en espèces. »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : Un établissement « Objets d'occasion » sans caisse paie encore un rachat en espèces sous le plafond. À écrire : texte proposé à cet endroit : « espèces, sauf dans un établissement sans caisse active, où la sortie se note « Hors des caisses » (voir « Caisse et clôtures », « Caisse en option »). ».
- **ligne 113** : « ou libres, leurs quantités et un PU HT indicatif ; dans les formules qui l'ont (voir « Abonnements · formules »), « Proposer depuis le stock bas » propose, pour chaque produit suivi en stock, ni archi »
  - « Avec la fonction « Stock et fidélité » » : « Proposer depuis le stock bas ».

## `/home/user/piliqiediteur/.claude/rules/activites-et-limites.md` (3)

- **ligne 36** : « - devis (dans la Simple, émis par « Émettre » seulement ; « Envoyer par e-mail » et le lien du devis dans l'Essentielle et au-dessus), acomptes, factures, avoirs, paiements, relances ; »
  - Devis : émission dans le forfait ; « Envoyer par e-mail » et lien avec « Devis en ligne ».
- **ligne 37** : « - caisse sécurisée, caisses personnelles, clôtures et ticket Z ; débours ; »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : Les caisses personnelles ne sont plus dans « ce qu'a tout établissement ». À écrire : texte proposé à cet endroit : « clôtures et ticket Z ; caisse au comptoir et caisses personnelles en option, jamais dans un cabinet (voir « Caisse et clôtures », « Caisse en option ») ».
- **ligne 42** : « - charges dans l'Étendue et la Complète seulement ; paiement d'une facture par un lien avec Stripe dans la Complète seulement (voir « Abonnements · formules »). »
  - « Charges avec la fonction « Charges » ; paiement par lien avec la fonction « Paiement par lien » ».

## `/home/user/piliqiediteur/.claude/rules/administration-de-l-editeur.md` (9)

- **ligne 30** : « impayé, remboursement d'un crédit, écriture, changement et retrait d'une formule propre à une société (voir « Abonnements · formules »), correction du territoire d'un établissement, clôture d'une insc »
  - « Forfait propre à une société » (QR10).
- **ligne 32** : « de l'éditeur (décision de Claude, option recommandée). Elle part de la formule de la société, dont elle garde les fonctions, et fixe, datés, son prix mensuel HT, ses factures comprises par mois, le pr »
  - Forfait propre : part du forfait et des fonctions de la société, dont il garde les fonctions ; les fonctions ajoutables au prix public (décision de Claude, option recommandée) (QR10) ; prix mensuel HT, factures comprises et au-delà datés.
- **ligne 32** : « suivent « Changement de prix » (voir « Abonnements ») ; retirée, la société suit la formule dont elle part, aux prix du jour, avec ses options et au plus 480 factures en plus ; quand le propriétaire c »
  - « Retirée, la société suit le forfait et les fonctions d'avant ». Incohérence déjà présente : « au plus 480 » ici et « au plus 490 en plus » plus loin dans la ligne (la règle est 480, devis au-delà de 500) : à corriger.
- **ligne 32** : « jour, avec ses options et au plus 480 factures en plus ; quand le propriétaire choisit une des quatre formules dans « Changer votre formule et vos options », elle prend fin le jour où ce changement pr »
  - « Quitter le forfait propre pour le forfait et ses fonctions » est une baisse, le 1er du mois suivant ou à la fin de l'année payée.
- **ligne 46** : « établissements (nom, code, SIRET, territoire, activités, état), ses comptes (nom, rôle, adresse de connexion du propriétaire, double authentification en service ou non, dernière connexion), sa vérific »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : L'éditeur voit quels établissements ont une caisse (fiche de la société). À écrire : texte proposé à cet endroit : « caisse active ou non, état), ».
- **ligne 52** : « le compte naît administrateur de tous les établissements, sans autorisation de vente, et compte dans le forfait ; dans un cabinet, il naît membre du cabinet, sans rôle ; sans acceptation, il est retir »
  - « Compte dans les comptes de l'abonnement » (« forfait » désigne la base dans la carte) (QR11).
- **ligne 58** : « », « suspension par l'éditeur, de la société », et « Abonnements · formules », « Établissements du forfait ». »
  - Renvoi au fichier renommé ; une caisse d'un établissement suspendu suit son établissement (W27).
- **ligne 97** : « - De l'abonnement d'une société, la fiche montre sa formule, son paiement (chaque mois ou à l'année, jusqu'au …), ses établissements, ses comptes et son nombre de factures choisis, ses dates et son ét »
  - Fiche : forfait, fonctions prises, caisses ouvertes, comptes, factures choisis (au lieu de la formule), sans montant.
- **ligne 97** : « mois ou à l'année, jusqu'au …), ses établissements, ses comptes et son nombre de factures choisis, ses dates et son état, jamais le nombre de factures d'un mois ni un montant ; ses factures de PILIQI »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : La fiche de l'abonnement montre les caisses payées. À écrire : texte proposé à cet endroit : « caisses actives, ses comptes ».

## `/home/user/piliqiediteur/.claude/rules/cabinet-hors-des-etablissements.md` (2)

- **ligne 40** : « - En « Tenue dans PILIQI », les écritures que le cabinet passe sont celles de la société, dans sa comptabilité (`comptabilite.md`), jamais une production du cabinet ; la production comptable du ca »
  - La « Tenue dans PILIQI » demande la fonction « Comptabilité » du client, et le lien « Votre comptable » ; sans « Comptabilité », la production du cabinet porte sur les seuls dossiers non liés.
- **ligne 44** : « - La comptabilité de la société en « Tenue dans PILIQI », son FEC et l'export comptable de l'étape 5 sont au propriétaire du client, à l'expert-comptable déclaré et au cabinet lié, aux conditions de »
  - Comptabilité, FEC et « Tenue par mon cabinet » seulement avec « Comptabilité » ; sans elle, export des écritures (QR7) et journaux de « Ventes et achats ».

## `/home/user/piliqiediteur/.claude/rules/cabinets.md` (17)

- **ligne 15** : « - Dans la Complète du client (voir `abonnements-formules.md`), l'expert-comptable de la société, cabinet lié ou expert-comptable déclaré : l'un et l'autre ont les mêmes droits sur la société, dont il »
  - « Avec « Votre comptable » chez le client » ; comptabilité et FEC « compris » seulement avec « Comptabilité », charges avec « Charges », CA3 avec « TVA en temps réel ».
- **ligne 16** : « du cabinet de l'expert-comptable déclaré dans PILIQI : la « Tenue par mon cabinet », l'équipe et les rôles du dossier, sa production et sa vue miroir (« Mon cabinet »), et la télétransmission de la CA »
  - « Tenue par mon cabinet » demande aussi « Comptabilité » ; la CA3 télétransmise demande « TVA en temps réel » (avec « Charges ») (v8).
- **ligne 24** : « et clôtures, facture électronique par sa plateforme agréée). »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : Un cabinet n'a jamais de caisse (demande de l'éditeur) ; il garde la caisse sécurisée de ses factures d'honoraires. À écrire : texte proposé à cet endroit : « agréée), sans jamais de caisse au comptoir (voir « Caisse et clôtures », « Caisse en option »). ».
- **ligne 25** : « du cabinet à qui il y coche les autorisations de vente ; aucun compte d'un cabinet ne vend jamais chez un client. »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : Un cabinet n'a jamais de caisse (demande de l'éditeur) ; il garde la caisse sécurisée de ses factures d'honoraires. À écrire : texte proposé à cet endroit : « vente, sans caisse personnelle ».
- **ligne 35** : « ou d'une demande, rattachement d'une déclaration, prise de la Complète par une société dont l'invitation est « En attente ») à sa fin ; un cabinet est actif quand il n'est ni suspendu, ni résilié, ni »
  - Le lien naît à la prise de « Votre comptable » ; « voir Abonnements · formules, « Un cabinet … choisit » » : attend W28-abonnement.
- **ligne 46** : « » (décision de Claude) ; une invitation acceptée par une société qui n'a pas pris la Complète se montre « En attente », sans la raison, état que la base contraint avec les autres états de l'invitation »
  - « n'a pas pris « Votre comptable » » : « En attente ».
- **ligne 48** : « code d'activité. La personne les voit en lecture seule et ne choisit que son mot de passe et sa formule, sans vérification anti-robot ni « Je déclare agir pour cette entreprise », que le lien secret e »
  - « Ne choisit que son mot de passe et ses fonctions » (« Votre comptable » pré-coché, QR5).
- **ligne 52** : « - Sur la page de son invitation, la personne choisit aussi sa formule, la Complète proposée d'office, puis voit l'écran « Votre abonnement commence » ; accepter valide la société et commence l'abo »
  - Page d'invitation : fonctions, « Votre comptable » pré-coché (décision de Claude, option recommandée) (QR5) ; « Avec la Complète » devient « Avec « Votre comptable » », « avec une autre formule » devient « sans « Votre comptable » ».
- **ligne 52** : « faire » du propriétaire, dans l'espace de la société, dit « [Cabinet] attend votre lien : le lien avec un cabinet est dans la Complète. », rangée « En attente », avec « Changer votre formule et vos op »
  - « À faire » : « [Cabinet] attend votre lien : il demande « Votre comptable ». » avec « Ajouter « Votre comptable » » (QR6).
- **ligne 52** : « ; le propriétaire les règle ensuite dans « Mon cabinet ». La fenêtre où la société prend la Complète envoie l'invitation qu'elle a lue ; la transaction verrouille la ligne de la société et relit l'inv »
  - Fenêtre « Ajouter « Votre comptable » » : mêmes gardes et messages (« si vous ajoutez « Votre comptable » maintenant, elle prend fin, sans lien ») ; tests de concurrence renommés.
- **ligne 54** : « - Une demande de rattachement reçue par une société hors de la Complète s'affiche aussi dans l'« À faire » de son propriétaire, dans l'espace de la société ; sa page propose « Passer à la Complète »
  - Société sans « Votre comptable » : « Ajouter « Votre comptable » et accepter », un seul geste.
- **ligne 55** : « - Le propriétaire d'une société inscrite, dans la Complète et non résiliée, peut aussi désigner lui-même un cabinet vérifié, cherché par SIREN ou par nom ; le lien naît quand le propriétaire du cabi »
  - Désigner un cabinet demande « Votre comptable » ; hors d'elle : « Le lien avec un cabinet demande « Votre comptable ». » avec « Ajouter » (QR6).
- **ligne 74** : « de la société déclare, en redonnant son mot de passe, dans une société validée, dans la Complète, qui n'est ni un cabinet, ni résiliée, ni close, ni révoquée ; une société suspendue dans la Complète l »
  - Déclarer un expert-comptable demande « Votre comptable ».
- **ligne 92** : « déclaré a fait dans l'espace de la société : la comptabilité générale de chaque exercice (écritures, lettrages, immobilisations, clôtures, comptes annuels, FEC), les charges et les déclarations de TVA »
  - La copie au rattachement porte la comptabilité, les charges et les CA3 qui existent ; sans « Comptabilité » il n'y a que les écritures générées (QR7).
- **ligne 93** : « - La copie d'un exercice « Tenue dans PILIQI » est une archive en lecture seule du dossier, datée « Copie du JJ/MM/AAAA : la comptabilité de la société fait foi », où ne s'ajoute aucune écriture ; »
  - Ne concerne que les sociétés avec « Comptabilité » ; la « Tenue par mon cabinet » demande aussi « Votre comptable ».
- **ligne 97** : « - L'abonnement d'un cabinet suit sa formule, comme celui de toute société : ses établissements comptent comme ceux de toute société et ses membres comme ses comptes, l'espace du cabinet étant dans c »
  - Attend W28-abonnement (abonnement du cabinet à part, page dédiée) : ne rien écrire ici pour le cabinet d’ici là. « Suit sa formule », « dans chaque formule » à retirer.
- **ligne 97** : « expert-comptable, paie le sien ; le lien et la déclaration ne valent que dans la Complète du client, et un client qui la quitte voit le lien finir le jour où la baisse prend effet (décision de Claude, »
  - « Le lien et la déclaration ne valent qu'avec « Votre comptable » chez le client ; un client qui la retire voit le lien finir le jour où le retrait prend effet ».

## `/home/user/piliqiediteur/.claude/rules/caisse-et-clotures.md` (10)

- **ligne 16** : « - Caisse et clôtures : une seule caisse par établissement. »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : La caisse n'est plus donnée d'office : elle se propose, puis s'active ou non. À écrire : texte proposé à cet endroit : « établissement, en option et désactivée à la création de l'établissement (ci-dessous, « Caisse en option »). ».
- **ligne 17** : « établissement, cabinet d'expertise comptable compris, a la caisse sécurisée, ses clôtures et son ticket Z, même quand la loi ne l'exige pas : société dispensée par la loi (franchise en base, rembourse »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : Le registre signé, les clôtures et le ticket Z restent partout : un logiciel de facturation qui enregistre les paiements de particuliers est un système de caisse (BOI-TVA-DECLA-30-10-30, § 1, 30 et 40), et la clôture du jour porte l'e-reporting. À écrire : texte proposé à cet endroit : « avec ou sans caisse au comptoir active, a ».
- **ligne 18** : « a coché « Je vends moi-même ici » dans un établissement y a une caisse personnelle à son nom, ouverte dans un seul établissement à la fois, comme un administrateur autorisé à vendre ; ses ventes et se »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : La caisse personnelle n'existe que là où la caisse au comptoir est active. À écrire : texte proposé à cet endroit : « dont la caisse est active y ».
- **ligne 24** : « de paiement que vous n'acceptez pas. » (décision de Claude). »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : Les moyens de paiement acceptés servent aussi aux factures : ils restent réglables sans caisse. À écrire : texte proposé à cet endroit : « Claude) ; sans caisse active, la page se réduit à ces moyens et s'appelle « Moyens de paiement » (décision de Claude, option recommandée). ».
- **ligne 38** : « - L'établissement clôture sa journée par un bouton, selon les autorisations, sans jamais être bloqué par une caisse personnelle restée ouverte : la clôture du jour la ferme d'office, avec la menti »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : Sans caisse, la journée se clôt d'elle-même à minuit, sans bouton (règle nouvelle « Caisse en option »). À écrire : texte proposé à cet endroit : « dont la caisse est active clôture ».
- **ligne 84** : « - Le menu des relevés de caisse s'appelle « Ma caisse » pour qui tient une caisse sans voir les relevés de toute l'équipe, « Les caisses » pour les autres, qui y voient aussi les caisses encore ou »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : « Ma caisse » et « Les caisses » n'existent que là où il y a, ou il y a eu, une caisse. À écrire : texte proposé à cet endroit : « Dans un établissement dont la caisse est active, ou qui en a eu une, le ».
- **ligne 85** : « encore ouvertes de chaque établissement de sa portée où il voit les relevés de toute l'équipe. »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : « Ma caisse » et « Les caisses » n'existent que là où il y a, ou il y a eu, une caisse ; pour la page « Les caisses » de l'espace de la société. À écrire : texte proposé à cet endroit : « qui a ou a eu une caisse, où ».
- **ligne 108** : « Z n'est produit tant qu'il est fermé ; à sa réouverture, sa caisse reprend au premier jour non clôturé, avec le même registre, les mêmes séries et les mêmes grands totaux. »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : Ici « caisse » voulait dire le registre et les clôtures ; la caisse au comptoir suit sa propre règle. À écrire : texte proposé à cet endroit : « ses clôtures reprennent au premier jour non clôturé, avec le même registre, les mêmes séries et les mêmes grands totaux, et sa caisse au comptoir dans l'état où il l'a laissée (ci-dessous, « Caisse en option »). ».
- **ligne 115** : « l'administration ; PILIQI dit partout « caisse sécurisée », jamais « certifiée », faute de certificat d'un organisme accrédité. »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : Le nouveau nom du menu sans caisse ne contredit plus cette règle. À écrire : texte proposé à cet endroit : « » (« Registre sécurisé » au menu d'un établissement sans caisse active, ci-dessous, « Caisse en option »), ».
- **ligne 119** : « les relevés et l'« Encaissé » de la clôture se recoupent. Un paiement en espèces, d'où qu'il se note (caisse, fiche d'un document, « Nouveau paiement »), exige la caisse personnelle ouverte de qui le »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : Sans caisse, les espèces ne peuvent pas exiger une caisse personnelle ouverte : elles se notent hors des caisses. À écrire : texte proposé : etude-w20/travail/W27/propositions-regles.json, même ligne.

## `/home/user/piliqiediteur/.claude/rules/catalogue.md` (1)

- **ligne 83** : « - Remise de fidélité : dans les formules qui l'ont (voir « Abonnements · formules »), l'établissement fixe dans ses paramètres « Prix de vente » un seuil en euros HT et un pourcentage, réglage daté, »
  - « Avec la fonction « Stock et fidélité » » (lois-a-relire cite cette phrase : mettre la citation à jour).

## `/home/user/piliqiediteur/.claude/rules/charges-et-tva.md` (5)

- **ligne 12** : « - Charges et TVA : dans toute société de l'Étendue ou de la Complète (voir « Abonnements · formules »), cabinet d'expertise comptable compris, une page « Charges » dans l'espace de la société, que l'e »
  - « Dans toute société qui a la fonction « Charges » » (elle s'ajoute avec « TVA en temps réel » ou « Comptabilité ») ; cabinet : attend W28.
- **ligne 17** : « - Le propriétaire ne valide que quand aucun comptable ne valide les charges de sa société (ni lien actif avec un cabinet vérifié et actif (ni suspendu, ni résilié, ni révoqué, ni clos, ni effacé) »
  - Un comptable ne valide que si la société a « Votre comptable » et « Charges » ; sinon le propriétaire valide.
- **ligne 19** : « - Le cabinet lié et l'expert-comptable déclaré ont par défaut « Charges : voir, ajouter, saisir et valider », que le client retire à son gré ; ils voient, ajoutent, valident, corrigent et renvoien »
  - Valent seulement avec « Charges » (et « Votre comptable ») chez le client.
- **ligne 94** : « les indemnités kilométriques et « Importer en charge » sont dans l'Étendue et la Complète (voir « Abonnements · formules ») ; dans l'Étendue comme dans la Complète, le propriétaire valide tant qu'aucu »
  - « Avec la fonction « Charges » ».
- **ligne 94** : « (ci-dessus, « Le propriétaire ne valide que quand ») ; dans la Complète, avec un cabinet lié ou un expert-comptable déclaré qui a « Charges : voir, ajouter, saisir et valider », lui seul valide, sauf »
  - « Avec « Votre comptable » », lui seul valide ; « dans l'Étendue comme dans la Complète » disparaît : la validation du propriétaire vaut tant qu'il n'y a pas « Votre comptable ».

## `/home/user/piliqiediteur/.claude/rules/comptabilite-cloture-banque-et-tresorerie.md` (3)

- **ligne 49** : « les factures à encaisser des établissements de sa portée, la TVA estimée par `TvaDeLaPeriode` et les échéances que PILIQI connaît (la CA3, au jour saisi). »
  - La TVA estimée de la « Trésorerie » ne se montre qu'avec « TVA en temps réel » (v8) ; les charges à venir qu'avec « Charges » ; la page demande la fonction « Trésorerie ».
- **ligne 50** : « - Son onglet « Semaines à venir », dans les formules qui l'ont (voir « Abonnements · formules »), montre treize semaines du lundi au dimanche, la semaine en cours d'abord, sans aucun montant saisi à »
  - « Avec la fonction « Trésorerie » ».
- **ligne 54** : « - Trésorerie et CA3 (décision de Claude, option recommandée) : l'échéance « TVA de [mois] (CA3) », ou « TVA du [n]e trimestre [année] (CA3) » au trimestriel, montre la ligne 32 de la CA3 que le cabine »
  - Sans « TVA en temps réel », aucune échéance de TVA dans la « Trésorerie » (décision de Claude, option recommandée).

## `/home/user/piliqiediteur/.claude/rules/comptabilite.md` (11)

- **ligne 12** : « - Dans la Complète (voir « Abonnements · formules »), PILIQI tient toute la comptabilité générale de la société, même sans cabinet lié, hors l'entreprise individuelle au régime micro (voir « Régime mi »
  - « Avec la fonction « Comptabilité » » (15 € HT) ; hors micro sans réel enregistré (grisée).
- **ligne 13** : « - Dans les autres formules, chaque exercice est « Tenue hors de PILIQI » (ci-dessous, « Tenue hors de PILIQI par mon expert-comptable ») : les écritures générées se font toujours et s'exportent au f »
  - « Sans « Comptabilité » » ; « la TVA en temps réel … et la « Trésorerie » de l'Étendue marchent sans elle » : chacune avec sa fonction.
- **ligne 13** : « recommandée ; régime micro : décision de l'éditeur). Hors de la Complète, l'export se télécharge par le propriétaire seul, avec la double authentification, et s'inscrit au journal d'audit de la sociét »
  - Sans « Comptabilité », export par le propriétaire et, avec « Votre comptable », par le comptable lié ou déclaré (décision de Claude, option recommandée) (QR7).
- **ligne 14** : « - Le FEC de la société se produit et se télécharge par le propriétaire ou par l'expert-comptable de la société, déclaré ou cabinet lié, le cabinet lié depuis le dossier de ce client, où il produit aus »
  - Le FEC (nom légal) demande « Comptabilité » ; un comptable n'existe qu'avec « Votre comptable ».
- **ligne 15** : « - Dans la Complète, le propriétaire choisit, depuis l'espace de sa société, la tenue de chaque exercice (décision de Claude, option recommandée) : »
  - « Avec « Comptabilité » » ; la « Tenue par mon cabinet » demande en plus « Votre comptable ».
- **ligne 16** : « - « Tenue dans PILIQI », par défaut ; »
  - « Par défaut » seulement avec « Comptabilité » ; sans elle, « Tenue hors de PILIQI ».
- **ligne 17** : « - « Tenue par mon cabinet », seulement quand le lien ouvre au cabinet tous les établissements, présents et futurs, les cases des factures, des paiements, des avoirs, des clôtures de caisse, des fact »
  - Ajouter : et la société a « Comptabilité », « Votre comptable » et « Charges » (« Charges » s'ajoute d'elle-même).
- **ligne 18** : « Dans tout exercice « Tenue hors de PILIQI », dans la Complète comme dans les autres formules, personne ne tient la comptabilité dans PILIQI : les gestes et les « À faire » de « qui tient la comptabili »
  - « Avec comme sans « Comptabilité » ».
- **ligne 19** : « « qui tient la comptabilité » des règles qui suivent, le propriétaire et l'expert-comptable de la société, déclaré ou cabinet lié, avec la double authentification pour la clôture et le FEC ; l'adminis »
  - Le comptable tient la comptabilité seulement avec « Votre comptable » et « Comptabilité » chez le client.
- **ligne 20** : « L'expert-comptable de la société, déclaré ou cabinet lié, n'ouvre la comptabilité de la société, n'en lit aucune écriture et n'en produit aucun FEC que quand la déclaration ou le lien lui ouvre ce que »
  - Ajouter la condition « Comptabilité » prise.
- **ligne 21** : « - Dans le cabinet lié, depuis le dossier de ce client, ces gestes suivent les rôles du dossier (`cabinets.md`) : l'assistant saisit au brouillard ; le collaborateur comptable saisit, valide, extourn »
  - Ces gestes supposent « Votre comptable » et « Comptabilité » chez le client.

## `/home/user/piliqiediteur/.claude/rules/comptes-et-equipe.md` (3)

- **ligne 33** : « utiliser un bon d'avoir, vendre sans stock) et une caisse personnelle ; ses ventes sont à son nom, comme celles de tout vendeur, et comptent au tableau de bord « Vendeurs ». »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : « Je vends moi-même ici » sert aussi aux factures : seule la caisse personnelle dépend de l'option. À écrire : texte proposé à cet endroit : « et, là où la caisse de l'établissement est active, ».
- **ligne 93** : « - Caisse : un compte autorisé à vendre n'encaisse que dans un établissement à la fois ; un administrateur ou un membre du cabinet autorisé à vendre dans plusieurs établissements, comme le propriétai »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : La règle d'une caisse ouverte à la fois ne vise que les établissements qui ont une caisse. À écrire : texte proposé à cet endroit : « Caisse, là où elle est active ».
- **ligne 101** : « de l'abonnement, régler une facture de PILIQI due, changer la formule, les options, le nombre de factures ou le paiement (chaque mois ou à l'année), annuler une baisse à venir, résilier l'abonnement, »
  - « Changer les fonctions, les options… » (gestes réservés au propriétaire).

## `/home/user/piliqiediteur/.claude/rules/connexion-et-securite.md` (1)

- **ligne 44** : « de l'abonnement, régler une facture de PILIQI due, changer la formule, les options, le nombre de factures ou le paiement (chaque mois ou à l'année), annuler une baisse à venir, résilier l'abonnement, »
  - « Changer les fonctions, les options (dont la caisse)… ».

## `/home/user/piliqiediteur/.claude/rules/declaration-de-tva.md` (4)

- **ligne 23** : « ou expert-comptable déclaré dans l'espace de la société, voit la TVA de la société quand son lien ou sa déclaration couvre tous les établissements de la société et lui accorde « Charges : voir, ajoute »
  - Ne vaut qu'avec « Votre comptable » ET « TVA en temps réel » (sinon pas de page « TVA ») (décision de Claude, option recommandée) (QR8).
- **ligne 24** : « - Elle porte le bloc du crédit de TVA ; avec un cabinet lié, aussi la CA3 de la période, avec son échéance, les étapes de son circuit et chaque ligne avec ce qu'elle veut dire, puis les déclaratio »
  - La page et la CA3 demandent « TVA en temps réel » (avec « Charges ») (QR8).
- **ligne 27** : « - Le cabinet lié prépare la CA3 de la société dans le dossier de ce client : le collaborateur comptable ou le chef de mission la prépare, le chef de mission la valide et l'envoie au client pour ac »
  - Préparer la CA3 demande chez le client « TVA en temps réel », « Charges » et « Votre comptable » (v8) (QR8).
- **ligne 52** : « - CA3 notée : une société sans cabinet lié, un cabinet d'expertise comptable pour sa propre TVA compris, note chaque CA3 qu'elle a déposée hors de PILIQI : sa période, sa ligne 26 (remboursement d »
  - CA3 notée : avec « TVA en temps réel » ; sans elle, ni page ni note (décision de Claude, option recommandée).

## `/home/user/piliqiediteur/.claude/rules/demandes-repetees.md` (2)

- **ligne 14** : « remboursement de la détaxe, envoi, fermeture de caisse, clôture du jour, validation d'achat, prorata prévisionnel et CA3 notée porte un jeton unique, lié au contenu de la demande (celui de la caisse e »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : Le geste porte un jeton, comme tout changement d'option. À écrire : texte proposé à cet endroit : « activation, désactivation d'une caisse au comptoir ou annulation de sa désactivation, clôture ».
- **ligne 32** : « changer ou retirer le moyen de paiement de l'abonnement, changer la formule, les options, le nombre de factures ou le paiement (chaque mois ou à l'année) et annuler une baisse à venir, ces derniers av »
  - « Changer les fonctions, les options… » ; chaque ajout ou retrait de fonction porte son jeton et son avant/après.

## `/home/user/piliqiediteur/.claude/rules/devis.md` (2)

- **ligne 73** : « - Dans la Simple, un devis s'émet par « Émettre » seulement (remis en main propre, imprimé ou envoyé hors de PILIQI) et l'établissement note l'accord ou le refus ; « Envoyer par e-mail », le lien du d »
  - Sans « Devis en ligne » : « Émettre » seulement ; avec « Devis en ligne » : envoi, lien, réponse en ligne, location par le même lien (« Essentielle et au-dessus » disparaît).
- **ligne 73** : « déjà envoyé par son lien reste acceptable jusqu'à sa date quand la société baisse (décision de l'éditeur, précisée par Claude, option recommandée). »
  - « Quand la société retire la fonction ».

## `/home/user/piliqiediteur/.claude/rules/documents-de-vente.md` (3)

- **ligne 30** : « - « TK » : tickets, à la caisse ou faits hors de la caisse ; »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : Le ticket est le document du comptoir : sans caisse, les ventes sont des factures (question Q2 de W27, option a). À écrire : texte proposé à cet endroit : « caisse, seulement dans un établissement dont la caisse est active (voir « Caisse et clôtures », « Caisse en option ») ».
- **ligne 45** : « l'adresse de l'établissement. Les tickets restent possibles. »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : Sans caisse active, il n'y a pas de ticket. À écrire : texte proposé à cet endroit : « possibles là où la caisse est active. ».
- **ligne 103** : « - Une facture ou un ticket fait hors de la caisse s'émet et s'encaisse d'un seul geste (« Émettre et encaisser »), en un ou plusieurs modes, en tout ou en partie. »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : Un ticket n'existe que là où la caisse est active. À écrire : texte proposé à cet endroit : « facture, ou un ticket là où la caisse est active, ».

## `/home/user/piliqiediteur/.claude/rules/ecrans.md` (2)

- **ligne 100** : « client, comptes des membres, journal d'audit du cabinet, abonnement, données personnelles, assistance) ; chaque page, « Portefeuille » et « Télécharger les documents » compris, n'y montre que les doss »
  - Attend W28-abonnement (cabinet à part) : ne rien écrire ici pour le cabinet d’ici là. Menu du cabinet : entrée « Abonnement » vers la page dédiée au cabinet.
- **ligne 101** : « écrans de tout établissement, caisse sécurisée, clôtures, « Les caisses » et e-reporting compris (voir « Caisse et clôtures ») (décision de Claude, option recommandée). »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : Le menu d'un cabinet n'a plus « Les caisses » ; celui d'un établissement sans caisse non plus. À écrire : texte proposé à cet endroit : « clôtures et e-reporting compris, et ceux de la caisse au comptoir là où elle est active, jamais dans un cabinet (voir « Caisse et clôtures », « Caisse en option ».

## `/home/user/piliqiediteur/.claude/rules/emails-audit-fichiers.md` (2)

- **ligne 38** : « société et paramètres des établissements, leurs activités et la case « Je vends moi-même ici » du propriétaire compris) s'inscrivent au journal d'audit de la société. »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : Activer et désactiver une caisse s'inscrit au journal d'audit. À écrire : texte proposé à cet endroit : « activités, l'activation de leur caisse ».
- **ligne 49** : « de paiement ajouté, changé ou retiré, facture due réglée, formule, options, nombre de factures ou paiement changés, avec l'avant et l'après, baisse à venir annulée, résiliation, résiliation à venir an »
  - « Fonctions, options, caisse, nombre de factures ou paiement changés, avec l'avant et l'après ».

## `/home/user/piliqiediteur/.claude/rules/facture-electronique.md` (2)

- **ligne 43** : « en charge autoliquidée (voir « Charges et TVA ») ; dans la Simple et l'Essentielle, elle se range, se lit et se télécharge, sans import (ci-dessous, « une facture reçue de frais se range ») (décision »
  - « Sans « Charges », elle se range, se lit et se télécharge, sans import ».
- **ligne 124** : « - « Importer en charge » est dans l'Étendue et la Complète (voir « Abonnements · formules ») ; dans la Simple et l'Essentielle, une facture reçue de frais se range, se lit et se télécharge, sans impor »
  - « Importer en charge » avec « Charges » ; sans elle, pas d'import.

## `/home/user/piliqiediteur/.claude/rules/guichet-unique-oss.md` (1)

- **ligne 90** : « client, la déclaration préparée, ses notes et son registre sont dans chaque formule ; la page « Guichet unique (OSS) » se trouve depuis « Ventes à distance dans l'Union », et aussi depuis la page « TV »
  - « Dans le forfait » ; « depuis la page « TVA » là où la formule l'a » : avec « TVA en temps réel ».

## `/home/user/piliqiediteur/.claude/rules/hebergement-chantiers-location.md` (2)

- **ligne 55** : « par « Mettre sur la chambre », au lieu de l'encaisser ; une ligne ajoutée ne s'efface jamais : elle s'annule par une ligne tracée, inscrite au journal des événements (voir « Caisse et clôtures »). »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : Un hébergement sans caisse note encore les consommations de ses clients. À écrire : texte proposé à cet endroit : « l'encaisser, ou, sans caisse active, la page du séjour par « Ajouter une consommation » (décision de Claude, option recommandée) ».
- **ligne 57** : « le séjour » émet un seul ticket ou une seule facture, aux prix notés sur le séjour : les nuitées, les consommations et la taxe de séjour, chaque ligne calculée une seule fois à l'émission, comme toute »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : Sans caisse, pas de ticket (question Q2 de W27, option a). À écrire : texte proposé à cet endroit : « facture (une facture sans caisse active), ».

## `/home/user/piliqiediteur/.claude/rules/inscription-et-verification.md` (3)

- **ligne 51** : « son identité, ses établissements et les membres du cabinet. »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : Pas de caisse avant la validation. À écrire : texte proposé à cet endroit : « cabinet ; aucune caisse au comptoir ne s'active avant la validation (voir « Caisse et clôtures », « Caisse en option »). ».
- **ligne 71** : « avoirs, paiements, relances, caisse sécurisée et clôtures, facture électronique) ; qui y vend suit « Cabinets d'expertise comptable » et « Comptes et équipe ». »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : Un cabinet n'a jamais de caisse. À écrire : texte proposé à cet endroit : « sans caisse au comptoir, facture ».
- **ligne 72** : « archivage valent pour tout établissement, cabinet compris. »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : La couche légale ne dépend pas de l'option. À écrire : texte proposé à cet endroit : « compris, avec ou sans caisse au comptoir (voir « Caisse et clôtures », « Caisse en option »). ».

## `/home/user/piliqiediteur/.claude/rules/integrations-et-paiement-en-ligne.md` (1)

- **ligne 34** : « du lien toutes les cinq secondes, au plus quinze minutes. Hors de la Complète, le mode ne se montre pas ; dans la Complète sans compte connecté, il se montre grisé : « Le paiement en ligne demande un »
  - « Sans « Paiement par lien », le mode ne se montre pas ; avec elle et sans compte connecté, il se montre grisé ».

## `/home/user/piliqiediteur/.claude/rules/isolation-cabinets.md` (1)

- **ligne 21** : « - pour préparer la CA3 d'un client lié, pour les membres de l'équipe du dossier qui la préparent, l'état de suspension ou de résiliation de la société, le seul fait qu'elle a noté une CA3 pour une »
  - Lecture permise seulement si le client a « TVA en temps réel » (avec « Charges ») et « Votre comptable » (QR8).

## `/home/user/piliqiediteur/.claude/rules/isolation-espace-de-la-societe.md` (3)

- **ligne 51** : « proposition menant au document dans son établissement ; sur la page « Trésorerie », pour les mêmes personnes, les espèces des caisses et le total des factures à encaisser de chaque établissement de le »
  - Page « Trésorerie » : avec la fonction « Trésorerie » ; les espèces des caisses seulement pour les établissements qui ont ou ont eu une caisse.
- **ligne 54** : « - la comptabilité de la société, dans son espace seulement, et pour le cabinet lié dans le dossier de ce client (voir « Comptabilité de la société ») : l'écriture générée d'un document s'écrit dan »
  - Seulement avec « Comptabilité » ; sans elle, seul l'export des écritures se lit.
- **ligne 73** : « proposition menant à l'achat dans son établissement ; l'onglet « Semaines à venir » de la « Trésorerie » ne lit, pour qui voit les finances, que des montants par semaine, sans nom ni numéro, dans `tot »
  - Avec la fonction « Trésorerie » ; les charges de ces semaines seulement avec « Charges ».

## `/home/user/piliqiediteur/.claude/rules/isolation-et-lectures.md` (2)

- **ligne 42** : « - son abonnement, ses suspensions, les références de ses moyens de paiement de l'abonnement, et les factures et avoirs de PILIQI qui lui sont adressés, leurs lignes, leurs paiements et leurs relance »
  - Ajouter les fonctions, options et caisses datées de la société à ce qu'elle lit d'elle-même ; les lignes de facture d'une caisse visent leur établissement.
- **ligne 79** : « - Abonnements (tâche de facturation du mois, notifications du prestataire d'encaissement, relances et suspension pour impayé, page publique des abonnements, page « Abonnement » et factures de PILIQI »
  - Nommer dans `abonnements.md` la lecture par la tâche du mois des fonctions datées et des périodes de caisse de la société traitée, filtrée par elle.

## `/home/user/piliqiediteur/.claude/rules/livre-de-police-et-occasion.md` (1)

- **ligne 86** : « ; en espèces, il sort de la caisse ouverte de qui le note et suit le plafond ci-dessus ; une erreur se corrige par une contre-passation liée (décision de Claude). »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : La couche légale ne dépend pas de l'option ; pour le règlement d'un déposant. À écrire : texte proposé à cet endroit : « note, ou « Hors des caisses » sans caisse active, ».

## `/home/user/piliqiediteur/.claude/rules/lois-a-relire.md` (2)

- **ligne 50** : « entre 95 % et 100 % du prix fixé par l'éditeur. Règle : `catalogue.md`, « Remise de fidélité : dans les formules ». »
  - Citation à mettre à jour quand la phrase de catalogue change.
- **ligne 183** : « terme fixé » et « Sans faute de la société, l'éditeur » ; `abonnements-formules.md`, « Les conditions générales, acceptées avant ». »
  - Renvoi au fichier : garder la citation exacte à jour si le fichier ou la phrase est renommé ; les lois relues (L83) valent pour la carte.

## `/home/user/piliqiediteur/.claude/rules/nouveau-piliqi.md` (2)

- **ligne 31** : « fichier de règles dans un lot, retire L81 (API refusée), réécrit L82 (compte Stripe de la société, Stripe seul) et L83 (quatre formules, options, factures comptées, paiement à l'année), et ajoute les »
  - Relevé des lots : L83 = « la carte : forfait, neuf fonctions, plafond, caisses » ; L90 = fonctions et garde.
- **ligne 37** : « il n'a ni droits ni rôles à montrer, seulement des textes, les formules d'abonnement et la présentation du logiciel, fluide, simple, moderne et convaincante pour les sociétés. »
  - « Le forfait, les fonctions et leurs prix ».

## `/home/user/piliqiediteur/.claude/rules/paiements-et-avoirs.md` (6)

- **ligne 17** : « les accepte pas les retire dans les réglages de sa caisse (voir « Caisse et clôtures », « Réglages de la caisse » ; décision de Claude). »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : Sans caisse, les moyens se règlent dans « Moyens de paiement ». À écrire : texte proposé à cet endroit : « caisse, ou dans ses « Moyens de paiement » sans caisse active ».
- **ligne 29** : « autres moyens se retirent dans les réglages de la caisse (voir « Caisse et clôtures ») (décision de Claude). »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : Sans caisse, les moyens se règlent dans « Moyens de paiement ». À écrire : texte proposé à cet endroit : « caisse, ou dans les « Moyens de paiement » sans caisse active ».
- **ligne 63** : « ouverte de qui la note, dont le relevé la compte à part, et elle est refusée au-delà de 1 000,00 € (code monétaire et financier, L. 112-6, plafond des espèces ci-dessus) (décision de Claude). »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : Un remboursement en espèces reste possible sans caisse. À écrire : texte proposé à cet endroit : « ou, sans caisse active, se note « Hors des caisses », et ».
- **ligne 66** : « bordereau, comptée à part dans la clôture du jour (étape 3) ; elle porte son jeton de demande répétée et s'inscrit au journal d'audit, comme le visa (voir « Territoires et ventes hors de France », « D »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : Le visa d'une détaxe peut arriver des mois après la vente, quand la caisse n'est plus active : le remboursement reste possible. À écrire : texte proposé à cet endroit : « 3), et « Hors des caisses » quand la caisse a été désactivée depuis le ticket (voir « Caisse et clôtures », « Caisse en option ») ».
- **ligne 69** : « d'imputer son crédit sur une prochaine vente à la caisse, quel qu'en soit le client, ou sur un ticket du client comptoir resté dû, avec au moins une part payée, qui signe l'imputation et dont la contr »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : Un bon d'avoir garde sa valeur pour le client après la désactivation de la caisse. À écrire : texte proposé à cet endroit : « ou, la caisse désactivée, sur une facture de l'établissement, quel ».
- **ligne 83** : « dans sa caisse ouverte, qui le compte à part (voir « Caisse et clôtures ») ; un dépôt rendu en espèces sort de cette caisse, et jamais plus n'est rendu que ce qui a été reçu. »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : Un établissement « Location » sans caisse reçoit et rend ses dépôts de garantie. À écrire : texte proposé à cet endroit : « part, ou « Hors des caisses » sans caisse active ».

## `/home/user/piliqiediteur/.claude/rules/production-comptable-du-cabinet.md` (3)

- **ligne 16** : « lié, celle d'un exercice « Tenue par mon cabinet » ; en « Tenue dans PILIQI », il tient la comptabilité de la société, sans copie de travail dans le dossier (voir « Comptabilité de la société ») ; la »
  - « Tenue dans PILIQI » et « Tenue par mon cabinet » demandent « Comptabilité » chez le client lié ; sans elle, pas de tenue d'un exercice de ce client.
- **ligne 23** : « - « Tenue par mon cabinet » (décision de Claude, option recommandée) : »
  - Ajouter la condition : le client a « Comptabilité » et « Votre comptable » ; « Comptabilité » retirée, la tenue finit (QR9).
- **ligne 38** : « - En « Tenue par mon cabinet », les comptes annuels et la liasse remis deviennent ceux de la société, comme son FEC ; en « Tenue dans PILIQI », les comptes annuels sont ceux de la société, et l'atte »
  - Comptes annuels « de la société » seulement quand elle a « Comptabilité » (ou le cabinet les produit dans le dossier d'un client non lié).

## `/home/user/piliqiediteur/.claude/rules/prorata-et-credit-de-tva.md` (1)

- **ligne 8** : « à part pour la taille ; les deux se lisent ensemble, et ce qui vaut pour la page « Charges » (formules, comptes et droits) vaut ici. »
  - « (fonctions, comptes et droits) » : avec « Charges ».

## `/home/user/piliqiediteur/.claude/rules/regime-micro-et-reel.md` (7)

- **ligne 12** : « Régime d'imposition des bénéfices »), PILIQI ne lui tient, dans chaque formule, que ses livres obligatoires, son livre des recettes et, s'il le doit, son registre des achats (C. com., L. 123-28 et D. »
  - « Dans le forfait » ; « dès le jour où un régime réel s'applique, PILIQI tient ce que la loi demande, selon la formule » : avec la fonction « Comptabilité » ; « Comptabilité » grisée au micro (consigne), sauf réel enregistré.
- **ligne 26** : « enregistré pour une date à venir se montre « À venir » ; dès son enregistrement, dans la Complète, la tenue du premier exercice se choisit et son bilan d'ouverture se prépare en brouillon, qui ne se v »
  - « Avec « Comptabilité » » ; « hors de la Complète » : sans elle.
- **ligne 28** : « - dans la Complète, la comptabilité générale de la société, la tenue de chaque exercice au choix du propriétaire (voir « Comptabilité de la société », « Dans la Complète, le propriétaire choisit »), »
  - « Avec « Comptabilité » ».
- **ligne 29** : « - dans les autres formules, chaque exercice est « Tenue hors de PILIQI » (voir « Comptabilité de la société », « Dans les autres formules ») ; la page de la comptabilité dit au propriétaire « Votre »
  - « Sans « Comptabilité » » ; message « … que PILIQI tient avec « Comptabilité ». » et « Changer vos fonctions » (QR6).
- **ligne 29** : « au régime réel : la loi lui demande une comptabilité. Dans PILIQI, la Complète la tient avec votre comptable. Choisissez la formule qui vous convient. », avec « Changer votre formule et vos options » »
  - Message du passage au réel : « Dans PILIQI, « Comptabilité » la tient ; « Votre comptable » la partage avec votre comptable. Ajoutez les fonctions qui vous conviennent. » (décision de Claude, option recommandée) (QR6) ; il reste jusqu'à l'ajout de « Comptabilité » ou « J'ai compris ».
- **ligne 30** : « la veille ; une date d'effet passée fait lister, à qui tient la comptabilité, ou au propriétaire hors de la Complète, les livres déjà téléchargés pour des jours passés au réel. »
  - « Sans « Comptabilité » ».
- **ligne 31** : « des éditions, comme le grand livre, jamais des écritures ; hors de la Complète, « Recettes » de l'espace de la société dit : « Cette liste ne remplace pas votre livre-journal des recettes et des dépen »
  - « Sans « Comptabilité » ».

## `/home/user/piliqiediteur/.claude/rules/societe-et-etablissements.md` (3)

- **ligne 21** : « suspendue, résiliée ou révoquée, fermer un établissement reste permis (son statut survit, comme ses clôtures) ; en créer, en rouvrir ou en modifier un (paramètres, activités, « Je vends moi-même ici » »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : En lecture seule, la caisse ne s'active pas ; la désactiver allège la facture et reste permis. À écrire : texte proposé à cet endroit : « ou désactiver sa caisse reste permis (son statut survit, comme ses clôtures) ; en créer, en rouvrir ou en modifier un (paramètres, activités, activation de sa caisse, ».
- **ligne 54** : « - L'abonnement (étape 12) compte les établissements de toute société, cabinet d'expertise comptable compris. »
  - Attend W28-abonnement (cabinet à part) : ne rien écrire ici pour le cabinet d’ici là. Pour les autres sociétés : établissements au-delà du premier à 20 €, caisses ouvertes à 20 € en plus.
- **ligne 96** : « - Chacun garde sa caisse, ses stocks, ses ventes, ses factures, ses clients, ses produits, son équipe, ses activités et ses paramètres locaux (coordonnées, références d'acheteur, barème, relances, »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : Tout établissement n'a plus de caisse. À écrire : texte proposé à cet endroit : « caisse quand elle est active, ».

## `/home/user/piliqiediteur/.claude/rules/tableau-de-bord.md` (4)

- **ligne 26** : « que permettent les droits de la personne (« Caisse », « Nouvelle facture », « Nouveau devis », « Facture d'achat ») ; »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : Pas de raccourci vers une caisse qui n'est pas active. À écrire : texte proposé à cet endroit : « » là où elle est active, ».
- **ligne 27** : « et rendus à part ; le panier moyen TTC ; l'état des caisses ; pour qui ne voit que ses factures, ses seules ventes, ses encaissements et « Ma caisse » ; »
  - Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : Sans caisse active, il n'y a pas de caisse personnelle à montrer. À écrire : texte proposé à cet endroit : « caisses, là où la caisse est active ».
- **ligne 59** : « chacune pour les seuls comptes que sa règle nomme, les entrées de « Abonnements · formules » (seuils des factures : « À 80 % du nombre de factures du mois » ; renouvellement de l'année : « Passer à l' »
  - Renvois renommés ; « demande de rattachement hors de la Complète » : « sans « Votre comptable » » ; le seuil des factures lit le nombre du forfait.
- **ligne 91** : « - Dans un cabinet d'expertise comptable, les entrées de l'« À faire » de l'abonnement, des données personnelles du cabinet et de l'éditeur (ci-dessus) se montrent à son propriétaire à l'accueil de l »
  - Attend W28-abonnement (cabinet à part) : ne rien écrire ici pour le cabinet d’ici là. Les entrées d'abonnement d'un cabinet suivront la page dédiée.

## `/home/user/piliqiediteur/.claude/rules/vitesse-et-tables-de-totaux.md` (2)

- **ligne 18** : « pour une facture reçue « À attribuer » (`abonnements-formules.md`, « Le compte s'écrit dans la transaction ») ; la vue de la société n'additionne que les établissements où la personne voit tous les do »
  - Renvoi renommé ; le compte des factures suit la règle de l'acompte (QR1).
- **ligne 91** : « debut) et (societe_id, fin) de `periodes_activite`, et la formule en vigueur, une ligne ; rien ne se lit des documents ; »
  - « Le forfait, les fonctions et les caisses en vigueur » : index (société, jour), nombre de lignes borné.

## `/home/user/piliqiediteur/CLAUDE.md` (3)

- **ligne 67** : « | Abonnements : formule de la société, jours et établissements comptés, factures de PILIQI et leur TVA, paiement de l'abonnement, impayé et suspension (dont la suspension par l'éditeur), résiliation, »
  - « forfait et fonctions de la société ».
- **ligne 68** : « | Abonnements, suite : les quatre formules et leurs fonctions, cabinet et Complète, menus et contrôle de la formule, options (établissements, comptes, factures en plus), forfait, factures comptées et »
  - « La carte : forfait, fonctions, plafond, caisses, cabinet et « Votre comptable », menus et contrôle des fonctions » ; nom du fichier selon le renommage.
- **ligne 72** : « | Comptabilité de la société : tenue selon la formule, qui la tient, écritures, écritures générées, journaux, comptes de PILIQI, FEC, documentation | `comptabilite.md` | »
  - « Tenue selon les fonctions prises ».

## `/home/user/piliqiediteur/.claude/feuille-de-route.md` (2)

- **ligne 26** : « jamais l'argent (`integrations-et-paiement-en-ligne.md`), dans la formule Complète seule (`abonnements-formules.md`). Les connecteurs d'outils comptables ne se font pas ; les autres services extérieur »
  - Étape 11 : « avec la fonction « Paiement par lien » ».
- **ligne 27** : « l'accord (décision de Claude, option recommandée), hors la formule de la société et la garde de ses fonctions, qui se codent dès le début du code. »
  - Étape 12 : « les fonctions de la société et leur garde » ; la page publique de la carte.

## `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/2-base-de-donnees/formules_abonnement.md` (15)

- **ligne 1** : « # `formules_abonnement` »
  - Table à redessiner pour la carte : référentiel daté du forfait, des fonctions et des options (nom à trancher au lot, L90) au lieu d'une formule à prix par établissement.
- **ligne 8** : « 24 : les formules de l'abonnement, une ou plusieurs, chacune avec son prix mensuel HT par établissement compté, datée ; un nouveau prix est une nouvelle ligne, jamais une ligne modifiée ; ne se crée q »
  - Prix par société : forfait, chaque fonction, chaque option (établissement, compte, facture, au-delà, caisse), plafond, datés ; Q24.1 close.
- **ligne 14** : « FormuleAbonnement, sans scope : référentiel de l'éditeur, lu par la page publique des abonnements, la page « Abonnement » et la tâche du 1er du mois ; aucune donnée d'une société n'y entre, aucune soc »
  - Lectures inchangées : forfait, fonctions et options (jamais un forfait propre à une autre société).
- **ligne 17** : « : Chaque version datée de chaque formule de l'abonnement : son prix mensuel HT par établissement compté, ses limites et ses fonctionnalités ; l'éditeur l'écrit, une société la lit. »
  - Rôle : versions datées du forfait, des fonctions et des options avec leurs prix.
- **ligne 23** : « | `code` | varchar(30) | non | — | la formule, commune à ses versions (une seule sous Q24.1, option a) | »
  - Code : forfait ou code de fonction ou d'option (neuf fonctions), commun à ses versions.
- **ligne 25** : « | `type_de_societe` | varchar(20) | oui | — | entreprise ou cabinet quand la formule n'est ouverte qu'à l'un ; nulle pour toutes | »
  - Type de société : sert au cabinet à part (W28) et à ne jamais proposer au cabinet la caisse, « Votre comptable » ni « Stock et fidélité ».
- **ligne 26** : « | `prix_mensuel_ht` | bigint | non | — | centimes : prix HT d'un établissement compté pour un mois entier, et de la ligne « Espace du cabinet » | »
  - Prix : de la société pour le forfait et les fonctions, par unité pour les options ; ajouter comptes et factures compris, établissement compris, plafond (79 € HT).
- **ligne 27** : « | `limites` | jsonb | non | '{}' | limites de la formule, vides tant que l'éditeur n'en a pas décidé (Q24.1) ; aucune ne bloque ce que `abonnements.md` (« Impayé ») protège | »
  - Limites à écrire : 1 établissement, 1 compte, 20 factures, plafond de 79 €.
- **ligne 28** : « | `fonctionnalites` | jsonb | non | '[]' | fonctionnalités de la formule, pour la page publique | »
  - Fonctions = l'énumération fermée des neuf fonctions (et le forfait), lue aussi par la garde.
- **ligne 39** : « - `formules_abonnement_prix_positif` : `prix_mensuel_ht > 0` »
  - Contraintes à étendre aux options et au plafond (prix positifs).
- **ligne 40** : « - `formules_abonnement_type_connu` : `type_de_societe IS NULL OR type_de_societe IN ('entreprise', 'cabinet')` »
  - Toutes les contraintes, déclencheurs et index nommés `formules_abonnement_*` (lignes 40 à 49) : à renommer et adapter avec la table des prix de la carte.
- **ligne 50** : « toute modification, sauf la pose unique de `valable_au` sur la dernière version d'une formule, à la veille de la version suivante. »
  - Figée : la version d'un forfait, d'une fonction ou d'une option.
- **ligne 51** : « - `formules_abonnement_sans_chevauchement` : refuse deux versions d'une même formule valables un même jour, et une version qui change le prix d'une formule existante annoncée moins de trois mois ava »
  - Pas de chevauchement par code (forfait, fonction, option), annonce trois mois avant une hausse.
- **ligne 52** : « lignes s'écrivent par l'éditeur, jamais par une société ; aucune ne s'écrit avant son accord écrit sur la formule et son prix (Q24.1, ouverte). »
  - Accord donné (carte, 22/12) : lignes écrites par une migration de données, sans semis.
- **ligne 54** : « » lisent la version en vigueur et celle qui vient, une ligne par formule (`developpement.md`, « Abonnements »). »
  - La page publique lit une ligne par code (forfait, fonction, option).

## `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/2-base-de-donnees/0-controle-verifier-isolation.md` (1)

- **ligne 265** : « | `formules_abonnement` | GLOBALE | 4 | »
  - Suit le nom et les requêtes de la table redessinée ; ajouter la table datée des fonctions de la société (portée SOCIETE).

## `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/2-base-de-donnees/0-index.md` (2)

- **ligne 11** : « dont 165 nouvelles, 34 qui existent et 56 à changer : `formules_abonnement` (référentiel de l'éditeur), `abonnements`, `suspensions_societe`, `moyens_paiement_abonnement`, `series_factures_editeur`, ` »
  - Index : la table des prix porte forfait, fonctions, options ; accord sur la formule (Q24.1) acquis par la carte.
- **ligne 356** : « | 16 | Site (globale) | nouvelle | étude de la partie 24 : les formules de l'abonnement, chacune avec son prix mensuel HT par établissement compté, datées ; un nouveau prix est une nouvelle ligne ; ré »
  - Ligne d'index à réécrire : forfait, fonctions et options datés.

## `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/2-base-de-donnees/abonnements.md` (5)

- **ligne 8** : « sa date ; la réception des factures après la résiliation ; ne se crée qu'avec l'accord de l'éditeur sur la formule, le prestataire d'encaissement et la plateforme de ses factures (Q24.1, Q24.4, Q24.5, »
  - « Sur les fonctions et leurs prix » (donnés) ; restent Q24.4 (close) et Q24.5.
- **ligne 17** : « - Rôle : L'abonnement d'une société à PILIQI : sa formule, son début à la validation, sa fin et la réception de ses factures qui la suit ; une réactivation ouvre une nouvelle ligne. »
  - Rôle : l'abonnement et ses fonctions datées (table des choix de la société) au lieu d'une formule.
- **ligne 24** : « | `formule_code` | varchar(30) | non | — | la formule de `formules_abonnement` que suit l'abonnement, à la version en vigueur chaque jour | »
  - Supprimer `formule_code` : les fonctions, options, caisses, factures et paiement choisis se gardent datés dans une table de la société (`formules_societe` du plan, à renommer).
- **ligne 56** : « - `abonnements_formule_connue` »
  - Déclencheur à remplacer (voir ligne 63).
- **ligne 63** : « - `abonnements_formule_connue` : refuse un `formule_code` qu'aucune ligne de `formules_abonnement` ne porte, ou dont le type n'est pas celui de la société. »
  - Déclencheur à remplacer : un code de fonction ou d'option inconnu ou interdit au type de société (caisse et « Votre comptable » pour un cabinet) refusé.

## `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/2-base-de-donnees/etablissements.md` (1)

- **ligne 42** : « propriétaire seul : elle lui donne dans cet établissement les autorisations de vente et une caisse personnelle | »
  - La caisse personnelle n'existe que si la caisse au comptoir de l'établissement est active ; la base doit garder les périodes d'activation datées de la caisse (table à créer, W27).

## `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/2-base-de-donnees/lignes_facture_editeur.md` (6)

- **ligne 8** : « - Ce qui change : étude de la partie 24 : une ligne par établissement compté, ou la ligne « Espace du cabinet », avec ses jours comptés, son prix, son territoire, son taux ou sa mention ; ne se crée q »
  - Lignes de la carte : forfait, une par fonction, plafond (montant négatif) (décision de Claude, option recommandée) (QR3), établissements, comptes, factures, au-delà, caisses par établissement.
- **ligne 25** : « | `objet` | varchar(20) | non | — | etablissement ou espace_cabinet | »
  - Valeurs d'`objet` à ajouter : forfait, fonction, plafond, compte, facture, facture_au_dela, caisse.
- **ligne 26** : « | `etablissement_id` | bigint | oui | — | établissement compté ; nul pour la ligne « Espace du cabinet » | »
  - `etablissement_id` nul aussi pour les lignes forfait, fonction, plafond, compte, facture et au-delà ; renseigné pour l'établissement et sa caisse.
- **ligne 29** : « | `formule_id` | bigint | non | — | version de la formule appliquée à ces jours | »
  - Référence la version du forfait, de la fonction ou de l'option appliquée.
- **ligne 49** : « - formule_id → formules_abonnement (id) »
  - Clé à renommer avec la table des prix.
- **ligne 51** : « - `lignes_facture_editeur_objet_connu` : `objet IN ('etablissement', 'espace_cabinet') AND (objet = 'etablissement') = (etablissement_id IS NOT NULL AND etablissement_nom IS NOT NULL AND etablisseme »
  - Contrainte à refaire : elle refuse tout nouveau type de ligne ; ajouter les objets de la carte et dire pour chacun si l'établissement est nul.

## `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/2-base-de-donnees/partie-01-socle.md` (1)

- **ligne 31** : « | Société | nouvelle | Une ligne par établissement compté ou « Espace du cabinet », au taux de son territoire. | »
  - Ajouter les lignes forfait, fonctions, plafond, options et caisses ; « Espace du cabinet » : attend W28.

## `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/2-base-de-donnees/partie-16-referentiels-du-site.md` (1)

- **ligne 16** : « | Site (globale) | nouvelle | Les formules de l'abonnement et leur prix, datés : référentiel de l'éditeur. | »
  - « Le forfait, les fonctions et les options de l'abonnement, datés ».

## `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/5-plan-de-construction.md` (158)

- **ligne 333** : « | 16 · Référentiels du site | 8 | L90 (`formules_abonnement`, d'après les quatre formules du 19/12/2026), L16 (`taux_tva_territoires`), L06 (`versions_des_regles`), L54 (`pcg_comptes`), L60 et L66 (`f »
  - « D'après la carte (22/12) : forfait, fonctions, options ».
- **ligne 343** : « - ce que le relevé des lots ajoute : la formule datée de la société, `formules_societe` (L90) ; les tables de totaux de chaque lot qui les écrit et leur registre (L91) ; les commandes aux fournisseurs »
  - Les fonctions datées de la société (table à renommer).
- **ligne 655** : « #### L90 · Formule de la société et garde des fonctions »
  - Titre : « L90 · Fonctions de la société et leur garde ».
- **ligne 657** : « - **But** : le référentiel daté des quatre formules (Simple, Essentielle, Étendue, Complète), de leurs fonctions, de leurs comptes et factures compris et des prix de leurs options ; la formule de chaq »
  - L90 : référentiel du forfait, des neuf fonctions et des options (dont la caisse) ; fonctions datées de la société ; garde par fonction.
- **ligne 657** : « ce jour-là, dans la transaction de son écriture ; les menus et la palette filtrés par la formule. Ni facture, ni encaissement, ni changement de formule par le propriétaire : L83. Le choix aux première »
  - « Filtrés par les fonctions prises ».
- **ligne 660** : « - `abonnements-formules.md` (formules acceptées par l'éditeur le 19/12/2026 ; Q24.1 close) ; la liste fermée des fonctions que ce fichier range dans une formule, chacune avec le lot qui la code ; »
  - Entrée : règles réécrites pour la carte.
- **ligne 661** : « qui prime (`nouveau-piliqi.md`) ; la formule datée de la société, que `cahier/2` ne décrit pas (`abonnements.formule_code` n'en garde qu'une, sans date) : `formules_societe`, donnée de la société ; `a »
  - Décrire la table des fonctions, options, caisses et factures datées ; `formule_code` disparaît.
- **ligne 663** : « - **Écrans** : la page de refus « Cette fonction est dans la formule [nom]. », au modèle des pages de refus (`ecrans.md`), à laquelle L83 ajoute, pour le propriétaire, « Changer votre formule et vos o »
  - Page de refus « [Fonction] n'est pas dans votre abonnement. » + « Ajouter cette fonction » (QR6) ; « fonction de la formule proposée » (N24.10, N24.11) supprimée.
- **ligne 665** : « facture compris en moins, jamais une ligne modifiée ; les quatre formules du 19/12/2026 entrent par une migration de données depuis un fichier daté du dépôt, jamais par un semis (protocole, point 6) ; »
  - Colonnes et migration de la carte : forfait 13 €, neuf fonctions, plafond 79 €, options, caisse 20 € ; « 500 factures ou plus » devient « plus de 500 ».
- **ligne 666** : « - l'énumération fermée `FonctionDeFormule` : chaque fonction rangée dans l'Essentielle, l'Étendue ou la Complète y a son code ; chaque lot qui code une de ces fonctions y branche sa garde, ce qui va »
  - Énumération `FonctionDeFormule` : les neuf fonctions de la carte, chaque lot branche la sienne (renommer au lot).
- **ligne 667** : « sur la période) ; écrite par L09 à l'inscription (la Simple, « Chaque mois » et 20 factures d'office ; la Complète pour une société invitée par son cabinet), changée ensuite par L83 seul ; »
  - D'office : aucune fonction, « Chaque mois », 20 factures, sans caisse ; société invitée : « Votre comptable » (QR5).
- **ligne 668** : « - la lecture `FormuleEnVigueur` (société, jour), une requête par demande ; la garde des routes, la vérification de chaque action dans sa transaction, avant toute écriture, et celle de chaque tâche e »
  - Lecture des fonctions en vigueur (société, jour), une requête ; refus avec le message de la carte.
- **ligne 669** : « la palette d'un établissement et de l'espace de la société filtrés par la formule, comme ils le sont par les activités et les autorisations ; après une baisse, l'entrée qui a encore quelque chose à li »
  - Menus filtrés par les fonctions ; caisse selon l'établissement.
- **ligne 670** : « - la fonction `FormuleProposee` de l'écran de choix : la moins chère, parmi celle choisie et celles du dessus, qui a tout ce qui est coché ; à prix égal, la plus haute ; »
  - Supprimer `FormuleProposee` : total en direct, « Charges » ajoutée d'elle-même, lignes grisées avec leur raison, qui ne se cochent pas.
- **ligne 671** : « - l'espace du cabinet, dans chaque formule ; le lien avec un cabinet et l'expert-comptable déclaré, dans la Complète seule (gardes que L48 et L50 appellent). »
  - « Avec « Votre comptable » seulement » ; cabinet : abonnement à part (W28).
- **ligne 672** : « `abonnements-formules.md` : §1 à §6, §8 à §10, §12 à §15 ; `abonnements.md` : « Les quatre formules » (§58) ; en renvoi, codées d'abord par un autre lot : `.claude/feuille-de-route.md` §8 ; et ce qui »
  - Titre de section à reprendre ; refaire le relevé des lots.
- **ligne 673** : « - **Calculs** : formule proposée : « Ce qu'il vous faut » coche « TVA en temps réel » avec l'Essentielle choisie : l'Étendue (45 €) ; coche aussi « Comptabilité générale » : la Complète (79 €) ; rien »
  - Calculs à remplacer : ex. forfait + TVA (8) + Charges (8) = 29 € ; toutes les fonctions = 102 €, plafonné à 79 €.
- **ligne 675** : « - chaque fonction de chaque formule : permise dans la formule qui l'a et dans celles du dessus, refusée en dessous, pour la route, l'action et la tâche ; la page et le geste refusés disent le même m »
  - Test : chaque fonction permise quand elle est prise, refusée sinon (pas d'emboîtement) ; « Charges » avec TVA ou Comptabilité.
- **ligne 676** : « - limites : la formule qui change un jour donné, à 00:00 au calendrier du siège, la veille et le jour même ; aucune fonction rangée dans `FonctionDeFormule` sans sa garde, la liste comparée aux rout »
  - Test : fonction ajoutée le jour même, retirée le 1er du mois suivant.
- **ligne 677** : « - `formules_abonnement` en ajout seul : une ligne qui a servi refuse toute modification ; »
  - Test de la table redessinée.
- **ligne 678** : « - isolation : la formule de la société A n'est jamais lue pour la société B ; un établissement de A lit la formule de A seule ; »
  - Isolation des fonctions et caisses d'une société.
- **ligne 679** : « - concurrence (groupe `concurrence`) : une action et un changement de formule en même temps : l'action voit l'une ou l'autre formule, jamais une moitié ; »
  - Concurrence : un ajout ou retrait de fonction en même temps.
- **ligne 680** : « - navigateur : les menus et la palette de chaque formule pour chaque sorte de compte ; la page de refus et son bouton. »
  - Navigateur : menus par combinaison de fonctions (cas utiles, pas toutes les 2^9).
- **ligne 681** : « `societe_id` ni `etablissement_id`, reconnue comme telle, une formule propre à une société n'étant lue que pour elle, par un filtre explicite ; `formules_societe`, `BelongsToSociete`, ses clés composé »
  - « Forfait propre » ; table des fonctions de la société avec BelongsToSociete.
- **ligne 682** : « - **Marques** : aucune. La formule de la société et sa garde se codent dès le début du code, à leur place dans l'ordre, sans attendre l'accord sur la plateforme des factures de l'éditeur (Q24.5) ; Q24 »
  - « Les fonctions de la société et leur garde ».
- **ligne 723** : « - **Relevé des lots (19/12/2026)** : le choix de la formule aux premières étapes (N24.11) écrit la formule de la société par L90 ; L90 se code avant L09, sans attendre Q24.5 (décision de l'éditeur du »
  - Premières étapes et invitation : choix des fonctions ; écrans à redessiner.
- **ligne 723** : « de l'éditeur du 19/12/2026, L90 ; écart 1 de 4.3). Une société invitée par son cabinet choisit sa formule sur la page de son invitation (N13.5, L48) : ses premières étapes n'ont pas de choix de formul »
  - « Choisit ses fonctions, « Votre comptable » pré-coché » (QR5).
- **ligne 1296** : « - **But** : la vente rapide au comptoir, les tickets, les caisses personnelles et leurs relevés. »
  - Caisse au comptoir en option (20 € HT par établissement) : le lot lit la caisse ouverte de l'établissement avant toute route et action (W27) ; la caisse sécurisée (L20, L21, L26) reste partout.
- **ligne 1364** : « d'ouverture), L21 (`totaux_clients_jour`), L24 (caisse), L90 (formule). »
  - Dépendance : « L90 (fonction « Stock et fidélité ») ».
- **ligne 1370** : « - la remise de fidélité (Étendue et Complète) : seuil HT et pourcentage, réglage daté de l'établissement ; cumul HT net des avoirs du client identifié, lu dans `totaux_clients_jour` depuis le lendem »
  - Remise : avec « Stock et fidélité ».
- **ligne 1371** : « par un autre lot : `.claude/feuille-de-route.md` §8 ; `abonnements-formules.md` §6 ; `catalogue.md` §14 ; et ce qui vaut dans chaque lot (4.2, « * »). »
  - Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle.
- **ligne 1373** : « l'autorisation des remises qui ne voit pas le bouton ; hors Étendue et Complète, la remise refusée ; isolation : un modèle ou un réglage d'un autre établissement introuvable ; concurrence (groupe `con »
  - Test : sans « Stock et fidélité », refusée.
- **ligne 1494** : « par un autre lot : `.claude/feuille-de-route.md` §8 ; `abonnements-formules.md` §6 ; et ce qui vaut dans chaque lot (4.2, « * »). »
  - Renvoi de section à renuméroter après réécriture.
- **ligne 1503** : « « Reprendre une commande » dans une facture d'achat et, dans les formules qui l'ont, « Proposer depuis le stock bas ». »
  - Avec « Stock et fidélité ».
- **ligne 1504** : « L19, L21 (`totaux_produits_jour`), L27 (envoi par e-mail), L90 (formule). »
  - Dépendance : « L90 (fonction « Stock et fidélité ») ».
- **ligne 1512** : « - « Proposer depuis le stock bas » (Étendue et Complète) : pour chaque produit suivi, ni archivé ni d'occasion, dont ce fournisseur est celui du dernier achat validé, ventes des 28 jours qui finisse »
  - Avec « Stock et fidélité ».
- **ligne 1513** : « par un autre lot : `.claude/feuille-de-route.md` §8 ; `abonnements-formules.md` §6 ; et ce qui vaut dans chaque lot (4.2, « * »). »
  - Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle.
- **ligne 1515** : « l'état ; la proposition à 27, 28 et 29 jours de ventes ; hors Étendue et Complète, « Proposer depuis le stock bas » refusé ; isolation : une commande d'un autre établissement ou d'une autre société in »
  - Test : sans « Stock et fidélité ».
- **ligne 1772** : « reçus : carte grise), L34 (charges et leur circuit), L90 (formule). »
  - Dépendance : « L90 (fonction « Charges ») ».
- **ligne 1777** : « » (§55) ; en renvoi, codées d'abord par un autre lot : `abonnements-formules.md` §6 ; `charges-et-tva.md` §5, §15 ; `comptes-et-equipe.md` §12 ; et ce qui vaut dans chaque lot (4.2, « * »). »
  - Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle.
- **ligne 1779** : « (fichier non conforme) ; compte sans l'autorisation ; hors Étendue et Complète, refusé ; isolation : le trajet d'un compte jamais lu par un autre compte qui n'a pas « Charges » ; concurrence (groupe ` »
  - Indemnités kilométriques : test sans « Charges ».
- **ligne 2190** : « - l'étape 2 de la page d'activation avec une autre formule que la Complète : la société validée sans lien, l'invitation « En attente » (`images-module-13/` N13.5-invitation-du-cabinet-votre-abonneme »
  - « Sans « Votre comptable » » : invitation « En attente » ; texte « le lien demande « Votre comptable » » (QR6).
- **ligne 2190** : « sa fenêtre « Refuser l'invitation » (`images-module-24/` N24.14-a-faire-cabinet-attend-votre-lien, N24.14-refuser-l-invitation-fenetre) ; la page « Dossiers » du cabinet avec l'invitation « En attente »
  - Écrans W14 (N13.5, N24.14) à redessiner avec « Votre comptable ».
- **ligne 2194** : « pas encore inscrite », « Sur la page de son invitation, la personne choisit aussi sa formule » (S095), « (b) Société déjà inscrite », « Le propriétaire d'une société inscrite peut aussi désigner », « »
  - Citation de la page d'invitation : « choisit aussi ses fonctions » ; « Votre comptable » pré-coché (QR5).
- **ligne 2209** : « - invitation acceptée avec une autre formule que la Complète (S095) : la société naît validée, sans lien, et l'abonnement commence ; l'invitation passe « En attente », que l'expiration à 7 jours ne »
  - « Sans « Votre comptable » » ; « avec la Complète » : « avec « Votre comptable » ».
- **ligne 2214** : « rattachement ; chaque geste de N13.5-invitation-du-cabinet-votre-abonnement-commence-sans-la-complete, N24.14-a-faire-cabinet-attend-votre-lien (hors son premier bouton, en L83), N24.14-refuser-l-invi »
  - Écrans W14 « sans-la-complete » : renommer « sans Votre comptable » et redessiner.
- **ligne 2219** : « : le lien avec un cabinet et l'expert-comptable déclaré n'existent que dans la Complète : garde de L90 ; leur fin par une baisse de formule : L83. Le lot W13 de l'étude (20/12/2026) a corrigé la fenêt »
  - « Avec « Votre comptable » » ; « fin par une baisse de formule » : retrait de la fonction.
- **ligne 2350** : « Ajoutée par le relevé des lots : la comptabilité générale de la société, que la Complète ouvre (étape 5), après les cabinets, dont elle partage le code avec la production comptable (L53 à L65), et ava »
  - « Que la fonction « Comptabilité » ouvre ».
- **ligne 2354** : « - **But** : la comptabilité générale de chaque société dans la Complète (étape 5) : la tenue de chaque exercice (« Tenue dans PILIQI », « Tenue par mon cabinet », « Tenue hors de PILIQI ») et qui la t »
  - « Avec « Comptabilité » » ; « Tenue par mon cabinet » avec « Votre comptable ».
- **ligne 2355** : « lié, ce qu'il voit), L50 (expert-comptable déclaré), L90 (Complète), L91 (`soldes_comptes_jour`, `lignes_a_lettrer`). »
  - « L90 (« Comptabilité ») ».
- **ligne 2360** : « La comptabilité de la société en « Tenue dans … » (§16) ; `comptabilite.md` : « Dans la Complète » (§1), « Dans la Complète » (§3), « Tiennent la comptabilité d'un exercice « Tenue dans PILIQI … » (§4 »
  - Citations de sections de comptabilite.md à mettre à jour (« Avec « Comptabilité » »).
- **ligne 2362** : « de ce mois refusée ; lettrage partiel, total, annulé ; hors Complète, refusé ; isolation : aucune écriture d'une autre société ; un administrateur d'une sélection ; concurrence (groupe `concurrence`) »
  - Test : sans « Comptabilité ».
- **ligne 2384** : « - **But** : la fin de l'exercice de la société dans la Complète : travaux d'inventaire, immobilisations et amortissements, contrôles, clôture et à-nouveaux, comptes annuels et liasse fiscale, bilan d' »
  - « Avec « Comptabilité » ».
- **ligne 2392** : « ; réouverture ; FEC d'un exercice clos égal à la balance ; hors Complète, refusé ; isolation ; concurrence (groupe `concurrence`) : clôture et saisie en même temps ; « Sans objet », avec un motif écri »
  - Test : sans « Comptabilité ».
- **ligne 2399** : « des recettes et, s'il le doit, le registre des achats, dans chaque formule ; les cumuls du plafond et leurs alertes ; le passage au régime réel, sa date d'effet, le bilan d'ouverture du premier exerci »
  - « Dans le forfait ».
- **ligne 2403** : « du micro), N11.15 (« À faire » du plafond du micro, et le message « Important » du passage au réel hors de la Complète, N11.15-a-faire-passage-au-reel-formule, lot W11, `images-module-1d/LISEZMOI-ECH- »
  - Message et écran N11.15 : « sans « Comptabilité » » (QR6).
- **ligne 2404** : « passé ; « À venir » ; le bilan d'ouverture en brouillon ; hors Complète, le message de la règle ; le livre-journal des recettes et des dépenses (déclaration contrôlée) ; le retour au micro. »
  - Sans « Comptabilité ».
- **ligne 2407** : « à venir, hors de la Complète, absent dans la Complète, retiré au passage à la Complète ou par « J'ai compris », inscrit au journal d'audit de la société (remarque de l'éditeur du 19/12/2026 sur S067-4 »
  - Retiré à l'ajout de « Comptabilité » ; « hors de la Complète » : sans « Comptabilité ».
- **ligne 2612** : « - **Règles** : `cabinets.md` ; l'abonnement d'un cabinet et celui de ses clients, chacun payant le sien : `abonnements.md` (renvoi à L83) ; S106. »
  - Cabinet : abonnement à part (W28) ; chacun paie toujours le sien.
- **ligne 2837** : « et R22.1 ne se codent pas ; aucun écran ne l'annonce ; « L'API n'est dans aucune formule » (`abonnements-formules.md`). Le retour de l'OAuth de Stripe et l'adresse des notifications de Stripe ne sont »
  - Citation à mettre à jour avec la règle.
- **ligne 2843** : « du 19/12/2026, S257) ; PILIQI ne touche jamais l'argent ; dans la Complète seule. Rien d'autre : ni connecteur d'outil comptable, ni API, ni lecture automatique des pièces (refusés le 15/12/2026). »
  - Paiement par lien : avec la fonction « Paiement par lien ».
- **ligne 2844** : « - **Dépend de** : L90 (Complète seule) ; L07 et L08 (double authentification, alertes, jetons, e-mails) ; L21, L22 et L23 (factures, paiements, contre-passation, avoirs, remboursements notés) ; L24 et »
  - « L90 (« Paiement par lien ») ».
- **ligne 2855** : « son QR code sans en créer un autre, ce qui n'écrit rien ; hors de la Complète, le mode ne se montre pas ; dans la Complète sans compte connecté, il se montre grisé avec « Le paiement en ligne demande »
  - Sans « Paiement par lien » : mode absent ; avec et sans compte : grisé.
- **ligne 2862** : « » (§18) ; en renvoi, codées d'abord par un autre lot : `abonnements-formules.md` §5, §8 ; `api-et-webhooks.md` §1 ; `comptabilite-cloture-banque-et-tresorerie.md` §7 ; `donnees-personnelles.md` §5 ; ` »
  - Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle.
- **ligne 2867** : « en ligne » avec une autre part dans le même geste refusé ; mode absent à la caisse et hors de la Complète, grisé sans compte connecté ; le suivi s'arrête au bout de quinze minutes et ne relit que l'ét »
  - Test : sans « Paiement par lien ».
- **ligne 2869** : « - hors Complète : tout refusé avec « Cette fonction est dans la formule Complète. » ; »
  - Message de la carte : « [Fonction] n'est pas dans votre abonnement. » (QR6).
- **ligne 2877** : « #### L83 · Abonnements : quatre formules, options, factures comptées, paiement à l'année (étape 12) »
  - Titre : « la carte : forfait, neuf fonctions, plafond, caisses, factures comptées, paiement à l'année » ; aussi lignes 4931 et l'index 4906.
- **ligne 2879** : « d'après les quatre formules acceptées le 19/12/2026 (Simple 13 €, Essentielle 25 €, Étendue 45 €, Complète 79 € HT par mois, chacune avec un établissement et 20 factures par mois compris, et 1, 2, 3 e »
  - Forfait 13 € + fonctions (au plus 79 € avec lui), 1 établissement, 1 compte, 20 factures ; établissement 20 €, compte 5 €, facture 0,20 €, au-delà 0,30 €, caisse 20 € par établissement ouvert, hors plafond.
- **ligne 2879** : « en plus 20 €, compte en plus 5 €, factures en plus par dix de 30 à 490 à 0,20 € chacune, au-delà du nombre choisi 0,30 €, devis à partir de 500), forfait, établissements et comptes du forfait, facture »
  - « De 30 à 480 », devis au-delà de 500 (règle à jour ; le plan dit 490 et « à partir de 500 ») ; acomptes non comptés (QR1).
- **ligne 2879** : « et comptes du forfait, factures comptées et leurs alertes, changement de formule et ses gardes, ce que cache une baisse, prix gardés, paiement chaque mois ou à l'année (15 % de moins, douze mois d'ava »
  - Ajout et retrait de fonctions, ce que cache un retrait ; « La formule en vigueur et la garde : L90 » devient les fonctions.
- **ligne 2881** : « « Compte Stripe de la plateforme ») ; Q24.1 est close (formules du 19/12/2026) ; les tables de l'étude de la partie 24 dans `cahier/2` (`abonnements`, sans `formule_code`, remplacé par `formules_socie »
  - Q24.1 : close par la carte (22/12) ; tables de la partie 24 complétées : fonctions, plafond, caisses ; `formules_societe` renommée.
- **ligne 2881** : « de l'étude de la partie 24 dans `cahier/2` (`abonnements`, sans `formule_code`, remplacé par `formules_societe` de L90, `suspensions_societe`, `moyens_paiement_abonnement`, `series_factures_editeur`, »
  - Table des fonctions datées de la société.
- **ligne 2883** : « en cours d'année, deux territoires) ; N24.8 ; N24.9 ; N24.10 « Changer votre formule » (et sa page avec une formule propre en tête) et « Prendre plus de factures » ; la formule propre vue par la socié »
  - Écrans N24.1, N24.6, N24.10, N24.11, N24.14, page publique à redessiner pour la carte (et caisses).
- **ligne 2885** : « - le forfait de chaque jour : la formule ; les établissements du forfait (ouverts ce jour-là, l'établissement compris fixé chaque jour : le siège, sinon le plus ancien ouvert et non suspendu par l'é »
  - Forfait du jour : 13 € + fonctions plafonnées + établissements + comptes + factures + caisses ouvertes.
- **ligne 2886** : « lien `mailto:` vers l'adresse de « Aide et contact », sujet « Devis pour plus de 510 factures par mois », écrit ici comme une fonction que « Écrire à l'éditeur » (L108) reprend, et la formule propre à »
  - « Plus de 500 factures » (règle actuelle) ; « formule propre » : « forfait propre » ; « Changer votre formule » : « Changer vos fonctions ».
- **ligne 2887** : « - « Changer votre formule et vos options » (formule, options, nombre de factures, paiement, annuler une baisse à venir) : propriétaire seul, double authentification redemandée même sur un appareil d »
  - « Changer vos fonctions et vos options » ; retirer « Votre comptable » finit le lien ; revenir sans rien faire revivre.
- **ligne 2887** : « et après, e-mail ; chaque changement à sa date d'effet ; la fin du lien ou de la déclaration par une baisse, à 00:00 au calendrier du siège, avec tous ses effets (L48, L50) ; ce qu'une baisse cache sa »
  - Par le retrait de « Votre comptable ».
- **ligne 2888** : « - la prise de la Complète par une société validée dont l'invitation d'un cabinet est « En attente » (`cabinets.md`, S095) : la fenêtre envoie l'invitation qu'elle a lue ; la transaction verrouille d »
  - Prise de « Votre comptable » par une société dont l'invitation est « En attente » ; fenêtre et messages renommés.
- **ligne 2889** : « - les prix gardés douze mois après la validation, puis l'année payée ; le changement de prix annoncé ; »
  - Prix gardés du forfait, de chaque fonction, option et caisse (QR4).
- **ligne 2890** : « avant ; la hausse en cours d'année facturée le jour même ; le plus grand nombre de comptes et d'établissements en plus payé pour l'année ; rien de remboursé, sauf l'arrêt venu de l'éditeur sans faute »
  - Aussi les caisses ; fonctions ajoutées payées jusqu'à la fin de l'année.
- **ligne 2891** : « Paris, une société à la fois : la facture du mois écoulé, une ligne par prix (formule, établissements en plus au calendrier de chacun, comptes en plus, factures en plus, factures au-delà), au taux de »
  - Lignes : forfait, fonctions, plafond (QR3), établissements, comptes, factures, au-delà, caisses.
- **ligne 2895** : « par chaque société pour ses établissements » (§20) ; `abonnements-formules.md` : §16 à §20, §23, §25 à §35 ; `abonnements.md` : §1 à §49, §51 à §55, §57 ; `cabinets.md` : « L'abonnement d'un cabinet s »
  - Sections à renuméroter après réécriture.
- **ligne 2897** : « - mois incomplet : prix × jours comptés ÷ jours du mois, arrondi une fois au centime ; un établissement en plus ouvert le 11 avril : 20,00 × 20 ÷ 30 = 13,33 € ; »
  - Ajouter le plafond de 79 € proratisé (QR3).
- **ligne 2900** : « - à l'année : chaque ligne × 12 × 0,85, arrondi une fois : l'Étendue, 45,00 × 12 × 0,85 = 459,00 € ; hausse en cours d'année : prix d'un an de ce qui est ajouté, moins 15 %, × jours qui restent, le jo »
  - Exemple à remplacer : forfait 13 € + TVA 8 € + Charges 8 € = 29,00 × 12 × 0,85 = 295,80 € ; plafond 79,00 × 12 × 0,85 = 805,80 €.
- **ligne 2903** : « - chaque formule et chaque option ; jours comptés au premier et au dernier jour du mois, au calendrier du siège et de l'établissement ; un compte qui existe une minute du jour ; un compte suspendu t »
  - « Chaque fonction, chaque option et la caisse ».
- **ligne 2905** : « refusé ; monter le jour même ; baisse à venir annulée ; baisse sous la Complète qui finit le lien à 00:00 ; revenir à la Complète ; prendre la Complète avec une invitation « En attente » : le lien naî »
  - « Retrait de « Votre comptable » » ; « prendre la Complète » : prendre « Votre comptable ».
- **ligne 2906** : « - formule propre (S290) : facturée à ses prix dès la date du devis accepté, sans annonce ; son nombre de factures et son paiement inchangeables depuis « Changer votre formule et vos options », qui l »
  - « Forfait propre » ; le quitter est une baisse ; « au plus 490 factures en plus » devient 480.
- **ligne 2910** : « - concurrence (groupe `concurrence`) : deux changements de formule en même temps ; un changement de formule pendant la tâche du 1er du mois ; une notification et « Régler maintenant » en même temps »
  - Concurrence : deux ajouts de fonction ; prise de « Votre comptable » et retrait ou refus.
- **ligne 2912** : « et les nouvelles valeurs de `echanges_interfaces` ; les lectures de `abonnements.md` (« Lectures permises hors portée »), et aucune autre ; `app:verifier-isolation` mis à jour. »
  - Ajouter la lecture des fonctions et caisses par la tâche du mois (nouvelle table).
- **ligne 2913** : « du 19/12/2026) ». « Relevé des lots : Q24.1 est close ; la formule et la garde des fonctions sont en L90 ; à l'année, les factures se comptent sur l'année payée (décision de l'éditeur du 19/12/2026, S »
  - « Les fonctions de la société et leur garde sont en L90 ».
- **ligne 2914** : « (cabinet qui n'est plus vérifié ou actif, ou suspendu, à la prise de la Complète), posées à l'éditeur par l'étude W14 du 20/12/2026 (`etudes/etude-w14/consignes-w14.md`, « Résumé ») : leur option a es »
  - « À la prise de « Votre comptable » ».
- **ligne 2921** : « de la partie 25) acceptés par l'éditeur avant le lot, et N25.21, la formule propre à une société (lot W10) ; les règles de l'éditeur écrites dans `administration-de-l-editeur.md`, avec ses « Lectures »
  - Écran à redessiner : « forfait propre ».
- **ligne 2929** : « l'abonnement (avoir de PILIQI, note d'un virement reçu, formule propre à une société écrite, changée ou retirée par deux opérateurs, N25.21 ; S290) ; »
  - « Forfait propre ».
- **ligne 2935** : « à deux préparé et approuvé par le même opérateur, refusé ; la formule propre d'une société : écrite par deux opérateurs, en vigueur à la date du devis accepté, sans annonce de trois mois, sa hausse sa »
  - « Forfait propre » ; quitter : revenir au forfait et aux fonctions d'avant.
- **ligne 2937** : « dessinés (`images-module-25/`, étude de la partie 25), avec N25.21, la formule propre à une société (lot W10, `images-module-1d/LISEZMOI-ECH-W10.md`). »
  - Écran N25.21 à redessiner : « forfait propre ».
- **ligne 2961** : « facture par un lien Stripe par sa fausse implémentation, les formules et les abonnements, et les procédures de l'éditeur à l'écran (L107) ; l'API, refusée, n'existe pas (L81 retiré). »
  - Campagne CT : « la carte et les caisses ».
- **ligne 3007** : « » (§38.2) ; en renvoi, codées d'abord par un autre lot : `abonnements-formules.md` §6, §16 ; `activites-et-limites.md` §7 ; `ecrans.md` §23, §38.1 ; et ce qui vaut dans chaque lot (4.2, « * »). »
  - Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle.
- **ligne 3054** : « (textes de la Politique de confidentialité et des droits), L83 (formules publiques, partie « Abonnement » des conditions générales), L108 (aide), L109 (hébergement). »
  - « L83 (forfait, fonctions et options publics) ».
- **ligne 3057** : « activité », SP6 « Cabinets », SP7 « Sécurité et données », SP8 « Abonnements », SP9 « Commencer », SP11 « Démonstration », SP13 « Avec votre comptable » (`site-public/`) ; E26.1 et E26.2 (« Informatio »
  - Page SP8 à redessiner pour la carte (forfait, fonctions à cocher, total en direct, caisse).
- **ligne 3058** : « de la loi en haut de l'accueil et au pied de chaque page ; la page publique des abonnements, qui ne lit que les formules publiques en vigueur et à venir ; les pages légales et « Cookies et traceurs », »
  - Page publique : forfait, fonctions et options publics.
- **ligne 3059** : « par un autre lot : `.claude/feuille-de-route.md` §17 ; `abonnements-formules.md` §35 ; `donnees-personnelles.md` §5, §11 ; `ecrans.md` §23, §23.4 ; `nouveau-piliqi.md` §4 ; et ce qui vaut dans chaque »
  - Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle.
- **ligne 3060** : « appel à un autre site ; la page des abonnements ne lit aucune formule propre à une société ; chaque lien du pied ; navigateur : chaque geste de chaque page. »
  - « Aucun forfait propre ».
- **ligne 3061** : « - **Vérification de l'isolation** : la page des abonnements lit `formules_abonnement` sans aucune formule propre à une société ; aucune autre lecture. »
  - Table redessinée.
- **ligne 3170** : « #### `abonnements-formules.md` (35 sections) »
  - Index du relevé des lots : titre de section de règle à reprendre quand la règle est réécrite (refaire la partie 4 du plan).
- **ligne 3174** : « | 1 | Les quatre formules | L90 | L83 | — | »
  - Index du relevé des lots : titre de section de règle à reprendre quand la règle est réécrite (refaire la partie 4 du plan).
- **ligne 3175** : « | 2 | Dans chaque formule | L90 | chaque lot (*) | — | »
  - Index du relevé des lots : titre de section de règle à reprendre quand la règle est réécrite (refaire la partie 4 du plan).
- **ligne 3176** : « | 3 | L'Essentielle ajoute les devis en ligne | L90 | L25, L27 | — | »
  - Index du relevé des lots : titre de section de règle à reprendre quand la règle est réécrite (refaire la partie 4 du plan).
- **ligne 3177** : « | 4 | L'Étendue ajoute la TVA en temps réel | L90 | L29, L34, L35, L36 | — | »
  - Index du relevé des lots : titre de section de règle à reprendre quand la règle est réécrite (refaire la partie 4 du plan).
- **ligne 3178** : « | 5 | La Complète ajoute la comptabilité générale | L90 | L48, L102, L82 | — | »
  - Index du relevé des lots : titre de section de règle à reprendre quand la règle est réécrite (refaire la partie 4 du plan).
- **ligne 3181** : « | 8 | L'API n'est dans aucune formule | L90 | L82 | L01 | »
  - Index du relevé des lots : titre de section de règle à reprendre quand la règle est réécrite (refaire la partie 4 du plan).
- **ligne 3182** : « | 9 | Un cabinet d'expertise comptable choisit l'une des quatre formules | L90 | L46, L83 | — | »
  - Index du relevé des lots : titre de section de règle à reprendre quand la règle est réécrite (refaire la partie 4 du plan).
- **ligne 3190** : « | 17 | Forfait | L83 | — | L90 | »
  - Titre de section repris de la règle : « forfait » y change de sens (QR11).
- **ligne 3197** : « | 24 | Le propriétaire choisit aux premières étapes la formule | L09 | L83 | L90 | »
  - Index du relevé des lots : titre de section de règle à reprendre quand la règle est réécrite (refaire la partie 4 du plan).
- **ligne 3198** : « | 25 | Changer la formule | L83 | — | L90 | »
  - Index du relevé des lots : titre de section de règle à reprendre quand la règle est réécrite (refaire la partie 4 du plan).
- **ligne 3201** : « | 28 | Revenir à la Complète ne fait revivre ni lien | L83 | — | L48 | »
  - Index du relevé des lots : titre de section de règle à reprendre quand la règle est réécrite (refaire la partie 4 du plan).
- **ligne 3220** : « | 5 | Formule | L83 | — | — | »
  - Index du relevé des lots : titre de section de règle à reprendre quand la règle est réécrite (refaire la partie 4 du plan).
- **ligne 3230** : « | 15 | Un mois où la formule a changé a une … | L83 | — | — | »
  - Index du relevé des lots : titre de section de règle à reprendre quand la règle est réécrite (refaire la partie 4 du plan).
- **ligne 3273** : « | 58 | Les quatre formules | L90 | L83 | — | »
  - Index du relevé des lots : titre de section de règle à reprendre quand la règle est réécrite (refaire la partie 4 du plan).
- **ligne 3410** : « | 1 | Dans la Complète du client | L48 | L50 | L90 | »
  - Index du relevé des lots : titre de section de règle à reprendre quand la règle est réécrite (refaire la partie 4 du plan).
- **ligne 3463** : « | 54 | L'abonnement d'un cabinet suit sa formule | L83 | — | L90 | »
  - Index du relevé des lots : titre de section de règle à reprendre quand la règle est réécrite (refaire la partie 4 du plan).
- **ligne 3577** : « | 1 | Dans la Complète | L102 | — | L90 | »
  - Index du relevé des lots : titre de section de règle à reprendre quand la règle est réécrite (refaire la partie 4 du plan).
- **ligne 3579** : « | 3 | Dans la Complète | L102 | — | L48 | »
  - Index du relevé des lots : titre de section de règle à reprendre quand la règle est réécrite (refaire la partie 4 du plan).
- **ligne 3866** : « | 9 | Dans la Simple | L25 | — | L90 | »
  - Index du relevé des lots : titre de section de règle à reprendre quand la règle est réécrite (refaire la partie 4 du plan).
- **ligne 4159** : « | 28 | « Importer en charge » est dans l'Étendue et … | L40 | — | L90, L34 | »
  - Index du relevé des lots : titre de section de règle à reprendre quand la règle est réécrite (refaire la partie 4 du plan).
- **ligne 4790** : « | L90 | `abonnements-formules.md` §1 à §6, §8 à §10, §12 à §15 ; `abonnements.md` §58 | `.claude/feuille-de-route.md` §8 | »
  - Lot L90 : sections de règle à renuméroter après réécriture.
- **ligne 4791** : « | L09 | `CLAUDE.md` §26 ; `abonnements-formules.md` §24 ; `comptes-et-equipe.md` §4 ; `conservation-et-effacements.md` §11, §16, §20, §30 ; `emails-audit-fichiers.md` §67 à §70, §72, §74 ; `inscriptio »
  - Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle.
- **ligne 4805** : « L21 | `CLAUDE.md` §21 ; `.claude/feuille-de-route.md` §3 ; `abonnements-formules.md` §21, §22 ; `achats-et-stock.md` §16 ; `caisse-et-clotures.md` §12, §13, §15, §17, §21 ; `comptabilite.md` §14 ; `de »
  - Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle.
- **ligne 4811** : « §15, §31 | `.claude/feuille-de-route.md` §8 ; `abonnements-formules.md` §6 ; `catalogue.md` §14 | »
  - Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle.
- **ligne 4812** : « | L25 | `abonnements-formules.md` §7 ; `activites-et-limites.md` §17 ; `demandes-repetees.md` §3 ; `devis.md` §1 à §6, §8, §9 ; `documents-de-vente.md` §15 ; `emails-audit-fichiers.md` §14 ; `lois-a-r »
  - Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle.
- **ligne 4814** : « §11, §12, §15, §16 | `.claude/feuille-de-route.md` §8 ; `abonnements-formules.md` §3 ; `comptes-et-equipe.md` §27 ; `documents-de-vente.md` §3 ; `emails-audit-fichiers.md` §10, §14 ; `paiements-et-avo »
  - Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle.
- **ligne 4816** : « §16, §19 | `.claude/feuille-de-route.md` §8 ; `abonnements-formules.md` §6 | »
  - Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle.
- **ligne 4817** : « §28 | `.claude/feuille-de-route.md` §8 ; `abonnements-formules.md` §6 | »
  - Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle.
- **ligne 4819** : « §20 | `.claude/feuille-de-route.md` §8 ; `abonnements-formules.md` §4 ; `comptes-et-equipe.md` §10 ; `tableau-de-bord.md` §1 ; `vitesse-et-tables-de-totaux.md` §9 | »
  - Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle.
- **ligne 4826** : « §5 ; `lois-a-relire.md` §18 | `abonnements-formules.md` §4 ; `achats-et-stock.md` §4 ; `comptes-et-equipe.md` §11 ; `emails-audit-fichiers.md` §38, §39, §45 | »
  - Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle.
- **ligne 4827** : « `charges-et-tva.md` §6 ; `emails-audit-fichiers.md` §55 | `abonnements-formules.md` §6 ; `charges-et-tva.md` §5, §15 ; `comptes-et-equipe.md` §12 | »
  - Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle.
- **ligne 4828** : « §1 à §10, §23, §25, §27, §35 à §37, §39 à §45 | `abonnements-formules.md` §4 ; `achats-et-stock.md` §23, §24 ; `charges-et-tva.md` §13, §16 ; `comptes-et-equipe.md` §17 ; `demandes-repetees.md` §2 ; ` »
  - Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle.
- **ligne 4829** : « §10, §11, §13 à §15 | `.claude/feuille-de-route.md` §14 ; `abonnements-formules.md` §4, §6 ; `caisse-et-clotures.md` §18 ; `comptes-et-equipe.md` §17 ; `emails-audit-fichiers.md` §4, §41 ; `isolation- »
  - Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle.
- **ligne 4834** : « §4 | `.claude/feuille-de-route.md` §10 ; `abonnements-formules.md` §21, §22 ; `achats-et-stock.md` §5, §10, §11 ; `emails-audit-fichiers.md` §44 ; `facture-electronique.md` §1, §25 ; `tableau-de-bord. »
  - Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle.
- **ligne 4842** : « §20 ; `lois-a-relire.md` §25 ; `tableau-de-bord.md` §35 | `abonnements-formules.md` §9 ; `caisse-et-clotures.md` §2 ; `inscription-et-verification.md` §25 | »
  - Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle.
- **ligne 4844** : « | L48 | `abonnements-formules.md` §11 ; `cabinets.md` §1, §14, §17 à §25, §27, §35, §53 ; `conservation-et-effacements.md` §17 ; `demandes-repetees.md` §10 ; `ecrans.md` §49 ; `equipe-du-cabinet.md` § »
  - Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle.
- **ligne 4846** : « §7 ; `isolation-et-lectures.md` §18 | `abonnements-formules.md` §10, §11 ; `cabinets.md` §1, §14 ; `comptes-et-equipe.md` §4 ; `isolation-cabinets.md` §8 ; `isolation-et-lectures.md` §20 | »
  - Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle.
- **ligne 4849** : « §36 | `.claude/feuille-de-route.md` §13 ; `abonnements-formules.md` §5 ; `comptabilite.md` §5, §10 ; `tableau-de-bord.md` §15 ; `vitesse-et-tables-de-totaux.md` §15 | »
  - Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle.
- **ligne 4883** : « §19 ; `vitesse-et-tables-de-totaux.md` §18 | `abonnements-formules.md` §5, §8 ; `api-et-webhooks.md` §1 ; `comptabilite-cloture-banque-et-tresorerie.md` §7 ; `donnees-personnelles.md` §5 ; `ecrans.md` »
  - Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle.
- **ligne 4884** : « | L83 | `.claude/feuille-de-route.md` §20 ; `abonnements-formules.md` §16 à §20, §23, §25 à §35 ; `abonnements.md` §1 à §49, §51 à §55, §57 ; `cabinets.md` §54 ; `conservation-et-effacements.md` §33 ; »
  - Lot L83 : sections à renuméroter après réécriture.
- **ligne 4885** : « §21 ; `vitesse-et-tables-de-totaux.md` §22 | `abonnements-formules.md` §16 ; `cabinets.md` §11, §12 ; `caisse-et-clotures.md` §25 ; `connexion-et-securite.md` §43, §44 ; `donnees-personnelles.md` §3, »
  - Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle.
- **ligne 4890** : « | L108 | `ecrans.md` §23.2, §23.3, §38.2 | `abonnements-formules.md` §6, §16 ; `activites-et-limites.md` §7 ; `ecrans.md` §23, §38.1 | »
  - Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle.
- **ligne 4893** : « ; `outillage.md` §27 | `.claude/feuille-de-route.md` §17 ; `abonnements-formules.md` §35 ; `donnees-personnelles.md` §5, §11 ; `ecrans.md` §23, §23.4 ; `nouveau-piliqi.md` §4 | »
  - Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle.
- **ligne 4897** : « §21 à §23, §26 à §35 ; `.claude/feuille-de-route.md` §7 ; `abonnements-formules.md` §2, §12, §13 ; `catalogue.md` §22 ; `comptabilite.md` §6 ; `comptes-et-equipe.md` §24 ; `conservation-et-effacements »
  - Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle.
- **ligne 4906** : « | L90 | Formule de la société et garde des fonctions | après L08 | Socle et fondations | »
  - Titre du lot : « Fonctions de la société et leur garde ».
- **ligne 4931** : « - **L83** · Abonnements : quatre formules, options, factures comptées, paiement à l'année (étape 12). »
  - Titre du lot : la carte.
- **ligne 4940** : « 1. La garde des fonctions de chaque formule (route, action, tâche, menus) était dans L83, alors que chaque lot d'une fonction gardée la demande avant ; or `abonnements.md` (« Le code de l'abonnement a »
  - Écart 1 : « la garde des fonctions de la carte » (L90).
- **ligne 4960** : « 4.5 disait la formule « Q24.1 ouverte » ; elle est close (quatre formules du 19/12/2026). — option a : 4.8 le dit ; L90 et L83 suivent `abonnements-formules.md`. »
  - « Carte du 22/12 » ; L90 et L83.
- **ligne 4962** : « de l'éditeur du 19/12/2026, S097-an) : L83 le code, comme `abonnements-formules.md` l'écrit. »
  - Renvoi au fichier : suivre son renommage.
- **ligne 4977** : « | L90 | S067 : `abonnements-formules.md` §2, `abonnements-formules.md` §5 ; S097 : `abonnements-formules.md` §15 ; S108 : `abonnements-formules.md` §15 ; S141 : `abonnements-formules.md` §2 | — | »
  - Références de sections à renuméroter.
- **ligne 5017** : « §20, `abonnements.md` §6 ; S097 : `abonnements-formules.md` §16 ; S133 : `abonnements-formules.md` §16 ; S135 : `abonnements.md` §52 ; S136 : `abonnements.md` §52, `abonnements.md` §6 ; S253 : `.claud »
  - Renvoi aux sections de `abonnements-formules.md` : numéros (et nom du fichier) à refaire après réécriture de la règle.
- **ligne 5051** : « | 12 · Abonnements | L90 (formule et garde des fonctions), L83 | »
  - « Fonctions et garde ».
- **ligne 5338** : « Le lot W14 de l'étude a dessiné ceux de l'invitation « En attente » d'une société validée sans la Complète, pour L48 et L83 (étude W14 du 20/12/2026, `etudes/etude-w14/classement.json` et `etudes/etud »
  - « Sans « Votre comptable » ».
- **ligne 5344** : « - la formule, ses limites et son prix : écrits depuis (quatre formules du 19/12/2026, `abonnements-formules.md` ; Q24.1 close) : L90 et L83 ; le prix d'une période partielle est écrit depuis (au jou »
  - « Le forfait, les fonctions et leurs prix (carte du 22/12) ».

## `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/9-site-public/etude-des-sites-caisse-et-metiers.md` (4)

- **ligne 616** : « - Q6. Le prix de l'abonnement : seule l'unité est écrite (il compte les établissements, étape 12, `societe-et-etablissements.md`) ; montant, engagement, essai gratuit et frais de reprise sont à décide »
  - Périmé : le prix est celui de la carte (par société), la caisse à 20 € par établissement.
- **ligne 656** : « **R6. Le prix : la même phrase sur chaque page**, HT, par établissement, avec un lien vers « Abonnements », une fois le prix décidé (Q6). Aucune page de métier ne donne un autre prix. D'ici là, rien. »
  - Phrase à remplacer : « forfait 13 € HT par mois, plus les fonctions que vous ajoutez » ; plus « par établissement ».
- **ligne 828** : « - Prix : l'abonnement compte les établissements (étape 12) ; la phrase de prix le dit, une fois décidée. »
  - Périmé : forfait par société, fonctions, options.
- **ligne 870** : « **R25. Le prix :** HT, par établissement, sur la seule page « Abonnements », avec l'engagement, l'essai et les frais de reprise, une fois décidés (Q6). Jamais en dollars, jamais différent d'une page à »
  - Périmé : forfait par société (carte).

## `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/9-site-public/etude-des-sites-gestion.md` (3)

- **ligne 592** : « chaque page lui est montrée en image avant d'être créée. Les montants des abonnements se décident à l'étape 12 : les points qui en dépendent sont des questions. »
  - Document d'étude : montants décidés par la carte (13 €, fonctions, plafond 79 €).
- **ligne 620** : « 8. « Abonnements » : le prix par établissement et un exemple chiffré. »
  - Prix par société (forfait) et non par établissement.
- **ligne 627** : « est compris à côté de chaque prix, comme Stripe et Evoliz. Montants, formules et nombre de comptes compris : questions de l'étape 12. »
  - Décidés : carte, 1 compte compris.

## `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/9-site-public/idees-des-pages.json` (51)

- **ligne 126** : « "texte": "PILIQI réunit caisse, factures, achats et stock, TVA et comptabilité, pour chacun de vos établissements, en ligne, sur ordinateur comme sur téléphone, sans rien à installer.", »
  - Idée 8 : Ne pas présenter TVA et comptabilité comme comprises : « TVA en temps réel » et « Comptabilité » s'ajoutent ; la caisse au comptoir est une option.
- **ligne 359** : « "texte": "PILIQI compte la TVA de chaque mois d'après la loi, les biens au mois de leur livraison, les services au mois de leur encaissement, et l'affiche en estimation jusqu'à votre déclaration." »
  - Idée 28 : Dire que c'est la fonction « TVA en temps réel » (en plus du forfait) ; le dire.
- **ligne 369** : « "texte": "Déposez vos charges avec leur pièce : PILIQI propose la TVA déductible selon la loi (véhicules, carburant, cadeaux) et dit pourquoi ; votre comptable la valide, ou vous-même sans comptab »
  - Idée 29 : Fonction « Charges » ; le comptable ne valide qu'avec « Votre comptable » aussi.
- **ligne 379** : « "texte": "La déclaration de TVA (CA3) : avec votre cabinet lié, elle se prépare dans PILIQI et part après votre accord ; sans cabinet, vous la déposez vous-même et la notez dans PILIQI, qui repren »
  - Idée 30 : CA3 : « TVA en temps réel » (« Charges » ajoutée), et « Votre comptable » pour la préparation par le cabinet.
- **ligne 399** : « "texte": "Votre expert-comptable lit les pièces que vous lui ouvrez, case par case, sans jamais entrer dans vos établissements ; vous pouvez mettre fin au lien quand vous voulez.", »
  - Idée 32 : Fonction « Votre comptable ».
- **ligne 409** : « "texte": "PILIQI tient toute votre comptabilité générale, même sans cabinet : écritures générées depuis chaque document, lettrage, rapprochement bancaire, grand livre, balance, immobilisations, cl »
  - Idée 33 : « Comptabilité » (15 € HT) en plus du forfait : retirer « toute … même sans cabinet » comme comprise d'office.
- **ligne 419** : « "texte": "Vous choisissez, exercice par exercice : comptabilité tenue dans PILIQI, par votre cabinet lié, ou hors de PILIQI par votre expert-comptable.", »
  - Idée 34 : Demande « Comptabilité » ; « par votre cabinet lié » demande aussi « Votre comptable ».
- **ligne 501** : « "texte": "Chaque établissement a sa caisse, son stock, ses clients, ses produits, son équipe et sa numérotation, avec son code dans chaque numéro (FAC-LYON1-2026-000001) ; vos fournisseurs sont ce »
  - Idée 40 : « Chaque établissement a sa caisse » : la caisse au comptoir est une option (20 € HT par établissement) ; la caisse sécurisée reste partout.
- **ligne 694** : « "texte": "La page dit dans l'ordre : ce que fait la caisse chaque jour, chaque mois et chaque exercice ; ce que vous gardez, et combien de temps ; l'attestation de l'éditeur, montrée en exemple « »
  - Idée 56 : Page Caisse : dire l'option (20 € HT par mois et par établissement, hors forfait et hors plafond) et ce qui reste compris (caisse sécurisée).
- **ligne 1353** : « "texte": "L'abonnement compte vos établissements, et PILIQI ne prend rien sur les paiements en ligne de vos clients : seul votre prestataire de paiement prend ses frais, sur votre compte chez lui. »
  - Idée 112 : « L'abonnement compte vos établissements » : forfait par société, fonctions, plafond de 79 €, établissements, comptes, factures, caisses.
- **ligne 1363** : « "texte": "Une fois les prix décidés (idée 114) : chaque prix HT et TTC, par établissement et par mois, avec ce qui est compris à côté ; un exemple chiffré (« une société de trois établissements pa »
  - Idée 113 : Prix à réécrire : forfait 13 € HT par société, neuf fonctions et leur prix, plafond 79 €, options ; « par établissement » est faux.
- **ligne 1373** : « "texte": "Prix et formules (montants à fixer par vous).", »
  - Idée 114 : Question close : la carte (13 € + fonctions, plafond 79 €) remplace « un seul prix » et « deux ou trois formules ».
- **ligne 1441** : « "texte": "Ce qui est compris dans le prix : la plateforme agréée, le courrier recommandé de vérification, la caisse sécurisée et son attestation, l'export complet au départ.", »
  - Idée 117 : La plateforme agréée, le courrier, la caisse sécurisée et l'export restent compris dans le forfait ; la caisse au comptoir est à 20 € HT.
- **ligne 1462** : « "texte": "L'engagement.", »
  - Idée 118 : question close (au mois sans engagement, ou à l'année −15 %).
- **ligne 1483** : « "texte": "Les cabinets et leurs clients.", »
  - Idée 119 : Cabinets : abonnement à part (W28) ; ne rien promettre ici avant.
- **ligne 1819** : « "texte": "Il voit vos charges sur la même page que vous, et pose ses questions sur vos pièces mêmes, où vous lui répondez.", »
  - Idée 160 : « Charges » et « Votre comptable ».
- **ligne 1929** : « "texte": "Une facture de frais reçue par la plateforme agréée (loyer, énergie, honoraires) devient, d'un geste, une charge à valider, avec sa pièce ; vos vendeurs déposent leurs notes de frais, ch »
  - Idée 171 : « Charges » (import d'une facture reçue et notes de frais).
- **ligne 1939** : « "texte": "La page « Trésorerie » réunit le solde de votre banque, tiré de vos relevés importés, les espèces de vos caisses, vos factures à encaisser et votre TVA estimée.", »
  - Idée 172 : Fonction « Trésorerie » ; la TVA estimée demande « TVA en temps réel ».
- **ligne 1969** : « "texte": "Les graphiques ne se montrent qu'au propriétaire et à l'administrateur ou au responsable à qui il les coche, jamais à un vendeur ; votre comptable ne voit ni vos graphiques ni vos chiffr »
  - Idée 175 : Les graphiques sont la fonction « Chiffres clés ».
- **ligne 2009** : « "texte": "PILIQI prépare vos comptes annuels et votre liasse fiscale sans les déposer : vous les déposez par votre propre voie, puis notez le dépôt ; il n'estime ni votre impôt sur les sociétés ni »
  - Idée 179 : Comptes annuels et liasse : « Comptabilité ».
- **ligne 2135** : « "texte": "Si l'idée 206 est retenue en a : une page pour la société, en dix sections. 1. Le haut : le titre « Votre expert-comptable travaille dans PILIQI, avec vous. », l'idée 191, la bande du fi »
  - Idée 190 : Page « Avec votre comptable » : dire « Votre comptable » (15 € HT).
- **ligne 2145** : « "texte": "Votre expert-comptable travaille avec vous de l'une de deux façons, un seul à la fois : depuis l'espace de son cabinet, lié au vôtre, ou, tant que son cabinet n'est pas vérifié dans PILI »
  - Idée 191 : « Votre comptable ».
- **ligne 2155** : « "texte": "Vous désignez vous-même un cabinet vérifié, cherché par son SIREN ou son nom, et le lien naît quand il accepte ; un expert-comptable dont le cabinet n'est pas encore dans PILIQI, vous le »
  - Idée 192 : « Votre comptable ».
- **ligne 2165** : « "texte": "Vous choisissez ce qu'il voit : huit cases, vos établissements, tous ou quelques-uns, et vos partages (banque en lecture seule, justificatifs, factures reçues, paie, juridique) ; il ne v »
  - Idée 193 : « Votre comptable » ; ce qu'il voit dépend aussi des fonctions prises.
- **ligne 2175** : « "texte": "Il lit vos pièces mois par mois, avec les fichiers reçus de vos fournisseurs, le stock de chaque établissement ouvert à toute date et vos chiffres par mois et par année ; il marque chaqu »
  - Idée 194 : « Votre comptable » ; chiffres et stock selon les fonctions.
- **ligne 2195** : « "texte": "Votre comptabilité tenue dans PILIQI s'écrit en temps réel : chaque facture, achat validé, paiement ou clôture du jour passe son écriture dans le même enregistrement que lui, et vous la »
  - Idée 196 : « Comptabilité » pour la tenue dans PILIQI.
- **ligne 2205** : « "texte": "Avec votre cabinet lié, « Mon cabinet » vous montre, sur les mêmes écrans que les siens et en lecture seule, ce qu'il produit pour vous (écritures, révision, livrables, échéances), et vo »
  - Idée 197 : « Votre comptable » ; écritures et révision avec « Comptabilité ».
- **ligne 2215** : « "texte": "Vos charges, de toute la société comme de chaque établissement, se voient dès leur dépôt sur la page que votre comptable ouvre aussi : il les valide, ou vous les renvoie avec un mot. Cha »
  - Idée 198 : « Charges » et « Votre comptable ».
- **ligne 2225** : « "texte": "Votre TVA se calcule en temps réel, mois par mois, à chaque affichage, depuis vos ventes, vos achats et vos charges : une estimation jusqu'à votre déclaration, puis le montant déclaré. Q »
  - Idée 199 : « TVA en temps réel » ; charges avec « Charges ».
- **ligne 2235** : « "texte": "Le crédit de TVA que vous aviez en arrivant reste « à vérifier par votre comptable » jusqu'à ce qu'il le confirme ou le corrige, avec un motif.", »
  - Idée 200 : « TVA en temps réel » et « Votre comptable ».
- **ligne 2245** : « "texte": "Avec votre cabinet lié, votre déclaration de TVA (CA3) se prépare et se valide dans son dossier ; vous donnez votre accord avec la double authentification, il la télétransmet dès votre a »
  - Idée 201 : CA3 par le cabinet : « TVA en temps réel », « Charges » et « Votre comptable ».
- **ligne 2255** : « "texte": "Votre comptable pose sa question sur la pièce elle-même ; vous la lisez et y répondez sur la fiche de cette pièce, par un texte ou des pièces jointes. Votre « À faire » compte ces questi »
  - Idée 202 : « Votre comptable ».
- **ligne 2265** : « "texte": "Vos messages, ses demandes de documents, chacune avec sa date attendue, et vos dépôts se font sur « Mon cabinet » ou « Mon expert-comptable » et se gardent dix ans, même après la fin du »
  - Idée 203 : « Votre comptable ».
- **ligne 2285** : « "texte": "Vous mettez fin au lien quand vous voulez : l'accès s'arrête aussitôt, et vous gardez vos pièces, votre comptabilité tenue dans PILIQI, les livrables remis, les CA3 déposées pour vous et »
  - Idée 205 : « Votre comptable » ; retirer la fonction finit aussi le lien, au mois suivant.
- **ligne 2346** : « "texte": "Cette facture se lit dans « Factures de PILIQI » et s'importe en charge de toute la société, comme celles de vos fournisseurs, le type « Abonnements et logiciels » proposé.", »
  - Idée 210 : Import en charge : « Charges » ; sans elle, la facture se lit et se télécharge.
- **ligne 2438** : « "texte": "Comparez avec l'année précédente d'un clic, et suivez votre marge brute et vos meilleurs produits, pour un établissement ou pour tous.", »
  - Idée 303 : Fonction « Chiffres clés ».
- **ligne 2489** : « "texte": "Vous teniez votre comptabilité ailleurs ? Votre premier exercice tenu dans PILIQI s'ouvre par votre bilan d'ouverture, importé du FEC de l'exercice précédent ou d'une balance, et contrôl »
  - Idée 307 : Bilan d'ouverture : « Comptabilité ».
- **ligne 2499** : « "texte": "Prix et formules. Cette idée remplace l'option a de l'idée 114 (« Un seul prix par établissement ouvert et par mois, toutes les fonctions comprises »), que la décision de l'éditeur du 14 »
  - Idée 400 : Idée périmée : remplacée par la carte (22/12).
- **ligne 2525** : « "texte": "Trois formules, un prix par établissement et par mois. Légère : 15 € HT, jusqu'à 50 factures par mois. Étendue : 29 € HT, jusqu'à 300 factures, avec vos chiffres clés, vos graphiques et »
  - Idée 401 : Idée périmée (Légère, Étendue, Complète par établissement) : forfait 13 € HT par société et fonctions à la carte.
- **ligne 2535** : « "texte": "Seules vos factures comptent. Vos tickets, vos avoirs et vos factures d'acompte ne comptent jamais, ni la facture qui remplace une facture annulée par un avoir : corriger une facture ne »
  - Idée 402 : mêmes changements (acomptes, QR1 ; « forfait » au lieu de « formule »).
- **ligne 2545** : « "texte": "Au-delà de la limite, rien ne s'arrête : vos factures partent et votre caisse vend. Chaque facture en plus coûte 0,20 € HT, et votre mois ne coûte jamais plus que la formule du dessus. V »
  - Idée 403 : Au-delà : 0,30 € HT la facture, sans « formule du dessus » ; rien ne s'arrête ; alerte à 80 %.
- **ligne 2555** : « "texte": "« Quelle formule pour vous ? » : deux champs, le nombre d'établissements et les factures d'un mois ; la page montre le prix de chaque formule, supplément compris, et la moins chère pour »
  - Idée 404 : Calculateur : forfait, fonctions cochées, plafond, établissements, comptes, factures, caisses, sans appel au serveur.
- **ligne 2565** : « "texte": "Ce qui est compris dans chaque formule. Cette idée remplace l'option a de l'idée 117 (« Tout compris, dit en clair sous les prix ») : avec plusieurs formules, « tout compris » ne vaut pl »
  - Idée 405 : Bloc « Dans votre forfait » de la v8 (au lieu de « Dans chaque formule ») ; comptabilité et comptes sans limite n'y sont plus ; caisse sécurisée oui.
- **ligne 2586** : « "texte": "Changez de formule quand vous voulez. Pour monter, c'est dès aujourd'hui ; pour descendre, à la date que vous choisissez. Le jour du changement compte à la plus haute des deux, et rien d »
  - Idée 406 : « Ajoutez ou retirez une fonction : tout de suite, ou au mois suivant ».
- **ligne 2596** : « "texte": "Pendant vos douze premiers mois, chaque formule garde le prix, la limite et le supplément du jour de votre validation, même si vous en changez.", »
  - Idée 407 : Pendant douze mois : le prix du forfait, des fonctions et options du jour de la validation (QR4).
- **ligne 2606** : « "texte": "Cabinets : vous choisissez votre formule comme toute société, et chacune a toutes vos fonctions de cabinet, sans prix par dossier. Vos clients paient leur propre abonnement ; leur formul »
  - Idée 408 : Cabinets : abonnement à part (W28).
- **ligne 2616** : « "texte": "Les trois prix s'écrivent toujours ensemble, HT d'abord, puis TTC à 20 %, à 8,5 % et sans TVA ; jamais « dès », « à partir de », prix barré ni badge « populaire » ; c'est la phrase de pr »
  - Idée 409 : « Trois prix » : le prix du forfait et des fonctions, HT d'abord.
- **ligne 2626** : « "texte": "Trois formules : 15 €, 29 € ou 49 € HT par établissement et par mois, sans engagement.", »
  - Idée 410 : Idée périmée : « 13 € HT par mois, puis les fonctions ; sans engagement » (à l'année, 12 mois payés).
- **ligne 2799** : « "texte": "La section « Abonnements » met le prix en très grand, puis la suite de sa phrase, l'idée 112 et le lien ; à droite, la capture de l'écran « Abonnement ». Sur téléphone, la capture devien »
  - Idée 227 : Le prix en très grand : « 13 € HT par mois » (forfait) et ses fonctions ; capture de l'écran « Abonnement » à redessiner.
- **ligne 2900** : « "texte": "La page « Abonnements » montre les formules en colonnes, de la formule de base à la formule complète, chacune en carte : son nom, son prix mensuel HT par établissement en grand, ses limi »
  - Idée 236 : Plus de cartes de formules en colonnes : la page de la carte (forfait, fonctions à cocher, total en direct, options).
- **ligne 2920** : « "texte": "Le prix de l'accueil, maintenant qu'il y a plusieurs formules (décision de l'éditeur du 14/12/2026, `abonnements.md` : « de la formule de base à la formule complète »). Le dessin en cour »
  - Idée 238 : Question close : l'accueil dit le prix du forfait de la carte, jamais trois formules ; « 49 € tout compris » est faux.

## `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/9-site-public/idees-des-pages.md` (52)

- **ligne 87** : « **8. Contenu.** « PILIQI réunit caisse, factures, achats et stock, TVA et comptabilité, pour chacun de vos établissements, en ligne, sur ordinateur comme sur téléphone, sans rien à installer. » »
  - Ne pas présenter TVA et comptabilité comme comprises : « TVA en temps réel » et « Comptabilité » s'ajoutent ; la caisse au comptoir est une option.
- **ligne 166** : « **28. Contenu.** « PILIQI compte la TVA de chaque mois d'après la loi, les biens au mois de leur livraison, les services au mois de leur encaissement, et l'affiche en estimation jusqu'à votre déclarat »
  - Dire que c'est la fonction « TVA en temps réel » (en plus du forfait) ; le dire.
- **ligne 169** : « **29. Contenu.** « Déposez vos charges avec leur pièce : PILIQI propose la TVA déductible selon la loi (véhicules, carburant, cadeaux) et dit pourquoi ; votre comptable la valide, ou vous-même sans co »
  - Fonction « Charges » ; le comptable ne valide qu'avec « Votre comptable » aussi.
- **ligne 172** : « **30. Contenu.** « La déclaration de TVA (CA3) : avec votre cabinet lié, elle se prépare dans PILIQI et part après votre accord ; sans cabinet, vous la déposez vous-même et la notez dans PILIQI, qui r »
  - CA3 : « TVA en temps réel » (« Charges » ajoutée), et « Votre comptable » pour la préparation par le cabinet.
- **ligne 178** : « **32. Contenu.** « Votre expert-comptable lit les pièces que vous lui ouvrez, case par case, sans jamais entrer dans vos établissements ; vous pouvez mettre fin au lien quand vous voulez. » »
  - Fonction « Votre comptable ».
- **ligne 181** : « **33. Contenu.** « PILIQI tient toute votre comptabilité générale, même sans cabinet : écritures générées depuis chaque document, lettrage, rapprochement bancaire, grand livre, balance, immobilisation »
  - « Comptabilité » (15 € HT) en plus du forfait : retirer « toute … même sans cabinet » comme comprise d'office.
- **ligne 184** : « **34. Contenu.** « Vous choisissez, exercice par exercice : comptabilité tenue dans PILIQI, par votre cabinet lié, ou hors de PILIQI par votre expert-comptable. » »
  - Demande « Comptabilité » ; « par votre cabinet lié » demande aussi « Votre comptable ».
- **ligne 210** : « **40. Contenu.** « Chaque établissement a sa caisse, son stock, ses clients, ses produits, son équipe et sa numérotation, avec son code dans chaque numéro (FAC-LYON1-2026-000001) ; vos fournisseurs so »
  - « Chaque établissement a sa caisse » : la caisse au comptoir est une option (20 € HT par établissement) ; la caisse sécurisée reste partout.
- **ligne 278** : « **56. Forme.** La page dit dans l'ordre : ce que fait la caisse chaque jour, chaque mois et chaque exercice ; ce que vous gardez, et combien de temps ; l'attestation de l'éditeur, montrée en exemple « »
  - Page Caisse : dire l'option (20 € HT par mois et par établissement, hors forfait et hors plafond) et ce qui reste compris (caisse sécurisée).
- **ligne 508** : « **112. Contenu.** « L'abonnement compte vos établissements, et PILIQI ne prend rien sur les paiements en ligne de vos clients : seul votre prestataire de paiement prend ses frais, sur votre compte che »
  - « L'abonnement compte vos établissements » : forfait par société, fonctions, plafond de 79 €, établissements, comptes, factures, caisses.
- **ligne 513** : « **113. Forme.** Une fois les prix décidés (idée 114) : chaque prix HT et TTC, par établissement et par mois, avec ce qui est compris à côté ; un exemple chiffré (« une société de trois établissements »
  - Prix à réécrire : forfait 13 € HT par société, neuf fonctions et leur prix, plafond 79 €, options ; « par établissement » est faux.
- **ligne 517** : « **114. Question.** Prix et formules (montants à fixer par vous). »
  - Question close : la carte (13 € + fonctions, plafond 79 €) remplace « un seul prix » et « deux ou trois formules ».
- **ligne 530** : « **117. Question.** Ce qui est compris dans le prix : la plateforme agréée, le courrier recommandé de vérification, la caisse sécurisée et son attestation, l'export complet au départ. »
  - La plateforme agréée, le courrier, la caisse sécurisée et l'export restent compris dans le forfait ; la caisse au comptoir est à 20 € HT.
- **ligne 534** : « **118. Question.** L'engagement. »
  - Question close : au mois sans engagement, ou à l'année avec 15 % de moins (12 mois payés d'avance, non remboursés) ; les fonctions se retirent au mois suivant ou à la fin de l'année.
- **ligne 538** : « **119. Question.** Les cabinets et leurs clients. »
  - Cabinets : abonnement à part (W28) ; ne rien promettre ici avant.
- **ligne 754** : « **160. Contenu.** « Il voit vos charges sur la même page que vous, et pose ses questions sur vos pièces mêmes, où vous lui répondez. » »
  - « Charges » et « Votre comptable ».
- **ligne 794** : « **171. Contenu.** « Une facture de frais reçue par la plateforme agréée (loyer, énergie, honoraires) devient, d'un geste, une charge à valider, avec sa pièce ; vos vendeurs déposent leurs notes de fra »
  - « Charges » (import d'une facture reçue et notes de frais).
- **ligne 797** : « **172. Contenu.** « La page « Trésorerie » réunit le solde de votre banque, tiré de vos relevés importés, les espèces de vos caisses, vos factures à encaisser et votre TVA estimée. » »
  - Fonction « Trésorerie » ; la TVA estimée demande « TVA en temps réel ».
- **ligne 809** : « **175. Contenu.** « Les graphiques ne se montrent qu'au propriétaire et à l'administrateur ou au responsable à qui il les coche, jamais à un vendeur ; votre comptable ne voit ni vos graphiques ni vos »
  - Les graphiques sont la fonction « Chiffres clés ».
- **ligne 826** : « **179. Contenu.** « PILIQI prépare vos comptes annuels et votre liasse fiscale sans les déposer : vous les déposez par votre propre voie, puis notez le dépôt ; il n'estime ni votre impôt sur les socié »
  - Comptes annuels et liasse : « Comptabilité ».
- **ligne 880** : « **190. Forme.** Si l'idée 206 est retenue en a : une page pour la société, en dix sections. 1. Le haut : le titre « Votre expert-comptable travaille dans PILIQI, avec vous. », l'idée 191, la bande du »
  - Page « Avec votre comptable » : dire « Votre comptable » (15 € HT).
- **ligne 884** : « **191. Contenu.** « Votre expert-comptable travaille avec vous de l'une de deux façons, un seul à la fois : depuis l'espace de son cabinet, lié au vôtre, ou, tant que son cabinet n'est pas vérifié dan »
  - « Votre comptable ».
- **ligne 889** : « **192. Contenu.** « Vous désignez vous-même un cabinet vérifié, cherché par son SIREN ou son nom, et le lien naît quand il accepte ; un expert-comptable dont le cabinet n'est pas encore dans PILIQI, v »
  - « Votre comptable ».
- **ligne 892** : « **193. Contenu.** « Vous choisissez ce qu'il voit : huit cases, vos établissements, tous ou quelques-uns, et vos partages (banque en lecture seule, justificatifs, factures reçues, paie, juridique) ; i »
  - « Votre comptable » ; ce qu'il voit dépend aussi des fonctions prises.
- **ligne 897** : « **194. Contenu.** « Il lit vos pièces mois par mois, avec les fichiers reçus de vos fournisseurs, le stock de chaque établissement ouvert à toute date et vos chiffres par mois et par année ; il marque »
  - « Votre comptable » ; chiffres et stock selon les fonctions.
- **ligne 905** : « **196. Contenu.** « Votre comptabilité tenue dans PILIQI s'écrit en temps réel : chaque facture, achat validé, paiement ou clôture du jour passe son écriture dans le même enregistrement que lui, et vo »
  - « Comptabilité » pour la tenue dans PILIQI.
- **ligne 908** : « **197. Contenu.** « Avec votre cabinet lié, « Mon cabinet » vous montre, sur les mêmes écrans que les siens et en lecture seule, ce qu'il produit pour vous (écritures, révision, livrables, échéances), »
  - « Votre comptable » ; écritures et révision avec « Comptabilité ».
- **ligne 913** : « **198. Contenu.** « Vos charges, de toute la société comme de chaque établissement, se voient dès leur dépôt sur la page que votre comptable ouvre aussi : il les valide, ou vous les renvoie avec un mo »
  - « Charges » et « Votre comptable ».
- **ligne 918** : « **199. Contenu.** « Votre TVA se calcule en temps réel, mois par mois, à chaque affichage, depuis vos ventes, vos achats et vos charges : une estimation jusqu'à votre déclaration, puis le montant décl »
  - « TVA en temps réel » ; charges avec « Charges ».
- **ligne 921** : « **200. Contenu.** « Le crédit de TVA que vous aviez en arrivant reste « à vérifier par votre comptable » jusqu'à ce qu'il le confirme ou le corrige, avec un motif. » »
  - « TVA en temps réel » et « Votre comptable ».
- **ligne 924** : « **201. Contenu.** « Avec votre cabinet lié, votre déclaration de TVA (CA3) se prépare et se valide dans son dossier ; vous donnez votre accord avec la double authentification, il la télétransmet dès v »
  - CA3 par le cabinet : « TVA en temps réel », « Charges » et « Votre comptable ».
- **ligne 929** : « **202. Contenu.** « Votre comptable pose sa question sur la pièce elle-même ; vous la lisez et y répondez sur la fiche de cette pièce, par un texte ou des pièces jointes. Votre « À faire » compte ces »
  - « Votre comptable ».
- **ligne 934** : « **203. Contenu.** « Vos messages, ses demandes de documents, chacune avec sa date attendue, et vos dépôts se font sur « Mon cabinet » ou « Mon expert-comptable » et se gardent dix ans, même après la f »
  - « Votre comptable ».
- **ligne 942** : « **205. Contenu.** « Vous mettez fin au lien quand vous voulez : l'accès s'arrête aussitôt, et vous gardez vos pièces, votre comptabilité tenue dans PILIQI, les livrables remis, les CA3 déposées pour v »
  - « Votre comptable » ; retirer la fonction finit aussi le lien, au mois suivant.
- **ligne 969** : « **210. Contenu.** « Cette facture se lit dans « Factures de PILIQI » et s'importe en charge de toute la société, comme celles de vos fournisseurs, le type « Abonnements et logiciels » proposé. » »
  - Import en charge : « Charges » ; sans elle, la facture se lit et se télécharge.
- **ligne 1014** : « **303. Contenu.** « Comparez avec l'année précédente d'un clic, et suivez votre marge brute et vos meilleurs produits, pour un établissement ou pour tous. » »
  - Fonction « Chiffres clés ».
- **ligne 1044** : « **307. Contenu.** « Vous teniez votre comptabilité ailleurs ? Votre premier exercice tenu dans PILIQI s'ouvre par votre bilan d'ouverture, importé du FEC de l'exercice précédent ou d'une balance, et c »
  - Bilan d'ouverture : « Comptabilité ».
- **ligne 1066** : « ## Ajout du 14/12/2026 : les formules d'abonnement (idées 400 à 410) »
  - Section entière (idées 400 à 410, options et sources) périmée : la carte remplace les trois formules.
- **ligne 1072** : « **400. Question.** Prix et formules. Cette idée remplace l'option a de l'idée 114 (« Un seul prix par établissement ouvert et par mois, toutes les fonctions comprises »), que la décision de l'éditeur »
  - Idée périmée : remplacée par la carte (22/12).
- **ligne 1078** : « **401. Contenu.** Trois formules, un prix par établissement et par mois. Légère : 15 € HT, jusqu'à 50 factures par mois. Étendue : 29 € HT, jusqu'à 300 factures, avec vos chiffres clés, vos graphiques »
  - Idée périmée (Légère, Étendue, Complète par établissement) : forfait 13 € HT par société et fonctions à la carte.
- **ligne 1082** : « **402. Contenu.** Seules vos factures comptent. Vos tickets, vos avoirs et vos factures d'acompte ne comptent jamais, ni la facture qui remplace une facture annulée par un avoir : corriger une facture »
  - Ce qui compte : conforme à la carte (tickets, avoirs, acomptes ne comptent pas) mais la règle actuelle compte les acomptes (QR1) ; « formule » devient « forfait ».
- **ligne 1086** : « **403. Contenu.** Au-delà de la limite, rien ne s'arrête : vos factures partent et votre caisse vend. Chaque facture en plus coûte 0,20 € HT, et votre mois ne coûte jamais plus que la formule du dessu »
  - Au-delà : 0,30 € HT la facture, sans « formule du dessus » ; rien ne s'arrête ; alerte à 80 %.
- **ligne 1090** : « **404. Forme.** « Quelle formule pour vous ? » : deux champs, le nombre d'établissements et les factures d'un mois ; la page montre le prix de chaque formule, supplément compris, et la moins chère pou »
  - Calculateur : forfait, fonctions cochées, plafond, établissements, comptes, factures, caisses, sans appel au serveur.
- **ligne 1094** : « **405. Question.** Ce qui est compris dans chaque formule. Cette idée remplace l'option a de l'idée 117 (« Tout compris, dit en clair sous les prix ») : avec plusieurs formules, « tout compris » ne va »
  - Bloc « Dans votre forfait » de la v8 (au lieu de « Dans chaque formule ») ; comptabilité et comptes sans limite n'y sont plus ; caisse sécurisée oui.
- **ligne 1099** : « **406. Contenu.** Changez de formule quand vous voulez. Pour monter, c'est dès aujourd'hui ; pour descendre, à la date que vous choisissez. Le jour du changement compte à la plus haute des deux, et ri »
  - « Ajoutez ou retirez une fonction : tout de suite, ou au mois suivant ».
- **ligne 1103** : « **407. Contenu.** Pendant vos douze premiers mois, chaque formule garde le prix, la limite et le supplément du jour de votre validation, même si vous en changez. »
  - Pendant douze mois : le prix du forfait, des fonctions et options du jour de la validation (QR4).
- **ligne 1107** : « **408. Contenu.** Cabinets : vous choisissez votre formule comme toute société, et chacune a toutes vos fonctions de cabinet, sans prix par dossier. Vos clients paient leur propre abonnement ; leur fo »
  - Cabinets : abonnement à part (W28).
- **ligne 1111** : « **409. Forme.** Les trois prix s'écrivent toujours ensemble, HT d'abord, puis TTC à 20 %, à 8,5 % et sans TVA ; jamais « dès », « à partir de », prix barré ni badge « populaire » ; c'est la phrase de »
  - « Trois prix » : le prix du forfait et des fonctions, HT d'abord.
- **ligne 1117** : « **410. Contenu.** Trois formules : 15 €, 29 € ou 49 € HT par établissement et par mois, sans engagement. »
  - Idée périmée : « 13 € HT par mois, puis les fonctions ; sans engagement » (à l'année, 12 mois payés).
- **ligne 1178** : « **227. Forme.** La section « Abonnements » met le prix en très grand, puis la suite de sa phrase, l'idée 112 et le lien ; à droite, la capture de l'écran « Abonnement ». Sur téléphone, la capture devi »
  - Le prix en très grand : « 13 € HT par mois » (forfait) et ses fonctions ; capture de l'écran « Abonnement » à redessiner.
- **ligne 1182** : « **238. Question.** Le prix de l'accueil, maintenant qu'il y a plusieurs formules (décision de l'éditeur du 14/12/2026, `abonnements.md` : « de la formule de base à la formule complète »). Le dessin en »
  - Question close : l'accueil dit le prix du forfait de la carte, jamais trois formules ; « 49 € tout compris » est faux.
- **ligne 1189** : « **236. Forme.** La page « Abonnements » montre les formules en colonnes, de la formule de base à la formule complète, chacune en carte : son nom, son prix mensuel HT par établissement en grand, ses li »
  - Plus de cartes de formules en colonnes : la page de la carte (forfait, fonctions à cocher, total en direct, options).
