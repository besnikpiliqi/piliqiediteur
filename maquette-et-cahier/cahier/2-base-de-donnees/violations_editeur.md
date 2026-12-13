# `violations_editeur`

- Partie : [2 · Vérification de la société et journal d'audit](partie-02-verification-et-audit.md)
- Niveau : Site (globale)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 25 : le registre des violations de l'éditeur, comme responsable de ses propres traitements et comme sous-traitant des sociétés (RGPD, art. 33, § 5) ; l'avis de chaque société reste dans `violations_signalees` ; ne se crée qu'avec la réponse de l'éditeur sur les outils extérieurs de son espace (Q25.7, ouverte) (D9, F25.6, M25.41)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Site (globale) · portée `GLOBALE`
- Modèle et scope : ViolationEditeur, sans scope : registre de l'éditeur, d'aucune société ; une société ne lit que son avis, dans `violations_signalees`
- État : nouvelle
- Source : `administration-de-l-editeur.md`, « Procédures à l'écran » ; `donnees-personnelles.md` ; `cahier/4`, R428 et R345 ; étude de la partie 25 (D9, F25.6)
- Rôle : Une violation de données connue de l'éditeur : faits, données et personnes touchées, conséquences, mesures, dates de la connaissance, de l'avis à la CNIL et de l'avis aux sociétés, motif d'un retard.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne la violation dans le registre |
| `reference` | varchar(40) | non | — | référence au registre de l'éditeur, jamais montrée à une société |
| `qualite` | varchar(20) | non | — | responsable (données de l'éditeur) ou sous_traitant (données des sociétés) |
| `connue_le` | timestamptz | non | — | instant où l'éditeur en a eu connaissance |
| `faits` | text | non | — | nature de la violation |
| `donnees_touchees` | text | non | — | catégories et nombre approximatif d'enregistrements |
| `personnes_touchees` | text | non | — | catégories et nombre approximatif de personnes |
| `consequences` | text | non | — | conséquences probables |
| `mesures` | text | non | — | mesures prises ou proposées |
| `cnil_avisee_le` | timestamptz | oui | — | avis à la CNIL, quand l'éditeur est responsable du traitement |
| `societes_avisees_le` | timestamptz | oui | — | premier avis aux sociétés touchées, quand l'éditeur est leur sous-traitant |
| `motif_retard` | text | oui | — | motif d'un avis donné après 72 heures, ou de l'absence d'avis à la CNIL |
| `created_at` | timestamptz | non | — | inscription au registre |
| `updated_at` | timestamptz | oui | — | dernière étape |

- Unicités : 
  - (uuid)
  - (reference)
- Clés étrangères : aucune
- Contraintes : 
  - `violations_editeur_qualite_connue` : `qualite IN ('responsable', 'sous_traitant') AND (qualite = 'responsable' OR cnil_avisee_le IS NULL)`
  - `violations_editeur_avis_apres_connaissance` : `(cnil_avisee_le IS NULL OR cnil_avisee_le >= connue_le) AND (societes_avisees_le IS NULL OR societes_avisees_le >= connue_le)`
  - `violations_editeur_retard_motive` : `motif_retard IS NOT NULL OR ((cnil_avisee_le IS NULL OR cnil_avisee_le <= connue_le + interval '72 hours') AND (societes_avisees_le IS NULL OR societes_avisees_le <= connue_le + interval '24 hours'))`
- Déclencheurs : 
  - `violations_editeur_jamais_supprimees`
  - `violations_editeur_constat_fige`
- Ce que font ses déclencheurs : 
  - `violations_editeur_jamais_supprimees` : refuse toute suppression et tout `TRUNCATE` : le registre se garde comme la documentation de l'éditeur (RGPD, art. 33, § 5).
  - `violations_editeur_constat_fige` : refuse tout changement de la référence, de la qualité et de `connue_le` ; chaque date d'avis se pose une seule fois ; les faits, données, personnes, conséquences et mesures ne se complètent qu'à la fin de leur texte, chaque ajout daté au journal de l'éditeur.
- L'avis de chaque société touchée s'écrit dans `violations_signalees`, qui cite cette ligne (`violation_editeur_id`), une société à la fois, sans jamais nommer ni compter une autre société ; le registre ne cite aucune société.
- Ses lignes ne se lisent et ne s'écrivent que dans l'espace de l'éditeur, chaque geste inscrit au journal de l'éditeur.
