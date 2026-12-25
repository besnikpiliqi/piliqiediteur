# totaux_micro_jour

- Niveau : Établissement
- Partie : societe/tenue-de-l-exercice
- Reprend : nouvelle
- Rôle : cumuls d'un jour des ventes et des recettes d'une entreprise individuelle, au régime micro comme au réel, que l'année civile additionne et compare aux plafonds du régime micro.
- Règles : regime-micro-et-reel.md:14-20,33, tva-exigible-et-regimes.md:45, tva-sur-la-marge.md:30, vitesse-et-tables-de-totaux.md:16-19, developpement.md:55
- Droits : ajouter, modifier (ventes_ht, services_ht, meubles_ht, recettes_ht)
- Formulaire : aucune
- Conservation : dix ans, sans effacement
- Sans uuid

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| jour | jour | non | — | jour du document pour les ventes, de l'encaissement ou du remboursement pour les recettes, au calendrier de l'établissement |
| ventes_ht | centimes(-99999999999,99999999999) | non | 0 | micro-BIC : HT de toutes les ventes émises, avoirs déduits ; une ligne sur la marge y compte pour son chiffre d'affaires ; ni acompte, ni débours, ni taxe de séjour, ni dépôt de garantie, ni cession d'un bien d'investissement |
| services_ht | centimes(-99999999999,99999999999) | non | 0 | part des services, hors la restauration sur place et la nuitée d'un hôtel de tourisme |
| meubles_ht | centimes(-99999999999,99999999999) | non | 0 | part des nuitées d'un meublé de tourisme « non classé » ou « en attente de classement » |
| recettes_ht | centimes(-99999999999,99999999999) | non | 0 | micro-BNC : base HT encaissée, prise dans `repartitions_encaissements`, contre-passations et remboursements notés déduits, sans débours ni taxe de séjour |

- Unique : (etablissement_id, jour)
- Index : (societe_id, jour) — cumuls d'une année civile, tous les établissements réunis, et alertes du régime micro dans l'« À faire »
- Figé : toujours : jour — une ligne garde sa clé
