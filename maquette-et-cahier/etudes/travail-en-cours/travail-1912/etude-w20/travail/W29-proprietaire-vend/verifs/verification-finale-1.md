# W29 · Vérification finale n° 1 : exactitude et complétude

Objet : `proposition.json` (39 entrées), `proposition.md`, `relecture-1.md`, `relecture-2.md`, `reponses-aux-relectures.md`, `releve-regles.md`.

Base : commit `3ca2e9b3`, HEAD du dépôt, arbre propre. Revérifié juste avant d'écrire ce rapport. Aucun fichier existant n'est modifié ; seuls ce rapport et les scripts et sorties de travail du dossier ci-dessous sont créés.

Scripts, tous lancés en `python3 -I`, dans `/tmp/claude-0/s/776445562285/scratchpad/verif-w29-1/` :

- `verif.py` : application en mémoire et contrôles ;
- `marques.py` : marques ;
- `grep_large.py` et `grep_ctx.py` : recherche, avec 120 caractères de contexte de part et d'autre.

**Verdict : `ok` = vrai.** Aucun défaut bloquant. Six défauts non bloquants, D1 à D6 (partie 5).

## 1. Contrôles mécaniques (script `verif.py`)

| Contrôle | Résultat |
|---|---|
| Entrées, clés | 39 entrées, chacune avec `fichier`, `ligne`, `avant`, `apres`, `raison` ; 20 fichiers ; 36 lignes remplacées, 3 « fin » |
| « avant » mot pour mot à son numéro | 36 sur 36 ; aucun numéro en double, aucun hors du fichier |
| « fin » | les 3 sont ajoutées après la dernière ligne, avec un « avant » vide : `production-comptable-du-cabinet.md` en reçoit 2 (39 → 41 lignes), `lois-a-relire.md` 1 (203 → 204) |
| Lignes ajoutées ou retirées au milieu | aucune : les 18 autres fichiers gardent leur nombre de lignes (`CLAUDE.md` 127, `comptes-et-equipe.md` 108, `cabinets.md` 102, etc.) |
| Indentation et puce | identiques pour 36 sur 36 (espaces de tête et premier mot) ; les 3 « fin » sont des éléments « - » de premier niveau, comme ceux de leur fichier |
| Forme | aucun « apres » sur plusieurs lignes ni égal à son « avant » ; ni espace de fin, ni double espace |
| Taille (`len()` sur le texte UTF-8, après application) | `cabinets.md` 39 483 (marge 517), `lois-a-relire.md` 39 611 (marge 389) ; les 16 autres fichiers de règles touchés font au plus 36 624 (`prix-et-tva.md`) ; aucun fichier de `.claude/rules/` n'atteint 40 000 |
| « moi-même ici » après application | 0 dans `CLAUDE.md` et dans tout `.claude/` : règles, `laravel-boost/`, feuille de route, `skills/`, `settings.json` |
| `proposition.md` contre le JSON | chaque « avant » et chaque « apres » y est cité ; la citation ôte seulement l'indentation |
| Diff mot à mot | `comptes-et-equipe.md` l. 93 : seule la clause du propriétaire change ; `integrations-et-paiement-en-ligne.md` l. 34 : seule change la clause « seulement là où il a coché… » |
| Relevé (`releve-regles.md`) contre le JSON | les 19 lignes A et les 6 lignes B sont toutes dans le JSON ; des 28 lignes C, 7 sont changées (C4, C5, C19, C24, C25, C27, C28) et 21 laissées ; 4 lignes changées sont hors du relevé (`cabinets.md` l. 24, `equipe-du-cabinet.md` l. 67, `production-comptable-du-cabinet.md` l. 29, `missions-du-cabinet.md` l. 47) : 19 + 6 + 7 + 4 = 36 |

Les 21 lignes C laissées ont été relues une à une, en entier. Toutes restent justes avec la convention de `comptes-et-equipe.md` l. 32 (« un compte autorisé à vendre » comprend le propriétaire). Une seule exception : `comptes-et-equipe.md` l. 106 (défaut D2).

## 2. Marques et questions

| Ligne (après) | Marque nouvelle ou déplacée | Question | État |
|---|---|---|---|
| `comptes-et-equipe.md` l. 103 | caisse gardée : option recommandée ; verrou et journal : décision de Claude | QW29-8 | conforme |
| `caisse-et-clotures.md` l. 18 | message : option recommandée | QW29-7 | conforme |
| `caisse-et-clotures.md` l. 40 | marque de la ligne, qui couvre l'ajout | QW29-7 | conforme |
| `isolation-et-lectures.md` l. 67 | passage de la propriété et caisse vide | QW29-7, QW29-8 | conforme |
| `administration-de-l-editeur.md` l. 51 | caisse : option recommandée | QW29-8 | conforme |
| `production-comptable-du-cabinet.md`, fin, « Débours et frais » | décision de Claude ; aide sans refus : option recommandée | QW29-10 | conforme |
| `production-comptable-du-cabinet.md`, fin, « Montants hors taxe » | option recommandée | QW29-9 | conforme |
| `missions-du-cabinet.md` l. 47 | aucune : la l. 46 porte bien « ce que tient son dossier : décision de Claude, option recommandée » (vérifié) | QW29-5 | conforme |
| `comptes-et-equipe.md` l. 34, `cabinets.md` l. 25, `equipe-du-cabinet.md` l. 65 | « Facturer » : option recommandée | aucune QW29-n : « celle d'un lot précédent », c'est-à-dire QW28-4, que la décision du 22/12 a répondue | **D1** |

Les questions QW29-1 à QW29-10 sont toutes dans `proposition.md`. QW29-1, 2, 3, 4 et 6 a) ne changent aucun texte, donc ne portent aucune marque.

Du contenu nouveau entre aussi sous une marque déjà présente, ce que la proposition admet (« une ligne déjà marquée en tête n'en reçoit pas d'autre »). Mais ces lignes manquent au tableau « Marques et questions » (voir D1) :

- `equipe-du-cabinet.md` l. 67 : HT et rétractation, sous « (décision de Claude) » en tête ;
- `production-comptable-du-cabinet.md` l. 28 : mensualités ;
- `production-comptable-du-cabinet.md` l. 29 : désignation.

## 3. Les 27 défauts des deux relectures

| Défaut | État | Preuve dans `proposition.json` ou raison de l'écart |
|---|---|---|
| R1-B1 · règle tirée d'une source non officielle (l. 29) | corrigé | `production-comptable-du-cabinet.md` l. 29 n'a plus ni art. 20 ni art. 153. Elle ne cite que l'art. 18, déjà là, et CGI, ann. II, art. 242 nonies A. W29-1 ne vise que « (mention de l'Ordre) », qui ne change pas |
| R1-B2 · verrou de la société à chaque vente | corrigé | `comptes-et-equipe.md` l. 103 : verrou partagé posé par une fonction de la base, pour les seuls gestes du compte du propriétaire, « d'abord, avant toute autre écriture ». C'est d'accord avec `tables-de-la-base.md` l. 165 à 167 et `cabinets.md` l. 42 |
| R1-B3 · décision de l'éditeur restreinte (l. 93) | corrigé | diff mot à mot : seule la clause du propriétaire change ; l'assouplissement est l'option b de QW29-6 |
| R1-B4 · forfait HT, vente calculée depuis le TTC | corrigé | ligne « Montants hors taxe des honoraires » et QW29-9 ; raison de la l. 28 corrigée. Exemple contrôlé sur `prix-et-tva.md` l. 82 à 84 et 91 : deux lignes de 25,00 € à 20 % font 41,67 € HT au document. Passage HT → TTC fait comme à `guichet-unique-oss.md` l. 39 |
| R1-N1 · transmission d'un cabinet hors du verrou | corrigé | l. 103 : « Dans une entreprise, elle attend… Dans toute société, cabinet compris… » |
| R1-N2 · « Vendeurs » dans un cabinet | corrigé | `tableau-de-bord.md` l. 13 : « hors d'un établissement d'un cabinet » |
| R1-N3 · fermeture d'office au transfert forcé | corrigé autrement | `administration-de-l-editeur.md` l. 51 : le transfert attend une caisse non vide (au singulier). `caisse-et-clotures.md` l. 40 : une caisse vide se ferme par une fonction de la base. `isolation-et-lectures.md` l. 67 l'écrit. Relevé « fermée automatiquement » ; même verrou, même journal. Renvoi mal nommé : D6 |
| R1-N4 · débours d'un cabinet | corrigé | ligne « Débours et frais » : une aide sans refus, avec ou sans lettre, et un renvoi à « Prix et TVA des ventes », « Débours » (`prix-et-tva.md` l. 141) |
| R1-N5 · marques sans question | en partie | les nouvelles marques renvoient à QW29-7 à 10 ; la marque redite de la l. 47 est ôtée. Restent les trois marques « Facturer » : D1 |
| R1-N6 · décision de l'éditeur sur la facturation du cabinet | corrigé | `cabinets.md` l. 24 : « comme le font les experts-comptables », sous « décision de l'éditeur, précisée par Claude ». `equipe-du-cabinet.md` l. 65 : marque bornée |
| R1-N7 · liste des natures incomplète | corrigé | l. 29 : « …, travail en plus, honoraire complémentaire lié à un résultat » |
| R1-N8 · tournures ambiguës | corrigé | `inscription-et-verification.md` l. 71 ; `paiements-et-avoirs.md` l. 31 (« leurs paiements étant à leur nom ») ; convention écrite à `comptes-et-equipe.md` l. 32 plutôt qu'à la l. 33, ce qui se justifie : la l. 32 vaut aussi pour un cabinet |
| R1-N9 · même ligne que W30 | pris en compte | section « Ordre d'application avec W30 » ; les marges de 517 et 389 caractères sont exactes (partie 1) |
| R2-B1 · l. 93 remplacée par une décision de Claude | corrigé | comme R1-B3 ; QW29-6 posée. Le sous-point « membre du cabinet sans caisse » n'est réglé qu'en partie : D3 |
| R2-B2 · mandat de débours contraire à l'art. 22 | corrigé | `equipe-du-cabinet.md` l. 67 n'a plus de mandat de débours. L'art. 22 et la question de l'avance sur les fonds du cabinet vont dans W29-1. Le frais refacturé porte la TVA (BOFiP, § 230) |
| R2-N1 · verrou de la transmission | corrigé | comme R1-B2 ; le transfert forcé prend le même verrou (l. 51) |
| R2-N2 · trace au journal des événements | corrigé | l. 103 et l. 51 : journal des événements de chaque établissement, avec les deux noms, sans nommer aucun autre établissement |
| R2-N3 · caisse vide et refus sans message | en partie | l. 40 (fermeture d'elle-même), l. 18 (message) et QW29-7. Mais `comptes-et-equipe.md` l. 106 est oubliée : D2 |
| R2-N4 · art. 153, une faculté | corrigé par retrait | ôté de la l. 29 ; W29-1 le note « une faculté » |
| R2-N5 · art. 20 et suspension | corrigé par retrait | ôté de la l. 29 ; la suspension est dans W29-1 ; « avant la vérification » relève de QW29-4 |
| R2-N6 · art. 151-2 mal cité (l. 47) | en partie | l'art. 151-2 n'est plus rattaché qu'à la télétransmission. Mais la phrase visée par W29-1 est reformulée : D4 |
| R2-N7 · informations et rétractation d'un consommateur | en partie, écart justifié | rétractation écrite (l. 67 ; service-public.gouv.fr F10485 ; L. 221-18 à L. 221-28). R. 111-2 n'est pas écrit : connu par extrait seulement, et `lois-a-relire.md` l. 14 interdit d'en tirer une règle. Il reste dans W29-1 : écart fondé |
| R2-N8 · conditions du BOFiP pour les débours | corrigé | « sous son mandat », « pièce du tiers au nom du client », reddition « au centime près », compte de passage par renvoi (`4671`, `comptabilite.md` l. 68) ; marque qui sépare la source du choix |
| R2-N9 · QW29-5 b | corrigé | option b remplacée ; une note dit pourquoi la facture à la société n'est pas proposée |
| R2-N10 · sources de la facture en début de période | corrigé | renvoi aux factures répétées, période « du … au … », exigibilité sous l'option pour les débits (`tva-exigible-et-regimes.md` l. 19). Les sources restent mal placées : D5 |
| R2-N11 · décret n° 2025-506 | corrigé | W29-1 : « (ce dernier non lu, à confirmer) » |
| R2-N12 · « sans caisse » dans `CLAUDE.md` | corrigé | l. 107 : « sans caisse personnelle, son registre sécurisé et ses clôtures restant » |

Les six défauts bloquants des relectures (R1-B1 à B4, R2-B1 et B2) sont corrigés.

## 4. Recherche large, sur le texte après application

Chaque occurrence est affichée avec 120 caractères de contexte de part et d'autre (`grep_ctx.py`, sur les lignes laissées) ; une ligne douteuse est relue en entier (ainsi `demonstration.md` l. 25, « une personne seule qui vend elle-même », qui reste juste). Motifs cherchés :

- propriétaire près de vend, vente, factur, encaiss ou caisse ;
- « s'il y vend », « ne vend », « sans vendre », « qui vend », « Votre vente », « Votre facturation », « étape de vente », « décoche », « là où il », « Je vends », « Je facture », « moi-même » ;
- « autorisé(s) à vendre », « à encaisser », « à y facturer » ;
- « caisse(s) personnelle(s) », « Facturer », « coche » près de propriétaire ;
- `proprietaire_`.

Résultats :

- Aucune ligne laissée ne dit que le propriétaire peut ne pas vendre, ni qu'il coche une case pour vendre.
- `proprietaire_` n'apparaît nulle part dans les règles.
- « Facturer », comme nom d'autorisation, n'apparaît que dans des lignes de la proposition.
- « autorisé(s) à vendre ou à encaisser » dans des lignes laissées : `devis.md` l. 70, `comptes-et-equipe.md` l. 99, `paiements-et-avoirs.md` l. 83 et 84, `comptabilite-cloture-banque-et-tresorerie.md` l. 36. Toutes restent justes avec la convention de la l. 32 ; la dernière nourrit D3.
- « caisse(s) personnelle(s) » dans des lignes laissées : seule `comptes-et-equipe.md` l. 106 pose problème (D2).
- Lignes « coche » laissées : elles visent les autres comptes ou d'autres cases (seuil de vente à distance, établissements gérés, graphiques, charges…), jamais la vente du propriétaire.

Points vus et jugés conformes :

- La transmission écrit au journal des événements de chaque établissement. C'est un geste de la société, comme la note du guichet unique (`guichet-unique-oss.md` l. 20).
- Le refus de la l. 18 ne nomme que l'établissement de la caisse du compte lui-même. C'est une lecture permise (`isolation-et-lectures.md` l. 67), et QW29-7 b) offre la variante sans nom.
- W28-1 (source non officielle) vise « Honoraires à facturer » (l. 28) et la lettre de mission (l. 67), deux lignes que ce lot change. Le diff mot à mot montre que les clauses qu'il vise ne changent pas : honoraires exclusifs, honoraire lié à un résultat (art. 24), médiateur (L. 616-1). `lois-a-relire.md` l. 14 est donc tenu, au même sens que la réponse à R1-B1.
- Aucune décision de l'éditeur n'est altérée. Les l. 93 et 106 sont gardées ; « Dans une entreprise » ajouté à la l. 103 ne change rien, puisqu'un cabinet n'a pas de caisse personnelle.

## 5. Défauts trouvés

### D1 · non bloquant · trois marques « Facturer » renvoient à une question close

- **Où** : `comptes-et-equipe.md` l. 34, `cabinets.md` l. 25, `equipe-du-cabinet.md` l. 65 (après) ; `proposition.md`, tableau « Marques et questions ».
- **Constat** : ces trois marques « (… « Facturer » : décision de Claude, option recommandée) » n'ont aucune question QW29-n. Elles renvoient à « celle d'un lot précédent », sans la nommer. Cette question est QW28-4, « Nom de la case du propriétaire et de l'autorisation » (`W28/questions.md` l. 36 à 42) :
  - son option a) proposait « Je facture moi-même ici » et « Facturer » ;
  - son option c) disait : « la case disparaît, et le propriétaire du cabinet facture d'office » ;
  - la décision du 22/12 (« Nouveaux noms : « Je facture moi-même ici », ca il faut enlever… ») est la réponse à cette question.
- **Pourquoi c'est un défaut** : QW28-4 est donc close. Or `organisation-du-travail.md` l. 60 et 65 réserve « option recommandée » à une question restée sans réponse, et une réponse la remplace. Le tableau affirme à tort que chaque marque déplacée applique « l'option a d'une question qui reste à l'éditeur ».
- **Aussi** : le tableau omet les lignes où du contenu nouveau entre sous une marque déjà là : `equipe-du-cabinet.md` l. 67, `production-comptable-du-cabinet.md` l. 28 et 29.
- **Correction** :
  - nommer QW28-4 et dire qu'elle est close ;
  - pour le seul nom « Facturer », au choix :
    - ouvrir QW29-11 (a : garder « Facturer » ; b : les noms des autorisations de vente de toute société), à laquelle renvoient les trois marques ;
    - ou écrire « (« Facturer » : décision de Claude) », sans « option recommandée », puisque l'éditeur n'a rejeté que « Je facture moi-même ici » ;
  - compléter le tableau avec les trois lignes ci-dessus.

### D2 · non bloquant · `comptes-et-equipe.md` l. 106 oubliée : une caisse vide bloque encore la demande de transmission

- **Constat** : la l. 106 n'est pas touchée. Elle refuse la demande de transmission tant que « les caisses personnelles du propriétaire » ne sont pas fermées. La nouvelle `caisse-et-clotures.md` l. 40 ne ferme d'elle-même une caisse vide qu'en trois cas : à l'ouverture d'une caisse ailleurs, à un encaissement ailleurs, et « au passage de la propriété ». Elle ne la ferme pas à la demande.
- **Effet** : « Fermer ma caisse » reste grisé sur une caisse vide. Un propriétaire qui a ouvert sa caisse sans rien y faire ne peut donc pas demander la transmission avant la clôture du jour ou minuit. C'est le cas même que voulaient régler la relecture 2 (N3) et QW29-7, dont l'énoncé dit : « elle bloquerait jusqu'à minuit […] la transmission ».
- **Aussi** : ni le refus de la l. 18 ni l'attente de la l. 103 ne disent l'exception de la caisse vide. Seules la l. 40 et `administration-de-l-editeur.md` l. 51 la disent.
- **Correction** :
  - à la l. 40, ajouter « la demande de transmission de la propriété » à ce que la caisse vide ne retient pas : elle s'y ferme d'elle-même, par la même fonction. La l. 106, décision de l'éditeur, reste ainsi mot pour mot ;
  - le dire dans QW29-7 a) ;
  - à la l. 18, ajouter un renvoi : « (une caisse vide se fermant d'elle-même : voir « Caisse et clôtures ») » ;
  - à `comptes-et-equipe.md` l. 103, le même renvoi après « soient fermées » ; sans lui, la l. 40 suffit au sens, mais le lecteur de la l. 103 ne voit pas l'exception.

### D3 · non bloquant · QW29-6 a) ne dit ni le cas d'un cabinet ni le rapprochement bancaire

- **Constat, le cabinet** : la relecture 2 (B1) demandait de poser comment « un établissement à la fois » vaut pour un membre du cabinet, qui n'a pas de caisse. QW29-6 le constate (« la règle n'a pas de caisse à fermer »), mais son option a), appliquée, ne dit pas ce que fait, dans un cabinet de plusieurs établissements, le propriétaire ou un membre qui n'a aucune caisse à fermer. On ne sait pas s'il n'encaisse jamais dans un second établissement, ou s'il n'a aucune limite.
- **Constat, la banque** : l'option a) ne cite qu'« un virement noté depuis la fiche d'une facture ». Or le rapprochement bancaire ouvre « Encaisser » dans l'établissement de la facture, pour un compte autorisé à y encaisser (`comptabilite-cloture-banque-et-tresorerie.md` l. 36 ; `caisse-et-clotures.md` l. 119). Avec la l. 18 nouvelle, le propriétaire, qui rapproche souvent la banque de toute la société, se voit refuser chaque encaissement d'un autre établissement tant que sa caisse est ouverte ; si elle est vide, elle se ferme d'elle-même (l. 40).
- **Correction** : dans QW29-6, dire ce que vaut a) dans un établissement d'un cabinet, et ajouter le rapprochement bancaire aux cas que a) refuse et que b) permet. L'éditeur tranche alors en connaissant l'effet sur la banque.

### D4 · non bloquant · `missions-du-cabinet.md` l. 47 s'appuie sur des textes que W29-1 dit non lus

- **Constat** :
  - la clause nouvelle du foyer (sa lettre et ses honoraires) cite « (décret n° 2012-432, art. 151) ». Or W29-1 range l'art. 151 parmi les textes « lus seulement dans les recueils de l'Ordre », et `proposition.md` (« Sources ») dit qu'aucune règle n'en est tirée ;
  - la phrase de la télétransmission, que vise W29-1 (« Foyer fiscal d'un dirigeant » (télétransmission)), passe de « ce que demanderait une lettre de mission propre » à « demandant dans la lettre du foyer les clauses que fixe […] l'art. 151-2 ». Or `lois-a-relire.md` l. 14 dit que la règle visée ne change pas d'ici là.
- **Pourquoi non bloquant** :
  - l'art. 151 est déjà cité à `equipe-du-cabinet.md` l. 67, et visé par S232 et W22-2 ;
  - le fond (une lettre qui porte les clauses de l'art. 151-2) change peu ;
  - QW29-5 pose le choix.
- **Correction** :
  - rattacher la clause du foyer à QW29-5, avec un simple renvoi « comme tout dossier » à « Lettre de mission », sans citer l'art. 151 de plus ;
  - garder la phrase d'avant sur la télétransmission, que la relecture 2 jugeait juste : « ce que demanderait une lettre de mission propre (décret n° 2012-432, art. 151-2) ». Sinon, dire dans la raison et dans W29-1 que seule sa forme change ;
  - corriger le paragraphe « Sources ».

### D5 · non bloquant · `production-comptable-du-cabinet.md` l. 28 : sources de la facture en début de période

- **Constat** : la ligne dit « facturée au début de sa période, elle suit la période à échoir d'une facture répétée (voir « Documents de vente », « Factures répétées » : CGI, art. 289, I, 3 ; BOI-TVA-DECLA-30-20-10-40, § 10 et 70) ».
  - Dans `documents-de-vente.md` l. 116, ces mêmes sources appuient la période échue (« se facture dès sa fin »).
  - La relecture 2 (N10) lit au § 70 que la facture d'encaissements successifs vient à l'expiration de chaque période.
  - La période à échoir est réglée à la l. 117, sans source.
- **Effet** : les deux-points attachent à la facture du début de période des sources qui disent la fin de période.
- **Correction** : au choix,
  - garder le seul renvoi à « Factures répétées », sans les deux-points ni les sources ;
  - ou citer pour le début de période la source lue (service-public.gouv.fr, F23208, déjà lue par la relecture 2).

### D6 · non bloquant (détail) · renvoi mal nommé

- **Constat** : `isolation-et-lectures.md` l. 67 et `administration-de-l-editeur.md` l. 51 (après) renvoient à « Caisse sécurisée et clôtures ». Le titre du fichier est « Caisse et clôtures », et c'est le nom que citent toutes les autres règles (`paiements-et-avoirs.md`, `documents-de-vente.md`, `administration-de-l-editeur.md`, `tableau-de-bord.md`, `hebergement-chantiers-location.md`).
- **Correction** : écrire « Caisse et clôtures ».

## 6. Avant d'appliquer

- Relancer `proposition-outils/generer.py` : d'autres lots (W30) changent les mêmes fichiers.
- Remesurer `cabinets.md` et `lois-a-relire.md` en caractères UTF-8 après W29 puis W30.
- Une fois D1 à D6 corrigés, refaire les contrôles de la partie 1. D1, D2, D4, D5 et D6 changent des « après », mais seulement de lignes déjà dans la proposition (D2 : `caisse-et-clotures.md` l. 18 et 40) ; D3, et QW29-11 si D1 l'ouvre, ne touchent que `proposition.md`.
