# totaux_ventes_union_mois

- Niveau : Établissement
- Partie : societe/tva
- Reprend : nouvelle
- Rôle : totaux d'un mois des ventes dans l'Union, par liste et par numéro de TVA du client, tenus à chaque émission, pour la page « Ventes dans l'Union » de la société.
- Règles : territoires-et-ventes-hors-de-france.md:115-118, isolation-espace-de-la-societe.md:38, vitesse-et-tables-de-totaux.md:18-19,24
- Droits : ajouter, modifier (ht, regularisations)
- Formulaire : aucune
- Conservation : dix ans, sans effacement
- Sans uuid

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| mois | jour | non | — | premier jour du mois où la taxe devient exigible dans l'État du client |
| liste | liste(livraison, service) | non | — | « Livraisons intracommunautaires » ou « Services autoliquidés par le client » |
| numero_tva | texte(1,20) | non | — | numéro de TVA du client, tel qu'il est écrit sur les documents |
| ht | centimes(-99999999999,99999999999) | non | 0 | montant HT du mois, avoirs non déduits |
| regularisations | centimes(-99999999999,0) | non | 0 | régularisations des avoirs émis dans le mois, en négatif |

- Unique : (etablissement_id, mois, liste, numero_tva)
- Contrôle : `totaux_ventes_union_mois_premier_jour` : `EXTRACT(day FROM mois) = 1` — un mois se désigne par son premier jour
- Contrôle : `totaux_ventes_union_mois_irlande_du_nord` : `liste = 'livraison' OR numero_tva !~* '^XI'` — un client au numéro XI n'entre que dans les livraisons
- Index : (societe_id, mois, liste, numero_tva) — page « Ventes dans l'Union », tous les établissements réunis, et « À faire » du mois à déclarer
- Figé : toujours : mois, liste, numero_tva — une ligne garde sa clé
