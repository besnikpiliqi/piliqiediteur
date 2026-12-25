# adresses_reception_pdp

- Niveau : Établissement
- Partie : societe/facture-electronique
- Reprend : nouvelle
- Rôle : une adresse de l'annuaire de la facture électronique qui mène à un établissement : son adresse SIREN_SIRET ou un de ses codes de routage.
- Règles : facture-electronique.md:24-26,30,119, demandes-repetees.md:18, conservation-et-effacements.md:16
- Droits : ajouter, modifier (statut, active_le, retiree_le, retrait_cause)
- Formulaire : code_routage
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| connexion_id | → connexions_pdp | non | — | connexion qui l'inscrit |
| siret | texte(14,14) | non | — | SIRET de l'établissement à l'inscription |
| code_routage | texte(1,100) | oui | — | code de routage ; vide pour l'adresse SIREN_SIRET |
| statut | liste(demandee, active, retiree) | non | demandee | en cours, inscrite ou retirée |
| active_le | instant | oui | — | inscription à l'annuaire |
| retiree_le | instant | oui | — | retrait |
| retrait_cause | liste(cession, siret_ferme, changement_siret, code_retire, deconnexion) | oui | — | cause du retrait |

- Unique : `adresses_reception_pdp_une_par_siret` : (societe_id, siret) où `statut <> 'retiree' AND code_routage IS NULL`
- Unique : `adresses_reception_pdp_un_code_un_etablissement` : (societe_id, code_routage) où `statut <> 'retiree' AND code_routage IS NOT NULL`
- Contrôle : `adresses_reception_pdp_siret_forme` : `siret ~ '^[0-9]{14}$'`
- Contrôle : `adresses_reception_pdp_code_forme` : `code_routage IS NULL OR code_routage ~ '^[A-Za-z0-9_/+-]+$'`
- Contrôle : `adresses_reception_pdp_etats_dates` : `(statut = 'retiree') = (retiree_le IS NOT NULL) AND (retiree_le IS NULL) = (retrait_cause IS NULL) AND CASE statut WHEN 'demandee' THEN active_le IS NULL WHEN 'active' THEN active_le IS NOT NULL ELSE true END`
- Index : (societe_id, etablissement_id, id) — onglet « Plateforme », adresses de chaque établissement
- Figé : toujours : connexion_id, siret, code_routage — une autre adresse est une autre ligne
- Figé : quand `statut = 'retiree'` : toute la ligne
