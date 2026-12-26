> Ce fichier précède les corrections faites à la main après la vérification : les chiffres et les décisions à jour sont dans tri-detail.md.

# Tri des tables du groupe C (cabinet et éditeur)

- Avant : **102 tables** (groupe C de l'inventaire ; 9 d'entre elles sont déjà retirées ou fondues par W31).
- Après : **93 tables** = 89 gardées + 4 à ajouter.
- Partent : 13 (5 retirées, 5 fondues, 3 devenues des colonnes) : 9 par W31, 4 par ce tri.
- Par rapport au compte de W31 (280, qui ne compte plus les 9), ce tri enlève 4 tables du groupe C et en ajoute 4.
- Trois d'entre elles (`pieces_jointes_cabinet`, `clotures_exercice_dossier`, `invitations_cabinet_etablissements`) vont plus loin que W31, qui les gardait comme tables ; chacune reste au niveau que W31 lui donne et peut se reprendre seule.

## Retirées ou fondues par W31 (reprises telles quelles)

- `comptes_bancaires_dossier` (retirer → `comptes_bancaires_societe`) : Une seule banque : le compte bancaire de la société suffit, le comptable le lit par son lien.
- `demandes_declaration` (fondre → `demandes_documents`) : Même échange pour le cabinet lié et l'expert-comptable déclaré : une seule table pour les deux.
- `fils_declaration` (fondre → `fils_messages`) : Même échange pour le cabinet lié et l'expert-comptable déclaré : une seule table pour les deux.
- `messages_declaration` (fondre → `messages`) : Même échange pour le cabinet lié et l'expert-comptable déclaré : une seule table pour les deux.
- `operations_bancaires_dossier` (retirer → `operations_bancaires`) : Une seule banque : les opérations bancaires de la société suffisent.
- `parametres_fiscaux_dossier` (retirer) : Les réglages fiscaux du client sont ceux de sa société.
- `propositions_ecriture` (retirer) : Les écritures générées sont le livre-journal : une vente ne compte pas deux fois.
- `questions_dossier_declaration` (fondre → `questions_dossier`) : Même échange pour le cabinet lié et l'expert-comptable déclaré : une seule table pour les deux.
- `soldes_comptes_dossier_jour` (retirer → `soldes_comptes_jour`) : Un seul solde par compte et par jour : celui de la société.

## Fondues par ce tri

- `pieces_jointes_cabinet` (fondre → `pieces_deposees`) : Même sorte de ligne : un fichier joint à un échange, rangé et compté chez la société (W31) ; seul l'auteur change, le comptable au lieu de la société.

## Devenues des colonnes

- `clotures_exercice_dossier` (colonne → `exercices_dossier`) : Une seule clôture par exercice : ses étapes, ses contrôles et l'empreinte de son archive vont dans la ligne de l'exercice, qui a déjà « clos le » et « clos par ».
- `correspondances_liasse` (colonne → `cases_formulaires`) : Même clé que la case (millésime, formulaire, case) : une correspondance par case, elle tient en deux colonnes de la case.
- `invitations_cabinet_etablissements` (colonne → `invitations_cabinet`) : Une liste figée, écrite une seule fois avec l'invitation et jamais changée : elle se garde dans l'invitation.

## À ajouter : une règle ne tient pas sans elles

- `qualites_membres_cabinet` (ajouter) : La règle garde la qualité de chaque membre (expert-comptable inscrit, salarié autorisé…), sa vérification et ses changements, en ajout seul : aucune table ne la tient.
- `modeles_lettre_mission` (ajouter) : Les modèles de lettres de mission, en versions datées, sont une méthode que la règle met dans une table du cabinet : aucune ne les tient.
- `reglages_cabinet` (ajouter) : La règle fait régler, datés et en ajout seul, le délai de revue de chaque niveau de risque, le pourcentage de la revue analytique et ceux du seuil, et le modèle de la plaquette : aucune table ne les tient.
- `etablissements_facturation_dossier` (ajouter) : La règle garde, en ajout seul, l'historique des établissements de facturation d'un dossier, avec sa fiche client : aucune table ne le tient.

## Gardées après examen

- `questions_pieces` : Une question sur une pièce d'un établissement se lit par les comptes de cet établissement ; la question du dossier se lit au niveau de la société : les fondre mêlerait un établissement et la société.
- `foyers_fiscaux` : La situation et les parts d'un foyer ne se lisent que par l'équipe du dossier ; la ligne du dossier se lit plus largement (responsable du dispositif) : elles n'y vont pas.
- `plaquettes` : La plaquette composée de chaque exercice ; elle attend l'attestation signée, autre objet à sa propre vie : elles ne se fondent pas.
- `cabinets` : Une ligne par cabinet (inscription à l'Ordre, motif d'un refus, responsable du dispositif) ; la mettre dans la ligne de la société n'est sûr que si aucune société cliente ne lit la ligne de son cabinet : gardée en attendant (voir les questions).
- `series_factures_editeur` : Le verrou de numérotation des factures de PILIQI, une ligne par société ; dans la ligne de la société, le cabinet lié qui travaille chez son client la lirait, et chaque numéro verrouillerait la ligne de la société.
- `lignes_lettrage` : Les lignes de chaque lettrage, avec le montant d'un lettrage partiel ; une ligne validée ne change plus, le lettrage ne peut pas y être une colonne.
- `tetes_journal_editeur` : La tête de chaque chaîne du journal de l'éditeur ; l'empreinte d'avant la première ligne gardée ne se recalcule pas après un effacement.
- `tarifs_fonctions` : Le prix daté de chaque fonction ; la règle la nomme à part de tarifs_abonnement.
- Les 20 tables que W31 fait passer à la société et les 6 du lien sont gardées (hors les deux ci-dessus), avec leur nouveau nom et leurs clés dans la colonne « effet ». tables-de-la-base-suite.md:27 nomme « clôtures » et « pièces jointes » parmi les données de la société et du lien : elles y restent, dans `exercices` et `pieces_deposees`, et cette ligne reste vraie.

## Proposition de règle (l'éditeur décide)

- Fondre `tarifs_fonctions` dans `tarifs_abonnement` : une table des prix datés du site, une colonne « objet » (forfait, option, fonction, commission). Gain : une table. Lignes à changer : tables-de-la-base.md:226, abonnements-formules.md:55 et 56, place-des-documents.md:20, commission-paiement-en-ligne.md:22.

## Questions

- Les « désignations de comptes » laissées ouvertes par W31 : colonne de `comptes`, table de la société, ou rien ? Aucune ligne ici tant que ce n'est pas tranché.
- Le seuil de signification d'un exercice (daté, en ajout seul, avec sa base et son calcul, methodes-du-cabinet.md:39) : une ligne de `reglages_cabinet` qui vise le dossier et la date de clôture (option recommandée, sans table de plus), ou sa propre table ?
- L'historique d'un dossier, lu par toute son équipe alors que le journal d'audit du cabinet reste au propriétaire (equipe-du-cabinet.md:52) : des lignes du journal d'audit du cabinet qui visent le dossier, que l'équipe lit (option recommandée, sans table de plus), ou une table à part ? Aucune table ne le tient aujourd'hui.
- `cabinets` en colonnes de `societes` (une table de moins) : à faire seulement si aucune société cliente ne lit la ligne de son cabinet dans `societes` ; à vérifier au lot qui écrit les politiques de lecture.
