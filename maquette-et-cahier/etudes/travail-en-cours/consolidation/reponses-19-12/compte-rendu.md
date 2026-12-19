# Compte rendu : réponses de l'éditeur du 19/12/2026 et reste de la passe finale

Écrit dans `consolidation/nouveau/` et `consolidation/journal/` en trois étapes :
- étape 1 : S094, S100, S103 avec le point 19, S138, S097, puis le reste de la passe finale (dépôts nouveaux, B-Q2, risques 3, 5 et 6) ;
- étape 2 : S067, le micro-entrepreneur (`micro-note.md`, partie b) ;
- étape 3 : S257 et S258, Stripe Connect (`stripe-connect-note.md`, partie b).

Chaque ancienne ligne a été relue contre l'état des fichiers avant d'être écrite.

Je n'ai touché ni CLAUDE.md, ni `.claude/`, ni `/home/user/piliqiediteur`. Je n'ai rien commité et je n'ai pas lancé `lois.py`.

## 1. Garde-fous et contrôles

**Copies d'avant et d'après** (dans `reponses-19-12/travail/`) :

| Étape | Avant | Après | Éditions |
|---|---|---|---|
| 1 | `avant/` | `apres1/` | `scripts/editions1.py` |
| 2 | `avant2/` | `apres2/` | `scripts/editions2.py` |
| 3 | `avant3/` | `apres3/` | `scripts/editions3.py` |

**Le script `scripts/appliquer.py`** :
- il part toujours de la copie d'avant, et refuse d'écrire si un fichier a changé depuis cette copie ;
- il exige la mention (le numéro S et « 19/12/2026 ») sur chaque ligne changée ;
- il refuse qu'un fichier atteigne 40 000 caractères ;
- il ne change jamais le nombre de lignes, hors les ajouts en fin de fichier.

À l'étape 3, il accepte en plus une ligne nouvelle que plusieurs anciennes lignes « réécrite » réclament, comme `api-et-webhooks.md` : chacune reçoit alors le numéro S.

**Aucun numéro de ligne n'a été décalé.** Les lignes nouvelles de la note sont toutes fondues dans une ligne voisine. Trois blocs seulement sont ajoutés, tous à la fin de leur fichier, et chacun est inscrit au journal (« nouvelles_sans_ancienne ») :
- `comptabilite.md`, le bloc du régime micro, 23 lignes ;
- `integrations-et-paiement-en-ligne.md`, une lecture permise ;
- `administration-de-l-editeur.md`, une lecture permise.

Les entrées de `lois-a-relire.md` s'y insèrent, sans journal, comme ce fichier le prévoit.

**`verifier.py`** (sortie dans `travail/verif-etape3.txt`) : 0 erreur et 98 alertes.
- Il y avait 60 alertes avant l'étape 1, 64 après l'étape 1 et 77 après l'étape 2.
- Toutes les alertes nouvelles sont du type « Sxxx ne vise pas ce fichier dans la synthèse » :
  - S192 et S198 dans `developpement.md` ;
  - S067 dans les lignes hors de `comptabilite.md` ;
  - S257 dans les vingt et une lignes hors de `integrations-et-paiement-en-ligne.md`.
- Ces alertes sont attendues : la synthèse ne vise qu'un fichier par élément.
- Il ne reste aucune alerte d'ancre. Deux ancres de `lois-a-relire.md` cassées par l'étape 2 ont été corrigées.

**Contrôles faits à la main :**
- Chaque renvoi de thème nouveau a été cherché, et chacun trouve sa cible : « Compte Stripe de la plateforme », « Le compte Stripe », « Après le paiement », « Une notification se reçoit à la seule adresse », « Lectures permises hors portée », « Violation de données », « identifiant d'un compte Stripe encore connecté ».
- J'ai cherché les tournures périmées : « clé restreinte », « secret des notifications », « adresse propre », « les secrets ».
  - Il ne reste qu'une ligne périmée, `caisse-et-clotures.md`, « les secrets d'un compte Stripe coupé » (voir la section 7).
  - La « clé restreinte » de `administration-de-l-editeur.md` est voulue : c'est une clé de la plateforme.

**Autres constats :**
- `caisse-et-clotures.md` est inchangé, à 39 824 caractères.
- `nouveau/CLAUDE.md` et `journal/CLAUDE.md.json` ont changé à 17:42. C'est ta copie, pas mon travail. Les deux alertes S257 de CLAUDE.md viennent de là.

## 2. Étape 1 : ce qui est écrit

**S094 (réinscription d'une société effacée avec le même SIREN).** La mention devient « décision de l'éditeur du 19/12/2026, S094 » aux endroits suivants :
- `abonnements.md`, « Réactivation : une société résiliée et non effacée » ;
- `inscription-et-verification.md`, « Vérification de la société : un SIREN n'appartient » ;
- `inscription-et-verification.md`, « Une société effacée ou révoquée garde sa ligne » ;
- `isolation-et-lectures.md`, « l'existence d'un code d'établissement d'une autre société » ;
- `societe-et-etablissements.md`, « Une société et un établissement ne se suppriment jamais ».

**S100 (résiliation avant la fin de l'année payée).** La mention devient une décision de l'éditeur aux endroits suivants :
- `abonnements.md`, « La société résilie à tout moment, en ligne » ;
- `abonnements-formules.md`, « Paiement chaque mois ou à l'année », dans la mention « résiliation plus tôt ».

**S103 et le point 19 (« tout s'arrête »).**
- `abonnements.md`, « suspension par l'éditeur, de la société ou d'un seul établissement ».
  - Avant : un jour de suspension pour faute se comptait.
  - Après : aucun jour de suspension par l'éditeur ne compte, quel que soit le motif, pour la société ou pour le seul établissement suspendu ; les autres établissements restent comptés. C'est une décision de l'éditeur.
  - Le motif ne sert plus qu'à l'année : une suspension sans faute se rembourse, ce qui était déjà la décision de l'éditeur du 17/12/2026 ; une suspension pour faute ou pour impayé ne se rembourse pas. Ce dernier point est une question (section 8).
- `abonnements.md`, « pour un établissement en plus, un jour compte » et « pour la formule, les comptes et les factures en plus » : « quel que soit le motif ».
- `abonnements-formules.md`, « Établissements du forfait » : un établissement suspendu par l'éditeur n'est, ce jour-là, ni compris ni en plus.
- `abonnements-formules.md`, « À l'année, rien n'est remboursé » : « suspendue pour impayé ou pour faute ».
- `administration-de-l-editeur.md`, « Seul l'éditeur la lève » : même règle, avec un renvoi à `abonnements.md`.

**S138 (comptes du forfait).**
- `abonnements-formules.md`, « Les quatre formules » : « comptes compris en plus de celui du propriétaire ».
- `abonnements-formules.md`, « Comptes du forfait » :
  - le propriétaire ne compte jamais ;
  - tout autre compte compte un jour où il est actif ;
  - c'est une décision de l'éditeur.
- `abonnements-formules.md`, « Un compte suspendu tout le jour » :
  - un compte d'un établissement fermé ou cédé ne compte pas : décision de l'éditeur ;
  - un compte suspendu, un compte de plusieurs établissements, un membre du cabinet et l'alerte : décision de Claude, avec question.

**S097 (factures du forfait).**
- `abonnements-formules.md`, « Options, au même prix dans chaque formule ».
  - Devient décision de l'éditeur : 20 factures comprises, les factures ajoutées au forfait à 0,20 € HT, et 0,30 € HT au-delà des factures du forfait.
  - Reste décision de Claude, avec question : « 30 à 490 est le nombre total, les 20 comprises », car l'éditeur a répondu « Je comprends pas ta question ».
- La ligne qui suit est inchangée : elle reste une décision de Claude, avec question.
- `abonnements-formules.md`, « Paiement chaque mois ou à l'année » : la piste de l'éditeur « peut-être… à l'année » est écrite en une ligne de question ouverte. La règle du 17/12/2026 continue de valoir (voir la section 5).

**Reste de la passe finale.**
- Dépôts nouveaux, dans `developpement.md` :
  - « demandes de documents et questions du dossier ouvertes » : `lien_id` et l'unicité (societe_id, lien_id, id) ;
  - « dépôts nouveaux, sur (societe_id, lien_id, created_at) » : ce que compte chaque compte du cabinet, et la clé (cabinet_id, lien_id, demande_id) (S192, S198, question).
- B-Q2, dans `developpement.md` :
  - « Chaque table de totaux est une table d'établissement » : ajout de l'exception `lignes_a_lettrer` ;
  - « `lignes_a_lettrer` (table de la société » : table de la société, ou du cabinet pour un dossier, `BelongsToSociete`, contrôlée par `app:verifier-isolation`.
  - Comme B-Q2 n'est pas un élément S, son journal porte S191.
- Risque 3, dans `prix-et-tva.md`, « Motifs d'office des départements d'outre-mer » : dans un établissement en franchise en base, la franchise prime, et ses ventes ne portent que la mention de la franchise.
- Risque 5, dans `comptabilite.md`, « déclaration de TVA notée ou copiée » : en « Tenue hors de PILIQI », l'écriture au brouillard au-delà de 1 € ne naît pas. L'écart s'affiche seulement sur la déclaration notée, et la liquidation jusqu'à 1 € se génère.
- Risque 6 :
  - `cabinets.md`, « Un lien est actif » : un cabinet actif n'est ni suspendu, ni résilié, ni révoqué, ni clos, ni effacé ; qu'aucun de ses établissements ne soit ouvert ne le rend jamais inactif ;
  - `charges-et-tva.md`, « Le propriétaire ne valide que » : la même liste.

## 3. Étape 2 : S067, le micro-entrepreneur

**Dans `comptabilite.md`.**
- La ligne « Régime micro et régime réel d'une entreprise individuelle » porte la décision de l'éditeur : le micro garde le livre des recettes et le registre des achats jusqu'à son plafond ou jusqu'à ce qu'il change de régime. Elle renvoie au détail.
- Le détail est ajouté à la fin du fichier, en 23 lignes, de « Régime micro, exercice » à « Retour au micro », en décisions de Claude avec question :
  - cumuls et plafonds ;
  - alertes ;
  - date d'effet ;
  - ce qui se tient dès cette date ;
  - déclaration contrôlée ;
  - retour au micro.
- Trois exceptions sont posées : « hors l'entreprise individuelle au régime micro », dans la phrase d'ouverture et dans les écritures générées.

**Dans les autres fichiers, chaque changement est fondu dans une ligne existante :**
- `comptabilite-cloture-banque-et-tresorerie.md` : pas d'annexe pour une entreprise individuelle au réel simplifié ; le bilan d'ouverture après le micro ; les points 2.3 et 2.4 de la note fondus en une ligne ;
- `societe-et-etablissements.md` : « le régime simplifié d'imposition à la TVA n'existe plus », comme tu l'as demandé ; une ligne « Régime d'imposition des bénéfices » ;
- `tva-exigible-et-regimes.md` : « régime d'imposition des bénéfices d'une entreprise individuelle », et « régime simplifié d'imposition à la TVA », pour lever l'ambiguïté ;
- `emails-audit-fichiers.md`, `abonnements-formules.md`, `isolation-espace-de-la-societe.md` : les points 5.1, 5.2, 6.1, 6.2, 7.1 et 7.2 de la note ;
- `developpement.md`, « Seuils datés » : les plafonds du régime micro ;
- `lois-a-relire.md` : trois entrées S067, avec ancres, sous L10, sous la ligne S161 et dans la section « Comptabilité de la société ».

`comptabilite.md` mesure 37 955 caractères.

## 4. Étape 3 : S257 et S258, Stripe Connect

**`integrations-et-paiement-en-ligne.md`** passe de 21 677 à 33 712 caractères. Chaque point de la note, de b.1.1 à b.1.27, est écrit :

| Ligne du fichier (ancre) | Points de la note |
|---|---|
| Introduction | vocabulaire « connecter » (b.1.22) |
| « Prestataire accepté » | Stripe Connect (b.1.1) |
| « Aucune page de PILIQI ne charge » | S257-Q2 (b.1.2) |
| « PILIQI n'envoie au prestataire » | b.1.3 |
| « Le prestataire, choisi par la société » | clause des conditions générales, S257-Q6 (b.1.4) |
| « Le compte Stripe » | b.1.5, plus le refus de b.1.9 et la reconnexion qui reprend sa ligne |
| « Connexion » | b.1.6, plus le retour de Stripe de b.1.7 et la table `connexions_stripe_en_cours` |
| « À la connexion, PILIQI lit » | S258 (b.1.10) |
| « PILIQI ne garde d'un compte connecté » | b.1.11, plus le mode réel de b.1.8 |
| « États, chacun lu chez Stripe » | b.1.12, plus le début de b.1.14 |
| « Couper le compte » | S257-Q3 (b.1.13) |
| Doublons de notifications | b.1.15 |
| Journal d'audit | b.1.16, plus les tests de b.1.23 |
| La carte seule | b.1.19 |
| « Une notification se reçoit à la seule adresse » | b.1.20, plus la liste des événements de b.1.17 |
| « Contre-passer » | b.1.18, plus la fin de b.1.14 |
| Remboursement signalé | `refund.failed` (fin de b.1.17) |
| Pendant la suspension | b.1.21 |
| Lecture permise « La réception des notifications » | b.1.24 |
| Lecture permise « Les tâches planifiées » | b.1.26 |
| Lecture permise de la violation | b.1.27 |
| Fin du fichier | lecture « La connexion d'un compte Stripe, au retour de Stripe » (b.1.25) |

**Dans les autres fichiers :**
- `developpement.md`, b.2 et b.16.4 :
  - les contre-passations : une seule par paiement en ligne, par une unicité partielle (etablissement_id, paiement_id) ;
  - `comptes_paiement_en_ligne` : l'identifiant Stripe unique dans tout le logiciel parmi les comptes encore connectés, unicité voulue, et les deux unicités partielles. Cela remplace la Q1 de B ;
  - les index : ceux des comptes de l'« À faire », et ceux des comptes et connexions en cours qu'une tâche traite à leur échéance ;
  - la violation : un renvoi à `administration-de-l-editeur.md`.
- `isolation-et-lectures.md`, b.3, avec un écart expliqué en section 5 (et, dans « Paiement en ligne (page publique d'un lien », la lecture « connexion d'un compte au retour de Stripe » ajoutée à la liste) :
  - `identifiant d'un compte Stripe encore connecté à PILIQI` entre dans la liste des unicités voulues ;
  - le refus neutre devient le second exemple de « Le contrôle d'une de ces unicités ».
- `ecrans.md`, b.4.1, « Aucun formulaire ne part vers un autre site » : la connexion se fait par une simple navigation, et la mention devient S257-Q1. La politique de contenu ne change pas (Q2 a).
- `connexion-et-securite.md`, b.5 :
  - double authentification ;
  - alerte « connecté, coupé ou débranché » ;
  - `SameSite=Lax`, ajouté à la ligne « Durée d'une session ».
- `comptes-et-equipe.md` (b.6), `demandes-repetees.md` (b.7 et b.16.5), `tableau-de-bord.md` (b.11) et `api-et-webhooks.md` (b.13) : écrits.
- `donnees-personnelles.md`, b.9 : Stripe reste destinataire, l'avenant de protection des données est à relire, et l'avis de violation est réécrit.
- `emails-audit-fichiers.md`, b.10 : l'échange du code est gardé réduit, dans la ligne des notifications.
- `outillage.md`, b.12 : Stripe Connect est accepté (décision de l'éditeur), PILIQI n'est que client OAuth de Stripe (décision de Claude, S257-Q1, avec question, marquée dans la parenthèse pour ne pas passer sous la décision de l'éditeur du 15/12/2026), et la version d'API est fixée.
- `administration-de-l-editeur.md`, b.14 :
  - « Compte Stripe de la plateforme » est fondu dans « Sa politique de contenu est celle de « Écrans » », la sous-ligne de « Sécurité de l'espace » ;
  - la lecture permise est ajoutée à la fin du fichier.
- `paiements-et-avoirs.md`, b.16.1 et b.16.2 : la contestation et le motif d'une contre-passation à la main pour un compte débranché.
- `lois-a-relire.md`, sous L82 :
  - c'est l'entrée **S257**, les conditions de Stripe Connect : la clause « France » 9.1 et l'article Infrastructure 3.3, 3.4 et 4.2 ;
  - l'entrée dit que ces conditions sont un contrat, non une loi, dont la seule source est Stripe ;
  - elle dit aussi que l'éditeur obtient la réponse écrite de Stripe avant de les accepter (S257-Q2).

## 5. Écarts au plan et aux notes

1. **S097, le compte à l'année.** Le plan voulait l'écrire comme une règle. Il est écrit en une ligne de question ouverte, parce qu'il remplacerait le texte de l'éditeur du 17/12/2026, ce qu'interdit `organisation-du-travail.md` (« Une recommandation ne remplace jamais »). Les alertes et les lignes « factures » d'`abonnements.md` ne changent pas.
2. **S097, la ligne des options.** Elle est partagée entre la part confirmée par l'éditeur et la borne de 30 à 490, qui reste une décision de Claude. La ligne suivante est gardée telle quelle.
3. **B-Q2** est journalisé sous S191.
4. **Le micro** :
   - son bloc est ajouté à la fin de `comptabilite.md` ;
   - les points 2.3 et 2.4, et 3.2, de la note sont fondus en une ligne ;
   - 7.1 et 7.2 sont fondus dans les lignes existantes.
5. **Stripe : aucune insertion.**
   - Toutes les listes imbriquées de la note sont mises sur une ligne : états, événements, ordre de réception, tests, section de l'éditeur.
   - Les lignes nouvelles sont fondues comme le dit le tableau de la section 4.
6. **b.1.10.** J'ai gardé « sans aucune recherche dans les autres sociétés », limité à la comparaison du nom, alors que la note le retirait.
7. **b.3.**
   - Le refus de connecter un compte déjà connecté ailleurs est écrit comme second exemple de « Le contrôle d'une de ces unicités », et non comme cinquième exception. « quatre exceptions » est gardé.
   - Raison : ce message unique, le même pour tout refus de Stripe, ne révèle rien de plus que l'exemple de la transmission de la propriété.
   - Si tu veux la cinquième exception, le texte est dans la note, en b.3.2. Il demande une ligne insérée.
   - La mention de la note « décision de l'éditeur à venir, Q4 » est remplacée par la mention de Claude avec question.
8. **Attribution S257.**
   - Est écrit « décision de l'éditeur du 19/12/2026 » :
     - ce que l'éditeur a dit : chaque société a son compte chez Stripe et le connecte à PILIQI pour faire les paiements ;
     - ce que dit l'option b qu'il a choisie : Connect, compte Standard, paiements directs, compte de plateforme de l'éditeur.
   - Tout le reste est écrit en décision de Claude, avec question, et la mention nomme S257-Q1 à S257-Q6 là où une question porte la ligne : OAuth, `Stripe-Account`, aucun frais ni transfert, états, `state`, débranchements, tests.
9. **`developpement.md`.** Il était à 39 456 caractères, et la note entière l'aurait porté à 40 558. Pour rester sous 40 000 sans retirer une règle :
   - « une notification se reçoit, se vérifie et se range » est laissée telle quelle : la seule adresse et la recherche du compte sur l'unicité sont dans `integrations-et-paiement-en-ligne.md`, « Une notification se reçoit à la seule adresse » ;
   - la table `connexions_stripe_en_cours` n'est que nommée dans la ligne des index ; sa règle (`BelongsToSociete`, compte visé par (societe_id, etablissement_id), sans unicité sur le secret, `app:verifier-isolation`, effacée au bout d'un jour) est écrite dans la ligne « Connexion » d'intégrations, et non dans développement ;
   - la violation renvoie à « Compte Stripe de la plateforme » ;
   - les index sont résumés ;
   - ma mention de l'étape 1 sur la ligne `lignes_a_lettrer` est raccourcie de 58 caractères, sans rien retirer.
   - **`developpement.md` est à 39 961 caractères : plus rien n'y entre sans le partager en deux, avec le tableau de CLAUDE.md, ce qui te revient.**
10. **Hors des règles.** La phrase de la note sur la bibliothèque PHP de Stripe n'est pas écrite : la règle des paquets la couvre déjà.
11. **`lois-a-relire.md`, entrée S257.** Elle s'écarte de la règle commune de ce fichier : sa source est stripe.com, et non un site officiel, et l'éditeur la relit avant la mise en production, et non au début d'un lot. Je l'ai écrite parce que la note et ta consigne la mettent là ; l'entrée le dit elle-même (« un contrat et non une loi, dont la seule source est Stripe »).

## 6. Décisions plus récentes de l'éditeur qui l'emportent

- **S138 contre la décision de l'éditeur du 16/12/2026.**
  - Le texte du 16/12 comptait le propriétaire et les comptes « actifs ou suspendus ».
  - La réponse du 19/12 l'emporte : le propriétaire ne compte pas, et seul ce qui est actif compte.
  - Je n'ai pas pu établir si « actif ou suspendu » venait de l'éditeur ou de QM160.
- **S103.** La réponse ne contredit aucune décision écrite de l'éditeur. Le remboursement à l'année d'une suspension sans faute, décidé par l'éditeur le 17/12, reste.
- **S067.** Pas de contradiction : la comptabilité reste dans la seule Complète, comme le veut la décision du 18/12 (S067-4 a).
- **S257.**
  - Le choix de l'éditeur remplace l'option a de Claude (clé restreinte, « PILIQI n'est pas une plateforme Connect »).
  - Il reste compatible avec la décision de l'éditeur du 15/12 : un compte à la société, sous son contrat, et PILIQI ne touche jamais l'argent.
  - Le refus d'« OAuth 2.0 » du 15/12 vise un OAuth que PILIQI offrirait. PILIQI n'est ici que client de celui de Stripe. `outillage.md` et `api-et-webhooks.md` le disent. Un mot de l'éditeur sur S257-Q1 le confirmera.

## 7. Ce qui reste à faire par toi

**`caisse-et-clotures.md` : non touché, comme tu l'as demandé.**

C'est **bloquant pour le code du lot du paiement en ligne, pas pour cette écriture**, pour deux raisons :
- sa ligne « les notifications de Stripe qui n'ont fait ni changé aucun paiement » dit encore « les secrets d'un compte Stripe coupé » ;
- la liste fermée des effacements ne permet pas d'effacer `connexions_stripe_en_cours`, que les intégrations effacent au bout d'un jour.

Les deux textes sont prêts à coller :
- **b.8** (+45 caractères ; seule, elle porte le fichier à 39 869) :
  > `      - les notifications de Stripe qui n'ont fait ni changé aucun paiement, un an après leur réception, et les connexions en cours à Stripe, un jour après leur expiration ou leur usage (voir « Intégrations et paiement en ligne ») (décision de Claude du 13/12/2026) (décision de Claude, option recommandée, 19/12/2026, S251, S257, question posée à l'éditeur) ;`
- **b.16.3** (+159 caractères ; avec b.8, le fichier passe à 40 028, il faut donc le partager) :
  > `    - Un paiement en ligne et sa contre-passation, enregistrés sans vendeur, par PILIQI ou, pour un compte débranché chez Stripe, à la main, n'entrent dans aucune caisse personnelle : seulement dans la clôture du jour de l'établissement, dans le mode « Paiement en ligne » (voir « Paiements et avoirs, demandes répétées », « Paiement en ligne » ; décision de Claude ; compte débranché : décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur).`

Quand ce fichier se partagera, la ligne « Le mois de fin d'exercice, réglage de la société (décembre par défaut) » devra aussi recevoir le renvoi micro de la note, en 9 : « au régime micro et à la déclaration contrôlée, décembre, sans choix (voir « Comptabilité de la société », « Régime micro et régime réel d'une entreprise individuelle ») ».

**CLAUDE.md, point 2, puce « Règles `unique`/`exists` »** : ajouter « identifiant d'un compte Stripe encore connecté à PILIQI » à la liste entre parenthèses (S257-Q4).

**`developpement.md`** est à 39 961 caractères. Il faut le partager avant toute autre règle.

**Maquette** : je n'ai rien lu ni changé. À redessiner :
- Stripe : voir `stripe-connect-note.md`, partie e. Il faut :
  - retirer « Changer le secret des notifications » ;
  - renommer « Brancher » en « Connecter votre compte Stripe » ;
  - retirer le SIREN lu chez Stripe ;
  - faire de la fenêtre qui bloque, sur un titulaire refusé, la page de confirmation ;
  - corriger les états ;
  - dessiner les écrans nouveaux ;
  - retirer l'identifiant `acct_…` des écrans N23.1, écart déjà présent.
- Micro : le réglage « Régime d'imposition des bénéfices », les alertes du plafond, le message de la sortie du micro (« Votre entreprise n'est plus au régime micro… ») et le bilan d'ouverture après le micro.

**Points de Stripe non confirmés**, à relire au lot sur docs.stripe.com (note, N1 à N10). N1 et N4 portent les règles « reste connecté quinze mois » et « relit les événements manqués ».

**Lecture de l'éditeur hors d'une ouverture.** La lecture « liste des sociétés qui ont un compte Stripe connecté (uuid, SIREN) » sert la procédure d'une violation de la plateforme. Elle remplace l'ancienne lecture des comptes de la société touchée. Je la tiens pour une lecture de procédure, comme l'ancienne, et non pour une donnée de l'activité au sens de « Hors d'une ouverture, rien de l'activité d'une société ne se lit ». À confirmer si tu lis autrement.

**Contradiction déjà présente, non corrigée** :
- `abonnements-formules.md` compte les factures « dans une table de totaux par jour, de l'établissement, ou de la société pour une facture reçue « À attribuer » » ;
- `developpement.md` dit « Abonnements … : aucune table de totaux », et ne permet que des tables de totaux d'établissement.

C'est une question (section 8).

## 8. Questions nouvelles à l'éditeur (chaque règle est écrite avec l'option a)

**Abonnements (étape 1)**
- **S097, la borne.** « De 30 à 490 factures » : est-ce le nombre total de factures du mois, les 20 comprises dedans ?
  - Option a : oui. 30 factures font 10 en plus, soit 2,00 € HT.
- **S097, à l'année.** Les factures se comptent-elles sur l'année payée ?
  - Option a, la piste de l'éditeur : 12 fois le nombre du mois ; chaque facture s'en déduit, quel que soit son mois ; au-delà, 0,30 € HT ; une hausse en cours d'année s'ajoute au prorata.
  - Option b : garder le compte par mois de la décision du 17/12/2026, qui vaut tant qu'il n'a pas répondu.
- **S103, suspension pour faute.** À l'année, une suspension pour faute se rembourse-t-elle ?
  - Option a : non, comme une suspension pour impayé. Seule une suspension sans faute se rembourse.
- **S138, les comptes.**
  - Option a :
    - un compte suspendu tout le jour ne compte pas ;
    - un compte de plusieurs établissements compte tant qu'un de ses établissements est dans une période d'activité ;
    - un membre du cabinet compte chaque jour où il est actif ;
    - le propriétaire reçoit l'alerte « Un compte de plus… ».
- **Table de totaux des factures comptées.** La contradiction entre `abonnements-formules.md` et `developpement.md` vue en section 7.
  - Option a : une table de totaux par jour pour le compte des factures, permise en exception dans `developpement.md` (de l'établissement, ou de la société pour « À attribuer »).

**Reste de la passe finale (étape 1)**
- **B-Q2.** `lignes_a_lettrer` est une table de la société, ou du cabinet pour un dossier, `BelongsToSociete`, sans établissement, et une exception aux tables de totaux d'établissement.
  - Option a : oui.
- **Risque 3.** Dans un établissement d'outre-mer en franchise en base, la franchise prime sur les exonérations d'office.
  - Option a : oui ; les ventes ne portent que la mention de la franchise.
- **Risque 5.** En « Tenue hors de PILIQI », l'écart de TVA au-delà de 1 € ne fait pas d'écriture au brouillard.
  - Option a : il s'affiche sur la déclaration notée, et la liquidation jusqu'à 1 € se génère.
- **Risque 6.** Qu'est-ce qu'un cabinet actif ?
  - Option a : ni suspendu, ni résilié, ni révoqué, ni clos, ni effacé. Qu'aucun de ses établissements ne soit ouvert ne le rend pas inactif.

**Micro-entrepreneur (S067, options a de la note, partie c)**
- **S067-1.** Le régime des bénéfices est un réglage daté.
  - Option a : PILIQI compte le chiffre d'affaires de l'année civile de tous les établissements et prévient sans montant. Il ne change jamais le régime de lui-même et ne bloque rien. Le cabinet en est prévenu.
- **S067-2.** Que compte le cumul du micro-BIC ?
  - Option a : les documents émis à leur date, avoirs déduits. Le micro-BNC compte toujours les encaissements.
- **S067-3.** Quand le réel prend-il effet ?
  - Option a : toujours un 1er janvier, ou au début d'activité. Il s'enregistre même passé, au 1er janvier de l'année en cours ou de la précédente.
- **S067-4.** Que tient PILIQI au réel ?
  - Option a : la Complète tient la comptabilité générale. Les autres formules passent en « Tenue hors de PILIQI », avec le message. Pas d'annexe pour un BIC au réel simplifié.
- **S067-5.** Le BNC à la déclaration contrôlée.
  - Option a : en « Tenue dans PILIQI », PILIQI édite le livre-journal et le registre des immobilisations ; ce sont des éditions, jamais des écritures.
- **S067-6.** Le bilan d'ouverture du premier exercice au réel.
  - Option a : PILIQI le propose (créances, crédits, acomptes, dépôts, dettes, stock, espèces, banque). Les immobilisations se saisissent fiche par fiche. L'exercice est l'année civile.
- **S067-7.** Que montre PILIQI avant la date d'effet ?
  - Option a : les livres du micro et les cumuls. Une date à venir se montre « À venir ». La tenue et le bilan d'ouverture se préparent en brouillon dans la Complète. Les livres déjà téléchargés pour des jours devenus au réel se listent.
- **S067-8.** Le retour au micro.
  - Option a : PILIQI le suit. Il s'enregistre au 1er janvier, et le dernier exercice au réel se clôture au 31 décembre.
- **S067-9.** L'EURL au micro.
  - Option a : le réglage n'existe que pour une entreprise individuelle. L'EURL garde sa comptabilité, et PILIQI ne compte pas son plafond.

**Stripe Connect (S257)**
- **S257-Q1.** Comment la société connecte-t-elle son compte ?
  - Option a : un seul bouton, « Connecter votre compte Stripe » (OAuth des comptes Standard). La société choisit ou crée son compte chez Stripe. PILIQI ne crée aucun compte.
- **S257-Q2.** La clause « France » 9.1 (stripe.js).
  - Option a : aucun script de Stripe dans PILIQI. L'éditeur obtient de Stripe, par écrit et avant d'accepter les conditions, que la page de paiement hébergée suffit. Le lot attend cette réponse, et si Stripe dit non, la question revient.
- **S257-Q3.** Que fait « Couper le compte » ?
  - Option a : c'est un geste de PILIQI. Le compte reste connecté chez Stripe quinze mois pour les contestations, remboursements et versements passés, puis PILIQI le débranche.
- **S257-Q4.** L'identifiant `acct_` est-il unique ?
  - Option a : unique dans tout le logiciel parmi les comptes encore connectés, coupés compris pendant quinze mois. C'est une unicité voulue, avec un refus neutre.
  - Cela ajoute une unicité au point 2 du protocole, ce qui est ta part. Cette question remplace la Q1 de B.
- **S257-Q5.** À quoi sert le tableau de bord Stripe de la plateforme ?
  - Option a : seulement aux réglages de la plateforme, jamais à ouvrir un compte connecté. Seuls les administrateurs de l'éditeur y entrent, chacun avec son compte et une clé de sécurité.
- **S257-Q6.** Qui écrit la clause de l'article 3.4 dans les conditions générales de PILIQI ?
  - Option a : Claude l'écrit, l'éditeur la valide.

## 9. Ce que l'éditeur fait lui-même chez Stripe (note, partie d)

Claude ne crée rien chez Stripe et n'y envoie rien. L'éditeur :
1. ouvre le compte de plateforme au nom de son entreprise (identité, Kbis, compte bancaire) ;
2. inscrit la plateforme dans Connect (questionnaire, profil) et choisit « Stripe gère la tarification » ;
3. active l'OAuth, déclare l'adresse de retour (Claude la donne au lot) et note les identifiants de test et du mode réel ;
4. crée le point d'arrivée des notifications des comptes connectés, avec les événements de « Une notification se reçoit à la seule adresse », et note son secret ;
5. crée les deux clés restreintes, avec les droits que Claude donne au lot, limitées aux adresses IP des serveurs ;
6. range ces identifiants, ces clés et ce secret dans la configuration de production, jamais dans un e-mail, un message à Claude ou le dépôt ;
7. demande à Stripe, par écrit et **avant d'accepter ses conditions Connect**, si la page de paiement hébergée suffit à la clause « France » 9.1 (S257-Q2) ;
8. lit et accepte les conditions Connect une fois la réponse reçue ;
9. fait écrire la clause de l'article 3.4 dans les conditions générales de PILIQI (S257-Q6) ;
10. relit l'avenant de protection des données de Stripe Connect ;
11. limite l'accès au compte de plateforme à ses administrateurs, chacun avec son compte et sa double authentification (S257-Q5).

Coût, d'après stripe.com/fr/connect/pricing, lu le 19/12/2026 par l'auteur de la note :
- le compte et Connect avec « Stripe gère la tarification » sont à 0 € pour la plateforme ;
- les frais de chaque paiement sont payés par la société, directement à Stripe ;
- il ne faut pas choisir l'option où la plateforme fixe les prix : 2 € par compte actif et par mois, plus 0,25 % + 0,10 € par versement, et PILIQI deviendrait le facturier des frais.

## 10. Tailles (`LC_ALL=C.UTF-8 wc -m`, avant l'étape 1 → maintenant)

Tous les fichiers restent sous 40 000 caractères :

| Fichier | Avant | Maintenant |
|---|---|---|
| abonnements-formules | 24 021 | 25 929 |
| abonnements | 32 788 | 32 857 |
| administration-de-l-editeur | 27 621 | 30 028 |
| api-et-webhooks | 990 | 1 273 |
| cabinets | 34 031 | 34 073 |
| charges-et-tva | 37 163 | 37 173 |
| comptabilite-cloture-banque-et-tresorerie | 17 314 | 19 248 |
| comptabilite | 27 791 | 37 955 |
| comptes-et-equipe | 30 060 | 30 094 |
| connexion-et-securite | 26 640 | 27 061 |
| demandes-repetees | 19 466 | 19 749 |
| **developpement** | 38 161 | **39 961** |
| donnees-personnelles | 17 747 | 18 228 |
| ecrans | 33 407 | 33 659 |
| emails-audit-fichiers | 33 118 | 34 171 |
| inscription-et-verification | 16 448 | 16 362 |
| integrations-et-paiement-en-ligne | 21 677 | 33 712 |
| isolation-espace-de-la-societe | 24 030 | 25 305 |
| isolation-et-lectures | 27 190 | 27 782 |
| lois-a-relire | 30 876 | 34 145 |
| outillage | 19 067 | 19 638 |
| paiements-et-avoirs | 22 831 | 23 252 |
| prix-et-tva | 37 184 | 37 453 |
| societe-et-etablissements | 32 227 | 34 126 |
| tableau-de-bord | 25 740 | 25 875 |
| tva-exigible-et-regimes | 22 733 | 23 124 |
| caisse-et-clotures | 39 824 | 39 824 (inchangé) |

## Partages

Fait, sans rien de commité ni rien dans le dépôt ; `nouveau/CLAUDE.md` non touché. Sauvegardes : `travail/avant4` (avant le partage), `avant5`, `avant6` ; scripts : `travail/scripts/partager.py` (partage), `editions4.py` et `editions5.py` (renvois et textes), passés par `appliquer.py`.

**1. Découpage** (chaque règle entière, à une seule place ; aucune ligne réécrite par le partage)
- `caisse-et-clotures.md` (39 824) → `caisse-et-clotures.md` (28 362) + **`conservation-et-effacements.md`** (12 749). Part, tel quel, le bloc « Conservation et effacements » entier : conservation de dix ans sans purge, puis la liste fermée « Seules s'effacent, à leur échéance », jusqu'à l'export complet d'une société qui part. Reste : caisse, calendrier, clôtures, contenu, exercice, fermeture, entraînement, attestation, paiement noté et registre signé. À la place du bloc : « Conservation et effacements : voir « Conservation et effacements » (`conservation-et-effacements.md`). »
- `developpement.md` (39 961) → `developpement.md` (8 975) + **`vitesse-et-tables-de-totaux.md`** (33 038). Part tout le contenu de « Vitesse », de « Chaque geste de PILIQI est très rapide » à « Espace de l'éditeur ». Restent : repartir de zéro, détail des points 6 et 7, et « Sécurité » (dont « Violation de données »). Le titre « Vitesse » reste, avec une ligne de renvoi.
- **« Sécurité » reste dans `developpement.md`**, contre ton exemple : avec la vitesse, le fichier nouveau aurait fait environ 38 500 caractères après les ajouts, donc moins de 3 000 de marge.
- Chaque fichier nouveau a l'en-tête de `tva-sur-la-marge.md` : « Suite de « … », partagée le 19/12/2026 … les références à ce thème valent pour les deux fichiers ».

**2. Front matter** (pris de l'original, rien d'inventé ; ceux des deux originaux sont inchangés)
- `conservation-et-effacements.md` : `app/Domain/CaisseSecurisee/**`, `tests/Feature/CaisseSecurisee/**` et les deux motifs `**/*{Caisse,Cloture,TicketZ,Registre,Journal,Signature,Chain,Archive,Exercice,Integrite}*` (et `*/**`). Les chemins `Calendrier` sont laissés : aucune règle partie ne touche au calendrier.
- `vitesse-et-tables-de-totaux.md` : `app/**`, `database/**`, `resources/**`, `tests/**`. `bootstrap`, `config`, `lang` et `routes` sont laissés : aucune règle partie n'en parle.

**3. Journal** (méthode de `tva-sur-la-marge.md`)
- Chaque fichier nouveau a son journal : `anciennes: []`, lignes d'en-tête en `nouvelles_sans_ancienne` S `partage` avec leur `origine`, une `note` et `lignes_venues_de_…` (38 et 83).
- Dans les journaux d'origine :
  - les lignes « inchangée » parties deviennent « déplacée », S `partage` (36 de la caisse, 66 du développement) ;
  - les lignes déjà réécrites ou ajoutées gardent leur état et gagnent `partage` (2 et 17) ;
  - toutes les entrées sont renumérotées ;
  - la ligne de renvoi est réclamée en S `partage`.
- `partager.py` refuse d'écrire si un fichier a changé depuis `avant4` ou si le fichier nouveau existe déjà. Il vérifie aussi que chaque ligne garde son texte à sa nouvelle place.
- `appliquer.py` garde maintenant `partage` dans le S d'une ligne « déplacée » qu'il réécrit.

**4. Renvois** (S `partage`, sans mention datée ; 25 changements dans 15 fichiers)
- Vers « Conservation et effacements » :
  - `abonnements.md` (en-tête et « traitement de l'éditeur »), `administration-de-l-editeur.md` (en-tête), `catalogue.md` (×2), `donnees-personnelles.md` (×4, dont « Départ ») ;
  - `echanges-cabinet-client.md`, `emails-audit-fichiers.md`, `equipe-du-cabinet.md` (×2), `livre-de-police-et-occasion.md` (×2), `missions-du-cabinet.md`, `production-comptable-du-cabinet.md` ;
  - l'en-tête de `integrations-et-paiement-en-ligne.md` : la caisse sécurisée reste à « Caisse et clôtures », la liste fermée va à « Conservation et effacements » ;
  - `developpement.md`, « Sécurité » : `(`conservation-et-effacements.md`)`.
- Vers « Vitesse et tables de totaux » : `abonnements.md` (en-tête), `integrations-et-paiement-en-ligne.md` (×2, « Paiement en ligne »), `feuille-de-route.md` (« Vitesse »), `prix-et-tva-des-achats.md`, `tableau-de-bord.md`.
- Laissés, parce que leur cible est restée :
  - « Caisse et clôtures » pour le ticket Z, le journal des événements, les clôtures, « Exercice », l'attestation, la remise du ticket, les réglages et les dépôts de garantie ;
  - « Développement » pour « Sécurité », « Violation de données », « Seuils datés » et « Versions des règles fiscales ».
- Une vérification par script des ancres « Thème », « ancre » de ces quatre thèmes : chacune est trouvée dans le bon fichier.
- Renvois internes vérifiés : chaque « ci-dessous » et « ci-dessus » des quatre fichiers vise une règle du même fichier, et aucun « même fichier » ne suit un renvoi à la caisse ou au développement. `administration-de-l-editeur.md`, « Le retrait d'un ticket Z non signé », reste à « Caisse et clôtures », parce que sa règle est dans « Ticket Z », restée dans la caisse.
- **`lois-a-relire.md`** : rien à changer, et `lois.py` n'a pas été lancé. Ses ancres visent des règles restées dans leur fichier :
  - dans `caisse-et-clotures.md` : « Une attestation de l'éditeur par établissement », « Les données archivées de la caisse », « Les titres-restaurant et les chèques-vacances », « PILIQI ne contrôle pas les produits », « Le plafond, les jours exclus », « La bulle des espèces dit » ;
  - dans `developpement.md` : « un fichier reçu se range sous ».
  - Aucune entrée ne vise une ligne partie.

**5. Ce qui attendait la place** (mention datée, avec question)
- `caisse-et-clotures.md`, « Un paiement en ligne et sa contre-passation » : b.16.3 (S257).
- `caisse-et-clotures.md`, « Le mois de fin d'exercice » : renvoi micro (S067). L'ancre est « Régime micro, exercice », et non celle de la note (« Régime micro et régime réel d'une entreprise individuelle »). La règle de l'année civile est dans cette puce-là de `comptabilite.md`, et l'ancre de la note vise la puce voisine.
- `conservation-et-effacements.md`, « les notifications de Stripe qui n'ont fait ni changé » : b.8 (S251, S257). Disparaît : les secrets d'un compte Stripe coupé.
- `vitesse-et-tables-de-totaux.md` : l'option a sur la table de totaux des factures comptées (S109).
  - « Chaque table de totaux est une table d'établissement » gagne l'exception : « le compte des factures par jour, table de l'établissement, ou de la société (`BelongsToSociete`) pour une facture reçue « À attribuer » (`abonnements-formules.md`, « Le compte s'écrit dans la transaction ») ».
  - « Abonnements » dit maintenant « aucune table de totaux, hors le compte des factures ».
  - S109 est l'élément de la synthèse dont le « disparaît » nomme ce total de la société. Il donne une alerte « ne vise pas ce fichier ».
- `vitesse-et-tables-de-totaux.md`, `comptes_paiement_en_ligne` : la règle de `connexions_stripe_en_cours` (b.2.2) est fondue dans la ligne, sans ligne insérée.
  - Pour qu'elle ne soit qu'à une place, la ligne « Connexion » des intégrations ne garde que le geste et l'effacement d'un jour, et renvoie à « Vitesse et tables de totaux », « Paiement en ligne » pour la table.
  - La ligne de vitesse renvoie à « Connexion » pour l'effacement.
- `vitesse-et-tables-de-totaux.md`, ligne des index : le texte de b.2.3, qui avait été résumé, est remis : `confirmer_avant`, `coupe_le`, `expire_le`.
- `vitesse-et-tables-de-totaux.md`, « une notification se reçoit » : b.2.4, avec la seule adresse et le compte trouvé sur l'unicité de son identifiant Stripe (S252 ; S257).
- Non remis :
  - b.2.5 reste un renvoi à « Administration de l'éditeur », « Compte Stripe de la plateforme », où la règle est écrite ;
  - les phrases de b.2.1 (ce qui se garde d'un compte, la reconnexion qui reprend sa ligne) sont déjà dans les intégrations.

**6. `CLAUDE.md`, à faire par toi**
- Tableau, ligne à changer : `| Développement : repartir de zéro, semis, isolation de la base, types, vitesse, sécurité | `developpement.md` |` → `| Développement : repartir de zéro, semis, isolation de la base, types, sécurité | `developpement.md` |`
- Ligne à ajouter juste après : `| Vitesse et tables de totaux, suite de « Développement » : lectures de chaque écran, tables de totaux et leur contrôle de chaque nuit, index et lectures de chaque module (ventes, cabinet, stock, comptabilité, paiement en ligne, abonnements, graphiques, espace de l'éditeur) | `vitesse-et-tables-de-totaux.md` |`
- Ligne à changer : `| Caisse sécurisée et clôtures, conservation et effacements | `caisse-et-clotures.md` |` → `| Caisse sécurisée et clôtures | `caisse-et-clotures.md` |`
- Ligne à ajouter juste après : `| Conservation et effacements, suite de « Caisse et clôtures » : conservation de dix ans sans purge, liste fermée des effacements et leurs échéances | `conservation-et-effacements.md` |`
- Rappel : `- Le calendrier d'un établissement est celui de son territoire ; ticket Z, conservation de 10 ans et effacements : `caisse-et-clotures.md`.` → `- Le calendrier d'un établissement est celui de son territoire ; ticket Z : `caisse-et-clotures.md` ; conservation de 10 ans et effacements : `conservation-et-effacements.md`.`
- Rappel « Vitesse (décision du 09/12/2026) » : `(`developpement.md`)` → `(`vitesse-et-tables-de-totaux.md`)`.
- Points 6 et 7, « Détail : `developpement.md` » : rien à changer, leur détail reste dans `developpement.md`.
- Les deux lignes nouvelles du tableau comptent. Sans elles, `conservation-et-effacements.md` ne se charge de lui-même que pour les chemins de la caisse. Une tâche d'effacement nommée autrement ne le chargerait pas.
- Toujours en attente de la section 7 : point 2, « identifiant d'un compte Stripe encore connecté à PILIQI ».

**7. Contrôles**
- `verifier.py` : 50 journaux, **0 erreur**, 104 alertes. Il y en avait 98, et les 6 nouvelles sont des « S257, S067 ou S109 ne vise pas ce fichier ».
- Tailles (`LC_ALL=C.UTF-8 wc -m`) :
  - `caisse-et-clotures.md` 28 362 (marge 11 638) ;
  - `conservation-et-effacements.md` 12 749 ;
  - `developpement.md` 8 975 ;
  - `vitesse-et-tables-de-totaux.md` 33 038 (marge 6 962) ;
  - le plus gros fichier est `comptabilite.md`, à 37 955. Tous sont sous 40 000.
