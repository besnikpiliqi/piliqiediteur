# attestations_assurance

- Niveau : Société
- Partie : etablissement/attestations-d-assurance
- Reprend : nouvelle
- Rôle : attestation d'assurance décennale déposée par la société, jointe aux devis et aux factures de travaux des établissements qu'elle couvre.
- Règles : hebergement-chantiers-location.md:92-95, isolation-et-lectures.md:39, demandes-repetees.md:17, emails-audit-fichiers.md:84, place-des-documents.md:14, tableau-de-bord.md:40
- Droits : ajouter, modifier (assureur, numero_contrat, valable_du, valable_au, activites_couvertes, couverture_geographique)
- Formulaire : assureur, numero_contrat, valable_du, valable_au, activites_couvertes, couverture_geographique
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| assureur | texte(1,200) | non | — | nom de l'assureur |
| numero_contrat | texte(1,100) | non | — | numéro du contrat d'assurance |
| valable_du | jour | non | — | premier jour de validité |
| valable_au | jour | non | — | dernier jour de validité |
| activites_couvertes | texte(1,2000) | non | — | activités que l'attestation couvre |
| couverture_geographique | texte(1,300) | non | — | où l'assurance vaut |
| nom_fichier | texte(1,255) | non | — | nom du PDF reçu, nettoyé |
| taille | grand(1,10485760) | non | — | taille du PDF en octets, mesurée par le serveur ; elle ne compte pas dans la place des documents |
| empreinte | texte(64) | non | — | empreinte SHA-256 du PDF reçu |
| chemin | texte(1,255) | non | — | PDF gardé octet pour octet dans le stockage objet |
| recu_le | instant | non | — | instant de la réception du PDF |
| depose_par_id | → users | non | — | compte qui a déposé l'attestation |

- Unique : (societe_id, empreinte)
- Contrôle : `attestations_assurance_periode` : `valable_au >= valable_du`
- Contrôle : `attestations_assurance_empreinte_forme` : `empreinte ~ '^[0-9a-f]{64}$'`
- Index : (societe_id, valable_au DESC, id DESC) — liste des attestations de la société ; « À faire » de la société, attestation qui finit dans les 30 jours
- Figé : toujours : nom_fichier, taille, empreinte, chemin, recu_le, depose_par_id — un fichier reçu ne change jamais
