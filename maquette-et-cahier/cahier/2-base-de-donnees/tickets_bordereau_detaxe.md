# tickets_bordereau_detaxe

- Niveau : Établissement
- Partie : etablissement/factures
- Reprend : nouvelle
- Rôle : ticket que désigne un bordereau de détaxe, dans un seul bordereau non annulé.
- Règles : territoires-et-ventes-hors-de-france.md:103, territoires-et-ventes-hors-de-france.md:109-111
- Droits : ajouter, modifier (annule_le)
- Formulaire : aucune
- Conservation : dix ans, sans effacement
- Sans uuid

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| bordereau_id | → bordereaux_detaxe | non | — | bordereau |
| facture_id | → factures | non | — | ticket ou facture que désigne le bordereau |
| annule_le | jour | oui | — | date d'annulation du bordereau, copiée dans sa transaction, qui rend le ticket à un autre bordereau |

- Unique : (etablissement_id, bordereau_id, facture_id)
- Unique : `tickets_bordereau_detaxe_un_seul_bordereau` : (etablissement_id, facture_id) où `annule_le IS NULL`
- Figé : toujours : bordereau_id, facture_id — un bordereau garde ses tickets
- Figé : quand `annule_le IS NOT NULL` : annule_le — une annulation est définitive
- Déclencheur : `tickets_bordereau_detaxe_20_ticket_paye` : refuse un ticket qui n'est pas émis, qui n'est pas entièrement payé, dont la date sort des dates du bordereau, ou qui porte une ligne sur la marge
- Déclencheur : `tickets_bordereau_detaxe_20_avec_son_bordereau` : refuse un ticket ajouté après la transaction où le bordereau est né, et une date d'annulation qui n'est pas celle du bordereau
