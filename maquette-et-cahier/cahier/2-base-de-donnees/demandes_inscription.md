# demandes_inscription

- Niveau : Site (globale)
- Partie : acces/inscription
- Reprend : `database/migrations/2026_10_02_100000_create_demandes_inscription_table.php`
- Rôle : une demande d'inscription d'une société qui attend que son lien soit suivi, avant toute société.
- Règles : inscription-et-verification.md:19,31,40,64,68, connexion-et-securite.md:25,27,61,64, comptes-et-equipe.md:19,20,23, isolation-et-lectures.md:98, tables-de-la-base.md:65, emails-audit-fichiers.md:109, conservation-et-effacements.md:29
- Lecture : hors société
- Droits : ajouter, modifier (consommee_le), supprimer
- Formulaire : email, siren, type, password
- Conservation : trente jours après la fin de son lien, ou après la création de la société, puis supprimée
- Sans uuid

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| email | texte(3,255) | non | — | adresse du propriétaire, où part le lien |
| siren | texte(9,9) | non | — | SIREN saisi ; plusieurs demandes du même SIREN peuvent attendre |
| type | liste(entreprise, cabinet) | non | — | type d'activité choisi, qui peut encore changer sur la page du lien |
| password | texte(1,255) | non | — | secret : empreinte argon2id du mot de passe choisi |
| conditions_version | texte(1,20) | non | — | version des conditions générales acceptée à l'instant de la demande |
| adresse_ip | texte(2,45) | non | — | adresse IP de la demande |
| jeton_hache | texte(64,64) | non | — | secret : empreinte SHA-256 du lien envoyé, comparée en temps constant |
| expire_le | instant | non | — | fin du lien, 24 heures après son envoi |
| consommee_le | instant | oui | — | création de la société par cette demande ; le lien ne sert plus |

- Unique : (jeton_hache)
- Contrôle : `demandes_inscription_siren_forme` : `siren ~ '^[0-9]{9}$'` — neuf chiffres
- Contrôle : `demandes_inscription_email_en_minuscules` : `email = lower(email) AND email !~ '\s'` — comme toute adresse
- Contrôle : `demandes_inscription_fin_du_lien` : `expire_le > created_at` — le lien finit après son envoi
- Index : (expire_le) — tâche qui supprime les demandes finies depuis trente jours
- Figé : toujours : email, siren, type, password, conditions_version, adresse_ip, jeton_hache, expire_le — une demande ne se réécrit pas
- Déclencheur : `demandes_inscription_20_terme` : refuse de changer ou de vider l'instant où la demande a servi, et de supprimer une demande avant trente jours après cet instant ou, sans lui, après la fin de son lien
