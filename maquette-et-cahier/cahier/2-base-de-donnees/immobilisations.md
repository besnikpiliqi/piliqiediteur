# immobilisations

- Niveau : Société
- Partie : societe/immobilisations
- Reprend : nouvelle
- Rôle : la fiche de chaque immobilisation de la société, née d'une ligne de charge validée, du bilan d'ouverture ou d'une saisie à la main, et sa sortie.
- Règles : comptabilite-cloture-banque-et-tresorerie.md:28,33, charges-et-tva.md:38, regime-micro-et-reel.md:31, comptabilite.md:19, demandes-repetees.md:20, tables-de-la-base-suite.md:27
- Droits : ajouter, modifier (compte_id, libelle, acquise_le, mise_en_service_le, valeur, duree_mois, amortissements_anterieurs, sortie_le, nature_sortie, prix_cession, sortie_ecriture_id, saisie_par_nom, lien_id, cabinet_id, saisie_par_id, saisie_par_cabinet_id), supprimer
- Formulaire : compte_id, libelle, acquise_le, mise_en_service_le, valeur, duree_mois, amortissements_anterieurs, sortie_le, nature_sortie, prix_cession
- Conservation : dix ans depuis la clôture du dernier exercice qui la porte, sans effacement
- Lecture : comptable
- Auteurs : saisie_par

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| ligne_de_charge_id | → lignes_de_charge | oui | — | ligne de charge cochée « Immobilisation » dont la validation l'a créée |
| bilan_ouverture_id | → bilans_ouverture | oui | — | bilan d'ouverture où elle est saisie |
| compte_id | → comptes | non | — | compte d'immobilisation |
| libelle | texte(1,150) | non | — | libellé |
| acquise_le | jour | non | — | date d'acquisition : celle de la pièce de la charge, ou saisie |
| mise_en_service_le | jour | oui | — | date de mise en service, saisie ; l'amortissement en part |
| valeur | centimes(1,999999999999) | non | — | valeur d'origine : base HT, TVA non déductible comprise |
| duree_mois | petit(1,1200) | oui | — | durée d'amortissement linéaire, saisie ; vide pour un bien qui ne s'amortit pas |
| amortissements_anterieurs | centimes(0,999999999999) | non | 0 | amortissements linéaires d'avant le bilan d'ouverture |
| sortie_le | jour | oui | — | date de sortie |
| nature_sortie | liste(cession, rebut, charge_corrigee) | oui | — | cession, mise au rebut, ou extourne de la charge qui l'a créée |
| prix_cession | centimes(0,999999999999) | oui | — | prix de cession hors taxe |
| sortie_ecriture_id | → ecritures | oui | — | écriture de la sortie, proposée au brouillard ; vide pour une charge corrigée, que son extourne sort |
| saisie_par_nom | texte(1,500) | non | — | nom de qui a validé la charge ou saisi la fiche en dernier, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société » |

- Unique : (societe_id, ligne_de_charge_id)
- Contrôle : `immobilisations_une_origine` : `num_nonnulls(ligne_de_charge_id, bilan_ouverture_id) <= 1` — sans aucune des deux, la fiche est saisie à la main
- Contrôle : `immobilisations_anterieurs_du_bilan` : `amortissements_anterieurs = 0 OR (bilan_ouverture_id IS NOT NULL AND amortissements_anterieurs <= valeur)` — seule une fiche du bilan d'ouverture a déjà été amortie
- Contrôle : `immobilisations_sortie_entiere` : `(sortie_le IS NULL) = (nature_sortie IS NULL) AND (prix_cession IS NOT NULL) = (nature_sortie IS NOT NULL AND nature_sortie = 'cession') AND (sortie_le IS NULL OR sortie_le >= acquise_le)` — une cession a son prix
- Contrôle : `immobilisations_ecriture_d_une_sortie` : `sortie_ecriture_id IS NULL OR (nature_sortie IS NOT NULL AND nature_sortie IN ('cession', 'rebut'))`
- Index : (societe_id, acquise_le, id) — page « Immobilisations » et registre des immobilisations
- Figé : toujours : ligne_de_charge_id, bilan_ouverture_id
- Déclencheur : `immobilisations_20_exercice_tenu` : refuse une fiche dont l'exercice n'est pas tenu dans PILIQI, et une fiche née d'une ligne de charge qui n'est pas validée ou pas cochée « Immobilisation »
- Déclencheur : `immobilisations_20_deja_amortie` : refuse de changer le compte, la valeur, la mise en service, la durée ou les amortissements antérieurs une fois une dotation de la fiche validée, et de changer une sortie d'un exercice clos
- Déclencheur : `immobilisations_20_suppression_permise` : refuse de supprimer une fiche, hors une fiche d'un bilan d'ouverture au brouillon
