# fiches_stock

- Niveau : Établissement
- Partie : etablissement/produits
- Reprend : nouvelle
- Rôle : fiche de comptage ou de casse de l'établissement, seul document par lequel son stock s'ajuste à la main.
- Règles : achats-et-stock.md:72-81,86,115, livre-de-police-et-occasion.md:77, vitesse-et-tables-de-totaux.md:32,57,58, tableau-de-bord.md:21,49, conservation-et-effacements.md:20, demandes-repetees.md:28
- Droits : ajouter, modifier (date_fiche, motif, motif_casse, raison_destruction, reference_plainte, sans_plainte, beneficiaire_nom, beneficiaire_type, attestation_recue_le, complet, categorie_id, zone, masquer_livre, demarque_inconnue, statut, numero, valide_le, valide_par_id, valeur_ht, tva_a_reverser), supprimer
- Formulaire : nature, date_fiche, motif, motif_casse, raison_destruction, reference_plainte, sans_plainte, beneficiaire_nom, beneficiaire_type, complet, categorie_id, zone, masquer_livre, demarque_inconnue
- Conservation : dix ans, sans effacement ; un brouillon se supprime avec ses lignes et ses pièces

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| nature | liste(comptage, casse) | non | — | comptage ou casse |
| date_fiche | jour | non | — | date de la fiche dans le calendrier de l'établissement, jamais à venir ; jour de ses totaux, de sa ligne de la CA3 et de son écriture |
| motif | texte(1,500) | oui | — | motif d'un comptage, écrit par son auteur, exigé à la validation |
| motif_casse | liste(destruction, perte, vol, don) | oui | — | motif d'une casse, exigé à la validation |
| raison_destruction | liste(accident, perime, invendable, impropre, rappel, recyclage) | oui | — | raison d'une destruction : accident, périmé, abîmé ou invendable, impropre à la consommation, rappel du fabricant ou filière de recyclage |
| reference_plainte | texte(1,100) | oui | — | référence de la plainte pour vol ou abus de confiance |
| sans_plainte | booléen | non | false | « Pas de plainte », pour un vol |
| beneficiaire_nom | texte(1,255) | oui | — | bénéficiaire d'un don |
| beneficiaire_type | liste(reconnue_utilite_publique, banque_alimentaire, autre) | oui | — | association ou fondation reconnue d'utilité publique, banque alimentaire, ou autre bénéficiaire |
| attestation_recue_le | jour | oui | — | date où l'attestation du bénéficiaire est jointe, même après la validation |
| complet | booléen | non | false | inventaire complet de tous les produits suivis en stock |
| categorie_id | → categories_produits | oui | — | catégorie que compte un comptage partiel |
| zone | texte(1,100) | oui | — | zone que compte un comptage partiel (« Réserve ») |
| masquer_livre | booléen | non | true | qui compte ne voit pas la quantité du livre |
| demarque_inconnue | booléen | non | false | manquants d'un comptage notés « Démarque inconnue », sans TVA à reverser |
| statut | liste(brouillon, validee) | non | brouillon | état |
| numero | texte(1,40) | oui | — | numéro de sa série (comptage ou casse), par année, donné à la validation |
| valide_le | instant | oui | — | instant de la validation |
| valide_par_id | → users | oui | — | compte qui a validé |
| cree_par_id | → users | non | — | compte qui a ouvert la fiche |
| valeur_ht | centimes(-99999999999999,99999999999999) | oui | — | somme des valeurs HT de ses lignes, négative pour une sortie, figée à la validation |
| tva_a_reverser | centimes(0,99999999999999) | oui | — | somme des TVA à reverser de ses lignes, figée à la validation |

- Unique : (etablissement_id, numero)
- Contrôle : `fiches_stock_validation_complete` : `num_nonnulls(numero, valide_le, valide_par_id, valeur_ht, tva_a_reverser) = CASE WHEN statut = 'validee' THEN 5 ELSE 0 END`
- Contrôle : `fiches_stock_selon_la_nature` : `CASE nature WHEN 'comptage' THEN motif_casse IS NULL ELSE motif IS NULL AND NOT complet AND categorie_id IS NULL AND zone IS NULL AND NOT demarque_inconnue END`
- Contrôle : `fiches_stock_motivee` : `statut = 'brouillon' OR CASE nature WHEN 'comptage' THEN motif IS NOT NULL AND motif ~ '\S' ELSE motif_casse IS NOT NULL END` — une fiche validée a son motif
- Contrôle : `fiches_stock_perimetre` : `num_nonnulls(categorie_id, zone) <= CASE WHEN complet THEN 0 ELSE 1 END` — tous les produits, une catégorie, une zone ou des produits choisis
- Contrôle : `fiches_stock_raison_d_une_destruction` : `CASE WHEN motif_casse IS NOT DISTINCT FROM 'destruction' THEN statut = 'brouillon' OR raison_destruction IS NOT NULL ELSE raison_destruction IS NULL END`
- Contrôle : `fiches_stock_plainte_d_un_vol` : `CASE WHEN motif_casse IS NOT DISTINCT FROM 'vol' THEN (statut = 'brouillon' AND NOT (sans_plainte AND reference_plainte IS NOT NULL)) OR (reference_plainte IS NOT NULL) <> sans_plainte ELSE reference_plainte IS NULL AND NOT sans_plainte END` — un vol a sa plainte ou « Pas de plainte »
- Contrôle : `fiches_stock_beneficiaire_d_un_don` : `CASE WHEN motif_casse IS NOT DISTINCT FROM 'don' THEN statut = 'brouillon' OR (beneficiaire_nom IS NOT NULL AND beneficiaire_nom ~ '\S' AND beneficiaire_type IS NOT NULL) ELSE num_nonnulls(beneficiaire_nom, beneficiaire_type) = 0 END`
- Contrôle : `fiches_stock_attestation_d_un_don_valide` : `attestation_recue_le IS NULL OR (motif_casse IS NOT DISTINCT FROM 'don' AND statut = 'validee')`
- Index : (etablissement_id, date_fiche DESC, id DESC) — liste des fiches, cinquante par page, filtre « Période »
- Index : (etablissement_id, statut, date_fiche DESC, id DESC) — liste, filtre « État »
- Index : (etablissement_id, nature, motif_casse, date_fiche DESC, id DESC) — liste, filtres « Nature » et « Motif »
- Index : (etablissement_id, categorie_id, date_fiche DESC, id DESC) — liste, filtre « Catégorie »
- Index : (etablissement_id, complet, valide_le DESC) où `nature = 'comptage' AND statut = 'validee'` — dernier inventaire complet, et comptages validés à la date d'un état du stock
- Index : (etablissement_id, created_at, id) où `statut = 'brouillon'` — brouillons à valider ou à supprimer, et leur compteur
- Index : (etablissement_id, valide_le, id) où `motif_casse = 'don' AND statut = 'validee' AND attestation_recue_le IS NULL` — dons sans l'attestation de leur bénéficiaire
- Figé : toujours : nature, cree_par_id — une fiche de comptage ne devient jamais une fiche de casse
- Figé : quand `statut = 'validee'` : date_fiche, motif, motif_casse, raison_destruction, reference_plainte, sans_plainte, beneficiaire_nom, beneficiaire_type, complet, categorie_id, zone, masquer_livre, demarque_inconnue, statut, numero, valide_le, valide_par_id, valeur_ht, tva_a_reverser — une fiche validée ne change plus et se corrige par une nouvelle fiche
- Figé : quand `attestation_recue_le IS NOT NULL` : attestation_recue_le — une attestation se joint une seule fois
- Déclencheur : `fiches_stock_20_ouverture_permise` : refuse une fiche dans un établissement sans « Revente d'articles » ou qui n'a encore aucune entrée en stock, une date à venir dans le calendrier de l'établissement, et une catégorie archivée ou de sorte « modèle »
- Déclencheur : `fiches_stock_20_validation_permise` : refuse la validation d'une fiche sans ligne, d'une destruction accidentelle sans sa pièce, d'un vol avec plainte sans son récépissé, et d'un inventaire complet où un produit suivi en stock n'est ni compté, ni « Compter à 0 », ni « Garder la quantité du livre »
