# contrats_depot

- Niveau : Établissement
- Partie : etablissement/livre-de-police
- Reprend : nouvelle
- Rôle : contrat d'un dépôt inscrit au livre de police : ses conditions, figées et chaînées, puis l'état courant du dépôt, que tiennent la vente, l'avoir, le règlement, la restitution, la casse, le retour à l'établissement et la prolongation.
- Règles : livre-de-police-et-occasion.md:20,27,76,79-87, achats-et-stock.md:61, tableau-de-bord.md:20, vitesse-et-tables-de-totaux.md:33,95
- Droits : ajouter, modifier (date_fin, objets_en_depot, somme_due, somme_reglee, derniere_vente_le)
- Formulaire : fin_convenue, a_la_fin, baisse_pourcentage
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| livre_id | → livres_police | non | — | livre de la ligne |
| rachat_id | → rachats | non | — | inscription de nature « Dépôt » |
| fin_convenue | jour | non | — | date de fin écrite au contrat |
| a_la_fin | liste(rendre, baisser_le_prix, revient_a_l_etablissement) | non | rendre | ce que le contrat prévoit à la date de fin |
| baisse_pourcentage | taux(1,9999) | oui | — | baisse de « Baisser le prix de [x] % » |
| rang | entier(1,2147483647) | non | — | rang dans la chaîne du livre |
| empreinte | texte(64) | non | — | empreinte SHA-256 des conditions du contrat et de l'empreinte précédente du livre, sans l'état courant |
| date_fin | jour | non | — | date de fin courante : celle du contrat, puis celle de la dernière prolongation |
| objets_en_depot | petit(0,20) | non | — | objets encore en dépôt, ni vendus, ni rendus, ni revenus à l'établissement, ni sortis par une fiche de casse |
| somme_due | centimes(0,99999999999) | non | 0 | somme due au déposant pour les objets vendus, avoirs déduits |
| somme_reglee | centimes(0,99999999999) | non | 0 | somme réglée au déposant, contre-passations déduites |
| derniere_vente_le | instant | oui | — | dernière vente d'un de ses objets |

- Unique : (etablissement_id, rachat_id)
- Unique : (etablissement_id, livre_id, rang)
- Clé : (etablissement_id, livre_id, rachat_id) → rachats (etablissement_id, livre_id, id)
- Contrôle : `contrats_depot_baisse_dite` : `(a_la_fin = 'baisser_le_prix') = (baisse_pourcentage IS NOT NULL)`
- Contrôle : `contrats_depot_fin_prolongee` : `date_fin >= fin_convenue`
- Contrôle : `contrats_depot_jamais_plus_que_du` : `somme_reglee <= somme_due`
- Contrôle : `contrats_depot_vente_datee` : `somme_due = 0 OR derniere_vente_le IS NOT NULL`
- Contrôle : `contrats_depot_empreinte_forme` : `empreinte ~ '^[0-9a-f]{64}$'`
- Index : (etablissement_id, created_at DESC, id DESC) — registre des dépôts d'un établissement
- Index : (etablissement_id, date_fin, id) où `objets_en_depot > 0` — dépôts en cours, et « Arrivés à échéance », filtre et « À faire »
- Index : (etablissement_id, derniere_vente_le, id) où `somme_due > somme_reglee` — « Vendus, à régler », filtre et « À faire »
- Index : (societe_id, created_at DESC, id DESC) — registre des dépôts de l'espace de la société
- Figé : toujours : livre_id, rachat_id, fin_convenue, a_la_fin, baisse_pourcentage, rang, empreinte — les conditions signées ne changent jamais
- Déclencheur : `contrats_depot_20_depot_du_livre` : refuse un contrat hors d'une inscription de nature « Dépôt », et un rang ou une empreinte qui ne suit pas la tête de la chaîne du livre, sous son verrou
- Déclencheur : `contrats_depot_20_prolonge_par_une_mention` : refuse une date de fin que ne porte pas la dernière mention de prolongation du dépôt
- Déclencheur : `contrats_depot_20_jamais_supprime` : refuse la suppression d'un contrat
- Déclencheur : `contrats_depot_90_sommes_des_pieces` : différé à la fin de la transaction, refuse une somme due qui n'est pas celle de ses factures d'achat nettes de leurs avoirs, et une somme réglée qui n'est pas celle de ses règlements
