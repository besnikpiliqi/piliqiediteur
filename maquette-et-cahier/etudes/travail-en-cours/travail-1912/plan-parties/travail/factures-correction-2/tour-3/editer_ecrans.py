import pathlib, sys
S = pathlib.Path('/tmp/claude-0/s/776445562285/scratchpad/plan-parties/sortie/etablissement')

def rep(nom, old, new, n=1):
    p = S / nom
    t = p.read_text(encoding='utf-8')
    c = t.count(old)
    if c != n:
        sys.exit(f'{nom}: {c} occurrence(s) au lieu de {n} pour : {old[:90]!r}')
    p.write_text(t.replace(old, new), encoding='utf-8')

E = 'factures.ecrans.md'
rep(E, "nuitées (fenêtre « Séjour » de etablissement/hebergement)", "nuitées (fenêtre « Séjour » N8.2 de etablissement/caisse)")
rep(E, "ici les écrans en bref (venus du fichier principal), les droits et les familles de boutons",
       "ici les écrans en bref (venus du fichier principal), les fonctions et le forfait, les droits et les familles de boutons")
rep(E, "| `facture.create` | `factures` (client_id, type_client, nature_operation, livraison_*, date_operation_debut, date_operation_fin, conditions_paiement, notes, cree_par, cree_par_nom, statut « brouillon », numero nul) et `lignes_facture`, saisie seule (produit_id ou service_id, nature, quantite, prix_unitaire_ttc, taux_tva, remise_pourcentage, motif_exoneration, reference_piece_debours, ordre ; montant_ht, montant_tva, montant_ttc et chiffre_affaires_ht vides jusqu'à l'émission, `lignes_facture_montants_ensemble`) |",
       "| `facture.create` | `factures` : la saisie, colonnes du `$fillable` de `Facture` (client_id, sans_fiche_nominative, nature_operation, mode_restauration, livraison_en_corse, travaux_urgence, certification_sur_la_facture, immeuble_adresse, nature_travaux, date_operation_debut, date_operation_fin, facturation_*, livraison_*, transport_par, votre_reference, numero_engagement, code_service, conditions_paiement, notes), et, posées par l'action, societe_id, etablissement_id, nature_document, type_client, cree_par, cree_par_nom, statut « brouillon », numero nul ; `lignes_facture`, saisie seule : colonnes du `$fillable` de `LigneFacture` (produit_id ou service_id, quantite, prix_unitaire_ttc, taux_tva, remise_pourcentage, motif_exoneration, reparation_entretien, cession_bien_investissement, tva_sur_prix_total, reference_piece_debours), et, posées par l'action, societe_id, etablissement_id, facture_id, ordre, nature, reference, description, unite_nom, unite_code (copiées de la fiche), territoire_tva ; prix_unitaire_ht_millioniemes reste à 0, et montant_ht, montant_tva, montant_ttc, chiffre_affaires_ht vides, jusqu'à `CalculerVente` à l'émission (`lignes_facture_montants_ensemble`) |")
rep(E, "- La tâche de préparation des modèles (toutes les heures, `documents-de-vente.md`:119) écrit chaque brouillon par `CreerFactureAction`, dans le contexte de chaque établissement, filtrée par lui.\n",
       "- La tâche de préparation des modèles (toutes les heures, `documents-de-vente.md`:119) écrit chaque brouillon par `CreerFactureAction`, dans le contexte de chaque établissement, filtrée par lui.\n"
       "\n### Fonctions et forfait\n\n"
       "- La caisse et les factures sont dans le forfait (`abonnements-formules.md`:20) : hors « Paiement par lien », aucun bouton de cette partie ne dépend d'une fonction. cahier/5 L83 (« quatre formules ») ne s'applique plus : le forfait et les fonctions de `abonnements-formules.md`:19 le remplacent ; aucune page de la partie ne nomme de formule (la « formule à prix unique » de E8.3 est une offre d'hébergement).\n"
       "- « Paiement par lien » (`abonnements-formules.md`:26) : « Lien de paiement » (K1) et ses gestes appellent `GardeDesFonctions` de societe/fonctions-et-options, qui rend oui ou non pour ce jour dans la transaction du geste, seule lecture des fonctions depuis un établissement (`abonnements-formules.md`:31, :55). Sans elle : « « Paiement par lien » n'est pas dans votre abonnement. » et « Ajoutez-la dans l'espace de la société, page « Abonnement ». », sans bouton ni montant, le geste refusé du même message. Dans l'établissement d'un cabinet, rien ne se cache ni ne se refuse tant que sa page dédiée n'est pas faite (`abonnements-formules.md`:27). Décision de l'éditeur à écrire dans les règles : section 9, point 21 du fichier principal.\n"
       "- « Devis en ligne » (`abonnements-formules.md`:21) garde l'envoi d'un devis par e-mail et son lien de réponse, gestes de etablissement/devis ; aucun bouton de cette partie n'envoie un devis : la fiche d'une facture tirée d'un devis n'en montre que `devis_numero` et `devis_accepte_le`, et « Accepter », « Refuser », « Retirer le lien de réponse », « Devis » de N7.3 sont des pages de etablissement/devis (`factures.ecrans-2.md`).\n")

E2 = 'factures.ecrans-2.md'
rep(E2, "- Écart de la maquette : au téléphone, la liste montre les onglets Tous, Actifs, Suspendus, Arrêtés que N6.13 n'a pas à 1280 pixels ; le code suit `ecrans.md:36` (une liste de l'établissement s'affiche en cartes sur un téléphone) : un seul écran, avec ces onglets, dont N26.5 est la largeur de 390 ; image à refaire accepter (protocole, point 8).",
        "- Écart de la maquette : modeles-factures-repetees (390 pixels) montre les onglets Tous, Actifs, Suspendus, Arrêtés, que N6.13 n'a pas à 1280 pixels ; le code suit la section 9, point 22 du fichier principal (option a : un seul écran, ces quatre onglets aux deux largeurs, en cartes sur un téléphone, `ecrans.md:36`) ; image à refaire accepter (protocole, point 8).")
rep(E2, "- Écart de la maquette : la liste n'a pas les onglets Tous, Actifs, Suspendus, Arrêtés de N26.5 ; le code suit `ecrans.md:36` : la même liste à toute largeur, avec ces onglets ; image à refaire accepter (protocole, point 8).",
        "- Écart de la maquette : modeles-repetes, modeles-repetes-vendeur et modeles-repetes-vide n'ont pas les onglets Tous, Actifs, Suspendus, Arrêtés de N26.5 ; le code suit la section 9, point 22 du fichier principal (option a : ces quatre onglets aux deux largeurs) ; image à refaire accepter (protocole, point 8).")
rep(E2, "onglets des modèles répétés au téléphone (N26.5)",
        "onglets Tous, Actifs, Suspendus, Arrêtés des modèles répétés à 1280 et à 390 pixels (N6.13, N26.5 ; section 9, point 22)")
print('écrans : fait')
