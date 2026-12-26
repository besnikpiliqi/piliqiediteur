# W29 · Vérification des corrections finales, tour 1

Objet : `proposition.json` (39 entrées) et `proposition.md`, après les corrections 1 à 9 décidées à la suite de `verification-finale-1.md` et `verification-finale-2.md`.

Références :
- état d'avant : `verifs/avant-corrections-finales-tour1/` (JSON, md et générateurs) ;
- décision de l'éditeur : `../W28-abonnement/decision-editeur-23-12-gratuit-et-commission.md`, lu en entier ; ses dernières sections font foi (23/12 : tout est gratuit, clients liés seulement ; membres et place ; 24/12 : dépôts du cabinet).

Base : dépôt au commit `3ca2e9b3`, HEAD, arbre propre, revérifié après tous les contrôles. Rien n'est corrigé : ni `proposition.json`, ni `proposition.md`, ni les générateurs (sha256 des deux fichiers identiques avant et après), ni le dépôt.

Scripts, tous en `python3 -I`, dans `/tmp/claude-0/s/776445562285/scratchpad/verif-w29-finale-tour1/` :
- `verif.py` : application en mémoire sur le texte du commit et contrôles mécaniques ;
- `corr.py` : chaque correction, contrôlée par une égalité exacte de chaînes ;
- `diffjson.py` : diff mot à mot du JSON contre l'état d'avant ;
- `mdcheck.py` et `mddiff.py` : le md contre le JSON, et le diff du md contre l'état d'avant ;
- `show.py` : lecture des entrées ;
- `gen/` : copies des deux générateurs, aux sorties redirigées.

**Verdict : `ok` = vrai.** Aucun défaut bloquant. Les corrections 1 à 9 sont faites exactement, et rien d'autre ne change. Trois défauts non bloquants (partie 8).

## 1. Contrôles mécaniques (`verif.py`)

| Contrôle | Résultat |
|---|---|
| Entrées | 39, chacune avec les seules clés `fichier`, `ligne`, `avant`, `apres` et `raison` ; 20 fichiers ; 36 lignes remplacées, 3 « fin » |
| « avant » mot pour mot à son numéro | 36 sur 36, lus sur `git show 3ca2e9b3:<fichier>` ; aucun numéro en double, aucun hors du fichier |
| « fin » | 3, chacune avec un « avant » vide : 2 dans `production-comptable-du-cabinet.md` (39 → 41 lignes), 1 dans `lois-a-relire.md` (203 → 204) ; chacune est un élément « - » de premier niveau |
| Lignes ajoutées ou retirées au milieu | aucune : les 18 autres fichiers gardent leur nombre de lignes |
| Indentation et puce | identiques pour 36 sur 36 (espaces de tête et premier mot) |
| Forme | aucun « apres » sur plusieurs lignes ni égal à son « avant » ; ni espace de fin, ni double espace |
| Taille après application (`len()` sur le texte UTF-8) | `cabinets.md` 39 463 (marge 537), `lois-a-relire.md` 39 611 (marge 389), `prix-et-tva.md` 36 624 ; aucun fichier de `.claude/rules/` n'atteint 40 000 |
| « moi-même ici » après application | 0 dans les 95 fichiers de `CLAUDE.md` et de `.claude/` (règles, feuille de route, `laravel-boost/`, `skills/`, réglages) |
| `proposition.md` contre le JSON | 39 blocs, titre juste, chaque « avant », « apres » et « raison » cité dans son bloc |

Les chiffres de `proposition.md` sont justes : « 39 471 à 39 463 » et « 38 108 à 39 611 » (« En bref ») ; marges de 537 et 389 (« Ordre d'application avec W30 »).

## 2. Les corrections 1 à 9, une par une

| N° | Demandé | Constat (preuve) | État |
|---|---|---|---|
| 1 | `missions-du-cabinet.md` l. 47 : la ligne actuelle mot pour mot, plus une seule phrase après « s'y déposent comme pièces. » ; aucune citation de l'art. 151 ; QW29-5 hors des questions ; foyer facturé retiré du md | Égalité exacte : « apres » = « avant » plus « Sa lettre de mission et ses honoraires se tiennent hors de PILIQI, sans fiche client ni facture dans un établissement du cabinet. », à cette place. « ce que demanderait une lettre de mission propre (décret n° 2012-432, art. 151-2) » est gardé ; « 151 » n'y paraît qu'une fois, dans « 151-2 ». Dans le md : « Sens retenu » (« tenus hors de PILIQI, sans fiche client ni facture ») ; tableau des marques (« aucune : QW29-5 close ») ; maquette, point 8, sans la lettre au dirigeant ni « dossier du foyer fiscal compris » ; test du cahier « aucune fiche client ni facture pour le dossier du foyer » ; QW29-5 dans « Questions closes ». Plus aucun « sans SIREN » ni « fiche client de particulier » | fait |
| 2 | `equipe-du-cabinet.md` l. 67 : retirer la branche sur la rétractation ; note L. 221-3 dans « Ordre d'application avec W30 » | Égalité exacte : nouvel « apres » = ancien moins la seule branche « et, pour une lettre signée à distance… (code de la consommation, L. 221-18 à L. 221-28) ». Plus de « rétract » ni de « L. 221 » dans la ligne. La raison ne cite plus F10485. Section d'ordre : puce « Rétractation » avec L. 221-3 (petit professionnel, contrat hors établissement), relu sur Légifrance par W30 avant d'écrire quoi que ce soit. Mis en accord : « Écarts » (R. 111-2, « La rétractation n'est pas écrite ») et « Sources » (F10485, « dont rien n'est écrit ») | fait |
| 3 | `production-comptable-du-cabinet.md` l. 28 : le seul renvoi à « Factures répétées », sans deux-points ni sources | Égalité exacte : « » : CGI, art. 289, I, 3 ; BOI-TVA-DECLA-30-20-10-40, § 10 et 70), » devient « »), ». Plus de « 289 » ni de « BOI » dans la ligne. Le renvoi est juste : `documents-de-vente.md` l. 117 règle la période à échoir, imprimée « du … au … » | fait |
| 4 | Trois marques « Facturer » sans « option recommandée » ; tableau corrigé, plus l. 67, l. 28 et l. 29 ; aucune question nouvelle | `comptes-et-equipe.md` l. 34 et `cabinets.md` l. 25 : seul « , option recommandée » est retiré de la marque. `equipe-du-cabinet.md` l. 65 : la marque commune devient « (fiche client : décision de Claude, option recommandée ; « Facturer » : décision de Claude) » ; la fiche client garde ainsi sa marque d'origine, ce qui est juste. Le tableau nomme QW28-4, close par la décision du 22/12, et a les lignes `equipe-du-cabinet.md` l. 67 et `production-comptable-du-cabinet.md` l. 28 et 29. Ni QW29-11, ni aucune autre question nouvelle | fait |
| 5 | `caisse-et-clotures.md` l. 40 : la demande de transmission ; renvoi court en l. 18 et en `comptes-et-equipe.md` l. 103 ; l. 106 mot pour mot ; QW29-7 a) | l. 40 : seul ajout, « ni la demande de transmission de la propriété, » avant « ni le passage de la propriété ». l. 18 et l. 103 : seul ajout, le renvoi exact « (une caisse vide se fermant d'elle-même : voir « Caisse et clôtures ») », après « ouverte dans un autre » et après « soient fermées ». La l. 106 n'est dans aucune entrée. QW29-7 : son énoncé et son a) disent la demande de transmission (« votre règle… reste mot pour mot ») et les deux renvois. « Sens retenu », maquette et tests du cahier sont mis en accord | fait |
| 6 | QW29-6 : a) dans un établissement d'un cabinet ; rapprochement bancaire en a) et en b) | a) : « Dans un établissement d'un cabinet, qui n'a pas de caisse, il n'y a rien à fermer : aucun refus… ». a) refuse, tant qu'une caisse non vide est ouverte ailleurs, le virement noté depuis la fiche et l'« Encaisser » du rapprochement (`comptabilite-cloture-banque-et-tresorerie.md` l. 36 et `caisse-et-clotures.md` l. 119, relus : ils le disent). b) les permet. Aucun « après » ne change pour ce point | fait |
| 7 | « Caisse sécurisée et clôtures » devient « Caisse et clôtures » (`isolation-et-lectures.md` l. 67, `administration-de-l-editeur.md` l. 51) | Égalité exacte : seul « sécurisée » est ôté du renvoi. « caisse sécurisée et clôtures » en minuscules, dans `inscription-et-verification.md` l. 71 et `cabinets.md` l. 24, est du texte existant (fonction, non renvoi) ; il est laissé à juste titre | fait |
| 8 | QW29-4 hors des questions ; un « après » fait pour elle seule ramené à la ligne actuelle ; le texte sur la radiation reste | QW29-4 est dans « Questions closes », avec la raison tirée de W30 (`cabinets.md` l. 31 : un cabinet non vérifié ne lie aucun client). Aucun « après » n'existait pour elle seule : « dès que son inscription est vérifiée » (l. 29) est du texte existant, et les comptages de « vérifi », « radi », « suspen » et « Ordre » ne changent que dans W29-1. La radiation reste dans W29-1 | fait |
| 9 | « Ordre d'application avec W30 » complété | Toutes les lignes demandées y sont : `cabinets.md` l. 24, 26 et 31 ; `equipe-du-cabinet.md` l. 59 à 61, 63, 65, 67 et 69 ; `inscription-et-verification.md` l. 71 ; `production-comptable-du-cabinet.md` l. 16 et 28 ; `missions-du-cabinet.md` l. 46 et 47, selon Q10 (question qui existe : `W30/decisions-de-claude.md` l. 56) ; `integrations-et-paiement-en-ligne.md` l. 34 ; `lois-a-relire.md`, W29-1. Elles sont rangées en deux puces : changées par W29, puis non changées. « L'ordre reste : appliquer W29, puis relancer le générateur de W30 ». L'affirmation fausse « quatre mêmes lignes », relevée par la vérification finale 2 (point 10), est remplacée par ce que dit le relevé de W30 | fait |

## 3. Rien d'autre de changé (contre `avant-corrections-finales-tour1/`)

- **JSON** (`diffjson.py`, `corr.py`) :
  - même nombre d'entrées, même ordre ; `fichier`, `ligne` et `avant` identiques partout ;
  - « apres » et « raison » ne changent que pour 11 entrées : `comptes-et-equipe.md` l. 34 et 103, `caisse-et-clotures.md` l. 18 et 40, `isolation-et-lectures.md` l. 67, `administration-de-l-editeur.md` l. 51, `cabinets.md` l. 25, `equipe-du-cabinet.md` l. 65 et 67, `production-comptable-du-cabinet.md` l. 28 et `missions-du-cabinet.md` l. 47 ;
  - chacune relève d'une correction (1, 2, 3, 4, 5 ou 7), et chaque « apres » est égal à l'ancien après la seule substitution demandée ;
  - les raisons ne font qu'expliquer la correction.
- **Markdown** (`mddiff.py`) :
  - seuls changent les 11 blocs de ces entrées ;
  - « En bref » change en deux puces : la taille de `cabinets.md` et les « Sources » (BOI non cité pour le début de période, F10485 sans règle) ;
  - le texte et le tableau de « Marques et questions », trois lignes de « Sens retenu », le point 8 de la maquette, la puce de tests du cahier, la section d'ordre, la puce R. 111-2 des « Écarts », QW29-4 à QW29-7 et la nouvelle section « Questions closes » changent aussi ;
  - chaque changement découle d'une correction : rien de plus.

## 4. Décision de l'éditeur du 23/12 et du 24/12

- **Aucune entrée n'écrit de texte nouveau contraire à la décision.** Comptages par entrée, avant et après, sur « hors de PILIQI », « pas sur PILIQI », « non lié », « à la main », « fiche client », « particulier », « sans SIREN », « Nouveau client », « gratuit », « commission », « € », « Stripe », « Paiement par lien » et « dossier ». Seules hausses :
  - `missions-du-cabinet.md` l. 47 : « hors de PILIQI » et « fiche client », dans la phrase qui applique la décision (ni fiche ni facture) ;
  - `equipe-du-cabinet.md` l. 65 : « fiche client », dans la marque scindée ;
  - « € » : exemples d'arrondi de la ligne « Montants hors taxe » ;
  - « particulier » dans W29-1 : liste à relire, classée (b) par la vérification finale 2 (point 7) et laissée à W30.
- **Le B1 de la vérification finale 2 est levé.** Le foyer n'a plus ni lettre avec un particulier, ni fiche client, ni facture dans PILIQI. La branche « rétractation », ajoutée pour le foyer, est retirée.
- **Textes existants gardés, contraires à la décision** (classés (b), et non à faire ici) :
  - « depuis chaque lettre de mission signée » (l. 28) ;
  - « pour un client particulier le médiateur » (l. 67) ;
  - « que le client ait ou non une lettre » (« Débours ») ;
  - la l. 63.

  Chacun a sa ligne dans la section d'ordre ; W30 les récrit.
- **Décision du 24/12 sur la place des documents** : aucune entrée ne touche `place-des-documents.md`, `abonnements.md`, `abonnements-formules.md` ni un prix.

## 5. Marques et questions

- **Marques « option recommandée » nouvelles ou déplacées par W29 : chacune a sa QW29-n encore ouverte.**

  | Ligne | Question |
  |---|---|
  | `comptes-et-equipe.md` l. 103, caisse gardée | QW29-8 |
  | `caisse-et-clotures.md` l. 18, message | QW29-7 |
  | `isolation-et-lectures.md` l. 67 | QW29-7 et QW29-8 |
  | `administration-de-l-editeur.md` l. 51, caisse | QW29-8 |
  | « Débours et frais » (fin), aide sans refus | QW29-10 |
  | « Montants hors taxe » (fin) | QW29-9 |
  | `caisse-et-clotures.md` l. 40, marque de la ligne qui couvre l'ajout | QW29-7 |

  Questions ouvertes : QW29-1, 2, 3, 6, 7, 8, 9 et 10. Questions closes : QW29-4 et QW29-5.
- **Marques d'un lot précédent**, gardées et non créées par W29 : `equipe-du-cabinet.md` l. 65 (fiche client) et l. 67, `production-comptable-du-cabinet.md` l. 28 et 29. Le critère « QW29-n ouverte » ne s'y applique pas. Le tableau les porte comme « celle d'un lot précédent (marque de la ligne) », comme la correction 4 le demandait.
- **Renvois dans les règles** : aucun « après » ne renvoie à une question (ni QW29-4, ni QW29-5, ni QW28-4). C'est conforme à `organisation-du-travail.md` l. 60 : une question close voit son renvoi s'effacer.

## 6. Sources (`lois-a-relire.md` l. 13 et 14)

- Le texte nouveau de ce tour ne tire aucune règle d'une source :
  - la phrase du foyer applique une décision de l'éditeur ;
  - les corrections 2 et 3 retirent du texte ;
  - le renvoi de la correction 7 renomme un thème.
- La règle de la rétractation est retirée. Elle avait été tirée de service-public.gouv.fr, F10485 (site de l'État, donc admis), mais elle est sans objet sous la décision du 23/12.
- Rien n'est tiré de l'art. 151 : la seule mention nouvelle de la première version, dans la l. 47, est retirée.
- L'art. 151-2 de la l. 47 est du texte existant, gardé mot pour mot. W29-1 le vise, et la règle visée ne change pas d'ici là (l. 14).
- Les autres citations des « après » sont inchangées depuis la vérification finale 1, qui les a jugées conformes.

## 7. Générateurs (voie d'application documentée)

- `proposition-outils/generer.py` et `ecrire_md.py` sont plus récents que l'état d'avant : ils ont été corrigés avec le JSON.
- Leurs copies, aux seules sorties redirigées vers `verif-w29-finale-tour1/gen/`, ont été lancées sur le dépôt au commit `3ca2e9b3`. Résultat : « 39 entrées écrites (36 lignes remplacées, 3 ajoutées à la fin) · Contrôles : aucune erreur », puis « 615 lignes écrites ».
- `cmp` : **`proposition.json` et `proposition.md` sont identiques, octet pour octet, à ce que redonnent les générateurs.** La relance avant l'application ne remet donc aucun ancien texte.
- Les trois « RESTE » que signale `generer.py` sont justes :
  - `comptes-et-equipe.md` l. 38 : un administrateur ne vend pas sans autorisation ;
  - `inscription-et-verification.md` l. 71 : « ni étape de vente » ;
  - feuille de route l. 15 : les administrateurs « ne vendent que si… ».

## 8. Défauts trouvés

### N1 · non bloquant · `reponses-aux-relectures.md` est périmé, et `proposition.md` l. 5 y renvoie comme à la réponse en vigueur

- **Constat** : le fichier, daté de 00:14, n'a pas suivi les corrections finales. Il dit encore :
  - que la rétractation est écrite (l. 19, l. 192 à 202, N7) ;
  - que la l. 28 cite les sources des factures répétées (l. 218, N10) ;
  - que la l. 46 est rattachée à QW29-5 (l. 105) ;
  - que QW29-4 porte la règle « avant la vérification » (l. 184).

  Or `proposition.md` l. 5 dit : « la réponse à chacun des 27 défauts est dans `reponses-aux-relectures.md` ».
- **Effet** : un lecteur qui suit ce renvoi lit des réponses que ce tour a remplacées. Aucune règle n'en dépend : les « avant » et « après » sont justes.
- **Correction** (hors des corrections 1 à 9, donc pour une passe suivante) : à la l. 5 de `proposition.md`, par `ecrire_md.py`, ajouter que `verifs/verification-finale-1.md` et `verifs/verification-finale-2.md`, et les corrections qui les suivent, priment sur ce fichier ; ou bien annoter N6, N7, N9 et N10 et les deux QW29 dans `reponses-aux-relectures.md`.

### N2 · non bloquant · `caisse-et-clotures.md` l. 18 renvoie à son propre fichier

- **Constat** : le renvoi « (… : voir « Caisse et clôtures ») » est écrit dans `caisse-et-clotures.md`, dont c'est le titre (l. 10). Le texte est imposé mot pour mot par la correction 5 : la correction est donc bien faite.
- **Usage du dépôt** : pour renvoyer à son propre fichier, il écrit « ci-dessus » ou « ci-dessous » (`place-des-documents.md` l. 20 : « (ci-dessus, « Place des documents déposés ») »).
- **Correction possible**, au choix de l'orchestrateur et sans urgence : « (une caisse vide se fermant d'elle-même : voir ci-dessous, « Fermer ma caisse ») ». La garder telle quelle n'est pas une faute.

### N3 · non bloquant · aucun test de concurrence pour la fermeture d'une caisse vide

- **Constat** : la fonction de la base qui ferme une caisse vide d'un autre établissement a maintenant quatre déclencheurs (`caisse-et-clotures.md` l. 40) :
  - l'ouverture de la caisse ailleurs ;
  - un encaissement ailleurs ;
  - la demande de transmission (nouveau dans ce tour) ;
  - le passage de la propriété.

  Elle « ne ferme qu'une caisse sans aucun mouvement ». Mais ni la règle ni la liste des tests du cahier (`proposition.md`, puce « En plus de ce relevé ») ne posent la paire « fermeture automatique contre vente ou encaissement dans cette même caisse », par exemple sur un autre poste du même compte. Cette paire est pourtant demandée par le groupe `concurrence` (protocole, point 3). La liste ne cite que « caisse avec un mouvement jamais fermée par la fonction », un test de fonction, et les paires « vente du propriétaire contre transmission et transfert forcé ».
- **Effet** : sans verrou de la ligne de la caisse dans la fonction, une vente qui arrive entre la lecture « aucun mouvement » et la fermeture tomberait dans une caisse fermée. Le lot qui code la caisse le découvrirait seulement à ses tests.
- **Correction** (hors de ce tour, qui ne fait que les corrections 1 à 9) : au lot L04 ou L12, ou dans une prochaine passe de W29, ajouter :
  - à la l. 40, que la fonction verrouille la ligne de la caisse avant de la lire, selon `tables-de-la-base.md` l. 164 à 167, puisqu'il s'agit d'une ligne d'une autre portée ;
  - aux tests du cahier, la paire du groupe `concurrence` « fermeture d'une caisse vide contre une vente ou un encaissement dans cette caisse », pour chacun des quatre déclencheurs.

## 9. Avant d'appliquer

- Rien ne bloque l'application de W29 : les corrections 1 à 9 sont faites exactement, et les générateurs redonnent les fichiers vérifiés.
- Ordre : relancer `proposition-outils/generer.py` juste avant d'appliquer, appliquer W29, puis relancer le générateur de W30 avec les lignes de la section d'ordre.
- Ensuite, remesurer `cabinets.md` (marge 537) et `lois-a-relire.md` (marge 389) après W30, qui y ajoute du texte. `lois-a-relire.md` devra sans doute se partager.
