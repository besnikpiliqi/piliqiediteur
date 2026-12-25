# chantiers

- Niveau : Établissement
- Partie : etablissement/chantiers
- Reprend : nouvelle
- Rôle : chantier d'un client, né d'un devis accepté, avec sa retenue de garantie, sa réception et l'opposition sur la retenue.
- Règles : hebergement-chantiers-location.md:66,69,75,76,95,97-100, demandes-repetees.md:17, paiements-et-avoirs.md:77-80, tableau-de-bord.md:39
- Droits : ajouter, modifier (adresse, complement_adresse, code_postal, ville, ouvert_le, garantie, retenue_taux, caution_banque, caution_reference, consignataire, receptionne_le, reserves, reserves_levees_le, opposition_notifiee_le, opposition_motif, opposition_levee_le, solde_le)
- Formulaire : devis_id, adresse, complement_adresse, code_postal, ville, ouvert_le, garantie, retenue_taux, caution_banque, caution_reference, consignataire, receptionne_le, reserves, reserves_levees_le, opposition_notifiee_le, opposition_motif, opposition_levee_le
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| client_id | → clients | non | — | client du chantier, celui de son devis |
| devis_id | → devis | non | — | devis accepté dont le chantier est né ; un avenant est un autre devis, qui vise le chantier |
| adresse | texte(1,255) | non | — | adresse des travaux |
| complement_adresse | texte(1,255) | oui | — | complément de l'adresse |
| code_postal | texte(5) | non | — | code postal des travaux |
| ville | texte(1,100) | non | — | ville des travaux |
| ouvert_le | jour | non | — | ouverture du chantier ; elle désigne l'attestation d'assurance jointe aux situations |
| garantie | liste(aucune, retenue, caution, consignation) | non | — | retenue de garantie déduite de chaque situation, ou la caution bancaire ou la consignation qui la remplace |
| retenue_taux | taux(1,500) | oui | — | taux de la retenue, 5 % au plus ; vide sans garantie |
| caution_banque | texte(1,150) | oui | — | banque de la caution |
| caution_reference | texte(1,100) | oui | — | référence de la caution |
| consignataire | texte(1,150) | oui | — | qui détient la retenue consignée |
| receptionne_le | jour | oui | — | réception des travaux |
| reserves | texte(1,5000) | oui | — | réserves en clair ; vide pour une réception sans réserves |
| reserves_levees_le | jour | oui | — | levée des réserves ; l'échéance de la retenue ne change pas |
| retenue_echeance_le | calculé jour : `(receptionne_le + interval '1 year')::date` | oui | — | un an après la réception, le 28 février pour un 29 février |
| opposition_notifiee_le | jour | oui | — | notification de l'opposition en cours, ou de la dernière |
| opposition_motif | texte(1,500) | oui | — | inexécution des obligations de l'entreprise, en clair |
| opposition_levee_le | jour | oui | — | levée de l'opposition ; vide : elle est ouverte |
| solde_le | jour | oui | — | jour où tout le chantier est facturé et encaissé, retenue comprise, écrit dans la transaction du paiement ; une contre-passation le vide |
| statut | calculé texte : `CASE WHEN opposition_notifiee_le IS NOT NULL AND opposition_levee_le IS NULL THEN 'opposition' WHEN solde_le IS NOT NULL THEN 'solde' WHEN receptionne_le IS NOT NULL THEN 'receptionne' ELSE 'ouvert' END` | non | — | état montré par la liste |

- Unique : (etablissement_id, devis_id)
- Clé : (etablissement_id, client_id, devis_id) → devis (etablissement_id, client_id, id)
- Contrôle : `chantiers_code_postal_forme` : `code_postal ~ '^[0-9]{5}$'`
- Contrôle : `chantiers_retenue_taux_selon_garantie` : `(garantie = 'aucune') = (retenue_taux IS NULL)`
- Contrôle : `chantiers_caution_complete` : `num_nonnulls(caution_banque, caution_reference) = CASE WHEN garantie = 'caution' THEN 2 ELSE 0 END`
- Contrôle : `chantiers_consignation_complete` : `(garantie = 'consignation') = (consignataire IS NOT NULL)`
- Contrôle : `chantiers_reception_apres_ouverture` : `receptionne_le IS NULL OR receptionne_le >= ouvert_le`
- Contrôle : `chantiers_reserves_d_une_reception` : `reserves IS NULL OR receptionne_le IS NOT NULL`
- Contrôle : `chantiers_reserves_levees` : `reserves_levees_le IS NULL OR (reserves IS NOT NULL AND reserves_levees_le >= receptionne_le)`
- Contrôle : `chantiers_opposition_complete` : `(opposition_notifiee_le IS NULL) = (opposition_motif IS NULL) AND (opposition_levee_le IS NULL OR (opposition_notifiee_le IS NOT NULL AND opposition_levee_le >= opposition_notifiee_le))`
- Contrôle : `chantiers_opposition_avant_echeance` : `opposition_notifiee_le IS NULL OR retenue_echeance_le IS NULL OR opposition_notifiee_le < retenue_echeance_le`
- Contrôle : `chantiers_solde_sans_opposition` : `solde_le IS NULL OR opposition_notifiee_le IS NULL OR opposition_levee_le IS NOT NULL`
- Index : (etablissement_id, ouvert_le DESC, id DESC) — liste des chantiers, filtre « Tous »
- Index : (etablissement_id, statut, ouvert_le DESC, id DESC) — liste des chantiers, filtres « Ouverts », « Réceptionnés », « Opposition » et « Soldés », et compteur des chantiers ouverts
- Index : (etablissement_id, retenue_echeance_le, id) où `receptionne_le IS NOT NULL AND solde_le IS NULL AND garantie IN ('retenue', 'consignation')` — page « Retenues à encaisser »
- Figé : toujours : client_id, devis_id — le devis initial ne change jamais
- Figé : quand `garantie IN ('caution', 'consignation')` : garantie, caution_banque, caution_reference, consignataire — une caution ou une consignation par chantier
- Figé : quand `receptionne_le IS NOT NULL` : receptionne_le, reserves — une réception par chantier
- Figé : quand `reserves_levees_le IS NOT NULL` : reserves_levees_le — une levée des réserves par chantier
- Figé : quand `opposition_notifiee_le IS NOT NULL AND opposition_levee_le IS NULL` : opposition_notifiee_le, opposition_motif — une seule opposition ouverte à la fois
- Déclencheur : `chantiers_20_devis_accepte` : refuse un chantier dont le devis n'est pas accepté
