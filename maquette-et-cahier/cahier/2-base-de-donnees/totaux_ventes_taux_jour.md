# totaux_ventes_taux_jour

- Niveau : Établissement
- Partie : etablissement/factures
- Reprend : nouvelle
- Rôle : bases et TVA des ventes d'un jour par territoire, taux et nature, avoirs déduits, avec les encaissements des services ; le prorata de déduction s'y lit.
- Règles : vitesse-et-tables-de-totaux.md:18-19, vitesse-et-tables-de-totaux.md:24-26, guichet-unique-oss.md:48-55, tva-sur-la-marge.md:21-38, tva-exigible-et-regimes.md:36-51, prorata-et-credit-de-tva.md:13-18, territoires-et-ventes-hors-de-france.md:48-60
- Droits : ajouter, modifier (ttc, base, tva, marge_ht, hors_marge, objets, encaisse_ht, encaisse_tva)
- Formulaire : aucune
- Conservation : dix ans, sans effacement
- Sans uuid

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| jour | jour | non | — | jour du document ; pour le guichet unique, jour où la TVA devient exigible |
| territoire | liste(metropole, corse, guadeloupe, martinique, reunion, guyane, mayotte, saint_martin, saint_barthelemy, saint_pierre_et_miquelon) | non | — | territoire dont les taux s'appliquent |
| taux_tva | taux(0,2700) | non | — | taux de TVA, de TGCA ou du pays du client ; pour la marge, taux du bien neuf |
| nature | liste(bien, service, marge, marge_globale, oss, export, livraison_territoire_francais, livraison_intracommunautaire, prestation_professionnel_ue, prestation_hors_ue, sous_traitance_travaux, bien_exonere, service_exonere) | non | — | nature des ventes ; bien et service sont les ventes ordinaires au taux dit ; bien_exonere et service_exonere, celles qu'exonère un motif |
| sans_droit_a_deduction | booléen | non | false | vente exonérée par un motif sans droit à déduction, ce que dit le motif : elle ne compte qu'au total du prorata |
| pays | texte(2) | oui | — | pays du client du guichet unique |
| type_oss | liste(biens, services) | oui | — | type d'opération du guichet unique |
| trimestre_corrige | jour | oui | — | premier jour du trimestre que corrige un avoir du guichet unique émis plus tard |
| ttc | centimes(-99999999999,99999999999) | non | 0 | TTC net des avoirs |
| base | centimes(-99999999999,99999999999) | non | 0 | base HT nette ; pour la marge, base de la marge, TVA comprise |
| tva | centimes(-99999999999,99999999999) | non | 0 | TVA nette ; pour la marge, celle de la marge |
| marge_ht | centimes(-99999999999,99999999999) | non | 0 | HT de la marge |
| hors_marge | centimes(-99999999999,99999999999) | non | 0 | part hors marge des lignes sur la marge |
| objets | entier(-99999999,99999999) | non | 0 | objets vendus sur la marge, avoirs déduits |
| encaisse_ht | centimes(-99999999999,99999999999) | non | 0 | HT exigible par un encaissement de ce jour, contre-passations déduites, somme des lignes datées de `repartitions_encaissements` : services, hors l'option pour les débits, et acomptes, que la facture finale déduit en négatif ; toutes les ventes à Saint-Martin ; une vente sans TVA y compte de même |
| encaisse_tva | centimes(-99999999999,99999999999) | non | 0 | TVA de ces encaissements |

- Unique : (etablissement_id, jour, territoire, taux_tva, nature, sans_droit_a_deduction, pays, type_oss, trimestre_corrige) nuls égaux
- Contrôle : `totaux_ventes_taux_jour_guichet_unique` : `(nature = 'oss') = (pays IS NOT NULL) AND (pays IS NULL) = (type_oss IS NULL) AND (trimestre_corrige IS NULL OR nature = 'oss') AND (pays IS NULL OR pays ~ '^[A-Z]{2}$')`
- Contrôle : `totaux_ventes_taux_jour_trimestre` : `trimestre_corrige IS NULL OR (EXTRACT(day FROM trimestre_corrige) = 1 AND EXTRACT(month FROM trimestre_corrige) IN (1, 4, 7, 10) AND trimestre_corrige < jour)` — un trimestre se désigne par son premier jour
- Contrôle : `totaux_ventes_taux_jour_marge` : `CASE WHEN nature = 'marge' THEN base = marge_ht + tva AND ttc = base + hors_marge ELSE marge_ht = 0 AND hors_marge = 0 AND (nature = 'marge_globale' OR (objets = 0 AND ttc = base + tva)) END` — le TTC est la base et la TVA ; sur la marge, la base et la part hors marge
- Contrôle : `totaux_ventes_taux_jour_guichet_sans_encaissement` : `nature <> 'oss' OR (encaisse_ht = 0 AND encaisse_tva = 0)` — une ligne du guichet unique ne dépend jamais de l'encaissement
- Contrôle : `totaux_ventes_taux_jour_sans_tva` : `taux_tva > 0 OR (tva = 0 AND encaisse_tva = 0)`
- Contrôle : `totaux_ventes_taux_jour_exonerees` : `CASE WHEN nature IN ('bien_exonere', 'service_exonere') THEN taux_tva = 0 ELSE NOT sans_droit_a_deduction END` — seule une vente exonérée par un motif peut ne pas ouvrir droit à déduction
- Figé : toujours : jour, territoire, taux_tva, nature, sans_droit_a_deduction, pays, type_oss, trimestre_corrige — une ligne garde sa clé
