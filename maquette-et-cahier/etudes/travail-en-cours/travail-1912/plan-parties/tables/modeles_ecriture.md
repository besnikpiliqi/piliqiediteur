### modeles_ecriture

- Niveau : Société
- Partie : cabinet/methodes-du-cabinet
- Reprend : nouvelle
- Rôle : les modèles d'écritures d'un cabinet, pour ses dossiers, ou d'une société, pour sa comptabilité, une ligne par version ; un modèle appliqué crée un brouillard, qui garde l'uuid de la version suivie.
- Règles : CPT81, MET16-21,23-25, DRE27, VIT42
- Droits : ajout seul
- Formulaire : nom, libelle, journal, lignes, actif
- Conservation : dix ans, sans purge ; chaque version se garde

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| methode | uuid | non | — | le modèle, le même d'une version à l'autre |
| version | entier(1,1000000) | non | — | rang de la version ; la plus haute est en vigueur |
| actif | booléen | non | true | un modèle désactivé ne se propose plus |
| nom | texte(1,100) | non | — | nom du modèle |
| libelle | texte(1,100) | non | — | libellé de l'écriture |
| journal | liste(operations_diverses, inventaire) | non | — | journal proposé, « OD » ou « IN » |
| lignes | json | non | — | de deux à cinquante lignes : compte du plan standard du cabinet ou du plan de la société, sens, libellé facultatif et montant, fixe en centimes, à saisir ou d'équilibre ; aucune ne porte de compte auxiliaire ni ne cite une autre ligne de la base |
| regle_par_id | → users | non | — | propriétaire du cabinet ou de la société |
| regle_par_nom | texte(1,255) | non | — | son nom à cet instant |

- Unique : (societe_id, methode, version)
- Contrôle : `modeles_ecriture_deux_a_cinquante_lignes` : `CASE WHEN jsonb_typeof(lignes) = 'array' THEN jsonb_array_length(lignes) BETWEEN 2 AND 50 ELSE false END`
- Index : (societe_id, actif, methode, version DESC) — « Méthodes du cabinet », « Modèles d'écritures » et « Depuis un modèle », dernière version de chacun
- Déclencheur : `modeles_ecriture_20_lignes_lisibles` : refuse une ligne sans compte ou sans sens, un compte absent du plan standard du cabinet ou, dans une entreprise, du plan de la société, un montant fixe nul ou négatif, un compte auxiliaire, plus d'une ligne d'équilibre, et des montants tous fixes qui ne s'équilibrent pas
- Déclencheur : `modeles_ecriture_20_version_et_auteur` : refuse une version qui ne suit pas la dernière, et un auteur autre que le propriétaire du cabinet ou de la société
