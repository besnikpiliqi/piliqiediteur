# lettrages

- Niveau : Société
- Partie : societe/lettrage
- Reprend : nouvelle
- Rôle : un lettrage de lignes d'un même compte et d'un même compte auxiliaire, ou le délettrage qui l'annule.
- Règles : comptabilite-cloture-banque-et-tresorerie.md:43-45, demandes-repetees.md:20, conservation-et-effacements.md:18, tables-de-la-base-suite.md:27
- Droits : ajout seul
- Formulaire : aucune
- Conservation : dix ans depuis la clôture de l'exercice, sans effacement
- Lecture : comptable
- Auteurs : auteur facultatif

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| nature | liste(total, partiel, annulation) | non | — | total : chaque ligne est soldée ; partiel : une ligne garde un restant ; annulation : délettrage |
| compte_id | → comptes | non | — | compte |
| tiers_id | → tiers | oui | — | compte auxiliaire |
| code | texte(1,6) | oui | — | `EcritureLet`, en majuscules pour un lettrage total, en minuscules pour un partiel, jamais repris dans le même compte auxiliaire ; vide pour une annulation |
| annule_lettrage_id | → lettrages | oui | — | lettrage que l'annulation défait |
| auteur_nom | texte(1,500) | non | — | nom de qui lettre ou délettre, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société » ; « PILIQI » pour un lettrage qui se fait de lui-même |

- Unique : `lettrages_un_code` : (societe_id, compte_id, tiers_id, code) nuls égaux où `code IS NOT NULL`
- Unique : (societe_id, annule_lettrage_id)
- Contrôle : `lettrages_code_de_sa_nature` : `CASE nature WHEN 'total' THEN code IS NOT NULL AND code ~ '^[A-Z]+$' WHEN 'partiel' THEN code IS NOT NULL AND code ~ '^[a-z]+$' ELSE code IS NULL END`
- Contrôle : `lettrages_annulation_liee` : `(nature = 'annulation') = (annule_lettrage_id IS NOT NULL)`
- Index : (societe_id, compte_id, tiers_id, id DESC) — lignes lettrées d'un compte, page « Lettrage »
- Déclencheur : `lettrages_20_annulation_conforme` : refuse d'annuler une annulation, et une annulation d'un autre compte que son lettrage
- Déclencheur : `lettrages_90_equilibre` : à la fin de la transaction, refuse un lettrage de moins de deux lignes, dont la somme n'est pas nulle, total quand une de ses lignes garde un restant, ou partiel quand aucune n'en garde
