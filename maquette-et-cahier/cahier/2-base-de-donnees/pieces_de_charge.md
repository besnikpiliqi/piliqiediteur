# pieces_de_charge

- Niveau : Société et établissement
- Partie : societe/charges
- Reprend : `database/migrations/2026_10_15_100004_create_pieces_de_charge_table.php`
- Rôle : un fichier de la pièce d'une charge, reçu, fait par PILIQI ou lu dans la facture électronique reçue.
- Règles : charges-et-tva.md:14,21,22,29,30,46,52, emails-audit-fichiers.md:83,90,93-99,101-103, place-des-documents.md:13-17, facture-electronique.md:45, conservation-et-effacements.md:21,46, vitesse-et-tables-de-totaux.md:66,67
- Droits : ajouter, modifier (retire_le, retire_par_nom, remplace_par_id), supprimer
- Formulaire : aucune — un fichier accepté par ses contrôles devient une ligne
- Conservation : dix ans, sans effacement, retiré ou remplacé compris ; les lignes d'une charge qui n'est pas validée se suppriment avec elle, et leurs fichiers, hors un fichier qu'une autre charge porte encore
- Auteurs : depose_par

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| charge_id | → charges | non | — | charge, dont le fichier porte l'établissement, vide pour « Toute la société » |
| portee | calculé grand : `coalesce(etablissement_id, 0)` | non | — | établissement de la ligne, ou 0 quand il est vide ; toujours celle de sa charge |
| sorte | liste(recu, pdf_des_photos, etat_du_trajet, facture_electronique) | non | recu | fichier reçu, PDF que PILIQI fait des photos de l'envoi, état d'un trajet que PILIQI établit, ou facture électronique reçue |
| transmission_pdp_id | → transmissions_pdp | oui | — | facture électronique reçue, dont le fichier reste celui de la plateforme |
| compte_dans_la_place | booléen | non | — | compte dans la place des documents, d'après le geste et la charge enregistrée à la réception ; un fichier que reprend « Corriger » ne compte pas de nouveau |
| facture_papier | booléen | non | false | « C'est une facture papier », pour le PDF des photos |
| ordre | petit(1,1000) | non | — | rang dans la pièce |
| envoi | uuid | non | — | fichiers d'un même envoi, dix au plus |
| nom_fichier | texte(1,255) | oui | — | nom du fichier reçu, réécrit avec l'extension de son type ; vide, comme les colonnes qui suivent, pour une facture électronique |
| format | liste(pdf, jpeg, png, heic) | oui | — | type lu dans le contenu de l'original |
| taille | grand(1,99999999999) | oui | — | taille de l'original, en octets |
| empreinte | texte(64) | oui | — | empreinte SHA-256 de l'original |
| chemin | texte(1,255) | oui | — | original gardé octet pour octet dans le stockage objet |
| chemin_affichage | texte(1,255) | oui | — | copie nettoyée d'une photo, en JPEG pour un HEIC ; vide pour un PDF |
| recu_le | instant | non | — | instant de la réception |
| depose_par_nom | texte(1,500) | non | — | nom de qui l'a joint, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société » |
| retire_le | instant | oui | — | retrait ou remplacement avant la validation ; le fichier reste gardé et marqué |
| retire_par_nom | texte(1,500) | oui | — | nom de qui l'a retiré ou remplacé, écrit de même |
| remplace_par_id | → pieces_de_charge | oui | — | fichier de la même charge qui le remplace |

- Unique : `pieces_de_charge_un_fichier_une_fois` : (societe_id, charge_id, empreinte) où `retire_le IS NULL AND sorte = 'recu'`
- Clé : (societe_id, charge_id, portee) → charges (societe_id, id, portee) — garde seule l'égalité des établissements : `portee` n'étant jamais vide, elle vaut pour un établissement comme pour « Toute la société »
- Clé : (societe_id, charge_id, remplace_par_id) → pieces_de_charge (societe_id, charge_id, id)
- Contrôle : `pieces_de_charge_facture_electronique` : `(sorte = 'facture_electronique') = (transmission_pdp_id IS NOT NULL) AND num_nonnulls(nom_fichier, format, taille, empreinte, chemin) = CASE WHEN transmission_pdp_id IS NULL THEN 5 ELSE 0 END`
- Contrôle : `pieces_de_charge_empreinte_forme` : `empreinte IS NULL OR empreinte ~ '^[0-9a-f]{64}$'`
- Contrôle : `pieces_de_charge_copie_d_une_image` : `(format IS NULL OR format = 'pdf') = (chemin_affichage IS NULL)`
- Contrôle : `pieces_de_charge_taille_recue` : `sorte <> 'recu' OR taille <= 10485760`
- Contrôle : `pieces_de_charge_faite_par_piliqi` : `(sorte = 'recu' OR (NOT compte_dans_la_place AND (format IS NULL OR format = 'pdf'))) AND (NOT facture_papier OR sorte = 'pdf_des_photos')` — ce que PILIQI fait et une facture électronique ne comptent jamais dans la place
- Contrôle : `pieces_de_charge_retrait_signe` : `(retire_le IS NULL) = (retire_par_nom IS NULL) AND (remplace_par_id IS NULL OR (retire_le IS NOT NULL AND remplace_par_id <> id))`
- Index : (societe_id, charge_id, ordre) — fichiers d'une charge, dans leur ordre
- Index : (societe_id, empreinte) où `empreinte IS NOT NULL` — même fichier sur une autre charge que voit la personne, au dépôt
- Index : (societe_id, taille) où `compte_dans_la_place` — contrôle de chaque nuit de la place des documents, retirés compris
- Figé : toujours : charge_id, sorte, transmission_pdp_id, compte_dans_la_place, facture_papier, ordre, envoi, nom_fichier, format, taille, empreinte, chemin, chemin_affichage, recu_le, lien_id, cabinet_id, depose_par_id, depose_par_cabinet_id, depose_par_nom — un fichier reçu ne change jamais ; son établissement ne se change qu'avec celui de la charge, par `changer_l_etablissement_d_une_charge`
- Déclencheur : `pieces_de_charge_20_charge_modifiable` : refuse d'ajouter, de retirer ou de remplacer un fichier d'une charge validée, et de changer un retrait déjà fait
- Déclencheur : `pieces_de_charge_20_supprimee_avec_sa_charge` : refuse de supprimer un fichier hors de la transaction qui supprime sa charge, qui n'est pas validée
- Déclencheur : `pieces_de_charge_20_facture_de_sa_charge` : refuse une facture électronique reçue qui n'est ni celle de la charge, ni celle d'une charge qu'elle corrige, de correction en correction
- Déclencheur : `pieces_de_charge_20_dix_fichiers` : refuse un onzième fichier reçu et gardé dans la pièce d'une charge
