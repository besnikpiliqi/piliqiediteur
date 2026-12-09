# Partie 6 · Caisse et ventes

Tickets, factures, devis, avoirs, paiements et clôtures, tous d'un établissement. Toute vente se calcule une fois, à son enregistrement, depuis les prix TTC, ligne par ligne ; les montants sont en centimes et rien ne se recalcule ensuite. Les clôtures mensuelle et d'exercice et leur archive signée s'ajoutent (S147). L'argent d'un rachat payé en espèces sort de la caisse de la personne qui l'inscrit (Q4 A). Les acomptes reçus avant la facture (S20) et le dépôt-vente (S23) n'ont pas de table dans le cahier aujourd'hui : ils attendent l'étude des points de loi.

| Table | Niveau | État | Rôle |
| --- | --- | --- | --- |
| [`postes_reconnus`](postes_reconnus.md) | Établissement | existe | PosteReconnu · BelongsToEtablissement |
| [`clotures_caisse`](clotures_caisse.md) | Établissement | à changer | totaux en centimes |
| [`clotures_caisse_personnelles`](clotures_caisse_personnelles.md) | Établissement | à changer | montants en centimes ; les rachats payés en espèces sortent de la caisse et se comptent à la fermeture (Q4 A) |
| [`clotures_caisse_personnelles_factures`](clotures_caisse_personnelles_factures.md) | Établissement | existe | aucun : lue par ClotureCaissePersonnelle |
| [`clotures_caisse_personnelles_paiements`](clotures_caisse_personnelles_paiements.md) | Établissement | existe | aucun : lue par ClotureCaissePersonnelle |
| [`clotures_caisse_personnelles_rachats`](clotures_caisse_personnelles_rachats.md) | Établissement | nouvelle | Le rachat payé en espèces que compte une fermeture de caisse. |
| [`clotures_periodes`](clotures_periodes.md) | Établissement | nouvelle | La clôture mensuelle ou d'exercice d'un établissement, qui additionne ses tickets Z enregistrés. |
| [`archives_fiscales`](archives_fiscales.md) | Établissement | nouvelle | L'archive signée d'une clôture d'exercice ou finale, téléchargeable. |
| [`devis`](devis.md) | Établissement | à changer | montants en centimes, dont le prix du devis de dépannage |
| [`lignes_devis`](lignes_devis.md) | Établissement | à changer | montants en centimes, taux et remise en centièmes de point |
| [`factures`](factures.md) | Établissement | à changer | totaux en centimes |
| [`lignes_facture`](lignes_facture.md) | Établissement | à changer | montants en centimes, taux et remise en centièmes de point ; la ligne sur la marge garde sa marge, sa TVA et son taux (cahier, partie 4 du 6 décembre 2026 ; S10) |
| [`preuves_operation`](preuves_operation.md) | Établissement | existe | PreuveOperation · BelongsToEtablissement |
| [`bordereaux_detaxe`](bordereaux_detaxe.md) | Établissement | existe | BordereauDetaxe · BelongsToEtablissement |
| [`visas_detaxe`](visas_detaxe.md) | Établissement | existe | VisaDetaxe · BelongsToEtablissement |
| [`recus_paiement`](recus_paiement.md) | Établissement | existe | RecuPaiement · BelongsToEtablissement |
| [`paiements`](paiements.md) | Établissement | à changer | montant en centimes |
| [`paiement_allocations`](paiement_allocations.md) | Établissement | à changer | montant en centimes |
| [`lignes_recu_paiement`](lignes_recu_paiement.md) | Établissement | à changer | montants en centimes |
| [`avoirs`](avoirs.md) | Établissement | à changer | totaux en centimes |
| [`lignes_avoir`](lignes_avoir.md) | Établissement | à changer | montants en centimes, taux et remise en centièmes de point ; un avoir rend la marge de sa ligne (S10) |
| [`avoir_allocations`](avoir_allocations.md) | Établissement | à changer | montant en centimes |
| [`paniers_caisse`](paniers_caisse.md) | Établissement | existe | PanierCaisse · BelongsToEtablissement |
| [`envois_documents`](envois_documents.md) | Établissement | à changer | l'unicité d'une relance se limite à l'établissement (protocole, point 2) |
| [`tetes_registre_fiscal`](tetes_registre_fiscal.md) | Établissement | existe | TeteRegistreFiscal · BelongsToEtablissement |
| [`enregistrements_fiscaux`](enregistrements_fiscaux.md) | Établissement | existe | EnregistrementFiscal · BelongsToEtablissement |
| [`traces_evenements`](traces_evenements.md) | Établissement | existe | TraceEvenement · BelongsToEtablissement |
| [`actions_traitees`](actions_traitees.md) | Établissement | à changer | ActionTraitee · BelongsToEtablissement |
| [`liens_des_devis`](liens_des_devis.md) | Établissement | existe | LienDuDevis · BelongsToEtablissement |
| [`reponses_des_devis`](reponses_des_devis.md) | Établissement | existe | ReponseDuDevis · BelongsToEtablissement |
| [`comptes_paiement_en_ligne`](comptes_paiement_en_ligne.md) | Établissement | nouvelle | Le compte d'un établissement chez le prestataire de paiement en ligne, au nom de l'entreprise : l'argent payé par ses clients y va directement, jamais à l'éditeur ; un seul compte en cours par établissement. |
| [`liens_paiement`](liens_paiement.md) | Établissement | nouvelle | Le lien envoyé au client pour payer en ligne le reste dû d'une facture émise ; un devis se transforme d'abord en facture par l'établissement (réponses de l'éditeur du 09/12/2026) ; un seul lien ouvert par facture. |
| [`paiements_en_ligne`](paiements_en_ligne.md) | Établissement | nouvelle | Un paiement en ligne confirmé par le prestataire : PILIQI inscrit aussitôt l'encaissement dans la caisse sécurisée, au nom de l'établissement, sans vendeur ; une contestation bancaire le contre-passe et la facture redevient due. |
| [`attestations_editeur`](attestations_editeur.md) | Établissement | nouvelle | L'attestation individuelle de l'éditeur pour la caisse sécurisée d'un établissement (S17), délivrée par l'éditeur, téléchargée par le propriétaire ; une nouvelle version du logiciel en délivre une nouvelle, l'ancienne restant gardée. |
