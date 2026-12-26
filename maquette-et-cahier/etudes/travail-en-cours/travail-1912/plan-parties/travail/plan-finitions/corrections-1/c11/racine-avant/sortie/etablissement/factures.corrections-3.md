# Factures · etablissement · troisième passe de corrections

Chaque point de la tâche et chaque défaut du vérificateur, fait ou non, comment, et sa preuve. Copies d'avant cette passe : `travail/factures-correction-2/avant-tour-3/` (tous les fichiers de la partie, l'essai et ses lanceurs) ; fichiers d'origine : `avant-origine/`. Scripts de cette passe, dans `travail/factures-correction-2/tour-3/` : `patch_essai.py` (essai du SQL), `comparer_cahier2.py` (comparaison avec cahier/2), `editer_principal.py`, `editer_principal_2.py`, `editer_ecrans.py`, `editer_donnees.py`, `editer_donnees_4.py`, `editer_suite.py`. Retouches faites par de courts appels Python, chacune vérifiée par son compte d'occurrences : le nom de l'unique du client comptoir dans `factures.donnees-3.md` (celui de cahier/2, sans nom inventé) ; six citations de la liste des écarts de `factures.donnees-4.md` (`lettre_mission_id`, `facture_remplacee_id`, verrou de `visas_detaxe_garde`, travaux d'urgence et certification, numérotation, preuves) ; `factures.noms.tsv` ; `factures.corrections-2.md` ; la phrase des dossiers de tests de la section 7 du principal.

## 1. Taille

Fait. Mesures de l'assembleur (`len()` de Python sur les fichiers assemblés de `parties/etablissement/`, dernier passage) :

| Fichier | Avant | Après |
|---|---|---|
| `factures.md` assemblé | 35 963 | 35 440 |
| `factures.ecrans.md` | 19 840 | 22 905 |
| `factures.ecrans-2.md` | 29 748 | 29 926 |
| `factures.donnees.md` | 32 714 | 33 194 |
| `factures.donnees-2.md` | 32 953 | 33 903 |
| `factures.donnees-3.md` | 31 825 | 33 099 |
| `factures.donnees-4.md` | 14 001 | 24 450 |

Le principal a gagné deux points de section 9 et deux noms, et garde 560 caractères de marge sous 36 000 (les règles qu'il recopie vont encore changer). Déplacé, chaque fois avec un renvoi, sans rien perdre : le détail de « Paiement par lien » et la puce cahier/5 L83 dans `factures.ecrans.md`, « Fonctions et forfait » ; les avertissements sans blocage de l'émission dans « Créer Facture » de `factures.ecrans.md` ; la liste des lots qui ajoutent des gestes dans « Gestes ajoutés par d'autres lots » de `factures.ecrans.md` ; la puce d'accès aux gestes de vente réduite à un renvoi vers la section 5 et « Droits » de `factures.ecrans.md`, qui portent chacun de ses faits ; ôtés comme doublons : la phrase « Rien n'existe… tout s'écrit neuf » (mot pour mot dans `factures.donnees-4.md`) et la liste des dossiers de tests (dans `factures.donnees-4.md` et `factures.ecrans-2.md`) ; liste des écrans de « Écrans en bref » resserrée.

## 2. Points ouverts (section 9) et écarts

Fait. Section 9 : 23 points, 19 « Trou : » (1 à 11, 15 à 21, 23) et 4 « Question : » (12, 13, 14, 22), chacun avec sa proposition ou son option a appliquée ; aucune autre forme (vérifié par `grep`). Nouveaux : 22 (onglets des modèles répétés, défaut B3) et 23 (client comptoir et `totaux_clients_jour`, conséquence de B1 : appliqué dans l'essai, à tester en Pest sur `AjouterAuxTotauxDesVentes`, que le contrôle de la nuit suit aussi). Douze écarts de la maquette, à côté de leur écran dans `factures.ecrans-2.md`, sous la forme demandée ; ceux de N26.5 et de N6.13 nomment leurs pages et renvoient au point 22.

## 3. Tables proposées

Inchangé : `factures.tables-proposees.json`, 12 tables et 4 colonnes seules. Revérifié en lecture seule contre les règles actuelles : chaque extrait trouvé mot pour mot dans sa ligne, chaque partie propriétaire dans `parties.json`, aucune table nouvelle déjà au découpage, chaque table d'une colonne seule connue : 0 problème.

## 4. Noms partagés

Fait. « Noms partagés » : 54 noms (22 fournis, 32 pris), avant « Champs des écrans ». Ajoutés : `TvaDeLaPeriode` · lecture · pris à societe/tva et `fuseau_du_territoire` · fonction de la base · pris à commun/tables-de-la-base (défaut N5). `factures.noms.tsv` : 48 lignes ; `factures_honoraires_de_la_mission` passe à `(p_dossier uuid, p_apres uuid DEFAULT NULL)`, pages de 25 ; `TvaDeLaPeriode` (societe/tva, L35, « demandé », signature à confirmer par societe/tva, comme dans les demandes de etablissement/tableau-de-bord et societe/charges) et `fuseau_du_territoire` (commun/tables-de-la-base, « demandé », `(text) RETURNS text`) ajoutés. Le registre `donnees/noms-partages.tsv` n'est pas touché.

## 5. Essai SQL

Fait, sur une grappe neuve en mémoire : `tour-3/lancer.sh` (initdb dans `/dev/shm/pg-factures-55112`, port 55112, sous l'utilisateur postgres par runuser, `/dev/null` privé, arrêt et effacement par piège). Sortie du lanceur : « psql=0 », « arrêt de la grappe=0 », « code de l'essai=0 ; effacement du dossier=0 ; dossier encore présent=non ». `tour-3/essai-factures.sortie.txt` : « === Essais : tous passés === », 85 refus attendus (81 avant), 117 vérifications réussies (104 avant), 18 plans sans tri (17 avant), aucune ligne `ERROR`. Trois passages : le premier a échoué (`factures_restant_du_calcule` : un refus placé avant la facture 2 avait pris une valeur d'identité, refus déplacé après la suppression de la facture 4), le deuxième aussi (plan des honoraires avec un nœud `Sort`, fonction refaite par pages), le troisième a tout passé. Les corrections de texte qui ont suivi ne changent aucun SQL : l'essai n'a pas été relancé.

Ce que l'essai a ajouté, reporté dans les fiches (`factures.donnees.md`, `factures.donnees-2.md`, `factures.donnees-3.md`, `factures.donnees-4.md`) : client comptoir en fiche (`factures_client_requis`, `factures_client_d_une_facture` sur `client_nom`, soins au client comptoir permis, `factures_client_fk` entre établissements) ; `factures_periode_de_l_operation` en `<` ; `factures_honoraires_de_la_mission` par pages de 25 sur 20 000 factures émises au client d'un second dossier, le premier dossier n'en lisant que sa seule facture, plan sur `factures_client_idx` sans tri ; `PreuvesEtVisasASuivre` sur 1 500 visas et 100 annulations, sans tri ni parcours de table (`essai.plan_sans_parcours`) ; `totaux_clients_jour` rempli sans le client comptoir et vérifié sans aucune de ses lignes (ce qui ne prouve pas l'exclusion par l'action : test Pest demandé dans la fiche).

Comparaison colonne par colonne avec cahier/2 : `tour-3/comparaison-cahier2.txt`, complétée à la main pour une contrainte de même nom dont l'expression change (`lignes_facture_marge_d_un_objet`), reportée dans « Écarts avec cahier/2 » de `factures.donnees-4.md` (défaut N4).

## 6. Relectures précédentes

`factures.relecture.md` (F01 à F18), relue point par point contre les fichiers actuels : F01, tailles sous 36 000 et annexes acceptées ; F02, lectures d'un cabinet par les fonctions de la base (`factures.donnees.md`, `factures.donnees-3.md`) ; F03, `facture_remplacee_id` hors du compte (`factures.donnees-3.md`) ; F04, aucun déclencheur n'écrit le compte (`factures.donnees.md`) ; F05, `factures_chercher_par_nom` (`factures.donnees-3.md`) ; F06, `factures_acompte_d_un_devis_ou_d_une_lettre` (fiche `factures`) ; F07, « Je facture moi-même ici » (section 5) ; F08, aucune liste « Points ouverts » dans les annexes ; F09, `totaux_pieces_jour` et `totaux_a_encaisser` dans « Tables écrites » ; F10, tableaux de colonnes des fiches de totaux ; F11, écart N6.14 ; F12, `factures_brouillons_idx` ; F13, jeton de E1 ; F14, écart de la phrase de l'acompte ; F15, aucun prix de l'abonnement recopié (le 0,20 € HT du point 21 est la décision relayée de l'éditeur, pas une règle recopiée) ; F16, suppression d'un brouillon en section 5, K1 et H1 dans les familles ; F17, `getRouteKeyName()` et `$hidden` ; F18, sept index `factures_vendeur_tri_*`. Chacun reste corrigé, rien n'est défait. `factures.corrections.md` : ses points sont repris par `factures.corrections-2.md`, sections 2 et 6, toujours exactes.

## 7. Fiches de tables

Fait : les 13 tables de la partie ont chacune une seule fiche « ### <table> » et sa ligne « - Modèle : » ; l'assembleur ne relève aucun problème de fiche.

## 8. Assembleur

`python3 -I outils/assembler.py etablissement/factures`, sortie à l'écran gardée dans `tour-3/assemblage-5.txt` ; l'écran étant coupé à 4 000 caractères, la porte partagée a été copiée aussitôt (`tour-3/porte-assemblage-5.txt`), ses 4 000 premiers caractères identiques à l'écran (`cmp`). Résultat : « 1 partie(s) assemblée(s) ; 47 problème(s) ; 1 avis », code 1. Les 47 problèmes sont tous « nom absent de donnees/noms-partages.tsv », chacun pour un nom de `factures.noms.tsv` (vérifié par script : aucun nom signalé hors de `factures.noms.tsv` ; le seul nom de `factures.noms.tsv` non signalé, `factures_chercher_par_nom`, est déjà au registre). L'avis : « paths du fichier remplacés par ceux du découpage ».

## 9. Défauts du vérificateur

| Défaut | État | Comment et où |
|---|---|---|
| B1 client comptoir rendu par un `client_id` nul | corrigé | `client_id` vise la fiche du client comptoir pour un ticket anonyme ; nul seulement pour une vente sans fiche nominative (`factures_client_requis`) ; `factures_client_d_une_facture` exige `client_nom` d'un document émis ; `factures_garde_emission` permet les soins au client comptoir (fiche `factures`) ; libellés de la liste et du champ Client, « Client comptoir » réservé au ticket (`factures.donnees-3.md`) ; `clients.est_comptoir` lu ; essai et tests ; conséquence : section 9, point 23 |
| B2 `factures_periode_de_l_operation` en `<=` | corrigé | revenu à `<` de cahier/2 (`documents-de-vente.md:40`) ; tests : début égal à la fin refusé, la veille acceptée (fiche, essai) |
| B3 onglets cachés derrière `ecrans.md:36` | corrigé | section 9, point 22 (Question, option a : onglets aux deux largeurs) ; écarts N26.5 et N6.13 et test en navigateur y renvoient ; détail de « Paiement par lien » déplacé dans `factures.ecrans.md`, « Fonctions et forfait » ; marge du principal portée à 560 caractères |
| N1 fenêtre « Séjour » | corrigé | `factures.ecrans.md` : « fenêtre « Séjour » N8.2 de etablissement/caisse », comme C6 |
| N2 propriétaire des attestations | corrigé | `factures.donnees-3.md` : societe/identite les dépose, etablissement/attestations-d-assurance les lit |
| N3 forfait et « Devis en ligne » | corrigé | « Fonctions et forfait » : la caisse et les factures sont dans le forfait (`abonnements-formules.md`:20) ; « Devis en ligne » garde l'envoi du devis, geste de etablissement/devis, qu'aucun bouton d'ici ne fait ; `factures.donnees-3.md` corrigé |
| N4 écarts avec cahier/2 incomplets | corrigé | liste complète, table par table, chaque groupe avec sa règle (colonnes ajoutées de `factures` et de `lignes_facture`, `devise`, défauts changés, `nature_document = 'facture'`, colonnes du bordereau), `lignes_facture_marge_d_un_objet` changée sous le même nom comprise : `factures.donnees-4.md`, « Écarts avec cahier/2 » ; renvoi depuis `factures.donnees.md` |
| N5 `NoterUnePreuve` et noms | corrigé | remplacé par `AjouterPreuveOperationAction` (section 9, point 2 ; `factures.donnees-2.md`) ; `TvaDeLaPeriode`, `fuseau_du_territoire` ajoutés ; phrase des noms de `factures.donnees.md` récrite (actions internes hors de « Noms partagés ») |
| N6 visa et annulation écartés | prouvé | essai sur 1 500 visas et 100 annulations : plan par l'index et les deux uniques, aucun bordereau visé ou annulé rendu (`factures.donnees-2.md`) |
| N7 honoraires triés en mémoire | corrigé | fonction par pages de 25 après l'uuid de la dernière facture vue ; plan `Index Scan using factures_client_idx`, sans tri, sur 20 000 factures du client d'un dossier (`factures.donnees-3.md`, `factures.noms.tsv`) |
| N8 colonnes de W1 | corrigé | ligne W1 refaite depuis les `$fillable` de `Facture` et `LigneFacture`, `description` et `prix_unitaire_ht_millioniemes` compris |
| N9 rapport `corrections-2` | corrigé | titre « deuxième passe de corrections », renvoi à `avant-origine/`, section 9 « Changements de fond de cette passe, non relevés plus haut » (`retenue_creditee`, montants de ligne vides en brouillon, ancien point 15 inversé, colonnes de W1) |

## 10. Pour l'orchestrateur

- Lancé sans argument, l'assembleur prendrait `factures.corrections-2.md` et `factures.corrections-3.md` pour des parties : son filtre n'écarte que `.relecture.md` et `.corrections.md`.
- `abonnements-formules.md`:26 fait encore de « Paiement par lien » une fonction et `comptes-et-equipe.md` porte encore « Je vends moi-même ici » : le plan suit les règles en vigueur (section 9, point 21) jusqu'à leur changement.
