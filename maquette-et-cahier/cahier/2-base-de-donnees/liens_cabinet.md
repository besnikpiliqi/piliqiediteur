# liens_cabinet

- Niveau : Racine
- Partie : societe/cabinet-comptable
- Reprend : `database/migrations/2026_10_02_100023_create_liens_cabinet_table.php`
- Rôle : le lien d'une société avec son cabinet, ou sa déclaration d'un expert-comptable sans cabinet dans PILIQI ; au rattachement, la même ligne passe de la déclaration au lien.
- Règles : tables-de-la-base.md:33,37,48-55, tables-de-la-base-suite.md:17,18,24, cabinets.md:35,41,42,59,61-63,68,70,73-78,87-95, cabinets-suite.md:35-39,43,48,50, isolation-et-lectures.md:44,46,48, isolation-cabinets.md:19,44,50,62,66,77,80,81, equipe-du-cabinet.md:78-86, demandes-repetees.md:25
- Droits : ajouter, modifier (cabinet_id, etat, actif_le, tous_les_etablissements, comptable_id, membres_ouverts, compte_demande_le, termine_le, fin_du_cote)
- Formulaire : siren_declare, tous_les_etablissements, membres_ouverts
- Conservation : jamais supprimé : les échanges et la comptabilité de la société le visent

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| cabinet_id | → societes | oui | — | société du cabinet lié ; vide pour une déclaration |
| origine | liste(invitation, demande_du_cabinet, demande_de_la_societe, declaration) | non | — | d'où naît la ligne ; une déclaration rattachée garde la sienne |
| siren_declare | texte(9,9) | oui | — | SIREN du cabinet déclaré par la société, sans unicité hors d'elle |
| denomination_declaree | texte(1,255) | oui | — | dénomination lue au répertoire Sirene le jour de la déclaration ; vide quand il ne la diffuse pas |
| etat | liste(declare, actif, termine) | non | — | déclaration en cours, lien actif, ou lien ou déclaration terminé |
| actif_le | instant | oui | — | naissance du lien, ou rattachement de la déclaration |
| tous_les_etablissements | booléen | non | true | « Tous les établissements, présents et futurs » ; sinon, la sélection de `etablissements_cabinet` |
| comptable_id | → users | oui | — | comptable de la déclaration, un seul à la fois, compte de la société |
| membres_ouverts | petit(0,999) | non | 0 | nombre de comptes que le propriétaire ouvre aux membres du comptable déclaré, qui n'y compte pas lui-même |
| compte_demande_le | instant | oui | — | « Demander un compte » du comptable déclaré, qui attend la réponse du propriétaire |
| termine_le | instant | oui | — | fin du lien ou de la déclaration |
| fin_du_cote | liste(client, cabinet, sans_initiative) | oui | — | du côté de qui la fin s'est décidée, seule part de sa cause que les deux sociétés lisent ; ni le refus de la mission ni le lien d'un autre cabinet ne s'y disent |

- Unique : `liens_cabinet_un_seul_en_cours` : (societe_id) où `etat IN ('declare', 'actif')`
- Unique : (societe_id, id, cabinet_id)
- Unique : (cabinet_id, id, societe_id)
- Clé : (societe_id, id, comptable_id) → users (societe_id, lien_id, id)
- Contrôle : `liens_cabinet_pas_soi_meme` : `cabinet_id IS NULL OR cabinet_id <> societe_id` — un cabinet n'est jamais son propre client
- Contrôle : `liens_cabinet_declaration_a_son_siren` : `(origine = 'declaration') = (siren_declare IS NOT NULL) AND (origine = 'declaration' OR (denomination_declaree IS NULL AND comptable_id IS NULL))` — le SIREN déclaré, sa dénomination et le comptable sont ceux d'une déclaration
- Contrôle : `liens_cabinet_siren_forme` : `siren_declare IS NULL OR siren_declare ~ '^[0-9]{9}$'` — neuf chiffres
- Contrôle : `liens_cabinet_cabinet_de_l_etat` : `CASE etat WHEN 'declare' THEN origine = 'declaration' AND cabinet_id IS NULL AND actif_le IS NULL WHEN 'actif' THEN cabinet_id IS NOT NULL AND actif_le IS NOT NULL ELSE (cabinet_id IS NULL) = (actif_le IS NULL) AND (cabinet_id IS NOT NULL OR origine = 'declaration') END` — un lien a son cabinet et sa date, une déclaration n'en a pas
- Contrôle : `liens_cabinet_membres_d_une_declaration` : `etat = 'declare' OR (membres_ouverts = 0 AND compte_demande_le IS NULL)` — le nombre de membres revient à 0 au rattachement et à la fin
- Contrôle : `liens_cabinet_fin_entiere` : `(etat = 'termine') = (termine_le IS NOT NULL) AND (termine_le IS NULL) = (fin_du_cote IS NULL)` — une fin a sa date et son côté
- Index : (cabinet_id, etat, actif_le DESC, id) — liste des liens du cabinet, et ses liens actifs que lit le contexte
- Index : (siren_declare) où `etat = 'declare'` — déclarations à rattacher quand un cabinet de ce SIREN devient vérifié et actif, et chaque heure
- Index : (societe_id, created_at DESC, id DESC) — « Mon expert-comptable », liens et déclarations de la société
- Figé : toujours : origine, siren_declare, denomination_declaree — la naissance ne se réécrit pas
- Figé : quand `cabinet_id IS NOT NULL` : cabinet_id, actif_le — un lien ne change jamais de cabinet
- Figé : quand `etat = 'termine'` : toute la ligne — un lien ou une déclaration finis ne revivent jamais
- Déclencheur : `liens_cabinet_20_parties_permises` : refuse, par une fonction de la base faite pour cela, un cabinet qui n'est pas validé, contrôlé 69.20Y ou 69.20Z, vérifié à l'Ordre et actif, date de son départ comprise, et, à la naissance, une société cliente qui n'est pas une entreprise validée, n'a pas « Votre comptable » ou est résiliée, close ou révoquée
- Déclencheur : `liens_cabinet_20_etats_dans_l_ordre` : refuse tout autre passage que de la déclaration au lien, et de l'un ou de l'autre à la fin
- Déclencheur : `liens_cabinet_20_membres_non_retires` : refuse un nombre de membres ouverts inférieur à celui des membres non retirés de la déclaration, le comptable à part
- Déclencheur : `liens_cabinet_90_comptable_en_place` : en fin de transaction, refuse une déclaration en cours sans comptable non retiré, et un compte de la déclaration non retiré après son rattachement ou sa fin
- Déclencheur : `liens_cabinet_90_selection_et_banque` : en fin de transaction, refuse une sélection sans aucun établissement, et le partage « banque en lecture seule » avec une sélection
