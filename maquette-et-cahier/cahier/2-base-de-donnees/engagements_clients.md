# engagements_clients

- Niveau : Établissement
- Partie : etablissement/clients
- Reprend : nouvelle
- Rôle : engagement qu'un client professionnel remet à l'établissement (comptabiliser en stock les biens achetés à Saint-Martin, ou attestation annuelle d'opérateur de travaux), et l'annulation d'un engagement noté par erreur.
- Règles : catalogue.md:30, territoires-et-ventes-hors-de-france.md:24, hebergement-chantiers-location.md:90, prix-et-tva.md:64
- Droits : ajout seul
- Formulaire : client_id, sorte, engage_le, annee, engagement_annule_id, motif_annulation
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| client_id | → clients | non | — | client qui s'engage |
| sorte | liste(tgca, attestation_operateur, annulation) | non | — | engagement TGCA, attestation annuelle d'opérateur, ou annulation d'une de ces lignes |
| engage_le | jour | oui | — | date de l'engagement ou de l'attestation |
| annee | petit(2020,2200) | oui | — | année que couvre l'attestation d'opérateur |
| engagement_annule_id | → engagements_clients | oui | — | ligne du même client que celle-ci annule |
| motif_annulation | texte(1,500) | oui | — | raison de l'annulation |
| auteur_id | → users | non | — | compte qui a noté la ligne |

- Unique : (etablissement_id, client_id, id)
- Unique : (etablissement_id, client_id, engagement_annule_id)
- Clé : (etablissement_id, client_id, engagement_annule_id) → engagements_clients (etablissement_id, client_id, id)
- Contrôle : `engagements_clients_selon_la_sorte` : `CASE sorte WHEN 'tgca' THEN engage_le IS NOT NULL AND num_nonnulls(annee, engagement_annule_id, motif_annulation) = 0 WHEN 'attestation_operateur' THEN engage_le IS NOT NULL AND annee IS NOT NULL AND num_nonnulls(engagement_annule_id, motif_annulation) = 0 ELSE num_nonnulls(engagement_annule_id, motif_annulation) = 2 AND num_nonnulls(engage_le, annee) = 0 END`
- Contrôle : `engagements_clients_motif_ecrit` : `motif_annulation IS NULL OR motif_annulation ~ '\S'`
- Contrôle : `engagements_clients_pas_elle_meme` : `engagement_annule_id IS NULL OR engagement_annule_id <> id`
- Déclencheur : `engagements_clients_20_permis` : refuse un client particulier, un engagement TGCA hors d'un établissement de Saint-Martin ou d'un client sans n° TGCA, une attestation d'opérateur hors d'un établissement « Chantiers », une seconde attestation non annulée d'une même année, et l'annulation d'une annulation
