# Passe entre groupes : ce qu'elle fait

Les 21 groupes ont leurs fiches. Cette passe applique toutes les demandes qu'un groupe a faites à un autre (`*.tsv`), pose les décisions ci-dessous et laisse une base cohérente, sans défaut ni erreur à l'essai.

## Décisions

1. Paiement d'un rachat : une ligne de `paiements` de sorte `paiement_rachat` (client vide, `rachat_id` exigé, modes espèces, chèque, virement, contre-passation), telle que la demande `achats-et-occasion.tsv` ; `clotures_caisse_personnelles` (`rachats_especes`), `clotures_caisse_personnelles_paiements` (sans `rachat_id`) et `enregistrements_fiscaux` suivent.
2. `sequences_documents` : séries `ach`, `avf`, `inv`, `res`, `occ`, `cmp`, `cas`, sans année comme `produit` quand la règle n'en donne pas.
3. `fichiers_en_controle_societe` : `declaration_prealable_id` et les destinations demandées par la comptabilité et les autres groupes. `fichiers_en_controle` : une ligne finie n'empêche ni son effacement au bout de trente jours, ni la suppression d'un brouillon d'achat ou d'avoir.
4. Une facture électronique reçue refusée ou en litige ne se valide ni en achat ni en charge. `transmissions_pdp.charge_id` se vide quand sa charge non validée se supprime.
5. `versions_des_regles` dit, pour chaque motif, s'il ouvre droit à déduction, et porte les taux et seuils demandés.
6. `users` porte le rôle de dossier de chaque membre de l'expert-comptable déclaré et l'historique daté de chaque retrait et réintégration ; `liens_cabinet` porte le nombre de membres ouverts (0 à 999) ; `societes` le territoire du siège daté et `jour_depot_ca3`.
7. `ecritures` et `periodes_comptables` ont leur clé (societe_id, exercice_id), sans dossier.
8. `etablissements` : les trois colonnes `bareme_*` s'enlèvent ; s'ajoutent moyens refusés, format du ticket, comptage proposé, `validite_devis_jours` (30).
9. `echeances_foyer` (cabinet/foyer-fiscal) ne garde que les échéances et les notes d'un foyer fiscal : ni `dossier_id`, ni nature « tâche ».
10. `alertes_editeur` et `adresses_ip_editeur` : deux fiches à écrire (niveau Éditeur). Alerte : nature, société et établissement par leur uuid, référence Stripe (`fr_`, `fee_`) facultative, une ligne par (nature, référence), fermée comprise, « Marquer traitée » avec son opérateur et l'instant. Adresse : adresse ou plage, libellé, ajoutée et retirée par un geste à deux ; `gestes_a_deux` ne porte plus la liste.
11. Clôture d'une violation : un geste à deux de plus dans `gestes_a_deux`, comme sur l'écran accepté. Prolongation de l'interdiction d'informer d'une réquisition : un seul opérateur, inscrit au journal. Annulation d'une cession : absente.
12. `violations_editeur` ne garde aucune liste de sociétés : chaque société touchée est sa ligne de `violations_signalees`, qui vise la violation par sa clé.
13. Une réquisition encore cachée ne se lit jamais dans l'espace de la société, par la base : `tables_sql.py` reçoit l'option « - Lecture : société où `condition` », qui ajoute la condition à la lecture de la société et laisse lire l'opérateur ; `ouvertures_editeur`, `recuperations_propriete` et `lectures_ouverture` la prennent si leur règle cache une ligne à la société.
14. Une table figée en entier ou en ajout seul ne se modifie que par la fonction des effacements ; une table dont seules quelques colonnes sont figées se modifie par la fonction de son geste.
15. Un choix que la règle ne tranche pas reste celui du groupe qui l'a pris, s'il n'est contredit ni par une règle ni par un autre groupe ; entre deux groupes, la règle, puis le plus simple.
16. Aucune table nouvelle hors du point 10 ; aucune colonne sans lecteur ni règle.

## Fonctions de la base

`donnees/fonctions-de-la-base.md` : la liste de toutes les fonctions de la base dont parlent les fiches et les questions, une ligne chacune : nom, qui l'appelle, ce qu'elle fait, tables lues, tables écrites, garde (verrou, lien actif, rôle), règle. Les mêmes gestes ont une seule fonction. Y figurent au moins : attribution d'une facture reçue, retrait d'un ticket Z non signé, avis d'une violation, transmission d'une demande par l'éditeur, effacements, lectures du cabinet par ses partages, consultations et présentations du livre de police, changement d'établissement d'une charge, cumuls des kilomètres et des cadeaux, opération bancaire d'un paiement affecté par un comptable, invitations d'un cabinet vues de la société (envoyer, lire, retirer, répondre), lecture et signature de la lettre de mission par le client, écriture et lecture de `soldes_comptes_jour`, gestes de l'espace de l'éditeur sans opérateur dans le contexte.
