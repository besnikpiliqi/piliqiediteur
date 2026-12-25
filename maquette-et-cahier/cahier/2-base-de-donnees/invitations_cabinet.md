# invitations_cabinet

- Niveau : Cabinet
- Partie : cabinet/invitations-et-demandes
- Reprend : `database/migrations/2026_10_02_100022_create_invitations_cabinet_table.php`
- Rôle : une invitation d'un cabinet à une entreprise, ou une demande de lien entre un cabinet et une société, dans un sens ou dans l'autre ; la société y lit, y envoie, y retire et y répond par les seules fonctions de la base faites pour cela, filtrées par `client_societe_id`.
- Règles : cabinets.md:31,32,41-49,52-57,73,77,96, cabinets-suite.md:27-30,48,52, isolation-cabinets.md:42,43,47,49,62,64,65,81, tables-de-la-base-suite.md:21,25, isolation-et-lectures.md:98, equipe-du-cabinet.md:60,63,71, vitesse-et-tables-de-totaux.md:40,41, conservation-et-effacements.md:30, demandes-repetees.md:25
- Droits : ajouter, modifier (client_societe_id, etat, expire_le, finie_le), supprimer
- Formulaire : siren, email, etablissement_facturation_id, etablissements
- Conservation : 48 heures après sa fin ; sept jours après un refus, ou après le retrait ou l'expiration d'une demande de lien ; puis supprimée par la tâche des effacements

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| sens | liste(invitation, demande_du_cabinet, demande_de_la_societe) | non | — | invitation d'un SIREN qu'aucune société n'a pris, demande du cabinet à une société inscrite, ou demande d'une société au cabinet |
| siren | texte(9,9) | non | — | SIREN invité, ou celui de la société qui demande |
| client_societe_id | → societes | oui | — | société qui a pris ce SIREN ; vide tant que l'invitation n'est pas acceptée |
| email | texte(3,255) | oui | — | adresse où part le lien ; vide pour une demande de la société |
| jeton_hache | texte(64) | oui | — | secret : empreinte SHA-256 du jeton du lien, sans unicité |
| etablissement_facturation_id | → etablissements | oui | — | établissement du cabinet du futur dossier ; pour une demande de la société, le propriétaire du cabinet le choisit en l'acceptant |
| etablissements | json | oui | — | invitation : établissements choisis au répertoire Sirene, sous les seules clés siret, code_activite et activites |
| etat | liste(ouverte, en_attente, acceptee, refusee, expiree, retiree, close, non_activee) | non | ouverte | « En attente » : acceptée par une société sans « Votre comptable » ; « Close » : rendue caduque par PILIQI ; « Non activée » : son adresse ne peut pas devenir une adresse de connexion |
| expire_le | instant | oui | — | 7 × 24 heures après l'envoi ; vide « En attente » |
| finie_le | instant | oui | — | acceptation, refus, retrait, expiration ou autre fin |
| auteur_id | → users | oui | — | propriétaire du cabinet qui l'a envoyée |
| auteur_client_id | grand | oui | — | propriétaire de la société qui a fait la demande |
| auteur_nom | texte(1,255) | non | — | nom de l'auteur à cet instant |

- Unique : `invitations_cabinet_une_seule_en_cours` : (societe_id, siren) où `etat IN ('ouverte', 'en_attente')`
- Clé : (client_societe_id, auteur_client_id) → users (societe_id, id)
- Contrôle : `invitations_cabinet_siren_forme` : `siren ~ '^[0-9]{9}$'` — neuf chiffres
- Contrôle : `invitations_cabinet_pas_le_cabinet` : `client_societe_id IS NULL OR client_societe_id <> societe_id` — un cabinet ne s'invite pas
- Contrôle : `invitations_cabinet_un_auteur_de_son_cote` : `CASE WHEN sens = 'demande_de_la_societe' THEN auteur_id IS NULL AND auteur_client_id IS NOT NULL ELSE auteur_id IS NOT NULL AND auteur_client_id IS NULL END` — exactement un auteur
- Contrôle : `invitations_cabinet_contenu_du_sens` : `(sens = 'demande_de_la_societe') = (num_nonnulls(email, jeton_hache, etablissement_facturation_id) = 0) AND num_nonnulls(email, jeton_hache, etablissement_facturation_id) IN (0, 3) AND (sens = 'invitation') = (etablissements IS NOT NULL)` — une invitation porte ses établissements, une demande du cabinet son lien, une demande de la société ni l'un ni l'autre
- Contrôle : `invitations_cabinet_etablissements_liste` : `etablissements IS NULL OR CASE WHEN jsonb_typeof(etablissements) = 'array' THEN jsonb_array_length(etablissements) >= 1 ELSE false END` — au moins un établissement
- Contrôle : `invitations_cabinet_societe_du_sens` : `(sens = 'invitation' OR client_societe_id IS NOT NULL) AND (sens <> 'invitation' OR etat <> 'ouverte' OR client_societe_id IS NULL) AND (etat <> 'en_attente' OR (sens = 'invitation' AND client_societe_id IS NOT NULL))` — une demande vise une société inscrite, une invitation ouverte un SIREN libre, et seule une invitation attend « Votre comptable »
- Contrôle : `invitations_cabinet_fin_datee` : `(etat IN ('ouverte', 'en_attente')) = (finie_le IS NULL) AND (etat <> 'ouverte' OR expire_le IS NOT NULL) AND (etat <> 'en_attente' OR expire_le IS NULL)` — seule l'invitation « En attente » n'expire pas
- Index : (societe_id, etat, expire_le, id) — liste des invitations et demandes du cabinet, leur nombre par état, et liste de « Quitter PILIQI »
- Index : (client_societe_id, etat, id) où `client_societe_id IS NOT NULL` — invitation et demandes d'une société, lues par elle
- Index : (siren) où `etat = 'ouverte' AND sens = 'invitation'` — invitations rendues caduques quand une société prend ce SIREN
- Index : (uuid) — invitation ou demande que désigne son lien, avant toute société
- Index : (expire_le) où `etat = 'ouverte'` — tâche de chaque heure qui fait expirer
- Index : (finie_le) où `finie_le IS NOT NULL` — tâche des effacements
- Index : (societe_id, siren, finie_le DESC) où `finie_le IS NOT NULL` — délai de 7 × 24 heures avant une nouvelle invitation ou demande
- Index : (societe_id, created_at) — au plus cinquante envois sur 24 heures glissantes
- Figé : toujours : sens, siren, email, jeton_hache, etablissement_facturation_id, etablissements, auteur_id, auteur_client_id, auteur_nom — un envoi ne se corrige pas : il se retire et un autre part
- Déclencheur : `invitations_cabinet_20_etats_dans_l_ordre` : refuse de sortir d'un état fini, et tout passage vers « En attente » autre que depuis une invitation ouverte
- Déclencheur : `invitations_cabinet_20_parties_permises` : refuse, par une fonction de la base faite pour cela, un envoi ou une acceptation d'un cabinet qui n'est pas vérifié et actif, et un envoi au SIREN pris par un cabinet ou à une société résiliée, close ou révoquée
- Déclencheur : `invitations_cabinet_20_nombre_et_delai` : refuse le cinquante et unième envoi du cabinet en 24 heures, et un nouvel envoi à la même partie moins de 7 × 24 heures après un refus, ou après le retrait ou l'expiration d'une demande
- Déclencheur : `invitations_cabinet_20_effacement_au_terme` : refuse de supprimer une ligne en cours ou avant le terme de sa conservation
