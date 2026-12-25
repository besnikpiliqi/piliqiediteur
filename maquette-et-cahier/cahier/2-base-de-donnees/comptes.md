# comptes

- Niveau : Société
- Partie : societe/tenue-de-l-exercice
- Reprend : nouvelle
- Rôle : les comptes que visent les écritures de la société : ses subdivisions, et chaque compte de PILIQI dès qu'une écriture, une subdivision ou une désignation l'emploie.
- Règles : comptabilite-cloture-banque-et-tresorerie.md:55-61, comptabilite.md:40,65-70, vitesse-et-tables-de-totaux.md:72, tables-de-la-base-suite.md:27
- Droits : ajouter, modifier (libelle, archive_le), supprimer
- Formulaire : numero, libelle
- Conservation : dix ans depuis la clôture du dernier exercice qui l'emploie
- Lecture : comptable
- Auteurs : ouvert_par facultatif

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| numero | texte(1,12) | non | — | numéro, chiffres seulement |
| origine | liste(piliqi, societe) | non | — | compte de la liste de PILIQI, ou subdivision propre à la société |
| libelle | texte(1,100) | oui | — | intitulé d'une subdivision ; celui d'un compte de PILIQI se lit dans `pcg_comptes`, à la date voulue |
| parent_id | → comptes | oui | — | compte que la subdivision prolonge |
| compte_de_tiers | booléen | non | false | chaque ligne y porte un compte auxiliaire ; repris du compte de PILIQI |
| lettrable | booléen | non | false | ses lignes se lettrent ; repris du compte de PILIQI |
| archive_le | instant | oui | — | archivage : le compte ne reçoit plus d'écriture et reste aux éditions |
| ouvert_par_nom | texte(1,500) | oui | — | nom de qui a ouvert la subdivision, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société » |

- Unique : (societe_id, numero)
- Contrôle : `comptes_numero_en_chiffres` : `numero ~ '^[0-9]{1,12}$'`
- Contrôle : `comptes_subdivision_entiere` : `CASE origine WHEN 'societe' THEN num_nonnulls(libelle, parent_id, ouvert_par_nom) = 3 AND char_length(numero) > 3 AND num_nonnulls(ouvert_par_id, ouvert_par_cabinet_id) = 1 ELSE num_nonnulls(libelle, parent_id, archive_le, ouvert_par_nom, ouvert_par_id, ouvert_par_cabinet_id) = 0 END` — une subdivision a son intitulé, son parent et son auteur ; un compte de PILIQI n'a rien de propre
- Contrôle : `comptes_tiers_lettrable` : `lettrable OR NOT compte_de_tiers`
- Contrôle : `comptes_autre_que_son_parent` : `parent_id <> id`
- Index : (societe_id, parent_id, numero) — page « Plan de comptes », subdivisions de chaque compte
- Figé : toujours : numero, origine, parent_id, compte_de_tiers, lettrable, ouvert_par_id, ouvert_par_cabinet_id, ouvert_par_nom — un compte ne se renumérote pas
- Figé : quand `archive_le IS NOT NULL` : toute la ligne — un compte archivé ne change plus
- Déclencheur : `comptes_20_du_plan` : refuse un compte de PILIQI absent de la liste en vigueur, et une subdivision dont le numéro y figure, dont le parent a moins de trois chiffres, ou dont le parent n'est pas le plus long compte du plan par lequel elle commence
- Déclencheur : `comptes_20_encore_designe` : refuse d'archiver ou de supprimer une subdivision qui reçoit, ou recevra, les écritures générées d'un compte de PILIQI
- Déclencheur : `comptes_20_intitule_fige` : refuse de changer l'intitulé d'une subdivision qui porte une écriture d'un exercice clos
