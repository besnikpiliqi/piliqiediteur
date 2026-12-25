# enregistrements_fiscaux

- Niveau : Établissement
- Partie : etablissement/caisse-securisee
- Reprend : `database/migrations/2026_10_14_100002_create_enregistrements_fiscaux_table.php`
- Rôle : une ligne du registre signé de l'établissement, numérotée et chaînée dans sa suite.
- Règles : caisse-et-clotures.md:59,64,66,76-79,86-89,112,120, facture-electronique.md:25,35,116, administration-de-l-editeur.md:64, outillage.md:68, conservation-et-effacements.md:16, tables-de-la-base.md:58,163,165,173
- Droits : ajout seul
- Formulaire : aucune
- Conservation : aucune ligne ne se supprime ; après dix ans, sur l'accord du propriétaire, la fonction des effacements vide le contenu, le rang, les empreintes et la signature restant

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| suite | liste(tickets, factures, avoirs, paiements, clotures, evenements) | non | — | suite de la ligne |
| sequence | grand(1,9223372036854775807) | non | — | rang dans la suite, sans trou |
| code_evenement | petit(1,999) | oui | — | code du journal des événements ; vide dans les cinq autres suites |
| facture_id | → factures | oui | — | ticket ou facture signé, ou document d'un événement |
| avoir_id | → avoirs | oui | — | avoir signé, ou document d'un événement |
| paiement_id | → paiements | oui | — | paiement, contre-passation, remboursement, dépôt, indemnité, paiement d'un rachat ou règlement d'un déposant |
| paiement_allocation_id | → paiement_allocations | oui | — | crédit d'avoir utilisé |
| cloture_caisse_id | → clotures_caisse | oui | — | ticket Z |
| cloture_periode_id | → clotures_periodes | oui | — | clôture du mois ou de l'exercice |
| operateur_id | → users | oui | — | compte qui a fait le geste ; vide pour PILIQI, l'éditeur ou le comptable de la société |
| operateur_nom | texte(1,255) | oui | — | opérateur tel qu'il s'affiche ; vide une fois la ligne vidée |
| horodatage | instant | non | — | heure de l'opération |
| contenu | texte(2,1000000) | oui | — | texte exact signé : le document ou la clôture entière, montants par taux et grands totaux compris, ou l'événement ; vide une fois la ligne vidée |
| empreinte_contenu | texte(64,64) | non | — | SHA-256 du contenu |
| empreinte_precedente | texte(64,64) | oui | — | empreinte de la ligne d'avant dans la suite ; vide pour la première |
| empreinte | texte(64,64) | non | — | SHA-256 de l'empreinte précédente, de celle du contenu, du rang et de l'horodatage |
| signature | texte(1,1000) | non | — | signature de l'empreinte |
| algorithme | texte(1,30) | non | — | algorithme de la signature |
| cle_id | texte(1,64) | non | — | nom de la clé de signature, gardée hors de la base |
| version_module | texte(1,20) | non | — | version du module de caisse |
| videe_le | instant | oui | — | instant où la fonction des effacements a vidé la ligne |

- Unique : (etablissement_id, suite, sequence)
- Unique : `enregistrements_fiscaux_facture_une_fois` : (etablissement_id, facture_id) où `suite IN ('tickets', 'factures')`
- Unique : `enregistrements_fiscaux_avoir_une_fois` : (etablissement_id, avoir_id) où `suite = 'avoirs'`
- Unique : `enregistrements_fiscaux_paiement_une_fois` : (etablissement_id, paiement_id) où `suite = 'paiements'`
- Unique : `enregistrements_fiscaux_credit_une_fois` : (etablissement_id, paiement_allocation_id) où `suite = 'paiements'`
- Unique : `enregistrements_fiscaux_cloture_du_jour_une_fois` : (etablissement_id, cloture_caisse_id) où `suite = 'clotures'`
- Unique : `enregistrements_fiscaux_cloture_de_periode_une_fois` : (etablissement_id, cloture_periode_id) où `suite = 'clotures'`
- Contrôle : `enregistrements_fiscaux_ligne_de_sa_suite` : `num_nonnulls(facture_id, avoir_id, paiement_id, paiement_allocation_id, cloture_caisse_id, cloture_periode_id) = CASE WHEN suite = 'evenements' THEN num_nonnulls(facture_id, avoir_id, cloture_caisse_id) ELSE 1 END AND CASE suite WHEN 'tickets' THEN facture_id IS NOT NULL WHEN 'factures' THEN facture_id IS NOT NULL WHEN 'avoirs' THEN avoir_id IS NOT NULL WHEN 'paiements' THEN num_nonnulls(paiement_id, paiement_allocation_id) = 1 WHEN 'clotures' THEN num_nonnulls(cloture_caisse_id, cloture_periode_id) = 1 ELSE num_nonnulls(facture_id, avoir_id, cloture_caisse_id) <= 1 END` — chaque suite signe ses seules lignes ; un événement en désigne une au plus
- Contrôle : `enregistrements_fiscaux_code_d_un_evenement` : `(suite = 'evenements') = (code_evenement IS NOT NULL) AND (code_evenement IS NULL OR code_evenement NOT IN (100, 105))` — aucun mode d'entraînement
- Contrôle : `enregistrements_fiscaux_contenu_ou_vide` : `(videe_le IS NULL) = (contenu IS NOT NULL) AND (videe_le IS NULL) = (operateur_nom IS NOT NULL) AND (videe_le IS NULL OR operateur_id IS NULL)` — une ligne entière, ou vidée
- Contrôle : `enregistrements_fiscaux_empreintes_forme` : `empreinte_contenu ~ '^[0-9a-f]{64}$' AND empreinte ~ '^[0-9a-f]{64}$' AND (empreinte_precedente IS NULL OR empreinte_precedente ~ '^[0-9a-f]{64}$') AND (sequence = 1) = (empreinte_precedente IS NULL)`
- Index : (etablissement_id, horodatage DESC, id DESC) — page « Caisse sécurisée », les six suites ensemble
- Index : (etablissement_id, suite, horodatage DESC, id DESC) — même page, filtre par suite
- Index : (etablissement_id, code_evenement, horodatage DESC, id DESC) où `code_evenement IS NOT NULL` — même page, filtre par code de l'événement
- Déclencheur : `enregistrements_fiscaux_20_suite_de_sa_chaine` : refuse une ligne dont le rang ou l'empreinte précédente ne suit pas la tête du registre (`tetes_registre_fiscal`), verrouillée par la même transaction, ou dont l'horodatage est avant le dernier
- Déclencheur : `enregistrements_fiscaux_20_societe_validee` : refuse toute ligne d'une vente ou d'un encaissement avant la validation de la société et le choix de son régime de TVA
