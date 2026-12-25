# telechargements_documents

- Niveau : Société
- Partie : etablissement/telecharger-les-documents
- Reprend : `database/migrations/2026_10_14_100006_create_telechargements_documents_table.php`
- Rôle : un fichier préparé en arrière-plan pour qui le demande : documents d'une période, ZIP du mois de « Ventes et achats » ou export du journal d'audit.
- Règles : emails-audit-fichiers.md:40,55-75, conservation-et-effacements.md:27,28, demandes-repetees.md:24, tables-de-la-base.md:48-55,94
- Droits : ajouter, modifier (statut, nombre_documents, chemin, taille, motif_echec, pret_le), supprimer
- Auteurs : demande_par
- Formulaire : du, au, types, origine, etat_des_charges, piece_manquante_seulement, format
- Conservation : sept jours après la demande, puis supprimé avec son fichier

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| demande_par_nom | texte(1,255) | non | — | nom de qui le demande, à cet instant |
| nature | liste(documents, mois_ventes_achats, journal_audit) | non | documents | ce que contient le fichier |
| espace | liste(etablissement, societe, comptable) | non | — | espace d'où il est demandé |
| etablissements | liste de uuid | non | — | établissements dont il prend les documents ; vide pour les seules charges de « Toute la société » et le journal d'audit de la société |
| charges_de_la_societe | booléen | non | false | avec les charges de « Toute la société » |
| du | jour | non | — | premier jour |
| au | jour | non | — | dernier jour |
| types | liste de texte | non | — | types cochés, ou catégories du journal d'audit |
| origine | liste(toutes, plateforme, saisie) | oui | — | origine des factures d'achat et des avoirs fournisseurs |
| etat_des_charges | liste(validees, toutes) | oui | — | charges validées seulement, ou toutes |
| piece_manquante_seulement | booléen | non | false | seules les charges sans pièce |
| documents | liste de uuid | oui | — | documents cochés un à un ; vide quand tous le sont |
| format | liste(zip, csv, xlsx) | non | — | PDF et originaux dans un ZIP, ou récapitulatif |
| statut | liste(en_preparation, pret, echec, expire) | non | en_preparation | état ; « expire » aussi dès qu'un droit de qui l'a demandé est retiré |
| nombre_documents | entier(0,1000000) | oui | — | documents du fichier |
| chemin | texte(1,255) | oui | — | clé du fichier dans le stockage ; vide une fois expiré |
| taille | grand(1,9223372036854775807) | oui | — | octets |
| motif_echec | texte(1,255) | oui | — | cause de l'échec |
| pret_le | instant | oui | — | instant où il a été prêt |
| expire_le | instant | non | — | sept jours après la demande |

- Contrôle : `telechargements_documents_periode` : `du <= au`
- Contrôle : `telechargements_documents_contenu_choisi` : `cardinality(types) >= 1 AND (documents IS NULL OR cardinality(documents) >= 1) AND (nature = 'journal_audit' OR charges_de_la_societe OR cardinality(etablissements) >= 1)`
- Contrôle : `telechargements_documents_dans_un_etablissement` : `espace <> 'etablissement' OR (cardinality(etablissements) = 1 AND NOT charges_de_la_societe AND nature = 'documents')` — jamais les charges de « Toute la société » dans un établissement
- Contrôle : `telechargements_documents_journal_du_proprietaire` : `nature <> 'journal_audit' OR (espace = 'societe' AND demande_par_cabinet_id IS NULL AND format IN ('csv', 'xlsx') AND NOT charges_de_la_societe AND documents IS NULL)`
- Contrôle : `telechargements_documents_etat_entier` : `(statut = 'pret') = (chemin IS NOT NULL) AND (chemin IS NULL) = (taille IS NULL) AND (statut <> 'pret' OR (pret_le IS NOT NULL AND nombre_documents IS NOT NULL)) AND (statut = 'echec') = (motif_echec IS NOT NULL)`
- Contrôle : `telechargements_documents_sept_jours` : `expire_le > created_at AND expire_le <= created_at + interval '7 days'`
- Index : (societe_id, demande_par_id, created_at DESC, id DESC) — « Vos téléchargements » d'un compte de la société ; dans un établissement, ses seules demandes d'espace « etablissement » pour cet établissement
- Index : (cabinet_id, demande_par_cabinet_id, created_at DESC, id DESC) où `cabinet_id IS NOT NULL` — « Vos téléchargements » d'un compte du cabinet, lus par une fonction de la base
- Index : (societe_id, expire_le) — tâche qui supprime les téléchargements expirés et leur fichier
- Index : (societe_id, lien_id) où `statut IN ('en_preparation', 'pret') AND lien_id IS NOT NULL` — téléchargements que rend caducs le retrait d'un droit du comptable
- Figé : toujours : demande_par_nom, nature, espace, etablissements, charges_de_la_societe, du, au, types, origine, etat_des_charges, piece_manquante_seulement, documents, format, expire_le
- Déclencheur : `telechargements_documents_20_etats_suivis` : refuse un retour d'un téléchargement échoué ou expiré, et sa suppression avant sept jours
- Déclencheur : `telechargements_documents_20_portee_du_demandeur` : refuse un établissement ou un type hors de ce que voit qui demande, et un journal d'audit demandé par un autre compte que le propriétaire
