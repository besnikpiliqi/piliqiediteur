# W30 · lot 1 · relecture adverse : exactitude et mots de l'éditeur

Rôle : relecteur adverse, sans rien corriger. Sources lues : `proposition.json` (135 entrées), `proposition.md`, `questions-lot1.md`, `plan-lot1.json`, `couverture-lot1.tsv`, `../decisions-de-claude.md` (qui prime), `../../W28-abonnement/decision-editeur-23-12-gratuit-et-commission.md`, `../critique-cabinet.md` (C12, C13). Dépôt : commit 84734c3d, égal à la branche distante, arbre propre, rien écrit dedans.

Résultat : **deux défauts bloquants** (§ 3), **huit non bloquants** et une remarque (§ 4). Tout le reste est juste (§ 2 et § 5). Verdict : ok = faux.

## 1. Contrôles de controle.py refaits par un script à part

Scripts dans /tmp/claude-0/s/776445562285/scratchpad/verif-w30-lot1/ (python3 -I ; controle.py lu, jamais lancé) :

- `verif.py` refait chaque contrôle de controle.py, entrée par entrée :
  - « avant » égal à la ligne du dépôt ;
  - (fichier, ligne) uniques ;
  - sauts de ligne seulement dans les lignes du tableau de CLAUDE.md ;
  - préfixe gardé, aucune ligne vide touchée, raison non vide ;
  - questions QW30-n présentes dans questions-lot1.md avec une option a) recommandée ;
  - ni adresse e-mail, ni identifiant de modèle ;
  - en-tête `paths` des fichiers nouveaux ;
  - « après » différent de « avant » ;
  - aucune date de décision, citation de l'éditeur (bardeaux de 6 mots), code d'étude (P, Q, K, PO) ni « déplacé » ajouté ;
  - une raison qui cite P1 à P8 avec une marque de Claude a aussi une marque de l'éditeur ;
  - aucune « fin » dans lois-a-relire.md, aucune ligne du tableau en fin de CLAUDE.md.
- Il refait aussi les contrôles de l'état final :
  - moins de 40 000 caractères partout (le plus haut : lois-a-relire.md, 39 657 ; cabinets.md, 39 452) ;
  - aucun reste de « Paiement par lien » comme fonction ni à 20 € ;
  - plus de « neuf fonctions », « page dédiée », « abonnement à part », « ne fixe pas sa place comprise » ;
  - identifiants de lois-a-relire.md gardés ;
  - chaque fichier nouveau dans le tableau ;
  - la phrase « au début de chaque lot » nomme lois-a-relire-suite.md.
- Contrôles en plus : codes C, N, B et DROIT ajoutés, colonnes du tableau, nombre de lignes (seul CLAUDE.md passe de 127 à 129, par les deux lignes du tableau permises), caractères invisibles, doubles espaces intérieurs.
- **Résultat : 0 erreur.**
- `renvois.py` contrôle chaque renvoi « voir … » ajouté : tous mènent à une règle qui existe dans l'état final, y compris les débuts de règle changés (« Un cabinet d'expertise comptable » d'abonnements-formules.md l. 27, que visent cabinets.md l. 35 et 97 et societe-et-etablissements.md l. 54).
- `md_vs_json.py` : proposition.md donne, pour les 135 entrées, le même « avant », le même « après » et la même raison que le JSON. Les deux fichiers nouveaux et la ligne de fin y sont entiers.

## 2. Décisions de l'éditeur, une par une

| Décision de l'éditeur | Où elle s'écrit | Écrite telle qu'il l'a dite | Marque |
|---|---|---|---|
| 0,20 € HT par paiement Stripe, pour tout le monde, cabinet compris, en plus des frais de Stripe | commission l. 20, 22, 34 ; af20 ; al42 ; pa38 ; in16 ; ou28 | oui | éditeur, mais l. 20 couvre aussi des parts de Claude (NB1) |
| Toutes les commissions se voient dans l'espace de l'éditeur | commission l. 30 ; ad46 ; il81 ; tb146 | oui, chaque commission, par page | éditeur (montrée), Claude (colonnes, fonction) |
| « Paiement par lien » quitte la carte, entre au forfait, bulle « i » qui dit la commission | af20, af26, af30 ; CLAUDE.md l. 68 (« huit fonctions ») ; de40 ; fr26 ; np31, np37 | oui ; plus aucune fonction « Paiement par lien » ni prix de 20 € | éditeur ; texte de la bulle : Claude |
| P1 : retenue par Stripe, facture du mois déjà payée | commission l. 22, 23 ; in16 ; ab58 | oui | éditeur |
| P2 : 0,20 € HT plus la TVA du territoire, 0,24 / 0,22 / 0,20 € | commission l. 22, 25 ; se93 | oui ; « centime supérieur » marqué Claude (QW30-1) | éditeur ; arrondi : Claude |
| P3 : un acompte puis le solde font deux ; plusieurs factures, une ; litige gagné, aucune | commission l. 20 | oui | éditeur |
| P4 : commission gardée sur un remboursement ou une contestation, sans avoir | commission l. 26 ; ab50 ; in47 | oui | éditeur, mais in47 sans marque (NB2) |
| P5 : une facture à part chaque mois, cabinet compris, même à l'année | commission l. 23 | oui | éditeur ; date et facture complémentaire : Claude |
| P6 : pas de remise de 15 %, hors plafond, prix gardé, préavis | commission l. 27 | oui | éditeur |
| P7 : forfait propre, 0 € compris | commission l. 22, 28 ; tb226 | oui ; mais trois règles écrivent 0,20 € en dur (NB3) | éditeur |
| P8 : trois mois offerts retirés | aucune règle n'en parlait au commit 84734c3d | rien à écrire, rien n'en reste | — |
| Cabinet gratuit, sans condition, sans limite de membres ni de place | af27, af31, af53 ; ab15, ab38 ; cb97, cb99-102 ; se54 ; td59 ; pd25 ; vt97 ; fr27 ; CLAUDE.md l. 48, 68 | oui ; la commission est dite au même endroit (C12) | éditeur ; ligne sans prix : Claude |
| Le client paie la place (1 Go, puis « Stockage ») | place-des-documents.md inchangé sur ce point | oui | — |
| Dépôts du cabinet comptés chez le client, jamais refusés, au-delà de 100 % ; place pleine, seuls les dépôts du client se refusent | pd13, pd16, pd21, pd22, pd25 ; vt97 ; ic33 ; tb226 | oui pour les dépôts du cabinet ; **non pour une sorte de dépôt du client** (défaut bloquant 2) | éditeur ; expert-comptable déclaré : Claude |
| K8 : ce qui ne compte jamais ne compte pas non plus déposé par le cabinet | pd13, pd14, pd25 | oui | Claude, option recommandée |
| Q1 à Q13 | commission l. 21, 24, 28 à 33 ; ec96 ; em46, em49 ; dr31 ; cc37, cc40 ; vt18, vt88, vt89, vt96 | oui | Claude, option recommandée ; écarts annoncés : Q4 (« Factures de PILIQI », écran qui existe, « Abonnements et factures » n'existant pas), Q6 (`627` de la liste en vigueur, `6278` laissé à l'expert-comptable, W30-5) |

Aucun point du lot 2 n'est écrit :

- aucune fin du dossier non lié ;
- aucunes honoraires réservées aux clients liés ;
- aucun « Quitter PILIQI » ni départ du cabinet ;
- K1 à K7 nommés seulement dans des raisons qui disent les laisser (cb35, cb101).

Seuls prix écrits : 0,20 € HT et ses sommes retenues (P2), 79 € (en vigueur), « Stockage » à 5 € dit « prix proposé » (af54, signalé à l'éditeur). Aucun prix n'est inventé.

## 3. Défauts bloquants

### B1 · « Gratuit » partout : la règle touche des textes qui ne parlent pas de PILIQI et contredit la même règle

- **Où.** `commission-paiement-en-ligne.md` (nouveau fichier, entrée #76), l. 28 « Annonce », fin de la ligne : « partout où un écran ou une règle dit « gratuit », la commission se dit au même endroit (C. conso., L. 121-4, 19°, et L. 121-5). »
- **Défaut, par trois points.**
  - Lue à la lettre, elle vise aussi des textes en vigueur qui ne parlent pas de PILIQI :
    - le devis de dépannage d'un particulier, qui imprime « Devis gratuit » (devis.md l. 58 et 59, mention de l'arrêté des devis de dépannage) ;
    - « acquisition gratuite » au dépôt-vente (livre-de-police-et-occasion.md l. 82).
  - Ajouter la commission à ces endroits contredit deux phrases de la même ligne : « aucune autre page d'un établissement ne la montre », ni rien de ce que voit le client.
  - La proposition ne suit pas elle-même sa règle : W30-8 de `lois-a-relire-suite.md` (« accès gratuit, sans condition ni contrepartie ») et lois-a-relire.md l. 203 (« la gratuité des cabinets ») disent « gratuit » sans la commission.
- **Source.** C12 (`critique-cabinet.md`) borne la règle : « partout où « gratuit » s'écrit (conditions générales, page d'abonnement du cabinet, sommaire `CLAUDE.md`, l. 68…) ». Il s'agit de la gratuité de PILIQI pour un cabinet.
- **Correction.** Écrire : « partout où un texte montré à une société ou au public (conditions générales, page publique, page « Abonnement », page de l'invitation d'un cabinet) ou le sommaire `CLAUDE.md` dit que PILIQI est gratuit pour un cabinet, la commission se dit au même endroit ».

### B2 · Les pièces jointes de la société dans les échanges du cabinet échappent à toute limite

- **Où.**
  - `place-des-documents.md` l. 14 (entrée de la proposition), gardée : « la pièce jointe que la société met dans un fil, un message, une demande ou une question du dossier de son cabinet, rangée chez le cabinet », ne compte jamais dans la place de la société.
  - l. 25 (entrée de la proposition) : la place du cabinet compte « les pièces jointes de ses échanges, celles que ses clients y mettent comprises », et cette place « n'a pas de limite ».
- **Défaut.** Avec le cabinet sans limite, un compte de la société peut joindre autant de fichiers qu'il veut à ses messages et questions du dossier. Ces fichiers ne comptent nulle part où une limite s'applique, même quand la place de la société est pleine. Cela contredit les mots de l'éditeur :
  - « c'est le client qui paye pour le stockage. deja tous les docoments seront du client et le client peux pas mettre trop de document si la limite atteint » ;
  - la règle qu'il a acceptée : place atteinte, les nouveaux dépôts du client lui-même se refusent.
- **Pourquoi c'est du lot.** Avant W30, la place du cabinet attendait son abonnement (« tant que son abonnement ne fixe pas sa place comprise »). Le lot rend cette absence de limite définitive, et touche l. 14 sans régler ce point. Aucune question n'est posée.
- **Sources cherchées.** Rien ne tranche ce point : ni `decisions-de-claude.md` (K8 ne vise que les dépôts du cabinet, pas ceux du client), ni la décision de l'éditeur, ni les notes G1 et G2. La critique du plan (N7) a demandé de garder « celles que ses clients y mettent » dans la place du cabinet, mais pour ne perdre aucune règle, sans peser la limite que veut l'éditeur. Les marques des l. 14 et 25 ne couvrent pas ce cas : « place sans limite » y est de l'éditeur, le rangement chez le cabinet de Claude. `CLAUDE.md` veut qu'une contradiction se soumette à l'éditeur.
- **Correction.** Poser une question QW30-2 à l'éditeur. Option a, recommandée et appliquée en attendant sa réponse (une proposition, pas un fait acquis) : la pièce jointe d'un compte de la société dans un échange du dossier compte dans la place de la société et s'y refuse place pleine, même rangée chez le cabinet. Pour cela :
  - pd14 la retire de « Ne comptent jamais » ;
  - pd13 l'ajoute à « Comptent, seuls » ;
  - pd25 la retire de la place du cabinet ;
  - isolation-cabinets.md porte l'écriture de sa taille, dans la place de la société, depuis son contexte ;
  - le mot de refus reste celui des dépôts de la société.

  Autre voie : dire à l'éditeur que ces pièces jointes restent sans limite et lui laisser trancher.

## 4. Défauts non bloquants

1. **Marque de commission l. 20 trop large (#76).** « (décision de l'éditeur) » couvre aussi des parts de Claude :
   - la définition « chaque session de paiement Stripe payée » (Q2) ;
   - « un paiement au-delà du restant dû… en fait une » (trop-perçu) ;
   - « ni … en attente ».

   Correction : séparer, « (paiement réussi, cabinet compris, frais de Stripe en plus, acompte et solde, plusieurs factures, litige gagné : décision de l'éditeur ; session payée, trop-perçu et passage en attente : décision de Claude, option recommandée) ».
2. **Lisibilité de la marque, integrations-et-paiement-en-ligne.md l. 47 (#99).** La phrase de P4, ajoutée après « (décision de Claude, option recommandée). », reste sans marque. Selon la convention, une règle sans marque est de l'éditeur, donc ce n'est pas faux. Mais elle suit une marque de Claude, alors que ab50 (#42) porte « (décision de l'éditeur) » pour la même décision. Correction : finir la phrase par « (décision de l'éditeur) ».
3. **Prix écrit en dur malgré P7.** Le forfait propre peut fixer une autre commission, 0 € compris. Pour une telle société, trois règles deviennent fausses, qui écrivent « 0,20 € HT » comme le prix de toute société :
   - activites-et-limites.md l. 42 (#59) ;
   - paiements-et-avoirs.md l. 38 (#116) ;
   - abonnements-formules.md l. 20.

   Correction : « sa commission (0,20 € HT, sauf forfait propre ; voir « Commission du paiement en ligne ») ».
4. **Raisons qui s'appuient sur K5 (lot 2) : #29 (ab23), #34 (ab33), #47 (ab63).** Le texte des règles est juste : la ligne d'abonnement est sans prix ni moyen de paiement, sans « Quitter PILIQI ». Mais K5 est dans K1 à K7, réservés au lot 2. Correction : appuyer ces raisons sur C13 (« aucun moyen de paiement pour un cabinet ») et la gratuité, et dire que la part de K5 sur le départ reste au lot 2.
5. **Raison #135 (vitesse l. 97).** Elle donne K8 pour l'expert-comptable déclaré. K8 vise les natures qui ne comptent jamais. L'expert-comptable déclaré vient de la précision du 24/12 (décision-editeur, « suit la même règle : décision de Claude, option recommandée »). La marque des règles est juste ; seule la raison se trompe de code.
6. **Mot de la bulle (commission l. 28).** La règle dit « dit « par paiement en ligne », jamais « par transaction » », mais le texte de la bulle qu'elle donne dit « Chaque paiement réussi par un lien », sans « par paiement en ligne ». Écart venu de Q13 lui-même. Correction : « dit « paiement en ligne » ou « paiement réussi par un lien », jamais « transaction » ».
7. **Phrase du trop retenu dans place-des-documents.md l. 22 (#122).** « hors de cette section, quand l'éditeur doit rendre … » range un texte de la commission dans le fichier de la place, alors qu'il est déjà dans commission l. 24. Correction : ne pas l'ajouter ici. La page « Abonnement » la reçoit par la règle de la commission, et nouveau-piliqi.md l. 42 nomme déjà « la phrase du trop retenu de commission sur la page « Abonnement » ».
8. **Résumés sans la réserve de K8.** af27 (#16) et les conditions générales af53 disent « ce qu'il dépose chez un client compte dans la place de ce client », sans « hors les natures qui ne comptent jamais ». Le renvoi à « Place des documents déposés » suffit au code, mais la phrase marquée « décision de l'éditeur » se lit plus large que pd14. Correction possible : ajouter « hors ce qui ne compte jamais ».
Remarque, hors défauts : commission l. 16 garde une note de plan (le lot où la commission se code), déjà dans la feuille de route et dans nouveau-piliqi.md l. 31. D'autres règles en vigueur disent aussi leur lot : elle peut rester.

## 5. Vérifié juste

- **Calculs.**
  - 0,20 × 1,20 = 0,24 ; 0,20 × 1,085 = 0,217, soit 0,22 au centime supérieur comme au plus près ; 100 paiements à 8,5 % : 22,00 € retenus pour 21,70 € facturés, soit 0,30 € rendus.
  - Plafond (af54) : 77 € sans « Trésorerie », 82 € avec, plafonnés à 79 € ; (15 × 77 + 15 × 79) ÷ 30 = 78,00 ; lignes 77,00 + 2,50 = 79,50, plafond − 1,50.
  - 805,80 € = 79 × 12 × 0,85.
- **Facture du mois.** Le 1er à 7 h, heure de Paris : le mois est fini dans chaque territoire, Saint-Pierre-et-Miquelon et la Guadeloupe compris. BOI-TVA-DECLA-30-20-10-40, § 80 à 110 est bien cité pour la facture récapitulative.
- **Ce qui devenait faux est corrigé.**
  - « PILIQI ne prend rien sur les paiements » (pa38) ;
  - « ni frais de plateforme » et « sans application_fee_amount » (in16, in24) ;
  - « ne sert qu'à » du compte de plateforme (dp39) ;
  - « ne touche jamais l'argent » (in16, fr26, ab58) ;
  - « selon son abonnement » du cabinet (cb100, cb101) ;
  - « aucun choix de son abonnement » (cb99, cb102) ;
  - « page dédiée » et « abonnement à part » (cb35, cb97, ch9, se54, ab38) ;
  - « neuf fonctions » (CLAUDE.md l. 68, de40) ;
  - « tant que son abonnement ne fixe pas sa place comprise » (pd25, vt97) ;
  - « Abonnements et logiciels » pour la facture des commissions (fe45, fe50).
- **Lectures hors portée.** Celles de la commission l. 32 sont toutes reprises dans isolation-et-lectures.md l. 42, 78, 79 et 81 (#105 à #108), ou par leur renvoi au nouveau fichier. L'écriture du cabinet dans la place de son client (ic33) dit sa condition, son chemin, ce qu'elle rend et son journal.
- **Tables.** La clé de `commissions_paiement_en_ligne` vers `paiements_en_ligne` est juste même pour un paiement non enregistré : `paiements_en_ligne` est la table des passages (vitesse l. 86), dont la ligne existe dès le passage ouvert. Un compte Stripe passé d'une société à une autre ne mélange rien : la commission se cherche par (societe_id, …), une référence inconnue s'ignore, et le test existe (commission l. 35).
- **Fichiers non touchés, relus.** echanges-cabinet-client, isolation-espace-de-la-societe, comptes-et-equipe (l. 101 : moyen de paiement au propriétaire, sans objet pour un cabinet), connexion-et-securite, missions-du-cabinet, production-comptable-du-cabinet, equipe-du-cabinet : aucune contradiction trouvée, hors B2.
- **Tableau de bord.** td59 retire au cabinet les entrées de paiement et de limite, et garde « changement de prix annoncé ». tableau-de-bord.md l. 91 (en vigueur) range ces entrées à l'accueil de l'espace du cabinet : cohérent.
- **lois-a-relire-suite.md.** Ses sources sont officielles ou désignées comme telles. W30-8 suit la convention en vigueur de « (source non officielle) » (lois-a-relire.md l. 14), et l'entrée renvoie elle-même à Légifrance.

## 6. Couverture

- **Recherche à moi.** Sur le dépôt au commit 84734c3d, j'ai cherché dans CLAUDE.md, la feuille de route et tous les fichiers de règles : « Paiement par lien », « page dédiée », « abonnement à part », « ne prend rien », « frais de plateforme », `application_fee`, « neuf fonctions », « ne fixe pas sa place », « dans aucune place », « mois offerts », « trois mois », « selon son abonnement », « gratuit », « touche jamais l'argent », « jamais à l'éditeur », « 79 € », « transfert », « dépose chez … client », « compte de plateforme », et « cabinet » près d'« abonnement ». Les seules lignes non touchées qui sortent sont d'un autre sens :
  - trois mois d'un délai ;
  - « devis gratuit » et « acquisition gratuite » (voir B1) ;
  - page « Abonnement » du cabinet dans son espace (ecrans.md l. 100, tableau-de-bord.md l. 91), restée juste ;
  - « Votre comptable » n'est pas dans votre abonnement (af29).
- **couverture-lot1.tsv.** Ses 287 lignes du lot 1 sont toutes dans la proposition. Les lignes « laissées » que j'ai relues (paiements-et-avoirs l. 16 et 36, place-des-documents l. 18, tableau-de-bord l. 91, comptes-et-equipe, échanges) le sont avec raison, hors place-des-documents l. 14, dont le reste ouvert est B2.
- **Rien ne manque**, hors B2.
