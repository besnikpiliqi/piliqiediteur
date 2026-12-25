# sous_traitants_ulterieurs

- Niveau : Site (globale)
- Partie : site-public/sous-traitance
- Reprend : nouvelle
- Rôle : un sous-traitant ultérieur de PILIQI, avec la date de son annonce et celles de son service ; la liste publique se lit d'ici.
- Règles : donnees-personnelles.md:37-40, tableau-de-bord.md:56
- Droits : lecture seule
- Formulaire : aucune
- Conservation : sans effacement ; une ligne s'écrit par une migration
- Sans uuid

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| nom | texte(1,150) | non | — | dénomination |
| service | texte(1,150) | non | — | ce qu'il fait pour PILIQI |
| lieu_donnees | texte(1,100) | non | — | ville ou région où ses données sont gardées |
| pays | texte(2,2) | non | — | code de ce pays |
| annonce_le | jour | non | — | jour de l'annonce aux sociétés |
| debut | jour | non | — | jour où il entre en service |
| fin | jour | oui | — | jour où il en sort |

- Unique : (nom, service, debut)
- Contrôle : `sous_traitants_ulterieurs_annonce_trente_jours` : `debut >= annonce_le + 30`
- Contrôle : `sous_traitants_ulterieurs_fin_apres_debut` : `fin IS NULL OR fin > debut`
- Contrôle : `sous_traitants_ulterieurs_dans_l_union` : `pays IN ('AT', 'BE', 'BG', 'CY', 'CZ', 'DE', 'DK', 'EE', 'ES', 'FI', 'FR', 'GR', 'HR', 'HU', 'IE', 'IT', 'LT', 'LU', 'LV', 'MT', 'NL', 'PL', 'PT', 'RO', 'SE', 'SI', 'SK')` — aucun sous-traitant hors de l'Union
