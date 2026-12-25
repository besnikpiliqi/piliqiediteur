# journal_audit

- Niveau : Société et établissement
- Partie : commun/emails-audit-et-fichiers
- Reprend : `database/migrations/2026_10_02_100008_create_journal_audit_table.php`
- Rôle : une entrée du journal d'audit d'une société ou d'un cabinet, chaînée par établissement ou par société et par catégorie.
- Règles : emails-audit-fichiers.md:38-52,79,106,111,112, connexion-et-securite.md:16,43,50,58, administration-de-l-editeur.md:39,44, comptes-et-equipe.md:23, equipe-du-cabinet.md:53,54, cabinets.md:50,66, achats-et-stock.md:66, tables-de-la-base.md:58,94,163,165,173, vitesse-et-tables-de-totaux.md:41, conservation-et-effacements.md:16,31,32,33,44
- Droits : ajout seul
- Auteurs : auteur facultatif
- Formulaire : aucune
- Conservation : aucune ligne ne se supprime ; la fonction des effacements vide une entrée d'accès après cinq ans, une connexion après un an, une vérification cinq ans après la fin de la relation, une opération après dix ans sur l'accord du propriétaire ; le rang et les deux empreintes restent

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| categorie | liste(operations, acces, connexions, verification) | non | — | opérations et réglages ; comptes, rôles et accès ; connexions ; vérification de la société et acceptations des conditions générales |
| sequence | grand(1,9223372036854775807) | non | — | rang de l'entrée dans sa chaîne |
| origine | liste(compte, editeur, systeme, autre_societe, lien) | non | — | un compte de la société ou de son cabinet, l'éditeur, une tâche de PILIQI, l'autre société d'un lien, ou une personne sans compte par un lien reçu |
| auteur_libelle | texte(1,300) | oui | — | auteur tel qu'il s'affiche : nom à cet instant, suivi de son cabinet, ou « L'éditeur » ; vide une fois l'entrée vidée |
| action | texte(1,60) | non | — | ce qui a été fait ; une connexion refusée a son action |
| dossier_id | → dossiers_cabinet | oui | — | au journal d'un cabinet, dossier que le geste touche |
| cible_uuid | uuid | oui | — | ligne touchée, dont l'action dit la table |
| cible_libelle | texte(1,255) | oui | — | son nom ou son numéro à cet instant, sans donnée personnelle inutile |
| motif_de_l_editeur | liste(demande_societe, erreur, securite, requisition, justice, impaye, fraude) | oui | — | catégorie du motif d'un acte de l'éditeur |
| anciennes_valeurs | json | oui | — | valeurs avant ; références json : etablissement et portee[] → etablissements, compte → users, chacune par son uuid |
| nouvelles_valeurs | json | oui | — | valeurs après, et précisions du geste ; références json : etablissement et portee[] → etablissements, compte → users, poste → postes_reconnus, chacune par son uuid ; pour une connexion, le nom de l'appareil et ce qui la rend sûre (poste reconnu ou appareil de confiance) |
| cle_id | texte(1,40) | non | — | nom de la clé HMAC qui a calculé les deux empreintes ; la clé reste hors de la base |
| empreinte_contenu | texte(64,64) | non | — | HMAC-SHA256 du contenu de l'entrée |
| empreinte | texte(64,64) | non | — | HMAC-SHA256 de l'empreinte de l'entrée d'avant et de l'empreinte du contenu |
| videe_le | instant | oui | — | instant où la fonction des effacements a vidé l'entrée |

- Unique : `journal_audit_rang` : (societe_id, etablissement_id, categorie, sequence) nuls égaux
- Contrôle : `journal_audit_contenu_ou_videe` : `(videe_le IS NULL AND auteur_libelle IS NOT NULL) OR (videe_le IS NOT NULL AND num_nonnulls(auteur_libelle, auteur_id, auteur_cabinet_id, cible_uuid, cible_libelle, anciennes_valeurs, nouvelles_valeurs) = 0)` — une entrée entière, ou vidée
- Contrôle : `journal_audit_auteur_de_son_origine` : `videe_le IS NOT NULL OR (origine = 'compte') = (num_nonnulls(auteur_id, auteur_cabinet_id) = 1)` — seul un geste d'un compte nomme un compte
- Contrôle : `journal_audit_motif_du_seul_editeur` : `motif_de_l_editeur IS NULL OR origine = 'editeur'` — un motif vient de l'éditeur
- Contrôle : `journal_audit_connexion_de_la_societe` : `categorie <> 'connexions' OR (etablissement_id IS NULL AND origine = 'compte' AND auteur_cabinet_id IS NULL)` — une connexion s'inscrit à la société du compte
- Contrôle : `journal_audit_valeurs_objets` : `(anciennes_valeurs IS NULL OR jsonb_typeof(anciennes_valeurs) = 'object') AND (nouvelles_valeurs IS NULL OR jsonb_typeof(nouvelles_valeurs) = 'object')` — des clés et des valeurs
- Index : (societe_id, created_at DESC, id DESC) — page « Journal d'audit » de la société et du cabinet, entrées de la période, et son export
- Index : (societe_id, dossier_id, created_at DESC, id DESC) où `dossier_id IS NOT NULL` — « Journal des dossiers » du cabinet, filtre par dossier
- Index : (societe_id, auteur_id, created_at DESC, id DESC) où `categorie = 'connexions'` — « Vos appareils et connexions » : vingt dernières connexions du compte, lues par sa fonction
- Index : (societe_id, cible_uuid) où `cible_uuid IS NOT NULL` — contrôle de chaque nuit : achat validé sans trace au journal
- Index : (societe_id, categorie, created_at) où `videe_le IS NULL AND categorie <> 'operations'` — fonction des effacements : entrées arrivées à leur terme
- Déclencheur : `journal_audit_20_suite_de_sa_chaine` : refuse une entrée dont le rang ne suit pas celui de la tête de sa chaîne (`tetes_journal_audit`), verrouillée par la même transaction
