# Tableau de bord de l'établissement · corrections, deuxième passe

Copies d'avant : `travail/tableau-de-bord-correction-2/avant/` (les sept fichiers `tableau-de-bord*` d'avant la passe). Scripts de la passe : `travail/tableau-de-bord-correction-2/gen/`. Fichiers écrits : `tableau-de-bord.md`, `tableau-de-bord.ecrans.md`, `tableau-de-bord.ecrans-2.md` (nouveau), `tableau-de-bord.donnees.md`, `tableau-de-bord.donnees-2.md` (nouveau), `tableau-de-bord.tables-proposees.json` (nouveau), `tableau-de-bord.noms.tsv` (nouveau), ce rapport. `tableau-de-bord.regles.json` n'a pas changé (comparé octet par octet à sa copie) : aucune règle réécrite, aucune ligne réaffectée.

## Tailles (`len(texte)`)

| Fichier | Avant | Après, brut | Après, assemblé (`parties/etablissement/`) |
|---|---|---|---|
| `tableau-de-bord.md` | 32 861 (assemblé 39 660) | 29 143 | 35 831 |
| `tableau-de-bord.ecrans.md` | 37 067 (assemblé 36 861) | 25 641 | 25 807 |
| `tableau-de-bord.ecrans-2.md` | — | 18 134 | 18 300 |
| `tableau-de-bord.donnees.md` | 26 610 | 23 238 | 23 457 |
| `tableau-de-bord.donnees-2.md` | — | 24 894 | 25 113 |

Toutes sous 36 000, règles recopiées entières.

## Sortie de l'assembleur

Avant : 3 problèmes (principal de 39 660 caractères, annexe des écrans au-dessus de la cible, « Noms partagés » absente) et 2 avis (communs ajoutés à « À lire aussi », texte qui les suivait).

Après (`python3 -I outils/assembler.py etablissement/tableau-de-bord`, sortie lue à l'écran, copie dans `travail/tableau-de-bord-correction-2/assembleur.sortie.txt`) : « 1 partie(s) assemblée(s) ; 25 problème(s) ; 0 avis », taille 35 551, code de sortie 1 ; après la reprise : mêmes 25 problèmes, 0 avis, taille 35 831, code de sortie 1 (copie remplacée dans `assembleur.sortie.txt`). Les 25 problèmes sont tous « nom absent de donnees/noms-partages.tsv » : `TableDeTotaux`, `EtatDesTotaux`, `CompteursDesListes`, `SourceDeLAFaire`, `TvaDeLaPeriode`, les neuf tables de totaux lues, `PreferencesDuTableauDeBord`, `AnonymiserLesFiches`, `FichesAAnonymiser`, `DernieresVentes`, `FacturesAEncaisser`, `PreuvesEtVisasASuivre`, `StockASurveiller`, `CaissesOuvertes`, `LignesDesAchatsValides`, `QuestionsDesPieces`, `GardeDesFonctions`. Ils sont demandés au point ouvert 17 et dans `tableau-de-bord.noms.tsv`.

## Points de la tâche

1. Taille : fait. Le tableau « Rôle × bloc » et le paragraphe d'un établissement sans « Revente d'articles » sont passés dans `donnees.md`. Le tableau « Geste × rôle » et ses trois puces (graphiques, TVA, isolation) sont passés dans `ecrans.md`. Les tests des périodes, des montants, des totaux, des lectures, de L91 et de L92 sont passés dans `donnees-2.md`. L'annexe des écrans est coupée à la frontière d'E3.8 (`ecrans-2.md`), celle des données à « Entrées » (`donnees-2.md`). Le principal nomme chaque annexe, et ce qu'elle porte, sur une ligne « Annexes : » à part, puis le JSON et le TSV. Comptes vérifiés par script après la coupe : 25 écrans, 552 boutons du relevé, 373 gestes dessinés hors du relevé (`gen/compter_boutons.py`).
2. Section 9 : fait. Il reste 17 points : 7 « Question : … », chacun avec « Option a, appliquée », et 10 « Trou : … », chacun avec « Proposition » (vérifié par script). Les 11 écarts de la maquette sont dans les annexes des écrans, sous la forme « Écart de la maquette : … ; le code suit … ; image à refaire accepter (protocole, point 8). », à côté de leur geste (catalogue : N1, N8 N9 N12e A4, N12o) ou de leur écran (C21b.1, E11.1 ×2, E12.6, E22.9, N26.1, N9.8, et l'en-tête pour la carte « Cette année », dessinée sur toutes les pages).
3. Tables proposées : fait, 8 entrées dans `tableau-de-bord.tables-proposees.json`, 19 après la reprise (voir « Reprise »). Quatre tables : `reprises_totaux` (Établissement, cette partie) ; `reprises_totaux_societe` (Société, cette partie, pour les totaux que `vitesse-et-tables-de-totaux.md:18` met hors de l'établissement) ; `fins_exercice` (Société, etablissement/clotures-de-caisse) ; `etats_preuve_facture` (Établissement, etablissement/factures). Quatre `colonne_seule` : `questions_pieces.etablissement_id`, `clients.anonymisation_refusee_le`, `remboursements_signales.echec_le`, `devis.uuid`. Chaque extrait a été vérifié mot pour mot dans sa ligne par script (`gen/tables_proposees.py`, assertion sur chaque ligne). Les colonnes suivent les squelettes de l'essai. Aucune fiche de table n'est écrite.
4. Noms partagés : fait. Une section « ### Noms partagés » de 26 lignes au format de l'assembleur, juste avant « ### Champs des écrans ». `tableau-de-bord.noms.tsv` a 26 lignes et les colonnes nom, sorte, signature, partie, lot, état, source : 5 noms fournis, « fixé » ; 21 noms pris, « demandé », dont les lecteurs et actions d'autres parties marqués « nom à confirmer ». Le lot n'est laissé vide que là où la partie propriétaire n'en donne pas un seul sûr (etablissement/clients, cabinet/ventes-et-achats). Seuls restent les problèmes « nom absent ».
5. Essai SQL du point ouvert 10 : fait sur une grappe PostgreSQL 18 jetable dans `/dev/shm/pg-tableau-de-bord-55113`, port 55113, binaires `/usr/lib/postgresql/18/bin` sous `postgres` par `runuser`. Comme `/dev/null` de la machine n'est pas inscriptible par `postgres`, un `/dev/null` privé, monté dans un espace de noms à part (`unshare --mount`), a été créé dans le dossier de la grappe. Celui de la machine n'a pas changé. Codes de sortie : psql 0, arrêt 0, espace 0, effacement 0 ; le dossier de `/dev/shm` est effacé (vérifié). Script `essai.sql`, sortie `essai.sortie.txt`, résumé `essai.resume.txt`, lancement `lancer-essai.sh`. Les résultats sont reportés dans `donnees.md` (colonne Index des tables lues) et dans `donnees-2.md` (« Index à demander et essai », Entrées, Champs). Erreurs que l'essai a montrées et que la passe corrige :
   - caisse ouverte : un total du jour ne dit pas l'heure du relevé. La lecture devient le dernier relevé de chaque vendeur, puis une vente ou un encaissement postérieur, sous la forme B05d : date comparée sans `coalesce`, cas sans relevé à part. Il faut `paiements_vendeur_idx`, à demander. La forme `coalesce` relit tout l'historique du vendeur (B05c), et `DISTINCT ON` aussi (B05b) ;
   - écart des prix : une jointure relit les 240 000 lignes de l'établissement (G09, contraire à `vitesse-et-tables-de-totaux.md:94`). La lecture se fait en deux temps, par `facture_achat_id = ANY` (G09b) ;
   - `totaux_a_encaisser` et `totaux_avoirs_ouverts` : leur unicité relit les lignes soldées (B10, B18). Deux index partiels non soldés sont à demander (B10c, B18b) ;
   - brouillons de facture : `factures_brouillons_idx` remplace `factures_statut_idx` (F02, F03). Lignes à encaisser d'un vendeur : `factures_a_encaisser_vendeur_idx`, à demander (B13d) ;
   - stock à surveiller : la requête doit répéter tout le prédicat de l'index, sinon elle lit 18 200 lignes (B16b) ;
   - demandes d'une personne : l'index de `cahier/2` relit les demandes closes (F13). Un partiel des demandes ouvertes est à demander (F13b) ;
   - facture rejetée ou non transmise : elle se lit sur `factures.etat_transmission` (F11). `transmissions_pdp` n'est plus lue et son index n'est plus demandé ; sa définition est gardée dans l'annexe ;
   - questions du comptable : l'index de la règle suffit, sans le lien, par le saut de PostgreSQL 18 (F08b, N15.5) ; l'index de plus n'est pas demandé ;
   - meilleurs produits : 108 700 lignes à l'ouverture (G05) ; le classement des dix premiers prend 0,65 à 1,3 s (G05b, G05c ; 0,65 et 0,84 s au dernier passage). Le problème n'est pas réglé ici : il est noté en trou (point 16).
6. Relecture précédente : voir le tableau ci-dessous. R05 relève de l'assembleur : l'en-tête `paths` des quatre annexes est ôté, et l'assembleur écrit le sien par domaine (`parties/etablissement/`, vérifié).
7. Tables de la partie : aucune dans le découpage, donc aucune fiche. Les tables proposées sont dans le JSON (point 3).
8. Assembleur : relancé jusqu'à ce qu'il ne reste que les problèmes « nom absent » (25). 0 avis.
9. Rapport : ce fichier. Le relecteur est appelé après son écriture.

## Les 28 anciens points ouverts

| Ancien | Où il est maintenant |
|---|---|
| 1 | écart, `ecrans.md`, E11.1 |
| 2 | section 8, L29 (la règle l'emporte sur `cahier/5`) |
| 3 | écart, `ecrans.md`, catalogue (N8, N9, N12e, A4) |
| 4 | écart, `ecrans.md`, catalogue (N12o, `api-et-webhooks.md:16`) |
| 5, 6, 12, 19, 22, 23, 28 | questions 1, 2, 3, 4, 5, 6, 7 |
| 7, 9, 10, 17, 24, 25, 27 | trous 8, 9, 10, 11, 12, 13, 14 |
| 8 | écart, `ecrans.md`, E12.6 |
| 11 | écart, `ecrans.md`, catalogue (N1) |
| 13 | section 8 (N7.5 en L29) |
| 14 | écart, `ecrans-2.md`, N26.1 |
| 15 | écart, en-tête de `ecrans.md` |
| 16 | section 8, L91 (`vitesse-et-tables-de-totaux.md:19` l'emporte) |
| 18 | en-tête de `ecrans.md` (373 gestes, au prochain passage de `outils/donnees_ecrans.py`) |
| 20 | écart, `ecrans.md`, E22.9 (et catalogue L1) |
| 21 | écarts, `ecrans.md` E11.1 et `ecrans-2.md` N9.8 |
| 26 | écart, `ecrans.md`, C21b.1 |
| nouveaux | trous 15 (tables et colonnes à demander), 16 (volume des meilleurs produits et clients), 17 (noms absents du registre) |

Chaque renvoi « point ouvert N » des cinq fichiers vise un point qui existe (vérifié par script, 0 renvoi invalide). Le point 2 cite maintenant `abonnements-formules.md:27` : le `:31` cité avant est devenu la ligne de la lecture des fonctions.

## Relecture R01 à R25

| Constat | Où il est corrigé maintenant |
|---|---|
| R01 (bloquant) | section 8 : L91, L92, L29 ; tests L91 et L92 dans `donnees-2.md`, « Tests des périodes… » ; trace des reprises en point 12 |
| R02 (bloquant) | « Geste × rôle » (`ecrans.md`), puce TVA ; question 6 ; tests TVA de la section 7 |
| R03 (bloquant) | `donnees-2.md`, « Entrées », chaque source avec son index et son essai, hors les factures reçues à traiter et la rétractation, nommées « non essayées » avec leur source |
| R04 (bloquant) | `ecrans.md`, catalogue, N14 et N12 ; 552 recompté |
| R05 | en-têtes ôtés des annexes ; l'assembleur les écrit |
| R06 | `donnees.md`, « Rôle × bloc » ; section 7, « Factures à encaisser » |
| R07 | « Geste × rôle » ; écarts E11.1 et N9.8 ; section 7 |
| R08 | `donnees.md`, « Rôle × bloc » et « Blocs » ; question 5 ; section 7 |
| R09 | question 2, citation corrigée en `abonnements-formules.md:27` |
| R10 | section 4, « Tables d'autres parties » ; `donnees.md`, tables lues |
| R11 | chaque index est nommé et essayé (`donnees-2.md`, « Index à demander et essai »), hors ceux de la ligne « Non essayés » ; les « à demander » restants sont des index proposés avec leur résultat |
| R12 | section 3 (états) ; trou 12 (`reprises_totaux`, `EtatDesTotaux`) ; JSON |
| R13 | `donnees.md`, tables lues ; trou 13 (`fins_exercice`) ; JSON |
| R14 | `donnees.md`, « Blocs » ; `donnees-2.md`, « Champs » (B14) |
| R15 | `donnees-2.md`, « Champs » (B15, B16, B17) |
| R16 | « Geste × rôle », dans `ecrans.md` ; la section 5 y renvoie |
| R17 | `donnees-2.md`, « Tests des périodes… » |
| R18 | « À lire aussi » : quinze communs, chacun ajouté avec sa parenthèse ; 0 avis de l'assembleur |
| R19 | section 9 : option a ou proposition pour chacun des 17 points (script) |
| R20 | section 3 ; annexes des écrans (dossiers, pages, images) |
| R21 | `donnees.md`, « Fonction × bloc » ; section 7, N15.5 |
| R22 | question 4 ; `donnees.md`, tables lues ; `ecrans.md`, E23.9 |
| R23 | écarts E22.9 et C21b.1 ; « Geste × rôle » |
| R24 | `donnees.md`, « Blocs », ligne « Honoraires » |
| R25 | `tableau-de-bord.regles.json`, inchangé |

## Rien ne se perd

Un script a comparé les lignes d'avant à celles d'après. 137 lignes d'avant ne se retrouvent pas telles quelles : chacune a été déplacée avec un renvoi renuméroté, complétée par un résultat de l'essai, ou rangée selon le tableau des anciens points. Aucune n'a été ôtée sans destination. La définition de `transmissions_pdp_a_suivre_idx` reste dans l'annexe, avec la raison pour laquelle l'index n'est plus demandé.

## À signaler

- `outils/assembler.py`, lancé sans partie, prend comme partie tout fichier `sortie/*/*.md` qui ne finit pas par `.relecture.md`, `.corrections.md` ou une annexe. Le rapport `tableau-de-bord.corrections-2.md`, que la tâche demande, serait donc pris pour une partie. L'outil n'est pas touché ici.
- Le disque reste presque plein (11 Go libres à la reprise) ; seuls de petits fichiers ont été écrits.

## Reprise

La passe a repris après une pause. Le travail du premier correcteur a été vérifié contre `travail/tableau-de-bord-correction-2/avant-origine/`, puis complété. Copies des fichiers d'avant la reprise : `travail/tableau-de-bord-correction-2/verif/avant-reprise/`. Scripts de vérification et d'écriture : `travail/tableau-de-bord-correction-2/verif/`.

### Vérifications contre `avant-origine/`

- `avant/` est identique à `avant-origine/`. `tableau-de-bord.regles.json`, `.relecture.md`, `.relecture.json` et `.corrections.md` sont identiques à leur copie : aucune règle réécrite, aucune ligne réaffectée.
- Lignes (`verif/perte.py`, `verif/perte.txt`) : 138 lignes d'origine ne se retrouvent pas telles quelles, dont 41 à moins de 0,7 de ressemblance ; chacune a été retrouvée, déplacée ou complétée.
- Jetons (`verif/jetons.py`) : de l'origine, chaque `code`, chaque « citation », chaque `fichier.md:N` et chaque nombre a été cherché dans les fichiers actuels. Il en manque onze tels quels, tous retrouvés sous une autre forme :
  - `abonnements-formules.md:31` est devenu `:27` (R09) ;
  - « la fiche s'anonymisera une fois sa facture due réglée » et « une fois la facture réglée » sont reformulés dans l'écart de la carte « À anonymiser » (`ecrans.md`) ;
  - les définitions d'index d'origine (`devis_a_suivre_idx`, `factures_statut_idx`, `factures_vendeur_idx`, `lignes_achat`) sont reprises par leur nom exact et leur essai dans `donnees*.md`. `factures_statut_idx` n'est plus lu (« jamais `factures_statut_idx` », F02, F03) ;
  - « en rupture » est dans le bloc et dans l'index du stock à surveiller (B16, B17).
- Citations (`verif/citations.py`) : les 193 renvois écrits en entier, `fichier.md:N`, des cinq fichiers visent 93 lignes des règles d'aujourd'hui, aucune vide ni hors du fichier ; les renvois courts (`:N` après un fichier nommé) n'ont pas été vérifiés par le script. Les citations de la TVA cachée (`abonnements-formules.md:44`), des graphiques (`:24`), de l'abonnement du cabinet (`:27`), des fonctions (`:55`) et des entrées du paiement par lien (`tableau-de-bord.md:58`) ont été relues sur leur ligne.
- Les index d'etablissement/factures que lit la partie (`factures_liste_idx`, `factures_vendeur_idx`, `factures_brouillons_idx`, `factures_brouillons_vendeur_idx`, `factures_a_encaisser_idx`, `factures_tri_transmission_idx`, `factures_tri_restant_du_idx`, `factures_client_idx`, `bordereaux_detaxe_a_viser_idx`) sont toujours dans `factures*.md`.
- Écarts : 11, tous sous la forme demandée. Section 9 : 7 « Question : », chacune avec « Option a, appliquée », et 10 « Trou : », chacun avec « Proposition » (vérifié par script).

### Essai SQL refait

L'essai a été relancé sur une grappe PostgreSQL 18 jetable : `/dev/shm/pg-tableau-de-bord-55113`, port 55113, sous `postgres` par `runuser`. Codes de sortie dans `essai.codes.txt` : psql 0, arrêt 0, espace 0, effacement 0. Le dossier de `/dev/shm` est effacé, et aucun autre dossier de `/dev/shm` n'a été touché. Le premier passage est gardé dans `verif/premier/`.

Résultat : 76 lectures, aucun parcours complet (Seq Scan), 17 refus attendus (17 lignes `ERROR`, chacune annoncée). Hors F10, F15 et les lectures nouvelles, les plans sont ceux du premier passage, aux temps près.

- F10 ne mesurait rien : les bordereaux s'arrêtaient avant la fenêtre lue, et la lecture des annulations n'était jamais exécutée. Le jeu de données porte maintenant 36 000 bordereaux, dont 1 800 annulés, et des visas.
  - Lus par `NOT EXISTS`, la base relit les 5 253 visas et les 279 annulations de l'établissement (F10, à éviter).
  - Cherchés pour chaque bordereau de la fenêtre (F10b, `LATERAL … LIMIT 1`), la lecture passe : 124 bordereaux, 502 tampons, 0,31 ms. Reporté dans `donnees.md` et `donnees-2.md`.
- F15 écartait 420 lignes de `devis_a_suivre_idx`. Le jeu porte maintenant 26 fiches à l'anonymisation refusée, avec 1 680 factures soldées et des devis.
  - Sans index par client (F15c), la base relit 1 725 factures et écarte 65 devis : 1 781 tampons.
  - Avec les index proposés `factures_client_ouvertes_idx` et `devis_client_en_cours_idx`, lus par une jointure (F15b), elle rend les 1 307 factures ouvertes de l'établissement.
  - Cherchés pour chaque fiche (F15d), la lecture passe : 123 tampons.
  - Les deux index sont demandés à etablissement/factures et etablissement/devis (`donnees-2.md`). La ligne de `devis_a_suivre_idx` garde F04 et dit ce qu'il écarte pour l'anonymisation.
- Sources sans table (point ouvert 14), essayées sur les squelettes des tables proposées, avec leur sécurité au niveau des lignes (partie 4 ter de l'essai) :
  - T1, taxe de séjour : 2 lignes, 2 tampons ;
  - T2, attestation d'assurance : 8 désignations de l'établissement (48 016 dans la base), puis l'attestation par sa clé, 27 tampons ;
  - T3, dépôts de garantie lus par les dépôts ouverts joints aux contrats : 19 499 contrats relus, à éviter. T3b, par la date de clôture copiée et `depots_garantie_a_rendre_idx` : 19 dépôts, 77 tampons ;
  - T4, modèles répétés à revoir : 50 lignes sur 72 000, 51 tampons ;
  - T5, dépôts-vente échus : 50 lignes sur 20 000, 43 tampons ;
  - huit refus de plus dans la partie 5 : clés composées vers un autre établissement ou une autre société, montants, solde, raison, somme due.
- Temps du dernier passage, reportés à côté des premiers (« selon le passage ») :
  - G05 : 137 ms ;
  - G05b, G05c : 0,65 et 0,84 s (contre 0,65 à 1,3 s au premier passage) ;
  - G09b : 25 ms ;
  - G09c : 1,5 ms.

### Tables proposées : 19 entrées

Le point ouvert 14 n'avait pas d'entrée dans le JSON. Dix entrées ont été ajoutées par `verif/ajout_tables.py`, une onzième par `verif/ajout_tables_2.py` ; les huit anciennes sont gardées, et chacun des deux scripts vérifie, pour chacune des 19, que l'extrait est dans sa ligne d'aujourd'hui et que la partie existe dans `donnees/parties.json`. Aucune fiche n'a été écrite.

| Entrée | Partie | Niveau | Règle |
|---|---|---|---|
| `periodes_taxe_sejour` | etablissement/taxe-de-sejour | Établissement | `hebergement-chantiers-location.md:44` |
| `reversements_taxe_sejour` | etablissement/taxe-de-sejour | Établissement | `:47` |
| `attestations_assurance` | societe/identite | Société | `:92` |
| `attestations_assurance_etablissements` | societe/identite | Établissement | `:92` |
| `contrats_location` | etablissement/contrats-de-location | Établissement | `:113` |
| `depots_garantie`, avec `contrat_clos_le` | etablissement/contrats-de-location | Établissement | `:102` |
| `preparations_modele_repete` (déjà proposée par etablissement/factures : les colonnes et l'index lus ici) | etablissement/factures | Établissement | `tableau-de-bord.md:22` |
| `contrats_depot` | etablissement/livre-de-police | Établissement | `livre-de-police-et-occasion.md:82` |
| `rachats.nature`, colonne seule | etablissement/livre-de-police | Établissement | `livre-de-police-et-occasion.md:82` |
| `oppositions_retenue`, non lue ici (le geste tient `totaux_a_encaisser`) | etablissement/chantiers | Établissement | `hebergement-chantiers-location.md:99` |
| `devis.retractation_recue_le` et la pièce, colonne seule, non essayée | etablissement/devis | Établissement | `devis.md:56` |

Le principal (section 4 et point 14) et `donnees-2.md` (« Entrées », « Index à demander et essai », tests des lectures) les nomment avec leurs index : `periodes_taxe_sejour_a_suivre_idx`, `depots_garantie_a_rendre_idx`, `preparations_modele_repete_a_revoir_idx`, `contrats_depot_a_echeance_idx`.

Doubles avec `factures.tables-proposees.json` (etablissement/factures) :
- `attestations_assurance` et `attestations_assurance_etablissements` : le propriétaire et les noms de colonnes (`valide_du`, `valide_au`, unique (societe_id, attestation_assurance_id, etablissement_id), index (etablissement_id, attestation_assurance_id)) sont maintenant ceux de factures. societe/identite est le propriétaire, car la description d'etablissement/attestations-d-assurance dans `parties.json` dit que la société les dépose dans son « Identité ». L'essai T2 a gardé les noms `debut_validite` et `fin_validite`, et ce que T2 lit ne change pas.
- `preparations_modele_repete` : mêmes noms de colonnes, avec `periode_debut` et `periode_fin` ajoutées, et les deux unicités partielles de factures. L'essai T4 avait posé une unicité complète, plus stricte, que la lecture de l'« À faire » n'utilise pas.
- Chacune de ces trois tables reste proposée deux fois : la fusion des tables le dira.

Entrées non essayées, nommées dans `donnees-2.md` (ligne « Non essayés ») :
- factures reçues à traiter : `transmissions_pdp` de direction reçue, index de sa partie, avec L40 ;
- rétractation : `devis`, `factures.devis_id` et la colonne proposée, avec L25 ;
- `reversements_taxe_sejour`, `oppositions_retenue` et `rachats.nature`, qui ne sont pas lues ici.
Le principal le dit en section 4 et au point 10.

### Décisions de l'éditeur pas encore dans les règles (W29, W30)

Les règles sur le disque disent encore « Je vends moi-même ici » (`comptes-et-equipe.md:33`). Elles disent aussi que « Paiement par lien » est une fonction payante et que le cabinet a son abonnement à part (`abonnements-formules.md:26`, `:27`). Cette passe n'applique donc ni W29 (le propriétaire vend par défaut) ni W30 (cabinet gratuit, commission de 0,20 € HT par paiement par Stripe, paiement par lien au forfait). Une fois ces règles écrites, il faudra reprendre :

- W29 :
  - section 3, E11.1 et ses états ;
  - section 6, chaque rôle « avec et sans » la case ;
  - section 7, propriétaire sans la case ;
  - `ecrans.md` : légende P+ et P− de « Geste × rôle », états et écart d'E11.1 ;
  - `ecrans-2.md` : écart de N9.8 ;
  - `donnees.md` : raccourcis, « Rôle × bloc » (deux lignes du propriétaire, ligne de l'établissement d'un cabinet, « Je facture moi-même ici ») et la ligne `affectations` ;
  - les tests liés.
- W30 :
  - `donnees.md`, « Fonction × bloc », ligne « Paiement par lien » : les entrées ne dépendraient plus d'une fonction prise ;
  - question 2 : l'abonnement du cabinet ;
  - « Rôle × bloc » : l'établissement d'un cabinet ;
  - `ecrans.md` : « Geste × rôle », puce des graphiques (« hors cabinet, point ouvert 2 ») ; E23.9, états des entrées du paiement par lien ;
  - les tests de la garde des fonctions.
  - La commission de 0,20 € HT, affichée dans l'espace de l'éditeur, ne touche pas ce tableau de bord.
