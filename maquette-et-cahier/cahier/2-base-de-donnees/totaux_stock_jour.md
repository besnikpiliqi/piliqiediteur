# totaux_stock_jour

- Niveau : Établissement
- Partie : etablissement/produits
- Reprend : nouvelle
- Rôle : valeur du stock de l'établissement à la fin de chaque jour qui a un mouvement, et ses objets d'occasion, tenus dans la transaction de chaque mouvement et recomptés chaque nuit.
- Règles : vitesse-et-tables-de-totaux.md:16,30,31,59, achats-et-stock.md:90
- Droits : ajouter, modifier (valeur_ht, objets_occasion, valeur_occasion)
- Formulaire : aucune
- Conservation : jamais supprimée
- Sans uuid

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| jour | jour | non | — | jour du mouvement, dans le calendrier de l'établissement |
| valeur_ht | centimes(0,99999999999999) | non | — | valeur HT du stock à la fin du jour, au coût que chaque mouvement a gardé, objets en dépôt exclus ; un retour daté d'un jour passé change aussi les jours suivants |
| objets_occasion | entier(0,999999999) | non | 0 | objets d'occasion en stock, objets en dépôt exclus |
| valeur_occasion | centimes(0,99999999999999) | non | 0 | leur valeur au prix d'achat |

- Unique : (etablissement_id, jour)
- Contrôle : `totaux_stock_jour_occasion_comprise` : `valeur_occasion <= valeur_ht AND (objets_occasion > 0 OR valeur_occasion = 0)`
- Figé : toujours : jour — les valeurs seules changent
