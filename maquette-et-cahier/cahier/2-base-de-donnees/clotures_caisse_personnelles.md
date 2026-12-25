# clotures_caisse_personnelles

- Niveau : Établissement
- Partie : etablissement/les-caisses
- Reprend : `database/migrations/2026_10_09_100001_create_clotures_caisse_personnelles_table.php`
- Rôle : caisse d'un compte qui vend, de son ouverture à sa fermeture ; ses montants se calculent une seule fois, à la fermeture, depuis ses pièces, et font son relevé.
- Règles : caisse-et-clotures.md:26,28,38-44,84,85, isolation-et-lectures.md:64,67, tableau-de-bord.md:15,27, paiements-et-avoirs.md:24,63,83, livre-de-police-et-occasion.md:54,86
- Droits : ajouter, modifier (fermee_le, mode_fermeture, fermee_par_id, fermee_par_nom, nombre_ventes, total_ttc, credit_avoir, reste_du, encaisse_especes, encaisse_carte_bancaire, encaisse_cheque, encaisse_virement, encaisse_titres_restaurant, encaisse_cheques_vacances, encaisse_reprise, encaisse_depot_garantie, rachats_especes, deposants_especes, depots_recus, depots_recus_especes, depots_rendus, depots_rendus_especes, indemnites, remboursements, remboursements_especes, detaxe, detaxe_especes, especes_comptees, note)
- Formulaire : especes_comptees, note
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| vendeur_id | → users | non | — | compte qui tient la caisse |
| vendeur_nom | texte(1,255) | non | — | son nom à cet instant |
| ouverte_le | instant | non | — | ouverture |
| fermee_le | instant | oui | — | fermeture ; vide tant que la caisse est ouverte |
| mode_fermeture | liste(vendeur, responsable, automatique) | oui | — | qui l'a fermée ; « automatique » imprime « fermée automatiquement » |
| fermee_par_id | → users | oui | — | compte qui l'a fermée ; vide pour une fermeture automatique |
| fermee_par_nom | texte(1,255) | oui | — | son nom à cet instant |
| nombre_ventes | entier(0,2147483647) | non | 0 | tickets et factures de la caisse |
| total_ttc | centimes(0,99999999999999) | non | 0 | TTC vendu |
| credit_avoir | centimes(-99999999999999,99999999999999) | non | 0 | crédit d'avoir utilisé |
| reste_du | centimes(0,99999999999999) | non | 0 | ce qui restait dû de ses ventes à la fermeture |
| encaisse_especes | centimes(-99999999999999,99999999999999) | non | 0 | encaissé en espèces, contre-passations déduites, comme pour chaque mode |
| encaisse_carte_bancaire | centimes(-99999999999999,99999999999999) | non | 0 | encaissé par carte |
| encaisse_cheque | centimes(-99999999999999,99999999999999) | non | 0 | encaissé par chèque |
| encaisse_virement | centimes(-99999999999999,99999999999999) | non | 0 | encaissé par virement |
| encaisse_titres_restaurant | centimes(-99999999999999,99999999999999) | non | 0 | encaissé en titres-restaurant |
| encaisse_cheques_vacances | centimes(-99999999999999,99999999999999) | non | 0 | encaissé en chèques-vacances |
| encaisse_reprise | centimes(-99999999999999,99999999999999) | non | 0 | réglé par la reprise d'un objet, sans espèces |
| encaisse_depot_garantie | centimes(-99999999999999,99999999999999) | non | 0 | factures réglées par un dépôt gardé, sans espèces |
| rachats_especes | centimes(-99999999999999,99999999999999) | non | 0 | espèces sorties pour payer des rachats, contre-passations déduites |
| deposants_especes | centimes(-99999999999999,99999999999999) | non | 0 | espèces sorties pour régler des déposants |
| depots_recus | centimes(-99999999999999,99999999999999) | non | 0 | dépôts de garantie reçus, tous modes |
| depots_recus_especes | centimes(-99999999999999,99999999999999) | non | 0 | dont en espèces |
| depots_rendus | centimes(-99999999999999,99999999999999) | non | 0 | dépôts de garantie rendus, tous modes |
| depots_rendus_especes | centimes(-99999999999999,99999999999999) | non | 0 | dont en espèces |
| indemnites | centimes(-99999999999999,99999999999999) | non | 0 | parts de dépôts gardées pour un dommage |
| remboursements | centimes(-99999999999999,99999999999999) | non | 0 | remboursements notés, tous modes |
| remboursements_especes | centimes(-99999999999999,99999999999999) | non | 0 | dont en espèces |
| detaxe | centimes(-99999999999999,99999999999999) | non | 0 | TVA rendue à des voyageurs, tous modes |
| detaxe_especes | centimes(-99999999999999,99999999999999) | non | 0 | dont en espèces |
| fond_de_caisse | centimes(0,99999999999) | non | 0 | fond de caisse en vigueur à l'ouverture |
| especes_attendues | calculé centimes : `fond_de_caisse + encaisse_especes + depots_recus_especes - rachats_especes - deposants_especes - depots_rendus_especes - remboursements_especes - detaxe_especes` | non | — | espèces attendues au comptage |
| especes_comptees | centimes(0,99999999999999) | oui | — | espèces comptées ; vide sans comptage, qui est facultatif |
| ecart | calculé centimes : `especes_comptees - (fond_de_caisse + encaisse_especes + depots_recus_especes - rachats_especes - deposants_especes - depots_rendus_especes - remboursements_especes - detaxe_especes)` | oui | — | espèces comptées moins espèces attendues ; vide sans comptage |
| note | texte(1,1000) | oui | — | note du comptage |

- Unique : `clotures_caisse_personnelles_une_ouverte` : (societe_id, vendeur_id) où `fermee_le IS NULL`
- Contrôle : `clotures_caisse_personnelles_fermeture_entiere` : `(fermee_le IS NULL) = (mode_fermeture IS NULL) AND (fermee_le IS NULL OR fermee_le >= ouverte_le)`
- Contrôle : `clotures_caisse_personnelles_fermee_par` : `(fermee_par_id IS NULL) = (fermee_par_nom IS NULL) AND (fermee_par_id IS NOT NULL) = coalesce(mode_fermeture IN ('vendeur', 'responsable'), false) AND coalesce(mode_fermeture = 'vendeur', false) = coalesce(fermee_par_id = vendeur_id, false)`
- Contrôle : `clotures_caisse_personnelles_comptage` : `(especes_comptees IS NULL OR (fermee_le IS NOT NULL AND mode_fermeture <> 'automatique')) AND (note IS NULL OR especes_comptees IS NOT NULL)` — une fermeture automatique ne compte rien
- Index : (etablissement_id, ouverte_le DESC, id DESC) — page « Les caisses »
- Index : (etablissement_id, vendeur_id, ouverte_le DESC, id DESC) — « Ma caisse » et « Les caisses », filtre par vendeur
- Index : (etablissement_id, ecart, id) — page « Les caisses », tri par écart
- Index : (etablissement_id, ouverte_le) où `fermee_le IS NULL` — caisses encore ouvertes, page « Les caisses », clôture du jour et minuit de l'établissement
- Figé : toujours : vendeur_id, vendeur_nom, ouverte_le, fond_de_caisse
- Figé : quand `fermee_le IS NOT NULL` : fermee_le, mode_fermeture, fermee_par_id, fermee_par_nom, nombre_ventes, total_ttc, credit_avoir, reste_du, encaisse_especes, encaisse_carte_bancaire, encaisse_cheque, encaisse_virement, encaisse_titres_restaurant, encaisse_cheques_vacances, encaisse_reprise, encaisse_depot_garantie, rachats_especes, deposants_especes, depots_recus, depots_recus_especes, depots_rendus, depots_rendus_especes, indemnites, remboursements, remboursements_especes, detaxe, detaxe_especes — un relevé ne change plus
- Figé : quand `especes_comptees IS NOT NULL` : especes_comptees, note — une caisse ne se compte qu'une fois
- Déclencheur : `clotures_caisse_personnelles_20_jamais_dans_un_cabinet` : refuse une caisse personnelle dans un établissement d'un cabinet d'expertise comptable
