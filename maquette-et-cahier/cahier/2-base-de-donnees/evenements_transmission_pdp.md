# evenements_transmission_pdp

- Niveau : Société et établissement
- Partie : societe/facture-electronique
- Reprend : `database/migrations/2026_10_03_100006_create_evenements_transmission_pdp_table.php`
- Rôle : un statut reçu de la plateforme agréée ou envoyé par PILIQI, un rapport de validation, un accusé ou un incident d'une transmission.
- Règles : facture-electronique.md:35,36,53,54,107,110-116, emails-audit-fichiers.md:48, conservation-et-effacements.md:16, tables-de-la-base.md:94
- Droits : ajouter
- Formulaire : aucune
- Conservation : dix ans, sans effacement, même après la déconnexion

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| transmission_pdp_id | → transmissions_pdp | non | — | transmission |
| nature | liste(statut_recu, statut_envoye, rapport, accuse, incident) | non | — | ce qui est arrivé |
| statut_code | petit(1,999) | oui | — | code du statut : 200, 205, 207, 210, 212, 213, 251, 300, 301 ou un statut facultatif |
| motif_code | texte(1,60) | oui | — | code du motif |
| motif_texte | texte(1,1000) | oui | — | son texte |
| paiement_allocation_id | → paiement_allocations | oui | — | paiement imputé dont le statut 212 « Encaissée » part ; ses montants par taux se lisent dans `repartitions_encaissements` |
| evenement_externe_id | texte(1,255) | oui | — | identifiant chez SUPER PDP |
| chemin | texte(1,255) | oui | — | clé du rapport ou de l'accusé dans le stockage |
| taille | grand(1,9223372036854775807) | oui | — | octets |
| empreinte | texte(64,64) | oui | — | SHA-256 du fichier |
| auteur_id | → users | oui | — | compte qui a refusé, contesté ou retransmis ; vide pour PILIQI et la plateforme |
| auteur_nom | texte(1,255) | oui | — | son nom à cet instant |
| survenu_le | instant | non | — | instant de l'événement |

- Unique : (societe_id, transmission_pdp_id, evenement_externe_id)
- Unique : `evenements_transmission_pdp_un_212_par_paiement` : (etablissement_id, paiement_allocation_id) où `paiement_allocation_id IS NOT NULL AND nature = 'statut_envoye'`
- Contrôle : `evenements_transmission_pdp_statut_code_exige` : `(nature IN ('statut_recu', 'statut_envoye')) = (statut_code IS NOT NULL)`
- Contrôle : `evenements_transmission_pdp_envoi_permis` : `nature <> 'statut_envoye' OR statut_code IN (207, 210, 212)` — aucun autre statut ne part de PILIQI
- Contrôle : `evenements_transmission_pdp_encaissement` : `(paiement_allocation_id IS NOT NULL) = (nature = 'statut_envoye' AND statut_code = 212) AND (paiement_allocation_id IS NULL OR etablissement_id IS NOT NULL)`
- Contrôle : `evenements_transmission_pdp_fichier_entier` : `num_nonnulls(chemin, taille, empreinte) IN (0, 3) AND (nature NOT IN ('rapport', 'accuse') OR chemin IS NOT NULL) AND (empreinte IS NULL OR empreinte ~ '^[0-9a-f]{64}$')`
- Contrôle : `evenements_transmission_pdp_auteur_nomme` : `(auteur_id IS NULL) = (auteur_nom IS NULL)`
- Index : (societe_id, transmission_pdp_id, survenu_le, id) — fiche d'une facture, cycle de vie, et détail d'une période
- Figé : toujours : transmission_pdp_id, nature, statut_code, motif_code, motif_texte, paiement_allocation_id, evenement_externe_id, chemin, taille, empreinte, auteur_id, auteur_nom, survenu_le — un événement ne se réécrit pas ; son établissement seul suit une attribution
- Déclencheur : `evenements_transmission_pdp_20_suit_sa_transmission` : refuse un événement dont l'établissement n'est pas celui de sa transmission ; seule la fonction d'attribution le change, avec elle
