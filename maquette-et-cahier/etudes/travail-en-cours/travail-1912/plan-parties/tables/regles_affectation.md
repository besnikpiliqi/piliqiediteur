### regles_affectation

- Niveau : Société
- Partie : cabinet/methodes-du-cabinet
- Reprend : nouvelle
- Rôle : les règles qui proposent le compte d'une opération de banque, celles d'un cabinet, celles d'un dossier et celles d'une société pour sa propre banque, une ligne par version ; la proposition se calcule à la lecture, sans être gardée.
- Règles : CCB72, MET16-21,27-31, EQC52, ISO44,46,49, TAB53,54, TBS16, DRE27, VIT42
- Droits : ajout seul
- Formulaire : nom, rang, sens, textes, montant_min, montant_max, compte, tiers_uuid, libelle, actif
- Conservation : dix ans, sans purge ; chaque version se garde

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| dossier_id | → dossiers_cabinet | oui | — | dossier de la règle ; vide pour une règle du cabinet ou de la société |
| methode | uuid | non | — | la règle, la même d'une version à l'autre |
| version | entier(1,1000000) | non | — | rang de la version ; la plus haute est en vigueur |
| actif | booléen | non | true | une règle désactivée ne propose plus |
| nom | texte(1,100) | non | — | nom de la règle |
| rang | entier(1,1000000) | non | — | rang parmi les règles du cabinet ou de la société, ou du dossier, dont les règles passent avant |
| sens | liste(debit, credit) | non | — | sens de l'opération |
| textes | liste de texte | non | — | un à trois textes que contient le libellé de l'opération |
| montant_min | centimes(0,999999999999999) | oui | — | montant le plus bas, sans signe ; vide sans condition de montant |
| montant_max | centimes(0,999999999999999) | oui | — | montant le plus haut ; égal au plus bas pour un montant exact |
| compte | texte(1,12) | non | — | compte proposé, au plan standard du cabinet ou au plan de la société |
| tiers_uuid | uuid | oui | — | compte auxiliaire proposé, ligne de la société cliente ; dans une règle d'un dossier seulement |
| lien_id | → liens_cabinet | oui | — | lien par lequel ce compte auxiliaire se lit |
| client_societe_id | → societes | oui | — | société cliente de ce lien |
| libelle | texte(1,100) | oui | — | libellé proposé ; vide, celui de l'opération |
| reglee_par_id | → users | non | — | propriétaire du cabinet ou de la société, ou chef de mission ou signataire du dossier |
| reglee_par_nom | texte(1,255) | non | — | son nom à cet instant |

- Unique : (societe_id, methode, version)
- Clé : (societe_id, lien_id, client_societe_id) → liens_cabinet (cabinet_id, id, societe_id)
- Contrôle : `regles_affectation_un_a_trois_textes` : `cardinality(textes) BETWEEN 1 AND 3`
- Contrôle : `regles_affectation_montants` : `(montant_min IS NULL) = (montant_max IS NULL) AND (montant_min IS NULL OR montant_min <= montant_max)`
- Contrôle : `regles_affectation_tiers_du_client` : `num_nonnulls(tiers_uuid, lien_id, client_societe_id) IN (0, 3) AND (tiers_uuid IS NULL OR dossier_id IS NOT NULL)`
- Index : (societe_id, actif, methode, version DESC) — « Méthodes du cabinet » et « Règles d'affectation » de la société, dernière version de chaque règle
- Index : (societe_id, dossier_id, methode, version DESC) — « Règles du dossier », et règles que lit la page « Banque » d'un dossier
- Déclencheur : `regles_affectation_20_condition_et_compte` : refuse un texte de moins de 2 ou de plus de 60 caractères, un compte de tiers dans une règle du cabinet ou de la société, ou sans compte auxiliaire dans une règle d'un dossier, et un compte de TVA déductible ou collectée (`4456`, `4457` et leurs subdivisions)
- Déclencheur : `regles_affectation_20_version_et_auteur` : refuse une version qui ne suit pas la dernière ou qui change de dossier, une règle du cabinet ou de la société d'un autre que son propriétaire, et une règle d'un dossier d'un autre que son chef de mission ou son signataire, ou dans un dossier au lien terminé
- Déclencheur : `regles_affectation_90_un_seul_rang` : différé à la fin de la transaction, refuse deux règles actives au même rang dans le cabinet ou la société, ou dans un dossier
