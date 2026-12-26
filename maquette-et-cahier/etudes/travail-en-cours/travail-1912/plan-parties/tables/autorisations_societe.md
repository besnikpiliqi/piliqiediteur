### autorisations_societe

- Niveau : Société
- Partie : societe/comptes
- Reprend : `database/migrations/2026_10_02_100007_create_autorisations_societe_table.php`
- Rôle : une ligne par autorisation de société cochée à un administrateur ; décocher supprime la ligne.
- Règles : TAB34, CEQ37, CEQ41, CEQ45, CEQ46, CEQ109, CEQ110, ACT43
- Droits : ajouter, supprimer
- Formulaire : autorisation
- Conservation : supprimée quand la case se décoche ; chaque geste est au journal d'audit
- Sans uuid

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| user_id | → users | non | — | administrateur qui a la case |
| espace | liste(societe) | non | societe | espace du référentiel, toujours celui de la société |
| autorisation | texte(1,60) | non | — | clé de la case dans le référentiel |

- Unique : (societe_id, user_id, autorisation)
- Clé : (espace, autorisation) → referentiel_autorisations_etablissement (espace, cle)
- Déclencheur : `autorisations_societe_20_administrateur_seul` : refuse une autorisation de société à un compte qui n'est pas administrateur
- Déclencheur : `autorisations_societe_20_acces_a_tous` : refuse « Paramètres de la société » et « Tenir la comptabilité » à un administrateur qui n'a pas l'accès à tous les établissements
