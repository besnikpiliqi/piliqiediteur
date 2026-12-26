# Tableau de bord de l'établissement · corrections, deuxième passe

Copies d'avant : `travail/tableau-de-bord-correction-2/avant/` (les sept fichiers `tableau-de-bord*` d'avant la passe). Scripts de la passe : `travail/tableau-de-bord-correction-2/gen/`. Fichiers écrits : `tableau-de-bord.md`, `tableau-de-bord.ecrans.md`, `tableau-de-bord.ecrans-2.md` (nouveau), `tableau-de-bord.donnees.md`, `tableau-de-bord.donnees-2.md` (nouveau), `tableau-de-bord.tables-proposees.json` (nouveau), `tableau-de-bord.noms.tsv` (nouveau), ce rapport. `tableau-de-bord.regles.json` n'a pas changé (comparé octet par octet à sa copie) : aucune règle réécrite, aucune ligne réaffectée.

## Tailles (`len(texte)`)

| Fichier | Avant | Après, brut | Après, assemblé (`parties/etablissement/`) |
|---|---|---|---|
| `tableau-de-bord.md` | 32 861 (assemblé 39 660) | 28 863 | 35 551 |
| `tableau-de-bord.ecrans.md` | 37 067 (assemblé 36 861) | 25 641 | 25 807 |
| `tableau-de-bord.ecrans-2.md` | — | 18 134 | 18 300 |
| `tableau-de-bord.donnees.md` | 26 610 | 22 636 | 22 855 |
| `tableau-de-bord.donnees-2.md` | — | 19 921 | 20 140 |

Toutes sous 36 000, règles recopiées entières.

## Sortie de l'assembleur

Avant : 3 problèmes (principal de 39 660 caractères, annexe des écrans au-dessus de la cible, « Noms partagés » absente) et 2 avis (communs ajoutés à « À lire aussi », texte qui les suivait).

Après (`python3 -I outils/assembler.py etablissement/tableau-de-bord`, sortie lue à l'écran, copie dans `travail/tableau-de-bord-correction-2/assembleur.sortie.txt`) : « 1 partie(s) assemblée(s) ; 25 problème(s) ; 0 avis », taille 35 551, code de sortie 1. Les 25 problèmes sont tous « nom absent de donnees/noms-partages.tsv » : `TableDeTotaux`, `EtatDesTotaux`, `CompteursDesListes`, `SourceDeLAFaire`, `TvaDeLaPeriode`, les neuf tables de totaux lues, `PreferencesDuTableauDeBord`, `AnonymiserLesFiches`, `FichesAAnonymiser`, `DernieresVentes`, `FacturesAEncaisser`, `PreuvesEtVisasASuivre`, `StockASurveiller`, `CaissesOuvertes`, `LignesDesAchatsValides`, `QuestionsDesPieces`, `GardeDesFonctions`. Ils sont demandés au point ouvert 17 et dans `tableau-de-bord.noms.tsv`.

## Points de la tâche

1. Taille : fait. Le tableau « Rôle × bloc » et le paragraphe d'un établissement sans « Revente d'articles » sont passés dans `donnees.md`. Le tableau « Geste × rôle » et ses trois puces (graphiques, TVA, isolation) sont passés dans `ecrans.md`. Les tests des périodes, des montants, des totaux, des lectures, de L91 et de L92 sont passés dans `donnees-2.md`. L'annexe des écrans est coupée à la frontière d'E3.8 (`ecrans-2.md`), celle des données à « Entrées » (`donnees-2.md`). Le principal nomme chaque annexe, et ce qu'elle porte, sur une ligne « Annexes : » à part, puis le JSON et le TSV. Comptes vérifiés par script après la coupe : 25 écrans, 552 boutons du relevé, 373 gestes dessinés hors du relevé (`gen/compter_boutons.py`).
2. Section 9 : fait. Il reste 17 points : 7 « Question : … », chacun avec « Option a, appliquée », et 10 « Trou : … », chacun avec « Proposition » (vérifié par script). Les 11 écarts de la maquette sont dans les annexes des écrans, sous la forme « Écart de la maquette : … ; le code suit … ; image à refaire accepter (protocole, point 8). », à côté de leur geste (catalogue : N1, N8 N9 N12e A4, N12o) ou de leur écran (C21b.1, E11.1 ×2, E12.6, E22.9, N26.1, N9.8, et l'en-tête pour la carte « Cette année », dessinée sur toutes les pages).
3. Tables proposées : fait, 8 entrées dans `tableau-de-bord.tables-proposees.json`. Quatre tables : `reprises_totaux` (Établissement, cette partie) ; `reprises_totaux_societe` (Société, cette partie, pour les totaux que `vitesse-et-tables-de-totaux.md:18` met hors de l'établissement) ; `fins_exercice` (Société, etablissement/clotures-de-caisse) ; `etats_preuve_facture` (Établissement, etablissement/factures). Quatre `colonne_seule` : `questions_pieces.etablissement_id`, `clients.anonymisation_refusee_le`, `remboursements_signales.echec_le`, `devis.uuid`. Chaque extrait a été vérifié mot pour mot dans sa ligne par script (`gen/tables_proposees.py`, assertion sur chaque ligne). Les colonnes suivent les squelettes de l'essai. Aucune fiche de table n'est écrite.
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
   - meilleurs produits : 108 700 lignes à l'ouverture (G05) ; le classement des dix premiers prend 0,65 à 1,3 s (G05b, G05c). Le problème n'est pas réglé ici : il est noté en trou (point 16).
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
| R03 (bloquant) | `donnees-2.md`, « Entrées », chaque source avec son index et son essai |
| R04 (bloquant) | `ecrans.md`, catalogue, N14 et N12 ; 552 recompté |
| R05 | en-têtes ôtés des annexes ; l'assembleur les écrit |
| R06 | `donnees.md`, « Rôle × bloc » ; section 7, « Factures à encaisser » |
| R07 | « Geste × rôle » ; écarts E11.1 et N9.8 ; section 7 |
| R08 | `donnees.md`, « Rôle × bloc » et « Blocs » ; question 5 ; section 7 |
| R09 | question 2, citation corrigée en `abonnements-formules.md:27` |
| R10 | section 4, « Tables d'autres parties » ; `donnees.md`, tables lues |
| R11 | chaque index est nommé et essayé (`donnees-2.md`, « Index à demander et essai ») ; les « à demander » restants sont des index proposés avec leur résultat |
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
- Le disque reste presque plein (1,7 Go libres) ; seuls de petits fichiers ont été écrits.
