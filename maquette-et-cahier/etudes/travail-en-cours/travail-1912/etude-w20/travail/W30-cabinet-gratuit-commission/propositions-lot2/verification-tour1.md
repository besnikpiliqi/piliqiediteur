# W30 · lot 2 · vérification du tour 1

Vérificateur indépendant. Rien n'est corrigé ici. Objet : `proposition.json` (87 entrées), `proposition.md`, `questions-lot2.md` et `reponses-tour1.md`, relus sur la copie des règles au commit 348f0bf0.

**Verdict : ok.** Aucun défaut bloquant ne reste.

- Les cinq défauts bloquants du tour 1 (T1-1, T1-7, T1-8, T1-9 et T1-10) sont fermés.
- Huit défauts nouveaux, tous non bloquants, sont nés des corrections ou restent à préciser (V1 à V8, § 4).

## 1. Contrôles mécaniques refaits par mes propres scripts

Les scripts sont dans `/tmp/claude-0/s/776445562285/scratchpad/verif-lot2-t1/` : `appliquer.py`, `renvois.py` et `renvois_tout.py`. Aucun n'écrit dans `regles-w30`.

- **Application.**
  - Les 87 entrées s'appliquent sur une copie (`etat-final/`).
  - Chaque « avant » est la ligne du commit, mot pour mot.
  - Il n'y a aucun doublon (fichier, ligne), aucune ligne vidée ni aucune ligne vide remplie.
  - Aucun « apres » n'a de saut de ligne, hors les entrées « nouveau » et le tableau de `CLAUDE.md`.
- **Nombre de lignes.** Chaque fichier touché garde son nombre de lignes, plus ses seules entrées « fin » :
  - `donnees-personnelles.md` : +2 ;
  - `lois-a-relire-suite.md` : +5 ;
  - `nouveau-piliqi.md` : +1 ;
  - `production-comptable-du-cabinet.md` : +1 ;
  - `CLAUDE.md` : +2 lignes de tableau.

  Aucune ligne n'est ajoutée ni retirée au milieu d'un fichier.
- **Tailles.** Aucun fichier n'atteint 40 000 caractères (`len()`), et les chiffres de `reponses-tour1.md` sont exacts :
  - `cabinets.md` : 39 969 ;
  - `vitesse-et-tables-de-totaux.md` : 39 907 ;
  - `cabinets-suite.md` : 18 503 ;
  - `tables-de-la-base-suite.md` : 11 536 ;
  - `CLAUDE.md` : 24 229 ;
  - non touchés : `tables-de-la-base.md` (39 991), `administration-de-l-editeur.md` (39 989) et `commission-paiement-en-ligne.md` (39 981).
- **Restes.** Un `grep -E` sans contexte sur l'état final ne trouve aucune de ces formes : dossier non lié, « non lié(s) », « Inviter sur PILIQI », « Nouveau dossier », « Je vends moi-même », « Je facture moi-même », « trois mois offerts », « hors la seule facture », « crée et travaille », « signée hors de PILIQI », « n'est pas sur PILIQI », « liés ou non », « sa résiliation suspend », « en invitation ».
- **Renvois.**
  - Chaque `x.md`, « phrase » et chaque « Titre », « phrase », sur toutes les lignes de l'état final, se lit dans le fichier nommé ou dans sa suite.
  - Aucun renvoi valable au commit n'est cassé par le lot.
  - La phrase citée de `tables-de-la-base.md` (« se verrouille par une fonction de la base faite pour cela ») est bien à la l. 167.
  - L'historique des établissements de facturation existe (`equipe-du-cabinet.md` l. 64).
- **Fichiers de la proposition.**
  - Chaque « apres » se lit dans `proposition.md`.
  - QW30-6 à QW30-13 ont chacune leur section dans `questions-lot2.md`.
  - Les trois entrées nouvelles ont leur ligne dans `couverture-lot2.tsv` (conservation l. 34, comptabilité l. 17, vitesse l. 19).
  - Aucun « apres » ne contient d'adresse e-mail, d'identifiant de modèle d'IA ni de code de l'étude.
  - La seule date est « 24/12/2026 » dans W30-11 : c'est la version lue d'un texte, non la date d'une décision.
- **Contrôle de l'étude.** En simple recoupement, `outils/controle.py` répond « AUCUNE ERREUR ».

## 2. Les 31 corrections, une par une

- **T1-1 (bloquant) : fait.** `cabinets.md` l. 31 se termine par « …encore ouvertes, hors ses factures (voir plus bas). ». La l. 35 et la puce « Restent permis » s'y accordent (voir V8).
- **T1-2 : fait.** La page de l'invitation retrouve « Votre abonnement permet à [Cabinet] de suivre votre dossier dans PILIQI sans frais pour lui. », sans prix.
- **T1-3 : fait.** La marque est bornée : « (départ : décision de Claude, option recommandée) ».
- **T1-4 : fait.** `equipe-du-cabinet.md` l. 61 dit « la vigilance de l'ancienne relation gardant son propre délai quand sa fin est notée ».
- **T1-5 : fait.** Les gestes restent permis tant que la société et l'établissement de la facture ne sont pas en lecture seule. Dans un établissement fermé, ce qui reste sort de l'« À faire ». La réouverture reste à régler (voir V1).
- **T1-6 : refus fondé.** `outils/controle.py` refuse un « apres » vide et tout saut de ligne dans une entrée « fin ». La correction demandée était conditionnelle. Le chiffre de la raison 13 est corrigé (39 969).
- **T1-7 (bloquant) : fait.**
  - La garde (règle et déclencheur) vise la naissance et l'émission, c'est-à-dire le passage de brouillon à émise et l'attribution du numéro.
  - À la fin du lien, un brouillon se supprime seulement.
  - Les tests et la paire de concurrence « fin du lien et émission d'un brouillon déjà fait » sont écrits.
- **T1-8 (bloquant) : fait.**
  - La dénomination, le SIREN et l'adresse de la fiche ne se saisissent jamais.
  - Le déclencheur refuse tout changement de `dossier_id` et tout SIREN différent de celui du dossier.
  - La correction du SIREN le recopie dans les fiches.
  - Les tests sont écrits, requête forgée comprise (voir V6).
- **T1-9 (bloquant) : fait, par la seconde voie offerte.** La caducité est écrite et la conversion devient l'option b de QW30-11 (voir § 3 et V7).
- **T1-10 (bloquant) : fait.**
  - La table « Relations d'un dossier » a une ligne par lien et une seule issue par contrainte.
  - La purge se fait relation par relation.
  - Le nouveau lien naît sans date de fin ; la relation reprise passe à la nouvelle.
  - Les tests demandés sont écrits.
- **T1-11 : fait.** La garde est écrite en positif, par `verrouiller_lien_actif`, et aucune ligne rendue vaut refus. Le test sans la politique est écrit.
- **T1-12 : fait.** Le cabinet doit être actif et vérifié, et le refus dit son propre état. Le test est écrit.
- **T1-13 : fait.** Un établissement de cabinet n'a pas de client comptoir. Le test de création est écrit.
- **T1-14 : fait.**
  - Le dossier se verrouille en écriture et la colonne change par incrément.
  - Le contrôle de nuit est nommé (`vitesse-et-tables-de-totaux.md` l. 19).
  - Les trois paires de concurrence sont écrites.
  - Restent à régler la définition du contrôle (V1), l'ordre et le contexte des verrous (V2).
- **T1-15 : fait.**
  - La table est en ajout seul (`SELECT` et `INSERT`), avec `BelongsToEtablissement`, RLS et `app:verifier-isolation`.
  - Le reste dû d'une facture d'acompte impayée s'annule d'abord par un avoir d'acompte.
  - Les tests sont écrits.
- **T1-16 : fait.** L'exception d'« Effacer maintenant » a son test.
- **T1-17 : fait, première option.** Le rattachement prend le dernier établissement fermé. Aucune fiche ni facture ne s'y fait avant que le propriétaire en choisisse un ouvert. Le test est écrit.
- **T1-18 : fait.** À la reliaison, la colonne revient à zéro, et la provision s'impute ou se constate par un avoir d'acompte (voir V4).
- **T1-19 : fait, seconde option.** Le dossier se lit par le lien actif, sur l'index unique partiel mené par la société, puis par (societe_id, lien_id). L'index (client_societe_id) a disparu partout.
- **T1-20 : fait.** L'index partiel exclut la part gardée notée, recopiée sur l'acompte.
- **T1-21 : fait.** Deux index partiels sont nommés, pour l'« À faire » et pour son rappel de chaque année.
- **T1-22 : fait.**
  - Les trois notes ont chacune leur jeton et vont au seul journal du cabinet ; la société ne lit que la fin du lien.
  - W30-9 ajoute le CMF, L. 561-18, marqué « pas encore relu ».
  - Le test du motif jamais montré est écrit.
- **T1-23 : fait.** La puce « Verrous du départ », cinq paires de concurrence et quatre gestes en navigateur sont ajoutés (voir V3).
- **T1-24 : fait.** Toutes les informations de l'art. 14, § 1 et 2, sont données, CNIL et source comprises, et les citations sont complétées.
- **T1-25 : fait.** Chaque client est prévenu à la confirmation, à l'annulation et au jour d'effet (voir V3 pour les liens nés après la confirmation).
- **T1-26 : fait.** L'art. 163 est retiré d'« Effacer maintenant » et de W30-12, qui ne citent plus que le RGPD, art. 28, § 3, g ; il passe à W30-10.
- **T1-27 : fait.** L'art. 151 entre dans W30-9. QW30-10 cite l'art. 151 et le CMF, L. 561-5, avec une option b qui exige l'identification.
- **T1-28 : fait.** Le rappel revient chaque année, et `conservation-et-effacements.md` l. 34 est mise en accord.
- **T1-29 : fait.** Le départ dit que l'encaissement se déclare hors de PILIQI. Le renvoi « Encaissement des services » se lit dans `facture-electronique.md`.
- **T1-30 : fait, première option.** Les libellés des crédits sont masqués, et la question est posée (QW30-13). Le relevé importé ne compte pas dans la place, puisque `place-des-documents.md` l. 14 exclut « les relevés bancaires ».
- **T1-31 : fait, première option.**
  - `comptabilite.md` l. 17 dit que le cabinet remet hors de PILIQI, sous une marque bornée, avec QW30-12.
  - Le message du départ est corrigé.
  - QW30-12 décrit à tort le message de fin du lien (V5).

## 3. Les écarts par rapport aux corrections proposées

- **T1-6.** Le refus est justifié : l'outil refuse ces lignes, et un titre ATX ferme la liste qui le précède.
- **T1-9.** Le choix de la caducité s'écarte de l'option a de C19 (conversion en demande), que retiennent `decisions-de-claude.md` et la tâche. L'écart est justifié, pour trois raisons :
  - `equipe-du-cabinet.md` l. 60 n'avait aucune marque au commit. C'est donc une décision de l'éditeur (`organisation-du-travail.md` l. 60). Elle dit que seul l'envoi d'une invitation apprend au cabinet l'inscription du SIREN.
  - `organisation-du-travail.md` l. 65 dit : « Une recommandation ne remplace jamais une décision de l'éditeur déjà écrite : la question qui la contredit reste ouverte, dite en une ligne. » La conversion ne peut donc pas s'écrire avant la réponse de l'éditeur.
  - La caducité est déjà écrite (`isolation-cabinets.md` l. 65 ; `cabinets.md` l. 46).

  QW30-11 soumet ce choix à l'éditeur. La citation de `reponses-tour1.md` est exacte.
- **Choix entre deux options (T1-7, T1-17, T1-19, T1-20, T1-26, T1-30 et T1-31).** Chaque fois, l'option écrite ne change aucune décision de l'éditeur. L'autre option est posée en question quand elle touche à l'argent ou au droit d'un tiers (QW30-12, QW30-13). Ces choix sont justifiés.

## 4. Défauts nouveaux, tous non bloquants

### V1 · Le contrôle de nuit du montant à régler ne suit pas l'état du cabinet ni celui de l'établissement

**Où.** `tables-de-la-base-suite.md` l. 23 ; `vitesse-et-tables-de-totaux.md` l. 19 ; `cabinets-suite.md` l. 23.

**Le défaut.** Le contrôle attend une colonne nulle pour tout dossier d'un cabinet en lecture seule, et ne compare que les établissements ouverts. Or aucun geste ne remet la colonne en accord dans quatre cas :

- **Cabinet suspendu.** La société passe en lecture seule (`societe-et-etablissements.md` l. 18), mais la colonne reste non nulle. La nuit la « corrige » à zéro, puis, à la levée de la suspension, la refait.
- **Départ ou révocation.** Seule la colonne des liens que finit le départ est « laissée à zéro ». Un dossier dont le lien a pris fin plus tôt garde une colonne non nulle, que la nuit attend nulle.
- **Réouverture d'un établissement.** Elle est possible (l. 22), et une fermeture peut n'être que temporaire (l. 26). La fermeture a retiré le montant de la colonne, et aucun geste ne le remet.
- **Cabinet parti, puis réactivé.** Sa colonne est à zéro, mais elle se compare de nouveau aux documents.

Chaque cas fait naître un faux « écart », contre `vitesse-et-tables-de-totaux.md` l. 19 (« un écart ne vient que d'une erreur de PILIQI »). Il s'affiche aussi au cabinet, dans le bandeau des totaux refaits.

**Correction.**

- La réouverture d'un établissement, la levée d'une suspension et la réactivation d'un cabinet entrent dans la liste des gestes qui tiennent la colonne. Chacun la recalcule depuis les documents, dans sa transaction, sous le verrou de chaque dossier.
- Le départ et la révocation remettent à zéro la colonne de tous les dossiers du cabinet.
- Tant que la société du cabinet est en lecture seule, le contrôle de nuit ne compare pas la colonne et ne l'attend pas nulle, et l'« À faire » ne se lit pas.
- Ce qui reste dans un établissement fermé n'est jamais marqué réglé pour toujours, puisque la fermeture peut être temporaire.
- Tests :
  - suspension, puis levée, sans écart ;
  - départ avec un dossier déjà au lien terminé ;
  - fermeture, puis réouverture, sans écart ;
  - réactivation d'un cabinet parti.

### V2 · Ordre et contexte des verrous du lien et du dossier

**Où.** `tables-de-la-base-suite.md` l. 15 et l. 23 ; `cabinets-suite.md` l. 48 ; `isolation-cabinets.md` l. 39 et 40.

**Le défaut.**

- **Ordre.** La fin d'un lien verrouille la société cliente, puis le lien, puis le dossier. Une facture qui impute une provision prend deux verrous :
  - le lien, en partage, par `verrouiller_lien_actif`, dans le déclencheur de la naissance ou de l'émission ;
  - le dossier, en écriture, pour l'imputation.

  Rien ne fixe l'ordre de ces deux verrous. Si le dossier passe d'abord, les deux gestes s'interbloquent, et PostgreSQL en abandonne un avec une erreur technique, contre `ecrans.md`.
- **Contexte.** Le verrou du dossier vient d'un membre qui a « Facturer » dans un établissement du cabinet, sans rôle dans le dossier, ou de la fin décidée par le client. `tables-de-la-base.md` l. 166 ne le permet que pour une ligne « de sa propre portée ». `isolation-cabinets.md` l. 39 et 40 ne nomment, de leur côté, que la lecture de l'état du lien et la lecture du montant par le propriétaire.

  Si la politique de la ligne du dossier ne laisse pas passer ce contexte, le verrou ne rend aucune ligne, sans erreur. C'est le cas qu'a fermé T1-11 pour le lien.

**Correction.**

- Écrire l'ordre pour tout geste qui prend les deux verrous : la société cliente s'il la prend, puis le lien, puis le dossier. Le geste appelle donc `verrouiller_lien_actif` avant de verrouiller le dossier.
- Dire depuis quel contexte se verrouille et s'écrit le dossier. Ou bien c'est la politique de la société du cabinet, que le contexte d'un établissement porte. Ou bien c'est une fonction de verrou du dossier, nommée, avec sa ligne dans `isolation-cabinets.md` pour la fin décidée par le client.
- Tests :
  - fin du lien et facture qui impute une provision, sans interblocage (groupe `concurrence`) ;
  - verrou du dossier par un membre sans rôle, et sans la politique, qui refuse.

### V3 · Départ confirmé pour plus tard : un client lié après la confirmation n'est pas prévenu

**Où.** `cabinets-suite.md` l. 47, 48 et 52.

**Le défaut.** Jusqu'à la date d'effet, le cabinet reste actif. Un lien peut donc encore naître :

- par l'acceptation d'une invitation ou d'une demande ;
- par le rattachement d'une déclaration ;
- par l'ajout de « Votre comptable » sur une invitation « En attente ».

L'avis de la confirmation ne va qu'aux clients déjà liés. Le nouveau client prend « Votre comptable » sans savoir que le cabinet part, contre l'intention de T1-25 (décret n° 2012-432, art. 156).

**Correction.**

- **Recommandée, et réversible.** La page de l'invitation, la page de rattachement et la fenêtre d'acceptation disent la date du départ dès sa confirmation. Tout client lié après la confirmation reçoit, à la naissance du lien, l'avis « Votre cabinet [dénomination] quitte PILIQI le JJ/MM/AAAA… ».
- **À éviter.** Fermer à la confirmation les invitations et demandes ouvertes ne se défait pas si le départ s'annule, et contredit `cabinets-suite.md` l. 48 et 49.
- Tests :
  - acceptation après la confirmation, avec l'avis ;
  - concurrence entre la confirmation et l'acceptation.

### V4 · Reliaison : la part rendue déjà notée n'a plus de rappel

**Où.** `equipe-du-cabinet.md` l. 61 ; `tables-de-la-base-suite.md` l. 23.

**Le défaut.** À la reliaison, la colonne revient à zéro et l'« À faire » se ferme. Une part rendue déjà notée, mais pas encore constatée par son avoir d'acompte, n'a plus aucun rappel. C'est pourtant une somme due au client.

**Correction.** La part rendue notée reste dans l'« À faire » du propriétaire jusqu'à son avoir d'acompte, même après la reliaison. Elle se lit sur l'index partiel des acomptes de la l. 23. Ajouter le test.

### V5 · QW30-12 décrit un message que la règle n'écrit pas

**Où.** `questions-lot2.md`, QW30-12, option a ; `cabinets.md` l. 69.

**Le défaut.** L'option a dit que « le message de fin du lien et celui du départ […] disent que le cabinet transmet le reste hors de PILIQI ». Or la confirmation de la fin du lien (`cabinets.md` l. 69) dit seulement ce que chacun garde. Seul le message du départ porte cette phrase.

**Correction.** Deux voies :

- récrire la question ;
- ou ajouter la phrase à la confirmation de la fin du lien, dans `cabinets-suite.md`, « Effets de la fin d'un lien ». `cabinets.md` n'a plus que 31 caractères de marge.

### V6 · `catalogue.md` l. 75 omet la recopie du SIREN corrigé

**Où.** `catalogue.md` l. 75 (entrée 71).

**Le défaut.** La ligne dit « n'en change l'identité que par « Reprendre l'identité du dossier » ». Lue à la lettre, elle interdit la recopie du SIREN corrigé, que permettent `cabinets-suite.md` l. 19 et `tables-de-la-base-suite.md` l. 19.

**Correction.** Écrire : « …que par « Reprendre l'identité du dossier » ou la recopie du SIREN corrigé de la société ». Le fichier a la place (32 413 caractères).

### V7 · Moment de la caducité

**Où.** `cabinets-suite.md` l. 30 ; `isolation-cabinets.md` l. 65 ; `inscription-et-verification.md` l. 40 ; `isolation-et-lectures.md` l. 92.

**Le défaut.** `cabinets-suite.md` l. 30 rend l'invitation caduque « à la validation de la société ». Mais le SIREN est pris dès la création de la société (`inscription-et-verification.md` l. 40), et `isolation-cabinets.md` l. 65 parle d'un SIREN « désormais inscrit ». Entre la création et la validation, l'invitation reste donc ouverte, et son acceptation reçoit seulement le refus du SIREN déjà pris (`isolation-et-lectures.md` l. 92).

**Correction.** Rendre l'invitation caduque à la création de la société qui prend le SIREN, comme le dit `isolation-cabinets.md` l. 65. Ajouter le test.

### V8 · Marque de l'ajout de `cabinets.md` l. 31 (remarque)

**Où.** `cabinets.md` l. 31.

**Le défaut.** « hors ses factures (voir plus bas) » est une décision de Claude, ajoutée sans marque dans une ligne sans marque. Elle se lit donc comme une décision de l'éditeur. Le renvoi mène pourtant à la l. 35, qui porte la marque, et c'est le texte que proposait le tour 1.

**Correction.** Facultative : écrire « (voir plus bas, décision de Claude) ». Cela ajoute 20 caractères, pour un total de 39 989.

## 5. Droit

- **Décret n° 2012-432, art. 156 et 163.** Je les ai relus dans le recueil de l'Ordre (`dl/oec-recueil.txt`, mars 2024), qui reproduit le texte.
  - L'art. 163, dernier alinéa, dit : « Le prédécesseur favorise, avec l'accord du client ou adhérent, la transmission du dossier. » C'est conforme à W30-10 et à `comptabilite.md` l. 17.
  - L'art. 156 permet d'interrompre la mission « en s'efforçant de ne pas porter préjudice » au client. C'est conforme à son usage dans les propositions.
- **CMF, L. 561-18.** D'après la recherche sur Légifrance, il s'agit bien de la confidentialité de la déclaration de soupçon. La page de l'article a répondu 403, et je ne l'ai donc pas relu sur la source. W30-9 le marque « pas encore relu », ce qui suffit pour une entrée de `lois-a-relire-suite.md`.
- **Sources.** Aucune règle nouvelle ne repose sur une source non officielle seule.
