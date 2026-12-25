# clotures_caisse

- Niveau : Établissement
- Partie : etablissement/clotures-de-caisse
- Reprend : `database/migrations/2026_10_03_000002_create_clotures_caisse_table.php`
- Rôle : la clôture d'une journée, le ticket Z, avec ses totaux calculés une seule fois ; leur détail par rubrique, par taux et par mode est dans `lignes_cloture`.
- Règles : caisse-et-clotures.md:46-62,65,68-79,82,108,110,119, conservation-et-effacements.md:50, administration-de-l-editeur.md:64, demandes-repetees.md:18, vitesse-et-tables-de-totaux.md:17,52, tables-de-la-base.md:91,94
- Droits : ajout seul
- Formulaire : aucune
- Conservation : dix ans, sans effacement, hors un ticket Z que la clôture de sa journée n'a pas produit, retiré avec ses lignes par la fonction de la base que deux opérateurs font agir

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| numero | texte(1,40) | non | — | numéro de la série « Z », de l'année de la journée |
| journee | jour | non | — | journée clôturée, au calendrier de l'établissement |
| cloturee_le | instant | non | — | instant de la clôture |
| cloturee_par_id | → users | oui | — | compte qui a clôturé la journée ; vide pour la clôture automatique |
| cloturee_par_nom | texte(1,255) | oui | — | son nom à cet instant |
| nombre_ventes | entier(0,2147483647) | non | 0 | ventes aux particuliers comptées, celles des seules lignes sur la marge comprises : nombre de la ligne « ventes » sans taux |
| nombre_avoirs | entier(0,2147483647) | non | 0 | avoirs de particuliers comptés : nombre de la ligne « avoirs » sans taux |
| net_ht | centimes(-99999999999999,99999999999999) | non | 0 | net des particuliers, HT : lignes « ventes » et « acomptes_biens », moins « avoirs » |
| net_tva | centimes(-99999999999999,99999999999999) | non | 0 | sa TVA, ou sa TGCA à Saint-Martin |
| net_ttc | centimes(-99999999999999,99999999999999) | non | 0 | son TTC |
| encaisse | centimes(-99999999999999,99999999999999) | non | 0 | encaissé, contre-passations déduites : lignes « encaissements » de tous les modes |
| gt_ventes | centimes(-9000000000000000,9000000000000000) | non | 0 | grand total perpétuel des ventes TTC de tout client après le dernier document compté : lignes « ventes », « marge_ventes », « factures_pro », « acomptes_biens » et « acomptes_autres », moins « avoirs », « marge_avoirs » et « avoirs_pro » |
| gt_ventes_absolu | centimes(0,9000000000000000) | non | 0 | le même, avoirs comptés en plus |

- Unique : (etablissement_id, numero)
- Unique : (etablissement_id, journee)
- Contrôle : `clotures_caisse_numero_forme` : `numero ~ '^Z-[A-Z0-9]{2,10}-[0-9]{4}-[0-9]{6}$' AND split_part(numero, '-', 3) = lpad(extract(year from journee)::int::text, 4, '0')` — l'année du numéro est celle de la journée
- Contrôle : `clotures_caisse_auteur_nomme` : `(cloturee_par_id IS NULL) = (cloturee_par_nom IS NULL)`
- Contrôle : `clotures_caisse_net_juste` : `net_ttc = net_ht + net_tva`
- Déclencheur : `clotures_caisse_20_signee_jamais_retiree` : refuse, même à la fonction de la base qui retire un ticket Z, la suppression d'une clôture qui a sa ligne signée au registre
- Déclencheur : `clotures_caisse_20_suit_la_precedente` : refuse une journée qui ne suit pas la dernière clôturée, une journée non finie sans clôture manuelle, et un grand total qui n'est pas celui de la clôture d'avant plus les ventes du jour
- Déclencheur : `clotures_caisse_20_somme_de_ses_lignes` : refuse, à la fin de la transaction, une clôture dont un nombre, le net, l'encaissé ou un grand total n'est pas celui que font ses lignes (`lignes_cloture`)
- Déclencheur : `clotures_caisse_20_signee` : refuse, à la fin de la transaction, une clôture sans sa ligne au registre
