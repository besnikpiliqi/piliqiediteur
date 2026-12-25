# imports_fichiers

- Niveau : Établissement
- Partie : etablissement/inventaire-d-ouverture
- Reprend : nouvelle
- Rôle : import d'un fichier de clients, de services, d'articles fabriqués ou d'un inventaire d'ouverture dans un établissement, avec son état, ses comptes de lignes et son fichier.
- Règles : catalogue.md:76-79, achats-et-stock.md:41, emails-audit-fichiers.md:92, conservation-et-effacements.md:20,26, demandes-repetees.md:28, vitesse-et-tables-de-totaux.md:60
- Droits : ajouter, modifier (statut, lignes_lues, lignes_traitees, lignes_pretes, lignes_a_verifier, lignes_refusees, lignes_appliquees, fini_le)
- Formulaire : nature, source_clients, source_entreprise
- Conservation : la ligne reste ; son fichier s'efface trente jours après l'application ou l'abandon, hors celui d'un inventaire d'ouverture appliqué, gardé dix ans

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| nature | liste(clients, services, articles_fabriques, inventaire_ouverture) | non | — | ce que le fichier contient |
| source_clients | liste(ancien_logiciel, autre_entreprise) | oui | — | d'où vient un fichier de clients : l'ancien logiciel de la société, ou une entreprise dont elle reprend l'activité |
| source_entreprise | texte(1,255) | oui | — | nom de cette autre entreprise |
| information_lue_le | instant | oui | — | instant du « J'ai lu » du rappel d'informer ces clients dans le mois |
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
| lignes_appliquees | entier(0,20000) | non | 0 | fiches, ou lignes du brouillon d'inventaire, créées par « Importer » |
| auteur_id | → users | non | — | compte qui importe |
| fini_le | instant | oui | — | fin de l'application, ou abandon |

- Unique : `imports_fichiers_un_fichier` : (etablissement_id, nature, empreinte) où `statut IN ('application', 'applique')`
- Contrôle : `imports_fichiers_source_des_clients` : `(nature = 'clients') = (source_clients IS NOT NULL) AND num_nonnulls(source_entreprise, information_lue_le) = CASE WHEN source_clients IS NOT DISTINCT FROM 'autre_entreprise' THEN 2 ELSE 0 END`
- Contrôle : `imports_fichiers_empreinte_forme` : `empreinte ~ '^[0-9a-f]{64}$'`
- Contrôle : `imports_fichiers_comptes_justes` : `lignes_traitees <= lignes_lues AND lignes_pretes + lignes_a_verifier + lignes_refusees <= lignes_lues AND lignes_appliquees <= lignes_pretes + lignes_a_verifier`
- Contrôle : `imports_fichiers_fin_datee` : `(statut IN ('applique', 'abandonne')) = (fini_le IS NOT NULL)`
- Contrôle : `imports_fichiers_fichier_garde` : `chemin IS NOT NULL OR (fini_le IS NOT NULL AND (statut = 'abandonne' OR nature <> 'inventaire_ouverture'))` — un fichier ne s'efface pas avant la fin de l'import, celui d'un inventaire d'ouverture appliqué jamais avant dix ans
- Index : (etablissement_id, created_at DESC, id DESC) — liste des imports de l'établissement
- Index : (etablissement_id, fini_le) où `chemin IS NOT NULL AND fini_le IS NOT NULL AND (statut = 'abandonne' OR nature <> 'inventaire_ouverture')` — tâche de nuit, fichiers à effacer après trente jours
- Figé : toujours : nature, source_clients, source_entreprise, information_lue_le, nom_fichier, taille, empreinte, chemin, auteur_id — un fichier reçu ne change jamais ; la fonction des effacements vide seule son chemin
- Figé : quand `fini_le IS NOT NULL` : toute la ligne — un import fini ne change plus
- Déclencheur : `imports_fichiers_20_nature_permise` : refuse un import de clients dans un établissement d'un cabinet d'expertise comptable, et un inventaire d'ouverture dans un établissement sans « Revente d'articles » ou après la première vente d'un produit suivi en stock
