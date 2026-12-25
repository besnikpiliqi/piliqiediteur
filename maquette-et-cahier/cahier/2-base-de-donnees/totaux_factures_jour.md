# totaux_factures_jour

- Niveau : Établissement (ou Société pour une facture reçue « À attribuer »)
- Partie : societe/fonctions-et-options
- Reprend : nouvelle
- Rôle : factures qui comptent dans le nombre de factures de l'abonnement, jour par jour, écrites dans la transaction qui émet ou enregistre chacune ; une facture reçue sans établissement compte à la société, et le reste une fois attribuée.
- Règles : abonnements-formules.md:39-41, abonnements-formules.md:48, abonnements.md:92, vitesse-et-tables-de-totaux.md:18, vitesse-et-tables-de-totaux.md:19, administration-de-l-editeur.md:97
- Droits : ajouter, modifier (emises, recues)
- Formulaire : aucune
- Conservation : dix ans, sans effacement
- Sans uuid

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| jour | jour | non | — | jour de l'émission au calendrier de l'établissement, ou de la réception au calendrier du siège |
| emises | entier(0,99999999) | non | 0 | factures émises qui comptent |
| recues | entier(0,99999999) | non | 0 | factures reçues par la plateforme agréée qui comptent |

- Unique : (societe_id, etablissement_id, jour) nuls égaux
- Contrôle : `totaux_factures_jour_emises_d_un_etablissement` : `etablissement_id IS NOT NULL OR emises = 0` — seule une facture reçue peut n'avoir aucun établissement
- Index : (societe_id, jour) — factures comptées du mois ou de l'année payée : page « Abonnement », seuils et facture du mois
- Figé : toujours : jour — une ligne garde sa clé
