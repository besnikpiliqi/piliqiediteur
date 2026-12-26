# Charges · troisième passe de corrections (tour 2 du vérificateur)

Copie de chaque fichier de la partie avant tout changement : `plan-parties/travail/charges-correction-2/tour2/avant/` (14 fichiers, plus l'essai et sa sortie d'avant). Sorties de l'assembleur : `tour2/assembleur-avant.txt` (avant), `tour2/assembleur-apres.txt` (après).

## Défauts du vérificateur

| Défaut | Fait | Comment, preuve |
|---|---|---|
| B1 | corrigé | Le geste H1 n'est plus un écart : section 9 de `charges.md`, « Trou : 12. zone « La pièce » d'une charge déjà enregistrée sans écran (H1) ; proposition (option a) : dans « Écrire les chiffres », à dessiner et faire accepter avant le code. » Ligne H1 de `charges.ecrans.md` : « non dessinée (trou 12 de `charges.md`) ; place proposée (option a) : « Écrire les chiffres », image à dessiner et faire accepter avant le code », les citations `place-des-documents.md:19` et `charges-et-tva.md:29` gardées. Détail du trou 12 dans `charges.donnees-3.md`, « Détail des points ouverts ». Le trou est ajouté à la fin, sans renuméroter les autres. |
| B2 | corrigé | `Charge` : `$fillable` sans `etablissement_id`, `ttc_annonce` et `mois_tva` (`charges-et-tva.md:36` : le mois de TVA se voit sans s'écrire, qui valide le fixe). `LigneDeCharge` : sans `ht`, `taxe_de_la_piece`, `tva`, `tva_deductible`. Chaque ligne « Modèle » cite `tables-de-la-base.md:214` et dit que l'action écrit ces colonnes depuis `validated()`, l'établissement relu par son uuid dans `piliqi.etablissements_ecriture`, le mois calculé ou fixé par qui valide, la TVA déductible proposée ou fixée par qui valide. La colonne « Saisie » de ces colonnes dit « action : … ». Une règle commune ajoutée dans `charges.donnees.md` dit que « formulaire » dans la colonne Saisie donne la source de la valeur, pas le droit de la remplir. `numero_piece` reste remplissable : c'est le n° du fournisseur, jamais un numéro donné par PILIQI (dit dans la ligne Modèle). Les clés `type_de_la_societe_id` et `fournisseur_id` restent remplissables : la règle ne les nomme pas, et l'action relit le type et la fiche par uuid dans le contexte avant d'écrire. Les six autres modèles ont été relus et sont déjà conformes : `TypeDeChargeDeLaSociete` (`nom`, `type_piliqi`), `PieceDeCharge` et `FichierEnControleSociete` (`[]`), `VehiculePersonnel` (`type`, `puissance_fiscale`, `electrique`, `immatriculation`), `KilometresHorsPiliqi` (`immatriculation`, `annee`, `kilometres`) et `Trajet` (`date_trajet`, `depart`, `arrivee`, `motif`, `aller_retour`, `kilometres`). Aucun ne contient société, établissement, compte, uuid, état ou montant ; le compte et le véhicule sont écrits par l'action. Il ne reste pas de doute, donc pas de question nouvelle. |
| N1 | corrigé | Section 8 de `charges.md` : « `fichiers_en_controle_societe` (L79 dans `cahier/5`) » dans la liste de L34. Le détail est dans `charges.donnees-3.md`, « Détail des sections 1 et 8 » : `cahier/5` la range en L79, mais les dépôts de L34 (E1, E2, E10, H1) l'écrivent, donc elle se crée en L34. |
| N2 | corrigé, avec une précision | Écart E10.1 de `charges.ecrans-2.md` réécrit après relevé par script sur les pages de la partie (classement du texte en case, option ou annotation). « Véhicule utilitaire (100 %) » apparaît en vraie case dans les dix pages ajouter-une-charge de E10.1, **dont ajouter-une-charge-service-hors-de-france** (nommée), ainsi que dans E10.2-ajouter-une-charge-etablissement, C10.2, F10.8, F10.13, E4.12, F4.12, et dans leurs copies F20.2 et F20b.1. « Fournisseur établi hors de France » apparaît en vraie case dans F10.8, F10.9, F10.13, E4.12, F4.12, les quatre fenêtres « Ajouter une charge » de R14.2 et celle de E14.1, et dans leurs copies F20.2 et F20b.1. Dans E10.1-ajouter-une-charge-service-hors-de-france, la seconde case n'est qu'une annotation qui la remplace déjà par la liste « Autoliquidation » ; c'est dit. F10.9 et N17.12 ne montrent le véhicule utilitaire qu'en « Nature de la ligne », comme le veut la règle. |
| N3 | corrigé | Ajoutés en « Noms partagés » : `sans_casse_ni_accents` et `forme_compacte` · fonction de la base · pris à commun/tables-de-la-base. Demandés dans `charges.noms.tsv` ; la signature de `forme_compacte` est celle de l'essai. Ligne des colonnes de recherche dans `charges.donnees.md` : « deux fonctions IMMUTABLE prises à `commun/tables-de-la-base` ». |
| N4 | corrigé pour trois noms, signalé pour le quatrième | `FonctionPrise` devient `GardeDesFonctions` (L90), `JetonDeDemande` devient `EnregistrerJeton` et `EcrireAuJournalAudit` devient `InscrireAuJournal`. Les noms sont pris de `etablissement/factures.noms.tsv`. Les signatures aussi, sauf celle de `EnregistrerJeton`, qui garde la société et le geste et nomme `actions_traitees_de_la_societe`, comme les fiches de cette partie. Les nouveaux noms sont reportés dans `charges.md`, `charges.ecrans.md` (en-tête des gestes, « Les vues ») et `charges.noms.tsv`. `GenererLesEcritures` (societe/ecritures) garde son nom : le découpage range les écritures de la société à `societe/ecritures`, alors que `etablissement/factures` demande `GenererEcriture` à `cabinet/ecritures`. Ce conflit de nom et de partie est à trancher hors de cette partie (« À reporter »). |
| N5 | corrigé | `charges.donnees.md`, ligne 3 : « X1 à X10 sur 80 000 charges fictives, X11 à X14 sous `enable_seqscan = off`, sur des tables presque vides, pour montrer l'index choisi » ; le compte des essais est mis à jour (104). |
| N6 | corrigé | Étiquette `\echo` de X2 dans l'essai : « X2 tableau type × mois de l'année (charges_etablissement_mois_idx, deux parcours réunis) ». Le plan relevé montre `Bitmap Index Scan on charges_etablissement_mois_idx` deux fois, sous un `BitmapOr` (lignes 893 à 906 de la sortie). |
| N7 | corrigé | `charges.donnees.md` : « à refaire (`magasin_id`, `bigserial`, instants sans fuseau, `nature` devenue `type_piliqi`) ». Vérifié : `cahier/2-base-de-donnees/types_de_charge_de_la_societe.md`, ligne 24, a `nature` ; la migration existante a `$table->string('nature', 20)`. |
| N8 | corrigé et essayé | `charges.donnees-2.md`, écarts au `cahier/2`, ajoute deux points. (1) L'unicité (envoi, ordre) devient (societe_id, envoi, ordre) (protocole, point 2). Essai R31 : le même envoi et le même ordre sont refusés par `fichiers_en_controle_societe_envoi_ordre_unique`. (2) « accepte » n'implique plus « joint » (`conservation-et-effacements.md:41`). Essai R30 : un envoi accepté et jamais joint est permis. La requête de nuit du `cahier/2` (« en contrôle depuis plus d'une heure », sur `fichiers_en_controle_societe_attente_idx`) est ajoutée à `app:verifier-isolation` dans la fiche et au contrôle de l'essai, où elle rend 0 ligne. |
| N9 | corrigé | `dossiers_cabinet` appartient à `cabinet/dossiers` et `equipes_dossier` à `cabinet/membres-et-equipes` (vérifié dans `donnees/tables-par-partie.tsv`). La ligne de `charges.donnees-4.md`, « Tables lues », est coupée en trois, une par propriétaire. Les politiques du verrou disent chacune sa partie. Le changement de rôle dans l'équipe revient à `cabinet/membres-et-equipes`. D3 de `charges.donnees-3.md` nomme les trois parties, ainsi que `societe/etablissements` pour la politique d'`etablissements`. Le trou 9 de `charges.md` dit « politiques du lien, du dossier et de l'équipe … chaque partie propriétaire (D3) ». |
| N10 | corrigé | La ligne `credits_de_tva` de `charges.donnees-4.md` dit « crédit reporté de la période (cette table n'a pas de prorata) ». Une ligne `prorata_deduction` est ajoutée (proposée, trou 7, `societe/credit-de-tva-et-prorata`, `prorata-et-credit-de-tva.md:21`) comme source de `lignes_de_charge.prorata_applique`, et la colonne `prorata_applique` de `charges.donnees-2.md` y renvoie. |
| N11 | corrigé | `vitesse-et-tables-de-totaux.md:97` ne nomme pas la troisième fonction : elle réévalue les seuils et n'est appelée que par la tâche de fin de « Stockage » et par la vérification de chaque nuit. Cette partie ne l'appelle pas et ne la nomme pas, ce que disent `charges.donnees-2.md` (« Place »), `charges.donnees-4.md` (« Tables écrites ») et D16. |
| N12 | signalé | `charges.donnees-4.md`, « Tables écrites » : `immobilisations` est au niveau « Cabinet (société du cabinet) » avec `dossier_id` non nul, alors que la fiche d'une ligne cochée est une « donnée de la société » (`comptabilite-cloture-banque-et-tresorerie.md:33`). Le trou 5 de `charges.md` est élargi : « écritures et immobilisations de la société sans table de son niveau ; proposition : `ecritures_de_la_societe`, `immobilisations_de_la_societe` ». Une 8e entrée est ajoutée à `charges.tables-proposees.json`, avec `compte` en texte au lieu de `compte_id`, car la clé du `cahier/2` vise `comptes_dossier`, le plan de comptes d'un dossier du cabinet. E2 et E4 de `charges.ecrans.md` disent « table de la société : trou 5 ». À reporter à `societe/immobilisations`. |

## Tailles (texte assemblé par l'assembleur, `len`)

| Fichier | Avant | Après |
|---|---|---|
| `charges.md` | 35 941 | 35 896 |
| `charges.ecrans.md` | 22 739 | 22 836 |
| `charges.ecrans-2.md` | 23 202 | 23 717 |
| `charges.donnees.md` | 30 265 | 31 004 |
| `charges.donnees-2.md` | 30 593 | 31 620 |
| `charges.donnees-3.md` | 30 197 | 31 988 |
| `charges.donnees-4.md` | 29 720 | 30 834 |

Sections du principal assemblé, après :

| Section | Taille |
|---|---|
| En-tête et « À lire aussi » | 2 076 |
| §1 | 739 |
| §2, règles recopiées et non raccourcies | 28 341 |
| §3 | 217 |
| §4 | 1 795 |
| §5 | 48 |
| §6 | 78 |
| §7 | 86 |
| §8 | 435 |
| §9 | 2 081 |

Pour faire de la place dans le principal :
- les citations des questions de §9 sont parties dans le détail de `charges.donnees-3.md`, qui les avait déjà ;
- en §1, la portée de l'administrateur et les détails du miroir et du cadre rouge renvoient à `charges.ecrans.md`, « Les vues », qui les porte (la portée « tous les établissements ou une sélection » y est ajoutée à la légende des droits) ;
- en §8, la phrase sur le test de L100 renvoie à « Détail des sections 1 et 8 », qui la porte.

## Étapes de la tâche

1. **Taille** : fait (voir ci-dessus). Chaque fichier assemblé fait au plus 36 000 caractères. Le principal nomme les six annexes et dit ce que porte chacune (§3, §4).
2. **Section 9** : elle ne contient que 8 lignes « Question : N. … ; option a : … » et 12 lignes « Trou : N. … ; proposition : … », sous une ligne de renvoi au détail. Il reste trois écarts de la maquette, tous sous la forme demandée et à côté de leur geste ou de leur écran : F14.9 et « Télécharger » dans `charges.ecrans.md`, E10.1 dans `charges.ecrans-2.md`. Un script vérifie que chacun contient « le code suit » et « image à refaire accepter (protocole, point 8) ».
3. **Tables proposées** : `charges.tables-proposees.json` compte 8 entrées : 7 avant, plus `immobilisations_de_la_societe`. Un script vérifie que chaque `extrait` se trouve mot pour mot sur la ligne de `.claude/rules/` que cite `regle` : 8 sur 8. Aucune fiche n'est écrite pour la table d'une autre partie.
4. **Noms partagés** : 17 lignes en §4 (3 fournis, 14 pris). `charges.noms.tsv` a un en-tête, 14 lignes et les 7 colonnes du registre : 3 « fixé » et 11 « demandé ». `donnees/noms-partages.tsv` n'est pas touché.
5. **Essai SQL** : refait sur une grappe neuve en mémoire (voir plus bas). Ce qu'il montre est reporté dans les fiches (R30, R31 et la requête de nuit dans `charges.donnees-2.md` ; le compte des essais dans `charges.donnees.md` et `charges.donnees-4.md`).
6. **Relecture et corrections précédentes** : chaque point est repris plus bas.
7. **Fiches** : huit tables, chacune avec sa fiche « ### <table> » et sa ligne « - Modèle : `Nom`, <trait>, `$fillable` … ». La ligne Modèle de `Charge` est passée de « `BelongsToSociete` ; `$fillable` » à « `BelongsToSociete`, `$fillable` ». L'assembleur ne signale aucun défaut de fiche.
8. **Assembleur** : `python3 -I outils/assembler.py societe/charges`, code 1, « 1 partie(s) assemblée(s) ; 14 problème(s) ; 0 avis ». Les 14 problèmes sont tous des « nom absent de donnees/noms-partages.tsv ». Un script compare leurs noms à ceux de `charges.noms.tsv` : ce sont exactement les mêmes 14. Il n'y a aucun autre problème. La dernière ligne de la sortie est « societe/charges	35896 ».

## Essai SQL

- **Script** : `plan-parties/travail/charges-correction-2/essai-charges-2.sql`, sous le même nom. L'ancien script et sa sortie sont copiés dans `tour2/avant/`.
  - Étiquette de X2 corrigée.
  - Essais ajoutés : R30 (envoi accepté jamais joint, permis) et R31 (même envoi et même ordre refusés, avec le nom de l'unicité exigé dans le refus).
  - Requête de nuit ajoutée au contrôle de l'isolation.
- **Lanceur** : `tour2/lancer-essai.sh`.
  - Grappe jetable `/dev/shm/charges-correction-3-pg`, port 55111, binaires `/usr/lib/postgresql/18/bin`, lancés par `runuser -u postgres`.
  - `initdb --locale=C.UTF-8 -E UTF8`.
  - psql lit le script sur son entrée standard.
  - La grappe est arrêtée (`pg_ctl -m immediate`), puis son dossier est effacé.
- **Premier passage** : `initdb` sans locale a donné une base `SQL_ASCII` (locale « C » du conteneur). R1 (nom de type unique sans casse ni accents) a échoué et la sortie était `psql=3 arret=0 efface=0`. La grappe UTF-8 de l'essai précédent n'est pas reproduite ainsi, d'où l'ajout de la locale au lanceur.
- **Second passage** : `initdb=0 demarrage=0 psql=0 arret=0 efface=0`, et le dossier `/dev/shm/charges-correction-3-pg` n'existe plus.
- **Sortie** : `essai-charges-2.sortie.txt`.
  - 104 « NOTICE:  OK », contre 102 avant. Comparée à l'ancienne sortie (sans les uuid), elle ne diffère que par les deux lignes R30 et R31.
  - 0 « ERROR ».
  - Contrôle de l'isolation (`piliqi_controle`), requête de nuit comprise : 0 ligne.
  - 0 nom de plus de 63 octets.
  - Les 9 tables sont en sécurité au niveau des lignes `ENABLE` et `FORCE`.
  - Les 33 fonctions appartiennent à `piliqi_migrations`.
  - Plans de X1 à X14 relevés.
- Aucun autre dossier de `/dev/shm` n'a été touché.

## Relecture précédente (CH-R01 à CH-R13) et anciens points

Tous les points restent corrigés ou écartés comme le dit `charges.corrections-2.md`. Mises à jour de cette passe :

- **CH-R04** : les politiques des tables du dossier et de l'équipe reviennent à `cabinet/dossiers` et à `cabinet/membres-et-equipes`, et non à `societe/cabinet-comptable` (N9) ; le trou 9 et D3 sont mis à jour.
- **CH-R06** : il y a trois fonctions de la place. Deux sont nommées et appelées ; la troisième ne sert pas ici (N11). Le geste H1 n'est plus un écart mais le trou 12 (B1).
- **CH-R07** : il reste écarté. La fin de `abonnements-formules.md:31` ne refuse rien à un cabinet tant que sa page d'abonnement ne fixe pas ce qu'il prend.
- **Ancien point 11** (pièce d'une charge déjà enregistrée) : il était passé en écart de la maquette au tour précédent ; il devient le **trou 12** (B1).
- **Ancien point 13** (`fichiers_en_controle_societe` en L79) : il reste réglé en section 8, qui dit maintenant aussi que `cahier/5` la range en L79 (N1).
- **Rien ne se perd** : un script compare les fichiers d'avant (`tour2/avant/`) et d'après. Il compte les noms entre accents graves, les citations `fichier.md:ligne` et `:NN`, les libellés entre guillemets, les codes d'écran et de geste et les lots. Il ne manque que les éléments remplacés exprès : les deux anciennes listes `$fillable` (B2), `FonctionPrise`, `JetonDeDemande` et `EcrireAuJournalAudit` (N4). Les faits retirés du principal sont dans les annexes.

## À reporter hors de cette partie

- **Registre** `donnees/noms-partages.tsv` : les 14 noms de `charges.noms.tsv`.
- **`EnregistrerJeton`** : la signature demandée par `etablissement/factures` ne nomme que `actions_traitees`, celle de cette partie `actions_traitees_de_la_societe`. `commun/demandes-repetees` doit couvrir les deux tables, celle de l'établissement et celle de la société.
- **Écritures** : `GenererLesEcritures` (`societe/ecritures`, demandé ici) et `GenererEcriture` (`cabinet/ecritures`, demandé par `etablissement/factures`) désignent le même geste, avec deux noms et deux parties différents. Il faut un seul nom et une seule partie, et `ecritures_de_la_societe` (trou 5) en dépend.
- **`societe/immobilisations`** : `immobilisations` est au niveau « Cabinet (société du cabinet) » avec `dossier_id` non nul. `CreerUneImmobilisationAction` l'écrit pour la société, dont la fiche est une « donnée de la société » (`comptabilite-cloture-banque-et-tresorerie.md:33`). Il faut soit `immobilisations_de_la_societe` (proposée), soit un niveau revu.
- **`societe/cabinet-comptable`** : il crée `verrouiller_lien_du_cabinet` et `lien_actif_du_cabinet_pour_les_charges`, pose les politiques de `liens_cabinet`, `etablissements_cabinet`, `autorisations_cabinet` et `comptes_expert_comptable`, nomme la clé de la case et pose le verrou en écriture à chaque fin de lien et à chaque retrait.
- **`cabinet/dossiers`** : il pose la politique de lecture de `dossiers_cabinet` pour la fonction de verrou.
- **`cabinet/membres-et-equipes`** : il pose celle de `equipes_dossier`, et le verrou du lien en écriture au changement de rôle.
- **`societe/credit-de-tva-et-prorata`** : `prorata_deduction` (trou 7), source de `prorata_applique`.
- **Découpage** : les 8 propositions de `charges.tables-proposees.json` et les `paths` du trou 11.
- **Lots (`cahier/5`)** : `fichiers_en_controle_societe` est créée en L34 et non en L79.
- **Maquette** : la zone « La pièce » d'une charge déjà enregistrée est à dessiner et à faire accepter avant le code (trou 12).
- **Éditeur** : les questions 1 à 8.
- **`outils/assembler.py`** : lancé sans argument, il prendrait `charges.corrections-2.md` et `charges.corrections-3.md` pour des parties ; il faut ajouter `corrections-\d+` à l'exclusion.
