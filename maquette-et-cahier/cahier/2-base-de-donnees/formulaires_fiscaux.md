# formulaires_fiscaux

- Niveau : Site (globale)
- Partie : cabinet/conseil-et-is
- Reprend : nouvelle
- Rôle : la liste des formulaires et des modèles de chaque millésime dont PILIQI remplit les cases : CA3, CA12A, comptes annuels et liasse fiscale.
- Règles : comptabilite-cloture-banque-et-tresorerie.md:14,20,21, declaration-de-tva.md:62, outillage.md:54-57
- Droits : lecture seule
- Formulaire : aucune
- Conservation : sans effacement
- Sans uuid

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| millesime | petit(2026,2100) | non | — | année du formulaire |
| code | texte(1,20) | non | — | numéro du formulaire, ou nom du modèle de comptes |
| usage | liste(tva, comptes, liasse) | non | — | déclaration de TVA, comptes annuels ou liasse fiscale |
| ordre | petit(1,999) | non | — | place du formulaire dans son usage |
| libelle | texte(1,255) | non | — | titre imprimé |
| source | texte(1,300) | non | — | notice ou texte lu |
| lu_le | jour | non | — | date de la lecture ; la dernière lue vaut |

- Unique : (millesime, code, lu_le)
- Unique : (millesime, usage, ordre, lu_le)
