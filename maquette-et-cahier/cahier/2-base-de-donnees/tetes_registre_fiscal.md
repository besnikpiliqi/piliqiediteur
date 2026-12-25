# tetes_registre_fiscal

- Niveau : Établissement
- Partie : etablissement/caisse-securisee
- Reprend : `database/migrations/2026_10_14_100001_create_tetes_registre_fiscal_table.php`
- Rôle : la dernière ligne de chaque suite du registre signé d'un établissement, ligne que verrouille le geste qui en ajoute une.
- Règles : caisse-et-clotures.md:46,47,77,120, outillage.md:68, tables-de-la-base.md:163,165,173
- Droits : ajouter, modifier (sequence_tickets, empreinte_tickets, sequence_factures, empreinte_factures, sequence_avoirs, empreinte_avoirs, sequence_paiements, empreinte_paiements, sequence_clotures, empreinte_clotures, sequence_evenements, empreinte_evenements, dernier_horodatage, derniere_journee)
- Formulaire : aucune
- Conservation : sans effacement
- Sans uuid

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| sequence_tickets | grand(0,9223372036854775807) | non | 0 | rang de la dernière ligne des tickets ; 0 avant la première |
| empreinte_tickets | texte(64,64) | oui | — | son empreinte |
| sequence_factures | grand(0,9223372036854775807) | non | 0 | rang de la dernière ligne des factures ; 0 avant la première |
| empreinte_factures | texte(64,64) | oui | — | son empreinte |
| sequence_avoirs | grand(0,9223372036854775807) | non | 0 | rang de la dernière ligne des avoirs ; 0 avant la première |
| empreinte_avoirs | texte(64,64) | oui | — | son empreinte |
| sequence_paiements | grand(0,9223372036854775807) | non | 0 | rang de la dernière ligne des paiements ; 0 avant la première |
| empreinte_paiements | texte(64,64) | oui | — | son empreinte |
| sequence_clotures | grand(0,9223372036854775807) | non | 0 | rang de la dernière ligne des clôtures ; 0 avant la première |
| empreinte_clotures | texte(64,64) | oui | — | son empreinte |
| sequence_evenements | grand(0,9223372036854775807) | non | 0 | rang de la dernière ligne des événements ; 0 avant la première |
| empreinte_evenements | texte(64,64) | oui | — | son empreinte |
| dernier_horodatage | instant | oui | — | heure de la dernière ligne, toutes suites ; aucune opération ne s'horodate avant elle |
| derniere_journee | jour | oui | — | dernière journée clôturée |

- Unique : (etablissement_id)
- Contrôle : `tetes_registre_fiscal_empreinte_de_la_ligne` : `(sequence_tickets = 0) = (empreinte_tickets IS NULL) AND (sequence_factures = 0) = (empreinte_factures IS NULL) AND (sequence_avoirs = 0) = (empreinte_avoirs IS NULL) AND (sequence_paiements = 0) = (empreinte_paiements IS NULL) AND (sequence_clotures = 0) = (empreinte_clotures IS NULL) AND (sequence_evenements = 0) = (empreinte_evenements IS NULL)` — une suite commencée a son empreinte
- Contrôle : `tetes_registre_fiscal_horodatee` : `(dernier_horodatage IS NULL) = ((sequence_tickets > 0)::int + (sequence_factures > 0)::int + (sequence_avoirs > 0)::int + (sequence_paiements > 0)::int + (sequence_clotures > 0)::int + (sequence_evenements > 0)::int = 0)`
- Déclencheur : `tetes_registre_fiscal_20_avance_d_un_rang` : refuse un rang qui ne suit pas celui d'avant, un horodatage ou une journée qui recule, et toute suppression
