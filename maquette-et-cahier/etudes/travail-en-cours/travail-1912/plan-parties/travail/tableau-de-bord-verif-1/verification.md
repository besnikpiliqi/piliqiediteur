# Vérification indépendante · etablissement/tableau-de-bord · passe de correction 2

Fichiers lus sur le disque, comparés à `travail/tableau-de-bord-correction-2/avant-origine/` (identique à `avant/`). Le compte rendu du correcteur n'a servi qu'à repérer ce qu'il affirme.

Verdict : **non**. Un défaut bloquant reste (point 2 et point 8 ci-dessous : la règle `abonnements-formules.md:31` est perdue et R09 n'est pas corrigé).

## 1. Assembleur

- `python3 -I outils/assembler.py etablissement/tableau-de-bord` : « 1 partie(s) assemblée(s) ; 25 problème(s) ; 0 avis », code de sortie 1 (sortie : `assembleur.sortie.txt`).
- Les 25 problèmes sont tous « nom absent de donnees/noms-partages.tsv ». Chaque nom figure dans `tableau-de-bord.noms.tsv` : TableDeTotaux, EtatDesTotaux, CompteursDesListes, SourceDeLAFaire, TvaDeLaPeriode, les 9 `totaux_*`, PreferencesDuTableauDeBord, AnonymiserLesFiches, FichesAAnonymiser, DernieresVentes, FacturesAEncaisser, PreuvesEtVisasASuivre, StockASurveiller, CaissesOuvertes, LignesDesAchatsValides, QuestionsDesPieces et GardeDesFonctions.
- Tailles assemblées : fichier principal 35 831, `ecrans` 25 807, `ecrans-2` 18 300, `donnees` 23 457, `donnees-2` 25 113. Toutes sont sous 36 000.
- Le point est accepté.
- Remarque : sans argument, l'assembleur prendrait `tableau-de-bord.corrections-2.md` pour une partie, car son filtre n'exclut que `.corrections.md`. Le correcteur l'a signalé. Ce n'est pas bloquant.

## 2. Rien de perdu

Ce qui est conservé :

- **Écrans** : les 25 sont présents.
- **Boutons** : la liste de chaque écran est identique avant et après (`scripts/ecrans_diff.py`). Seules les lignes « Qui le voit » changent : les renvois y sont remplacés par des lignes « Écart de la maquette ».
- **Gestes** : le catalogue est identique, hors les renvois aux points.
- **Tableaux déplacés** : « Geste × rôle » (vers `ecrans.md`) et « Rôle × bloc » (vers `donnees.md`) sont identiques, hors les renvois.
- **Tests** : ils sont passés dans `donnees-2`, et le test L91 est complété (reprises, EtatDesTotaux).
- **Index** : toutes les demandes sont gardées. `transmissions_pdp_a_suivre_idx` passe sous « Plus demandé », avec sa définition. Le brouillon passe de `factures_statut_idx` à `factures_brouillons_idx`, ce que justifient les essais F02 et F03.
- **Points ouverts** : les 28 anciens points sont tous replacés (écarts, questions 1 à 7, trous 8 à 14, section 8).

Faits perdus ou changés :

- **BLOQUANT : règle perdue.** L'ancien point 6 citait `abonnements-formules.md:31` : « tant que la page dédiée de l'abonnement d'un cabinet … ne fixe pas ce qu'il prend, ni cette garde, ni les menus … ne refusent ni ne cachent à un cabinet ce qui lui sert ». Cette phrase est toujours, sur le disque, la fin de la ligne 31.
  - La citation est remplacée par `:27` à quatre endroits : la question 2 de `tableau-de-bord.md:150`, `tableau-de-bord.donnees.md:20` (ligne des chiffres clés du tableau « Blocs »), `tableau-de-bord.donnees.md:35` (ligne du cabinet de « Rôle × bloc ») et `tableau-de-bord.donnees.md:50` (« Fonction × bloc »).
  - La ligne :27 dit seulement que le cabinet est hors du forfait. Elle ne tranche rien sur ce qu'on lui montre en attendant.
  - Le compte rendu (`corrections-2.md:66`, `:80`, `:116`) affirme que « le :31 cité avant est devenu la ligne de la lecture des fonctions ». C'est faux.
  - Le comportement appliqué (option a : chiffres clés et graphiques montrés dans l'établissement d'un cabinet, limités à ses factures, avoirs et paiements) est juste et conforme à :31. Le défaut tient à deux choses : la règle est perdue, et un point déjà tranché est rouvert comme question.
  - Correction attendue :
    - remettre `abonnements-formules.md:31` aux quatre endroits, en gardant `:27` là où il dit seulement « hors du forfait » ;
    - garder le comportement de l'option a ;
    - retirer l'option (b), que :31 interdit ;
    - garder le numéro 2, pour que les renvois « point ouvert 2 » restent justes, mais l'écrire « Trou : établissement d'un cabinet : tranché en attendant par `abonnements-formules.md:31` (…) ; reste à la page de l'abonnement du cabinet de dire ce qu'il prend ».
- Non bloquant : le point 9 (caisses ouvertes) perd « du jour ». L'origine lisait les ventes ou encaissements du jour postérieurs au dernier relevé, par `totaux_encaissements_jour` et les clôtures. Le texte lit maintenant `factures` et `paiements` (`factures_vendeur_idx`, `paiements_vendeur_idx`, forme B05d). La mesure le justifie et `vitesse-et-tables-de-totaux.md:94` le permet, mais le changement de sens n'est pas annoncé.
- Non bloquant : contradiction interne sur `transmissions_pdp`.
  - `tableau-de-bord.md:66` dit que la table « n'est plus lue ».
  - `donnees.md:77` dit qu'on n'y lit « rien ».
  - Pourtant, l'entrée « Factures reçues à traiter » (`donnees-2.md:15`) lit `transmissions_pdp` de direction reçue.
- Non bloquant : N4.6 (`tableau-de-bord.donnees-2.md:88`) comptait les documents « par l'index des documents du client ». Il compte désormais par `factures_client_idx` seul, si bien que les devis d'une fiche ne sont peut-être plus comptés.

## 3. Section 9

- Elle compte 17 points : 7 « Question : », chacun avec « Option a, appliquée », et 10 « Trou : », chacun avec une proposition.
- Les 11 écarts déplacés sont posés à côté de leur geste ou de leur écran :
  - le catalogue N1 ;
  - le groupe N8/N9/N12e/A4 ;
  - N12o ;
  - C21b.1 ;
  - E11.1, deux fois ;
  - E12.6 ;
  - E22.9 ;
  - N26.1 ;
  - N9.8 ;
  - l'en-tête « Cette année ».
- Aucun vrai point de décision ne se cache parmi ces écarts.
- Q3 (`vitesse:89` face à la garde) est une vraie question, gardée comme question. Elle est acceptée.
- Défaut : **Q2 est présentée comme une question alors que la règle :31 la tranche** (voir le point 2). Son option (b), « attendre la page de l'abonnement du cabinet », cacherait au cabinet ce qui lui sert, ce que :31 interdit.

## 4. tables-proposees.json

- Les 19 entrées ont chacune une ligne de règle existante et un extrait mot pour mot.
- Chaque partie propriétaire existe dans `donnees/parties.json`.
- Aucune table entière n'est déjà dans `tables-par-partie.tsv`, `tables_techniques` ou `tables_retirees`.
- Les entrées de colonnes visent des tables existantes, avec le bon propriétaire.
- Trois tables sont aussi proposées par `factures.tables-proposees.json`, avec le même propriétaire : `preparations_modele_repete`, `attestations_assurance` et `attestations_assurance_etablissements`. Le doublon est déclaré.

Défauts non bloquants :

- `questions_pieces` est au niveau « Société » dans le JSON, mais au niveau « Lien (société cliente) » dans `tables-par-partie.tsv`.
- La raison de l'entrée `clients` dit encore que F15 passe par `factures_client_idx` et `devis_a_suivre_idx`. Or `donnees-2.md:51-52` le réfute et exige F15d, avec `factures_client_ouvertes_idx` et `devis_client_en_cours_idx`.
- La raison de `etats_preuve_facture` renvoie à « son point 3 » de factures. Il s'agit en réalité du point 2.
- L'essai T2 nomme les colonnes `debut_validite` et `fin_validite`, et non `valide_du` et `valide_au`. L'écart est déclaré.

## 5. Noms

- `noms.tsv` et « ### Noms partagés » donnent les 26 mêmes lignes, dans le même ordre : même nom, même sorte, même partie (comparaison par script).
- Partie propriétaire de chaque nom :
  - les cinq noms fournis (TableDeTotaux, RegistreDesTotaux, EtatDesTotaux, CompteursDesListes, SourceDeLAFaire) appartiennent bien aux lots de cette partie, L91, L92 et L29 ;
  - chaque nom pris a une partie propriétaire qui existe ;
  - `factures.noms.tsv` fournit bien DernieresVentes, FacturesAEncaisser, PreuvesEtVisasASuivre et les quatre `totaux_*` des ventes ;
  - `factures` prend TableDeTotaux à `tableau-de-bord`, et `charges` prend TvaDeLaPeriode à `societe/tva`.
- Aucun nom n'est inventé.
- Défaut non bloquant : SourceDeLAFaire est « fourni » ici, alors que l'introduction de `donnees.md` l'appelle « contrat de `commun/a-faire` ».
- Défaut non bloquant : `factures_a_encaisser_vendeur_idx` est encore dit « demandé », alors que `factures.donnees*.md` l'ajoute déjà.

## 6. Essai SQL (grappe jetable, port 55123)

- **Lancement** : le script du correcteur (`essai.sql`, copie identique vérifiée par `cmp`) a tourné dans `/dev/shm/pg-tableau-de-bord-verif-55123`, sous `postgres`, par `runuser`, avec `unshare --mount` pour un `/dev/null` privé.
- **Codes de sortie** : psql=0, arrêt=0, espace=0, effacement=0, dossier restant=0. Le dossier a bien disparu de `/dev/shm`.
- **Sortie** : 76 blocs, comme chez le correcteur, avec les mêmes codes et les mêmes titres. On compte 0 Seq Scan et 17 ERROR, les mêmes : ce sont des refus voulus par les contraintes et les déclencheurs.
- **Nœuds des plans** : ils sont identiques dans 75 blocs sur 76, nombres de lignes compris.
- **Seule différence, F15c** (non bloquant) :
  - `donnees-2.md:51` affirme que `factures_client_idx` « relit les 1 725 factures soldées de ces fiches (F15c : 1 781 tampons) ».
  - Chez moi, le planificateur ne prend pas `factures_client_idx`. Il lit les 1 606 factures ouvertes de l'établissement par `factures_tri_restant_du_idx` OU `factures_brouillons_vendeur_idx`, en 1 389 tampons. Le plan revendiqué n'est donc pas reproductible.
  - Chez le correcteur aussi, les nombres sont mal attribués. 1 725 est le « Rows Removed by Join Filter » de l'anti-jointure sur les **devis** (`d.client_id = c.id`). Les factures écartées par `factures_client_idx` sont « Rows Removed by Filter: 65 » par boucle, sur 26 boucles.
  - `donnees-2.md:52` (« par `devis_a_suivre_idx`, 65 à 420 lignes écartées (F15c, F15) ») inverse donc les deux nombres.
  - La conclusion tient quand même, par les tampons : F15d lit 123 tampons, contre 1 389 ou 1 781 pour F15c. Il faut l'index partiel.
- **Index dits « lus »** : j'ai vérifié 53 lignes des cinq fichiers qui citent à la fois un code d'essai et un index (`scripts/index_lus.py`). Chaque index présenté comme lu apparaît dans le plan du bloc cité. Les 8 lignes signalées par le script sont des index « demandés » lus dans le bloc b ou c, des contre-exemples (« sans lui », « jamais ») ou des listes. Aucune ne revendique à tort une lecture.

## 7. Fiches de tables

La partie n'a aucune table dans le découpage (`parties.json`, `tables: []`). Il n'y a donc ni fiche ni ligne « Modèle » à contrôler. J'ai contrôlé les tables proposées.

- **`reprises_totaux`** :
  - ce qui est en place : clé composée (`societe_id`, `etablissement_id`) vers `etablissements` (`societe_id`, `id`), contrôles `issue` et `ecart`, index (`etablissement_id`, `table_totaux`, `created_at DESC`), ajout seul par déclencheur, RLS ;
  - défaut non bloquant : `jour NOT NULL` ne convient pas aux totaux sans jour (`totaux_avoirs_ouverts`) ;
  - défaut non bloquant : le JSON dit `varchar(63)`, le SQL `text`.
- **`reprises_totaux_societe`** :
  - elle n'est pas essayée ;
  - défaut non bloquant : le contrôle `^totaux_` refuserait `place_documents` et `lignes_a_lettrer`, que `vitesse-et-tables-de-totaux.md:17-18` range parmi les totaux de la société ;
  - défaut non bloquant : un écart en centimes ne convient pas à la place des documents, comptée en octets.
- **`fins_exercice`** :
  - ce qui est en place : référence à `societes`, contrôle du dernier jour du mois et de l'origine, index (`societe_id`, `created_at DESC`), ajout seul, RLS, comme le veut `caisse-et-clotures.md:95` ;
  - défaut non bloquant : B21 lit « les deux dernières lignes ». Après un changement de la fin de l'exercice en cours, ces deux lignes décrivent le même exercice. Il faut lire par exercice distinct.
- Aucune décision n'est changée en silence dans ces fiches.

## 8. Relecture précédente (R01 à R25)

Corrections relues ligne par ligne dans les fichiers :

- **R01** : section 8, L91 et L92 (`tableau-de-bord.md:139` et suivantes).
- **R02** : TvaDeLaPeriode et CA3, avec le test d'une société à un et à deux établissements (`tableau-de-bord.md:127`).
- **R03** : entrées de l'« À faire » (`donnees-2.md:11-30`).
- **R04** : N14 du cabinet (`ecrans.md:46`, `ecrans-2.md:275`).
- **R05**, **R18** et **R25** : 0 avis, `regles.json` inchangé.
- **R06** : lignes vendeur et observateur (`donnees.md:33-34`), avec les trois tests (`tableau-de-bord.md:126`).
- **R07** : propriétaire sans la case (`donnees.md:10`), écart N9.8 (`ecrans-2.md:331`) et test (`tableau-de-bord.md:125`).
- **R08** : « Revente d'articles » dans les blocs (`donnees.md:18`, `:37`, `:110`) et les tests (`tableau-de-bord.md:125`).
- **R10** : lectures dans la portée (`tableau-de-bord.md:66`).
- **R11** : un index par entrée (`donnees-2.md:11-30`).
- **R12** : « Contrôle échoué » (`tableau-de-bord.md:47`), avec le test « message les jours 1 à 30, plus au 31e » (`donnees-2.md:98`, `:100`).
- **R13** : `fins_exercice`, `etablissements`, `regimes_tva_societe`.
- **R14** et **R15** : retenues et rupture.
- **R16** : tableau « Geste × rôle » P+, P−, AT, AS, R, V, O, C, de A1 à N14 (`ecrans.md:55-75`).
- **R17** : exercice au 30/06 et au 31/12, libellés et préférence (`donnees-2.md:96`).
- **R19** : options a.
- **R20** : chemin `en-cours/images-module-NN/<page>.html` et image `-clair-1280.webp` (`tableau-de-bord.md:40`), puis les pages écran par écran.
- **R21** : « Questions de votre comptable » (`donnees.md:47`).
- **R22** : `integrations-et-paiement-en-ligne.md:23` (`tableau-de-bord.md:152`).
- **R23** : C21b.1 (`ecrans.md:89`), avec le test « absente tant que la facture est due » (`tableau-de-bord.md:130`).
- **R24** : les trois totaux de « Honoraires » (`donnees.md:12`).

**R09 n'est pas corrigé** :

- Le point 6 demandé, « Tranché en attendant par `abonnements-formules.md:31` », est devenu la question 2, citée en `:27`, avec une option (b).
- Le reste de R09 est fait :
  - le test d'un établissement de cabinet sans aucune fonction est écrit (`tableau-de-bord.md:124`) ;
  - le compte d'un cabinet lié ne voit aucun bloc (`donnees.md:22`), tandis que la ligne des chiffres clés montre le propriétaire et le membre coché de l'établissement du cabinet (`donnees.md:20`).

## Hors défauts

Les décisions W29 (le propriétaire vend par défaut) et W30 (cabinet gratuit, commission de 0,20 € HT par paiement Stripe, paiement par lien au forfait) ne sont pas encore écrites dans les règles du disque. Elles ne sont donc pas comptées ici. Il faudra reprendre la partie une fois ces règles écrites. La question 2 et la ligne « cabinet » seront concernées par W30.
