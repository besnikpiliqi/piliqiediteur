# paiements

- Niveau : Établissement
- Partie : etablissement/paiements
- Reprend : `database/migrations/2026_10_04_100001_create_paiements_table.php`
- Rôle : chaque somme reçue ou rendue par l'établissement, signée et chaînée : encaissement, remboursement noté, remboursement d'une détaxe, dépôt de garantie reçu, rendu ou gardé en indemnité, paiement d'un rachat, règlement d'un déposant ; une erreur se corrige par une contre-passation, ligne opposée liée à la première.
- Règles : paiements-et-avoirs.md:14,16,17,20-24,27,31,42-47,53-57,59-66,80-90, caisse-et-clotures.md:41-44,46,58,59,119, integrations-et-paiement-en-ligne.md:41,43,45-47, livre-de-police-et-occasion.md:50-54,86, hebergement-chantiers-location.md:100-109, territoires-et-ventes-hors-de-france.md:103-109, vitesse-et-tables-de-totaux.md:26,83, comptabilite.md:43,45,53,54,56,61-64, isolation-espace-de-la-societe.md:53, comptabilite-cloture-banque-et-tresorerie.md:36,38
- Droits : ajouter, modifier (cloture_caisse_id, credit_restant, operation_bancaire_id)
- Formulaire : client_id, mode, montant, recu_le, reference, notes, motif, motif_texte, non_resident, payeur
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| sorte | liste(encaissement, remboursement, remboursement_detaxe, depot_recu, depot_rendu, indemnite, paiement_rachat, reglement_deposant) | non | encaissement | nature de l'opération, que chaque lecture filtre ; seul un encaissement règle une facture ou un acompte |
| client_id | → clients | oui | — | client, client comptoir compris ; vide pour le paiement d'un rachat et le règlement d'un déposant : le livre de police nomme la personne |
| mode | liste(virement, cheque, especes, carte_bancaire, prelevement, titres_restaurant, cheques_vacances, paiement_en_ligne, reprise, depot_garantie) | non | — | mode ; un crédit d'avoir n'est jamais un paiement |
| montant | centimes(-99999999999,99999999999) | non | — | montant reçu ou rendu, positif dans les deux cas ; négatif pour une contre-passation |
| recu_le | jour | non | — | jour où la somme est reçue ou rendue, ou jour du rejet pour une contre-passation ; il fixe le mois de la TVA |
| reference | texte(1,100) | oui | — | numéro du chèque, du virement ou de l'opération |
| reference_cle | clé(reference) | oui | — | référence comparée sans casse ni accents |
| notes | texte(1,1000) | oui | — | notes de qui l'enregistre |
| vendeur_id | → users | oui | — | compte qui l'enregistre, à son nom ; vide pour un paiement en ligne et sa contre-passation |
| vendeur_nom | texte(1,255) | oui | — | son nom à cet instant |
| hors_caisse | booléen | non | false | noté hors de toute caisse personnelle, montré dans « Hors des caisses » |
| cloture_caisse_id | → clotures_caisse | oui | — | clôture du jour qui le compte ; vide jusqu'à elle |
| recu_paiement_id | → recus_paiement | oui | — | reçu remis au client, ou reçu d'acompte ou d'indemnité que la somme règle |
| contre_passe_paiement_id | → paiements | oui | — | paiement que cette ligne contre-passe |
| motif | liste(cheque_impaye, carte_contestee, virement_rejete, erreur_saisie, paiement_en_ligne_conteste, autre) | oui | — | motif d'une contre-passation |
| motif_texte | texte(1,500) | oui | — | texte du motif « Autre », ou motif d'une indemnité |
| avoir_id | → avoirs | oui | — | avoir que rend un remboursement |
| trop_percu_paiement_id | → paiements | oui | — | paiement en ligne dont un remboursement rend le trop-perçu |
| bordereau_detaxe_id | → bordereaux_detaxe | oui | — | bordereau dont la TVA est rendue au voyageur |
| contrat_location_id | → contrats_location | oui | — | contrat du dépôt de garantie reçu, rendu ou gardé |
| rachat_id | → rachats | oui | — | inscription du livre de police reprise en paiement, payée au vendeur, ou dont le déposant est réglé |
| evenement_stripe | texte(1,255) | oui | — | événement de Stripe qui a fait la ligne ; il tient lieu de jeton de demande répétée |
| operation_bancaire_id | → operations_bancaires | oui | — | opération de banque qui paie un remboursement par carte, chèque ou virement ; vidée quand son affectation se défait |
| non_resident | booléen | non | false | payeur qui a justifié de son domicile fiscal hors de France, sous le plafond d'espèces plus haut |
| payeur | liste(client, consignataire) | non | client | qui paie ; le consignataire d'une retenue de garantie |
| credit_restant | centimes(0,99999999999) | non | 0 | part d'un trop-perçu en ligne ni imputée ni remboursée, crédit du client ; changée dans la transaction de chaque imputation et de chaque remboursement |

- Unique : (etablissement_id, contre_passe_paiement_id)
- Unique : (etablissement_id, evenement_stripe)
- Unique : (societe_id, operation_bancaire_id)
- Contrôle : `paiements_signe` : `montant <> 0 AND (montant < 0) = (contre_passe_paiement_id IS NOT NULL)` — seule une contre-passation est négative
- Contrôle : `paiements_client_connu` : `(client_id IS NULL) = (sorte IN ('paiement_rachat', 'reglement_deposant'))`
- Contrôle : `paiements_vendeur_nomme` : `(vendeur_id IS NULL) = (vendeur_nom IS NULL) AND (vendeur_id IS NULL) = (sorte = 'encaissement' AND mode = 'paiement_en_ligne')`
- Contrôle : `paiements_mode_de_la_sorte` : `CASE sorte WHEN 'encaissement' THEN true WHEN 'indemnite' THEN mode = 'depot_garantie' WHEN 'paiement_rachat' THEN mode IN ('especes', 'cheque', 'virement') WHEN 'remboursement' THEN mode IN ('especes', 'carte_bancaire', 'cheque', 'virement', 'paiement_en_ligne') ELSE mode IN ('especes', 'carte_bancaire', 'cheque', 'virement') END`
- Contrôle : `paiements_motif_de_contre_passation` : `(motif IS NULL) = (contre_passe_paiement_id IS NULL)`
- Contrôle : `paiements_motif_ecrit` : `(coalesce(motif = 'autre', false) OR sorte = 'indemnite') = (motif_texte IS NOT NULL)`
- Contrôle : `paiements_remboursement_lie` : `num_nonnulls(avoir_id, trop_percu_paiement_id) = CASE WHEN sorte = 'remboursement' THEN 1 ELSE 0 END` — un remboursement rend un avoir ou un trop-perçu
- Contrôle : `paiements_detaxe_liee` : `(bordereau_detaxe_id IS NOT NULL) = (sorte = 'remboursement_detaxe')`
- Contrôle : `paiements_depot_lie` : `(contrat_location_id IS NOT NULL) = (sorte IN ('depot_recu', 'depot_rendu', 'indemnite') OR mode = 'depot_garantie')`
- Contrôle : `paiements_rachat_lie` : `(rachat_id IS NOT NULL) = (sorte IN ('paiement_rachat', 'reglement_deposant') OR mode = 'reprise')`
- Contrôle : `paiements_evenement_en_ligne` : `CASE WHEN sorte = 'encaissement' AND mode = 'paiement_en_ligne' THEN evenement_stripe IS NOT NULL OR contre_passe_paiement_id IS NOT NULL ELSE evenement_stripe IS NULL END` — la contre-passation notée à la main pour un compte débranché n'a pas d'événement
- Contrôle : `paiements_banque_d_un_remboursement` : `operation_bancaire_id IS NULL OR (sorte = 'remboursement' AND mode IN ('carte_bancaire', 'cheque', 'virement') AND montant > 0)` — un remboursement en ligne se solde par le versement de Stripe
- Contrôle : `paiements_non_resident_en_especes` : `NOT non_resident OR (mode = 'especes' AND sorte IN ('encaissement', 'depot_recu'))`
- Contrôle : `paiements_consignataire` : `payeur = 'client' OR sorte = 'encaissement'`
- Contrôle : `paiements_hors_caisse_nomme` : `NOT hors_caisse OR vendeur_id IS NOT NULL`
- Contrôle : `paiements_credit_d_un_trop_percu` : `credit_restant = 0 OR (sorte = 'encaissement' AND mode = 'paiement_en_ligne' AND credit_restant <= montant)`
- Index : (etablissement_id, recu_le DESC, id DESC) — liste « Paiements » et TVA d'une période
- Index : (etablissement_id, mode, recu_le DESC, id DESC) — liste « Paiements », filtre « Mode »
- Index : (etablissement_id, montant, id) — liste « Paiements », tri par montant
- Index : (etablissement_id, reference_cle) trigrammes — recherche de la liste « Paiements »
- Index : (etablissement_id, client_id, recu_le DESC, id DESC) — paiements d'un client, fiche du client et recherche de la liste
- Index : (etablissement_id, vendeur_id, created_at DESC, id DESC) — liste « Paiements » d'un vendeur qui ne voit que les siens
- Index : (etablissement_id, created_at DESC, id DESC) où `hors_caisse` — « Hors des caisses », par journée
- Index : (etablissement_id, created_at, id) — clôture du jour et contrôle de chaque nuit des totaux du jour
- Index : (etablissement_id, client_id, id) où `credit_restant > 0` — crédit d'un client à imputer ou à rembourser et « À faire », trop-perçu
- Index : (societe_id, recu_le, id) où `sorte = 'remboursement' AND mode IN ('carte_bancaire', 'cheque', 'virement') AND montant > 0 AND operation_bancaire_id IS NULL` — « Remboursements à rapprocher », banque de la société et « À faire » au-delà de trente jours
- Figé : toujours : sorte, client_id, mode, montant, recu_le, reference, notes, vendeur_id, vendeur_nom, hors_caisse, recu_paiement_id, contre_passe_paiement_id, motif, motif_texte, avoir_id, trop_percu_paiement_id, bordereau_detaxe_id, contrat_location_id, rachat_id, evenement_stripe, non_resident, payeur — un paiement enregistré ne change plus
- Figé : quand `cloture_caisse_id IS NOT NULL` : cloture_caisse_id
- Déclencheur : `paiements_20_contre_passation_conforme` : refuse une contre-passation qui n'a pas le montant opposé, la sorte, le mode, le client et les liens de son paiement, qui est datée avant lui, ou qui vise une contre-passation
- Déclencheur : `paiements_20_plafond_du_credit` : refuse un remboursement au-delà du crédit qui reste à son avoir ou à son trop-perçu
- Déclencheur : `paiements_20_plafond_du_depot` : refuse un dépôt rendu ou gardé au-delà de ce que l'établissement détient pour ce contrat
- Déclencheur : `paiements_20_plafond_du_rachat` : refuse, sous le verrou de la première inscription du lot, un paiement de rachat ou une reprise au-delà du prix de l'inscription, l'un et l'autre additionnés, un règlement de déposant au-delà de la somme due, une reprise employée deux fois ou plus de sept jours après elle, des espèces dès que le total du lot, suites comprises, le TTC de la facture du professionnel ou la somme due au déposant dépasse 1 000,00 €, et, pour un achat pour la matière, des espèces ou une reprise
- Déclencheur : `paiements_20_especes_dans_une_caisse` : refuse des espèces notées hors des caisses, hors l'établissement d'un cabinet, qui n'a pas de caisse personnelle
- Déclencheur : `paiements_20_plafond_de_la_detaxe` : refuse, sous le verrou du bordereau, un remboursement de détaxe sans visa noté, ou qui porte leur total, contre-passations déduites, au-delà de la TVA régularisée
- Déclencheur : `paiements_20_impute_en_entier` : en fin de la transaction où il naît, refuse un encaissement dont les imputations, hors celles d'un crédit d'avoir qu'il signe, et le trop-perçu ne font pas ensemble le montant, hors celui d'un reçu d'acompte, et une contre-passation qui laisse à son paiement une imputation ou un trop-perçu
