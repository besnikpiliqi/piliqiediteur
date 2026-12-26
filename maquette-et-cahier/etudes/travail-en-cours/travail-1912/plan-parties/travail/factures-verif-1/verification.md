# Vérification indépendante · etablissement/factures · tour 1

Fichiers vérifiés : `sortie/etablissement/factures*` (principal, `.ecrans.md`, `.ecrans-2.md`, `.donnees.md` à `.donnees-4.md`, `.regles.json`, `.noms.tsv`, `.tables-proposees.json`), comparés aux copies d'origine de `travail/factures-correction-2/avant-origine/` et à cahier/2. Rapport du correcteur : `factures.corrections-2.md`. Tout ce qui suit est relu sur les fichiers, sans se fier au rapport.

Écritures : mes fichiers sont tous dans ce dossier. Hors de lui, seulement ce que permet la tâche : le lancement de `outils/assembler.py`, qui a écrit ses sorties ordinaires (`parties/etablissement/factures*`, `donnees/porte-assemblage.txt`), et la grappe jetable `/dev/shm/pg-factures-verif-55122`, effacée à la fin.

Résultat : trois défauts bloquants (fiche `factures` et section 9), neuf non bloquants. `ok` : faux.

## 1. Assemblage

- `python3 -I outils/assembler.py etablissement/factures` : « 1 partie(s) assemblée(s) ; 45 problème(s) ; 1 avis », code 1 (sortie d'écran : `assemblage.txt` ; sortie entière, sans la coupe à 4 000 caractères, par une copie de l'assembleur qui écrit dans ce dossier : `assemblage-complet.txt`).
- Les 45 problèmes sont tous « nom absent de donnees/noms-partages.tsv », et chacun de ces noms est dans `factures.noms.tsv`. L'avis porte sur des chemins remplacés. Aucun autre problème.
- Tailles assemblées (caractères) : `factures.md` 35 963 ; `.ecrans.md` 19 840 ; `.ecrans-2.md` 29 748 ; `.donnees.md` 32 714 ; `.donnees-2.md` 32 953 ; `.donnees-3.md` 31 825 ; `.donnees-4.md` 14 001. Toutes ≤ 36 000 ; le principal n'a plus que 37 caractères de marge : toute correction qui l'allonge doit en retirer autant.

## 2. Rien de perdu (avant et après)

Comparaison ligne par ligne puis segment par segment (`comparer.py`, `segments.py`, `lignes-changees.txt`, `segments-manquants.txt`), puis chaque fait déplacé retrouvé.

- Colonnes : toutes les colonnes des fiches d'origine sont là ; `factures` gagne `retenue_creditee` et les colonnes proposées `chantier_id`, `numero_situation`, `preparation_modele_repete_id`.
- Écrans et boutons : chaque écran et chaque bouton d'origine sont dans `factures.ecrans.md` (familles G1 à E4) ou `factures.ecrans-2.md` (47 écrans, leurs boutons, écarts et tests en navigateur).
- Points ouverts : les 14 points de l'ancienne section 9 et les 17 de l'ancien `donnees-3` sont retrouvés (section 9, écarts à côté de leur écran, ou réglés par une règle relue : ancien 12 par `abonnements-formules.md:31` et `:55` ; ancien 13 par `hebergement-chantiers-location.md:88`, limites d'essai 999,99 € et 1 000,00 €).
- Tests, droits, code repris, tâche du mois (`abonnements.md:92`) : présents (`donnees-4`, `ecrans-2`, `donnees-3`).
- Fait perdu : « la caisse et les factures sont dans le forfait » (origine `factures.md:76`). Précisions retirées sans effet sur une décision : renvoi `:31` de la phrase de la garde dans l'établissement d'un cabinet, « (essai de la relecture, C11) », liste des dépendances de `lettres_mission`.
- Changements de fond que le rapport ne cite pas :
  - `retenue_creditee` et `factures_retenue_bornee` (au lieu de `factures_retenue_payee_bornee`) : option (a) de la nouvelle question 12, laissée à décider par l'origine ;
  - `lignes_facture` : montants et `chiffre_affaires_ht` vides dans un brouillon, `lignes_facture_montants_ensemble`, calcul « à l'émission » (`documents-de-vente.md:121`) au lieu de « à l'enregistrement », `factures_garde_emission` qui refuse une ligne non calculée (listé dans les écarts avec cahier/2) ;
  - ancien point 15 (preuves lues hors de l'établissement) : recommandation inversée (maintenant point 14, option a : aucune lecture) ;
  - visas de détaxe : régularisation au visa dans la table proposée `regularisations_detaxe` (`territoires-et-ventes-hors-de-france.md:106`), remboursement par etablissement/paiements (`paiements-et-avoirs.md:66`) : conforme aux règles ;
  - W1 (Créer) : `description` et `prix_unitaire_ht` ne sont plus nommés parmi les colonnes écrites.

## 3. Section 9 et écarts de la maquette

- 21 points ; chacun commence par « Trou : » (1 à 11, 15 à 21) ou « Question : » (12 à 14).
- Les douze écarts (E12.6, E4.10, E8.3, E9.5, F6.7, F7.7, N26.5, N6.13, N6.14, N7.4, N7.5, N7.7) sont à côté de leur écran dans `factures.ecrans-2.md`. Règles citées relues et qui appuient l'écart : `ecrans.md:35` (N7.5) ; `documents-de-vente.md:25`, `:121` (E4.10, E8.3, E9.5) ; `:117`, `:118` (N6.14) ; `:105` (F7.7, N7.4, N7.7) ; `:109` (F6.7) ; `paiements-et-avoirs.md:28`, `:31` (E12.6).
- Point de décision caché (bloquant B3) : l'écart de N26.5 et N6.13 (`factures.ecrans-2.md:183`, `:194`) ajoute les onglets Tous, Actifs, Suspendus, Arrêtés à la liste de l'ordinateur en citant `ecrans.md:36`, qui dit seulement qu'au téléphone une liste s'affiche en cartes. `documents-de-vente.md:117` à `:119` donnent les états d'un modèle, pas d'onglets. C'était le point 7 de l'origine, avec sa « Recommandation (a) ».
- Point 21 : la décision de l'éditeur relayée dans la demande (paiement par lien au forfait, 0,20 € HT par transaction) est un « Trou », le plan suivant les règles en vigueur (`abonnements-formules.md:26`, `:31`) jusqu'à leur changement : conforme à l'interdiction de réécrire une règle.

## 4. Tables proposées

16 entrées. Chaque extrait est mot pour mot à sa ligne de règle ; chaque partie propriétaire existe dans `donnees/parties.json` ; aucune table nouvelle n'est déjà dans `donnees/tables-par-partie.tsv`. Les quatre entrées `colonne_seule` visent `factures` et `lignes_facture`, de cette partie. Recouvrements avec etablissement/tableau-de-bord : `preparations_modele_repete` (même propriétaire), `attestations_assurance` et `attestations_assurance_etablissements` (societe/identite des deux côtés).

## 5. Noms partagés

- Section : 52 noms (22 fournis, 30 pris). `factures.noms.tsv` : 46 noms, tous dans la section ; les 6 autres noms pris sont au registre, même propriétaire (`CompterFacture`, `RegistreAEncaisser`, `CompterPiece`, `RegistreDesTotaux`, `verrouiller_lien_du_cabinet`, `compte_dans_la_place`). Même liste des deux côtés ; chaque propriétaire existe ; chaque nom fourni est tenu par une fiche ou une section de la partie.
- Des fichiers vers la section (tous les noms entre accents graves de `factures*.md`, hors relecture et rapports) :
  - `NoterUnePreuve` : `factures.donnees.md:19` le dit dans « Noms partagés » et dans `factures.noms.tsv` ; il n'est dans aucun des deux. Il double peut-être `AjouterPreuveOperationAction`, gardé du code actuel sur la même ligne ;
  - `TvaDeLaPeriode` (`factures.md:153`, lecteur de `regularisations_detaxe`), nom de societe/tva d'après `tableau-de-bord.noms.tsv` et `charges.noms.tsv`, et `fuseau_du_territoire` (`factures.donnees.md:18`, fonction commune comme `jour_de_l_etablissement`) : employés, absents des noms pris ;
  - les autres noms trouvés sont internes à la partie (`AnnulerEtRefaire`, modèles, classes du code repris) ou des noms du cadre (`BelongsToEtablissement`, `EtablissementScope`).

## 6. Essai SQL

- Script du correcteur (`travail/factures-correction-2/essai-factures.sql`) relancé tel quel sur ma grappe PostgreSQL 18 jetable `/dev/shm/pg-factures-verif-55122`, port 55122, sous `postgres` par `runuser` (`lancer.sh`, `dans-l-espace.sh`).
- Codes : psql 0 ; arrêt de la grappe 0 ; effacement du dossier 0 ; dossier encore présent : non. Sortie : `essai-factures.sortie-verif.txt`.
- Même sortie que celle du correcteur, une fois ôtés durées, coûts, nombres estimés de lignes et uuid : « === Essais : tous passés === », 81 « REFUS ATTENDU », 104 « OK », 17 plans « sans tri », aucune erreur.
- Du script au plan : une seconde passe sur une copie (`essai-factures-avec-plans.sql`) dont `essai.plan` imprime le plan jugé montre, pour chacun des 17 index dits lus, le nœud `Index Only Scan` (ou `Backward`) sur cet index et aucun nœud `Sort` (`plans-verifies.txt`). Les plans imprimés et le journal (`auto-explain-extrait.txt`) montrent aussi `factures_brouillons_idx`, `factures_numero_unique`, `factures_nature_idx`, `factures_statut_idx`, `factures_tri_client_idx`, `factures_client_idx`, `factures_jour_idx`, `factures_recherche_trgm_idx` et les index des tables de totaux.
- De la fiche au plan : chaque index qu'une fiche dit lu, essayé ou relevé est dans un plan, sauf `totaux_ventes_taux_jour_nature_idx`, que la fiche ne dit pas essayé (l'« essayé » de sa ligne porte sur l'unique). Deux affirmations que l'essai ne montre pas : « visa et annulation écartés par leurs uniques » (fiche `bordereaux_detaxe`) alors que le plan de `PreuvesEtVisasASuivre` parcourt `visas_detaxe` et `annulations_bordereau_detaxe` en entier (tables presque vides) ; et `factures_honoraires_de_la_mission`, liste de l'onglet « Mission », triée en mémoire (`Sort Key: f.date_emission DESC, f.id DESC`) après `factures_client_idx`.
- Le journal du serveur (274 Mo) a été copié sur le disque le temps d'en tirer l'extrait, puis effacé.

## 7. Fiches, colonne par colonne

Comparaison des types, des nuls, des défauts et des longueurs (`diff_types.py`, `diff-types.txt`) pour `factures`, `lignes_facture`, `preuves_operation`, `bordereaux_detaxe`, `sequences_documents`, `visas_detaxe`, `annulations_preuve_operation`, `annulations_bordereau_detaxe`, puis relecture des règles.

- `factures` : les 47 colonnes de cahier/2 sont là, hors `devise` (écart listé) ; clés composées, unicités limitées à l'établissement, RLS, index des écrans et « Modèle » conformes. Deux décisions changées sans le dire :
  - B1, client comptoir : cahier/2 a `client_id` non nul et un client comptoir qui est une fiche (`clients.est_comptoir`, unique par établissement) ; `catalogue.md:61` à `:64` (il « ne s'archive jamais », « n'apparaît ni dans la liste des clients ni dans leurs sélecteurs ») et `comptabilite.md:62` (« `411` du client (ou du client comptoir) ») le traitent en fiche. La fiche du plan rend `client_id` nul « pour un ticket » et lit « Client comptoir » sur un `client_id` nul (`factures.donnees-3.md:117`, `:162`), sans le mettre dans les écarts ni en section 9 ;
  - B2, période de l'opération : `factures_periode_de_l_operation` passe du `<` de cahier/2 à `<=`, alors que `documents-de-vente.md:40` ne donne une période que « pour une prestation de plusieurs jours » ; absent de la liste des écarts (déjà ainsi dans l'origine).
  - Écarts non listés, appuyés ou sans effet sur une règle : `client_nom` ≤ 255 au lieu de 150, codes postaux ≤ 20 au lieu de 10, `client_etabli_en_france` par défaut vrai au lieu de nul, `cree_par` non nul.
- `lignes_facture` : montants vides dans un brouillon (listé, appuyé par `documents-de-vente.md:121`) ; `prix_unitaire_ht_millioniemes` au lieu de `prix_unitaire_ht` (appuyé par `prix-et-tva.md:94`, non listé) ; `base_marge` et `part_hors_marge` au lieu de `montant_marge`.
- `preuves_operation` : 18 types conformes à `territoires-et-ventes-hors-de-france.md:92` à `:94` ; `date_document` non nul appuyé par `:95` ; `note_par` non nul ; contrainte renommée `preuves_operation_emetteur_requis` (cahier/2 : `_emetteur_ecrit`). Non listés.
- `bordereaux_detaxe` : `facture_id` remplacé par `tickets_bordereau_detaxe`, total figé, trois jours, numéro unique (dit dans la fiche, appuyé par `:103`) ; délai du visa (`:105`) ; seuil de 100 € seulement averti : conforme.
- `sequences_documents` : (série, année) sans `prefixe` (listé) ; « Modèle » en `BelongsToEtablissement` au lieu de « sans scope » (cahier/2) : conforme au protocole, point 2, mais non listé.
- `visas_detaxe`, `annulations_*` : auteurs non nuls ; `annulee_par` au lieu de `note_par` pour l'annulation d'un bordereau. Non listés.

## 8. Relecture précédente (F01 à F18)

Tous corrigés ou rangés : F01 (annexes numérotées acceptées par l'assembleur, vu à l'étape 1) ; F02 (lectures récrites, fonctions `SECURITY DEFINER` après `verrouiller_lien_du_cabinet`, tests d'un cabinet lié avec `dblink`, preuves rangées au point 14) ; F03 et F04 (compte des factures à societe/fonctions-et-options par `CompterFacture`) ; F05 (`factures_chercher_par_nom`, essayée) ; F06 (`lettre_mission_id`) ; F07 (droits de l'établissement d'un cabinet) ; F08 (une seule liste en section 9) ; F09 (`totaux_a_encaisser`, `totaux_pieces_jour`) ; F10 (colonnes des tables de totaux, sans `uuid`) ; F11 (écart N6.14) ; F12 (index des brouillons, essayés) ; F13 (jeton de E1) ; F14 (écart de la phrase sur l'acompte) ; F15 (aucun prix recopié) ; F16 (lignes des droits) ; F17 (`getRouteKeyName()`, `$hidden`) ; F18 (sept index des tris d'un vendeur, essayés sans tri). Aucun point laissé.

## Défauts

Bloquants :

- B1 · `factures.donnees.md` (fiche `factures`, ligne `client_id`), `factures.donnees-3.md:117`, `:162` : client comptoir rendu par un `client_id` nul, contre cahier/2 (`client_id` non nul, `clients.est_comptoir`) et `catalogue.md:61` à `:64`, `comptabilite.md:62`, sans écart ni point ouvert. Attendu : `client_id` vers la fiche du client comptoir de l'établissement (etablissement/clients), nul seulement pour une vente `sans_fiche_nominative` ; `factures_client_d_une_facture`, le libellé de la liste, l'essai et les tests suivent ; ou, si le plan veut garder le nul, une « Question : » en section 9 avec la ligne de cahier/2 et des règles, et l'écart listé.
- B2 · `factures.donnees.md` (fiche `factures`, `factures_periode_de_l_operation`) : `<=` au lieu du `<` de cahier/2, contre `documents-de-vente.md:40`, non listé. Attendu : `date_operation_debut < date_operation_fin`, avec l'essai et les tests à la limite (début = fin refusé, veille de la fin acceptée).
- B3 · `factures.ecrans-2.md:183`, `:194` : choix des onglets de la liste de l'ordinateur caché dans un écart qui cite `ecrans.md:36`. Attendu : un point « Trou : » ou « Question : » en section 9 (option a : les onglets aux deux largeurs), les deux écarts renvoyant à ce point. Le principal n'ayant que 37 caractères de marge, porter dans `factures.ecrans.md` le détail de la puce « Paiement par lien » de `factures.md:48` (messages, cas du cabinet) et n'y laisser qu'un renvoi.

Non bloquants :

1. `factures.ecrans.md:19` : « fenêtre « Séjour » de etablissement/hebergement », partie absente de `donnees/parties.json` ; N8.2 est à etablissement/caisse (`donnees/ecrans-par-partie.tsv`). Le rapport dit toutes les occurrences remplacées. Attendu : etablissement/caisse.
2. `factures.donnees-3.md:77` : etablissement/attestations-d-assurance donnée pour les tables d'attestations, que la section 9, point 8, et `factures.tables-proposees.json` mettent à societe/identite. Attendu : societe/identite (etablissement/attestations-d-assurance comme lectrice).
3. `factures.md:48` : « la caisse et les factures sont dans le forfait » perdu ; et « Aucun autre bouton de la partie ne dépend d'une fonction » contre `factures.donnees-3.md:34`, qui fait lire « Devis en ligne » par la garde pour l'envoi du devis d'origine. Attendu : rétablir la phrase (dans l'annexe des écrans, vu la taille du principal) et nommer « Devis en ligne ».
4. `factures.donnees.md:20` : liste « Écarts avec cahier/2 » incomplète (`client_nom` ≤ 255, codes postaux ≤ 20, `client_etabli_en_france` vrai par défaut, auteurs non nuls, `date_document` non nul, `prix_unitaire_ht_millioniemes`, `base_marge` et `part_hors_marge`, `annulee_par`, contraintes renommées, « Modèle » de `sequences_documents` en `BelongsToEtablissement`). Attendu : les ajouter, chacun avec sa règle quand il en a une.
5. `factures.donnees.md:19`, `factures.md` « Noms partagés », `factures.noms.tsv` : `NoterUnePreuve` dit partagé mais absent des deux listes, et peut-être doublon de `AjouterPreuveOperationAction` ; `TvaDeLaPeriode` (societe/tva) et `fuseau_du_territoire` employés sans être des noms pris. Attendu : un seul nom pour l'ajout d'une preuve, et les listes complétées ou la phrase corrigée.
6. `factures.donnees-2.md` (fiche `bordereaux_detaxe`) : « visa et annulation écartés par leurs uniques » non montré par l'essai. Attendu : remplir `visas_detaxe` et `annulations_bordereau_detaxe` dans l'essai pour relever le plan, ou retirer l'affirmation.
7. `factures.donnees-3.md` (`factures_honoraires_de_la_mission`) : liste de l'onglet « Mission » triée en mémoire. Attendu : un plan lu dans l'ordre de `factures_client_idx`, ou dire pourquoi le tri reste en mémoire.
8. `factures.ecrans.md` (W1) : `description` et `prix_unitaire_ht` ne sont plus nommés parmi les colonnes écrites à « Créer », alors que la fiche de `lignes_facture` les garde. Attendu : les rétablir dans W1.
9. `factures.corrections-2.md` : ne signale pas `retenue_creditee` et `factures_retenue_bornee`, les montants de ligne vides en brouillon, l'inversion de l'ancien point 15, la liste de W1 ; son titre dit « corrections du tour 1 » et il renvoie à `avant/`. Attendu : les ajouter, renvoyer à `avant-origine/`.
