# transmissions_propriete

- Niveau : Société
- Partie : societe/comptes
- Reprend : `database/migrations/2026_10_02_100020_create_transmissions_propriete_table.php`
- Rôle : une demande de transmission de la propriété, du propriétaire ou d'un transfert forcé de l'éditeur, et son issue.
- Règles : tables-de-la-base.md:65, comptes-et-equipe.md:102, comptes-et-equipe.md:104, inscription-et-verification.md:49, comptes-et-equipe.md:106, comptes-et-equipe.md:107, comptes-et-equipe.md:108, connexion-et-securite.md:61, isolation-et-lectures.md:98, emails-audit-fichiers.md:112, administration-de-l-editeur.md:51,52
- Droits : ajouter, modifier (annulee_le, acceptee_le, jeton_hache)
- Formulaire : destinataire_id, adresse
- Conservation : sans effacement ; l'empreinte du lien se vide trente jours après son usage, son annulation ou sa fin

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| demandee_par_id | → users | oui | — | propriétaire qui transmet ; vide pour un transfert forcé |
| recuperation_id | → recuperations_propriete | oui | — | transfert forcé décidé par l'éditeur, qui a créé cette transmission |
| destinataire_id | → users | non | — | compte qui devient propriétaire en acceptant |
| adresse | texte(3,255) | non | — | adresse où part le lien, qui devient l'adresse de connexion du nouveau propriétaire |
| jeton_hache | texte(64,64) | oui | — | secret : empreinte SHA-256 du lien, comparée en temps constant, sans unicité |
| expire_le | instant | non | — | fin du lien : 24 heures après son envoi, sept jours pour le compte nouveau d'un transfert forcé |
| annulee_le | instant | oui | — | annulation par le propriétaire, par une nouvelle demande ou par la clôture de l'inscription |
| acceptee_le | instant | oui | — | acceptation : la propriété passe à cet instant |

- Unique : `transmissions_propriete_une_en_cours` : (societe_id) où `annulee_le IS NULL AND acceptee_le IS NULL`
- Contrôle : `transmissions_propriete_une_origine` : `num_nonnulls(demandee_par_id, recuperation_id) = 1` — le propriétaire, ou l'éditeur
- Contrôle : `transmissions_propriete_une_issue` : `num_nonnulls(annulee_le, acceptee_le) <= 1` — annulée ou acceptée
- Contrôle : `transmissions_propriete_acceptee_a_temps` : `acceptee_le IS NULL OR acceptee_le <= expire_le` — un lien fini ne sert plus
- Contrôle : `transmissions_propriete_vers_un_autre` : `demandee_par_id IS NULL OR demandee_par_id <> destinataire_id` — jamais à soi-même
- Contrôle : `transmissions_propriete_adresse_en_minuscules` : `adresse = lower(adresse) AND adresse !~ '\s'` — comme toute adresse
- Index : (uuid) — transmission désignée par son lien, lue par sa fonction avant tout contexte
- Index : (societe_id, expire_le) où `jeton_hache IS NOT NULL` — tâche qui vide les empreintes trente jours après leur terme
- Figé : toujours : demandee_par_id, recuperation_id, destinataire_id, adresse, expire_le — une demande ne se réécrit pas
- Figé : quand `annulee_le IS NOT NULL OR acceptee_le IS NOT NULL` : annulee_le, acceptee_le — une issue est définitive
- Déclencheur : `transmissions_propriete_20_destinataire` : refuse un destinataire qui n'est pas un administrateur actif de la société, compte nouveau d'un transfert forcé compris, ou, dans un cabinet, un membre actif, et toute demande d'une inscription close
