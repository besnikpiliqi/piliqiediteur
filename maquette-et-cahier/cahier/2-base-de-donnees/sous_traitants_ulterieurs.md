# `sous_traitants_ulterieurs`

- Partie : [16 · Référentiels du site](partie-16-referentiels-du-site.md)
- Niveau : Site (globale)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 21 : la liste publique, versionnée et datée, des sous-traitants ultérieurs de PILIQI, que le registre prérempli de chaque société reprend (D4, D5, M21.44)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Site (globale) · portée `GLOBALE`
- Modèle et scope : aucun : référentiel
- État : nouvelle
- Source : `donnees-personnelles.md`, « Contrat de sous-traitance », « Registres » ; `outillage.md` (hébergement) ; `cahier/4`, R343 et R344 ; étude de la partie 21 (D4, D5)
- Rôle : Chaque sous-traitant ultérieur de PILIQI, son service, le lieu de ses données, sa date d'annonce et ses dates de service ; aucune donnée d'une société.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `nom` | varchar(150) | non | — | dénomination du prestataire |
| `service` | varchar(150) | non | — | ce qu'il fait pour PILIQI (hébergement et sauvegardes, envoi des e-mails, télétransmission de la CA3) |
| `lieu_donnees` | varchar(100) | non | — | ville ou région où ses données sont gardées |
| `pays` | char(2) | non | — | code ISO 3166 du pays où ses données sont gardées |
| `annonce_le` | date | non | — | jour où l'ajout ou le remplacement est annoncé aux sociétés |
| `debut` | date | non | — | jour où il entre en service, trente jours au moins après l'annonce |
| `fin` | date | oui | — | jour où il sort du service |

- Unicités : 
  - clé primaire (nom, service, debut)
- Clés étrangères : aucune
- Contraintes : 
  - `sous_traitants_ulterieurs_annonce_trente_jours` : `debut >= annonce_le + 30`
  - `sous_traitants_ulterieurs_fin_apres_debut` : `fin IS NULL OR fin > debut`
  - `sous_traitants_ulterieurs_dans_l_union` : `pays IN ('AT', 'BE', 'BG', 'CY', 'CZ', 'DE', 'DK', 'EE', 'ES', 'FI', 'FR', 'GR', 'HR', 'HU', 'IE', 'IT', 'LT', 'LU', 'LV', 'MT', 'NL', 'PL', 'PT', 'RO', 'SE', 'SI', 'SK')`
- Déclencheurs : aucun
- Ses lignes s'écrivent par l'éditeur à chaque version, jamais par une société ; une ligne qui garderait des données hors de France ne s'écrit qu'après l'accord de l'éditeur (`outillage.md`, hébergement). La première version nomme l'hébergeur de PILIQI et de ses sauvegardes (Scaleway SAS, Paris, FR), le prestataire d'e-mail et le partenaire de la télétransmission de la CA3, ces deux derniers à nommer par l'éditeur avant la mise en production.
- L'ajout d'une ligne fait écrire, par une tâche qui travaille une société à la fois, chaque requête filtrée par elle, l'annonce dans l'« À faire » du propriétaire de chaque société et l'e-mail qui la porte, trente jours au moins avant `debut` ; la société peut s'y opposer et résilier sans frais (`donnees-personnelles.md`).
- La plateforme agréée que la société désigne n'y entre pas : c'est un destinataire choisi par elle, non un sous-traitant de PILIQI.
