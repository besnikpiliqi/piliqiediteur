# W30 · lot 1 bis · réponses au tour 1 de vérification

Chaque défaut de `verification-tour1.md` est repris ci-dessous : ce qui a été fait, et où. Un seul point est contesté en partie, avec sa preuve : l'équivalent « G1.33 de l'annexe 7 » proposé au défaut n° 4.

Avant toute correction, chaque fichier changé a été copié dans `avant-correction-tour1/` : `proposition.json`, `proposition.md`, `questions-lot1bis.md`, `questions-lot1-mises-a-jour.md`, `calculs.py`, `calculs.txt`, `recherche-droit.md`, `releve-lignes.md`, `outils/fabriquer_proposition.py`, `outils/controle.py`, `outils/appliquer.py`, `sortie/` et `sortie-avec-lot2/`. `proposition.json` se refait toujours par `outils/fabriquer_proposition.py`, jamais à la main.

## n° 1 · bloquant · BR-CO-17 au flux 1 : corrigé

L'option a est gardée. L'option b n'est pas mise par défaut, parce qu'elle s'écarte de « une facture par mois », décision de l'éditeur.

- **Citation fausse.** La l. 24 de `commission-paiement-en-ligne.md` dit maintenant : « au flux 2, la facture s'émet dans le profil EXTENDED-CTC-FR, que toute plateforme agréée doit savoir traiter, où BR-CO-17 ne s'applique pas (XP Z12-012, annexe A) et où la TVA de chaque taux suit la tolérance d'un centime par ligne (BR-FREXT-S-09 ; EXTCTCFR-BR-S-9 de l'annexe 7) ». « remplace BR-CO-17 » n'est plus écrit nulle part : ni dans les règles, ni dans les raisons des entrées, ni dans `recherche-droit.md`.
- **Tables du flux 1 qui se contredisent.** La l. 24 et W30-3 (`lois-a-relire-suite.md` l. 18) le disent, avec les références exactes : annexe 7 V2.0, BR-CO-17 et EXTCTCFR-BR-S-9 toutes deux cochées au F1 ; XP Z12-012, annexe A, BR-CO-17 cochée au flux 1 base et full, BR-FREXT-S-09 au flux 1 full seulement. `recherche-droit.md` ajoute que l'annexe 7 parle d'une « trajectoire de démarrage (profil BASE) » (G1.31) : au démarrage, selon l'annexe A, seule la règle stricte s'appliquerait.
- **Repli écrit dans la règle.** Fin de la l. 24 : « si le portail public ou SUPER PDP refuse cet écart, la facture d'un tel mois se fait comme le dit la réponse de l'éditeur à QW30-6 bis, jamais par un remboursement de PILIQI ni par un montant de l'arrondi, et son code attend cette réponse ». W30-3 le dit aussi.
- **Question qui ne cache plus le risque.** QW30-6 bis a un paragraphe « Le risque », en mots simples : pour les données envoyées au portail public, ses tableaux publiés se contredisent, l'un coche à la fois la règle stricte et la tolérance, l'autre la règle stricte partout et la tolérance seulement dans le flux 1 complet, pas dans celui du démarrage ; le portail public peut donc refuser ces mois-là. L'option a dit qu'en cas de refus Claude revient vers l'éditeur avant d'écrire le code de ces mois-là. L'option b dit qu'elle « s'écarte de « une facture par mois », que vous avez décidé ».

## n° 2 · conditions de l'option b : corrigé

- QW30-6 bis, option b : à 20 %, seuls les multiples impairs de 0,03 € (0,03, 0,09, 0,15, 0,21 €…) avec un nombre impair de paiements ; à 8,5 %, 0,06 € ou 0,32 € avec un seul paiement ; « un prix pair ne suffit donc pas » ; à 21 %, 0,14, 0,20 et 0,26 € ne passeraient plus.
- Le prix d'un forfait propre, si l'option b est choisie : il se vérifie quand l'éditeur le fixe, au taux de chaque territoire, et se refuse si un total du mois ne pouvait ni tomber juste ni se partager en deux ; 0 € et 0,22 € passent toujours ; il se vérifie de nouveau à chaque changement légal du taux. Ce choix n'entre pas dans les règles : il n'y entrera que si l'éditeur choisit l'option b.
- Preuve, `calculs.py` (sortie `calculs.txt`, « ERREURS : 0 ») : prix de 0,01 € à 0,60 €, de 1 à 3 000 paiements, à 20 %, 8,5 %, 21 %, 9 % et 10 %. Les listes trouvées sont celles du vérificateur (`partage.txt`), mot pour mot :
  - 20 % : 0,03, 0,09, 0,15, 0,21, 0,27, 0,33, 0,39, 0,45, 0,51, 0,57 € (tous les n impairs) ;
  - 8,5 % : 0,06 € (n = 1), 0,19 € (n = 1, 3), 0,32 € (n = 1, 3, 5), 0,45 € et 0,57 € (n = 1) ;
  - 21 % : 0,03, 0,09, 0,14, 0,20, 0,26, 0,32, 0,37, 0,43, 0,49, 0,55, 0,60 € ;
  - 9 % : 0,06, 0,18, 0,30, 0,42, 0,54 € ; 10 % : 0,05, 0,16, 0,27, 0,38, 0,49, 0,60 €.
- Ce calcul vaut pour tout nombre de paiements. Le script vérifie qu'un total a un HT exact si et seulement si le total plus une période en a un (6 centimes à 20 %, 217 à 8,5 %, 121 à 21 %, 109 à 9 %, 11 à 10 %) : B + arrondi(B × taux) augmente exactement de cette période quand B augmente de 5, 200, 100, 100 ou 10 centimes. Dès que n dépasse la période, le partage ne dépend donc que de n modulo la période, et 3 000 paiements couvrent plus de deux périodes à chaque taux.

## n° 3 · le `fr_` sans table ni unicité : corrigé

`commission-paiement-en-ligne.md` l. 29 ajoute `remboursements_commissions`, table de la société (`BelongsToSociete`) :
- une ligne par remboursement d'une commission née chez PILIQI que l'éditeur a fait à la main chez Stripe, écrite une seule fois, avec son entrée de « À traiter », dans le contexte de sa société, par la seule action de la notification `application_fee.refunded` ou du rapprochement de chaque nuit, jamais par un formulaire ;
- uuid ; clé composée (societe_id, commission_id) vers l'unicité (societe_id, id) de `commissions_paiement_en_ligne`, unicité rétablie à la même ligne, « cible de `remboursements_commissions` » ; `fr_` ; montant en centimes et instant de création, lus chez Stripe sur ce `fr_` ; clé composée (societe_id, avoir_id), nulle jusqu'à l'avoir, vers l'unicité (societe_id, id) de `factures_editeur`, où l'avoir de PILIQI se range comme toute pièce de PILIQI (décision de Claude, option recommandée : aucune règle ne nommait la table des avoirs de PILIQI) ;
- contrainte : montant plus grand que zéro ; unicités (societe_id, id), (societe_id, uuid), (societe_id, `fr_`) ; index (societe_id, commission_id), (societe_id, avoir_id) et, partiel, (societe_id, instant) des lignes sans avoir, lu par l'avoir ;
- déclencheurs : rien ne change sauf `avoir_id`, une seule fois, de nul à une valeur ; une ligne qui porterait le total remboursé de sa commission au-delà de sa somme retenue se refuse, la commission verrouillée d'abord.

Suivent :
- l. 31 : « les trois tables », sécurité au niveau des lignes activée et forcée, lecture, ajout et mise à jour sur `remboursements_commissions` (son avoir), jamais la suppression ; `app:verifier-isolation` contrôle leurs clés et la société de chaque ligne ;
- l. 34 : l'avoir ne lit que les lignes sans avoir de la société, sur leur index partiel ;
- l. 37 : tests des contraintes et des déclencheurs (même `fr_` deux fois, total au-delà de la somme retenue, avoir écrit deux fois, changement ou suppression), de l'avoir avant et après « Marquer traitée », du remboursement d'une commission introuvable, de l'isolation, de `app:verifier-isolation` sur les trois tables, et de deux avoirs de la même facture en même temps ;
- `demandes-repetees.md` l. 31, `conservation-et-effacements.md` l. 48 (dix ans) et `tables-de-la-base.md` l. 226 nomment la table ;
- `isolation-et-lectures.md` l. 42 l'ajoute aux données propres à la société (`BelongsToSociete` + `SocieteScope`), à côté de `commissions_mois` ; l. 81 ajoute la lecture de l'éditeur pour l'avoir : geste à deux opérateurs dans le contexte de la seule société visée, les seules lignes sans avoir de cette société, sur leur index partiel, chacune par la référence PILIQI du paiement de sa commission, le numéro de la facture de cette commission, la date et le montant du remboursement, comme son entrée de « À traiter » (`administration-de-l-editeur.md` l. 91), jamais son `fr_`, chaque lecture au journal de l'éditeur.

Le lien entre l'avoir et l'entrée de « À traiter » est écrit à la l. 30 et à `administration-de-l-editeur.md` l. 91 :
- le montant de l'avoir vient de la ligne de chaque `fr_`, lu chez Stripe ;
- l'avoir se choisit parmi les lignes sans avoir dont les commissions sont sur une même facture, jamais parmi les entrées de « À traiter » ;
- « Marquer traitée » ferme l'entrée sans faire ni empêcher l'avoir : une entrée close dont le `fr_` n'a pas d'avoir peut encore en donner un ; une entrée ouverte dont le `fr_` en a déjà un n'en donne pas d'autre ;
- le remboursement d'une commission que le rapprochement ne trouve pas n'a ni ligne ni avoir : l'entrée de son `fee_` vaut pour lui ;
- l'avoir verrouille d'abord la facture qu'il cite, puis ses lignes.

Ainsi la fermeture des entrées reste celle de toutes les autres (« Marquer traitée »), et ni `administration-de-l-editeur.md` l. 31 ni `tables-de-la-base.md` l. 147 ne changent.

## n° 4 · citations de BR-CO-16 et de BR-FR-CO-09 : corrigé, sauf « G1.33 », contesté avec preuve

- BR-CO-16 ne sert plus de raison nulle part. Le montant de l'arrondi est exclu par BR-FR-CO-09 (XP Z12-012, annexe A) et XP Z12-014, cas n° 2 : en cadre S2, le montant payé égale le TTC et le montant à payer est nul ; avec 1,98 € retenus, un TTC de 1,99 € dirait payé un centime jamais payé, et un montant payé de 1,98 € ne serait plus égal au TTC. BR-CO-16 n'est citée que comme règle du profil EN 16931, que ni le profil EXTENDED-CTC-FR ni le flux 1 n'appliquent (W30-3, QW30-6 bis, `recherche-droit.md`, `calculs.py`) ; la l. 24 de la commission ne la cite plus du tout.
- BR-FR-CO-09 est attribuée partout à XP Z12-012, annexe A, et plus à l'annexe 7.
- **« G1.33 de l'annexe 7 » n'est pas cité, parce que cette règle n'existe pas dans l'annexe 7 V2.0** du paquet v3.3 (`sources/zip/x/2- Annexes_v3.3/20261218_Annexe 7 - Règles de gestion - V2.0.xlsx`) :
  - sa feuille « Règles de gestion » a 61 règles G1 : G1.01, G1.02, G1.05, G1.07, G1.09, G1.10, G1.101, G1.102, G1.104, G1.112 à G1.116, G1.12, G1.14, G1.15, G1.16, G1.18, G1.24, G1.31, G1.32, G1.36, G1.38 à G1.45 (sans G1.37 ni G1.46), G1.47, G1.51 à G1.53, G1.55, G1.57, G1.60, G1.63, G1.65 à G1.68, G1.73, G1.76, G1.79, G1.80, G1.83 à G1.89, G1.91 à G1.97 : elle passe de G1.32 à G1.36 ;
  - « G1.33 » n'y paraît que dans la feuille « Version », ligne 27 (« G1.33 pour compléter la partie B2G »), un historique ;
  - aucune cellule de l'annexe 7 V2.0 ne contient « BR-FR-CO-09 » ; hors la feuille « Version », « S2 » n'y figure que dans G1.02, la liste des cadres, et BT-113 avec BT-112 que dans BR-CO-16 (en anglais et en français, feuille « RG Norme EN16931 + EXTCTCFR ») : aucune règle de l'annexe 7 V2.0 ne reprend donc l'égalité du montant payé et du TTC en cadre déjà payé ;
  - c'est l'annexe A de XP Z12-012 qui donne « G1.33 » pour équivalent de BR-FR-CO-09 (feuille « BR-France CTC », ligne 47), sans doute d'après une version plus ancienne de l'annexe 7.
  Citer « G1.33 de l'annexe 7 » renverrait à une règle absente du texte en vigueur. `recherche-droit.md` (§ « Cadre « déjà payée » (S2) ») garde ce constat, et la raison de W30-3 le dit.

## n° 5 · BOFiP § 330 : corrigé

- l. 24 : « cette TVA est le taux légal appliqué au prix hors taxe, R ÷ (1 + taux), avant l'arrondi du HT au centime (BOI-TVA-DECLA-30-20-20-10, § 330), et, mentionnée sur la facture, elle est due (CGI, art. 283, 3) », à côté du § 30 déjà cité, et « à moins d'un centime du HT arrondi × taux ».
- Exemple : 1,98 € ÷ 1,085 = 1,824885 €, × 8,5 % = 0,155115 €, arrondi à 0,16 €. L'écart à « HT arrondi × taux » est au plus un demi-centime × (1 + taux) ; `calculs.py` le vérifie (erreur si un centime ou plus) : au plus 0,54 centime à 8,5 % et 0,60 centime à 20 % sur tous les essais.
- QW30-6 bis cite le § 330 dans ses textes et l'explique en mots simples ; W30-3 et `recherche-droit.md` aussi.

## n° 6 · « tout tombe toujours juste » : corrigé

QW30-6 bis : « En métropole et en Corse (20 %), au taux d'aujourd'hui, tout tombe toujours juste », puis « si le taux passait à 21 %, environ un mois sur six (18 % des totaux) n'aurait plus aucun HT juste ». La l. 24 dit « aux taux d'aujourd'hui, aucun à 20 % … ; un nouveau taux peut en faire naître partout ». `recherche-droit.md` et `proposition.md` disent de même (18 182 totaux sur 100 000 à 21 %, `calculs.txt`).

## n° 7 · marque de `abonnements-formules.md` l. 53 : corrigé

La marque est celle du vérificateur, mot pour mot : « (décision de l'éditeur, précisée par Claude, option recommandée ; commission TTC : décision de l'éditeur ; son exception à « tous les prix s'affichent hors taxes » : décision de Claude, option recommandée). » La raison de l'entrée et la section « Les marques » de `proposition.md` suivent.

## n° 8 · exemple de l'option b : corrigé

QW30-6 bis : « 0,15 € n'a aucun HT exact : 0,12 € HT donne 0,02 € de TVA (0,14 €), 0,13 € HT donne 0,03 € (0,16 €) ». `calculs.py` imprime le même exemple, et ceux de 0,06 € et 0,32 € à 8,5 %, 0,14, 0,20 et 0,26 € à 21 %.

## Contrôles refaits

- `outils/controle.py --depot …/regles-w30 proposition.json` : « AUCUNE ERREUR » ; 94 restes de l'ancienne commission avant la proposition, aucun après.
- Contrôle d'origine du lot 1 : 36 erreurs, toutes de ses deux contrôles propres au lot 1 (19 « questions doit être une liste de QW30-n », 17 « cité, sans sa question dans questions-lot1.md »), dues aux numéros « bis ».
- `outils/appliquer.py` sur une copie (`sortie/`) : 50 entrées, 16 fichiers, chacun avec son nombre de lignes, chacun sous 40 000 caractères ; le plus grand, `commission-paiement-en-ligne.md`, a 39 793 caractères.
- Avec le lot 2 (`sortie-avec-lot2/`, refaite avec sa proposition du moment) : aucune ligne commune, tous les fichiers sous 40 000 (le plus grand, `cabinets.md`, 39 989, que le lot 1 bis ne touche pas).
- `calculs.py` : « ERREURS : 0 ».
- CLAUDE.md et la feuille de route ne changent pas plus qu'avant ce tour.
