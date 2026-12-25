# totaux_ajustements_stock_jour

- Niveau : Établissement
- Partie : etablissement/produits
- Reprend : nouvelle
- Rôle : quantités, valeur HT et TVA à reverser des fiches de stock validées d'un jour, par nature et par motif, tenues dans la transaction de chaque validation et recomptées chaque nuit.
- Règles : vitesse-et-tables-de-totaux.md:16,32, achats-et-stock.md:79
- Droits : ajouter, modifier (quantite_sortie, quantite_entree, valeur_sortie_ht, valeur_entree_ht, tva_a_reverser)
- Formulaire : aucune
- Conservation : jamais supprimée
- Sans uuid

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| jour | jour | non | — | date des fiches, dans le calendrier de l'établissement |
| nature | liste(comptage, casse) | non | — | nature des fiches |
| motif | liste(ecart, destruction, perte, vol, don) | non | — | écart d'un comptage, ou motif d'une casse |
| demarque_inconnue | booléen | non | false | manquants d'un comptage notés « Démarque inconnue » |
| quantite_sortie | grand(0,99999999999999) | non | 0 | unités sorties |
| quantite_entree | grand(0,99999999999999) | non | 0 | unités entrées |
| valeur_sortie_ht | centimes(0,99999999999999) | non | 0 | valeur HT des sorties, en positif |
| valeur_entree_ht | centimes(0,99999999999999) | non | 0 | valeur HT des entrées |
| tva_a_reverser | centimes(0,99999999999999) | non | 0 | TVA à reverser des fiches |

- Unique : (etablissement_id, jour, nature, motif, demarque_inconnue)
- Contrôle : `totaux_ajustements_stock_jour_motif_de_sa_nature` : `(nature = 'comptage') = (motif = 'ecart') AND (nature = 'comptage' OR NOT demarque_inconnue)`
- Figé : toujours : jour, nature, motif, demarque_inconnue — les montants seuls s'ajoutent
