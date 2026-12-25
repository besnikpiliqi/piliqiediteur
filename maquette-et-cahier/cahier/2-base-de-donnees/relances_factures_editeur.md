# relances_factures_editeur

- Niveau : Société
- Partie : editeur/abonnements
- Reprend : nouvelle
- Rôle : chaque avis envoyé pour une facture de PILIQI en retard, de la première relance à la résolution du contrat, une seule fois chacun.
- Règles : abonnements.md:55, abonnements.md:68, abonnements.md:71, abonnements.md:72, abonnements.md:85, abonnements.md:94, vitesse-et-tables-de-totaux.md:93, conservation-et-effacements.md:48
- Droits : ajouter, modifier (envoyee_le)
- Lecture : hors établissement
- Formulaire : aucune
- Conservation : avec sa facture

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| facture_editeur_id | → factures_editeur | non | — | facture en retard |
| nature | liste(relance, rappel, mise_en_demeure, suspension, mise_en_demeure_resolution, resolution) | non | — | relance du lendemain, rappel à sept jours, mise en demeure au quinzième, avis de suspension au trentième, puis, après trois mois de suspension, mise en demeure de résolution et résolution |
| reste_du | centimes(1,99999999999) | non | — | reste dû que dit l'e-mail |
| envoyee_le | instant | oui | — | départ de l'e-mail, d'où courent les huit jours d'une mise en demeure ; vide tant qu'il n'est pas parti |

- Unique : (societe_id, facture_editeur_id, nature)
- Index : (created_at) où `envoyee_le IS NULL` — tâche quotidienne qui renvoie un avis non parti
- Figé : toujours : facture_editeur_id, nature, reste_du
- Figé : quand `envoyee_le IS NOT NULL` : envoyee_le — un avis part une fois
- Déclencheur : `relances_factures_editeur_20_dans_l_ordre` : refuse l'avis d'un avoir, d'une facture de commissions ou d'une facture sans reste dû, un avis avant son jour ou sans le précédent, une suspension moins de huit jours après la mise en demeure, et une résolution moins de trois mois après le début de la suspension ou moins de huit jours après sa mise en demeure
