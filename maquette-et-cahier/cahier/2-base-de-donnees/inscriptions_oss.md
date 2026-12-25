# inscriptions_oss

- Niveau : Société
- Partie : societe/guichet-unique-oss
- Reprend : nouvelle
- Rôle : les inscriptions de la société au guichet unique (OSS) qu'elle a notées, avec leur date d'effet et leur fin.
- Règles : guichet-unique-oss.md:19-31,86, demandes-repetees.md:19, tables-de-la-base-suite.md:27
- Droits : ajouter, modifier (dernier_jour, fin_nature, fin_declaree_le, interdite_jusqu_au, fin_notee_le, fin_notee_par_id, fin_notee_par_nom, annulee_le, annulee_par_id, annulee_par_nom, motif_annulation)
- Formulaire : demande_le, effet_le, dernier_jour, fin_nature, fin_declaree_le, motif_annulation
- Conservation : dix ans, sans effacement
- Lecture : comptable

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| demande_le | jour | non | — | date de la demande sur impots.gouv.fr |
| effet_le | jour | non | — | date d'effet |
| notee_par_id | → users | non | — | propriétaire qui l'a notée |
| notee_par_nom | texte(1,255) | non | — | son nom à cet instant |
| dernier_jour | jour | oui | — | dernier jour inscrit, veille de la date d'effet de la fin ; vide tant que l'inscription dure |
| fin_nature | liste(sortie_demandee, exclusion) | oui | — | « Sortie demandée » ou « Exclusion par l'administration » |
| fin_declaree_le | jour | oui | — | date où la sortie a été déclarée sur impots.gouv.fr |
| interdite_jusqu_au | jour | oui | — | exclusion pour manquements répétés : date jusqu'à laquelle la société ne peut se réinscrire |
| fin_notee_le | instant | oui | — | note de la fin |
| fin_notee_par_id | → users | oui | — | propriétaire qui l'a notée |
| fin_notee_par_nom | texte(1,255) | oui | — | son nom à cet instant |
| annulee_le | instant | oui | — | note faite par erreur, annulée |
| annulee_par_id | → users | oui | — | propriétaire qui l'a annulée |
| annulee_par_nom | texte(1,255) | oui | — | son nom à cet instant |
| motif_annulation | texte(1,500) | oui | — | motif de l'annulation |

- Contrôle : `inscriptions_oss_date_d_effet` : `effet_le <= (date_trunc('quarter', demande_le::timestamp) + INTERVAL '3 months')::date AND (effet_le = (date_trunc('quarter', demande_le::timestamp) + INTERVAL '3 months')::date OR demande_le <= (date_trunc('month', effet_le::timestamp) + INTERVAL '1 month 9 days')::date)` — premier jour du trimestre qui suit la demande, ou jour de la première vente du guichet, la demande faite au plus tard le 10 du mois qui suit
- Contrôle : `inscriptions_oss_fin_d_un_trimestre` : `dernier_jour IS NULL OR (dernier_jour >= effet_le AND EXTRACT(day FROM dernier_jour + 1) = 1 AND EXTRACT(month FROM dernier_jour + 1) IN (1, 4, 7, 10))` — la fin prend effet le premier jour d'un trimestre civil
- Contrôle : `inscriptions_oss_fin_entiere` : `num_nonnulls(dernier_jour, fin_nature, fin_notee_le, fin_notee_par_id, fin_notee_par_nom) IN (0, 5)`
- Contrôle : `inscriptions_oss_sortie_declaree_a_temps` : `(fin_declaree_le IS NOT NULL) = (fin_nature IS NOT NULL AND fin_nature = 'sortie_demandee') AND (fin_declaree_le IS NULL OR fin_declaree_le <= dernier_jour - 15)` — une sortie se déclare au moins 15 jours avant la fin d'un trimestre
- Contrôle : `inscriptions_oss_interdiction_de_deux_ans` : `interdite_jusqu_au IS NULL OR (fin_nature IS NOT NULL AND fin_nature = 'exclusion' AND interdite_jusqu_au = (dernier_jour + 1 + INTERVAL '2 years')::date)` — deux ans après l'effet de l'exclusion
- Contrôle : `inscriptions_oss_annulation_entiere` : `num_nonnulls(annulee_le, annulee_par_id, annulee_par_nom, motif_annulation) IN (0, 4)`
- Sans chevauchement : (societe_id) de effet_le à dernier_jour où `annulee_le IS NULL` — une seule inscription à la fois
- Index : (societe_id, effet_le DESC, id DESC) — inscription en vigueur à une date, et historique
- Figé : toujours : demande_le, effet_le, notee_par_id, notee_par_nom
- Figé : quand `fin_notee_le IS NOT NULL` : dernier_jour, fin_nature, fin_declaree_le, interdite_jusqu_au, fin_notee_le, fin_notee_par_id, fin_notee_par_nom — une fin notée ne change plus
- Figé : quand `annulee_le IS NOT NULL` : toute la ligne
- Déclencheur : `inscriptions_oss_20_inscription_permise` : refuse une inscription avant la fin d'une interdiction, un autre compte que le propriétaire, et une société sans TVA, sans établissement en métropole ou en Corse, suspendue, résiliée, révoquée ou close
- Déclencheur : `inscriptions_oss_20_annulation_permise` : refuse d'annuler une inscription dont une ligne a été taxée au guichet depuis sa date d'effet, et une inscription dont la fin est notée
