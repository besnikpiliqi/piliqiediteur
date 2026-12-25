# bordereaux_detaxe

- Niveau : Établissement
- Partie : etablissement/factures
- Reprend : `database/migrations/2026_10_03_100008_create_bordereaux_detaxe_table.php`
- Rôle : bordereau de détaxe d'un ou de plusieurs tickets, avec son visa et la régularisation de TVA, ou son annulation, chacun écrit une seule fois.
- Règles : territoires-et-ventes-hors-de-france.md:99-113, demandes-repetees.md:14-33, comptes-et-equipe.md:91
- Droits : ajouter, modifier (vise_le, visa_note_le, visa_note_par_id, visa_note_par_nom, regularisation_ht, regularisation_tva, annule_le, annulation_notee_le, annule_par_id, annule_par_nom, nouveau_numero)
- Formulaire : numero, vise_le, annule_le, nouveau_numero
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| numero | texte(1,60) | non | — | numéro du bordereau |
| total_ttc | centimes(1,99999999999) | non | — | TTC total de ses tickets, figé |
| premier_ticket_le | jour | non | — | date du premier ticket |
| dernier_ticket_le | jour | non | — | date du dernier ticket, trois jours calendaires au plus |
| visa_au_plus_tard_le | calculé jour : `((premier_ticket_le - (EXTRACT(day FROM premier_ticket_le)::integer - 1)) + interval '4 months' - interval '1 day')::date` | non | — | dernier jour du troisième mois qui suit celui du premier ticket |
| auteur_id | → users | non | — | compte qui note le bordereau |
| auteur_nom | texte(1,255) | non | — | son nom à cet instant |
| vise_le | jour | oui | — | date du visa de la douane |
| visa_note_le | instant | oui | — | instant où le visa se note |
| visa_note_par_id | → users | oui | — | compte qui note le visa |
| visa_note_par_nom | texte(1,255) | oui | — | son nom à cet instant |
| regularisation_ht | centimes(0,99999999999) | oui | — | base HT régularisée au visa |
| regularisation_tva | centimes(0,99999999999) | oui | — | TVA régularisée au visa |
| annule_le | jour | oui | — | date de l'annulation du bordereau |
| annulation_notee_le | instant | oui | — | instant où l'annulation se note |
| annule_par_id | → users | oui | — | compte qui note l'annulation |
| annule_par_nom | texte(1,255) | oui | — | son nom à cet instant |
| nouveau_numero | texte(1,60) | oui | — | numéro du nouveau bordereau, s'il y en a un |

- Unique : (etablissement_id, numero)
- Contrôle : `bordereaux_detaxe_trois_jours_au_plus` : `dernier_ticket_le BETWEEN premier_ticket_le AND premier_ticket_le + 2`
- Contrôle : `bordereaux_detaxe_visa_entier` : `num_nonnulls(vise_le, visa_note_le, visa_note_par_id, visa_note_par_nom, regularisation_ht, regularisation_tva) IN (0, 6)` — un visa porte sa régularisation
- Contrôle : `bordereaux_detaxe_visa_dans_le_delai` : `vise_le IS NULL OR (vise_le >= dernier_ticket_le AND vise_le <= visa_au_plus_tard_le)` — au-delà, la vente reste à la TVA française
- Contrôle : `bordereaux_detaxe_regularisation_bornee` : `vise_le IS NULL OR regularisation_ht + regularisation_tva <= total_ttc`
- Contrôle : `bordereaux_detaxe_annulation_entiere` : `num_nonnulls(annule_le, annulation_notee_le, annule_par_id, annule_par_nom) IN (0, 4) AND (nouveau_numero IS NULL OR annule_le IS NOT NULL) AND (annule_le IS NULL OR annule_le >= dernier_ticket_le)`
- Contrôle : `bordereaux_detaxe_vise_ou_annule` : `vise_le IS NULL OR annule_le IS NULL` — un bordereau annulé ne reçoit plus de visa, un bordereau visé ne s'annule plus
- Contrôle : `bordereaux_detaxe_nouveau_numero_autre` : `nouveau_numero IS NULL OR nouveau_numero <> numero`
- Index : (etablissement_id, visa_au_plus_tard_le, id) où `vise_le IS NULL AND annule_le IS NULL` — « À faire » des bordereaux qui attendent leur visa
- Figé : toujours : numero, total_ttc, premier_ticket_le, dernier_ticket_le, auteur_id, auteur_nom — un bordereau ne se modifie pas
- Figé : quand `vise_le IS NOT NULL` : vise_le, visa_note_le, visa_note_par_id, visa_note_par_nom, regularisation_ht, regularisation_tva — un seul visa par bordereau
- Figé : quand `annule_le IS NOT NULL` : annule_le, annulation_notee_le, annule_par_id, annule_par_nom, nouveau_numero — une seule annulation par bordereau
