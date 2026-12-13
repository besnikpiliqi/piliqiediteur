# Partie 6 · Caisse et ventes

Tickets, factures, devis, avoirs, paiements et clôtures, tous d'un établissement. Toute vente se calcule une fois, à son enregistrement, depuis les prix TTC, ligne par ligne ; les montants sont en centimes et rien ne se recalcule ensuite. Les clôtures mensuelle et d'exercice et leur archive signée s'ajoutent (S147). L'argent d'un rachat payé en espèces sort de la caisse de la personne qui l'inscrit (Q4 A). Les acomptes reçus avant la facture (S20) et le dépôt-vente (S23) n'ont pas de table dans le cahier aujourd'hui : ils attendent l'étude des points de loi.

| Table | Niveau | État | Rôle |
| --- | --- | --- | --- |
| [`postes_reconnus`](postes_reconnus.md) | Établissement | à changer | PosteReconnu · BelongsToEtablissement |
| [`clotures_caisse`](clotures_caisse.md) | Établissement | à changer | totaux en centimes ; seule exception à l'ajout seul : le retrait d'un ticket Z qui n'a pas été produit par la clôture de sa journée, par la procédure de l'éditeur (G5) |
| [`clotures_caisse_personnelles`](clotures_caisse_personnelles.md) | Établissement | à changer | montants en centimes ; les rachats payés en espèces sortent de la caisse et se comptent à la fermeture (Q4 A) |
| [`clotures_caisse_personnelles_factures`](clotures_caisse_personnelles_factures.md) | Établissement | existe | aucun : lue par ClotureCaissePersonnelle |
| [`clotures_caisse_personnelles_paiements`](clotures_caisse_personnelles_paiements.md) | Établissement | à changer | aucun : lue par ClotureCaissePersonnelle |
| [`clotures_caisse_personnelles_rachats`](clotures_caisse_personnelles_rachats.md) | Établissement | nouvelle | Le rachat payé en espèces que compte une fermeture de caisse. |
| [`clotures_periodes`](clotures_periodes.md) | Établissement | nouvelle | La clôture mensuelle ou d'exercice d'un établissement, qui additionne ses tickets Z enregistrés. |
| [`archives_fiscales`](archives_fiscales.md) | Établissement | nouvelle | L'archive signée d'une clôture d'exercice ou finale, téléchargeable. |
| [`devis`](devis.md) | Établissement | à changer | montants en centimes, dont le prix du devis de dépannage |
| [`lignes_devis`](lignes_devis.md) | Établissement | à changer | montants en centimes, taux et remise en centièmes de point ; étude de la partie 19 : nom et code de l'unité recopiés du produit, figés (M19.35) |
| [`factures`](factures.md) | Établissement | à changer | totaux en centimes ; la facture née d'un ticket transformé désigne ce ticket (G1) |
| [`lignes_facture`](lignes_facture.md) | Établissement | à changer | montants en centimes, taux et remise en centièmes de point ; la ligne sur la marge garde sa marge, sa TVA et son taux (cahier, partie 4 du 6 décembre 2026 ; S10) ; étude de la partie 19 : nom et code de l'unité recopiés du produit, figés (M19.35) |
| [`preuves_operation`](preuves_operation.md) | Établissement | à changer | PreuveOperation · BelongsToEtablissement |
| [`bordereaux_detaxe`](bordereaux_detaxe.md) | Établissement | existe | BordereauDetaxe · BelongsToEtablissement |
| [`visas_detaxe`](visas_detaxe.md) | Établissement | à changer | VisaDetaxe · BelongsToEtablissement |
| [`annulations_preuve_operation`](annulations_preuve_operation.md) | Établissement | nouvelle | L'annulation d'une preuve de l'opération fausse, avec son motif, en ajout seul (G4). |
| [`annulations_bordereau_detaxe`](annulations_bordereau_detaxe.md) | Établissement | nouvelle | L'annulation d'un bordereau de détaxe, qui le prive de visa, en ajout seul (G10). |
| [`recus_paiement`](recus_paiement.md) | Établissement | existe | RecuPaiement · BelongsToEtablissement |
| [`paiements`](paiements.md) | Établissement | à changer | montant en centimes ; le paiement en ligne et sa contre-passation, enregistrés par PILIQI sans vendeur, portent l'événement du prestataire (G2) |
| [`paiement_allocations`](paiement_allocations.md) | Établissement | à changer | montant en centimes |
| [`lignes_recu_paiement`](lignes_recu_paiement.md) | Établissement | à changer | montants en centimes |
| [`avoirs`](avoirs.md) | Établissement | à changer | totaux en centimes ; l'avoir d'annulation d'un ticket transformé en facture désigne ce ticket (G1) |
| [`lignes_avoir`](lignes_avoir.md) | Établissement | à changer | montants en centimes, taux et remise en centièmes de point ; un avoir rend la marge de sa ligne (S10) ; étude de la partie 19 : nom et code de l'unité recopiés du produit, figés (M19.35) |
| [`avoir_allocations`](avoir_allocations.md) | Établissement | à changer | montant en centimes ; le crédit de l'avoir d'annulation d'un ticket transformé ne s'impute que sur la facture née de ce ticket (G1) |
| [`paniers_caisse`](paniers_caisse.md) | Établissement | existe | PanierCaisse · BelongsToEtablissement |
| [`envois_documents`](envois_documents.md) | Établissement | à changer | l'unicité d'une relance se limite à l'établissement (protocole, point 2) |
| [`tetes_registre_fiscal`](tetes_registre_fiscal.md) | Établissement | existe | TeteRegistreFiscal · BelongsToEtablissement |
| [`enregistrements_fiscaux`](enregistrements_fiscaux.md) | Établissement | existe | EnregistrementFiscal · BelongsToEtablissement |
| [`traces_evenements`](traces_evenements.md) | Établissement | existe | TraceEvenement · BelongsToEtablissement |
| [`actions_traitees`](actions_traitees.md) | Établissement | à changer | ActionTraitee · BelongsToEtablissement |
| [`liens_des_devis`](liens_des_devis.md) | Établissement | à changer | LienDuDevis · BelongsToEtablissement |
| [`reponses_des_devis`](reponses_des_devis.md) | Établissement | existe | ReponseDuDevis · BelongsToEtablissement |
| [`comptes_paiement_en_ligne`](comptes_paiement_en_ligne.md) | Établissement | nouvelle | Le compte de l'établissement chez son prestataire de paiement en ligne, branché par le propriétaire ; ne se crée qu'avec l'accord de l'éditeur sur le prestataire. |
| [`liens_paiement`](liens_paiement.md) | Établissement | nouvelle | Le lien de paiement en ligne d'une facture émise, uuid public et empreinte du secret ; ne se crée qu'avec l'accord de l'éditeur sur le prestataire. |
| [`paiements_en_ligne`](paiements_en_ligne.md) | Établissement | nouvelle | Un passage du client à la page du prestataire et ce qu'il en advient ; seul « reçu » enregistre un paiement ; ne se crée qu'avec l'accord de l'éditeur sur le prestataire. |
| [`remboursements_signales`](remboursements_signales.md) | Établissement | nouvelle | Un remboursement fait chez le prestataire, à noter sur l'avoir ; ne se crée qu'avec l'accord de l'éditeur sur le prestataire. |
| [`versements_prestataire`](versements_prestataire.md) | Établissement | nouvelle | Le versement du prestataire à la banque, net de ses frais, avec ce qu'il porte ; ne se crée qu'avec l'accord de l'éditeur sur le prestataire. |
| [`attestations_editeur`](attestations_editeur.md) | Établissement | nouvelle | L'attestation de l'éditeur d'un établissement, une par version majeure de PILIQI. |
