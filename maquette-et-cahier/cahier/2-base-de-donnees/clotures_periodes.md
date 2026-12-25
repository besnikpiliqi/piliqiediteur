# clotures_periodes

- Niveau : Établissement
- Partie : etablissement/clotures-de-caisse
- Reprend : nouvelle
- Rôle : la clôture d'un mois ou d'un exercice de l'établissement, somme de ses clôtures du jour ; son détail par rubrique, par taux et par mode est dans `lignes_cloture`.
- Règles : caisse-et-clotures.md:63-74,92-96,108-110, demandes-repetees.md:18, vitesse-et-tables-de-totaux.md:17, tables-de-la-base.md:91,94
- Droits : ajout seul
- Formulaire : aucune
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| nature | liste(mois, exercice) | non | — | clôture d'un mois ou d'un exercice |
| numero | texte(1,40) | non | — | numéro de la série « CLM » ou « CLE », de l'année de la fin de la période |
| periode_debut | jour | non | — | premier jour, au calendrier de l'établissement |
| periode_fin | jour | non | — | dernier jour ; avant la fin du mois ou de l'exercice pour une fin anticipée |
| fin_anticipee | liste(cessation, cession, resiliation, exercice_raccourci) | oui | — | ce qui a fini la période avant son terme |
| premiere_cloture_id | → clotures_caisse | non | — | première clôture du jour qu'elle additionne |
| derniere_cloture_id | → clotures_caisse | non | — | dernière |
| nombre_jours | petit(1,800) | non | — | clôtures du jour qu'elle additionne |
| cloturee_le | instant | non | — | instant de la clôture |
| nombre_ventes | entier(0,2147483647) | non | 0 | ventes aux particuliers comptées, celles des seules lignes sur la marge comprises : nombre de la ligne « ventes » sans taux |
| nombre_avoirs | entier(0,2147483647) | non | 0 | avoirs de particuliers comptés : nombre de la ligne « avoirs » sans taux |
| net_ht | centimes(-99999999999999,99999999999999) | non | 0 | net des particuliers, HT : lignes « ventes » et « acomptes_biens », moins « avoirs » |
| net_tva | centimes(-99999999999999,99999999999999) | non | 0 | sa TVA, ou sa TGCA à Saint-Martin |
| net_ttc | centimes(-99999999999999,99999999999999) | non | 0 | son TTC |
| encaisse | centimes(-99999999999999,99999999999999) | non | 0 | encaissé, contre-passations déduites : lignes « encaissements » de tous les modes |
| gt_ventes | centimes(-9000000000000000,9000000000000000) | non | 0 | grand total perpétuel des ventes TTC de tout client après le dernier document compté : lignes « ventes », « marge_ventes », « factures_pro », « acomptes_biens » et « acomptes_autres », moins « avoirs », « marge_avoirs » et « avoirs_pro » |
| gt_ventes_absolu | centimes(0,9000000000000000) | non | 0 | le même, avoirs comptés en plus |

- Unique : (etablissement_id, numero)
- Sans chevauchement : (etablissement_id, nature) de periode_debut à periode_fin — une journée est d'un seul mois et d'un seul exercice
- Contrôle : `clotures_periodes_numero_forme` : `numero ~ '^CL[ME]-[A-Z0-9]{2,10}-[0-9]{4}-[0-9]{6}$' AND (left(numero, 3) = 'CLM') = (nature = 'mois') AND split_part(numero, '-', 3) = lpad(extract(year from periode_fin)::int::text, 4, '0')`
- Contrôle : `clotures_periodes_bornes` : `periode_debut <= periode_fin AND (nature = 'exercice' OR date_trunc('month', periode_debut::timestamp) = date_trunc('month', periode_fin::timestamp))`
- Contrôle : `clotures_periodes_net_juste` : `net_ttc = net_ht + net_tva`
- Index : (etablissement_id, nature, periode_fin DESC, id DESC) — onglets « Mois » et « Exercices » de la page « Clôtures »
- Déclencheur : `clotures_periodes_20_somme_des_jours` : refuse une clôture dont un nombre, le net ou l'encaissé n'est pas la somme de ses clôtures du jour, dont un grand total n'est pas celui de la dernière, ou à laquelle manque une journée
- Déclencheur : `clotures_periodes_20_somme_de_ses_lignes` : refuse, à la fin de la transaction, une clôture dont un nombre, le net, l'encaissé ou un grand total n'est pas celui que font ses lignes (`lignes_cloture`)
- Déclencheur : `clotures_periodes_20_signee` : refuse, à la fin de la transaction, une clôture sans sa ligne au registre
