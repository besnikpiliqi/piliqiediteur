# formalites

- Niveau : Société
- Partie : societe/associes-et-dividendes
- Reprend : nouvelle
- Rôle : une formalité faite sur le guichet unique, hors de PILIQI, notée avec son récépissé.
- Règles : missions-du-cabinet.md:32,35,36, demandes-repetees.md:27, conservation-et-effacements.md:16, tables-de-la-base.md:48-55
- Lecture : hors établissement
- Droits : ajout seul
- Auteurs : note_par
- Formulaire : nature, objet, exercice, faite_le, reference
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| nature | liste(depot_comptes, beneficiaires_effectifs, modification) | non | — | dépôt des comptes, bénéficiaires effectifs ou modification |
| objet | texte(1,255) | oui | — | ce qui est modifié |
| exercice | jour | oui | — | date de clôture de l'exercice dont les comptes sont déposés |
| faite_le | jour | non | — | date du dépôt |
| reference | texte(1,100) | oui | — | référence du guichet |
| chemin | texte(1,255) | non | — | clé du récépissé dans le stockage |
| taille | grand(1,9223372036854775807) | non | — | octets |
| empreinte | texte(64,64) | non | — | son SHA-256 |
| note_par_nom | texte(1,255) | non | — | auteur de la note, son nom à cet instant |
| note_par_qualite | liste(proprietaire, expert_comptable, juriste, signataire) | non | — | sa qualité |

- Contrôle : `formalites_de_sa_nature` : `(nature = 'depot_comptes') = (exercice IS NOT NULL) AND (nature = 'modification') = (objet IS NOT NULL) AND (exercice IS NULL OR faite_le > exercice)`
- Contrôle : `formalites_empreinte_forme` : `empreinte ~ '^[0-9a-f]{64}$'`
- Contrôle : `formalites_qualite_de_l_auteur` : `(note_par_cabinet_id IS NOT NULL) = (note_par_qualite IN ('juriste', 'signataire'))` — le propriétaire et l'expert-comptable déclaré écrivent par un compte de la société, les autres par le lien
- Index : (societe_id, faite_le DESC, id DESC) — formalités de « Associés et dividendes » et de « Juridique »
- Index : (societe_id, exercice) où `nature = 'depot_comptes'` — dépôt des comptes qui vaut approbation pour l'associé unique dirigeant
- Déclencheur : `formalites_20_auteur_permis` : refuse une note d'un comptable hors d'un lien actif ou d'une déclaration en cours qui a le partage « juridique »
