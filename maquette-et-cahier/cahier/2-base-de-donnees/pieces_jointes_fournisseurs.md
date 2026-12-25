# pieces_jointes_fournisseurs

- Niveau : Société
- Partie : societe/fournisseurs
- Reprend : nouvelle
- Rôle : document de la fiche d'un fournisseur, lu et écrit dans le seul espace de la société : RIB reçu, attestation, conditions générales, catalogue.
- Règles : catalogue.md:102,104, conservation-et-effacements.md:21, emails-audit-fichiers.md:89,91,95-99, place-des-documents.md:13,17, vitesse-et-tables-de-totaux.md:97, demandes-repetees.md:29
- Lecture : hors établissement
- Droits : ajouter, modifier (retire_le, retire_par_id)
- Formulaire : nature
- Conservation : dix ans, sans effacement, retiré compris

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| fournisseur_id | → fournisseurs | non | — | fiche du fournisseur |
| nature | liste(rib, attestation, conditions_generales, catalogue, autre) | non | — | ce qu'est le document ; le téléchargement d'un RIB s'inscrit au journal d'audit comme un affichage de l'IBAN |
| nom_fichier | texte(1,255) | non | — | nom du fichier reçu, réécrit avec l'extension de son type |
| format | liste(pdf, jpeg, png, heic) | non | — | type lu dans le contenu de l'original |
| taille | grand(1,10485760) | non | — | taille de l'original en octets, comptée dans la place des documents |
| empreinte | texte(64) | non | — | empreinte SHA-256 de l'original |
| chemin | texte(1,255) | non | — | original gardé octet pour octet dans le stockage objet |
| chemin_affichage | texte(1,255) | oui | — | copie nettoyée d'une photo ; vide pour un PDF |
| recu_le | instant | non | — | instant de la réception |
| depose_par_id | → users | non | — | propriétaire ou administrateur qui a joint le document |
| retire_le | instant | oui | — | retrait ; le document reste gardé, marqué « Retiré » |
| retire_par_id | → users | oui | — | compte qui l'a retiré |

- Unique : `pieces_jointes_fournisseurs_une_fois` : (societe_id, fournisseur_id, empreinte) où `retire_le IS NULL`
- Contrôle : `pieces_jointes_fournisseurs_empreinte_forme` : `empreinte ~ '^[0-9a-f]{64}$'`
- Contrôle : `pieces_jointes_fournisseurs_copie_d_une_image` : `(format = 'pdf') = (chemin_affichage IS NULL)`
- Contrôle : `pieces_jointes_fournisseurs_retrait_signe` : `(retire_le IS NULL) = (retire_par_id IS NULL)`
- Index : (societe_id, fournisseur_id, recu_le DESC, id DESC) — section « Documents » de la fiche
- Index : (societe_id, taille) — contrôle de chaque nuit de la place des documents, retirés compris
- Figé : toujours : fournisseur_id, nature, nom_fichier, format, taille, empreinte, chemin, chemin_affichage, recu_le, depose_par_id — un fichier reçu ne change jamais
- Figé : quand `retire_le IS NOT NULL` : toute la ligne — un document retiré le reste
- Déclencheur : `pieces_jointes_fournisseurs_20_espace_de_la_societe` : refuse une écriture dans le contexte d'un établissement, et tout auteur autre que le propriétaire ou un administrateur
