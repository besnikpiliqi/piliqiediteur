# autorisations_affectations

- Niveau : Société et établissement
- Partie : etablissement/equipe-de-l-etablissement
- Reprend : `database/migrations/2026_10_02_100006_create_autorisations_affectations_table.php`
- Rôle : une ligne par case d'établissement cochée à une affectation ; décocher supprime la ligne.
- Règles : tables-de-la-base.md:34, comptes-et-equipe.md:49, comptes-et-equipe.md:50, comptes-et-equipe.md:53, comptes-et-equipe.md:54, comptes-et-equipe.md:56, comptes-et-equipe.md:57, comptes-et-equipe.md:59, comptes-et-equipe.md:62, comptes-et-equipe.md:63, activites-et-limites.md:20
- Droits : ajouter, supprimer
- Formulaire : autorisation
- Conservation : supprimée quand la case se décoche ou avec son affectation ; chaque geste est au journal d'audit
- Sans uuid

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| affectation_id | → affectations | non | — | affectation qui a la case |
| espace | liste(etablissement) | non | etablissement | espace du référentiel, toujours celui des établissements |
| autorisation | texte(1,60) | non | — | clé de la case dans le référentiel |

- Unique : (societe_id, affectation_id, autorisation)
- Clé : (espace, autorisation) → referentiel_autorisations_etablissement (espace, cle)
- Déclencheur : `autorisations_affectations_20_portee_de_l_affectation` : refuse une case dont l'établissement, ou son absence, n'est pas celui de son affectation
- Déclencheur : `autorisations_affectations_20_cases_du_role` : refuse à un responsable toute case autre que le téléchargement des documents, les graphiques du tableau de bord et « Charges : ajouter », à un vendeur ou un observateur les graphiques et « Charges : ajouter », et à un observateur les notes de frais
- Déclencheur : `autorisations_affectations_20_cases_de_l_activite` : refuse une case de la famille « articles » là où aucun établissement de l'affectation ne coche « Revente d'articles », et l'inscription au livre de police là où aucun ne coche « Objets d'occasion »
