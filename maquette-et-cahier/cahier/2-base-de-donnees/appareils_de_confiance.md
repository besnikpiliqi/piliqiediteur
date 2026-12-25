# appareils_de_confiance

- Niveau : Société
- Partie : acces/connexion
- Reprend : nouvelle
- Rôle : un appareil personnel où un compte ne redonne pas le code de sa double authentification pendant trente jours.
- Règles : connexion-et-securite.md:30,38,47,59, isolation-et-lectures.md:98, administration-de-l-editeur.md:51, emails-audit-fichiers.md:117,122, tables-de-la-base.md:65, conservation-et-effacements.md:45
- Droits : ajouter, supprimer
- Formulaire : aucune
- Conservation : trente jours, puis supprimé ; plus tôt à son retrait depuis le profil, au retrait du compte, à la remise à zéro de la double authentification et à la récupération du compte

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| user_id | → users | non | — | compte qui a coché la case sur cet appareil |
| appareil | texte(1,100) | non | — | nom de l'appareil (navigateur et système), montré dans le profil |
| jeton_hache | texte(64,64) | non | — | secret : empreinte SHA-256 du témoin gardé par le navigateur, comparée en temps constant, sans unicité |
| expire_le | instant | non | — | fin, trente jours après la case cochée |

- Contrôle : `appareils_de_confiance_trente_jours` : `expire_le > created_at AND expire_le <= created_at + interval '720 hours'` — trente jours au plus
- Index : (societe_id, user_id, created_at DESC, id DESC) — « Appareils de confiance » du profil, et données du compte à télécharger
- Index : (societe_id, expire_le) — tâche qui supprime les appareils arrivés à leur fin
