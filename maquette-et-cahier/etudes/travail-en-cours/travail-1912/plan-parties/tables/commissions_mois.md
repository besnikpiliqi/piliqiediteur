### commissions_mois

- Niveau : Société
- Partie : editeur/abonnements
- Reprend : nouvelle
- Rôle : nombre et somme des commissions d'une société en un mois, écrits dans la transaction de chaque commission et recomptés chaque nuit.
- Règles : COP21, COP23, COP29, COP31, COP32, VIT18, VIT19, VIT88, VIT89, VIT96, ADM69, CSE48
- Droits : ajouter, modifier (nombre, somme_retenue)
- Formulaire : aucune
- Conservation : dix ans après la fin de l'exercice de l'éditeur de ce mois, sans effacement d'ici là
- Sans uuid

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| mois | jour | non | — | premier jour du mois, au calendrier de Paris |
| nombre | entier(0,999999999) | non | 0 | commissions du mois |
| somme_retenue | centimes(0,99999999999) | non | 0 | somme TTC retenue par Stripe |

- Unique : (societe_id, mois)
- Contrôle : `commissions_mois_premier_jour` : `extract(day FROM mois) = 1` — un mois se garde par son premier jour
- Index : (mois, societe_id) — sociétés de la facture des commissions du mois, onglet « Commissions » et statistiques de l'éditeur
- Figé : toujours : mois — une ligne garde sa clé
