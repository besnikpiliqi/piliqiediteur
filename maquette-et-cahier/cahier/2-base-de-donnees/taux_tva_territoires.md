# taux_tva_territoires

- Niveau : Site (globale)
- Partie : societe/parametres-fiscaux
- Reprend : nouvelle
- Rôle : les taux de TVA de chaque territoire et de chaque pays de l'Union, et les taux de la TGCA de Saint-Martin, avec leurs dates.
- Règles : tables-de-la-base.md:30, prix-et-tva.md:40, prix-et-tva.md:43, prix-et-tva.md:44, prix-et-tva.md:45, territoires-et-ventes-hors-de-france.md:21, guichet-unique-oss.md:34, guichet-unique-oss.md:35, guichet-unique-oss.md:36, outillage.md:55
- Droits : lecture seule
- Formulaire : aucune
- Conservation : sans effacement
- Sans uuid

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| lieu | liste(metropole, corse, guadeloupe, martinique, reunion, saint_martin, AT, BE, BG, CY, CZ, DE, DK, EE, ES, FI, GR, HR, HU, IE, IT, LT, LU, LV, MT, NL, PL, PT, RO, SE, SI, SK) | non | — | territoire, ou pays de l'Union par son code ISO |
| taux | taux(0,10000) | non | — | taux, en centièmes de point |
| nature | liste(normal, intermediaire, reduit, particulier, zero) | non | — | nature du taux |
| libelle | texte(1,200) | non | — | libellé montré dans la liste des taux |
| debut | jour | non | — | premier jour où il s'applique |
| fin | jour | oui | — | dernier jour où il s'applique |
| source | texte(1,300) | non | — | article de loi, ou base des taxes en Europe (TEDB) pour un pays |
| lu_le | jour | non | — | date de la lecture de la source |

- Unique : (lieu, taux, debut)
- Unique : `taux_tva_territoires_un_normal_en_vigueur` : (lieu) où `nature = 'normal' AND fin IS NULL`
- Contrôle : `taux_tva_territoires_dates` : `fin IS NULL OR fin >= debut` — la fin suit le début
- Contrôle : `taux_tva_territoires_zero` : `(nature = 'zero') = (taux = 0)` — le taux zéro a sa nature
