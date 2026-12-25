# reglages_dates

- Niveau : Établissement
- Partie : etablissement/reglages-de-la-caisse
- Reprend : nouvelle
- Rôle : valeur datée d'un réglage de l'établissement (fond de caisse, remise de fidélité, barème du prix de vente, ses paliers et leurs mots-clés) ; la valeur en vigueur un jour est la dernière ajoutée parmi celles dont la date d'effet ne dépasse pas ce jour, un barème valant avec ses seuls paliers, enregistrés dans l'ordre de la liste, que donne leur id.
- Règles : caisse-et-clotures.md:26,28, catalogue.md:83, prix-et-tva.md:24,38
- Droits : ajout seul
- Formulaire : valeur, effet_le, bareme_automatique, bareme_arrondi, borne, mots_cles
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| cle | liste(fond_de_caisse, fidelite_seuil_ht, fidelite_taux, bareme, bareme_palier) | non | — | réglage |
| valeur | grand(0,99999999999) | oui | — | centimes pour le fond de caisse et le seuil de fidélité, centièmes de point pour le taux de la remise de fidélité ; pour un palier, son bénéfice en centimes HT ; pour un barème, le bénéfice au-delà de son dernier palier, vide quand un article plus cher se tarife à la main |
| bareme_automatique | booléen | oui | — | le barème calcule le prix de vente ; rempli pour un barème seul |
| bareme_arrondi | liste(aucun, prix_en_9, euro, multiple_de_5) | oui | — | formule d'arrondi du prix de vente ; remplie pour un barème seul |
| bareme_id | → reglages_dates | oui | — | barème du palier |
| borne | centimes(1,99999999999) | oui | — | prix d'achat HT que le palier n'atteint pas |
| mots_cles | liste de texte | oui | — | mots-clés du palier, tels que saisis, de 2 à 60 caractères chacun ; vide, le palier vaut pour tous les produits |
| effet_le | jour | non | — | premier jour où la valeur vaut |
| auteur_id | → users | non | — | compte qui l'a enregistrée |
| auteur_nom | texte(1,255) | non | — | son nom à cet instant |

- Unique : `reglages_dates_un_palier_sans_mot_par_borne` : (etablissement_id, bareme_id, borne) où `bareme_id IS NOT NULL AND mots_cles IS NULL`
- Contrôle : `reglages_dates_valeur_exigee` : `valeur IS NOT NULL OR cle = 'bareme'`
- Contrôle : `reglages_dates_bareme` : `(cle = 'bareme') = (bareme_automatique IS NOT NULL) AND (cle = 'bareme') = (bareme_arrondi IS NOT NULL)`
- Contrôle : `reglages_dates_palier` : `(cle = 'bareme_palier') = (bareme_id IS NOT NULL) AND (cle = 'bareme_palier') = (borne IS NOT NULL)`
- Contrôle : `reglages_dates_mots_cles` : `mots_cles IS NULL OR (cle = 'bareme_palier' AND cardinality(mots_cles) BETWEEN 1 AND 20 AND array_position(mots_cles, NULL) IS NULL)`
- Contrôle : `reglages_dates_taux` : `cle <> 'fidelite_taux' OR valeur <= 10000` — une remise ne dépasse pas 100 %
- Index : (etablissement_id, cle, effet_le DESC, id DESC) — valeur en vigueur à l'ouverture ou au comptage d'une caisse, à chaque vente et à chaque prix que donne le barème
- Index : (etablissement_id, bareme_id, borne, id) — paliers du barème en vigueur, lus d'un coup, par borne puis dans l'ordre de la liste
- Déclencheur : `reglages_dates_20_palier_de_son_bareme` : refuse un palier rattaché à autre chose qu'un barème de la même date d'effet, ou ajouté après la transaction de ce barème
