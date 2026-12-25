# credits_de_tva

- Niveau : Société
- Partie : societe/credit-de-tva-et-prorata
- Reprend : `database/migrations/2026_10_15_100005_create_credits_de_tva_table.php`
- Rôle : le crédit de TVA de départ, lu sur une déclaration que la société a déposée, d'où part la chaîne du report.
- Règles : prorata-et-credit-de-tva.md:36-48, tva-exigible-et-regimes.md:95, demandes-repetees.md:19, tables-de-la-base-suite.md:27
- Droits : ajouter, modifier (declaration, solde, saisi_le, saisi_comme, saisi_par_nom, verifie_le, verifie_par_nom, motif, lien_id, cabinet_id, saisi_par_id, saisi_par_cabinet_id)
- Formulaire : declaration, periode_du, periode_au, solde, motif
- Conservation : dix ans, sans effacement
- Lecture : comptable
- Auteurs : saisi_par

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| declaration | liste(ca3, ca12, ca12e, ca12a) | non | — | déclaration déposée où il se lit |
| periode_du | jour | non | — | premier jour de sa période |
| periode_au | jour | non | — | dernier jour de sa période ; la chaîne part du lendemain |
| solde | centimes(-999999999999,0) | non | — | négatif pour un crédit, zéro sans crédit |
| saisi_le | instant | non | — | dernière saisie |
| saisi_comme | liste(proprietaire, cabinet, expert_comptable) | non | — | qualité de qui l'a saisi en dernier |
| saisi_par_nom | texte(1,500) | non | — | son nom à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société » |
| verifie_le | instant | oui | — | confirmé, corrigé ou saisi par le comptable ; vide quand le propriétaire le change |
| verifie_par_nom | texte(1,500) | oui | — | nom du comptable, écrit de même |
| motif | texte(1,500) | oui | — | motif de la correction du comptable |

- Unique : (societe_id, periode_du, periode_au)
- Contrôle : `credits_de_tva_periode_dans_l_ordre` : `periode_du < periode_au AND EXTRACT(day FROM periode_au + 1) = 1` — une période finit le dernier jour d'un mois
- Contrôle : `credits_de_tva_auteur_du_cabinet` : `(saisi_comme = 'cabinet') = (saisi_par_cabinet_id IS NOT NULL)`
- Contrôle : `credits_de_tva_verification_entiere` : `(verifie_le IS NULL) = (verifie_par_nom IS NULL) AND (saisi_comme = 'proprietaire' OR verifie_le IS NOT NULL) AND (motif IS NULL OR verifie_le IS NOT NULL)` — ce que saisit le comptable naît vérifié
- Index : (societe_id, periode_au DESC) — déclaration la plus récente, point de départ de la chaîne
- Figé : toujours : periode_du, periode_au — un crédit garde sa période
- Déclencheur : `credits_de_tva_20_societe_au_regime` : refuse un crédit d'une société sans TVA, membre d'un assujetti unique, suspendue, résiliée, révoquée ou close, et une déclaration d'une autre cadence que celle du régime de sa période
- Déclencheur : `credits_de_tva_20_periode_permise` : refuse une période pas encore terminée, et une période d'avant celle de l'arrivée de la société, hors sa dernière CA12E
- Déclencheur : `credits_de_tva_20_correction_motivee` : refuse que le comptable change sans motif un solde déjà saisi, et que le propriétaire écrive la vérification
