# verifications_documents

- Niveau : Société
- Partie : societe/parametres-fiscaux
- Reprend : nouvelle
- Rôle : « C'est vérifié » sur les documents émis depuis la date d'effet passée d'un réglage fiscal ou d'une version des règles, que l'« À faire » listait.
- Règles : tva-exigible-et-regimes.md:71, developpement.md:54, societe-et-etablissements.md:56
- Droits : ajout seul
- Formulaire : aucune
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| reglage_id | → regimes_tva_societe | oui | — | réglage fiscal daté en arrière |
| version_des_regles_id | → versions_des_regles | oui | — | version des règles qui rétroagit |
| nombre | entier(1,2147483647) | non | — | documents de la liste, à cet instant |
| verifie_le | instant | non | — | instant du geste |
| verifie_par_id | → users | non | — | qui l'a dit |
| verifie_par_nom | texte(1,255) | non | — | son nom à cet instant |

- Unique : (societe_id, reglage_id)
- Unique : (societe_id, version_des_regles_id)
- Contrôle : `verifications_documents_une_cause` : `num_nonnulls(reglage_id, version_des_regles_id) = 1`
