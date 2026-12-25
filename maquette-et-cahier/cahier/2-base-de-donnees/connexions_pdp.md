# connexions_pdp

- Niveau : Société
- Partie : societe/facture-electronique
- Reprend : `database/migrations/2026_10_02_100018_create_mandats_pdp_table.php`
- Rôle : une connexion de la société à la plateforme agréée SUPER PDP, avec l'accord formel que celle-ci rend ; une reconnexion est une autre ligne.
- Règles : facture-electronique.md:21-27,118,119, developpement.md:45, tables-de-la-base.md:58, demandes-repetees.md:18, emails-audit-fichiers.md:48
- Droits : ajouter, modifier (statut, entreprise_externe_id, jeton_acces_chiffre, jeton_renouvellement_chiffre, jeton_expire_le, accord_numero, accord_date, signataire_nom, signataire_qualite, adresses_accordees, active_le, deconnectee_le, deconnectee_par_id, deconnectee_par_nom)
- Formulaire : aucune
- Conservation : dix ans, sans effacement ; les jetons s'effacent à leur expiration, après la déconnexion

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| statut | liste(en_attente_accord, active, deconnectee) | non | en_attente_accord | en attente de l'accord formel, connectée ou déconnectée |
| connectee_par_id | → users | non | — | propriétaire qui a commencé la connexion |
| connectee_par_nom | texte(1,255) | non | — | son nom à cet instant |
| entreprise_externe_id | texte(1,255) | oui | — | identifiant de la société chez SUPER PDP |
| jeton_acces_chiffre | texte(1,8000) | oui | — | jeton d'accès, chiffré par la clé de l'application |
| jeton_renouvellement_chiffre | texte(1,8000) | oui | — | jeton de renouvellement, chiffré de même |
| jeton_expire_le | instant | oui | — | expiration du jeton d'accès |
| accord_numero | texte(1,100) | oui | — | numéro de l'accord formel |
| accord_date | jour | oui | — | date de l'accord |
| signataire_nom | texte(1,255) | oui | — | nom de qui l'a signé |
| signataire_qualite | texte(1,150) | oui | — | sa qualité : représentant légal ou mandataire |
| adresses_accordees | liste de texte | oui | — | périmètre : adresses que l'accord couvre |
| active_le | instant | oui | — | instant où la connexion a commencé à servir |
| deconnectee_le | instant | oui | — | instant de la déconnexion |
| deconnectee_par_id | → users | oui | — | propriétaire qui a déconnecté ; vide quand PILIQI coupe la connexion à la fin de la relation |
| deconnectee_par_nom | texte(1,255) | oui | — | son nom à cet instant |

- Unique : `connexions_pdp_une_en_cours` : (societe_id) où `statut <> 'deconnectee'`
- Contrôle : `connexions_pdp_accord_entier` : `num_nonnulls(accord_numero, accord_date, signataire_nom, signataire_qualite, adresses_accordees) IN (0, 5) AND (adresses_accordees IS NULL OR cardinality(adresses_accordees) >= 1)`
- Contrôle : `connexions_pdp_active_avec_accord` : `(active_le IS NULL OR (accord_numero IS NOT NULL AND entreprise_externe_id IS NOT NULL)) AND CASE statut WHEN 'en_attente_accord' THEN active_le IS NULL WHEN 'active' THEN active_le IS NOT NULL ELSE true END` — rien ne se reçoit ni ne s'émet sans accord
- Contrôle : `connexions_pdp_deconnexion_datee` : `(statut = 'deconnectee') = (deconnectee_le IS NOT NULL) AND (deconnectee_par_id IS NULL) = (deconnectee_par_nom IS NULL) AND (deconnectee_par_id IS NULL OR deconnectee_le IS NOT NULL)`
- Contrôle : `connexions_pdp_jeton_date` : `(jeton_acces_chiffre IS NULL) = (jeton_expire_le IS NULL)`
- Index : (societe_id, id DESC) — onglet « Plateforme », connexion en cours ou dernière
- Figé : toujours : connectee_par_id, connectee_par_nom
- Figé : quand `accord_numero IS NOT NULL` : entreprise_externe_id, accord_numero, accord_date, signataire_nom, signataire_qualite, adresses_accordees — un autre accord est une autre connexion
- Figé : quand `statut = 'deconnectee'` : statut, active_le, deconnectee_le, deconnectee_par_id, deconnectee_par_nom — une connexion coupée ne reprend pas
- Déclencheur : `connexions_pdp_20_par_le_proprietaire` : refuse une connexion ou une déconnexion par un autre compte que le propriétaire, hors la coupure de PILIQI à la fin de la relation
