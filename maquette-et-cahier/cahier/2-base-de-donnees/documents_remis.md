# documents_remis

- Niveau : Lien
- Partie : cabinet/echanges
- Reprend : nouvelle
- Rôle : la copie, dans la société, d'une plaquette, d'une attestation ou d'une lettre de mission signée que son cabinet lié lui remet ; une tâche de PILIQI l'écrit dans la société.
- Règles : production-comptable-du-cabinet.md:37, isolation-cabinets.md:60,68,69, cabinet-hors-des-etablissements.md:39, equipe-du-cabinet.md:67,72, place-des-documents.md:13-15, tables-de-la-base.md:48-55
- Lecture : liens précédents
- Droits : ajouter, modifier (ouvert_le)
- Formulaire : aucune
- Conservation : dix ans, à la société même après la fin du lien, puis effacé par la fonction unique des effacements

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| cabinet_id | → societes | non | — | cabinet du lien ; l'expert-comptable déclaré n'a pas de livrable |
| nature | liste(plaquette, attestation, lettre_mission) | non | — | livrable remis |
| exercice_id | → exercices | oui | — | exercice de la plaquette ou de l'attestation |
| source_uuid | uuid | non | — | livrable ou lettre dans le cabinet, sans clé vers lui |
| nom_fichier | texte(1,255) | non | — | nom du PDF |
| taille | grand(1,99999999999) | non | — | octets |
| empreinte | texte(64) | non | — | empreinte SHA-256 du PDF |
| chemin | texte(1,255) | non | — | clé du PDF dans le stockage de la société |
| compte_dans_la_place | booléen | non | — | compte dans la place des documents : fichier déposé par le cabinet, jamais un PDF fait par PILIQI |
| remis_le | instant | non | — | « Remettre au client », ou signature des deux côtés |
| remis_par_cabinet_id | grand | non | — | chef de mission ou signataire qui remet, compte du cabinet |
| remis_par_nom | texte(1,500) | non | — | son nom à cet instant, suivi de son cabinet |
| remplace_id | → documents_remis | oui | — | livrable remis que celui-ci remplace, qui reste lisible |
| ouvert_le | instant | oui | — | première ouverture par un compte de la société, lue par l'équipe du dossier |

- Unique : (societe_id, lien_id, nature, source_uuid)
- Unique : `documents_remis_remplace_une_fois` : (societe_id, remplace_id) où `remplace_id IS NOT NULL`
- Clé : (societe_id, lien_id, cabinet_id) → liens_cabinet (societe_id, id, cabinet_id)
- Clé : (cabinet_id, remis_par_cabinet_id) → users (societe_id, id)
- Contrôle : `documents_remis_exercice_d_un_livrable` : `(nature = 'lettre_mission') = (exercice_id IS NULL)` — une plaquette et une attestation ont leur exercice
- Contrôle : `documents_remis_pas_lui_meme` : `remplace_id IS NULL OR remplace_id <> id`
- Contrôle : `documents_remis_empreinte_forme` : `empreinte ~ '^[0-9a-f]{64}$'`
- Index : (societe_id, remis_le DESC, id DESC) — « Mon expert-comptable », documents remis
- Index : (societe_id, exercice_id, nature, remis_le DESC) où `exercice_id IS NOT NULL` — livrables d'un exercice
- Index : (societe_id, taille) où `compte_dans_la_place` — contrôle de chaque nuit de la place des documents
- Figé : toujours : lien_id, cabinet_id, nature, exercice_id, source_uuid, nom_fichier, taille, empreinte, chemin, compte_dans_la_place, remis_le, remis_par_cabinet_id, remis_par_nom, remplace_id — un document remis ne change plus
- Figé : quand `ouvert_le IS NOT NULL` : ouvert_le — la première ouverture reste
- Déclencheur : `documents_remis_20_lien_actif` : refuse une remise hors d'un lien actif, relu sous verrou
- Déclencheur : `documents_remis_20_remplace_le_meme` : refuse de remplacer un document d'une autre nature ou d'un autre exercice
