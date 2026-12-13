# Partie 13 · Production comptable du cabinet (M01 à M17)

La production du cabinet (dossiers, exercices, écritures, rapprochements, révision, livrables, équipe du dossier) est une donnée de la société du cabinet (S40) : chaque table porte le societe_id du cabinet et vise son dossier par (societe_id, dossier_id). Le client lié la lit par le lien, comme une vue miroir (RG-M18-01), par une lecture permise filtrée par le lien ; restent privés au cabinet la vigilance anti-blanchiment, la rentabilité et les notes internes (RG-M18-05). Une table du cabinet qui vise une ligne de la société cliente le fait par un pont (RG-BD-05) : client_societe_id et lien_id, avec les clés (client_societe_id, lien_id) → liens_cabinet (societe_id, id) et (societe_id, lien_id) → liens_cabinet (cabinet_id, id), puis (client_societe_id, x_id) vers la ligne. Elle ne vise jamais une table d'un établissement, sauf par suivis_pieces_cabinet. Les comptes cités sont du cabinet, sauf les colonnes marquées comme comptes du client lié.

Étude de la partie 16 : ces tables tiennent la comptabilité des dossiers (client non lié, exercice « Tenue par mon cabinet » d'un client lié) ; en « Tenue dans PILIQI », les écritures que le cabinet passe sont celles de la société, dans ses tables, jamais ici (C16.1). Chaque table du dossier vise ses voisines du même dossier par (societe_id, dossier_id, x_id) vers une unicité (societe_id, dossier_id, id), contrôlée chaque nuit (M16.44) ; chaque ligne désignée dans un écran a son uuid (M16.45). Les lots ajoutent `soldes_comptes_dossier_jour` (établissement de facturation du dossier, dossier, exercice, compte, compte auxiliaire, jour : débit, crédit, écrite à chaque validation) et `lignes_a_lettrer` (lignes validées des comptes de tiers pas encore lettrées), et les index partiels des brouillards, des pièces qui attendent un geste et des opérations à affecter (M16.48 à M16.51 ; `developpement.md`, « Vitesse »). Une période ou un exercice se fige pour toujours (C16.7).

| Table | Niveau | État | Rôle |
| --- | --- | --- | --- |
| [`exercices_dossier`](exercices_dossier.md) | Cabinet (société du cabinet) | nouvelle | Un exercice du dossier ; un exercice clos ne se rouvre jamais. |
| [`parametres_fiscaux_dossier`](parametres_fiscaux_dossier.md) | Cabinet (société du cabinet) | nouvelle | Un paramètre fiscal du dossier avec sa date d'effet, historisé. |
| [`lettres_mission`](lettres_mission.md) | Cabinet (société du cabinet) | nouvelle | La lettre de mission, signée des deux côtés. |
| [`missions_dossier`](missions_dossier.md) | Cabinet (société du cabinet) | nouvelle | Une mission du dossier, reliée à sa lettre de mission. |
| [`vigilances_lcbft`](vigilances_lcbft.md) | Cabinet (société du cabinet) | nouvelle | Le niveau de vigilance anti-blanchiment et ses revues. |
| [`beneficiaires_effectifs`](beneficiaires_effectifs.md) | Cabinet (société du cabinet) | nouvelle | Un bénéficiaire effectif de la société cliente, tenu à jour. |
| [`comptes_bancaires_dossier`](comptes_bancaires_dossier.md) | Cabinet (société du cabinet) | nouvelle | Un compte bancaire suivi dans le dossier. |
| [`comptes_dossier`](comptes_dossier.md) | Cabinet (société du cabinet) | nouvelle | Le plan comptable du dossier. |
| [`tiers_dossier`](tiers_dossier.md) | Cabinet (société du cabinet) | nouvelle | Un tiers du dossier, sous son compte collectif. |
| [`journaux_dossier`](journaux_dossier.md) | Cabinet (société du cabinet) | nouvelle | Un journal du dossier. |
| [`periodes_comptables`](periodes_comptables.md) | Cabinet (société du cabinet) | nouvelle | Le figement d'une période, définitif. |
| [`ecritures`](ecritures.md) | Cabinet (société du cabinet) | nouvelle | Une écriture comptable du dossier. |
| [`lignes_ecriture`](lignes_ecriture.md) | Cabinet (société du cabinet) | nouvelle | Une ligne d'écriture, au débit ou au crédit. |
| [`lettrages`](lettrages.md) | Cabinet (société du cabinet) | nouvelle | Un code de lettrage d'un compte, délettrable et tracé. |
| [`lignes_lettrage`](lignes_lettrage.md) | Cabinet (société du cabinet) | nouvelle | Une ligne d'écriture prise dans un lettrage. |
| [`pieces_dossier`](pieces_dossier.md) | Cabinet (société du cabinet) | nouvelle | Une pièce dans la file de pré-comptabilisation du dossier. |
| [`propositions_ecriture`](propositions_ecriture.md) | Cabinet (société du cabinet) | nouvelle | L'écriture proposée pour une pièce. |
| [`regles_affectation`](regles_affectation.md) | Cabinet (société du cabinet) | nouvelle | Une règle d'affectation, du dossier ou du cabinet. |
| [`modeles_ecriture`](modeles_ecriture.md) | Cabinet (société du cabinet) | nouvelle | Un modèle d'écriture ou un abonnement, généré en brouillard. |
| [`imports_ecritures`](imports_ecritures.md) | Cabinet (société du cabinet) | nouvelle | Un import d'écritures et son rapport. |
| [`releves_bancaires`](releves_bancaires.md) | Cabinet (société du cabinet) | nouvelle | Un relevé importé pour un compte du dossier dont la société ne partage pas les relevés. |
| [`operations_bancaires_dossier`](operations_bancaires_dossier.md) | Cabinet (société du cabinet) | nouvelle | Le travail du cabinet sur une opération bancaire. |
| [`rapprochements_bancaires`](rapprochements_bancaires.md) | Cabinet (société du cabinet) | nouvelle | L'état de rapprochement d'un compte à une date. |
| [`declarations_fiscales`](declarations_fiscales.md) | Cabinet (société du cabinet) | nouvelle | Une déclaration préparée par le cabinet. |
| [`valeurs_declaration`](valeurs_declaration.md) | Cabinet (société du cabinet) | nouvelle | La valeur d'une case d'une déclaration. |
| [`transmissions_edi`](transmissions_edi.md) | Cabinet (société du cabinet) | nouvelle | Une télétransmission et son accusé. |
| [`echeances_dossier`](echeances_dossier.md) | Cabinet (société du cabinet) | nouvelle | Une échéance fiscale ou juridique du dossier. |
| [`immobilisations`](immobilisations.md) | Cabinet (société du cabinet) | nouvelle | Une fiche d'immobilisation. |
| [`annuites_amortissement`](annuites_amortissement.md) | Cabinet (société du cabinet) | nouvelle | L'annuité d'un plan d'amortissement pour un exercice. |
| [`travaux_inventaire`](travaux_inventaire.md) | Cabinet (société du cabinet) | nouvelle | Un travail d'inventaire de fin d'exercice. |
| [`cycles_revision`](cycles_revision.md) | Cabinet (société du cabinet) | nouvelle | Un cycle de révision paramétré par le cabinet. |
| [`revisions_cycle`](revisions_cycle.md) | Cabinet (société du cabinet) | nouvelle | La feuille maîtresse d'un cycle pour un exercice. |
| [`controles_revision`](controles_revision.md) | Cabinet (société du cabinet) | nouvelle | Le résultat d'un contrôle automatique. |
| [`visas_revision`](visas_revision.md) | Cabinet (société du cabinet) | nouvelle | Un visa daté et commenté. |
| [`feuilles_travail`](feuilles_travail.md) | Cabinet (société du cabinet) | nouvelle | Une feuille de travail de la révision. |
| [`points_en_suspens`](points_en_suspens.md) | Cabinet (société du cabinet) | nouvelle | Un point en suspens, reporté sur l'exercice suivant s'il reste ouvert. |
| [`clotures_exercice_dossier`](clotures_exercice_dossier.md) | Cabinet (société du cabinet) | nouvelle | L'assistant de clôture d'un exercice et son résultat. |
| [`fec_generes`](fec_generes.md) | Cabinet (société du cabinet) | nouvelle | Un FEC généré, gardé avec sa date, son auteur et son empreinte. |
| [`correspondances_liasse_cabinet`](correspondances_liasse_cabinet.md) | Cabinet (société du cabinet) | nouvelle | L'adaptation par le cabinet d'une correspondance compte vers case, tracée. |
| [`plaquettes`](plaquettes.md) | Cabinet (société du cabinet) | nouvelle | La plaquette des comptes ou d'une situation. |
| [`attestations`](attestations.md) | Cabinet (société du cabinet) | nouvelle | Une attestation ou un rapport de mission. |
| [`temps_passes`](temps_passes.md) | Cabinet (société du cabinet) | nouvelle | Le temps passé sur un dossier, lu aussi par le client lié. |
| [`honoraires_dossier`](honoraires_dossier.md) | Cabinet (société du cabinet) | nouvelle | Les honoraires convenus d'une mission. |
| [`honoraires_a_facturer`](honoraires_a_facturer.md) | Cabinet (société du cabinet) | nouvelle | Une ligne d'honoraires proposée depuis une lettre de mission signée, émise en facture dans l'établissement de facturation ou mise de côté. |
| [`taches_dossier`](taches_dossier.md) | Cabinet (société du cabinet) | nouvelle | Une tâche du dossier. |
| [`signatures_electroniques`](signatures_electroniques.md) | Cabinet (société du cabinet) | nouvelle | Une signature électronique demandée sur un document du dossier. |
