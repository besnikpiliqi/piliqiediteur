# preuves_operation

- Niveau : Établissement
- Partie : etablissement/factures
- Reprend : `database/migrations/2026_10_03_100007_create_preuves_operation_table.php`
- Rôle : preuve d'export ou de livraison d'une facture exonérée, ou annulation d'une preuve notée par erreur.
- Règles : territoires-et-ventes-hors-de-france.md:80-98, demandes-repetees.md:14-33
- Droits : ajout seul
- Formulaire : type, reference, date_document, etablie_par, motif
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| facture_id | → factures | non | — | facture exonérée que la preuve justifie |
| sorte | liste(preuve, annulation) | non | preuve | preuve notée, ou annulation d'une preuve notée par erreur |
| type | liste(mrn, dau, cn23, transport_jusqu_a_destination, declaration_importation, document_surveillance, document_accise, cmr, connaissement, transport_aerien, facture_transporteur, assurance_transport, paiement_transport, document_officiel, recepisse_entreposage, declaration_acquereur, document_transport, document_debarquement) | oui | — | type du document, dans la liste que permet la nature de la facture |
| reference | texte(1,100) | oui | — | référence du document |
| date_document | jour | oui | — | date du document, au plus tard le jour de la saisie |
| etablie_par | texte(1,150) | oui | — | qui l'a délivré |
| preuve_annulee_id | → preuves_operation | oui | — | preuve que cette ligne annule |
| motif | texte(1,500) | oui | — | motif de l'annulation |
| auteur_id | → users | non | — | compte qui note la preuve ou l'annulation |
| auteur_nom | texte(1,255) | non | — | son nom à cet instant |

- Unique : (etablissement_id, preuve_annulee_id)
- Clé : (etablissement_id, facture_id, preuve_annulee_id) → preuves_operation (etablissement_id, facture_id, id)
- Contrôle : `preuves_operation_preuve_ou_annulation` : `CASE WHEN sorte = 'preuve' THEN num_nonnulls(type, reference, date_document, etablie_par) = 4 AND num_nonnulls(preuve_annulee_id, motif) = 0 ELSE num_nonnulls(type, reference, date_document, etablie_par) = 0 AND num_nonnulls(preuve_annulee_id, motif) = 2 END` — une preuve est entière, une annulation désigne sa preuve et son motif
- Déclencheur : `preuves_operation_20_type_de_la_nature` : refuse une preuve d'une facture qui n'est pas émise, ou d'un type que la nature de la facture ne permet pas
- Déclencheur : `preuves_operation_20_annule_une_preuve` : refuse d'annuler une annulation
