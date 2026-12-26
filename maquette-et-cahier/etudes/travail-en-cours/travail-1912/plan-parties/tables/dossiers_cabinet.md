### dossiers_cabinet

- Niveau : Cabinet
- Partie : cabinet/dossiers
- Reprend : nouvelle
- Rôle : le dossier d'un client dans son cabinet, un par SIREN, né dans la transaction du lien et gardé après sa fin.
- Règles : EQC59-65,72,74, TBS14,16-18,20,24, CBS15,16,29,43,48,50, ISC19,33,39,40,77, VIT40,41, CSE34, DRE25
- Droits : ajouter, modifier (siren, denomination, etat, lien_id, client_societe_id, etablissement_facturation_id, acces_espace_pro_le, mandat_sepa_honoraires_le, a_regler)
- Formulaire : etablissement_facturation_id, acces_espace_pro_le, mandat_sepa_honoraires_le
- Conservation : dix ans, sans purge, même après la fin du lien ; « Effacer maintenant » d'un cabinet parti l'efface par la fonction des effacements

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| siren | texte(9,9) | non | — | SIREN du client ; tant que le dossier est lié, il suit celui de la société |
| denomination | texte(1,255) | non | — | dénomination du client à la naissance du lien, relue avec son identité légale |
| denomination_cle | clé(denomination) | non | — | dénomination sans casse ni accents |
| etat | liste(lie, lien_termine) | non | lie | lié, ou au lien terminé |
| lien_id | → liens_cabinet | non | — | lien du dossier, ou son dernier lien |
| client_societe_id | → societes | non | — | société cliente de ce lien |
| etablissement_facturation_id | → etablissements | non | — | établissement du cabinet où se font la fiche client et les factures d'honoraires |
| acces_espace_pro_le | jour | oui | — | case « Accès à l'espace professionnel (avis de CFE, compte fiscal) » : jour où elle est cochée ; vide : elle ne l'est pas |
| mandat_sepa_honoraires_le | jour | oui | — | case « Mandat SEPA pour les honoraires » : jour où elle est cochée ; vide : elle ne l'est pas |
| a_regler | centimes(0,999999999999) | non | 0 | provisions, factures d'acompte impayées et crédits qui restent à régler depuis la fin du lien ; 0 pour un dossier lié |

- Unique : (societe_id, siren)
- Unique : (societe_id, lien_id)
- Clé : (societe_id, lien_id, client_societe_id) → liens_cabinet (cabinet_id, id, societe_id)
- Contrôle : `dossiers_cabinet_siren_forme` : `siren ~ '^[0-9]{9}$'` — neuf chiffres
- Contrôle : `dossiers_cabinet_denomination_ecrite` : `denomination ~ '\S'` — jamais des espaces seuls
- Contrôle : `dossiers_cabinet_pas_le_cabinet` : `client_societe_id <> societe_id` — le cabinet n'est pas son propre client
- Contrôle : `dossiers_cabinet_a_regler_apres_la_fin` : `etat = 'lien_termine' OR a_regler = 0` — rien à régler tant que le dossier est lié
- Index : (societe_id, etat, denomination_cle, id) — liste des dossiers, cinquante par page, et leur nombre par état
- Index : (societe_id, etablissement_facturation_id, etat, denomination_cle, id) — liste filtrée par établissement de facturation, et dossiers que touche la fermeture d'un établissement
- Index : (societe_id, denomination_cle) trigrammes — recherche d'un dossier par son nom
- Index : (societe_id) où `a_regler > 0` — « À faire » : provision ou crédit qui reste à régler depuis la fin du lien
- Déclencheur : `dossiers_cabinet_20_etat_du_lien` : refuse un dossier lié dont le lien n'est pas actif, un dossier au lien terminé dont le lien est actif, et tout changement de lien autre que la reliaison d'un dossier au lien terminé à un lien actif d'une société du même SIREN
- Déclencheur : `dossiers_cabinet_20_lien_termine` : au lien terminé, refuse tout changement autre que la reliaison, le montant à régler et, quand il est fermé, l'établissement de facturation
- Déclencheur : `dossiers_cabinet_20_siren_du_client` : refuse un SIREN qui n'est pas celui de la société du lien actif, et celui du cabinet lui-même
- Déclencheur : `dossiers_cabinet_20_etablissement_ouvert` : refuse de choisir un établissement de facturation fermé, sauf, au rattachement d'une déclaration, le dernier fermé d'un cabinet sans établissement ouvert
