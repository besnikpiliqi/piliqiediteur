# societes

- Niveau : Racine
- Partie : societe/identite
- Reprend : `database/migrations/0001_01_00_000000_create_societes_table.php`
- Rôle : une ligne par inscription d'un SIREN, entreprise ou cabinet d'expertise comptable ; toutes les données d'une société s'y rattachent.
- Règles : tables-de-la-base.md:33, tables-de-la-base.md:144, societe-et-etablissements.md:36, societe-et-etablissements.md:65, societe-et-etablissements.md:67, societe-et-etablissements.md:72, societe-et-etablissements.md:75, societe-et-etablissements.md:99, societe-et-etablissements.md:101, inscription-et-verification.md:18, inscription-et-verification.md:48, inscription-et-verification.md:60, inscription-et-verification.md:64, inscription-et-verification.md:68, inscription-et-verification.md:80, documents-de-vente.md:56, charges-et-tva.md:26, donnees-personnelles.md:49, donnees-personnelles.md:50, emails-audit-fichiers.md:111, vitesse-et-tables-de-totaux.md:96, declaration-de-tva.md:34
- Droits : modifier (code_activite, nomenclature_activite, raison_sociale, forme_juridique, forme_juridique_autre, societe_commerciale, categorie_juridique_insee, capital_social, capital_variable, en_liquidation, liquidateurs, immatriculation, numero_tva, numero_tgca, debut_activite_le, siege_adresse, siege_complement_adresse, siege_code_postal, siege_ville, representant_legal, mediateur_nom, mediateur_site, assurance_assureur, assurance_adresse, assurance_contrat, assurance_couverture, mois_fin_exercice, types_de_charge_habituels, statut, siren_pris_le, validee_le, close_le, motif_cloture, verification_conservee_jusqu_au, export_complet_livre_le, instruction_depart, instruction_depart_le, instruction_depart_par_id, instruction_depart_par_nom, jour_depot_ca3)
- Formulaire : jour_depot_ca3, raison_sociale, forme_juridique, forme_juridique_autre, societe_commerciale, capital_social, capital_variable, en_liquidation, liquidateurs, immatriculation, numero_tva, numero_tgca, siege_adresse, siege_complement_adresse, siege_code_postal, siege_ville, representant_legal, mediateur_nom, mediateur_site, assurance_assureur, assurance_adresse, assurance_contrat, assurance_couverture, mois_fin_exercice
- Conservation : jamais supprimée ; effacée, la ligne garde son SIREN, son type, son statut et ses dates, tout le reste se vide

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| siren | texte(9,9) | non | — | numéro SIREN ; seule la procédure de l'éditeur corrige un SIREN erroné ou usurpé |
| type | liste(entreprise, cabinet) | non | — | entreprise, ou cabinet d'expertise comptable ; choisi à l'inscription, définitif |
| statut | liste(active, suspendue, resiliee, revoquee) | non | active | état de la société ; la lecture seule vient de tout état autre que active |
| code_activite | texte(1,6) | oui | — | code d'activité de l'entreprise, tel que le répertoire Sirene le donne |
| nomenclature_activite | liste(naf_rev2, naf_2025) | oui | — | nomenclature de ce code |
| raison_sociale | texte(1,200) | oui | — | dénomination, ou nom de l'entrepreneur individuel |
| raison_sociale_cle | clé(raison_sociale) | oui | — | dénomination sans casse ni accents, pour la recherche |
| forme_juridique | liste(sarl, eurl, sas, sasu, sa, sca, se, snc, scs, sel, scp, scm, sci, gie, cooperative, association, indivision, epic, entrepreneur_individuel, autre) | oui | — | forme juridique ; elle ne change que les mentions d'identité des documents |
| forme_juridique_autre | texte(1,100) | oui | — | nom de la forme, quand elle est « autre » |
| societe_commerciale | booléen | oui | — | une forme « autre » est-elle une société commerciale, dont les documents portent le capital |
| categorie_juridique_insee | texte(4,4) | oui | — | catégorie juridique que donne le répertoire Sirene |
| capital_social | centimes(0,99999999999999) | oui | — | capital social |
| capital_variable | booléen | non | false | capital variable, imprimé après le capital |
| en_liquidation | booléen | non | false | mention « Société en liquidation », ou « En liquidation judiciaire » pour un entrepreneur individuel, imprimée après la dénomination |
| liquidateurs | texte(1,300) | oui | — | nom du ou des liquidateurs, imprimé après la mention |
| immatriculation | texte(1,100) | oui | — | registre et ville d'immatriculation |
| numero_tva | texte(13,13) | oui | — | numéro de TVA intracommunautaire |
| numero_tgca | texte(1,30) | oui | — | numéro d'identification TGCA, exigé avant la première vente d'un établissement de Saint-Martin |
| debut_activite_le | jour | oui | — | jour du début d'activité que donne le répertoire Sirene ; il ramène à l'année les plafonds de la première année |
| siege_adresse | texte(1,255) | oui | — | voie du siège, ou de l'entreprise pour un entrepreneur individuel |
| siege_complement_adresse | texte(1,255) | oui | — | complément de cette adresse |
| siege_code_postal | texte(1,10) | oui | — | code postal du siège |
| siege_ville | texte(1,100) | oui | — | ville du siège |
| representant_legal | texte(1,255) | oui | — | nom du représentant légal |
| mediateur_nom | texte(1,200) | oui | — | médiateur de la consommation, imprimé au pied d'un devis à un particulier |
| mediateur_site | texte(1,255) | oui | — | adresse du site du médiateur |
| assurance_assureur | texte(1,200) | oui | — | assureur de l'assurance professionnelle |
| assurance_adresse | texte(1,300) | oui | — | adresse de l'assureur |
| assurance_contrat | texte(1,100) | oui | — | numéro du contrat |
| assurance_couverture | texte(1,200) | oui | — | couverture géographique |
| mois_fin_exercice | petit(1,12) | non | 12 | mois de fin d'exercice ; après la première vente, seule la procédure de l'éditeur le change |
| types_de_charge_habituels | json | non | '["loyer","electricite"]'::jsonb | clés des types de charge de PILIQI que la société coche « habituels » |
| jour_depot_ca3 | petit(1,31) | oui | — | jour habituel de dépôt de la CA3, que la société lit dans son espace professionnel et saisit si elle le veut |
| essai_fini_le | jour | oui | — | dernier jour de l'essai gratuit, le quatorzième après la création, au calendrier du siège ; vide pour une société née de l'invitation d'un cabinet |
| siren_pris_le | instant | oui | — | instant où la société prend son SIREN : son premier paiement réussi, la demande du courrier par un cabinet, ou l'acceptation de l'invitation d'un cabinet ; vide pendant l'essai |
| validee_le | instant | oui | — | instant de la validation, qui ouvre les opérations commerciales |
| close_le | instant | oui | — | instant de la clôture d'une inscription jamais validée, qui libère le SIREN |
| motif_cloture | liste(delai_expire, depart, refus, type_errone) | oui | — | raison de cette clôture |
| verification_conservee_jusqu_au | instant | oui | — | terme de garde des preuves de la vérification, cinq ans après la fin de la relation |
| export_complet_livre_le | instant | oui | — | livraison de l'export complet de la société qui part |
| instruction_depart | liste(effacer_maintenant, garder_jusqu_aux_delais) | oui | — | choix du propriétaire après l'export complet ; vide vaut la garde jusqu'aux délais légaux |
| instruction_depart_le | instant | oui | — | instant de ce choix |
| instruction_depart_par_id | → users | oui | — | propriétaire qui a choisi |
| instruction_depart_par_nom | texte(1,255) | oui | — | son nom à cet instant |
| effacee_le | instant | oui | — | instant de l'effacement des données de la société, posé par la fonction unique des effacements |

- Unique : `societes_siren_unique` : (siren) où `siren_pris_le IS NOT NULL AND close_le IS NULL AND statut <> 'revoquee' AND effacee_le IS NULL`
- Clé : (id, instruction_depart_par_id) → users (societe_id, id)
- Contrôle : `societes_siren_forme` : `siren ~ '^[0-9]{9}$'` — neuf chiffres
- Contrôle : `societes_code_activite_et_nomenclature` : `(code_activite IS NULL) = (nomenclature_activite IS NULL)` — un code va avec sa nomenclature
- Contrôle : `societes_forme_autre_nommee` : `forme_juridique_autre IS NULL OR forme_juridique = 'autre'` — le nom libre ne sert qu'à la forme « autre »
- Contrôle : `societes_commerciale_d_une_forme_autre` : `societe_commerciale IS NULL OR forme_juridique = 'autre'` — les autres formes le disent d'elles-mêmes
- Contrôle : `societes_liquidateurs_en_liquidation` : `liquidateurs IS NULL OR en_liquidation` — pas de liquidateur sans liquidation
- Contrôle : `societes_numero_tva_forme` : `numero_tva IS NULL OR numero_tva ~ '^FR[0-9A-Z]{2}[0-9]{9}$'` — numéro français
- Contrôle : `societes_mediateur_entier` : `mediateur_site IS NULL OR mediateur_nom IS NOT NULL` — un site va avec un nom
- Contrôle : `societes_types_de_charge_habituels_liste` : `jsonb_typeof(types_de_charge_habituels) = 'array'` — une liste de clés
- Contrôle : `societes_essai_ou_siren_pris` : `essai_fini_le IS NOT NULL OR siren_pris_le IS NOT NULL` — une société commence par son essai ou naît d'une invitation
- Contrôle : `societes_validee_apres_le_siren` : `validee_le IS NULL OR siren_pris_le IS NOT NULL` — seule une société qui a pris son SIREN se valide
- Contrôle : `societes_cloture_entiere` : `(close_le IS NULL) = (motif_cloture IS NULL) AND (close_le IS NULL OR validee_le IS NULL)` — seule une inscription jamais validée se clôt, avec sa raison
- Contrôle : `societes_depart_apres_la_fin` : `(export_complet_livre_le IS NULL AND effacee_le IS NULL AND verification_conservee_jusqu_au IS NULL) OR close_le IS NOT NULL OR statut IN ('resiliee', 'revoquee')` — l'export complet, l'effacement et le terme de garde n'existent qu'après la fin de la relation
- Contrôle : `societes_instruction_depart_entiere` : `num_nonnulls(instruction_depart, instruction_depart_le, instruction_depart_par_id, instruction_depart_par_nom) IN (0, 4) AND (instruction_depart IS NULL OR export_complet_livre_le IS NOT NULL)` — le choix a son auteur et suit l'export complet
- Contrôle : `societes_effacee_apres_l_export` : `effacee_le IS NULL OR export_complet_livre_le IS NOT NULL OR close_le IS NOT NULL` — rien ne s'efface avant l'export complet, hors une inscription close
- Index : (siren, id) — recherche de l'éditeur et contrôle d'un code d'établissement déjà porté sous un SIREN, inscriptions closes, révoquées et effacées comprises
- Index : `societes_raison_sociale_trgm_idx` : (raison_sociale_cle) trigrammes — recherche d'une société par sa dénomination, espace de l'éditeur
- Index : (statut) — nombre de sociétés par état, statistiques de l'éditeur
- Index : (created_at, id) où `validee_le IS NULL AND close_le IS NULL` — tâche qui clôt les inscriptions sans code au bout de trente jours
- Index : (essai_fini_le, id) où `siren_pris_le IS NULL AND close_le IS NULL` — tâche de l'essai gratuit : e-mails, espace bloqué, clôture trente jours après sa fin
- Figé : toujours : type, essai_fini_le — le type d'activité et le terme de l'essai gratuit sont définitifs
- Figé : quand `siren_pris_le IS NOT NULL` : siren_pris_le — un SIREN pris ne se rend que par la clôture, la révocation ou l'effacement
- Figé : quand `validee_le IS NOT NULL` : validee_le — une validation ne se reprend pas
- Figé : quand `close_le IS NOT NULL` : close_le, motif_cloture, validee_le — une inscription close ne se rouvre pas
- Figé : quand `instruction_depart = 'effacer_maintenant'` : instruction_depart, instruction_depart_le, instruction_depart_par_id, instruction_depart_par_nom, export_complet_livre_le — l'instruction d'effacer est définitive
- Figé : quand `effacee_le IS NOT NULL` : toute la ligne — une société effacée ne se remplit plus
- Déclencheur : `societes_20_mois_fin_exercice` : refuse le changement de mois_fin_exercice dès qu'un établissement de la société a une vente, hors la procédure de l'éditeur qui écrit sa ligne de changements_fin_exercice dans la même transaction
- Déclencheur : `societes_20_codes_libres_au_siren_pris` : refuse de poser siren_pris_le tant qu'un code d'un établissement de la société est déjà porté par un établissement d'une autre inscription qui a pris ce SIREN, lu par `unicite_prise`
- Déclencheur : `societes_20_statut_dans_l_ordre` : refuse la sortie du statut revoquee, et celle du statut resiliee vers un autre que active (réactivation) ou revoquee, ou vers active une fois l'instruction « effacer_maintenant » donnée ; refuse tout changement du terme de garde et de l'instant de l'export complet une fois posés, hors leur vidage par la réactivation
- Déclencheur : `societes_20_effacement_apres_reception` : refuse de poser effacee_le sur l'instruction « effacer_maintenant » tant que la réception des factures qui suit la résiliation n'est pas finie (abonnements) ou que la connexion à la plateforme agréée n'est pas coupée (connexions_pdp)
