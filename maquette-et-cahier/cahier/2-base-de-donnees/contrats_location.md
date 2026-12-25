# contrats_location

- Niveau : Établissement
- Partie : etablissement/contrats-de-location
- Reprend : nouvelle
- Rôle : contrat de location d'un bien à un client, de son brouillon à sa clôture, avec le dépôt de garantie encore détenu.
- Règles : hebergement-chantiers-location.md:102-115, documents-de-vente.md:32,121, paiements-et-avoirs.md:81-90, territoires-et-ventes-hors-de-france.md:59, tableau-de-bord.md:41
- Droits : ajouter, modifier (client_id, service_id, objet, debut, fin, moyen_de_transport, prix_ttc, periodicite, depot_prevu, conditions_restitution, propose_le, numero, signe_le, signature, prochaine_echeance, clos_le, depot_detenu), supprimer
- Formulaire : client_id, service_id, objet, debut, fin, moyen_de_transport, prix_ttc, periodicite, depot_prevu, conditions_restitution, signe_le, clos_le
- Conservation : dix ans, sans effacement ; seul un brouillon se supprime

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| client_id | → clients | non | — | locataire |
| service_id | → services | non | — | service de location facturé ; sa fiche donne le taux de TVA et la catégorie de la facture du loyer |
| objet | texte(1,500) | non | — | bien loué |
| debut | jour | non | — | premier jour de la location |
| fin | jour | non | — | dernier jour de la location ; la durée se lit de ces deux jours |
| moyen_de_transport | liste(aucun, vehicule, bateau) | non | aucun | case « Moyen de transport » ; un bateau a son propre seuil de durée |
| prix_ttc | centimes(0,99999999999) | non | — | prix TTC de chaque échéance |
| periodicite | liste(unique, hebdomadaire, mensuelle) | non | — | rythme des loyers |
| depot_prevu | centimes(0,99999999999) | non | 0 | dépôt de garantie prévu au contrat |
| conditions_restitution | texte(1,5000) | oui | — | conditions de restitution, exigées dès que le contrat se propose par le lien ou se signe |
| propose_le | instant | oui | — | envoi du contrat par le lien de réponse ; le retrait du lien le vide, et le contrat se modifie de nouveau |
| numero | texte(1,40) | oui | — | numéro de la série « CTR », pris à la signature |
| signe_le | jour | oui | — | jour de la signature ; vide pour un brouillon |
| signature | liste(papier, en_ligne) | oui | — | signé sur papier, ou accepté par le lien de réponse |
| prochaine_echeance | jour | oui | — | prochain loyer à préparer, avancé dans la transaction qui prépare la facture ; vide quand il n'en reste aucun |
| clos_le | jour | oui | — | clôture du contrat |
| depot_detenu | centimes(0,99999999999) | non | 0 | dépôt reçu ni rendu ni gardé, changé dans la transaction de chaque dépôt reçu, rendu ou gardé |
| auteur_id | → users | non | — | compte qui a créé le contrat, au nom de qui se prépare la facture du loyer |
| statut | calculé texte : `CASE WHEN clos_le IS NOT NULL THEN 'clos' WHEN signe_le IS NOT NULL THEN 'signe' ELSE 'brouillon' END` | non | — | état montré par la liste |

- Unique : (etablissement_id, numero)
- Contrôle : `contrats_location_periode` : `fin >= debut`
- Contrôle : `contrats_location_signature_complete` : `num_nonnulls(numero, signe_le, signature) IN (0, 3)`
- Contrôle : `contrats_location_conditions_ecrites` : `(propose_le IS NULL AND signe_le IS NULL) OR conditions_restitution IS NOT NULL`
- Contrôle : `contrats_location_accepte_par_le_lien` : `signature IS NULL OR signature <> 'en_ligne' OR propose_le IS NOT NULL`
- Contrôle : `contrats_location_cloture_apres_signature` : `clos_le IS NULL OR (signe_le IS NOT NULL AND clos_le >= signe_le)`
- Contrôle : `contrats_location_echeance_d_un_contrat_signe` : `prochaine_echeance IS NULL OR (signe_le IS NOT NULL AND clos_le IS NULL AND prochaine_echeance BETWEEN debut AND fin)`
- Contrôle : `contrats_location_depot_d_un_contrat_signe` : `depot_detenu = 0 OR signe_le IS NOT NULL`
- Index : (etablissement_id, debut DESC, id DESC) — liste des contrats, filtre « Tous »
- Index : (etablissement_id, statut, debut DESC, id DESC) — liste des contrats, filtres « En cours », « À signer » et « Clos »
- Index : (etablissement_id, clos_le, id) où `clos_le IS NOT NULL AND depot_detenu > 0` — filtre « Dépôt à rendre » et « À faire », dépôt de garantie à rendre
- Index : (etablissement_id, prochaine_echeance) où `prochaine_echeance IS NOT NULL` — tâche planifiée qui prépare la facture de chaque loyer
- Figé : quand `propose_le IS NOT NULL OR signe_le IS NOT NULL` : client_id, service_id, objet, debut, fin, moyen_de_transport, prix_ttc, periodicite, depot_prevu, conditions_restitution — le client accepte ce qu'il a reçu, et un contrat signé ne change plus
- Figé : quand `signe_le IS NOT NULL` : propose_le, numero, signe_le, signature
- Figé : quand `clos_le IS NOT NULL` : clos_le — un contrat clos ne se rouvre pas
- Figé : toujours : auteur_id
