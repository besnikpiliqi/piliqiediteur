# connexions_stripe_en_cours

- Niveau : Société et établissement
- Partie : societe/integrations
- Reprend : nouvelle
- Rôle : connexion d'un compte Stripe commencée par le propriétaire et attendue au retour de Stripe, pour la société ou, quand la ligne en porte un, pour un seul établissement ; elle sert une seule fois.
- Règles : integrations-et-paiement-en-ligne.md:24, vitesse-et-tables-de-totaux.md:84,87, conservation-et-effacements.md:47, isolation-et-lectures.md:98
- Droits : ajouter, modifier (utilise_le), supprimer
- Formulaire : aucune
- Conservation : un jour après son expiration ou son usage, puis supprimée

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| empreinte_secret | texte(64,64) | non | — | secret : empreinte SHA-256 du secret de 32 octets confié à Stripe, comparée en temps constant, sans unicité |
| proprietaire_id | → users | non | — | propriétaire qui connecte ; un autre compte ne la termine pas |
| empreinte_session | texte(64,64) | non | — | empreinte de sa session ; une autre session ne la termine pas |
| expire_le | instant | non | — | dix minutes après son départ |
| utilise_le | instant | oui | — | retour de Stripe accepté |

- Contrôle : `connexions_stripe_en_cours_empreintes` : `empreinte_secret ~ '^[0-9a-f]{64}$' AND empreinte_session ~ '^[0-9a-f]{64}$'`
- Index : (expire_le) — tâche qui supprime les connexions expirées ou servies depuis un jour
- Figé : toujours : empreinte_secret, proprietaire_id, empreinte_session, expire_le
- Déclencheur : `connexions_stripe_en_cours_20_un_seul_usage` : refuse de poser une seconde fois l'instant d'usage, de le vider, ou de le poser après l'expiration
- Déclencheur : `connexions_stripe_en_cours_20_suppression_au_terme` : refuse la suppression d'une connexion qui n'est ni expirée ni servie depuis un jour
