---
paths:
  - "app/Domain/Facturation/Models/*{Facture,ModeleRepete,BonDeLivraison,Preuve,Detaxe,Bordereau,Regularisation,NatureOperation,CategorieOperation,TransportPar,SequenceDocument,IdentiteDeLaSociete,Transmission}*"
  - "tests/Feature/**/*{Facture,ModeleRepete,BonDeLivraison,Preuve,Detaxe,Bordereau,Regularisation,NatureOperation,CategorieOperation,TransportPar,SequenceDocument,IdentiteDeLaSociete,Transmission}*"
  - "tests/Unit/**/*{Facture,ModeleRepete,BonDeLivraison,Preuve,Detaxe,Bordereau,Regularisation,NatureOperation,CategorieOperation,TransportPar,SequenceDocument,IdentiteDeLaSociete,Transmission}*"
  - "database/migrations/*_create_annulations_bordereau_detaxe_table.php"
  - "database/migrations/*_create_annulations_preuve_operation_table.php"
  - "database/migrations/*_create_bordereaux_detaxe_table.php"
  - "database/migrations/*_create_factures_table.php"
  - "database/migrations/*_create_lignes_facture_table.php"
  - "database/migrations/*_create_preuves_operation_table.php"
  - "database/migrations/*_create_sequences_documents_table.php"
  - "database/migrations/*_create_visas_detaxe_table.php"
  - "database/migrations/*_create_totaux_ventes_jour_table.php"
  - "database/migrations/*_create_totaux_ventes_taux_jour_table.php"
  - "database/migrations/*_create_totaux_produits_jour_table.php"
  - "database/migrations/*_create_totaux_clients_jour_table.php"
  - "database/migrations/*_create_tickets_bordereau_detaxe_table.php"
  - "database/migrations/*_create_etats_preuve_facture_table.php"
  - "database/migrations/*_create_preparations_modele_repete_table.php"
  - "database/migrations/*_create_lignes_modele_repete_table.php"
  - "database/migrations/*_create_modeles_repetes_table.php"
  - "database/migrations/*_create_pieces_bordereau_detaxe_table.php"
  - "database/migrations/*_create_pieces_preuve_operation_table.php"
  - "database/migrations/*_create_regularisations_detaxe_table.php"
---

# Données de la partie etablissement/factures (suite et fin)

Suite de `factures.donnees.md` et `factures.donnees-2.md` : compte des factures, fonctions de lecture hors portée, lectures fournies à d'autres parties, tables d'autres parties et champs des écrans ; aucune fiche de table ici. Les points ouverts sont à la section 9 de `factures.md`.

## Compte des factures et lectures hors portée

### Compte des factures : table de societe/fonctions-et-options

- `totaux_factures_jour` est à societe/fonctions-et-options (découpage) : cette partie ne crée ni ne lit la table. L'émission appelle, dans sa transaction et sous le verrou de la série, `CompterFacture` (registre des noms partagés) de societe/fonctions-et-options, avec l'établissement, le jour de l'émission au calendrier de l'établissement, `nature_document`, `facture_rectifiee_id` et `facture_remplacee_id`. Seule compte une `nature_document = 'facture'` sans l'un ni l'autre, dont la facture faite d'un ticket payé (T1) ; ni acompte, ni reçu, ni ticket, ni facture rectificative, ni facture de E4 ou de Y2 (`abonnements-formules.md:39`). La fiche, ses politiques limitées à la société du contexte (`tables-de-la-base.md:141`), sa lecture par la tâche de facturation (les jours non comptés s'y excluent, `abonnements.md:92`), les alertes et la page « Abonnement » sont à cette partie-là.
- Tests de cette partie : `CompterFacture` appelé une fois par facture comptée, jamais pour les autres ; transaction annulée : rien de compté ; aucun déclencheur de `factures` n'écrit le compte (essayé).

### Fonctions de lecture hors portée (`tables-de-la-base.md:137` à `:141`)

Chacune : `LANGUAGE sql STABLE SECURITY DEFINER`, propriété de `piliqi_migrations`, `SET search_path = pg_catalog, public, pg_temp`, noms qualifiés, `REVOKE ALL … FROM PUBLIC`, `EXECUTE` au seul `piliqi_app` ; la société (`piliqi.societe_id`), l'établissement et le compte (`piliqi.user_id`) se prennent dans le contexte, jamais dans ses paramètres ; seuls les documents émis (`numero IS NOT NULL`). Essayées, plans relevés par `auto_explain` sur 100 000 documents émis.

- Verrou du lien : toute page ou tout geste d'un compte du cabinet qui appelle une de ces fonctions appelle d'abord, dans la même transaction, `verrouiller_lien_du_cabinet(p_lien uuid, p_compte bigint, p_case text, p_etablissement uuid, p_geste text)` de societe/cabinet-comptable (`isolation-et-lectures.md:51`, `tables-de-la-base.md:167`), qui verrouille la ligne du lien en partage (`FOR SHARE`) et refuse un lien fini ou une case retirée ; une fin de lien attend la fin de la lecture (essayé par une seconde connexion). Les fonctions de cette partie gardent leur propre contrôle du lien, sans verrou.

| Fonction (noms proposés) | Règle | Filtre | Rend | Index |
|---|---|---|---|---|
| `factures_ventes_et_achats_du_cabinet(p_dossier uuid, p_debut date, p_fin date)` | `isolation-cabinets.md:23` | dossier du cabinet du contexte ; lien actif ; case `factures` accordée ; établissements que le lien ouvre (tous, ou ceux de `etablissements_cabinet`) ; propriétaire, ou rôle du dossier qui lit les pièces (signataire, chef de mission, collaborateur comptable, assistant, consultation) ; `jour_emission` dans la période | uuid, numero, nature_document, jour_emission, client_nom tel qu'écrit, total_ht, total_tva, total_ttc, net_a_payer, restant_du, statut | `factures_jour_idx` |
| `factures_tenue_par_mon_cabinet(p_dossier uuid, p_debut date, p_fin date)` | `:31` | les mêmes, pour les seuls rôles comptables (signataire, chef de mission, collaborateur comptable) | les mêmes | `factures_jour_idx` |
| `lignes_facture_ventes_et_achats_du_cabinet(p_dossier uuid, p_facture uuid)` | `:23`, `:31` | les mêmes, pour une pièce émise | ordre, reference, description, quantite, taux_tva, montant_ht, montant_tva, montant_ttc | `lignes_facture_ordre_unique` |
| `factures_honoraires_de_la_mission(p_dossier uuid, p_apres uuid DEFAULT NULL)` | `:40` | établissement de facturation et fiche client du dossier, société du contexte (le cabinet) ; propriétaire, signataire, chef de mission ; pages de 25, les plus récentes d'abord, après la facture d'uuid `p_apres` (jamais un `id`) ; un uuid qui n'est pas une facture du dossier rend la première page | uuid, numero, jour_emission, total_ttc, restant_du, date_echeance (retard calculé à la lecture) | `factures_client_idx`, lu dans son ordre, sans tri (curseur `(date_emission, id) <`, essayé sur 20 000 factures émises au client d'un dossier) |
| `factures_chercher_par_nom(p_texte text) RETURNS SETOF bigint` | `tables-de-la-base.md:106` | établissement du contexte (`bigint` par `=`) ; 3 caractères au moins ; `\`, `%` et `_` échappés ; sous-requête `MATERIALIZED` | `id`, relus sous la sécurité des lignes, la limite posée hors d'elle | `factures_recherche_trgm_idx` |

- Politiques `FOR SELECT TO piliqi_migrations` : `factures_lecture_cabinet_lie` et `lignes_facture_lecture_cabinet_lie` (lignes d'une société liée au cabinet du contexte par un lien actif, pièces émises), `factures_lecture_honoraires_mission` (documents émis de la société du contexte), `factures_recherche_par_nom` (`USING (true)` : section 9, point 13, option a). Les politiques permissives d'un même rôle s'additionnant, chaque fonction filtre elle-même société, lien, rôle et colonnes. Les tables du cabinet qu'elles lisent ont leurs politiques du rôle des migrations, limitées au cabinet du contexte, posées par leurs parties (section 9, point 17).
- La page de « Ventes et achats » (ordre, limite, après la dernière ligne vue) se fixe avec cabinet/dossiers, qui appelle ces fonctions (section 9, point 17).
- Tests (essayés) : chef de mission, assistant et propriétaire lisent les pièces émises de A, seul établissement ouvert ; aucun brouillon ; lignes d'une pièce de A, aucune d'un brouillon ni de A2 ; période sans pièce : rien ; assistant sans « Tenue par mon cabinet » ; membre hors de l'équipe, case retirée, lien terminé, autre cabinet, société absente du contexte : rien ; lien qui ouvre tous les établissements : A et A2 ; honoraires : la seule facture émise au client du dossier (ni l'autre client, ni le brouillon d'acompte), pour le propriétaire et le chef de mission, rien pour l'assistant ni hors de l'équipe ; sur 20 000 factures émises au client d'un second dossier : le premier dossier n'en lit que sa seule facture ; pour le second, première page de 25, page suivante après l'uuid de la 25e, sans recouvrement ; uuid d'une facture du second dossier pris comme curseur par le premier : sa première page seulement ; requête ordinaire du cabinet sur ces factures : rien ; recherche : milieu du nom, `_` et `%` échappés, moins de 3 caractères, autre établissement ou sans établissement dans le contexte : rien ; aucune fonction du rôle des migrations exécutable par `PUBLIC` (`app:verifier-isolation`).

### Ce que voit l'établissement du compte des factures

- Nombre compris, factures en plus, facture au-delà et devis au-delà de 500 par mois : `abonnements-formules.md:19`, `:33`, `:34` (partie societe/fonctions-et-options) ; aucun ne se lit ni ne s'affiche dans l'établissement.
- L'établissement ne voit rien de ce compte : ni nombre, ni seuil, ni prix (`vitesse-et-tables-de-totaux.md:89` ; `abonnements-formules.md:35` : rien ne s'arrête au-delà) ; aucune émission ne se bloque. Les alertes (80 %, le nombre, la première au-delà) vont au propriétaire et à l'administrateur de tous les établissements, dans l'espace de la société (`abonnements-formules.md:41`).
- La fonction prise ici (« Paiement par lien » pour « Lien de paiement » et « Payer en ligne » ; « Devis en ligne » garde l'envoi du devis, geste de etablissement/devis qu'aucun bouton d'ici ne fait : `factures.ecrans.md`, « Fonctions et forfait ») se lit dans l'établissement par la garde commune, qui ne rend que oui ou non pour ce jour (`abonnements-formules.md:31`, `:55`) ; cette lecture de `fonctions_societe` (donnée de la société, `isolation-et-lectures.md:42`) depuis un établissement est celle que `abonnements-formules.md:31` et `:55` donnent à la garde commune (`GardeDesFonctions`), qui n'y montre que « Ajoutez-la dans l'espace de la société, page « Abonnement ». », sans bouton ni montant ; aucun écran d'un établissement ne lit l'abonnement ni la place (`vitesse-et-tables-de-totaux.md:89`).

## Lectures fournies à d'autres parties

etablissement/tableau-de-bord lit ici, dans la portée de la session, par ces noms (`factures.md`, « Noms partagés ») ; plans relevés par l'essai, sans tri :

| Nom | Ce qu'il rend | Index |
|---|---|---|
| `totaux_ventes_jour`, `totaux_ventes_taux_jour`, `totaux_produits_jour`, `totaux_clients_jour` | une période, par `LireLesTotauxDesVentes` (`TableDeTotaux::lirePeriode`) | leur unique (établissement, jour, …) |
| `DernieresVentes` | six derniers documents émis de l'établissement, ou d'un vendeur sans `facture.view_toutes`, jamais un brouillon (`date_emission IS NOT NULL`) | `factures_liste_idx`, `factures_vendeur_idx` |
| `FacturesAEncaisser` | cinq premières factures dues par échéance, de l'établissement ou du vendeur | `factures_a_encaisser_idx`, `factures_a_encaisser_vendeur_idx` |
| `PreuvesEtVisasASuivre` | états de preuve « À fournir » ou « Incomplète » (`etats_preuve_facture`, proposée : section 9, point 2) et bordereaux dont le visa approche, sans visa ni annulation | index partiel des états proposé ; `bordereaux_detaxe_a_viser_idx` |

## Tables d'autres parties

### Tables lues

Une table d'un établissement lue dans l'établissement actif, ou une table de la société lue dans la société de l'établissement actif, reste dans la portée (`EtablissementScope`, `SocieteScope` : `isolation-et-lectures.md:20`, `:30`) : aucune ligne des lectures permises n'est alors nécessaire. Chaque lecture porte le filtre explicite de l'établissement ou de la société.

| Table | Partie propriétaire | Colonnes lues | Portée ou lecture permise |
|---|---|---|---|
| etablissements | societe/etablissements | code, nom, adresse, siret, territoire, activités cochées, coordonnées, mentions des factures, échéance par défaut, « Je vends moi-même ici » (`proprietaire_vend`, cahier/2, lu par `factures_garde_emission`) | établissement actif |
| affectations | etablissement/equipe-de-l-etablissement | comptes de l'établissement, autorisations (vendre, remises, noter les preuves et les bordereaux) ; `user_id`, `etablissement_id`, `role`, `created_at`, lus par `garde_auteur_de_l_etablissement` (`comptes-et-equipe.md:72`) et la requête datée de la nuit (`:77`), qui demande l'affectation écrite à chaque changement de rôle, datée après le verrou du compte (section 9, point 24) ; politique de lecture par société, affectations sans établissement (administrateur de tous) comprises, essayée | établissement actif ; société pour la garde |
| societes | societe/identite | identité légale (copiée dans `emetteur_*` à l'émission), état (suspendue, résiliée), validation | société de l'établissement ; `isolation-et-lectures.md:52` |
| regimes_tva_societe | societe/parametres-fiscaux | régime de TVA à la date, option pour les débits, franchise, motifs déclarés, numéro TGCA | société de l'établissement |
| taux_tva_territoires | societe/parametres-fiscaux | liste datée des taux par territoire | table du site, sans donnée d'une société |
| users | societe/comptes | nom (copié dans `cree_par_nom`), rôle (gardes) ; la garde de l'auteur verrouille le compte `FOR KEY SHARE`, d'où, pour `piliqi_app`, le droit `UPDATE` d'une colonne de `users` et une politique UPDATE sur les comptes de la société : sans elle, le verrou ne voit aucun compte et tout auteur est refusé (essayé) | société de l'établissement |
| clients | etablissement/clients | nom, adresses, SIREN, SIRET, n° de TVA, n° TGCA, pays, type, conditions et échéance ; `est_comptoir` (fiche du client comptoir, une par établissement, unique `(etablissement_id, est_comptoir)` de cahier/2 : ticket anonyme, jamais dans `totaux_clients_jour`) | établissement actif |
| consultations_vies | etablissement/clients | résultat et instant de la dernière consultation | établissement actif |
| produits, unites_produits | etablissement/produits | référence, nom, PU TTC, taux (deux en restauration), unité, éco-contribution, copie privée, suivi en stock, cases (première nécessité, pain ou riz, prix imposé, décennale) | établissement actif |
| mouvements_stock, fiches_stock | etablissement/produits | quantité disponible et coût moyen (coût de sortie) | établissement actif |
| services | etablissement/services | nom, prix de référence, taux, cases (travaux dans un logement, opération métier, décennale) | établissement actif |
| devis, lignes_devis | etablissement/devis | numéro, état, date d'acceptation, lignes (transformation, situation) | établissement actif |
| clotures_caisse | etablissement/clotures-de-caisse | clôture ouverte du jour | établissement actif |
| paiements, paiement_allocations, recus_paiement | etablissement/paiements | Nature, Reçu le, Mode, Montant imputé, Référence, N° du reçu (fiche) | établissement actif |
| totaux_a_encaisser | etablissement/paiements | nombre et restant dû par échéance (tuiles « À encaisser », « En retard ») | établissement actif |
| avoirs | etablissement/avoirs | avoirs de la facture (fiche), crédit imputé | établissement actif |
| envois_documents | etablissement/relances | Date et heure, Nature, Destinataire, État | établissement actif |
| liens_paiement | etablissement/lien-de-paiement | Date et heure, Montant, Moyen, État | établissement actif |
| transmissions_pdp, evenements_transmission_pdp | societe/facture-electronique | Quand, État, Détail, référence de dépôt, motif en clair, circuit | établissement actif (journées de l'établissement : `isolation-espace-de-la-societe.md`, e-reporting) |
| fonctions_societe | societe/fonctions-et-options | oui ou non d'une fonction ce jour-là, par la garde commune `GardeDesFonctions` | lecture que donnent `abonnements-formules.md:31` et `:55` |
| lettres_mission | cabinet/mission | version signée de la lettre du dossier, pour l'acompte (provision sur honoraires) d'un établissement de cabinet (`documents-de-vente.md:109`) | société de l'établissement actif (le cabinet), `SocieteScope` |
| liens_cabinet, autorisations_cabinet, etablissements_cabinet, dossiers_cabinet, equipes_dossier | societe/cabinet-comptable, cabinet/dossiers, cabinet/membres-et-equipes | lien actif, case, établissements ouverts, dossier, rôles (fonctions ci-dessus) | ligne du lien verrouillée en partage par `verrouiller_lien_du_cabinet`, puis lecture dans les seules fonctions de la base (section 9, point 17) |
| chantiers, séjours, hébergements, attestations d'assurance | etablissement/chantiers, etablissement/sejours-en-cours, etablissement/taxe-de-sejour, societe/identite (attestations, qui les dépose ; etablissement/attestations-d-assurance les lit) (tables proposées) | client, adresse, avancement, retenue ; arrivée, départ, nuits, personnes, exonérés, n° du meublé ; attestation qui couvre l'établissement (`isolation-et-lectures.md:39`) | section 9, points 6 à 8 (`factures.tables-proposees.json`) |
| modèles répétés et leurs préparations | cette partie (tables proposées) | Client, Lignes, Rythme, Prochaine date, Fin, État, Auteur ; Facture, Période, État | section 9, point 1 |

### Tables écrites

Jamais directement : chaque écriture passe par l'action de la partie propriétaire, dans la transaction du geste. Les noms suivis de « Action » existent dans le code actuel ; les autres sont proposés, à fixer par la partie propriétaire (règles communes de `factures.donnees.md`).

| Table | Partie propriétaire | Action appelée | Geste |
|---|---|---|---|
| actions_traitees | commun/demandes-repetees | `EnregistrerJeton` | « Créer », « Émettre », « Encaisser », « Transformer en facture », « Émettre la sélection », « Noter le bordereau », etc. |
| journal_audit | commun/emails-audit-et-fichiers | `InscrireAuJournal` | émission, prix sous le seuil, remise, preuve, visa, annulation |
| traces_evenements | etablissement/caisse-securisee | `InscrireEvenement` | émission d'un ticket ou d'une facture, transformation |
| mouvements_stock | etablissement/produits | `SortirDuStock` | émission avec un article suivi |
| paiements, paiement_allocations | etablissement/paiements | `EnregistrerPaiementAction`, `EncaisserEnPlusieursModesAction`, `ContrePasserPaiementAction` | « Encaisser », « Contre-passer » |
| avoirs, lignes_avoir | etablissement/avoirs | `EmettreAvoirAction`, `ImputerAvoirSurSesFacturesAction` | « Avoir » ; « Annuler et refaire » et « Régulariser la vente », par `AnnulerEtRefaire` et `RegulariserUneExonerationNonProuveeAction` de cette partie, qui émettent l'avoir par `EmettreAvoirAction` et la facture par `EmettreFactureAction` |
| remboursements_detaxe (proposée) | etablissement/paiements | `RembourserLaDetaxe` | « Rembourser la détaxe » (`paiements-et-avoirs.md:66` ; section 9, point 5) |
| envois_documents | etablissement/relances | `EnvoyerDocumentAction`, `Relancer` | « Envoyer par e-mail », « Relancer » |
| liens_paiement | etablissement/lien-de-paiement | `CreerLien`, `RetirerLien` | « Nouveau lien », retrait |
| transmissions_pdp | societe/facture-electronique | `Transmettre`, `Redeposer`, `RelancerLaTransmissionAction` | émission, « Redéposer », « Retransmettre » |
| totaux_factures_jour | societe/fonctions-et-options (découpage) | `CompterFacture` | émission d'une facture comptée |
| totaux_a_encaisser | etablissement/paiements | `RegistreAEncaisser` | émission : nombre et restant dû par échéance (`vitesse-et-tables-de-totaux.md:34`) |
| totaux_pieces_jour | etablissement/factures-d-achat | `CompterPiece` (signature du registre à corriger : section 9, point 20) | émission d'une facture ou d'un ticket : une pièce du jour (`vitesse-et-tables-de-totaux.md:37`) |
| ecritures, lignes_ecriture | cabinet/ecritures (découpage) | `GenererEcriture` | émission (avec la fonction « Comptabilité », `comptabilite.md:26`) |

En sens inverse, `factures.total_paye`, `total_credite`, `restant_du`, `retenue_payee`, `retenue_creditee`, `statut` et `etat_transmission`, et les tables de totaux de cette partie, ne s'écrivent que par `ReporterReglement`, `NoterTransmission` et `AjouterAuxTotauxDesVentes` de cette partie, appelées par les actions des parties paiements, avoirs et facture électronique.

## Champs des écrans

Chaque lecture d'un écran filtre par l'établissement actif ; « index » renvoie aux fiches de `factures.donnees.md` et `factures.donnees-2.md`.

### Listes « Factures » : E6.2, F6.12, F12.9, N26.20, E26.5 (cartes sur téléphone), N7.5 (observateur)

| Élément | Source |
|---|---|
| Liste, tri par défaut, pagination (« Par page », « Suivant ») | `factures_liste_idx`, curseur `(date_emission, id)` |
| Tri Numéro ; Client ; Statut ; TTC ; Reste dû ; Échéance ; Créée par | unique `(etablissement_id, numero)` ; `factures_tri_client_idx` ; `factures_statut_idx` ; `factures_tri_ttc_idx` ; `factures_tri_restant_du_idx` ; `factures_tri_echeance_idx` ; `factures_tri_cree_par_idx` |
| Colonne et tri « Transmission » (E6.2) | `etat_transmission`, `factures_tri_transmission_idx` |
| Filtre Statut, Période, Vendeur, Nature (N26.20) | `factures_statut_idx` (Statut « Brouillon » : `factures_brouillons_idx` ; « En retard » : `factures_a_encaisser_idx`, échéance avant le jour de l'établissement), `factures_liste_idx`, `factures_vendeur_idx`, `factures_nature_idx` ; liste des vendeurs : `affectations` de l'établissement |
| Recherche « / » | numéro : unique ; nom : `factures_chercher_par_nom` sur `factures_recherche_trgm_idx` dès 3 caractères, début du nom par bornes sur `factures_tri_client_idx` en deçà |
| Vendeur sans `facture.view_toutes` | filtre `cree_par` : tri par défaut sur `factures_vendeur_idx`, « À émettre » sur `factures_brouillons_vendeur_idx` ; les sept autres tris sur `factures_vendeur_tri_*` (essayés, sans tri) |
| Numéro, Client, TTC, Reste dû, Échéance, Créée par | `numero`, `client_nom` (« Client comptoir », copié de la fiche du client comptoir, pour un ticket anonyme ; « Vente sans fiche nominative » si `sans_fiche_nominative`), `total_ttc`, `restant_du` (« — » en brouillon), `date_echeance`, `cree_par_nom` |
| Statut affiché | `statut`, « En retard » calculé : émise, `restant_du > 0` et `date_echeance` < jour de l'établissement |
| « À faire » d'une ligne | calculé : brouillon → « À émettre » ; en retard → « Relancer » ; preuve attendue → état de preuve (table proposée) |
| Tuile « Tout » / « Factures » / « Tickets » (nombres) | `totaux_ventes_jour` (nombres de la période) ; brouillons comptés à part sur `factures_brouillons_idx` |
| Tuile « Ventes » (n factures · n tickets) | `totaux_ventes_jour`, période affichée |
| Tuile « À encaisser » (montant, factures ouvertes) ; « En retard » (montant, factures échues) | `totaux_a_encaisser`, retard calculé à la lecture (`vitesse-et-tables-de-totaux.md:34`) |
| Tuile « À émettre » (n brouillons) | `count(*)` sur `factures_brouillons_idx` (vendeur : `factures_brouillons_vendeur_idx`) |
| « Voir le brouillon », « Voir TK-… » | uuid de la ligne |
| « Modèles répétés » | tables proposées (section 9, point 1) |
| F12.9 : création et « Aperçu du PDF » | champs de « Créer Facture » ci-dessous ; aperçu calculé, rien d'enregistré |
| N7.5 (observateur) : mêmes colonnes, sans geste | mêmes index |

### Fiche d'un ticket ou d'une facture : C9.1, E6.3, E7.6, E8.4, E9.3, E12.6, E23.1, E23.2, E23.3, F6.10, F6.16, F7.7, F9.1, N23.1, N23.3, N23.13, N6.1, N7.3, N7.4, N7.6, N7.7, N9.7

- Ouverture : `(etablissement_id, uuid)` unique ; lignes par `(etablissement_id, facture_id, ordre)`.

| Donnée affichée | Source |
|---|---|
| Numéro, Client, Émise le / Date, Échéance, Créée par / Vendeur | `numero`, `client_nom` (« Vente sans fiche nominative » si `sans_fiche_nominative` ; + pays, n° de TVA : `client_pays`, `client_numero_tva`), `date_emission` au fuseau du territoire, `date_echeance` (« — » si nulle : ticket, ou particulier réglé à l'émission ; toujours une date pour une facture à un professionnel, `documents-de-vente.md:105`), `cree_par_nom` |
| Statut (« Émise », « Envoyée », « Partiellement payée », « Payée », « En retard », « Payée hors retenue ») | `statut` ; « En retard » calculé comme ci-dessus ; « Payée hors retenue » calculé : `statut = 'payee'` et `retenue_payee < retenue_garantie` |
| Devis d'origine | `devis_numero`, `devis_accepte_le` |
| Nature de l'opération | `nature_operation` ; « Facture de situation » : lien vers la situation (`chantier_id`, `numero_situation` proposées : section 9, point 6) |
| Lignes : Référence, Article, Quantité, PU HT, PU TTC, Remise, Taux TVA, Total HT, TVA, Total TTC | `reference`, `description`, `quantite`, PU HT calculé d'un article (`prix-et-tva.md`, « PU HT affiché »), `prix_unitaire_ttc`, `remise` + `part_remise_totale`, `taux_tva`, `montant_ht`, `montant_tva`, `montant_ttc` ; ligne sur la marge : ni PU HT ni TVA |
| Taux, Base HT, TVA | calculé : somme par `taux_tva` des lignes enregistrées au régime normal |
| Total HT, Total TVA, Total TTC ; Payé ; Crédité par avoir ; Restant dû ; Trop-perçu | `total_ht`, `total_tva`, `total_ttc` ; `total_paye` ; `total_credite` ; `restant_du` ; trop-perçu = `−restant_du` quand négatif |
| Paiements (Nature, Reçu le, Mode, Montant imputé, Référence, N° du reçu) | `paiements`, `paiement_allocations`, `recus_paiement` (etablissement/paiements) |
| Acomptes (Acompte, Date, TTC, TVA à 20 %) (E6.3) | `factures` de nature acompte du même `devis_id` (`factures_devis_idx`) ou, dans un cabinet, de la même `lettre_mission_id` (`factures_lettre_mission_idx`) ; `acomptes_deduits_ttc`, `acomptes_deduits_tva` |
| Situation (Ligne, Avancement cumulé, TTC de la situation) (E8.4) ; retenue | `chantiers`, `numero_situation`, `avancement_cumule` (proposées : section 9, point 6) ; `retenue_garantie`, `retenue_payee`, `retenue_creditee`, retenue à encaisser calculée (`retenue_garantie − retenue_payee − retenue_creditee`, hors « Restant dû ») |
| Envois (Date et heure, Nature, Destinataire, État) (E7.6, E23.1, N23.1, N23.3, N23.13) | `envois_documents` |
| Lien de paiement (Date et heure, Montant, Moyen, État) (E23.1, E23.2, E23.3, N23.1, N23.13) | `liens_paiement` |
| Circuit réglementaire, Statut / État de transmission, Référence de dépôt, Motif en clair, historique (Quand, État, Détail) (C9.1, F9.1, N9.7, N7.3) | `etat_transmission` ; `transmissions_pdp`, `evenements_transmission_pdp` |
| Preuves (Type, Référence, Date, Établie par, Notée par, Pièce) (N7.4) ; « N° de TVA du client » | `preuves_operation_facture_idx` ; annulée : `annulations_preuve_operation` ; Pièce : `pieces_preuve_operation` (proposée : section 9, point 3) ; `client_numero_tva` |
| Fenêtre « Noter une preuve » | Type → `type` ; Référence → `reference` ; Date → `date_document` ; Établie par → `emetteur` ; Motif d'annulation → `annulations_preuve_operation.motif` |
| Détaxe (N7.6) : Bordereau, Tickets couverts, Total TTC (figé), Visa à obtenir au plus tard le, Noté par, Visa noté le, Annulation notée le, Nouveau bordereau, Vente | `bordereaux_detaxe` par `tickets_bordereau_detaxe` (index `(etablissement_id, facture_id)`) ; `visas_detaxe` ; `annulations_bordereau_detaxe` ; Vente : `nature_operation` et motif de la ligne |
| Fenêtres « Noter le bordereau », « Noter le visa », « Noter l'annulation » | `numero` ; `date_visa` ; `date_annulation`, `numero_nouveau_bordereau` ; tickets choisis → `tickets_bordereau_detaxe` |
| « Rembourser la détaxe », « Régulariser la vente » (N7.7), « Annuler et refaire » (C9.1) | « Rembourser la détaxe » : `RembourserLaDetaxe` d'etablissement/paiements (section 9, point 5) ; « Régulariser la vente » et « Annuler et refaire » : `RegulariserUneExonerationNonProuveeAction` et `AnnulerEtRefaire` de cette partie, qui émettent l'avoir par `EmettreAvoirAction` ; « Vente déjà régularisée » : état « Régularisée » de `etats_preuve_facture` (section 9, point 2) |
| « Transformer en facture » (N6.1) | `ticket_transforme_id`, unique partiel ; champs client du formulaire |
| Règlement (F6.10, N7.6 : « Carte bancaire · 218,90 € ») | `paiements` du ticket |
| E12.6 : occasion (ligne du livre, lot, reprise, vente de 10 000 € ou plus) | `lignes_facture.regime_tva`, `prix_achat_objet`, `produit_id` (objets_rachetes : etablissement/livre-de-police) ; avertissement calculé sur `total_ttc` |
| Fenêtres « Encaisser », « Contre-passer le paiement », « Envoyer par e-mail », « Relancer », « Aperçu de l'e-mail », « Redéposer », « Retransmettre » | champs des parties paiements, relances, lien de paiement, facture électronique |

### « Créer Facture » : C8.2, E4.4, E4.10, E6.9, E6.15, E7.8, E8.3, E9.5, E21.4, F6.7, F7.1, F7.2, N7.14 (et le formulaire de F12.9 et E12.6)

| Champ saisi | Colonne |
|---|---|
| Client (« Chercher un client », « Nouveau client », « Client comptoir ») | `client_id` (relu dans l'établissement actif) ; pour un ticket, « Client comptoir » y met la fiche du client comptoir de l'établissement, que le sélecteur ne propose jamais (`catalogue.md`:63, :64) ; nul seulement pour une vente sans fiche nominative (`factures_client_requis`) |
| Nature de l'opération | `nature_operation` |
| Date de la livraison ou de la prestation ; Premier jour de la prestation | `date_operation_fin` ; `date_operation_debut` |
| Conditions de paiement ; Notes | `conditions_paiement` ; `notes` |
| Adresse, Complément, Code postal, Ville, Pays ou territoire (facturation, livraison) | `facturation_*`, `livraison_*` |
| Expédié par l'établissement / Enlevé par le client | `transport_par` |
| Votre référence ; N° d'engagement ; Code service | `votre_reference` ; `numero_engagement` ; `code_service` |
| Scanner ou taper une référence ; Produit / Service | `lignes_facture.produit_id` / `service_id` (référence cherchée sur l'index de la fiche, établissement actif) |
| Quantité ; PU TTC ; TVA % ; Remise % | `quantite` ; `prix_unitaire_ttc` ; `taux_tva` ; `remise_pourcentage` |
| PU HT (lecture) | calculé (PU HT affiché) |
| Remise sur le total % ou € | calculé dans `remise_sur_le_total` et `part_remise_totale` |
| Exonérée, Motif d'exonération | `motif_exoneration` (`mention_exoneration` copiée) |
| Débours : Référence de la pièce, Montant | ligne `nature = 'debours'`, `reference_piece_debours`, `montant_ttc` |
| Mode de la facture (Sur place, À emporter) | `mode_restauration` (et de chaque ligne) |
| Client et immeuble, Nature des travaux, Travaux d'urgence | `immeuble_adresse`, `nature_travaux`, `travaux_urgence` |
| Réparation ou entretien (ligne) ; Cession d'un bien d'investissement ; TVA sur le prix total | `reparation_entretien` ; `cession_bien_investissement` ; `tva_sur_prix_total` |
| Livraison ou exécution en Corse | `livraison_en_corse` |
| Devis certifié ; certification portée sur la facture | `certification_sur_la_facture` ; devis : `devis_id` |
| Adresse du chantier, Travaux dans un logement, Retenue de garantie, Situation | `chantiers` (proposée : section 9, point 6) ; `retenue_garantie` calculée ; `travaux_logement` copié du service |
| Hébergement, Personnes, Arrivée, Départ, Exonérés, N° de déclaration du meublé | `sejours`, `hebergements` (proposées : section 9, point 7) ; ligne `taxe_sejour` calculée |
| Vente à distance au taux du pays (N7.14) | `territoire_tva = 'union_europeenne'`, `pays_tva`, `taux_tva` du pays ; refus d'après le cumul de la société (le refus seul, sans montant : `isolation-espace-de-la-societe.md`) |
| VIES indisponible (E4.10) | `consultation_vies_id` |
| Client « Vente sans fiche nominative », sans « Créer » ni « Chercher un client », et son aide (E21.4) | `sans_fiche_nominative` (`donnees-personnelles.md:46`) : facture à un particulier sans `client_id` ni copie du client, qui porte au moins une ligne au motif des soins à finalité thérapeutique, d'autres lignes taxées restant permises ; la garde d'émission refuse une vente de soins à un particulier qui porte sa fiche (essayés) ; l'aide est un texte fixe |
| Totaux affichés pendant la saisie | aperçu de l'écran, jamais enregistré ; le brouillon ne garde que la saisie, ses montants et ses totaux s'écrivent une fois, à l'émission, par `CalculerVente` (`documents-de-vente.md:121`) |

### Modèles répétés : N26.5, N6.13, N6.14, N6.15

- Tables proposées (section 9, point 1 ; `factures.tables-proposees.json`). Proposition pour leurs index : liste par `(etablissement_id, etat, prochaine_date, id)` (onglets Tous, Actifs, Suspendus, Arrêtés aux deux largeurs, section 9, point 22, option a ; tri « Prochaine date ») ; factures préparées par `(etablissement_id, modele_repete_id, periode_debut)` de `preparations_modele_repete` ; N6.14 et N6.15 vont d'un brouillon à sa préparation par `factures.preparation_modele_repete_id` (colonne proposée) ; « Modèle répété à revoir » (`tableau-de-bord.md:22`) : `issue`, `raison`, `revue_le` de la préparation et son index partiel, colonnes reprises de la proposition de etablissement/tableau-de-bord.
- N26.5, N6.13 : Client, Lignes du modèle, Rythme, Prochaine date, Fin, Période proposée, État, Auteur → colonnes du modèle ; « Lignes du modèle » calculé (nombre et premier libellé).
- N6.14 : Client, Service ou produit, Rythme, Jour du mois, Première date, Fin, Prix TTC → colonnes saisies du modèle ; « Factures préparées » (Facture, Période, État) → préparations, la facture par son `numero`.
- N6.15 « À émettre » : brouillons, préparés ou saisis à la main, `factures_brouillons_idx` (vendeur : `factures_brouillons_vendeur_idx`) joint aux préparations ; Client, Période, Montant TTC, Préparation (« par un compte » ou par le modèle) ; « Choisir ce brouillon » (case, sans appel au serveur) ; « Émettre la sélection » : une émission par brouillon, chacune avec son jeton.

### Bon de livraison : N7.12, N7.13

- N7.12 : Document d'origine (`numero`, `client_nom`, `date_emission`) ; Biens à livrer (`lignes_facture` de `nature = 'bien'`, `reference`, `description`, « sur la facture » = `quantite`) ; Quantité saisie : calculée et contrôlée (≤ quantité de la ligne, refus N7.12-refus-quantite) ; aucun bien : message. Rien ne s'enregistre ni n'appelle le serveur : impression par le navigateur (`documents-de-vente.md:130`).
- N7.13 : Client, Adresse de livraison (`livraison_*`, à défaut `client_adresse`), Document d'origine ; Référence, Article, Quantité imprimées.
