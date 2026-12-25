# etats_preuve_facture

- Niveau : Établissement
- Partie : etablissement/factures
- Reprend : nouvelle
- Rôle : état des preuves d'une facture exonérée, à part de la facture, qui ne change plus.
- Règles : territoires-et-ventes-hors-de-france.md:85-98
- Droits : ajouter, modifier (etat, rappel_rouge_le, avoir_regularisation_id)
- Formulaire : aucune
- Conservation : dix ans, sans effacement
- Sans uuid

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| facture_id | → factures | non | — | facture exonérée |
| etat | liste(a_fournir, incomplete, prouvee, regularisee) | non | a_fournir | état des preuves, changé dans la transaction de chaque preuve et de chaque annulation |
| rappel_rouge_le | jour | non | — | jour où le rappel passe d'orange à rouge : le trente et unième après la facture, ou le 11 du mois qui suit la livraison quand la déclaration de l'acquéreur est attendue |
| regulariser_le | jour | oui | — | cent cinquantième jour après la vente, où une vente sans preuve de sortie se régularise ; vide pour une livraison intracommunautaire |
| avoir_regularisation_id | → avoirs | oui | — | avoir qui régularise la vente |

- Unique : (etablissement_id, facture_id)
- Contrôle : `etats_preuve_facture_regularisee` : `(etat = 'regularisee') = (avoir_regularisation_id IS NOT NULL)` — une vente régularisée a son avoir
- Index : (etablissement_id, etat, rappel_rouge_le, id) où `etat IN ('a_fournir', 'incomplete')` — « À faire » des preuves à noter
- Index : (etablissement_id, regulariser_le) où `etat IN ('a_fournir', 'incomplete') AND regulariser_le IS NOT NULL` — « À faire » des ventes à régulariser
- Figé : toujours : facture_id, regulariser_le — une facture garde son état et son délai
- Figé : quand `etat = 'regularisee'` : toute la ligne — une régularisation est définitive
- Déclencheur : `etats_preuve_facture_20_facture_exoneree` : refuse un état pour une facture qui n'est pas émise ou dont la nature n'attend aucune preuve
