# feuilles_travail

- Niveau : Cabinet
- Partie : cabinet/controles
- Reprend : nouvelle
- Rôle : ce que l'équipe écrit dans la révision d'un exercice, une ligne par geste, la dernière valant : seuil de signification de l'exercice, justification d'un compte, marque d'une diligence.
- Règles : methodes-du-cabinet.md:39,40,44-46,51,53, isolation-et-lectures.md:44,46,49, tables-de-la-base.md:47,53,54, tables-de-la-base-suite.md:16, equipe-du-cabinet.md:72,74, demandes-repetees.md:27
- Droits : ajout seul
- Formulaire : compte, texte, etat_rapprochement_uuid, balance_agee, controle_revision_id, diligence, etat, seuil
- Conservation : dix ans, sans purge, même après la fin du lien

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| dossier_id | → dossiers_cabinet | non | — | dossier |
| exercice_clos_le | jour | non | — | date de clôture de l'exercice révisé |
| revision_cycle_id | → revisions_cycle | oui | — | feuille maîtresse ; vide pour le seuil, qui vaut pour tout l'exercice |
| nature | liste(seuil, compte, diligence) | non | — | ce que dit la ligne |
| compte | texte(1,12) | oui | — | numéro du compte justifié |
| texte | texte(1,2000) | oui | — | justification du compte, motif d'une diligence sans objet, ou motif d'un seuil autre que la proposition |
| etat_rapprochement_uuid | uuid | oui | — | renvoi facultatif à un état de rapprochement arrêté du client |
| lien_id | → liens_cabinet | oui | — | lien par lequel cet état se lit |
| client_societe_id | → societes | oui | — | société cliente de ce lien |
| balance_agee | booléen | non | false | renvoi à la balance âgée |
| controle_revision_id | → controles_revision | oui | — | renvoi à un contrôle de la révision |
| diligence | texte(1,300) | oui | — | diligence du programme de travail, telle qu'écrite dans le réglage |
| etat | liste(faite, sans_objet) | oui | — | marque de la diligence |
| seuil | centimes(1,999999999999999) | oui | — | seuil de signification fixé |
| seuil_reglage_id | → reglages_cabinet | oui | — | pourcentages du cabinet dont vient la proposition ; vide quand le cabinet n'en a réglé aucun |
| seuil_base | liste(chiffre_affaires, total_bilan, resultat) | oui | — | base qui donne le plus petit produit |
| seuil_base_montant | centimes(0,999999999999999) | oui | — | montant de cette base, lu dans les comptes de l'exercice, sans son signe |
| seuil_taux | taux(10,10000) | oui | — | son pourcentage |
| seuil_propose | centimes(0,999999999999999) | oui | — | produit proposé |
| ecrite_par_id | → users | non | — | auteur du geste |
| ecrite_par_nom | texte(1,255) | non | — | son nom à cet instant |

- Clé : (societe_id, dossier_id, exercice_clos_le, revision_cycle_id) → revisions_cycle (societe_id, dossier_id, exercice_clos_le, id)
- Clé : (societe_id, dossier_id, controle_revision_id) → controles_revision (societe_id, dossier_id, id)
- Clé : (societe_id, lien_id, client_societe_id) → liens_cabinet (cabinet_id, id, societe_id)
- Contrôle : `feuilles_travail_de_sa_nature` : `(nature = 'seuil') = (revision_cycle_id IS NULL) AND (nature = 'compte') = (compte IS NOT NULL) AND (nature = 'diligence') = (diligence IS NOT NULL) AND (nature = 'diligence') = (etat IS NOT NULL) AND (nature = 'seuil') = (seuil IS NOT NULL)`
- Contrôle : `feuilles_travail_texte_exige` : `(nature <> 'compte' OR texte IS NOT NULL) AND (nature <> 'diligence' OR (etat = 'sans_objet') = (texte IS NOT NULL)) AND (nature <> 'seuil' OR seuil IS NOT DISTINCT FROM seuil_propose OR texte IS NOT NULL) AND (texte IS NULL OR texte ~ '\S')` — « Sans objet » et un seuil autre que la proposition ont leur motif
- Contrôle : `feuilles_travail_renvois_d_un_compte` : `nature = 'compte' OR (num_nonnulls(etat_rapprochement_uuid, controle_revision_id) = 0 AND NOT balance_agee)`
- Contrôle : `feuilles_travail_etat_du_client` : `num_nonnulls(etat_rapprochement_uuid, lien_id, client_societe_id) IN (0, 3)`
- Contrôle : `feuilles_travail_calcul_du_seuil` : `num_nonnulls(seuil_reglage_id, seuil_base, seuil_base_montant, seuil_taux, seuil_propose) IN (0, 5) AND (seuil_reglage_id IS NULL OR nature = 'seuil')`
- Index : (societe_id, dossier_id, revision_cycle_id, id DESC) — lignes d'une feuille maîtresse, la dernière de chaque compte et de chaque diligence
- Index : (societe_id, dossier_id, exercice_clos_le, id DESC) où `nature = 'seuil'` — seuil de l'exercice et ses versions
- Déclencheur : `feuilles_travail_20_feuille_ouverte` : refuse un geste sur une feuille visée ou après la signature de l'attestation de l'exercice, et un seuil dès qu'une feuille de l'exercice est visée au niveau 2
- Déclencheur : `feuilles_travail_20_auteur_permis` : refuse un seuil d'un autre que le chef de mission ou le signataire du dossier, une autre ligne d'un autre que le collaborateur comptable, le chef de mission ou le signataire, et une diligence qui n'est pas au programme de la version suivie
- Déclencheur : `feuilles_travail_20_dossier_lie` : refuse toute écriture dans un dossier au lien terminé
