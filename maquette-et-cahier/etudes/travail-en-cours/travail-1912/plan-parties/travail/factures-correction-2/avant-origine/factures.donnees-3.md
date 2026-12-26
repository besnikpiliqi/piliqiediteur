---
paths:
  - "app/Domain/Facturation/**/*{Facture,ModeleRepete,BonDeLivraison,Preuve,Detaxe,Bordereau,Regularisation,NatureOperation,CategorieOperation,TransportPar,SequenceDocument,IdentiteDeLaSociete,Transmission}*"
  - "app/Filament/App/**/*{Facture,ModeleRepete,BonDeLivraison,Preuve,Detaxe,Bordereau,Regularisation,NatureOperation,CategorieOperation,TransportPar,SequenceDocument,IdentiteDeLaSociete,Transmission}*"
  - "app/Policies/*{Facture,ModeleRepete,BonDeLivraison,Preuve,Detaxe,Bordereau,Regularisation,NatureOperation,CategorieOperation,TransportPar,SequenceDocument,IdentiteDeLaSociete,Transmission}*"
  - "tests/**/*{Facture,ModeleRepete,BonDeLivraison,Preuve,Detaxe,Bordereau,Regularisation,NatureOperation,CategorieOperation,TransportPar,SequenceDocument,IdentiteDeLaSociete,Transmission}*"
  - "resources/views/**/*facture*"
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
---
# Données de la partie etablissement/factures (fin)

Suite de `factures.donnees.md` et `factures.donnees-2.md`.

## Tables d'autres parties

### Tables lues

Une table d'un établissement lue dans l'établissement actif, ou une table de la société lue dans la société de l'établissement actif, reste dans la portée (`EtablissementScope`, `SocieteScope` : `isolation-et-lectures.md:20`, `:30`) : aucune ligne des lectures permises n'est alors nécessaire. Chaque lecture porte le filtre explicite de l'établissement ou de la société.

| Table | Partie propriétaire | Colonnes lues | Portée ou lecture permise |
|---|---|---|---|
| etablissements | societe/etablissements | code, nom, adresse, siret, territoire, activités cochées, coordonnées, mentions des factures, échéance par défaut | établissement actif |
| affectations | etablissement/equipe-de-l-etablissement | comptes de l'établissement, « Je vends moi-même ici », autorisations (vendre, remises, noter les preuves et les bordereaux) | établissement actif |
| societes | societe/identite | identité légale (copiée dans `emetteur_*` à l'émission), état (suspendue, résiliée), validation | société de l'établissement ; `isolation-et-lectures.md:52` |
| regimes_tva_societe | societe/parametres-fiscaux | régime de TVA à la date, option pour les débits, franchise, motifs déclarés, numéro TGCA | société de l'établissement |
| taux_tva_territoires | societe/parametres-fiscaux | liste datée des taux par territoire | table du site, sans donnée d'une société |
| users | societe/comptes | nom (copié dans `cree_par_nom`), rôle (gardes) | société de l'établissement |
| clients | etablissement/clients | nom, adresses, SIREN, SIRET, n° de TVA, n° TGCA, pays, type, conditions et échéance | établissement actif |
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
| fonctions_societe | societe/fonctions-et-options | oui ou non d'une fonction ce jour-là, par la garde commune | point 12 du fichier principal |
| lettres_mission | cabinet/mission | version signée de la lettre du dossier, pour l'acompte (provision sur honoraires) d'un établissement de cabinet (`documents-de-vente.md:109`) | société de l'établissement actif (le cabinet), `SocieteScope` |
| liens_cabinet, autorisations_cabinet, etablissements_cabinet, dossiers_cabinet, equipes_dossier | societe/cabinet-comptable, cabinet/dossiers, cabinet/membres-et-equipes | lien actif, case, établissements ouverts, dossier, rôles (fonctions de `factures.donnees-2.md`) | dans les seules fonctions de la base (point 17) |
| chantiers, situations, séjours, hébergements, attestations d'assurance | absentes de parties.json | client, adresse, avancement, retenue ; arrivée, départ, nuits, personnes, exonérés, n° du meublé ; attestation qui couvre l'établissement (`isolation-et-lectures.md:39`) | point 5 : tables à nommer et à ranger |
| modèles répétés et leurs préparations | absentes de parties.json | Client, Lignes, Rythme, Prochaine date, Fin, État, Auteur ; Facture, Période, État | point ouvert 2 du fichier principal |

### Tables écrites

Jamais directement : chaque écriture passe par l'action de la partie propriétaire, dans la transaction du geste. Les noms suivis de « Action » existent dans le code actuel ; les autres sont proposés, à fixer par la partie propriétaire (règles communes de `factures.donnees.md`).

| Table | Partie propriétaire | Action appelée | Geste |
|---|---|---|---|
| actions_traitees | commun/demandes-repetees | `EnregistrerJeton` | « Créer », « Émettre », « Encaisser », « Transformer en facture », « Émettre la sélection », « Noter le bordereau », etc. |
| journal_audit | commun/emails-audit-et-fichiers | `InscrireAuJournal` | émission, prix sous le seuil, remise, preuve, visa, annulation |
| traces_evenements | etablissement/caisse-securisee | `InscrireEvenement` | émission d'un ticket ou d'une facture, transformation |
| mouvements_stock | etablissement/produits | `SortirDuStock` | émission avec un article suivi |
| paiements, paiement_allocations | etablissement/paiements | `EnregistrerPaiementAction`, `EncaisserEnPlusieursModesAction`, `ContrePasserPaiementAction` | « Encaisser », « Contre-passer » |
| avoirs, lignes_avoir | etablissement/avoirs | `EmettreAvoirAction`, `ImputerAvoirSurSesFacturesAction`, `RegulariserUneExonerationNonProuveeAction`, `AnnulerEtRefaire` | « Avoir », « Annuler et refaire », « Régulariser la vente », « Rembourser la détaxe » |
| envois_documents | etablissement/relances | `EnvoyerDocumentAction`, `Relancer` | « Envoyer par e-mail », « Relancer » |
| liens_paiement | etablissement/lien-de-paiement | `CreerLien`, `RetirerLien` | « Nouveau lien », retrait |
| transmissions_pdp | societe/facture-electronique | `Transmettre`, `Redeposer`, `RelancerLaTransmissionAction` | émission, « Redéposer », « Retransmettre » |
| totaux_factures_jour | societe/fonctions-et-options (point 1 du fichier principal, option a) | `CompterFacture` (proposé) | émission d'une facture comptée |
| totaux_a_encaisser | etablissement/paiements | `RegistreAEncaisser` (proposé) | émission : nombre et restant dû par échéance (`vitesse-et-tables-de-totaux.md:34`) |
| totaux_pieces_jour | etablissement/factures-d-achat | `CompterPiece` (proposé) | émission d'une facture ou d'un ticket : une pièce du jour (`vitesse-et-tables-de-totaux.md:37`) |
| écritures de la comptabilité | societe/ecritures | `GenererEcriture` | émission (avec la fonction « Comptabilité ») |

En sens inverse, `factures.total_paye`, `total_credite`, `restant_du`, `retenue_payee`, `statut` et `etat_transmission`, et les tables de totaux de cette partie, ne s'écrivent que par `ReporterReglement`, `NoterTransmission` et `RegistreDesTotaux` de cette partie, appelées par les actions des parties paiements, avoirs et facture électronique.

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
| Vendeur sans `facture.view_toutes` | filtre `cree_par` : tri par défaut sur `factures_vendeur_idx`, « À émettre » sur `factures_brouillons_vendeur_idx` ; ses autres tris n'ont pas d'index qui commence par le vendeur (point 16) |
| Numéro, Client, TTC, Reste dû, Échéance, Créée par | `numero`, `client_nom` (« Client comptoir » si nul pour un ticket, « Vente sans fiche nominative » si `sans_fiche_nominative`), `total_ttc`, `restant_du` (« — » en brouillon), `date_echeance`, `cree_par_nom` |
| Statut affiché | `statut`, « En retard » calculé : émise, `restant_du > 0` et `date_echeance` < jour de l'établissement |
| « À faire » d'une ligne | calculé : brouillon → « À émettre » ; en retard → « Relancer » ; preuve attendue → état de preuve (table proposée) |
| Tuile « Tout » / « Factures » / « Tickets » (nombres) | `totaux_ventes_jour` (nombres de la période) ; brouillons comptés à part sur `factures_brouillons_idx` |
| Tuile « Ventes » (n factures · n tickets) | `totaux_ventes_jour`, période affichée |
| Tuile « À encaisser » (montant, factures ouvertes) ; « En retard » (montant, factures échues) | `totaux_a_encaisser`, retard calculé à la lecture (`vitesse-et-tables-de-totaux.md:34`) |
| Tuile « À émettre » (n brouillons) | `count(*)` sur `factures_brouillons_idx` (vendeur : `factures_brouillons_vendeur_idx`) |
| « Voir le brouillon », « Voir TK-… » | uuid de la ligne |
| « Modèles répétés » | point 2 du fichier principal |
| F12.9 : création et « Aperçu du PDF » | champs de « Créer Facture » ci-dessous ; aperçu calculé, rien d'enregistré |
| N7.5 (observateur) : mêmes colonnes, sans geste | mêmes index |

### Fiche d'un ticket ou d'une facture : C9.1, E6.3, E7.6, E8.4, E9.3, E12.6, E23.1, E23.2, E23.3, F6.10, F6.16, F7.7, F9.1, N23.1, N23.3, N23.13, N6.1, N7.3, N7.4, N7.6, N7.7, N9.7

- Ouverture : `(etablissement_id, uuid)` unique ; lignes par `(etablissement_id, facture_id, ordre)`.

| Donnée affichée | Source |
|---|---|
| Numéro, Client, Émise le / Date, Échéance, Créée par / Vendeur | `numero`, `client_nom` (« Vente sans fiche nominative » si `sans_fiche_nominative` ; + pays, n° de TVA : `client_pays`, `client_numero_tva`), `date_emission` au fuseau du territoire, `date_echeance` (« — » si nulle : ticket, ou particulier réglé à l'émission ; toujours une date pour une facture à un professionnel, `documents-de-vente.md:105`), `cree_par_nom` |
| Statut (« Émise », « Envoyée », « Partiellement payée », « Payée », « En retard », « Payée hors retenue ») | `statut` ; « En retard » calculé comme ci-dessus ; « Payée hors retenue » calculé : `statut = 'payee'` et `retenue_payee < retenue_garantie` |
| Devis d'origine | `devis_numero`, `devis_accepte_le` |
| Nature de l'opération | `nature_operation` ; « Facture de situation » : lien vers la situation (point 5, chantiers) |
| Lignes : Référence, Article, Quantité, PU HT, PU TTC, Remise, Taux TVA, Total HT, TVA, Total TTC | `reference`, `description`, `quantite`, PU HT calculé d'un article (`prix-et-tva.md`, « PU HT affiché »), `prix_unitaire_ttc`, `remise` + `part_remise_totale`, `taux_tva`, `montant_ht`, `montant_tva`, `montant_ttc` ; ligne sur la marge : ni PU HT ni TVA |
| Taux, Base HT, TVA | calculé : somme par `taux_tva` des lignes enregistrées au régime normal |
| Total HT, Total TVA, Total TTC ; Payé ; Crédité par avoir ; Restant dû ; Trop-perçu | `total_ht`, `total_tva`, `total_ttc` ; `total_paye` ; `total_credite` ; `restant_du` ; trop-perçu = `−restant_du` quand négatif |
| Paiements (Nature, Reçu le, Mode, Montant imputé, Référence, N° du reçu) | `paiements`, `paiement_allocations`, `recus_paiement` (etablissement/paiements) |
| Acomptes (Acompte, Date, TTC, TVA à 20 %) (E6.3) | `factures` de nature acompte du même `devis_id` (`factures_devis_idx`) ou, dans un cabinet, de la même `lettre_mission_id` (`factures_lettre_mission_idx`) ; `acomptes_deduits_ttc`, `acomptes_deduits_tva` |
| Situation (Ligne, Avancement cumulé, TTC de la situation) (E8.4) ; retenue | tables de chantier (point 5) ; `retenue_garantie`, `retenue_payee`, retenue à encaisser calculée (`retenue_garantie − retenue_payee`, hors « Restant dû ») |
| Envois (Date et heure, Nature, Destinataire, État) (E7.6, E23.1, N23.1, N23.3, N23.13) | `envois_documents` |
| Lien de paiement (Date et heure, Montant, Moyen, État) (E23.1, E23.2, E23.3, N23.1, N23.13) | `liens_paiement` |
| Circuit réglementaire, Statut / État de transmission, Référence de dépôt, Motif en clair, historique (Quand, État, Détail) (C9.1, F9.1, N9.7, N7.3) | `etat_transmission` ; `transmissions_pdp`, `evenements_transmission_pdp` |
| Preuves (Type, Référence, Date, Établie par, Notée par, Pièce) (N7.4) ; « N° de TVA du client » | `preuves_operation_facture_idx` ; annulée : `annulations_preuve_operation` ; Pièce : point 4 ; `client_numero_tva` |
| Fenêtre « Noter une preuve » | Type → `type` ; Référence → `reference` ; Date → `date_document` ; Établie par → `emetteur` ; Motif d'annulation → `annulations_preuve_operation.motif` |
| Détaxe (N7.6) : Bordereau, Tickets couverts, Total TTC (figé), Visa à obtenir au plus tard le, Noté par, Visa noté le, Annulation notée le, Nouveau bordereau, Vente | `bordereaux_detaxe` par `tickets_bordereau_detaxe` (index `(etablissement_id, facture_id)`) ; `visas_detaxe` ; `annulations_bordereau_detaxe` ; Vente : `nature_operation` et motif de la ligne |
| Fenêtres « Noter le bordereau », « Noter le visa », « Noter l'annulation » | `numero` ; `date_visa` ; `date_annulation`, `numero_nouveau_bordereau` ; tickets choisis → `tickets_bordereau_detaxe` |
| « Rembourser la détaxe », « Régulariser la vente » (N7.7), « Annuler et refaire » (C9.1) | actions de etablissement/avoirs ; « Vente déjà régularisée » : état de preuve « Régularisée » (point 3) |
| « Transformer en facture » (N6.1) | `ticket_transforme_id`, unique partiel ; champs client du formulaire |
| Règlement (F6.10, N7.6 : « Carte bancaire · 218,90 € ») | `paiements` du ticket |
| E12.6 : occasion (ligne du livre, lot, reprise, vente de 10 000 € ou plus) | `lignes_facture.regime_tva`, `prix_achat_objet`, `produit_id` (objets_rachetes : etablissement/livre-de-police) ; avertissement calculé sur `total_ttc` |
| Fenêtres « Encaisser », « Contre-passer le paiement », « Envoyer par e-mail », « Relancer », « Aperçu de l'e-mail », « Redéposer », « Retransmettre » | champs des parties paiements, relances, lien de paiement, facture électronique |

### « Créer Facture » : C8.2, E4.4, E4.10, E6.9, E6.15, E7.8, E8.3, E9.5, E21.4, F6.7, F7.1, F7.2, N7.14 (et le formulaire de F12.9 et E12.6)

| Champ saisi | Colonne |
|---|---|
| Client (« Chercher un client », « Nouveau client », « Client comptoir ») | `client_id` (relu dans l'établissement actif) ; nul pour un ticket |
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
| Adresse du chantier, Travaux dans un logement, Retenue de garantie, Situation | tables de chantier (point 5) ; `retenue_garantie` calculée ; `travaux_logement` copié du service |
| Hébergement, Personnes, Arrivée, Départ, Exonérés, N° de déclaration du meublé | séjour (point 5) ; ligne `taxe_sejour` calculée |
| Vente à distance au taux du pays (N7.14) | `territoire_tva = 'union_europeenne'`, `pays_tva`, `taux_tva` du pays ; refus d'après le cumul de la société (le refus seul, sans montant : `isolation-espace-de-la-societe.md`) |
| VIES indisponible (E4.10) | `consultation_vies_id` |
| Client « Vente sans fiche nominative », sans « Créer » ni « Chercher un client », et son aide (E21.4) | `sans_fiche_nominative` (`donnees-personnelles.md:46`) : facture à un particulier sans `client_id` ni copie du client, qui porte au moins une ligne au motif des soins à finalité thérapeutique, d'autres lignes taxées restant permises ; la garde d'émission refuse une vente de soins à un particulier qui porte sa fiche (essayés) ; l'aide est un texte fixe |
| Totaux affichés pendant la saisie | calculés par `CalculerVente`, enregistrés à « Créer » |

### Modèles répétés : N26.5, N6.13, N6.14, N6.15

- Tables absentes de parties.json (point ouvert 2 du fichier principal). Proposition pour leurs index : liste par `(etablissement_id, etat, prochaine_date, id)` (onglets Tous, Actifs, Suspendus, Arrêtés, tri « Prochaine date ») ; factures préparées par `(etablissement_id, modele_id, periode_debut)`.
- N26.5, N6.13 : Client, Lignes du modèle, Rythme, Prochaine date, Fin, Période proposée, État, Auteur → colonnes du modèle ; « Lignes du modèle » calculé (nombre et premier libellé).
- N6.14 : Client, Service ou produit, Rythme, Jour du mois, Première date, Fin, Prix TTC → colonnes saisies du modèle ; « Factures préparées » (Facture, Période, État) → préparations, la facture par son `numero`.
- N6.15 « À émettre » : brouillons, préparés ou saisis à la main, `factures_brouillons_idx` (vendeur : `factures_brouillons_vendeur_idx`) joint aux préparations ; Client, Période, Montant TTC, Préparation (« par un compte » ou par le modèle) ; « Choisir ce brouillon » (case, sans appel au serveur) ; « Émettre la sélection » : une émission par brouillon, chacune avec son jeton.

### Bon de livraison : N7.12, N7.13

- N7.12 : Document d'origine (`numero`, `client_nom`, `date_emission`) ; Biens à livrer (`lignes_facture` de `nature = 'bien'`, `reference`, `description`, « sur la facture » = `quantite`) ; Quantité saisie : calculée et contrôlée (≤ quantité de la ligne, refus N7.12-refus-quantite) ; aucun bien : message. Rien ne s'enregistre ni n'appelle le serveur : impression par le navigateur (`documents-de-vente.md:130`).
- N7.13 : Client, Adresse de livraison (`livraison_*`, à défaut `client_adresse`), Document d'origine ; Référence, Article, Quantité imprimées.

## Points ouverts de cette section

1. Compte des factures : écrit par `CompterFacture` de societe/fonctions-et-options (option a du point 1 du fichier principal), qui reçoit `facture_rectifiee_id` et `facture_remplacee_id` pour exclure les factures qui en remplacent une.
2. `tickets_bordereau_detaxe` à ajouter à parties.json ; `bordereaux_detaxe.facture_id` retiré de la migration existante.
3. Table de l'état de preuve (`territoires-et-ventes-hors-de-france.md:97`) et état « Régularisée ».
4. Pièce d'une preuve (lien vers les fichiers reçus).
5. Tables des modèles répétés ; tables des chantiers, situations, séjours, hébergements et attestations d'assurance, absentes de parties.json.
6. Lecture de `fonctions_societe` depuis un panneau d'établissement par la garde commune, à écrire dans les lectures permises.
7. Trace d'une reprise des totaux de la nuit (message de 30 jours).
8. Noms des rôles et des réglages de la base, à aligner sur le fichier commun ; `garde_auteur_de_l_etablissement`, `garde_ajout_seul`, `jour_de_l_etablissement`, `sans_casse_ni_accents` au fichier commun.
9. Valeurs de `totaux_ventes_taux_jour.nature`, à confirmer avec declaration-de-tva et facture-electronique.
10. Écrans F7.7, N7.4 et N7.7 : la fiche d'une facture payée à un professionnel (Sunrise Trading Ltd, Handyteile Berlin GmbH) montre « Échéance — », quand `documents-de-vente.md:105` veut une échéance sur toute facture à un professionnel et que `factures_echeance_d_un_professionnel` l'exige : la fiche codée montrera la date enregistrée ; l'image est à corriger. Valeur `soins_therapeutiques` du motif (E21.4) et colonne de la case « Je vends moi-même ici » d'`affectations` : à nommer par leurs parties.
11. Avoir sur une facture qui porte une retenue de garantie : l'annulation entière de l'exemple de 12 000,00 € (net 11 400,00 €) donnerait un restant dû de −600,00 €, faux trop-perçu ; la part d'un avoir qui va sur `total_credite` et celle qui éteint la retenue (`retenue_payee` ou une colonne à part) se décident avec etablissement/avoirs et la partie des chantiers.
12. Écarts avec cahier/2, sans changer aucune décision : `societe_id` ajouté partout ; `varchar` devenu `text` avec contrôle ; `uuidv7()` ; horodatages non nuls ; `CASCADE` devenu `RESTRICT` ; unicité de la facture rectifiée limitée à l'établissement ; `facture_remplacee_id` et `lettre_mission_id` ajoutées ; `sequences_documents` en (série, année) au lieu de `period_key`/`type_document`, sans `prefixe` ; « En retard » calculé, jamais enregistré ; `restant_du`, `total_paye`, `total_credite`, `etat_transmission` enregistrés pour les tris et les filtres ; `nature_document` ; émetteur figé en colonnes typées ; pas de devise (l'euro partout) ; « magasin » renommé « établissement ».
13. Recherche « contient » : `tables-de-la-base.md:106` (index par trigrammes lu par une fonction) et `:141` (politique du rôle des migrations limitée aux lignes de sa règle) ne tiennent pas ensemble : limitée à l'établissement du contexte, la politique empêche l'index (essai de la relecture, C11). Recommandation (a) : `factures_recherche_par_nom FOR SELECT TO piliqi_migrations USING (true)`, la fonction filtrant elle-même l'établissement du contexte (essayé) ; toute autre fonction du rôle des migrations sur `factures` filtre alors elle-même société, lien et colonnes, ce que font celles de cette partie. (b) : un quatrième rôle propriétaire de la seule fonction de recherche, contraire aux trois rôles de `tables-de-la-base.md:160`.
14. `lettres_mission` (cabinet/mission, rang 56 de `donnees/tables-ordre.txt`) doit être créée avant `factures` (rang 26), dont la clé `factures_lettre_mission_fk` la vise ; ses seules dépendances (`dossiers_cabinet`, rang 14, `societes`, `users`) le permettent. Recommandation (a) : refaire `tables-ordre.txt` avec cette clé.
15. Preuves d'opération hors de l'établissement : ni « Ventes et achats » de l'espace de la société (`isolation-espace-de-la-societe.md:41`) ni celle d'un cabinet (`isolation-cabinets.md:23`) ne nomment les preuves ; aucune lecture n'est donc prévue. Recommandation (a) : les ajouter aux pièces de ces deux lectures (le cabinet par une fonction de la base), si l'éditeur le veut.
16. Tris d'un vendeur sans `facture.view_toutes` : seuls l'ordre par défaut et « À émettre » ont un index qui commence par le vendeur ; les tris Numéro, Client, Statut, TTC, Reste dû, Échéance et Transmission trieraient ses lignes en mémoire, ce que `tables-de-la-base.md:101` refuse. Recommandation (a) : les index `(etablissement_id, cree_par, X, id)` de ces sept tris ; (b) : la liste du vendeur n'offre que l'ordre par défaut (image à faire accepter).
17. Noms supposés des tables du cabinet que lisent les fonctions : clé `factures` de la case de `autorisations_cabinet`, état `actif` de `liens_cabinet`, colonne `client_id` de `dossiers_cabinet` (fiche client du dossier dans son établissement de facturation), rôles de `equipes_dossier`, et la page de « Ventes et achats ». Recommandation (a) : societe/cabinet-comptable, cabinet/dossiers et cabinet/membres-et-equipes les nomment, avec les politiques du rôle des migrations sur leurs tables ; cette partie s'y aligne.
