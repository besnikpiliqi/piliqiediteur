# fournisseurs

- Niveau : Société
- Partie : societe/fournisseurs
- Reprend : `database/migrations/2026_10_02_200002_create_fournisseurs_table.php`
- Rôle : fiche d'un fournisseur de la société, proposée dans chacun de ses établissements, avec son contact.
- Règles : catalogue.md:20-22,84-101, tables-de-la-base.md:46, vitesse-et-tables-de-totaux.md:60,79, conservation-et-effacements.md:39, isolation-et-lectures.md:65, emails-audit-fichiers.md:92, demandes-repetees.md:29
- Droits : ajouter, modifier (nom, pays, territoire_hors_union, siren, siret, numero_tva, identifiant_etranger, adresse, complement_adresse, code_postal, ville, telephone, email, contact_nom, contact_fonction, modifie_le, modifie_par_id, modifie_par_nom, modifie_dans_etablissement_id, archive_le)
- Formulaire : nom, pays, territoire_hors_union, siren, siret, numero_tva, identifiant_etranger, adresse, complement_adresse, code_postal, ville, telephone, email, contact_nom, contact_fonction
- Conservation : jamais supprimé ; le nom et la fonction du contact s'effacent trois ans après l'archivage

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| nom | texte(1,150) | non | — | nom ou dénomination |
| nom_cle | clé(nom) | non | — | nom sans casse ni accents |
| pays | texte(2) | non | FR | code du pays ou du territoire ; la métropole et l'outre-mer (FR, GP, MQ, GF, RE, YT, MF, BL, PM) sont établis en France |
| territoire_hors_union | liste(canaries, ceuta, melilla, aland, athos, heligoland, busingen, livigno, campione) | oui | — | territoire hors de l'Union pour la TVA, dans un pays de l'Union |
| siren | texte(9) | oui | — | SIREN, exigé pour un fournisseur établi en France |
| siret | texte(14) | oui | — | SIRET, facultatif |
| numero_tva | texte(4,14) | oui | — | n° de TVA intracommunautaire, sans séparateurs |
| identifiant_etranger | texte(1,50) | oui | — | autre identifiant d'un fournisseur établi hors de France |
| adresse | texte(1,255) | oui | — | adresse |
| complement_adresse | texte(1,255) | oui | — | complément de l'adresse |
| code_postal | texte(1,10) | oui | — | code postal |
| ville | texte(1,100) | oui | — | ville |
| telephone | texte(1,30) | oui | — | téléphone |
| email | texte(3,254) | oui | — | adresse e-mail |
| email_cle | clé(email) | oui | — | adresse e-mail sans casse |
| contact_nom | texte(1,100) | oui | — | nom du contact |
| contact_nom_cle | clé(contact_nom) | oui | — | nom du contact sans casse ni accents |
| contact_fonction | texte(1,100) | oui | — | fonction du contact |
| cree_par_id | → users | non | — | compte qui a créé la fiche ou l'a importée |
| cree_par_nom | texte(1,255) | non | — | son nom à cet instant |
| cree_dans_etablissement_id | → etablissements | oui | — | établissement de la création ; vide : l'espace de la société ; jamais montré dans un établissement |
| modifie_le | instant | oui | — | dernière modification |
| modifie_par_id | → users | oui | — | compte de cette modification |
| modifie_par_nom | texte(1,255) | oui | — | son nom à cet instant |
| modifie_dans_etablissement_id | → etablissements | oui | — | établissement de cette modification ; vide : l'espace de la société |
| archive_le | instant | oui | — | archivage : il n'est plus proposé ni montré dans aucun établissement, et se restaure |

- Unique : (societe_id, siret)
- Contrôle : `fournisseurs_nom_ecrit` : `nom ~ '\S'`
- Contrôle : `fournisseurs_pays_forme` : `pays ~ '^[A-Z]{2}$'`
- Contrôle : `fournisseurs_territoire_de_son_pays` : `territoire_hors_union IS NULL OR pays = CASE WHEN territoire_hors_union IN ('canaries', 'ceuta', 'melilla') THEN 'ES' WHEN territoire_hors_union = 'aland' THEN 'FI' WHEN territoire_hors_union = 'athos' THEN 'GR' WHEN territoire_hors_union IN ('heligoland', 'busingen') THEN 'DE' ELSE 'IT' END`
- Contrôle : `fournisseurs_siren_forme` : `siren IS NULL OR siren ~ '^[0-9]{9}$'`
- Contrôle : `fournisseurs_siret_de_son_siren` : `siret IS NULL OR (siren IS NOT NULL AND siret ~ '^[0-9]{14}$' AND left(siret, 9) = siren)`
- Contrôle : `fournisseurs_numero_tva_forme` : `numero_tva IS NULL OR (numero_tva ~ '^[A-Z]{2}[0-9A-Z+*]{2,12}$' AND left(numero_tva, 2) <> 'GR')` — le préfixe de la Grèce est EL
- Contrôle : `fournisseurs_identifie` : `CASE WHEN pays IN ('FR', 'GP', 'MQ', 'GF', 'RE', 'YT', 'MF', 'BL', 'PM') THEN siren IS NOT NULL AND identifiant_etranger IS NULL ELSE siren IS NULL AND num_nonnulls(numero_tva, identifiant_etranger) >= 1 END` — un SIREN en France, un n° de TVA ou un autre identifiant ailleurs
- Contrôle : `fournisseurs_email_forme` : `email IS NULL OR email ~ '^[^@\s]+@[^@\s]+$'`
- Contrôle : `fournisseurs_fonction_d_un_contact` : `contact_fonction IS NULL OR contact_nom IS NOT NULL`
- Contrôle : `fournisseurs_modification_signee` : `num_nonnulls(modifie_le, modifie_par_id, modifie_par_nom) IN (0, 3) AND (modifie_dans_etablissement_id IS NULL OR modifie_le IS NOT NULL)`
- Index : (societe_id, nom_cle, id) — liste des fournisseurs et tri « Fournisseur », choix d'un fournisseur sur un achat ou une charge
- Index : (societe_id, nom_cle, id) où `archive_le IS NOT NULL` — filtre « Archivés » et son compteur
- Index : (societe_id, pays, nom_cle, id) — filtre « Pays ou territoire »
- Index : (societe_id, siren, id) — tri « SIREN », alerte de doublon à la saisie et à l'import
- Index : (societe_id, numero_tva, id) — tri « N° de TVA »
- Index : (societe_id, email_cle, id) — tri « E-mail »
- Index : (societe_id, cree_dans_etablissement_id, nom_cle, id) — tri « Créée dans », un établissement après l'autre
- Index : (societe_id, nom_cle) trigrammes — recherche d'un fournisseur
- Index : (societe_id, contact_nom_cle, id) où `contact_nom IS NOT NULL` — recherche d'une personne parmi les contacts
- Index : (societe_id, archive_le) où `archive_le IS NOT NULL AND contact_nom IS NOT NULL` — tâche de nuit, contacts à effacer trois ans après l'archivage
- Figé : toujours : cree_par_id, cree_par_nom, cree_dans_etablissement_id — la création ne se réécrit pas
- Déclencheur : `fournisseurs_20_archive_par_la_societe` : refuse d'archiver ou de restaurer une fiche dans le contexte d'un établissement, et toute écriture au nom d'un expert-comptable déclaré
- Déclencheur : `fournisseurs_20_pas_la_societe` : refuse le SIREN de la société elle-même, saisi seul, dans un SIRET ou dans un n° de TVA français
- Déclencheur : `fournisseurs_20_une_societe_qui_revend` : refuse une nouvelle fiche dans une société dont aucun établissement n'a coché « Revente d'articles »
