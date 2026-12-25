# imports_fournisseurs

- Niveau : Société
- Partie : societe/fournisseurs
- Reprend : nouvelle
- Rôle : import d'un fichier de fournisseurs dans l'espace de la société, avec son état, ses comptes de lignes et son fichier.
- Règles : catalogue.md:76-78, emails-audit-fichiers.md:92, conservation-et-effacements.md:26, demandes-repetees.md:22,28, vitesse-et-tables-de-totaux.md:60
- Droits : ajouter, modifier (statut, lignes_lues, lignes_traitees, lignes_pretes, lignes_a_verifier, lignes_refusees, lignes_appliquees, fini_le)
- Formulaire : aucune
- Conservation : la ligne reste ; son fichier s'efface trente jours après l'application ou l'abandon

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| nom_fichier | texte(1,255) | non | — | nom du fichier reçu, nettoyé |
| taille | grand(1,5242880) | non | — | taille du fichier en octets ; elle ne compte pas dans la place des documents |
| empreinte | texte(64) | non | — | empreinte SHA-256 du fichier, gardée après son effacement |
| chemin | texte(1,255) | oui | — | fichier gardé dans le stockage objet ; vide une fois effacé |
| statut | liste(lecture, a_importer, application, applique, abandonne) | non | lecture | contrôle en cours, contrôlé et en attente d'« Importer », application en cours, appliqué ou abandonné |
| lignes_lues | entier(0,20000) | non | 0 | lignes du fichier, en-tête exclu |
| lignes_traitees | entier(0,20000) | non | 0 | lignes contrôlées, puis, pendant l'application, lignes appliquées ou refusées |
| lignes_pretes | entier(0,20000) | non | 0 | lignes prêtes au contrôle |
| lignes_a_verifier | entier(0,20000) | non | 0 | lignes à vérifier au contrôle |
| lignes_refusees | entier(0,20000) | non | 0 | lignes refusées ; une ligne refusée à l'application quitte le compte des lignes prêtes ou à vérifier pour celui-ci |
| lignes_appliquees | entier(0,20000) | non | 0 | fiches créées par « Importer » |
| auteur_id | → users | non | — | compte qui importe |
| fini_le | instant | oui | — | fin de l'application, ou abandon |

- Unique : `imports_fournisseurs_un_fichier` : (societe_id, empreinte) où `statut IN ('application', 'applique')`
- Contrôle : `imports_fournisseurs_empreinte_forme` : `empreinte ~ '^[0-9a-f]{64}$'`
- Contrôle : `imports_fournisseurs_comptes_justes` : `lignes_traitees <= lignes_lues AND lignes_pretes + lignes_a_verifier + lignes_refusees <= lignes_lues AND lignes_appliquees <= lignes_pretes + lignes_a_verifier`
- Contrôle : `imports_fournisseurs_fin_datee` : `(statut IN ('applique', 'abandonne')) = (fini_le IS NOT NULL)`
- Contrôle : `imports_fournisseurs_fichier_garde` : `chemin IS NOT NULL OR fini_le IS NOT NULL` — un fichier ne s'efface pas avant la fin de l'import
- Index : (societe_id, created_at DESC, id DESC) — liste des imports de fournisseurs
- Index : (societe_id, fini_le) où `chemin IS NOT NULL AND fini_le IS NOT NULL` — tâche de nuit, fichiers à effacer après trente jours
- Figé : toujours : nom_fichier, taille, empreinte, chemin, auteur_id — un fichier reçu ne change jamais ; la fonction des effacements vide seule son chemin
- Figé : quand `fini_le IS NOT NULL` : toute la ligne — un import fini ne change plus
- Déclencheur : `imports_fournisseurs_20_espace_de_la_societe` : refuse un import dans le contexte d'un établissement ou dans une société dont aucun établissement n'a coché « Revente d'articles », et tout auteur autre que le propriétaire ou un administrateur
