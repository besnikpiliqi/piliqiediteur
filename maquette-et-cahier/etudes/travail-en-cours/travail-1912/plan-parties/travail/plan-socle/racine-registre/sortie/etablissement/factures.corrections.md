# Corrections de etablissement/factures après sa relecture

Relecture : `sortie/etablissement/factures.relecture.json` (18 constats). Copies d'avant : `travail/avant-correction/etablissement/factures/` (factures.md, les quatre annexes, regles.json, essai SQL et sa sortie). Scripts des corrections, à ancres exactes (une seule occurrence chacune) : `travail/correction-factures/patch_sql.py`, `essais-ajoutes.sql`, `patch_donnees.py`, `patch_donnees2.py`, `patch_principal.py`. Aucune règle, ni CLAUDE.md, ni `.claude/`, ni la maquette, ni le cahier touchés ; `factures.regles.json` inchangé.

Bilan : 13 corrigés (F03, F04, F05, F06, F08, F09, F11 à F17), 4 corrigés en partie, une part écartée ou soumise avec sa preuve (F02, F07, F10, F18), 1 corrigé pour la partie avec un reste pour l'orchestrateur (F01). Aucun constat laissé sans suite.

## Essai SQL

- Script : `travail/essai-factures.sql` (copie d'avant + `patch_sql.py` + `essais-ajoutes.sql`) ; sortie : `travail/essai-factures.sortie.txt` (l'ancienne déplacée dans `retires/essai-factures.sortie.txt.avant-correction`).
- Base PostgreSQL 18 jetable (`travail/pg-factures-correction`, port 55481, sur un tmpfs), lancée par `travail/correction-factures/lancer.sh`, arrêtée à la fin (`arret=0`), aucun programme laissé.
- Résultat : `psql=0`, « === Essais : tous passés === », 73 « REFUS ATTENDU » et 74 égalités vérifiées (avant : 67 et 29), aucun ÉCHEC ni ERROR ; chaque requête de `app:verifier-isolation` rend 0 ligne.
- Plans, sous la sécurité des lignes : brouillons lus sur `factures_brouillons_idx` et `factures_brouillons_vendeur_idx` (liste : Index Only Scan ; compte, avec 60 000 brouillons et 100 000 tickets émis : Bitmap Index Scan) ; fonctions du cabinet, sous `auto_explain` : Bitmap Index Scan sur `factures_jour_idx` (pièces) et `factures_client_idx` (honoraires) ; recherche : Bitmap Index Scan sur `factures_recherche_trgm_idx` dans la sous-requête `MATERIALIZED`.

## Constats

| N° | Gravité | Suite | Ce qui a été fait | Preuve |
|---|---|---|---|---|
| F01 | bloquant | corrigé pour la partie ; reste à l'orchestrateur | `factures.md` section 4 nomme les trois annexes (texte de la relecture). Les annexes `-2` et `-3` restent : les trois fichiers « données » font 95 674 caractères, plus que 2 × 40 000. Reste à faire hors de la partie (interdit ici) : voir « Reste pour l'orchestrateur ». | `factures.md` section 4 ; tailles ci-dessous |
| F02 | bloquant | corrigé en partie (part sur les preuves écartée) | `factures.donnees.md` : phrase des lectures récrite (requête ordinaire pour l'espace de la société, fonction `SECURITY DEFINER` pour un cabinet lié). `factures.donnees-2.md`, section « Fonctions de lecture hors portée » : `factures_ventes_et_achats_du_cabinet`, `factures_tenue_par_mon_cabinet`, `lignes_facture_ventes_et_achats_du_cabinet`, `factures_honoraires_de_la_mission`, colonnes rendues, filtres (lien actif, case `factures`, établissements ouverts, rôle du dossier, documents émis), index, politiques `FOR SELECT TO piliqi_migrations` limitées au cabinet lié. Essai : 25 égalités vérifiées (chef de mission, assistant, propriétaire, hors équipe, case retirée, lien terminé, autre cabinet, tous les établissements, brouillon, autre établissement, période vide, honoraires). Écarté : la lecture des preuves par un cabinet ou par l'espace de la société, qu'aucune règle ne nomme ; elle devient le point 15 de `factures.donnees-3.md`. | `tables-de-la-base.md:137` à `:141` ; `isolation-cabinets.md:23`, `:31`, `:40` (aucun ne nomme les preuves) ; `isolation-espace-de-la-societe.md:41` ; sortie de l'essai |
| F03 | important | corrigé | Colonne `facture_remplacee_id`, `factures_remplacee_fk (etablissement_id, facture_remplacee_id)`, `factures_remplacee_unique`, `factures_remplacee_autre` ; requête de `app:verifier-isolation` ; le compte reçoit `facture_rectifiee_id` et `facture_remplacee_id` et exclut les deux (`factures.donnees-2.md`) ; point 10 : « la facture remplacée (E4, Y2) » ; test « une fois, dans son établissement ». Essai : acceptée ; refusée en double, vers B, vers A2, vers elle-même. | `abonnements-formules.md:39` ; sortie de l'essai (`factures_remplacee_unique`, `_fk`, `_autre`) |
| F04 | important | corrigé (option a) | Le déclencheur `factures_compter_emission`, la table `totaux_factures_jour` et ses politiques `USING (true)` sont retirés de l'essai et des annexes ; l'émission appelle `CompterFacture` (proposé) de societe/fonctions-et-options, dans sa transaction et sous le verrou de la série (`factures.donnees-2.md`, `factures.donnees-3.md` tableau des tables écrites et point 1). Essai : aucun déclencheur « compt » sur `factures`, table absente. | `factures.donnees-3.md` (« jamais directement ») ; `tables-de-la-base.md:141` ; `abonnements.md:92` |
| F05 | important | corrigé ; conflit de règles soumis | `factures_chercher_par_nom(p_texte)` (`SECURITY DEFINER`, établissement du contexte, 3 caractères au moins, `\`, `%`, `_` échappés, `MATERIALIZED`, rend des `id`) ; en deçà, début du nom par bornes sur `factures_tri_client_idx`. Essai : milieu du nom trouvé, `_` et `%` échappés, 2 caractères, autre établissement et sans contexte : rien ; plan sur l'index trigramme. La politique `factures_recherche_par_nom USING (true)` est la seule qui laisse servir l'index : point 13 de `factures.donnees-3.md` (`:106` contre `:141`), recommandation (a). | `tables-de-la-base.md:106`, `:141` ; plan relevé par `auto_explain` |
| F06 | important | corrigé ; rang soumis | `lettre_mission_id`, `factures_lettre_mission_fk (societe_id, lettre_mission_id) → lettres_mission (societe_id, id)`, `factures_acompte_d_un_devis_ou_d_une_lettre`, `factures_lettre_sur_un_acompte`, index `factures_lettre_mission_idx` et `factures_lettre_mission_fk_idx` ; `lettres_mission` dans les tables lues ; acomptes lus aussi par la lettre. Essai : provision acceptée ; lettre d'une autre société, devis et lettre ensemble, ni l'un ni l'autre, lettre sur une facture : refusés ; reçu d'un devis accepté. `lettres_mission` (rang 56) doit passer avant `factures` (rang 26) : point 14. | `documents-de-vente.md:109` ; `cabinets.md:101` ; `paiements-et-avoirs.md:48` |
| F07 | important | corrigé en partie | `factures.md` section 5 : propriétaire avec « Je facture moi-même ici » et membre avec « Facturer » ; ni ticket, modèle répété, transformation, vendeur, détaxe, bon de livraison ni réservation non honorée, routes en 404. Annexe des écrans : une ligne avant le premier écran. Section 7 : puce « Cabinet ». Écarté : retirer « À émettre » (N6.15) d'un cabinet ; seule la facture répétée lui est ôtée, et « À émettre » réunit aussi les brouillons saisis à la main, que garde un cabinet. | `cabinets.md:25`, `:100` (« facture répétée », pas les brouillons) ; `documents-de-vente.md:121` |
| F08 | important | corrigé | Section 9, point 14 : renvoi aux points 2, 4, 5, 7 à 17 de `factures.donnees-3.md`. Chaque « point ouvert » sans numéro des annexes porte maintenant un renvoi numéroté (section 9 du fichier principal ou point de `factures.donnees-3.md`) ; `grep -nF "point ouvert"` sur les cinq fichiers n'en trouve plus aucun sans numéro. | les quatre annexes |
| F09 | important | corrigé | Tableau « Tables écrites » : `totaux_a_encaisser` (`RegistreAEncaisser`, proposé) et `totaux_pieces_jour` (`CompterPiece`, proposé). | `vitesse-et-tables-de-totaux.md:34`, `:37` |
| F10 | important | corrigé en partie | Tableaux de colonnes de `totaux_produits_jour` et `totaux_clients_jour`, noms des uniques, clés, index, politiques, droits, modèles, requêtes de `app:verifier-isolation`, tests (noms repris de l'essai). Écarté : un `uuid` sur ces tables ; aucun écran, adresse, geste, fichier ni message ne désigne une ligne de totaux. | `tables-de-la-base.md:60` ; essai (tables créées avec ces noms) |
| F11 | mineur | corrigé | Point 4 : « Modifier » un modèle, « dernier du mois » et la période à échoir ou échue, sans image ; ligne M1 de l'annexe des écrans. | `documents-de-vente.md:117`, `:118` |
| F12 | important | corrigé | `factures_brouillons_idx` et `factures_brouillons_vendeur_idx` (partiels `statut = 'brouillon'`) dans la fiche, l'essai, la tuile, le filtre Statut « Brouillon » et N6.15. | `tables-de-la-base.md:102` ; plans de l'essai |
| F13 | mineur | corrigé | Jeton de E1 : « unicité de sa référence de dépôt (`demandes-repetees.md:18`) ». | `demandes-repetees.md:18` |
| F14 | mineur | corrigé | F6.7 : la phrase « Un acompte reçu avant la facture ne s'enregistre pas encore dans PILIQI. » ne se code sur aucune page de « Créer Facture » ; l'image est à corriger. | `documents-de-vente.md:109` |
| F15 | mineur | corrigé | Les prix de l'abonnement ne sont plus recopiés : renvoi à `abonnements-formules.md:19`, `:33`, `:34` (donnees-2) ; de même dans `factures.md` section 3. | `vitesse-et-tables-de-totaux.md:89` |
| F16 | mineur | corrigé | Ligne « Créer… » : « et leur modification, suppression d'un brouillon » ; encaisser : « les siennes » pour le vendeur. K1 et H1 gardent leur droit dans l'annexe des écrans. | `tableau-de-bord.md:14` |
| F17 | mineur | corrigé | Règles communes des modèles : route par `uuid` (`getRouteKeyName()`), `id` et chaque `*_id` dans `$hidden`. | `tables-de-la-base.md:64` |
| F18 | mineur | corrigé en partie (soumis) | `factures.md` section 3 (liste) renvoie au point 16 pour les tris d'un vendeur ; ligne « Vendeur sans `facture.view_toutes` » dans `factures.donnees-3.md` et point 16 : (a) un index `(etablissement_id, cree_par, X, id)` par tri, (b) la liste du vendeur n'offre que l'ordre par défaut. Écartée : la première option de la relecture (trier en mémoire les lignes du vendeur), que la règle refuse. | `tables-de-la-base.md:101` (« sans jamais … trier en mémoire ») |

## Reste pour l'orchestrateur (F01)

Hors de ce que cette correction peut écrire (`outils/` et CONSIGNES) ; à faire avant `outils/assembler.py`, faute de quoi la porte échoue sur `factures.donnees-2.md`, `factures.donnees-3.md`, `factures.relecture.md` et ce fichier-ci :

1. `outils/assembler.py:209` : exclure des parties `r'\.(ecrans|donnees)(-\d+)?\.md$|\.(relecture|corrections)\.md$'`.
2. `outils/assembler.py:191` : copier, mesurer et vérifier nommée dans le fichier principal chaque annexe `<partie>.donnees-<n>.md` comme les deux autres.
3. `CONSIGNES.md:41` : permettre `<partie>.donnees-2.md`, `-3.md`… quand une annexe dépasserait 40 000 caractères. societe/charges a le même besoin.

Dépendances que ces corrections créent hors de la partie :

- societe/fonctions-et-options (pas encore dans `sortie/`) : reprendre la fiche de `totaux_factures_jour` et l'action `CompterFacture` (paramètres : établissement, jour, `nature_document`, `facture_rectifiee_id`, `facture_remplacee_id`), avec des politiques limitées à la société du contexte et une lecture pour la tâche de facturation ; l'ancien texte et l'ancien SQL sont dans `travail/avant-correction/etablissement/factures/` (`factures.donnees-2.md`, `essai-factures.sql`).
- `donnees/tables-ordre.txt` : à refaire avec la clé `factures_lettre_mission_fk`, `lettres_mission` avant `factures` (point 14 de `factures.donnees-3.md`).
- etablissement/paiements : nom de `RegistreAEncaisser` ; etablissement/factures-d-achat : nom de `CompterPiece`.
- societe/cabinet-comptable, cabinet/dossiers, cabinet/membres-et-equipes : noms supposés (case `factures`, état `actif`, `dossiers_cabinet.client_id`, rôles de `equipes_dossier`) et politiques `FOR SELECT TO piliqi_migrations` de leurs tables, limitées au cabinet du contexte (point 17).

## Tailles (caractères, `len` de Python)

| Fichier | Avant | Après |
|---|---|---|
| `factures.md` (sans les règles) | 30 020 | 29 976 |
| `factures.md` assemblé avec les règles | 39 826 | 39 782 |
| `factures.ecrans.md` | 39 062 | 39 740 |
| `factures.donnees.md` | 35 352 | 38 354 |
| `factures.donnees-2.md` | 25 442 | 30 310 |
| `factures.donnees-3.md` | 23 051 | 27 024 |

Chaque annexe est nommée dans `factures.md`. `factures.relecture.md` (41 962) est le fichier de la relecture, non modifié ici.

## Points ouverts de la partie

- `factures.md` section 9 : 1 (compte des factures, option a suivie par les annexes), 2 (tables du modèle répété), 3 (table de l'état de preuve), 4 (brouillon, « Modifier » un modèle, « dernier du mois », période : images), 5 (remboursement de la détaxe), 6 (« Redéposer »), 7 (N26.5 et N6.13), 8 (cibles fausses de la maquette), 9 (aucune formule nommée ; cahier/5 L83 non suivi), 10 (colonnes absentes de cahier/2), 11 (`paths`), 12 (lecture des fonctions par la garde commune), 13 (réparation à 1 000,00 €, à trancher), 14 (renvoi).
- `factures.donnees-3.md`, nouveaux : 13 (recherche « contient » : `tables-de-la-base.md:106` contre `:141`), 14 (rang de `lettres_mission` avant `factures`), 15 (preuves hors de l'établissement : aucune règle), 16 (tris d'un vendeur), 17 (noms supposés des tables du cabinet lues par les fonctions) ; anciens 2, 4, 5, 7 à 12 inchangés.
