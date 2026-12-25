# mentions_rachat

- Niveau : Établissement
- Partie : etablissement/livre-de-police
- Reprend : nouvelle
- Rôle : mention datée sous une ligne du livre de police : complément, pièce de correction, ou geste qui touche l'objet ou le dépôt ; elle est la seule façon de compléter ou de corriger une ligne.
- Règles : livre-de-police-et-occasion.md:20,34,39,40,43,44,76,81,86,87, achats-et-stock.md:53,61, conservation-et-effacements.md:35
- Droits : ajout seul
- Formulaire : nature, objet_rachete_id, texte, imei, numero_serie, prix_corrige, date_fin, prix_convenu_ttc
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| livre_id | → livres_police | non | — | livre de la ligne |
| rachat_id | → rachats | non | — | ligne du livre |
| objet_rachete_id | → objets_rachetes | oui | — | objet visé |
| nature | liste(complement, correction, prolongation, restitution, acquisition, reglement, sortie_stock, retour_fournisseur) | non | — | complément ; pièce de correction du prix ou de l'objet ; nouvelle date de fin ou nouveau prix d'un dépôt ; objet rendu au déposant ; objet du dépôt qui revient à l'établissement ; règlement du déposant ; vol, perte ou destruction ; objet d'un lot rendu au fournisseur |
| texte | texte(1,2000) | oui | — | texte de la mention, motif d'une correction, ou motif et plainte d'une sortie du stock ; jamais l'identité d'une personne |
| imei | texte(15,15) | oui | — | IMEI ajouté à un objet inscrit hors service |
| numero_serie | texte(1,50) | oui | — | numéro de série ajouté de même |
| prix_corrige | centimes(0,99999999999) | oui | — | correction du prix : nouveau prix d'achat de l'objet, base de sa marge et de son coût |
| date_fin | jour | oui | — | prolongation : nouvelle date de fin du dépôt |
| prix_convenu_ttc | centimes(1,99999999999) | oui | — | prolongation : nouveau prix de vente de l'objet |
| restitution_numero | texte(1,40) | oui | — | numéro du document de restitution, le même pour les objets rendus ensemble |
| paiement_id | → paiements | oui | — | règlement du déposant, ou sa contre-passation |
| fiche_stock_id | → fiches_stock | oui | — | fiche de casse qui sort l'objet du stock |
| avoir_fournisseur_id | → avoirs_fournisseur | oui | — | avoir qui rend l'objet d'un lot |
| auteur_id | → users | non | — | compte qui l'a écrite |
| rang | entier(1,2147483647) | non | — | rang dans la chaîne du livre |
| empreinte | texte(64) | non | — | empreinte SHA-256 de son contenu et de l'empreinte précédente du livre |

- Unique : (etablissement_id, livre_id, rang)
- Unique : (etablissement_id, paiement_id)
- Unique : (etablissement_id, fiche_stock_id, objet_rachete_id)
- Unique : (etablissement_id, avoir_fournisseur_id, objet_rachete_id)
- Unique : `mentions_rachat_une_fin_de_depot` : (etablissement_id, objet_rachete_id) où `nature IN ('restitution', 'acquisition')`
- Clé : (etablissement_id, livre_id, rachat_id) → rachats (etablissement_id, livre_id, id)
- Clé : (etablissement_id, rachat_id, objet_rachete_id) → objets_rachetes (etablissement_id, rachat_id, id)
- Contrôle : `mentions_rachat_document_de_sa_nature` : `(nature = 'restitution') = (restitution_numero IS NOT NULL) AND (nature = 'reglement') = (paiement_id IS NOT NULL) AND (nature = 'sortie_stock') = (fiche_stock_id IS NOT NULL) AND (nature = 'retour_fournisseur') = (avoir_fournisseur_id IS NOT NULL)`
- Contrôle : `mentions_rachat_objet_vise` : `nature IN ('complement', 'prolongation', 'reglement') OR objet_rachete_id IS NOT NULL`
- Contrôle : `mentions_rachat_texte_exige` : `CASE WHEN nature IN ('complement', 'correction', 'sortie_stock') THEN texte IS NOT NULL AND texte ~ '\S' ELSE true END`
- Contrôle : `mentions_rachat_numero_ajoute` : `num_nonnulls(imei, numero_serie) = 0 OR (num_nonnulls(imei, numero_serie) = 1 AND nature = 'complement' AND objet_rachete_id IS NOT NULL AND (imei IS NULL OR imei ~ '^[0-9]{15}$'))`
- Contrôle : `mentions_rachat_valeurs_de_sa_nature` : `(prix_corrige IS NULL OR nature = 'correction') AND CASE WHEN nature = 'prolongation' THEN num_nonnulls(date_fin, prix_convenu_ttc) >= 1 AND (prix_convenu_ttc IS NULL OR objet_rachete_id IS NOT NULL) ELSE num_nonnulls(date_fin, prix_convenu_ttc) = 0 END`
- Contrôle : `mentions_rachat_empreinte_forme` : `empreinte ~ '^[0-9a-f]{64}$'`
- Index : (etablissement_id, rachat_id, rang) — mentions d'une ligne, dans leur ordre
- Index : (etablissement_id, restitution_numero) où `restitution_numero IS NOT NULL` — document de restitution et ses objets
- Index : (etablissement_id, imei) où `imei IS NOT NULL` — recherche par IMEI ajouté, et refus d'un IMEI déjà en stock
- Déclencheur : `mentions_rachat_20_suite_de_la_chaine` : refuse un rang ou une empreinte qui ne suit pas la tête de la chaîne du livre, sous son verrou
- Déclencheur : `mentions_rachat_20_nature_de_la_ligne` : refuse une prolongation, une restitution, une acquisition ou un règlement hors d'un dépôt, un prix corrigé sur un dépôt ou sur le lot d'un professionnel, et un numéro ajouté à un objet qui n'est pas inscrit hors service sans numéro
- Déclencheur : `mentions_rachat_20_imei_exact_et_seul` : refuse un IMEI dont la clé de contrôle est fausse, ou qu'un autre objet encore en stock dans l'établissement porte déjà
- Déclencheur : `mentions_rachat_20_objet_present` : refuse la restitution ou l'acquisition d'un objet déposé qui n'est plus en stock, et un numéro de restitution d'un autre dépôt ou d'un autre jour
