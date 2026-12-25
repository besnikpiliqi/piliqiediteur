# presentations_livre

- Niveau : Établissement
- Partie : etablissement/livre-de-police
- Reprend : nouvelle
- Rôle : présentation du livre de police à l'autorité, avec le PDF remis et le résultat du contrôle de sa chaîne ; écrite par une fonction de la base, même dans une société suspendue, un établissement fermé ou cédé et un livre clos.
- Règles : livre-de-police-et-occasion.md:20,22,23, conservation-et-effacements.md:49, tables-de-la-base.md:162
- Droits : lecture seule
- Formulaire : aucune
- Conservation : dix ans ; le PDF s'efface un an après la présentation, par une fonction de la base, son empreinte restant

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| livre_id | → livres_police | non | — | livre présenté |
| periode_du | jour | non | — | premier jour présenté |
| periode_au | jour | non | — | dernier jour présenté |
| rupture_rang | entier(1,2147483647) | oui | — | premier rang où la chaîne des empreintes est rompue ; vide : intacte |
| pdf_chemin | texte(1,255) | oui | — | PDF remis, dans le stockage objet ; vide une fois effacé |
| pdf_efface_le | instant | oui | — | effacement du PDF |
| pdf_empreinte | texte(64) | non | — | empreinte SHA-256 du PDF |
| auteur_id | → users | non | — | compte qui a présenté le livre |

- Contrôle : `presentations_livre_periode_dans_l_ordre` : `periode_du <= periode_au`
- Contrôle : `presentations_livre_empreinte_forme` : `pdf_empreinte ~ '^[0-9a-f]{64}$'`
- Contrôle : `presentations_livre_pdf_garde_un_an` : `(pdf_chemin IS NULL) = (pdf_efface_le IS NOT NULL) AND (pdf_efface_le IS NULL OR pdf_efface_le >= created_at + INTERVAL '1 year')`
- Index : (etablissement_id, livre_id, created_at DESC, id DESC) — présentations d'un livre
- Index : (created_at, id) où `pdf_efface_le IS NULL` — PDF à effacer un an après
- Figé : toujours : livre_id, periode_du, periode_au, rupture_rang, pdf_empreinte, auteur_id — une présentation ne change jamais
