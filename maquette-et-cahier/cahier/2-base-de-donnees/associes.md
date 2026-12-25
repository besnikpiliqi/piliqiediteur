# associes

- Niveau : Société
- Partie : societe/associes-et-dividendes
- Reprend : nouvelle
- Rôle : un associé de la société, avec ses titres.
- Règles : missions-du-cabinet.md:18,33,39,41,49, demandes-repetees.md:27, comptes-et-equipe.md:65, tables-de-la-base.md:48-55
- Lecture : hors établissement
- Droits : ajouter, modifier (nom, prenoms, siren, adresse, domicilie_en_france, travailleur_independant, nombre_titres, pourcentage_capital, sortie_le, note_par_id, note_par_cabinet_id, lien_id, cabinet_id, note_par_nom, note_par_qualite)
- Auteurs : note_par
- Formulaire : nature, nom, prenoms, siren, adresse, domicilie_en_france, travailleur_independant, nombre_titres, pourcentage_capital, entree_le, sortie_le
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| nature | liste(personne_physique, personne_morale) | non | — | personne physique ou société |
| nom | texte(1,150) | non | — | nom, ou dénomination |
| prenoms | texte(1,150) | oui | — | prénoms d'une personne physique |
| siren | texte(9,9) | oui | — | SIREN d'une société |
| adresse | texte(1,255) | oui | — | adresse |
| domicilie_en_france | booléen | non | false | personne physique domiciliée en France : ses paiements font rappeler la 2777 et l'IFU |
| travailleur_independant | booléen | non | false | dirigeant travailleur indépendant : la note d'une distribution avertit |
| nombre_titres | grand(1,999999999999) | non | — | titres |
| pourcentage_capital | entier(0,1000000) | non | — | part du capital, en millionièmes (250000 : 25 %) |
| entree_le | jour | non | — | entrée au capital |
| sortie_le | jour | oui | — | sortie |
| note_par_nom | texte(1,255) | non | — | auteur de la dernière saisie, son nom à cet instant |
| note_par_qualite | liste(proprietaire, expert_comptable, juriste, signataire) | non | — | sa qualité |

- Contrôle : `associes_nom_ecrit` : `nom ~ '\S'`
- Contrôle : `associes_personne_physique` : `nature = 'personne_physique' OR (NOT domicilie_en_france AND NOT travailleur_independant AND prenoms IS NULL)`
- Contrôle : `associes_siren_d_une_societe` : `siren IS NULL OR (nature = 'personne_morale' AND siren ~ '^[0-9]{9}$')`
- Contrôle : `associes_sortie_apres_entree` : `sortie_le IS NULL OR sortie_le >= entree_le`
- Contrôle : `associes_qualite_de_l_auteur` : `(note_par_cabinet_id IS NOT NULL) = (note_par_qualite IN ('juriste', 'signataire'))` — le propriétaire et l'expert-comptable déclaré écrivent par un compte de la société, les autres par le lien
- Index : (societe_id, entree_le, id) où `sortie_le IS NULL` — page « Associés et dividendes », associés présents
- Figé : toujours : nature, entree_le
- Déclencheur : `associes_20_auteur_permis` : refuse une saisie d'un comptable hors d'un lien actif ou d'une déclaration en cours qui a le partage « juridique »
