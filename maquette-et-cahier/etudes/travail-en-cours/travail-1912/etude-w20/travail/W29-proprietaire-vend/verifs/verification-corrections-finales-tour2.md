# W29 · Vérification des corrections finales, tour 2

Objet : `proposition.json` (39 entrées) et `proposition.md`, dans leur état actuel, après les corrections 1 à 9 décidées à la suite de `verification-finale-1.md` et `verification-finale-2.md`.

## Références et méthode

Trois états sont comparés :
- **T0** : l'état d'avant les corrections, `verifs/avant-corrections-finales-tour1/` ;
- **T1** : l'état vérifié par `verification-corrections-finales-tour1.md`, gardé dans `verifs/avant-corrections-finales-tour2/` (mêmes sha256 que ceux que ce rapport a relevés) ;
- **T2** : l'état actuel. JSON : `ce27e111…`. md : `67bd736a…`.

Décision de l'éditeur : `../W28-abonnement/decision-editeur-23-12-gratuit-et-commission.md`, lu en entier. Ses dernières sections font foi :
- 23/12 : tout est gratuit pour le cabinet, avec ses seuls clients liés ;
- 23/12 : membres et place du cabinet ;
- 24/12 : dépôts du cabinet.

Dépôt : commit `3ca2e9b3`, HEAD, arbre propre, revérifié à la fin. Rien n'est corrigé : ni le JSON, ni le md, ni les générateurs (sha256 identiques avant et après), ni le dépôt.

Scripts, tous lancés en `python3 -I`, dans `/tmp/claude-0/s/776445562285/scratchpad/verif-w29-finale-tour2/`. Chacun a sa sortie `sortie-*.txt` :

| Script | Rôle |
|---|---|
| `meca.py` | applique la proposition en mémoire sur le texte du commit, puis fait les contrôles mécaniques |
| `corr.py` | contrôle chaque correction par une égalité exacte de chaînes, contre T0 |
| `n2n3.py` | identifie ce qui a changé entre T1 et T2 |
| `diff3.py`, `mddiff.py` | font le diff mot à mot du JSON et du md (T0 → T2, T1 → T2) |
| `mdcheck.py` | contrôle le md contre le JSON |
| `marques.py` | relève les marques |
| `decision.py` | compte les mots sensibles pour la décision du 23/12 |
| `gen/` | copies des deux générateurs, aux sorties redirigées |

**Verdict : `ok` = vrai.**
- Aucun défaut bloquant.
- Les corrections 1 à 4 et 6 à 9 sont faites exactement.
- La correction 5 est faite pour le fond, mais son texte n'est pas celui demandé. Après le tour 1, deux changements hors des corrections 1 à 9 ont touché `caisse-et-clotures.md` l. 18 et l. 40 : ce sont les N2 et N3 du tour 1, appliqués. L'en-tête du md a aussi changé (N1).
- Les deux changements de la l. 18 et de la l. 40 sont justes et à garder. Ils sont relevés comme défauts non bloquants (E1 et E2, partie 8), seulement parce qu'ils sortent des corrections 1 à 9. Une imprécision mineure (E3) s'y ajoute.

## 1. Contrôles mécaniques (`meca.py`, `gen/`)

| Contrôle | Résultat |
|---|---|
| Entrées | 39 entrées, chacune avec les seules clés `fichier`, `ligne`, `avant`, `apres` et `raison`. Elles touchent 20 fichiers : 36 lignes remplacées et 3 « fin » |
| « avant » mot pour mot à son numéro | 36 sur 36, lus sur `git show 3ca2e9b3:<fichier>`. Aucun numéro en double, aucun hors du fichier |
| « fin » | 3, chacune avec un « avant » vide et chacune élément « - » de premier niveau. `production-comptable-du-cabinet.md` en reçoit 2 (39 → 41 lignes) et `lois-a-relire.md` 1 (203 → 204) |
| Lignes ajoutées ou retirées au milieu | aucune : les 18 autres fichiers gardent leur nombre de lignes |
| Indentation et puce | identiques pour les 36 lignes remplacées |
| Forme | aucun « apres » sur plusieurs lignes, ni égal à son « avant », ni avec un espace en fin ou un double espace |
| Tailles après application (`len()` sur le texte UTF-8, comme `wc -m` sous une locale UTF-8) | voir le détail sous ce tableau. Aucun fichier de `.claude/rules/` n'atteint 40 000 |
| « moi-même ici » après application | 0 dans les 95 fichiers de `CLAUDE.md` et de `.claude/` |
| `proposition.md` contre le JSON (`mdcheck.py`) | 39 blocs. Chaque titre est juste, et chaque « avant », « apres » et « raison » est cité dans son bloc |
| Générateurs (`gen/`) | lancés sur le dépôt, ils écrivent : « 39 entrées écrites (36 lignes remplacées, 3 ajoutées à la fin) · Contrôles : aucune erreur », puis « 615 lignes écrites ». **Le JSON et le md redonnés sont identiques octet pour octet aux fichiers vérifiés** : les relancer avant l'application ne remet aucun ancien texte |

Tailles après application :
- `lois-a-relire.md` : 39 611 caractères, marge 389 ;
- `cabinets.md` : 39 463, marge 537 ;
- `caisse-et-clotures.md` : 32 115, après les ajouts N3.

Les trois « RESTE » que signale le générateur sont justes. Ils visent un administrateur (`comptes-et-equipe.md` l. 38), la page d'inscription d'un cabinet (`inscription-et-verification.md` l. 71) et les administrateurs (feuille de route, l. 15).

## 2. Les corrections 1 à 9, contre T0 (`corr.py`)

| N° | Constat (égalité exacte) | État |
|---|---|---|
| 1 | L'« apres » de `missions-du-cabinet.md` l. 47 est l'« avant » mot pour mot, avec la seule phrase « Sa lettre de mission et ses honoraires se tiennent hors de PILIQI, sans fiche client ni facture dans un établissement du cabinet. », placée juste après « s'y déposent comme pièces. ». « ce que demanderait une lettre de mission propre (décret n° 2012-432, art. 151-2) » est gardé, et aucun « art. 151 » n'est cité sans « -2 ». QW29-5 est dans « Questions closes ». Dans le md, plus rien ne renvoie au foyer facturé à un particulier : « Sens retenu », tableau des marques, maquette (point 8) et tests du cahier (« aucune fiche client ni facture pour le dossier du foyer ») | faite |
| 2 | L'« apres » de `equipe-du-cabinet.md` l. 67 est celui de T0 moins la seule branche sur la rétractation : plus de « rétract » ni de « L. 221 ». La section d'ordre a sa puce « Rétractation », où W30 relit L. 221-3 (petit professionnel, contrat hors établissement) sur Légifrance avant d'écrire quoi que ce soit | faite |
| 3 | Dans `production-comptable-du-cabinet.md` l. 28, « » : CGI, art. 289, I, 3 ; BOI-TVA-DECLA-30-20-10-40, § 10 et 70), » devient « »), » : il ne reste que le renvoi à « Factures répétées » | faite |
| 4 | `comptes-et-equipe.md` l. 34 et `cabinets.md` l. 25 : seul « , option recommandée » est ôté de la marque « Facturer ». `equipe-du-cabinet.md` l. 65 : la marque devient « (fiche client : décision de Claude, option recommandée ; « Facturer » : décision de Claude) » ; la fiche client garde la marque d'origine de la ligne. Le tableau nomme QW28-4, close le 22/12, et a ses lignes `equipe-du-cabinet.md` l. 67 et `production-comptable-du-cabinet.md` l. 28 et 29. Aucune question nouvelle | faite |
| 5 | `comptes-et-equipe.md` l. 103 : le renvoi exact est ajouté après « soient fermées ». La l. 106 n'est dans aucune entrée. QW29-7 a) dit la demande de transmission et que la règle de l'éditeur reste mot pour mot. La l. 40 a bien « ni la demande de transmission de la propriété, » ajouté. **Mais** la l. 18 n'a pas le texte de renvoi demandé (E1), et la l. 40 porte en plus les verrous du N3 (E2) | faite pour le fond ; texte différent : E1, E2 |
| 6 | QW29-6 a) : « Dans un établissement d'un cabinet, qui n'a pas de caisse, il n'y a rien à fermer : aucun refus… ». a) refuse, tant qu'une caisse non vide est ouverte ailleurs, le virement noté depuis la fiche et l'« Encaisser » du rapprochement bancaire. b) les permet. Seul le md change pour ce point | faite |
| 7 | `isolation-et-lectures.md` l. 67 et `administration-de-l-editeur.md` l. 51 : seul « sécurisée » est ôté du renvoi « Caisse et clôtures » | faite |
| 8 | QW29-4 est dans « Questions closes », avec la raison tirée de W30 (`cabinets.md` l. 31). Aucun « après » n'existait pour elle seule : les comptages de « vérifi », « radi », « suspen », « Ordre » et « QW » ne changent que dans W29-1. La radiation y reste | faite |
| 9 | La section d'ordre a toutes les lignes demandées (détail sous ce tableau), et dit « L'ordre reste : appliquer W29, puis relancer le générateur de W30 » | faite |

Lignes de la section d'ordre (correction 9) :
- **changées par W29** : `cabinets.md` l. 24 ; `equipe-du-cabinet.md` l. 65 et 67 ; `inscription-et-verification.md` l. 71 ; `production-comptable-du-cabinet.md` l. 28 ; `missions-du-cabinet.md` l. 47, selon Q10 ; `integrations-et-paiement-en-ligne.md` l. 34 ; `lois-a-relire.md`, W29-1 ;
- **non changées** : `cabinets.md` l. 26 et 31 ; `equipe-du-cabinet.md` l. 59 à 61, 63 et 69 ; `production-comptable-du-cabinet.md` l. 16 ; `missions-du-cabinet.md` l. 46, selon Q10.

## 3. Rien d'autre de changé : seuls N1, N2 et N3 du tour 1 s'ajoutent

**JSON** (`diff3.py 02`, `n2n3.py`) :
- même nombre d'entrées, dans le même ordre ; `fichier`, `ligne` et `avant` sont identiques partout ;
- « apres » et « raison » changent pour 11 entrées seulement, chacune relevant d'une correction 1, 2, 3, 4, 5 ou 7 ;
- entre T1 et T2, seules les entrées `caisse-et-clotures.md` l. 18 et l. 40 bougent (« apres » et « raison ») ;
- trois égalités exactes le prouvent :
  - l. 18 (T2) = T0 avec le renvoi « (une caisse vide se fermant d'elle-même : voir ci-dessous, « Fermer ma caisse ») » (N2) ;
  - l. 18 (T1) = T0 avec le renvoi exact de la correction 5 ;
  - l. 40 (T2) = T0, plus la correction 5, plus le seul texte du N3 : « qui verrouille la ligne de la caisse avant de la lire (voir « Tables de la base », « Verrous ») et », « ; chaque geste qui écrit dans une caisse personnelle (vente, encaissement, mouvement d'espèces) relit, sous un verrou partagé de sa ligne, qu'elle est encore ouverte » et « ; verrous : décision de Claude » dans la marque.

**md** (`mddiff.py`) :
- de T0 à T2, chaque changement découle d'une correction, ou des N1 à N3 ;
- de T1 à T2, seules 7 lignes changent :
  - l. 5, l'en-tête (N1) ;
  - l. 28, la ligne `caisse-et-clotures.md` l. 40 du tableau des marques, avec « verrous : décision de Claude », sans question ;
  - les quatre lignes des blocs l. 18 et l. 40 ;
  - l. 546, les tests du cahier : les paires du groupe `concurrence` « fermeture d'une caisse vide contre une vente ou un encaissement dans cette même caisse », pour chacun des quatre déclencheurs.

## 4. Fond des ajouts N2 et N3 (règle écrite juste ?)

- **Verrous de la l. 40 (N3), contre `tables-de-la-base.md` l. 164 à 167, lus en entier :**
  - la caisse personnelle n'est dans aucune table « en ajout seul » des règles : elle s'ouvre et se ferme. Verrouiller sa ligne est donc permis (l. 165). Une recherche sans coupure de « ajout seul », `caisses_personnelles` et `sessions_de_caisse` sur les lignes qui parlent de caisse, dans toutes les règles et `CLAUDE.md`, ne met en ajout seul que d'autres choses : le fond de caisse (`caisse-et-clotures.md` l. 26), la date de fin d'exercice (l. 95) et le registre signé (`tables-de-la-base.md` l. 163) ;
  - le geste verrouille la caisse de sa propre portée, ce qui relève de la l. 166 ;
  - la fonction verrouille une caisse d'un autre établissement, ce qui relève de la l. 167 : une fonction de la base faite pour cela, qui contrôle l'état (« sans aucun mouvement ») et le droit (« de ce compte ou… de l'ancien propriétaire »).
  - La raison cite ces deux lignes à juste titre.
- **Ordre des verrous**, partout le même, « société, puis caisse » :
  - une vente du propriétaire prend d'abord le verrou partagé de la société (`comptes-et-equipe.md` l. 103, « avant toute autre écriture »), puis celui de sa caisse ;
  - la transmission prend d'abord le verrou de la société, puis ferme les caisses vides.
- **Verrou de la série** (`documents-de-vente.md` l. 36) : c'est le seul autre verrou d'une vente. Pour le propriétaire, il se prend après celui de la société. Aucune règle lue ne fixe son ordre par rapport à celui de la caisse : seul « la société d'abord » est écrit.
- **Aucun cycle** dans les cas relus (vente du propriétaire contre fermeture automatique, vente d'un vendeur, transmission, transfert forcé). La fonction de fermeture ne prend pas la série de l'établissement de la caisse qu'elle ferme.
- **Contradictions et isolation :**
  - la recherche de « verrou », `FOR UPDATE` et `FOR SHARE` dans toutes les règles ne trouve, pour une caisse ou une vente, aucun autre verrou que celui de la série, ni aucun ordre contraire ;
  - `isolation-et-lectures.md` l. 67 couvre déjà l'écriture de la fonction dans un autre établissement.
- **Marque « verrous : décision de Claude », sans question** : conforme à `organisation-du-travail.md` l. 60 et au md (« ce que Claude tranche sans choix à proposer (verrous, journal…) »), comme à `comptes-et-equipe.md` l. 103.
- **Renvoi N2** : « voir ci-dessous, « Fermer ma caisse » » mène bien à la l. 40, plus bas dans le même fichier, qui commence par « Le bouton « Fermer ma caisse » ». La forme suit l'usage du dépôt (`place-des-documents.md` l. 20 : « (ci-dessus, « Place des documents déposés ») »). Le md ne cite plus nulle part l'ancien texte du renvoi de la l. 18.

## 5. Décision de l'éditeur du 23/12 (et du 24/12)

**Aucune entrée n'écrit de texte nouveau contraire à la décision.** `decision.py` compte, avant et après, « hors de PILIQI », « fiche client », « particulier », « sans SIREN », « Nouveau client », « non lié », « à la main », « tape », « gratuit », « commission », « € », « Stripe », « Paiement par lien », « prix », « abonnement », « place », « Stockage », « foyer » et « rétract ». Seules hausses :
- `missions-du-cabinet.md` l. 47 : « hors de PILIQI » et « fiche client », dans la phrase qui applique la décision (ni fiche ni facture) ;
- `equipe-du-cabinet.md` l. 65 : « fiche client », dans la marque scindée ;
- les fins de `production-comptable-du-cabinet.md` : « € » (exemples d'arrondi) et « place » (« déplacements ») ;
- W29-1 : « particulier », dans une liste à relire.

Textes déjà dans les règles et gardés, classés (b) par la vérification finale 2 : ils ne sont pas des défauts de ce tour. W30 les récrit, et chacun a sa ligne dans la section d'ordre :
- « pour un client particulier le médiateur » (l. 67) ;
- « depuis chaque lettre de mission signée » (l. 28) ;
- « que le client ait ou non une lettre » (« Débours ») ;
- les points « client particulier » de W29-1.

Aucune entrée ne touche `place-des-documents.md`, `abonnements.md`, `abonnements-formules.md` ni un prix.

## 6. Marques « option recommandée » et questions (`marques.py`)

Chaque marque « option recommandée » nouvelle ou déplacée par W29 a sa question QW29-n encore ouverte :

| Ligne | Marque | Question |
|---|---|---|
| `comptes-et-equipe.md` l. 103 | caisse gardée | QW29-8 |
| `caisse-et-clotures.md` l. 18 | message | QW29-7 |
| `caisse-et-clotures.md` l. 40 | marque de la ligne, qui couvre l'ajout | QW29-7 |
| `isolation-et-lectures.md` l. 67 | passage de la propriété et caisse vide | QW29-7 et QW29-8 |
| `administration-de-l-editeur.md` l. 51 | caisse | QW29-8 |
| fin, « Débours et frais » | aide sans refus | QW29-10 |
| fin, « Montants hors taxe » | — | QW29-9 |

- Questions ouvertes : QW29-1, 2, 3, 6, 7, 8, 9 et 10. Questions closes : QW29-4 et QW29-5. Aucune QW29-11.
- **Marques d'un lot précédent**, gardées : `equipe-du-cabinet.md` l. 65 (fiche client) et l. 67, `production-comptable-du-cabinet.md` l. 28 et 29, `cabinets.md` l. 24, et la première marque de `administration-de-l-editeur.md` l. 51. Le critère « QW29-n ouverte » ne s'y applique pas.
- **Marques « Facturer »** : « décision de Claude », sans « option recommandée », puisque QW28-4 est close.
- **Marque ôtée** : celle de `comptes-et-equipe.md` l. 33. Elle passe, pour « Facturer », à la l. 34.
- Aucun « après » ne renvoie à une question.

## 7. Sources (`lois-a-relire.md` l. 14)

Aucune règle de ce tour n'est tirée d'une source non officielle :
- la phrase du foyer applique une décision de l'éditeur ;
- les corrections 2 et 3 retirent du texte ;
- le renvoi de la correction 7 renomme un thème ;
- les ajouts N2 et N3 ne renvoient qu'aux règles (`tables-de-la-base.md`, `place-des-documents.md`).

L'art. 151-2 de la l. 47 est du texte existant, gardé mot pour mot : W29-1 le vise, et la règle visée ne change pas d'ici là. Les citations des autres « après » n'ont pas changé depuis les vérifications finales, qui les ont jugées conformes.

## 8. Défauts trouvés

### E1 · non bloquant · `caisse-et-clotures.md` l. 18 : le renvoi n'est pas le texte imposé par la correction 5

- **Constat.** La correction 5 demandait le renvoi exact « (une caisse vide se fermant d'elle-même : voir « Caisse et clôtures ») ». La l. 18 porte « (une caisse vide se fermant d'elle-même : voir ci-dessous, « Fermer ma caisse ») ». C'est le N2 du tour 1, appliqué après sa vérification, et la raison de l'entrée le dit.
- **Effet.** Le sens est le même et le renvoi est juste, voire plus précis (partie 4). Mais la consigne « faite exactement, rien d'autre » n'est pas tenue à la lettre.
- **Correction** : garder tel quel ; aucune correction n'est requise. L'écart est signalé seulement parce qu'il sort des corrections 1 à 9. L'orchestrateur peut, s'il le veut, revenir au texte exact de la correction 5 : remettre dans `proposition-outils/generer.py` l'« apres » et la raison de T1 (`verifs/avant-corrections-finales-tour2/generer.py`), puis relancer les deux générateurs.

### E2 · non bloquant · `caisse-et-clotures.md` l. 40 : une règle de verrous hors des corrections 1 à 9

- **Constat.** En plus de la correction 5, la l. 40 reçoit le N3 du tour 1 :
  - la fonction verrouille la ligne de la caisse avant de la lire ;
  - chaque geste qui écrit dans une caisse personnelle relit, sous un verrou partagé, qu'elle est ouverte ;
  - la marque reçoit « verrous : décision de Claude ».

  Le md suit : ligne du tableau des marques et paires `concurrence` dans les tests du cahier.
- **Effet.** La règle est juste et ne contredit rien (partie 4). Elle comble le manque relevé par le N3 du tour 1 : le protocole, point 3, demande ces paires du groupe `concurrence`. Mais c'est une règle nouvelle, hors des corrections décidées.
- **Correction** : garder tel quel ; aucune correction n'est requise, puisque la règle ferme une course réelle entre une vente et la fermeture automatique. L'écart est signalé seulement parce qu'il sort des corrections 1 à 9. L'orchestrateur peut, s'il le veut, revenir à la l. 40 de T1 (T0 plus la seule « demande de transmission de la propriété ») et porter la règle au lot L04 ou L12.

### E3 · non bloquant (détail) · `proposition.md` l. 5 : « QW29-4 et QW29-5 (N9) »

- **Constat.** Dans `reponses-aux-relectures.md`, le N9 de la relecture 2 ne traite que QW29-5 (« QW29-5 b »). QW29-4 y est sous le N5 de la relecture 2 (l. 184) et sous le B1 de la relecture 1 (l. 36). La l. 105 (N5 de la relecture 1) rattachait aussi la l. 46 à QW29-5.
- **Effet.** Le renvoi d'un lecteur qui cherche la réponse périmée sur QW29-4 est faux. Aucune règle n'en dépend.
- **Correction** (dans `ecrire_md.py`) : écrire « QW29-4 (relecture 1, B1 ; relecture 2, N5) et QW29-5 (relecture 1, N5 ; relecture 2, N9) ».

### Traitement des défauts du tour 1

- **N1** (`reponses-aux-relectures.md` périmé) : traité par l'en-tête de `proposition.md`, l. 5 (voir E3).
- **N2** (renvoi au propre fichier) : traité à la l. 18 (voir E1).
- **N3** (concurrence de la fermeture automatique) : traité à la l. 40, dans le tableau des marques et dans les tests du cahier (voir E2).

## 9. Avant d'appliquer

- Rien ne bloque l'application de W29.
- E1 et E2 : garder les textes N2 et N3 tels quels ; aucune correction n'est requise. Seule E3, un détail du md, peut se corriger dans `ecrire_md.py`.
- Ordre :
  1. relancer `proposition-outils/generer.py` et `ecrire_md.py` juste avant d'appliquer ;
  2. appliquer W29 ;
  3. relancer le générateur de W30 sur les lignes de la section d'ordre.
- Après W30, remesurer `cabinets.md` (marge 537) et `lois-a-relire.md` (marge 389) : W30 y ajoute du texte.
