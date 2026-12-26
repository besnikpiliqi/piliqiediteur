### echeances

- Niveau : Société
- Partie : societe/impots-et-taxes
- Reprend : nouvelle
- Rôle : les échéances fiscales et juridiques de la société, à faire, faites ou sans objet, avec le dépôt noté et son accusé.
- Règles : PRO31-34,39, CCB17-19,23,51-52, MIS48, GUO59, DTV34, DRE26, VIT41, TBS27
- Droits : ajouter, modifier (libelle, montant, due_le, a_confirmer, statut, motif_sans_objet, depose_le, declaration_id, piece_nom, piece_type, piece_taille, piece_empreinte, piece_chemin, piece_analysee_le, notee_par_nom, lien_id, cabinet_id, notee_par_id, notee_par_cabinet_id)
- Formulaire : nature, libelle, montant, exercice_id, due_le, motif_sans_objet, depose_le, piece_nom
- Conservation : dix ans, sans effacement
- Lecture : comptable
- Auteurs : notee_par facultatif

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| nature | liste(ca3, ca12a, oss, resultat_is, resultat_bic, resultat_bnc, acompte_is, solde_is, approbation_comptes, depot_comptes, cfe, das2, dsn, distribution, declaration_2777, ifu, taxe_salaires, etat_recapitulatif, enquete_statistique, autre) | non | — | déclaration ou formalité ; `autre` est ajoutée à la main |
| libelle | texte(1,150) | non | — | intitulé montré |
| montant | centimes(0,999999999999) | oui | — | montant saisi par qui l'ajoute ; celui d'une déclaration ou d'une estimation se lit dans la sienne |
| exercice_id | → exercices | oui | — | exercice dont elle est née, ou qu'elle regarde |
| periode_du | jour | oui | — | premier jour de la période déclarée |
| periode_au | jour | oui | — | dernier jour de la période déclarée |
| rang | petit(1,8) | oui | — | rang d'un acompte de l'impôt sur les sociétés |
| due_le | jour | oui | — | date limite, lue au calendrier fiscal, saisie pour une échéance ajoutée ; vide pour une déclaration de TVA sans jour habituel de dépôt |
| a_confirmer | booléen | non | false | date légale, le calendrier fiscal de l'année n'étant pas publié |
| statut | liste(a_faire, faite, sans_objet) | non | a_faire | état ; en retard, elle est encore à faire après sa date |
| motif_sans_objet | texte(1,500) | oui | — | motif écrit |
| declaration_id | → declarations_fiscales | oui | — | déclaration de TVA préparée ou déposée, dont le montant se montre |
| depose_le | jour | oui | — | date du dépôt |
| piece_nom | texte(1,255) | oui | — | accusé ou récépissé : nom du fichier |
| piece_type | liste(pdf, jpeg, png) | oui | — | type lu dans son contenu |
| piece_taille | entier(1,10485760) | oui | — | taille en octets |
| piece_empreinte | texte(64,64) | oui | — | empreinte SHA-256 |
| piece_chemin | texte(1,255) | oui | — | clé tirée au hasard dans l'espace de la société |
| piece_analysee_le | instant | oui | — | contrôle antivirus qui n'a rien trouvé, avant l'enregistrement |
| notee_par_nom | texte(1,500) | oui | — | nom de qui l'a ajoutée ou notée en dernier, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société » ; vide pour PILIQI |

- Unique : `echeances_une_par_obligation` : (societe_id, nature, exercice_id, periode_du, periode_au, rang) nuls égaux où `nature IN ('ca3', 'ca12a', 'oss', 'resultat_is', 'resultat_bic', 'resultat_bnc', 'acompte_is', 'solde_is', 'approbation_comptes', 'depot_comptes')`
- Contrôle : `echeances_periode_entiere` : `(periode_du IS NULL) = (periode_au IS NULL) AND (periode_du IS NULL OR periode_du <= periode_au) AND (nature NOT IN ('ca3', 'ca12a', 'oss') OR periode_du IS NOT NULL)`
- Contrôle : `echeances_exercice_connu` : `nature NOT IN ('resultat_is', 'resultat_bic', 'resultat_bnc', 'acompte_is', 'solde_is', 'approbation_comptes', 'depot_comptes') OR exercice_id IS NOT NULL`
- Contrôle : `echeances_montant_saisi` : `montant IS NULL OR nature NOT IN ('ca3', 'ca12a', 'oss', 'acompte_is', 'solde_is')` — le montant de ces échéances se lit dans la déclaration ou l'estimation
- Contrôle : `echeances_rang_d_un_acompte` : `(nature = 'acompte_is') = (rang IS NOT NULL)`
- Contrôle : `echeances_datee` : `due_le IS NOT NULL OR nature IN ('ca3', 'ca12a')` — seule une déclaration de TVA peut n'avoir aucune date
- Contrôle : `echeances_declaration_de_tva` : `declaration_id IS NULL OR nature IN ('ca3', 'ca12a', 'oss')`
- Contrôle : `echeances_etat_justifie` : `(statut = 'sans_objet') = (motif_sans_objet IS NOT NULL) AND (statut = 'faite') = (depose_le IS NOT NULL) AND (piece_nom IS NULL OR statut = 'faite') AND (statut <> 'faite' OR nature IN ('approbation_comptes', 'distribution') OR num_nonnulls(declaration_id, piece_nom) >= 1)` — faite, elle a son dépôt et son accusé ; l'approbation et une distribution ont leur décision déposée
- Contrôle : `echeances_auteur_nomme` : `(notee_par_nom IS NULL) = (num_nonnulls(notee_par_id, notee_par_cabinet_id) = 0)`
- Contrôle : `echeances_piece_entiere` : `num_nonnulls(piece_nom, piece_type, piece_taille, piece_empreinte, piece_chemin, piece_analysee_le) IN (0, 6)`
- Contrôle : `echeances_piece_empreinte_lisible` : `piece_empreinte IS NULL OR piece_empreinte ~ '^[0-9a-f]{64}$'`
- Index : (societe_id, due_le) où `statut = 'a_faire'` — échéances à faire, « À faire », « Trésorerie » et échéances passées
- Index : (societe_id, due_le DESC, id DESC) — page « Impôts et taxes », toutes les échéances
- Figé : toujours : nature, exercice_id, periode_du, periode_au, rang — une échéance garde ce qu'elle déclare
- Déclencheur : `echeances_20_suit_sa_declaration` : refuse une échéance de TVA « faite » sans déclaration acceptée ou notée de la même période, et une déclaration d'une autre nature ou d'une autre période
