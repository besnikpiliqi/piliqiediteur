# Charges · deuxième passe de corrections

Copies d'avant : `travail/charges-correction-2/avant/` (principal, règles, cinq annexes, relecture, corrections). Fichiers changés : `charges.md`, `charges.regles.json` (sous-titre seul), `charges.ecrans.md`, `charges.donnees.md`, `charges.donnees-2.md`, `charges.donnees-3.md`, `charges.donnees-4.md`. Fichiers nouveaux : `charges.ecrans-2.md`, `charges.noms.tsv`, `charges.tables-proposees.json`, ce compte rendu.

## Défauts du vérificateur

Premier lancement de l'assembleur, avant tout changement : code 1, trois problèmes, deux avis.

| Défaut | Fait | Comment | Preuve |
|---|---|---|---|
| Principal de 40 037 caractères, au-delà de la limite | fait | Sous-titre du premier groupe de règles réduit à « Charges » (mêmes 89 ids, même ordre, vérifié par `cmp`) ; sections 1, 3, 4, 8 et 9 resserrées, leur détail gardé dans `charges.donnees-3.md` (« Détail des sections 1 et 8 », « Détail des points ouverts ») ; droits (§5), code existant (§6) et tests (§7) déplacés en annexe des écrans | 35 941 caractères assemblés |
| Annexe `ecrans` de 38 318, au-delà de la cible | fait | Partagée en deux : `charges.ecrans.md` (vues, place, droits, gestes, écarts) et `charges.ecrans-2.md` (écrans un par un, code existant, tests) | 22 739 et 23 202 |
| « ### Noms partagés » absente | fait | Sous-section ajoutée en §4, avant « ### Champs des écrans », 15 lignes au format exact | l'assembleur n'en signale plus que les noms absents du registre |
| Avis : `paths` remplacés | fait | En-tête du fichier principal aligné sur le découpage | 0 avis |
| Avis : « À lire aussi » complété | fait | Les trois communs ajoutés dans la source | 0 avis |

Dernier lancement : `python3 -I outils/assembler.py societe/charges`, code 1, « 12 problème(s) ; 0 avis », tous « nom absent de donnees/noms-partages.tsv » pour les 12 noms de `charges.noms.tsv` (sortie gardée : `travail/charges-correction-2/assembleur-final.txt`).

## Tailles (texte assemblé, `len`)

| Fichier | Avant | Après |
|---|---|---|
| `charges.md` | 40 037 | 35 941 |
| `charges.ecrans.md` | 38 318 | 22 739 |
| `charges.ecrans-2.md` | — | 23 202 |
| `charges.donnees.md` | 29 502 | 30 265 |
| `charges.donnees-2.md` | 34 244 | 30 593 |
| `charges.donnees-3.md` | 27 525 | 30 197 |
| `charges.donnees-4.md` | 22 118 | 29 720 |

Les règles recopiées (28 341 caractères dans la section 2) ne sont pas raccourcies. Les en-têtes YAML des annexes et les phrases « mêmes `paths` » sont retirés : l'assembleur les écrit.

## Étapes de la tâche

1. Taille : fait (ci-dessus). Le principal nomme `charges.ecrans.md`, `charges.ecrans-2.md`, `charges.donnees.md`, `charges.donnees-2.md`, `charges.donnees-3.md`, `charges.donnees-4.md` et dit ce que chacune porte. Répétitions retirées avec un renvoi : les vues et la place des documents de `charges.donnees-3.md` ne gardent que les données et renvoient à `charges.ecrans.md`.
2. Section 9 : ne restent que 8 lignes « Question : N. … » (option a appliquée) et 11 lignes « Trou : N. … » (avec proposition) ; le numéro sert aux renvois des annexes. Écarts de la maquette écrits à côté de leur bouton, dans la forme demandée :
   - O11 (`charges.ecrans.md`) : boutons des types désactivés pour le comptable (F14.9, aussi dans F17.12) ; le code suit `charges-et-tva.md:31` ; `cahier/2` (S154) et le test de L34 cèdent.
   - L3 : la page relie « Télécharger » à « Télécharger les documents » ; le code suit `charges-et-tva.md:89`.
   - H1 : aucune image de la zone « La pièce » d'une charge déjà enregistrée ; le code suit `place-des-documents.md:19` et `charges-et-tva.md:29`.
   - E10.1 (`charges.ecrans-2.md`) : case « Véhicule utilitaire (100 %) » pour toute la pièce (pages ajouter-une-charge de E10.1, E10.2, C10.2, F10.8, F10.13 et leurs copies F20.2, F20b.1) et case « Fournisseur établi hors de France » (F10.8, F10.9, F10.13 et leurs copies F20b.1), constatées dans les pages de `en-cours/images-module-10`, `-20` et `-20b` (hors pages « départ ») ; le code suit `charges-et-tva.md:35` et `:63`.
3. Tables proposées : `charges.tables-proposees.json`, 7 entrées, chaque extrait vérifié par script (`extrait in ligne`) sur sa ligne de `.claude/rules/` : `baremes_kilometriques` (Site, `societe/charges`, `outillage.md:60`), `types_de_charge_piliqi` (Site, `societe/charges`, `comptabilite.md:49`), `tva_collectee_des_cadeaux` (Société, `societe/charges`, `charges-et-tva.md:73`), `factures_recues` (Société, `societe/facture-electronique`, `facture-electronique.md:50`), `ecritures_de_la_societe` (Société, `societe/ecritures`, `comptabilite.md:26`), `prorata_deduction` (Société, `societe/credit-de-tva-et-prorata`, `prorata-et-credit-de-tva.md:21`), colonne seule `users.dirigeant_non_salarie` (`societe/comptes`, `comptabilite.md:49`). Aucune n'est déjà dans `tables-par-partie.tsv`, sauf `users` (colonne seule). Aucune fiche n'est écrite pour elles ; `charges.donnees-4.md` dit ce que chacune change ici.
4. Noms partagés : 15 lignes en §4 ; `charges.noms.tsv` (en-tête et 12 lignes, 7 colonnes) : 3 fournis « fixé » (`ImporterEnChargeAction` L40, `EnvoyerDesFichiersEnControleAction` L34, `charges_a_valider_des_liens_du_cabinet` L34), 9 pris « demandé » (`retirer_de_la_place`, `FonctionPrise`, `ReglerLesTypesHabituelsAction`, `TvaDeLaPeriode`, `GenererLesEcritures`, `CreerUneImmobilisationAction`, `JetonDeDemande`, `EcrireAuJournalAudit`, `AvertirParLaCloche`). Les 3 noms déjà au registre (`verrouiller_lien_du_cabinet`, `lien_actif_du_cabinet_pour_les_charges`, `compte_dans_la_place`) ne sont pas repris dans le fichier. `donnees/noms-partages.tsv` n'est pas touché.
5. Essai SQL : refait sur une grappe neuve en mémoire (voir plus bas).
6. Relecture précédente : chaque point plus bas.
7. Fiches : huit tables, une fiche chacune, titrée « ### <table> », avec sa ligne « Modèle » (l'assembleur ne signale ni fiche manquante, ni double, ni modèle absent).
8. Assembleur : relancé jusqu'aux seuls « nom absent ».

## Essai SQL

- Script : `travail/charges-correction-2/essai-charges-2.sql` (3 200 lignes), tiré de l'essai corrigé de la passe d'avant et de trois blocs (`essai/bloc-a-fonction-trajet.sql`, `essai/bloc-b-essai-k19.sql`, `essai/bloc-c-index-lus.sql`) ; sortie : `travail/charges-correction-2/essai-charges-2.sortie.txt`.
- Grappe PostgreSQL 18 jetable dans `/dev/shm/charges-correction-2-pg`, port 55111, sous l'utilisateur `postgres` ; codes de sortie : psql 0, arrêt 0, effacement du dossier 0 (dossier absent ensuite).
- 102 essais réussis (100 avant, plus K19 à K19d) ; 0 ligne au contrôle de l'isolation ; 0 nom de plus de 63 octets.
- Reporté dans les fiches :
  - `trajet_d_une_charge_du_lien(lien, compte, charge)` et ses trois politiques `*_lecture_par_le_lien_fn` (`charges.donnees-2.md`, lectures du cabinet ; `charges.donnees-4.md`, fiches des trois tables) : le cabinet voit le trajet, le véhicule, la carte grise et les kilomètres hors de PILIQI de son année, jamais le cumul des autres trajets (D3 en partie réglé).
  - Erreur corrigée : la fiche disait le tableau type × mois lu « sur l'index seul » de `charges_du_mois_idx` ; l'essai X2 montre deux parcours de `charges_etablissement_mois_idx` réunis, lignes lues dans la table (`charges.donnees.md`, `charges.donnees-3.md`).
  - Erreur corrigée : les « noms déjà écrits » du champ Fournisseur cherchés par `LIKE` ne prennent dans l'index que `societe_id` (fonction `textlike` non « leakproof » sous la sécurité au niveau des lignes, essai X9) ; la recherche se fait par intervalle, qui prend `charges_fournisseur_cle_idx` en entier (essai X10, mêmes 75 noms).
  - Tri « actifs d'abord » des véhicules : `ORDER BY remplace_le DESC, id DESC`, lu à rebours sur `vehicules_personnels_compte_idx` (essai X14).
  - Index lus de la liste du mois, des vues, du compteur, des notes de frais, des doublons, des pièces et des trajets : essais X1, X3 à X8, X11 à X13.

## Relecture précédente (CH-R01 à CH-R13)

| N° | Fait | Comment |
|---|---|---|
| CH-R01 | corrigé | L'assembleur admet maintenant les annexes `-N` ; chaque annexe est nommée dans le principal et reçoit ses `paths` de l'assembleur (en-têtes retirés des sources). |
| CH-R02 | corrigé (gardé) | Colonnes des gestes : celles des fiches ; E2, E4, E6 corrigés en plus (écritures et immobilisation, ci-dessous). |
| CH-R03 | corrigé (gardé) | Contexte du cabinet et de l'expert-comptable déclaré dans les règles communes ; la ligne manquante de `isolation-cabinets.md` est la question 7 (D13). |
| CH-R04 | corrigé (gardé) | Verrou du lien dans `charges.donnees-4.md` ; noms au registre, pris à `societe/cabinet-comptable` ; politiques et clé de la case : trou 9 (D3). |
| CH-R05 | corrigé (gardé) | Fiches des trois tables des indemnités ; barème : trou 1 (`baremes_kilometriques`, proposée). |
| CH-R06 | corrigé | Fonctions de la place nommées : `compte_dans_la_place` (registre) et `retirer_de_la_place` (demandée) ; H1 ajouté aux dépôts contrôlés dans `charges.ecrans.md`. |
| CH-R07 | écarté (gardé) | `abonnements-formules.md:31`, `cabinets.md:101` : la phrase reste. |
| CH-R08 | corrigé | L'action d'envoi porte maintenant son nom, `EnvoyerDesFichiersEnControleAction`, fourni à `societe/fournisseurs`. |
| CH-R09 | corrigé (gardé) | Lectures citées ; tables d'autres parties déplacées dans `charges.donnees-4.md`, avec `taux_tva_territoires`, `regimes_tva_societe` et `versions_des_regles` ajoutées. |
| CH-R10 | corrigé (gardé) | La marque reste seule en section 2. |
| CH-R11 | corrigé (gardé) | Aucun nom de formule dans les fichiers (recherche faite). |
| CH-R12 | corrigé | Les anciens points 3 et 5 disparaissent : leurs renvois vivent dans les fiches et dans le détail de `charges.donnees-3.md`. |
| CH-R13 | corrigé | Les points D à soumettre sont les questions 3 à 8 ; le détail de `charges.donnees-3.md` donne la correspondance de chaque point D. |

## Anciens points de la section 9

| Point | Rangé | Où |
|---|---|---|
| 1 | question 1 | détail dans `charges.donnees-3.md` |
| 2 | écart de la maquette | geste O11 |
| 3 | renvoi retiré | D14 (trou 1), D15 (noms partagés) |
| 4 | réglé | fiches ; détail dans `charges.donnees-3.md`, « Réglés dans les fiches » |
| 5 | réglé | règles communes (deux auteurs) |
| 6 | réglé | section 8 |
| 7 | question 2 | détail dans `charges.donnees-3.md` |
| 8 | renvoi retiré | D16, noms partagés |
| 9 | réglé | gestes L8, L9 ; détail dans `charges.donnees-3.md` |
| 10 | trou 11 | détail dans `charges.donnees-3.md` |
| 11 | écart de la maquette | geste H1 |
| 12 | trou 4 | D4, `factures_recues` proposée |
| 13 | réglé | section 8 (créée en L34) |
| 14 | renvoi retiré | correspondance des points D |

Points D : D1 trou 10 ; D2 réglé en section 8 ; D3 trou 9 ; D4 trou 4 ; D5 réglé ; D6, D9, D10, D12, D13, D17 questions 3 à 8 ; D8 réglé dans les fiches, avec l'écart de la maquette de E10.1 ; D14 trou 1, mis à jour avec `outillage.md:60` ; D15 et D16 réglés par les noms partagés.

## Autres corrections trouvées pendant cette passe

- E2, E4, E6 disaient les écritures faites par `commun/ecritures-comptables`, commun de lecture, alors que le découpage range les écritures générées de la société à `societe/ecritures` : `GenererLesEcritures` de `societe/ecritures`, dans la transaction de la validation (`comptabilite.md:26`, `:49`) ; la table manque (trou 5).
- E2, E4 n'écrivaient pas la fiche d'immobilisation d'une ligne cochée (`charges-et-tva.md:38`) : `CreerUneImmobilisationAction` de `societe/immobilisations`.
- La TVA collectée des cadeaux d'une charge déjà validée (`charges-et-tva.md:73`) n'avait aucune place : trou 3.
- La liste datée des types de PILIQI et de leur compte (`charges-et-tva.md:32`, `comptabilite.md:49`) n'avait pas de table : trou 2.
- La note de frais d'un « dirigeant non salarié » (`comptabilite.md:49`) n'avait pas de colonne : trou 6.
- La ligne « mixte » applique un prorata sans table : trou 7.
- Le nom de la fonction `compte_dans_la_place` (registre) est aussi celui des colonnes de `pieces_de_charge` et `fichiers_en_controle_societe` : sans conflit dans PostgreSQL, noté au point D16.
- Rien ne se perd : après les derniers ajouts, comparaison par script des fichiers d'avant et d'après sur les noms entre accents graves, les lots, les codes d'écran, les sections du `cahier/2`, les citations `fichier.md:ligne` (avec leurs `:NN`) et les libellés entre guillemets. Ne manquent que les éléments remplacés exprès : `commun/ecritures-comptables` (devenu `societe/ecritures`), `outillage.md:53` (devenu `:60`), l'ancien essai (remplacé par le nouveau) et « régler les types habituels » (devenu `ReglerLesTypesHabituelsAction`). Les faits retirés du principal (L36, L38, L90, notes de frais en L100, L40 avec `etablissement/factures-d-achat`, `N25.11-cadre-rouge-*`, un seul écran pour quatre espaces) sont dans « Détail des sections 1 et 8 » de `charges.donnees-3.md`.
- Noms nouveaux : chaque nom de base nouveau se trouve dans l'essai, sauf les tables proposées, les tables d'autres parties et `retirer_de_la_place` (demandé) ; `charges_taux_connu`, mal recopié, est corrigé en `lignes_de_charge_taux_connu` (nom de l'essai).
- Renvois : par numéro (questions, trous, points D) et par titre (« `charges.X.md`, « Titre » ») vérifiés par script, aucun mort hors la mention voulue « D7 est retiré ».

## À reporter hors de cette partie

- `outils/assembler.py`, ligne 404 : lancé sans argument, il prendrait `charges.corrections-2.md` pour une partie ; ajouter `corrections-\d+` à l'exclusion.
- Registre `donnees/noms-partages.tsv` : les 12 noms de `charges.noms.tsv`.
- Découpage : les 7 propositions de `charges.tables-proposees.json` ; les `paths` du trou 11.
- `societe/cabinet-comptable` : politiques des tables du lien, clé de la case, verrou en écriture à chaque fin (trou 9).
- Éditeur : questions 1 à 8.
