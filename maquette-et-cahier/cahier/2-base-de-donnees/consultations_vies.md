# consultations_vies

- Niveau : Établissement
- Partie : etablissement/clients
- Reprend : `database/migrations/2026_10_02_200006_create_consultations_vies_table.php`
- Rôle : chaque interrogation de VIES sur le n° de TVA d'un client, preuve d'une facture exonérée émise le même jour.
- Règles : territoires-et-ventes-hors-de-france.md:48-55
- Droits : ajout seul
- Formulaire : client_id
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| client_id | → clients | non | — | client dont le n° est interrogé |
| pays | texte(2) | non | — | préfixe du n° : EL pour la Grèce, XI pour l'Irlande du Nord |
| numero_tva | texte(2,12) | non | — | n° interrogé, sans son préfixe |
| demandeur_numero_tva | texte(4,14) | oui | — | n° de TVA de la société, envoyé comme demandeur ; vide si elle n'en a pas |
| etat | liste(valide, invalide, indisponible, erreur) | non | — | réponse de VIES |
| numero_consultation | texte(1,64) | oui | — | n° de consultation que VIES rend à un demandeur |
| nom | texte(1,255) | oui | — | nom renvoyé ; vide : non communiqué |
| adresse | texte(1,1000) | oui | — | adresse renvoyée ; vide : non communiquée |
| reponse | texte(1,20000) | oui | — | réponse brute de VIES ; vide quand le service n'a rien rendu |
| consultee_le | instant | non | — | instant de la consultation |
| auteur_id | → users | non | — | compte qui a demandé la vérification ou émis la facture |

- Contrôle : `consultations_vies_numero_forme` : `pays ~ '^[A-Z]{2}$' AND pays <> 'GR' AND numero_tva ~ '^[0-9A-Z+*]+$'`
- Contrôle : `consultations_vies_reponse_gardee` : `etat NOT IN ('valide', 'invalide') OR reponse IS NOT NULL` — une réponse de VIES se garde en entier
- Contrôle : `consultations_vies_numero_d_un_demandeur` : `numero_consultation IS NULL OR demandeur_numero_tva IS NOT NULL`
- Index : (etablissement_id, pays, numero_tva, consultee_le DESC) où `etat = 'valide'` — consultation « valide » du jour d'un même n°, à l'émission d'une facture
- Index : (etablissement_id, client_id, consultee_le DESC, id DESC) — onglet « VIES » de la fiche du client
