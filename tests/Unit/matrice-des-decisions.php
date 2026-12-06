<?php

/*
 * La matrice décision → test (lot de décisions 21 étendu, fin de l'étape 1
 * de la feuille de route de CLAUDE.md).
 *
 * « regles » : chaque règle que CLAUDE.md écrit, sous la partie qui la
 * porte (« puce » : le titre de la puce des décisions de l'éditeur, ou
 * « Protocole de rigueur », « Développement », « Produit »), ou que seul
 * le code applique (« Hors de CLAUDE.md » : décisions de la conversation
 * que l'éditeur n'a pas encore fait écrire dans CLAUDE.md, et décisions de
 * Claude de l'onglet « À faire vérifier par un professionnel » que
 * CLAUDE.md n'écrit pas), avec les tests qui la prouvent, chacun nommé
 * « chemin::méthode » pour un test PHPUnit, « chemin › nom » pour un test
 * Pest.
 *
 * « decisions » : chaque décision de l'éditeur, par le fichier de notes qui
 * la porte (page d'arbitrages du 09/10/2026 ; séries 4, 5, 6 et 8 ;
 * décisions du 19/10/2026 sur la vérification par courrier et l'espace des
 * cabinets ; réponses du 24/10/2026 sur la relecture du lot V2, les
 * cabinets et les types d'activité ; réponses du 25/10/2026 des lots T2,
 * T3 et PU ; décision du 01/11/2026 sur l'expert-comptable de la société ;
 * réponses du 26/10/2026 sur deux règles d'écran et du 01/11/2026 sur le
 * client comptoir ; directives et décisions de la conversation réunies
 * dans historique/DIRECTIVES.md ; série 9 ; décisions de Claude de
 * l'onglet « À faire vérifier par un professionnel » du document de
 * pilotage, appliquées sans attendre, D76), avec les règles qui la font
 * vivre (« regles »), ou la raison pour laquelle aucun test ne la porte :
 * « hors_logiciel » (une façon de travailler, que suivent le protocole de
 * rigueur, la CI et les relectures), « remplacee » (par la décision qui la
 * remplace), « a_venir » (une étape de la feuille de route qui n'est pas
 * faite), « explication » (une réponse donnée à l'éditeur, qui ne décide
 * rien). Une décision remplacée en partie porte « remplacee » et ses
 * « regles », celles de la part qui tient. Une décision qui tient, ou la
 * part d'une décision qui tient, que le code contredit porte
 * « a_trancher » : la question proposée à l'éditeur et ce que le code fait
 * en attendant sa réponse. Une décision de Claude de l'onglet ne porte
 * jamais « a_trancher » (D76 : rien n'attend) : quand le code la
 * contredit, elle porte « a_venir », avec le lot qui corrigera le code ;
 * appliquée en partie, elle porte ses « regles », celles de la part faite,
 * et « a_venir », l'étape ou le lot de ce qui reste. Si la colonne
 * « Réponse du professionnel » de l'onglet est remplie, la réponse prime
 * (D76) : la décision change alors dans la matrice et dans le code, au
 * lot qui l'applique.
 *
 * MatriceDesDecisionsTest échoue si une partie de CLAUDE.md n'a aucune
 * règle, si une règle ne nomme aucun test ou nomme un test qui n'existe
 * pas, ou si une décision ne renvoie à aucune règle connue sans dire
 * pourquoi. Chaque lot qui ajoute ou change une décision tient cette
 * matrice à jour dans le même commit.
 */

return [
    'regles' => [
        // Protocole de rigueur.
        'protocole.modeles-isoles' => [
            'puce' => 'Protocole de rigueur',
            'regle' => 'Tout modèle de données d\'un magasin utilise BelongsToMagasin et tout modèle propre à une société BelongsToSociete ; sans contexte, la lecture échoue fermée.',
            'tests' => [
                'tests/Feature/Tenancy/TenantIsolationTest.php::test_chaque_modele_de_magasin_est_liste_ici',
                'tests/Feature/Tenancy/IsolationDesSocietesTest.php::test_chaque_modele_de_societe_est_liste_ici',
                'tests/Feature/Cabinets/IsolationDesCabinetsTest.php::test_chaque_modele_d_un_cabinet_ou_d_un_lien_est_isole_par_sa_societe',
                'tests/Feature/Tenancy/TenantIsolationTest.php::test_magasin_id_est_toujours_force_par_le_contexte_actif',
                'tests/Feature/Tenancy/TenantIsolationTest.php::test_acces_sans_contexte_tenant_echoue_fermee',
                'tests/Feature/Tenancy/IsolationDesSocietesTest.php::test_societe_scope_echoue_ferme_sans_contexte',
            ],
        ],
        'protocole.lectures-hors-du-scope-filtrees' => [
            'puce' => 'Protocole de rigueur',
            'regle' => 'Toute requête qui contourne MagasinScope ou SocieteScope (retrait du scope, job, tâche planifiée, route hors panneau) filtre explicitement par magasin ou par société.',
            'tests' => [
                'tests/Feature/Tenancy/TenantIsolationTest.php::test_retirer_explicitement_magasin_scope_lit_tous_les_magasins_sans_contexte',
                'tests/Feature/Cabinets/IsolationDesCabinetsTest.php::test_les_lectures_hors_du_client_courant_filtrent_par_cabinet_et_ne_lisent_que_leurs_colonnes',
                'tests/Feature/Facturation/EnvoyerDocumentJobTest.php::test_le_job_envoie_dans_le_magasin_de_l_envoi_quel_que_soit_le_contexte',
                'tests/Feature/Facturation/EnvoyerDocumentJobTest.php::test_un_job_qui_designe_l_envoi_d_un_autre_magasin_ne_l_envoie_pas',
                'tests/Feature/Calendrier/IsolationDesCalendriersTest.php::test_un_passage_horaire_ne_clot_que_les_magasins_dont_le_minuit_est_passe',
                'tests/Feature/Calendrier/IsolationDesCalendriersTest.php::test_le_calendrier_d_un_document_est_celui_de_son_magasin_et_jamais_celui_du_contexte',
            ],
        ],
        'protocole.unicites-limitees' => [
            'puce' => 'Protocole de rigueur',
            'regle' => 'Toute règle unique ou exists est limitée au magasin ou à la société, sauf les unicités voulues dans tout le logiciel (SIREN, SIRET réservé, identifiant de connexion, adresse de connexion d\'un propriétaire), qu\'aucun écran ni aucun message ne révèle à un tiers.',
            'tests' => [
                'tests/Feature/Facturation/ActionsUniquesTest.php::test_les_jetons_sont_isoles_par_magasin',
                'tests/Feature/Tenancy/IsolationDesSocietesTest.php::test_un_identifiant_de_magasin_d_une_autre_societe_force_dans_un_formulaire_est_refuse',
                'tests/Feature/Tenancy/IsolationDesSocietesTest.php::test_la_garde_du_siren_ne_lit_d_une_autre_societe_qu_un_booleen',
                'tests/Feature/Societe/InscriptionSocieteTest.php::test_un_siren_deja_pris_est_refuse_par_le_seul_message_qui_ne_revele_rien',
                'tests/Feature/Societe/IdentifiantsTest.php::test_deux_comptes_n_ont_jamais_le_meme_identifiant_meme_dans_deux_societes',
                'tests/Feature/Societe/IdentifiantsTest.php::test_un_jeton_de_creation_rejoue_par_un_autre_auteur_ne_revele_rien',
            ],
        ],
        'protocole.cles-composees' => [
            'puce' => 'Protocole de rigueur',
            'regle' => 'En base, toute référence d\'une table d\'un magasin vers une autre table d\'un magasin est une clé composée (magasin_id, …) vers une unicité (magasin_id, id) ; vers une fiche de sa société (un fournisseur), une clé composée (societe_id, …) vers une unicité (societe_id, id).',
            'tests' => [
                'tests/Feature/Tenancy/ReferencesEntreMagasinsEnBaseTest.php::test_toute_reference_entre_deux_tables_d_un_magasin_est_une_cle_composee',
                'tests/Feature/Tenancy/ReferencesEntreMagasinsEnBaseTest.php::test_la_base_refuse_qu_une_ligne_designe_une_ligne_d_un_autre_magasin',
                'tests/Feature/Tenancy/ReferencesVersLaSocieteEnBaseTest.php::test_toute_reference_d_une_table_d_un_magasin_vers_une_fiche_de_societe_est_une_cle_composee',
                'tests/Feature/Tenancy/ReferencesVersLaSocieteEnBaseTest.php::test_toute_reference_d_une_fiche_de_societe_vers_un_magasin_est_une_cle_composee',
                'tests/Feature/Contacts/FournisseursDeLaSocieteTest.php::test_la_base_refuse_qu_un_achat_ou_un_produit_vise_le_fournisseur_d_une_autre_societe',
            ],
        ],
        'protocole.fiche-relue-dans-le-magasin-actif' => [
            'puce' => 'Protocole de rigueur',
            'regle' => 'Une action qui reçoit une fiche déjà chargée la relit avant toute écriture : un client ou un produit dans le magasin actif, un fournisseur dans la société du magasin actif.',
            'tests' => [
                'tests/Feature/Tenancy/TenantIsolationTest.php::test_le_client_d_un_autre_magasin_deja_charge_est_refuse_sans_rien_ecrire',
                'tests/Feature/Contacts/FournisseursDeLaSocieteTest.php::test_le_fournisseur_d_une_autre_societe_deja_charge_est_refuse_sans_rien_ecrire',
                'tests/Feature/Tenancy/TenantIsolationTest.php::test_la_caisse_l_encaissement_et_l_avoir_refusent_le_client_d_un_autre_magasin',
                'tests/Feature/Facturation/LignesUniquesTest.php::test_un_produit_d_un_autre_magasin_n_est_jamais_compare_ni_vendu',
                'tests/Feature/Contacts/EnregistrerUneFicheSansRienChangerTest.php::test_un_client_enregistre_sans_rien_changer_ou_avec_une_correction_deja_faite_ne_s_ecrit_pas',
                'tests/Feature/Contacts/EnregistrerUneFicheSansRienChangerTest.php::test_un_produit_enregistre_sans_rien_changer_ou_avec_une_correction_deja_faite_ne_s_ecrit_pas',
            ],
        ],
        'protocole.code-complet' => [
            'puce' => 'Protocole de rigueur',
            'regle' => 'Jamais de raccourci : aucun commentaire du code ne laisse une marque de travail à finir, une ligne de points de suspension ni un « reste inchangé » à la place du code.',
            'tests' => [
                'tests/Feature/OutillageTest.php::test_aucun_commentaire_du_code_ne_laisse_un_raccourci',
            ],
        ],
        'protocole.suite-complete-sans-test-saute' => [
            'puce' => 'Protocole de rigueur',
            'regle' => 'La suite complète passe sur PostgreSQL au code de sortie 0 ; aucun test ne se saute hors d\'une raison permise, et la CI échoue sur un test sauté.',
            'tests' => [
                'tests/Feature/Qualite/TestsSautesTest.php::test_un_test_ne_se_saute_que_pour_une_raison_permise',
                'tests/Feature/Qualite/TestsSautesTest.php::test_un_test_saute_a_revoir_fait_echouer_la_regle',
                'tests/Feature/Qualite/TestsSautesTest.php::test_le_resume_de_la_ci_compte_les_tests_et_echoue_sur_un_test_saute',
                'tests/Feature/OutillageTest.php::test_aucun_commentaire_des_tests_n_avale_une_fonction',
            ],
        ],

        // Développement : toujours repartir de zéro.
        'developpement.une-migration-de-creation-par-table' => [
            'puce' => 'Développement',
            'regle' => 'Chaque table est définie par une seule migration de création qui contient son schéma final ; aucune migration n\'ajoute, ne renomme ni ne retire une colonne d\'une autre table, et la base se recrée par migrate:fresh.',
            'tests' => [
                'tests/Unit/MigrationsDeCreationTest.php::test_chaque_table_est_definie_par_sa_seule_migration_de_creation',
                'tests/Unit/MigrationsDeCreationTest.php::test_la_regle_refuse_une_migration_qui_change_une_table_d_une_autre',
                'tests/Feature/RetourArriereDesMigrationsTest.php::test_toutes_les_migrations_se_defont_une_par_une_puis_se_rejouent',
            ],
        ],
        'developpement.aucune-donnee-reelle' => [
            'puce' => 'Développement',
            'regle' => 'Aucune donnée réelle n\'existe : les seules données semées sont celles du semis, toutes fictives (SIREN fictifs, adresses sur le domaine réservé exemple.test), qui ne se sèment qu\'en développement local et dans les tests, jamais en production (décision de l\'éditeur du 13/11/2026, lot SEED).',
            'tests' => [
                'tests/Feature/DatabaseSeederTest.php::test_le_semis_est_refuse_en_production_sans_rien_ecrire',
                'tests/Feature/SemisCompletTest.php::test_le_semis_complet_remplit_toute_la_base_et_tous_les_cas',
            ],
        ],
        'developpement.commentaires-devenus-inutiles-supprimes' => [
            'puce' => 'Développement',
            'regle' => 'Les commentaires devenus inutiles sont supprimés : aucun texte du code, des migrations ni des vues ne garde une formule que la conception de la société a retirée (« Super Admin », « un seul magasin », « magasin principal », « écran de sélection », « seul le propriétaire coche »), même coupée en fin de ligne.',
            'tests' => [
                'tests/Feature/OutillageTest.php::test_aucun_texte_du_code_ne_garde_une_formule_retiree_meme_coupee_en_fin_de_ligne',
            ],
        ],

        // Produit.
        'produit.adresse-d-une-fiche-de-magasin-illisible' => [
            'puce' => 'Produit',
            'regle' => 'L\'adresse d\'une fiche de magasin de l\'espace de la société qui ne porte pas un identifiant lisible répond 404, jamais 500, sans interroger la base.',
            'tests' => [
                'tests/Feature/Societe/MagasinResourceTest.php::test_l_adresse_d_une_fiche_de_magasin_qui_ne_porte_pas_un_identifiant_repond_404',
            ],
        ],
        'produit.magasins-isoles' => [
            'puce' => 'Produit',
            'regle' => 'Dans une société, chaque magasin est strictement isolé : aucun client, produit, service, document, stock, caisse ni réglage local n\'est partagé ni mélangé entre magasins ; seuls les fournisseurs sont ceux de la société, et aucun magasin ne voit les achats d\'un autre chez eux.',
            'tests' => [
                'tests/Feature/Tenancy/TenantIsolationTest.php::test_un_magasin_ne_voit_pas_les_enregistrements_dun_autre',
                'tests/Feature/Tenancy/TenantIsolationTest.php::test_une_fiche_archivee_d_un_autre_magasin_reste_invisible',
                'tests/Feature/Contacts/FournisseursDeLaSocieteTest.php::test_le_fournisseur_archive_d_une_autre_societe_ne_se_lit_pas_par_la_relation',
                'tests/Feature/Tenancy/TenantIsolationTest.php::test_un_magasin_de_la_meme_societe_ne_fait_pas_d_avoir_sur_une_vente_d_un_autre',
                'tests/Feature/Tenancy/TenantIsolationTest.php::test_un_magasin_de_la_meme_societe_n_encaisse_pas_une_vente_d_un_autre',
                'tests/Feature/Tenancy/TenantIsolationTest.php::test_un_magasin_de_la_meme_societe_ne_justifie_pas_une_vente_d_un_autre',
                'tests/Feature/Tenancy/TenantIsolationTest.php::test_un_magasin_de_la_meme_societe_ne_corrige_pas_la_fiche_d_un_autre',
                'tests/Feature/Tenancy/TenantIsolationTest.php::test_l_url_d_un_enregistrement_d_un_autre_magasin_repond_404',
                'tests/Feature/Tenancy/IsolationDesSocietesTest.php::test_les_clients_produits_documents_et_stock_d_un_magasin_restent_invisibles_dans_l_autre',
                'tests/Feature/Tenancy/IsolationDesSocietesTest.php::test_l_url_d_un_enregistrement_d_un_autre_magasin_de_la_societe_repond_404_meme_pour_un_compte_autorise_dans_les_deux',
                'tests/Browser/IsolationTest.php › le vendeur d’un magasin qui tape l’adresse d’un autre magasin de sa société reçoit la page introuvable',
            ],
        ],
        'produit.societes-isolees' => [
            'puce' => 'Produit',
            'regle' => 'Chaque société est strictement isolée des autres : rien n\'est partagé ni copié d\'une société à une autre.',
            'tests' => [
                'tests/Feature/Tenancy/IsolationDesSocietesTest.php::test_une_societe_ne_lit_ni_le_journal_d_audit_ni_les_verifications_ni_les_demandes_d_une_autre',
                'tests/Feature/Tenancy/IsolationDesSocietesTest.php::test_l_espace_d_une_autre_societe_repond_404',
                'tests/Feature/Tenancy/IsolationDesSocietesTest.php::test_le_proprietaire_d_une_societe_n_ouvre_aucun_magasin_d_une_autre',
                'tests/Feature/Tenancy/IsolationDesSocietesTest.php::test_la_base_refuse_de_rattacher_une_ligne_de_societe_au_magasin_d_une_autre_societe',
                'tests/Feature/Tenancy/IsolationDesSocietesTest.php::test_la_base_refuse_d_affecter_un_compte_au_magasin_d_une_autre_societe',
                'tests/Feature/Tenancy/IsolationDesSocietesTest.php::test_les_autorisations_de_societe_ne_valent_jamais_hors_de_sa_societe',
                'tests/Feature/Tenancy/IsolationDesSocietesTest.php::test_run_as_d_un_magasin_d_une_autre_societe_est_refuse_dans_un_contexte_de_societe',
                'tests/Feature/Tenancy/IsolationDesSocietesTest.php::test_le_type_d_une_societe_ne_change_rien_dans_une_autre',
                'tests/Browser/IsolationTest.php › le propriétaire d’une société qui tape l’adresse d’une facture ou de l’espace d’une autre société reçoit la page introuvable',
            ],
        ],
        'produit.lectures-hors-du-magasin-permises' => [
            'puce' => 'Produit',
            'regle' => 'Les seules lectures hors du magasin ou de la société courants sont celles que CLAUDE.md liste, explicites, filtrées, limitées aux champs nécessaires et testées.',
            'tests' => [
                'tests/Feature/Tenancy/IsolationDesSocietesTest.php::test_aucune_somme_d_une_autre_societe_n_entre_dans_les_factures_a_encaisser',
                'tests/Feature/Tenancy/IsolationDesSocietesTest.php::test_aucune_caisse_d_une_autre_societe_n_entre_dans_les_caisses_de_la_societe',
                'tests/Feature/Tenancy/IsolationDesSocietesTest.php::test_la_lecture_de_la_premiere_vente_ne_compte_que_les_magasins_de_la_societe',
                'tests/Feature/Tenancy/IsolationDesSocietesTest.php::test_la_connexion_ne_lit_d_un_identifiant_que_le_compte_qu_il_designe',
                'tests/Feature/Tenancy/IsolationDesSocietesTest.php::test_la_page_du_lien_de_transmission_ne_lit_que_la_demande_qu_il_designe',
                'tests/Feature/Tenancy/IsolationDesSocietesTest.php::test_le_tableau_de_bord_de_la_societe_ne_rend_l_adresse_d_aucun_magasin_designe_par_le_navigateur',
                'tests/Feature/Tenancy/IsolationDesSocietesTest.php::test_un_code_ne_valide_que_la_societe_de_son_courrier',
                'tests/Feature/Tenancy/IsolationDesSocietesTest.php::test_un_code_de_procedure_ne_vaut_que_pour_la_societe_de_son_courrier',
                'tests/Feature/Cabinets/IsolationDesCabinetsTest.php::test_les_lectures_des_declarations_d_un_siren_ne_lisent_que_leur_identifiant_et_leur_societe',
                'tests/Feature/Cabinets/IsolationDesCabinetsTest.php::test_la_page_du_lien_ne_lit_que_le_compte_sa_societe_et_sa_declaration',
                'tests/Feature/Cabinets/IsolationDesCabinetsTest.php::test_la_connexion_et_le_nom_fige_d_un_expert_comptable_ne_lisent_que_la_declaration_de_sa_societe',
                'tests/Feature/Cabinets/IsolationDesCabinetsTest.php::test_les_liens_actifs_d_un_cabinet_ne_lisent_du_client_que_son_siren_et_sa_denomination',
                'tests/Feature/Calendrier/IsolationDesCalendriersTest.php::test_les_caisses_de_la_societe_ne_lisent_que_les_magasins_de_la_portee_quel_que_soit_leur_fuseau',
            ],
        ],
        'produit.cabinets-isoles' => [
            'puce' => 'Produit',
            'regle' => 'Les comptes d\'un cabinet appartiennent au cabinet et n\'entrent chez un client que par le lien de leur cabinet ; aucune donnée d\'un client n\'est visible d\'un autre client.',
            'tests' => [
                'tests/Feature/Cabinets/IsolationDesCabinetsTest.php::test_aucune_donnee_d_un_client_n_est_visible_depuis_un_autre_client',
                'tests/Feature/Cabinets/IsolationDesCabinetsTest.php::test_le_proprietaire_du_cabinet_voit_tous_ses_clients_et_jamais_ceux_d_un_autre_cabinet',
                'tests/Feature/Cabinets/IsolationDesCabinetsTest.php::test_une_action_forgee_du_cabinet_sur_un_client_non_lie_est_refusee',
                'tests/Feature/Cabinets/IsolationDesCabinetsTest.php::test_une_requete_livewire_forgee_de_la_fiche_d_un_client_ne_rend_l_adresse_d_aucun_autre_magasin',
                'tests/Feature/Cabinets/IsolationDesCabinetsTest.php::test_un_compte_retire_d_un_cabinet_n_a_aucun_lien_ni_droit_meme_avec_un_client_encore_confie',
                'tests/Browser/IsolationTest.php › le collaborateur d’un cabinet qui tape l’adresse du magasin d’une société qui n’est pas son client reçoit la page introuvable',
            ],
        ],
        'produit.une-personne-deux-comptes' => [
            'puce' => 'Produit',
            'regle' => 'Une personne qui travaille dans deux magasins a deux comptes et ne voit dans chacun que ce qu\'elle y a fait.',
            'tests' => [
                'tests/Feature/Tenancy/IsolationDesSocietesTest.php::test_une_personne_de_deux_magasins_a_deux_comptes_et_ne_voit_dans_chacun_que_ce_qu_il_y_a_fait',
            ],
        ],
        'produit.inscriptions-du-meme-siren-isolees' => [
            'puce' => 'Produit',
            'regle' => 'Pour un même SIREN, une inscription close et la nouvelle ne voient rien l\'une de l\'autre ; seule l\'existence d\'une autre inscription se lit, sans son identité.',
            'tests' => [
                'tests/Feature/Tenancy/IsolationDesSocietesTest.php::test_aucun_reglage_d_une_inscription_close_du_meme_siren_n_est_lu_ni_revele',
                'tests/Feature/Tenancy/IsolationDesSocietesTest.php::test_une_inscription_close_et_la_nouvelle_du_meme_siren_ne_voient_rien_l_une_de_l_autre',
                'tests/Feature/Tenancy/IsolationDesSocietesTest.php::test_la_cloture_d_une_inscription_ne_retire_que_l_adresse_de_son_proprietaire',
                'tests/Feature/Tenancy/IsolationDesSocietesTest.php::test_la_cloture_d_une_inscription_n_annule_que_les_transmissions_de_sa_societe',
            ],
        ],

        // Outillage.
        'outillage.postgresql-seul' => [
            'puce' => 'Outillage',
            'regle' => 'PostgreSQL 18 est le seul moteur et la seule version, en production, en développement et pour les tests, en UTF8 avec la collation déterministe C.UTF-8.',
            'tests' => [
                'tests/Feature/OutillageTest.php::test_postgresql_est_le_seul_moteur_de_la_base',
                'tests/Feature/OutillageTest.php::test_une_ancienne_base_sqlite_ne_s_ouvre_ni_pour_les_migrations_ni_pour_le_diagnostic_ni_pour_l_application',
                'tests/Feature/OutillageTest.php::test_la_base_trie_les_textes_dans_l_ordre_binaire',
                'tests/Feature/OutillageTest.php::test_piliqi_ne_vise_que_php_8_5_et_postgresql_18_dans_composer_et_dans_la_ci',
            ],
        ],
        'outillage.php-et-postgresql-dernieres-versions' => [
            'puce' => 'Outillage',
            'regle' => 'PILIQI ne vise que les dernières versions, PHP 8.5 et PostgreSQL 18, en développement, en test, en CI et en production : composer.json, son verrou et celui de Psalm n\'acceptent que PHP 8.5, la suite complète de la CI ne passe que sur une seule combinaison, PHP 8.5 et PostgreSQL 18, et chaque tâche de la CI, comme l\'audit quotidien, installe PHP 8.5 et lance l\'image postgres:18.',
            'tests' => [
                'tests/Feature/OutillageTest.php::test_piliqi_ne_vise_que_php_8_5_et_postgresql_18_dans_composer_et_dans_la_ci',
                'tests/Feature/OutillageTest.php::test_le_controle_des_versions_de_la_ci_reconnait_chaque_ecart',
            ],
        ],
        'outillage.aucun-paquet-inutilise' => [
            'puce' => 'Outillage',
            'regle' => 'Aucun paquet inutilisé : un paquet retiré n\'expose ni route ni commande, et rien de ce que lisent les agents ne renvoie à un outil absent.',
            'tests' => [
                'tests/Feature/OutillageTest.php::test_aucune_route_d_un_paquet_retire_n_est_exposee',
                'tests/Feature/OutillageTest.php::test_aucune_commande_d_un_paquet_retire_n_est_proposee',
                'tests/Feature/OutillageTest.php::test_les_consignes_des_agents_ne_renvoient_a_aucun_outil_absent',
                'tests/Feature/OutillageTest.php::test_aucun_skill_d_un_paquet_absent_n_est_propose_aux_agents',
            ],
        ],
        'outillage.instants-en-utc' => [
            'puce' => 'Outillage',
            'regle' => 'Les instants s\'enregistrent, se comparent et se calculent en UTC, fuseau de l\'application et de la session PostgreSQL, sans aucune heure par défaut en base ; les migrations fixent le fuseau par défaut de la base à UTC, que contrôle caisse:diagnostiquer.',
            'tests' => [
                'tests/Feature/Calendrier/HorodatageEnUtcTest.php::test_la_session_postgresql_est_en_utc',
                'tests/Feature/Calendrier/HorodatageEnUtcTest.php::test_l_application_refuse_un_fuseau_autre_que_utc',
                'tests/Feature/Calendrier/HorodatageEnUtcTest.php::test_un_instant_s_ecrit_en_utc_quel_que_soit_le_fuseau_de_la_date_donnee',
                'tests/Feature/Calendrier/HorodatageEnUtcTest.php::test_les_colonnes_d_horodatage_ont_leur_cast_et_aucune_valeur_par_defaut',
                'tests/Feature/Calendrier/FuseauParDefautDeLaBaseTest.php::test_les_migrations_fixent_a_utc_le_fuseau_par_defaut_de_la_base',
                'tests/Feature/CaisseSecurisee/CommandesModuleFiscalTest.php::test_diagnostiquer_echoue_quand_le_fuseau_par_defaut_de_la_base_n_est_pas_utc',
                'tests/Feature/CaisseSecurisee/CommandesModuleFiscalTest.php::test_diagnostiquer_echoue_quand_le_fuseau_de_l_application_n_est_pas_utc',
            ],
        ],
        'outillage.seul-le-calendrier-connait-un-fuseau' => [
            'puce' => 'Outillage',
            'regle' => 'Un jour est une date « AAAA-MM-JJ » de son calendrier ; seule la classe Calendrier connaît un fuseau et donne le jour, l\'année, minuit, les décalages en jours (la même heure murale n jours plus tard) et l\'affichage, et un jour s\'affiche tel quel.',
            'tests' => [
                'tests/Unit/CalendrierTest.php::test_un_decalage_en_jours_garde_l_heure_de_paris_a_travers_un_changement_d_heure',
                'tests/Unit/CalendrierTest.php::test_un_decalage_en_jours_outre_mer_garde_l_heure_locale',
                'tests/Feature/Calendrier/HeureRepeteeTest.php::test_un_code_de_courrier_expire_trente_jours_apres_son_envoi_a_la_meme_heure_de_paris',
                'tests/Feature/Calendrier/ReglesDuCalendrierTest.php::test_seul_le_calendrier_connait_un_fuseau_et_met_les_dates_en_forme',
                'tests/Feature/Calendrier/ReglesDuCalendrierTest.php::test_aucune_requete_n_extrait_une_date_en_sql_ni_ne_compare_par_where_date',
                'tests/Feature/Calendrier/ReglesDuCalendrierTest.php::test_les_colonnes_de_date_ont_les_casts_du_calendrier_et_aucune_heure_par_defaut',
                'tests/Feature/Calendrier/HorodatageEnUtcTest.php::test_un_jour_civil_s_ecrit_et_se_relit_tel_quel_et_refuse_un_objet_date',
                'tests/Feature/Calendrier/HorodatageEnUtcTest.php::test_un_jour_s_affiche_tel_quel_dans_le_panneau_d_un_magasin_de_la_martinique',
            ],
        ],
        'outillage.heure-locale-du-territoire' => [
            'puce' => 'Outillage',
            'regle' => 'Chaque magasin suit l\'heure locale de son territoire (métropole et Corse à l\'heure de Paris, chaque territoire d\'outre-mer à la sienne) ; la société, ses e-mails, le journal d\'audit et les tâches techniques suivent l\'heure de Paris ; une page de plusieurs calendriers nomme toute heure qui n\'est pas celle de Paris.',
            'tests' => [
                'tests/Feature/Calendrier/HeureLocaleTest.php::test_un_magasin_de_la_martinique_vend_a_20_heures_au_jour_local_et_cloture_a_minuit_local',
                'tests/Feature/Calendrier/HeureLocaleTest.php::test_une_societe_avec_un_magasin_a_paris_et_un_en_guadeloupe_suit_deux_calendriers',
                'tests/Feature/Calendrier/NuitDeParisTest.php::test_une_vente_apres_minuit_a_paris_appartient_a_la_journee_de_paris',
                'tests/Feature/Calendrier/NuitDeParisTest.php::test_le_pied_des_e_mails_porte_l_annee_de_paris',
                'tests/Feature/Calendrier/HeuresDeLaSocieteTest.php::test_les_heures_de_la_societe_restent_a_l_heure_de_paris_et_celles_d_un_magasin_d_outre_mer_sont_nommees',
                'tests/Feature/Calendrier/HorodatageEnUtcTest.php::test_le_panneau_d_un_magasin_d_outre_mer_affiche_ses_instants_a_son_heure',
            ],
        ],
        'outillage.heure-repetee' => [
            'puce' => 'Outillage',
            'regle' => 'Le journal des événements et le journal d\'audit ajoutent « (heure d\'été) » ou « (heure d\'hiver) » à une heure répétée au passage à l\'heure d\'hiver, et aucun autre affichage ne le fait.',
            'tests' => [
                'tests/Feature/Calendrier/HeureRepeteeTest.php::test_le_journal_des_evenements_dit_l_heure_d_ete_ou_d_hiver_pendant_l_heure_repetee',
                'tests/Feature/Calendrier/HeureRepeteeTest.php::test_les_releves_et_les_journaux_se_trient_dans_l_ordre_reel_des_deux_passages',
            ],
        ],
        'outillage.planificateur' => [
            'puce' => 'Outillage',
            'regle' => 'Le planificateur suit l\'heure de Paris, sans tâche quotidienne entre 2 h et 3 h, et les tâches du calendrier des magasins passent toutes les heures et ne traitent que ce que le calendrier de chaque magasin rend dû.',
            'tests' => [
                'tests/Feature/Calendrier/PlanificateurTest.php::test_aucune_tache_quotidienne_n_est_planifiee_entre_2_et_3_heures',
                'tests/Feature/Calendrier/PlanificateurTest.php::test_les_taches_quotidiennes_et_mensuelles_partent_a_l_heure_de_paris_en_ete_en_hiver_et_les_jours_de_changement_d_heure',
                'tests/Feature/Calendrier/PlanificateurTest.php::test_chaque_minuit_local_tombe_sur_un_passage_horaire',
                'tests/Feature/Calendrier/PlanificateurTest.php::test_les_taches_du_calendrier_des_magasins_ne_se_chevauchent_pas',
                'tests/Feature/Calendrier/IsolationDesCalendriersTest.php::test_un_passage_horaire_sans_journee_due_ne_verrouille_aucun_registre',
            ],
        ],
        'outillage.tests-sans-hasard-ni-heure-reelle' => [
            'puce' => 'Outillage',
            'regle' => 'Aucun test ne dépend du hasard ni de la date ou de l\'heure réelles : Faker est semé par test, toute heure écrite porte son fuseau, toute attente liée au calendrier fige le temps.',
            'tests' => [
                'tests/Feature/OutillageTest.php::test_faker_est_seme_par_test_et_redonne_les_memes_valeurs_a_chaque_execution',
                'tests/Feature/OutillageTest.php::test_str_random_est_seme_par_test_et_redonne_les_memes_chaines_a_chaque_execution',
                'tests/Feature/Calendrier/ReglesDuCalendrierTest.php::test_les_tests_donnent_le_fuseau_de_chaque_heure_ecrite',
                'tests/Feature/Calendrier/ReglesDuCalendrierTest.php::test_aucun_test_ne_voyage_en_jours_ni_ne_part_de_l_heure_reelle',
                'tests/Feature/Calendrier/ReglesDuCalendrierTest.php::test_un_voyage_dans_le_temps_exige_une_horloge_figee',
                'tests/Feature/Calendrier/ReglesDuCalendrierTest.php::test_les_tests_lisent_le_jour_et_le_fuseau_par_le_calendrier',
            ],
        ],
        'outillage.horloge-du-serveur' => [
            'puce' => 'Outillage',
            'regle' => 'Chaque serveur qui écrit au registre fiscal est à l\'heure exacte, contrôlée par caisse:diagnostiquer, qui contrôle aussi gd, qpdf (11 ou plus) et l\'antivirus.',
            'tests' => [
                'tests/Feature/CaisseSecurisee/CommandesModuleFiscalTest.php::test_le_diagnostic_controle_l_horloge_du_serveur_sur_celle_du_serveur_de_base',
                'tests/Feature/CaisseSecurisee/CommandesModuleFiscalTest.php::test_le_diagnostic_controle_gd_qpdf_et_l_antivirus',
                'tests/Feature/CaisseSecurisee/CommandesModuleFiscalTest.php::test_le_diagnostic_exige_qpdf_11_ou_plus',
                'tests/Feature/CaisseSecurisee/CommandesModuleFiscalTest.php::test_le_diagnostic_echoue_avec_l_antivirus_factice_en_production_ou_sans_qpdf',
                'tests/Feature/Demonstration/ConstructionDesModelesTest.php::test_une_construction_sans_qpdf_s_arrete_d_entree_en_disant_quoi_ecrire',
                'tests/Feature/DatabaseSeederTest.php::test_le_semis_est_refuse_sans_qpdf_en_disant_quoi_ecrire_sans_rien_ecrire',
            ],
        ],
        'outillage.poste-windows' => [
            'puce' => 'Outillage',
            'regle' => 'Le poste de l\'éditeur est sous Windows (XAMPP) : aucun code ni aucune commande n\'y exige un programme Unix (cp, sh), la recopie des fichiers d\'un modèle de démonstration se fait en PHP (le clone de fichiers de Linux n\'est qu\'une optimisation, un lien symbolique dans un modèle la refuse), qpdf absent se dit d\'entrée avec QPDF_BINAIRE à écrire (construction d\'un modèle, semis, diagnostic), et la ligne de commande se lit comme Laravel la lit (--env=demonstration avant ou après le nom de la commande ; key:generate, caisse:generer-cle, journal-audit:epingler-la-cle et demonstration:generer-cle démarrent avant la base sentinelle).',
            'tests' => [
                'tests/Feature/Demonstration/CopieDesFichiersDuModeleTest.php::test_sans_cp_la_copie_se_fait_en_php_avec_les_memes_fichiers',
                'tests/Feature/Demonstration/CopieDesFichiersDuModeleTest.php::test_un_lien_symbolique_dans_le_modele_est_refuse_avant_toute_copie',
                'tests/Feature/Demonstration/CopieDesFichiersDuModeleTest.php::test_un_dossier_de_modele_qui_est_un_lien_symbolique_est_refuse',
                'tests/Feature/Demonstration/ConstructionDesModelesTest.php::test_une_construction_sans_qpdf_s_arrete_d_entree_en_disant_quoi_ecrire',
                'tests/Feature/DatabaseSeederTest.php::test_le_semis_est_refuse_sans_qpdf_en_disant_quoi_ecrire_sans_rien_ecrire',
                'tests/Feature/CaisseSecurisee/CommandesModuleFiscalTest.php::test_le_diagnostic_echoue_avec_l_antivirus_factice_en_production_ou_sans_qpdf',
                'tests/Feature/Demonstration/SiteDePiliqiTest.php::test_le_nom_de_la_commande_est_le_premier_mot_qui_n_est_pas_une_option',
                'tests/Feature/Demonstration/SiteDePiliqiTest.php::test_la_commande_qui_epingle_la_cle_d_audit_demarre_avant_qu_elle_le_soit_quelle_que_soit_la_place_de_env',
                'tests/Feature/Demonstration/SiteDePiliqiTest.php::test_les_commandes_qui_preparent_le_env_demarrent_avant_la_base_sentinelle',
            ],
        ],
        // Comptes et équipe.
        'comptes.un-compte-une-societe' => [
            'puce' => 'Comptes et équipe',
            'regle' => 'Un compte appartient pour toujours à une seule société et n\'en change jamais ; une personne qui rejoint une autre société y reçoit un nouveau compte.',
            'tests' => [
                'tests/Feature/Societe/AutorisationsDesMembresTest.php::test_les_actions_des_membres_refusent_un_auteur_ou_un_compte_d_une_autre_societe',
                'tests/Feature/Authorization/MembrePolicyTest.php::test_le_proprietaire_ne_voit_ni_ne_gere_un_compte_d_une_autre_societe',
                'tests/Feature/Societe/TransfererProprieteTest.php::test_la_propriete_ne_va_ni_a_un_compte_d_une_autre_societe_ni_a_un_compte_suspendu_ni_a_un_simple_membre',
                'tests/Feature/Tenancy/IsolationDesSocietesTest.php::test_la_base_refuse_d_affecter_un_compte_au_magasin_d_une_autre_societe',
            ],
        ],
        'comptes.identifiant-de-huit-chiffres' => [
            'puce' => 'Comptes et équipe',
            'regle' => 'Chaque compte a un identifiant de connexion de 8 chiffres tiré au hasard (jamais une suite), unique dans tout le logiciel, qui ne change jamais et n\'est jamais redonné, même après le retrait du compte.',
            'tests' => [
                'tests/Feature/Societe/IdentifiantsTest.php::test_chaque_compte_recoit_un_identifiant_de_huit_chiffres_dont_le_premier_n_est_pas_zero',
                'tests/Feature/Societe/IdentifiantsTest.php::test_les_identifiants_tires_a_la_suite_ne_se_suivent_jamais',
                'tests/Feature/Societe/IdentifiantsTest.php::test_aucun_identifiant_trivial_n_est_jamais_tire',
                'tests/Feature/Societe/IdentifiantsTest.php::test_deux_comptes_n_ont_jamais_le_meme_identifiant_meme_dans_deux_societes',
                'tests/Feature/Societe/IdentifiantsTest.php::test_un_identifiant_n_est_jamais_redonne_meme_apres_le_retrait_du_compte',
                'tests/Feature/Societe/AutorisationsDesMembresTest.php::test_un_compte_retire_ne_libere_jamais_son_identifiant',
            ],
        ],
        'comptes.qui-voit-l-identifiant' => [
            'puce' => 'Comptes et équipe',
            'regle' => 'L\'identifiant ne se montre qu\'à la personne, au propriétaire, au responsable de son magasin pour un vendeur ou un observateur, et à un administrateur seulement par un geste inscrit au journal d\'audit ; jamais dans un document, un e-mail, le journal d\'audit ni un journal technique.',
            'tests' => [
                'tests/Feature/Filament/EquipeDuMagasinTest.php::test_un_responsable_ne_voit_jamais_l_identifiant_d_un_compte_auquel_il_ne_peut_pas_redonner_l_acces',
                'tests/Feature/Societe/RenouvellementDAccesTest.php::test_un_administrateur_ne_voit_l_identifiant_que_par_une_action_tracee_et_le_proprietaire_en_est_prevenu',
                'tests/Feature/Authorization/LimitesDesDroitsTest.php::test_le_proprietaire_ne_voit_jamais_l_identifiant_d_un_compte_d_une_autre_societe',
                'tests/Feature/Societe/LimitationDesConnexionsTest.php::test_les_essais_ou_le_mot_de_passe_egale_l_identifiant_alertent_l_editeur_sans_identifiant_dans_le_journal',
                'tests/Feature/Courriels/EssayerUnCourrielTest.php::test_des_identifiants_refuses_ne_montrent_jamais_l_identifiant',
                'tests/Feature/Societe/MembresTest.php::test_le_premier_mot_de_passe_n_est_jamais_journalise_ni_envoye_par_e_mail',
            ],
        ],
        'comptes.connexion-par-identifiant' => [
            'puce' => 'Comptes et équipe',
            'regle' => 'Le propriétaire se connecte avec son adresse e-mail ou son identifiant ; tous les autres comptes seulement avec leur identifiant et leur mot de passe ; l\'adresse d\'un autre compte n\'est qu\'un contact et n\'ouvre jamais ce compte.',
            'tests' => [
                'tests/Feature/Societe/ConnexionParIdentifiantTest.php::test_le_proprietaire_se_connecte_avec_son_adresse_ou_son_identifiant',
                'tests/Feature/Societe/ConnexionParIdentifiantTest.php::test_un_membre_se_connecte_avec_son_identifiant_avec_ou_sans_espaces_ni_tirets',
                'tests/Feature/Societe/ConnexionParIdentifiantTest.php::test_l_adresse_de_contact_d_un_autre_compte_n_ouvre_jamais_ce_compte',
                'tests/Feature/Filament/ModifierProfilTest.php::test_une_adresse_de_contact_s_enregistre_sans_confirmation_et_peut_etre_celle_d_un_autre_compte',
                'tests/Feature/Cabinets/LienDeLExpertComptableTest.php::test_l_expert_comptable_ne_se_connecte_jamais_avec_son_adresse_ni_avec_son_identifiant_pour_mot_de_passe',
            ],
        ],
        'comptes.adresse-de-connexion-du-proprietaire' => [
            'puce' => 'Comptes et équipe',
            'regle' => 'L\'adresse e-mail du propriétaire est son adresse de connexion, qu\'aucun autre propriétaire n\'utilise et qui ne sert qu\'une fois confirmée par un lien envoyé à cette adresse.',
            'tests' => [
                'tests/Feature/Societe/AdresseDeConnexionDuProprietaireTest.php::test_l_adresse_choisie_en_saisissant_le_code_n_ouvre_rien_avant_son_lien',
                'tests/Feature/Societe/AdresseDeConnexionDuProprietaireTest.php::test_le_lien_de_l_adresse_choisie_ne_se_suit_que_connecte_a_ce_compte',
                'tests/Feature/Societe/AdresseDeConnexionDuProprietaireTest.php::test_un_lien_qui_ne_part_pas_a_la_saisie_du_code_laisse_la_personne_connectee_avec_son_identifiant',
                'tests/Feature/Societe/AdresseDeConnexionDuProprietaireTest.php::test_une_adresse_prise_par_un_autre_proprietaire_avant_la_confirmation_est_refusee',
                'tests/Feature/Societe/AdresseDeConnexionDuProprietaireTest.php::test_un_lien_expire_se_redemande_depuis_le_profil',
                'tests/Feature/Societe/ConnexionParIdentifiantTest.php::test_une_adresse_en_attente_ou_d_une_inscription_close_coute_comme_une_adresse_inconnue',
            ],
        ],
        'comptes.adresse-de-l-expert-comptable' => [
            'puce' => 'Comptes et équipe',
            'regle' => 'L\'adresse professionnelle d\'un expert-comptable de la société est obligatoire tant que son compte n\'est pas retiré, se corrige par le propriétaire tant que la personne n\'a pas choisi son mot de passe, reçoit les liens de son mot de passe et ne sert jamais à se connecter.',
            'tests' => [
                'tests/Feature/Cabinets/LienDeLExpertComptableTest.php::test_le_proprietaire_corrige_l_adresse_tant_que_la_personne_n_a_pas_choisi_son_mot_de_passe',
                'tests/Feature/Cabinets/LienDeLExpertComptableTest.php::test_l_adresse_ne_se_corrige_plus_une_fois_le_mot_de_passe_choisi_meme_sans_connexion',
                'tests/Feature/Cabinets/LienDeLExpertComptableTest.php::test_le_profil_garde_l_adresse_obligatoire_d_un_expert_comptable',
            ],
        ],
        'comptes.adresses-en-minuscules' => [
            'puce' => 'Comptes et équipe',
            'regle' => 'Une adresse e-mail s\'enregistre et se compare en minuscules, sans espaces autour.',
            'tests' => [
                'tests/Feature/Tenancy/FournisseurDesComptesTest.php::test_l_adresse_d_un_compte_s_enregistre_en_minuscules_sans_espaces',
                'tests/Feature/Filament/MotDePasseOublieTest.php::test_la_demande_avec_l_adresse_tapee_en_majuscules_envoie_le_lien',
            ],
        ],
        'comptes.profil' => [
            'puce' => 'Comptes et équipe',
            'regle' => 'Chacun change lui-même son nom, son adresse e-mail et son mot de passe dans son profil, en donnant son mot de passe actuel ; la nouvelle adresse de connexion ne prend effet qu\'après confirmation par un lien, et l\'ancienne est prévenue.',
            'tests' => [
                'tests/Feature/Filament/ModifierProfilTest.php::test_changer_son_nom_et_son_adresse_sans_le_mot_de_passe_actuel_est_refuse',
                'tests/Feature/Filament/ModifierProfilTest.php::test_une_nouvelle_adresse_ne_prend_effet_qu_apres_confirmation_et_l_ancienne_est_prevenue',
                'tests/Feature/Filament/ModifierProfilTest.php::test_une_adresse_prise_avant_la_confirmation_est_refusee_sans_rien_changer',
            ],
        ],
        'comptes.regle-du-mot-de-passe' => [
            'puce' => 'Comptes et équipe',
            'regle' => 'Un mot de passe choisi compte au moins 8 caractères, n\'est jamais l\'identifiant ni ne le contient, et n\'est ni un seul caractère répété ni une suite de chiffres.',
            'tests' => [
                'tests/Feature/Filament/ModifierProfilTest.php::test_un_mot_de_passe_egal_a_l_identifiant_qui_le_contient_trop_court_ou_trivial_est_refuse',
                'tests/Unit/RegleDuMotDePasseTest.php::test_seule_une_suite_de_chiffres_de_bout_en_bout_est_refusee',
                'tests/Feature/Cabinets/LienDeLExpertComptableTest.php::test_le_mot_de_passe_choisi_suit_la_regle_et_ne_contient_pas_l_identifiant',
            ],
        ],
        'comptes.inscription-par-lien' => [
            'puce' => 'Comptes et équipe',
            'regle' => 'Une société s\'inscrit par un lien envoyé à l\'adresse de son propriétaire, valable 24 heures ; après ce lien, le propriétaire arrive dans l\'espace de sa société, sur une liste d\'étapes.',
            'tests' => [
                'tests/Feature/Societe/InscriptionSocieteTest.php::test_la_demande_envoie_un_lien_et_ne_cree_rien_avant_sa_confirmation',
                'tests/Feature/Societe/InscriptionSocieteTest.php::test_apres_le_lien_le_proprietaire_arrive_sur_la_liste_de_ses_premieres_etapes',
                'tests/Feature/Calendrier/HeureRepeteeTest.php::test_un_lien_d_inscription_demande_au_premier_passage_expire_24_heures_plus_tard',
                'tests/Browser/Parcours/InscriptionDUneSocieteTest.php › une société s’inscrit, confirme son lien, saisit le code de son courrier et crée son premier magasin',
            ],
        ],
        'comptes.proprietaire-sans-vente' => [
            'puce' => 'Comptes et équipe',
            'regle' => 'Le propriétaire a tous les droits sans qu\'aucune autorisation ne lui soit demandée, sauf celui de vendre, qu\'il n\'a dans aucun magasin : ni ticket, ni facture, ni encaissement, ni bon d\'avoir, ni caisse ; il contre-passe, envoie et relance, clôture la journée, ferme la caisse d\'un vendeur, fait les avoirs et les devis.',
            'tests' => [
                'tests/Feature/Authorization/ProprietaireSansVenteTest.php::test_le_proprietaire_n_a_aucune_autorisation_de_vente_dans_aucun_de_ses_magasins',
                'tests/Feature/Authorization/ProprietaireSansVenteTest.php::test_le_proprietaire_n_ouvre_pas_la_caisse_et_n_a_pas_de_caisse_personnelle',
                'tests/Feature/Authorization/ProprietaireSansVenteTest.php::test_le_proprietaire_ne_vend_pas_par_livewire',
                'tests/Feature/Authorization/ProprietaireSansVenteTest.php::test_le_proprietaire_ne_vend_pas_par_l_action_appelee_directement',
                'tests/Feature/Authorization/ProprietaireSansVenteTest.php::test_le_proprietaire_garde_la_consultation_la_cloture_du_jour_la_fermeture_d_une_caisse_la_contre_passation_et_l_envoi',
                'tests/Feature/Authorization/ProprietaireSansVenteTest.php::test_le_proprietaire_contre_passe_un_paiement_mais_n_enregistre_pas_le_bon_paiement',
                'tests/Feature/Authorization/ProprietaireSansVenteTest.php::test_le_proprietaire_fait_les_avoirs_et_les_devis',
            ],
        ],
        'comptes.administrateurs-du-proprietaire' => [
            'puce' => 'Comptes et équipe',
            'regle' => 'Seul le propriétaire crée et gère les administrateurs : il choisit l\'accès de chacun à tous les magasins, présents et futurs, ou à une sélection, et coche ses autorisations.',
            'tests' => [
                'tests/Feature/Societe/AdministrateursTest.php::test_le_proprietaire_cree_un_administrateur_avec_sa_portee_et_ses_autorisations_en_une_fois',
                'tests/Feature/Societe/AdministrateursTest.php::test_aucune_portee_n_est_preselectionnee',
                'tests/Feature/Societe/AdministrateursTest.php::test_un_administrateur_de_tous_les_magasins_a_ses_autorisations_dans_un_magasin_cree_apres_lui',
                'tests/Feature/Societe/AdministrateursTest.php::test_un_administrateur_d_une_selection_n_a_rien_hors_de_sa_selection',
                'tests/Feature/Societe/AdministrateursTest.php::test_un_administrateur_d_une_selection_n_obtient_rien_dans_un_magasin_cree_apres_lui',
                'tests/Feature/Societe/AutorisationsDesMembresTest.php::test_un_administrateur_ne_touche_ni_au_proprietaire_ni_a_un_administrateur_ni_a_lui_meme',
            ],
        ],
        'comptes.administrateur-sans-vente-par-defaut' => [
            'puce' => 'Comptes et équipe',
            'regle' => 'Un administrateur ne vend pas, sauf si le propriétaire lui coche les autorisations de vente, jamais précochées pour lui, pas même pour l\'ancien propriétaire ; sans elles, il n\'a pas de caisse personnelle ; avec elles, il n\'encaisse que dans un magasin à la fois.',
            'tests' => [
                'tests/Feature/Societe/AdministrateursTest.php::test_le_modele_de_l_administrateur_ne_precoche_aucune_autorisation_de_vente',
                'tests/Feature/Societe/AdministrateursTest.php::test_un_administrateur_a_qui_le_proprietaire_coche_la_vente_vend_avec_une_caisse_a_la_fois',
                'tests/Feature/Authorization/AutorisationsDesRolesTest.php::test_le_modele_de_l_administrateur_coche_tout_sauf_les_parametres_et_les_autorisations_de_vente',
                'tests/Feature/Societe/TransfererProprieteTest.php::test_l_ancien_proprietaire_devenu_administrateur_n_a_aucune_autorisation_de_vente',
                'tests/Feature/Filament/ClotureCaissePersonnelleResourceTest.php::test_un_administrateur_sans_vente_n_a_pas_fermer_ma_caisse_mais_ferme_celle_d_un_vendeur_s_il_peut_cloturer',
                'tests/Feature/Tenancy/TracabiliteDesVentesTest.php::test_un_administrateur_vendeur_n_encaisse_dans_b_que_s_il_y_a_acces_au_moment_de_la_vente',
            ],
        ],
        'comptes.administrateur-et-equipe-des-magasins' => [
            'puce' => 'Comptes et équipe',
            'regle' => 'Un administrateur ne crée ni ne gère jamais les vendeurs et les observateurs, sauf pour nommer responsable l\'un d\'eux et, si le propriétaire l\'y autorise, pour leur redonner l\'accès dans les magasins de sa portée.',
            'tests' => [
                'tests/Feature/Filament/EquipeDuMagasinTest.php::test_un_administrateur_ne_cree_jamais_un_vendeur_ou_un_observateur',
                'tests/Feature/Societe/AutorisationsDesMembresTest.php::test_un_administrateur_ne_coche_jamais_les_autorisations_d_un_vendeur_ou_d_un_observateur',
                'tests/Feature/Societe/AutorisationsDesMembresTest.php::test_un_administrateur_ne_modifie_ne_suspend_ni_ne_retire_aucun_vendeur_ou_observateur',
                'tests/Feature/Societe/RenouvellementDAccesTest.php::test_un_administrateur_autorise_par_le_proprietaire_redonne_l_acces_d_un_vendeur_de_sa_portee_et_ne_fait_rien_d_autre_sur_ce_compte',
                'tests/Feature/Societe/AdministrateursTest.php::test_l_autorisation_redonner_l_acces_n_est_jamais_precochee_et_reste_permise_en_lecture_seule',
            ],
        ],
        'comptes.nomination-des-responsables' => [
            'puce' => 'Comptes et équipe',
            'regle' => 'Un administrateur ne nomme et ne retire les responsables que si le propriétaire l\'y autorise, et seulement dans les magasins de sa portée ; sa nomination prend effet aussitôt, le propriétaire en est prévenu et peut l\'annuler en un clic, et l\'administrateur peut annuler sa propre nomination.',
            'tests' => [
                'tests/Feature/Societe/ResponsablesTest.php::test_un_administrateur_sans_l_autorisation_ne_nomme_aucun_responsable',
                'tests/Feature/Societe/ResponsablesTest.php::test_un_administrateur_autorise_nomme_et_retire_les_responsables_de_ses_seuls_magasins',
                'tests/Feature/Societe/ResponsablesTest.php::test_un_administrateur_autorise_d_une_selection_ne_nomme_aucun_responsable_hors_de_sa_selection',
                'tests/Feature/Societe/ResponsablesTest.php::test_le_proprietaire_est_prevenu_de_chaque_responsable_nomme_par_un_administrateur',
                'tests/Feature/Societe/ResponsablesTest.php::test_le_proprietaire_annule_une_nomination_en_un_clic',
                'tests/Feature/Societe/ResponsablesTest.php::test_l_administrateur_auteur_annule_sa_propre_nomination',
                'tests/Feature/Societe/ResponsablesTest.php::test_un_autre_administrateur_n_annule_pas_la_nomination',
                'tests/Feature/Societe/AdministrateursTest.php::test_le_modele_d_un_nouvel_administrateur_precoche_gerer_les_magasins_et_pas_nommer_les_responsables',
            ],
        ],
        'comptes.administrateur-et-responsables' => [
            'puce' => 'Comptes et équipe',
            'regle' => 'Un administrateur ne suspend, ne réactive ni ne rétrograde jamais un responsable ; il peut seulement retirer de la société le compte d\'un responsable d\'un magasin de sa portée, et ne touche jamais au propriétaire ni à un autre administrateur.',
            'tests' => [
                'tests/Feature/Societe/ResponsablesTest.php::test_un_administrateur_ne_suspend_ni_ne_reactive_ni_ne_retrograde_un_responsable',
                'tests/Feature/Societe/ResponsablesTest.php::test_un_administrateur_autorise_ne_retire_que_les_responsables_des_magasins_de_sa_portee',
                'tests/Feature/Societe/ResponsablesTest.php::test_un_administrateur_autorise_ne_nomme_jamais_le_proprietaire_ni_un_administrateur',
                'tests/Feature/Authorization/PorteeDesDroitsTest.php::test_les_regles_de_la_matrice_sont_respectees_geste_par_geste',
            ],
        ],
        'comptes.responsables' => [
            'puce' => 'Comptes et équipe',
            'regle' => 'Un magasin peut avoir plusieurs responsables, et une même personne peut être responsable de plusieurs magasins, avec un compte et un identifiant dans chacun ; un responsable a tous les droits dans son magasin, sans case, sauf le téléchargement des documents par période, et jamais ceux de la société.',
            'tests' => [
                'tests/Feature/Societe/ResponsablesTest.php::test_le_proprietaire_nomme_plusieurs_responsables_dans_un_magasin_et_une_personne_responsable_de_deux_magasins_a_deux_comptes',
                'tests/Feature/Authorization/DroitsDuResponsableTest.php::test_un_responsable_a_tous_les_droits_de_son_magasin_sans_case',
                'tests/Feature/Authorization/DroitsDuResponsableTest.php::test_un_responsable_n_a_aucun_droit_de_societe',
                'tests/Feature/Authorization/DroitsDuResponsableTest.php::test_un_responsable_n_a_aucun_droit_dans_un_autre_magasin',
                'tests/Feature/Authorization/DroitsDuResponsableTest.php::test_deux_responsables_du_meme_magasin_ont_les_memes_droits',
                'tests/Feature/Filament/EquipeDuMagasinTest.php::test_un_responsable_ne_cree_ni_ne_touche_un_autre_responsable_ni_un_administrateur_ni_le_proprietaire',
            ],
        ],
        'comptes.un-compte-de-membre-un-magasin' => [
            'puce' => 'Comptes et équipe',
            'regle' => 'Un compte de responsable, de vendeur ou d\'observateur ne vaut que pour un magasin, qu\'il ne quitte jamais ; seuls le propriétaire et un responsable du magasin créent ses vendeurs et ses observateurs et leur cochent des autorisations, un responsable jamais au-delà des siennes ; retirer un compte de son magasin le retire de la société.',
            'tests' => [
                'tests/Feature/Societe/ConnexionParIdentifiantTest.php::test_un_compte_de_membre_n_ouvre_que_son_magasin',
                'tests/Feature/Societe/MembresTest.php::test_le_proprietaire_cree_un_vendeur_pour_un_magasin_avec_son_identifiant_pour_premier_mot_de_passe',
                'tests/Feature/Societe/AutorisationsDesMembresTest.php::test_retirer_un_compte_de_son_magasin_le_retire_de_la_societe',
                'tests/Feature/Filament/EquipeDuMagasinTest.php::test_retirer_un_vendeur_de_son_magasin_le_retire_de_la_societe_apres_confirmation',
                'tests/Feature/Societe/ResponsablesTest.php::test_retirer_un_responsable_de_son_magasin_le_retire_de_la_societe',
            ],
        ],
        'comptes.changement-de-role' => [
            'puce' => 'Comptes et équipe',
            'regle' => 'Un changement de rôle garde le compte, son identifiant et son historique, et s\'inscrit au journal d\'audit avec l\'ancien et le nouveau rôle, la date et son auteur ; un compte d\'expert-comptable de la société ne change jamais de rôle de société.',
            'tests' => [
                'tests/Feature/Societe/ChangementDeRoleTest.php::test_un_vendeur_devient_responsable_de_son_magasin_avec_le_meme_compte_et_le_meme_identifiant',
                'tests/Feature/Societe/ChangementDeRoleTest.php::test_un_vendeur_devient_administrateur_avec_le_meme_compte_sans_aucune_autorisation_de_vente',
                'tests/Feature/Societe/ChangementDeRoleTest.php::test_un_administrateur_ne_redevient_membre_que_dans_le_magasin_de_son_identifiant',
                'tests/Feature/Societe/ChangementDeRoleTest.php::test_un_changement_de_role_s_inscrit_au_journal_d_audit_avec_l_ancien_et_le_nouveau_role_la_date_et_l_auteur',
            ],
        ],
        'comptes.decisions-du-proprietaire' => [
            'puce' => 'Comptes et équipe',
            'regle' => 'Un compte suspendu ou retiré par le propriétaire n\'est réactivé ou réintégré que par le propriétaire, sa décision tenant même après une transmission de la propriété ; personne ne modifie ses propres droits ni ceux du propriétaire.',
            'tests' => [
                'tests/Feature/Authorization/PorteeDesDroitsTest.php::test_un_compte_suspendu_par_le_proprietaire_ne_se_retire_pas_par_un_autre',
                'tests/Feature/Authorization/PorteeDesDroitsTest.php::test_les_decisions_du_proprietaire_tiennent_apres_la_transmission_de_la_propriete',
                'tests/Feature/Societe/AutorisationsDesMembresTest.php::test_un_administrateur_ne_touche_ni_au_proprietaire_ni_a_un_administrateur_ni_a_lui_meme',
                'tests/Feature/Societe/AdministrateursTest.php::test_le_proprietaire_reintegre_un_administrateur_retire_depuis_sa_fiche',
            ],
        ],
        'comptes.premier-mot-de-passe' => [
            'puce' => 'Comptes et équipe',
            'regle' => 'Un compte créé par la société a pour premier mot de passe son identifiant, remis en main propre, jamais envoyé par e-mail (sauf l\'expert-comptable de la société, qui choisit le sien par un lien de 7 jours) ; une alerte le conseille à la première connexion, le profil le rappelle, la liste de l\'équipe l\'indique ; un responsable ou un administrateur choisit le sien à sa première connexion.',
            'tests' => [
                'tests/Feature/Societe/MembresTest.php::test_le_premier_mot_de_passe_n_est_jamais_journalise_ni_envoye_par_e_mail',
                'tests/Feature/Societe/ConnexionParIdentifiantTest.php::test_un_compte_dont_le_mot_de_passe_est_l_identifiant_se_connecte_et_recoit_l_alerte_a_sa_premiere_connexion',
                'tests/Feature/Societe/ConnexionParIdentifiantTest.php::test_un_responsable_un_administrateur_ou_un_collaborateur_choisit_son_mot_de_passe_avant_d_agir',
                'tests/Feature/Societe/ConnexionParIdentifiantTest.php::test_un_compte_promu_choisit_son_mot_de_passe_a_sa_connexion_suivante',
                'tests/Feature/Filament/ModifierProfilTest.php::test_le_profil_rappelle_que_le_mot_de_passe_est_encore_l_identifiant',
                'tests/Feature/Filament/EquipeDuMagasinTest.php::test_la_liste_de_l_equipe_signale_au_responsable_un_mot_de_passe_encore_egal_a_l_identifiant_et_un_compte_jamais_connecte',
                'tests/Feature/Cabinets/ExpertComptableDeclareTest.php::test_la_declaration_cree_un_compte_de_la_societe_dont_le_mot_de_passe_n_est_jamais_l_identifiant',
            ],
        ],
        'comptes.poste-reconnu' => [
            'puce' => 'Comptes et équipe',
            'regle' => 'Tant que le mot de passe d\'un compte est son identifiant, il n\'ouvre ce compte que depuis un poste du magasin reconnu par le propriétaire ou un responsable ; un collaborateur d\'un cabinet choisit son mot de passe en présence du propriétaire du cabinet.',
            'tests' => [
                'tests/Feature/Societe/ConnexionParIdentifiantTest.php::test_le_mot_de_passe_egal_a_l_identifiant_n_ouvre_le_compte_que_depuis_un_poste_reconnu_du_magasin',
                'tests/Feature/Societe/ConnexionParIdentifiantTest.php::test_un_poste_se_retire_depuis_la_liste_des_postes_du_magasin',
                'tests/Feature/Cabinets/CollaborateursTest.php::test_un_collaborateur_ne_peut_pas_se_connecter_avec_son_identifiant_faute_de_poste_reconnu',
                'tests/Feature/Cabinets/CollaborateursTest.php::test_la_fenetre_du_compte_cree_propose_d_office_au_collaborateur_de_choisir_son_mot_de_passe',
            ],
        ],
        'comptes.premiere-connexion-signalee' => [
            'puce' => 'Comptes et équipe',
            'regle' => 'Le propriétaire est prévenu de la première connexion de chaque compte ; à chaque connexion, la personne voit la date de sa connexion précédente.',
            'tests' => [
                'tests/Feature/Societe/ConnexionParIdentifiantTest.php::test_le_proprietaire_est_prevenu_de_la_premiere_connexion_de_chaque_compte',
                'tests/Feature/Societe/ConnexionParIdentifiantTest.php::test_une_connexion_refusee_ne_compte_ni_comme_premiere_ni_comme_derniere_connexion',
                'tests/Feature/Societe/ConnexionParIdentifiantTest.php::test_la_personne_voit_sa_connexion_precedente_a_chaque_connexion',
            ],
        ],
        'comptes.creation-repetee' => [
            'puce' => 'Comptes et équipe',
            'regle' => 'Une demande de création répétée après une réponse perdue ne crée jamais un second compte.',
            'tests' => [
                'tests/Feature/Societe/IdentifiantsTest.php::test_une_creation_de_compte_repetee_ne_cree_qu_un_compte',
                'tests/Feature/Cabinets/CollaborateursTest.php::test_la_creation_repetee_d_un_collaborateur_ne_cree_jamais_un_second_compte',
                'tests/Feature/Cabinets/ExpertComptableDeclareTest.php::test_une_creation_repetee_avec_le_meme_jeton_ne_cree_ni_un_second_compte_ni_un_second_lien',
            ],
        ],
        'comptes.acces-redonne' => [
            'puce' => 'Comptes et équipe',
            'regle' => 'Un accès perdu se redonne par le propriétaire pour tout compte, par un responsable pour un vendeur ou un observateur de son magasin, par un administrateur autorisé dans sa portée ; chaque renouvellement ferme toutes les sessions du compte, s\'inscrit au journal d\'audit, et le propriétaire est prévenu de chaque renouvellement qu\'il n\'a pas fait ; personne ne redonne l\'accès du propriétaire, qui le retrouve par « Mot de passe oublié ».',
            'tests' => [
                'tests/Feature/Societe/RenouvellementDAccesTest.php::test_redonner_l_acces_ferme_les_sessions_coupe_le_rappel_et_s_inscrit_au_journal_d_audit',
                'tests/Feature/Societe/RenouvellementDAccesTest.php::test_seul_le_proprietaire_redonne_l_acces_d_un_administrateur',
                'tests/Feature/Societe/RenouvellementDAccesTest.php::test_un_administrateur_autorise_a_nommer_les_responsables_redonne_l_acces_d_un_responsable_de_sa_portee',
                'tests/Feature/Societe/RenouvellementDAccesTest.php::test_personne_ne_redonne_l_acces_du_proprietaire',
                'tests/Feature/Societe/RenouvellementDAccesTest.php::test_le_proprietaire_est_prevenu_d_un_acces_redonne_par_un_autre_puis_du_premier_mot_de_passe_choisi_ensuite',
                'tests/Feature/Filament/MotDePasseOublieTest.php::test_la_demande_envoie_un_lien_de_reinitialisation_au_proprietaire',
            ],
        ],
        'comptes.essais-de-connexion' => [
            'puce' => 'Comptes et équipe',
            'regle' => 'Les essais de connexion manqués font attendre, jamais bloquer pour de bon, jamais sur un poste où le compte s\'est déjà connecté, et reçoivent la même réponse, au même délai, pour un identifiant qui n\'existe pas.',
            'tests' => [
                'tests/Feature/Societe/LimitationDesConnexionsTest.php::test_trop_d_echecs_pour_un_identifiant_et_une_adresse_ip_font_attendre_de_plus_en_plus',
                'tests/Feature/Societe/LimitationDesConnexionsTest.php::test_aucun_compte_n_est_jamais_bloque_definitivement',
                'tests/Feature/Societe/LimitationDesConnexionsTest.php::test_les_connexions_reussies_d_un_meme_poste_ne_bloquent_pas_les_vendeurs_suivants',
                'tests/Feature/Societe/ConnexionParIdentifiantTest.php::test_un_identifiant_inconnu_un_mot_de_passe_faux_un_compte_suspendu_ou_retire_recoivent_la_meme_reponse',
                'tests/Feature/Societe/ConnexionParIdentifiantTest.php::test_un_identifiant_inconnu_fait_la_meme_verification_de_hachage',
            ],
        ],
        'comptes.magasin-cede-ou-ferme' => [
            'puce' => 'Comptes et équipe',
            'regle' => 'Les comptes d\'un magasin cédé ou fermé définitivement sont gardés.',
            'tests' => [
                'tests/Feature/Societe/FermerEtRouvrirMagasinTest.php::test_les_comptes_d_un_magasin_cede_ou_ferme_pour_cessation_sont_gardes',
            ],
        ],
        'comptes.se-souvenir-de-moi' => [
            'puce' => 'Comptes et équipe',
            'regle' => '« Se souvenir de moi » ne vaut que pour le compte du propriétaire ; tout autre compte se connecte à chaque fois.',
            'tests' => [
                'tests/Feature/Societe/ConnexionParIdentifiantTest.php::test_se_souvenir_de_moi_ne_vaut_que_pour_le_proprietaire',
                'tests/Feature/Societe/ConnexionParIdentifiantTest.php::test_le_cookie_de_rappel_d_un_compte_qui_n_est_plus_proprietaire_n_ouvre_rien',
            ],
        ],
        'comptes.nom-fige-dans-l-historique' => [
            'puce' => 'Comptes et équipe',
            'regle' => 'L\'historique garde le nom de chaque personne tel qu\'il était au moment de chaque opération.',
            'tests' => [
                'tests/Feature/Tenancy/HistoriqueAuNomFigeTest.php::test_les_ecrans_de_l_historique_affichent_le_nom_tel_qu_il_etait_au_moment_de_l_operation',
                'tests/Feature/Tenancy/HistoriqueAuNomFigeTest.php::test_chaque_colonne_qui_designe_une_personne_dans_l_historique_a_son_nom_fige',
                'tests/Feature/Tenancy/HistoriqueAuNomFigeTest.php::test_le_nom_fige_ne_se_modifie_jamais_apres_coup',
                'tests/Feature/Tenancy/NomPourLHistoriqueTest.php::test_le_nom_fige_d_un_compte_de_cabinet_porte_le_nom_du_cabinet_au_moment_de_l_operation',
            ],
        ],
        'comptes.tracabilite-des-ventes' => [
            'puce' => 'Comptes et équipe',
            'regle' => 'Chaque vente enregistre le magasin où elle est faite, avec son SIRET, et le compte autorisé à vendre dans ce magasin à ce moment, avec le nom de la personne ; la base refuse une vente à son nom dans tout autre magasin.',
            'tests' => [
                'tests/Feature/Tenancy/TracabiliteDesVentesTest.php::test_une_vente_enregistre_le_magasin_de_l_adresse_et_son_siret_jamais_un_autre_magasin_du_vendeur',
                'tests/Feature/Tenancy/TracabiliteDesVentesTest.php::test_le_contenu_signe_porte_le_siret_du_magasin_et_l_operateur',
                'tests/Feature/Tenancy/TracabiliteDesVentesTest.php::test_retirer_le_vendeur_de_b_pendant_qu_un_onglet_est_ouvert_refuse_la_vente_suivante_dans_b',
                'tests/Feature/Tenancy/TracabiliteDesVentesTest.php::test_deux_onglets_de_deux_magasins_n_echangent_jamais_leur_magasin',
            ],
        ],
        'comptes.une-caisse-a-la-fois' => [
            'puce' => 'Comptes et équipe',
            'regle' => 'Un compte autorisé à vendre n\'encaisse que dans un magasin à la fois : un administrateur autorisé à vendre dans plusieurs magasins ferme sa caisse d\'un magasin avant d\'encaisser dans un autre ; une personne qui a un compte dans deux magasins peut avoir une caisse ouverte avec chacun.',
            'tests' => [
                'tests/Feature/Tenancy/TracabiliteDesVentesTest.php::test_un_vendeur_n_encaisse_dans_b_qu_apres_avoir_ferme_sa_caisse_de_a',
                'tests/Feature/Tenancy/TracabiliteDesVentesTest.php::test_un_administrateur_autorise_a_vendre_dans_deux_magasins_n_encaisse_que_dans_un_a_la_fois',
                'tests/Feature/Tenancy/TracabiliteDesVentesTest.php::test_deux_premieres_ventes_simultanees_du_meme_vendeur_dans_a_et_b_n_en_laissent_passer_qu_une',
                'tests/Feature/Tenancy/TracabiliteDesVentesTest.php::test_une_meme_personne_avec_deux_comptes_peut_avoir_une_caisse_ouverte_avec_chacun',
                'tests/Feature/Societe/AdministrateursTest.php::test_un_administrateur_a_qui_le_proprietaire_coche_la_vente_vend_avec_une_caisse_a_la_fois',
            ],
        ],
        'comptes.e-mail-reverifie-a-l-envoi' => [
            'puce' => 'Comptes et équipe',
            'regle' => 'Un e-mail demandé par une personne ne part que si, au moment de l\'envoi, elle a encore accès au magasin et le droit d\'envoyer ; sinon il ne part pas et le propriétaire en est prévenu.',
            'tests' => [
                'tests/Feature/Facturation/EnvoyerDocumentJobTest.php::test_un_envoi_demande_par_un_membre_retire_ou_suspendu_entre_temps_ne_part_pas_et_le_proprietaire_est_prevenu',
                'tests/Feature/Facturation/EnvoyerDocumentJobTest.php::test_un_envoi_ne_part_pas_si_le_magasin_a_ete_suspendu_entre_temps',
            ],
        ],
        'comptes.gestes-reserves-au-proprietaire' => [
            'puce' => 'Comptes et équipe',
            'regle' => 'Céder un magasin, consulter le journal d\'audit et transmettre la propriété restent réservés au propriétaire.',
            'tests' => [
                'tests/Feature/Societe/FermerEtRouvrirMagasinTest.php::test_seul_le_proprietaire_cede_un_magasin_en_retapant_son_nom',
                'tests/Feature/Societe/JournalAuditResourceTest.php::test_seul_le_proprietaire_consulte_le_journal_et_les_traces',
                'tests/Feature/Societe/TransfererProprieteTest.php::test_le_proprietaire_transmet_la_propriete_a_un_administrateur_par_un_lien_sans_preuve_de_qualite',
            ],
        ],
        'comptes.transmission-de-la-propriete' => [
            'puce' => 'Comptes et équipe',
            'regle' => 'Le propriétaire transmet la propriété, en redonnant son mot de passe, à un administrateur actif qui a choisi son mot de passe et renseigné lui-même son adresse ; un lien de 24 heures part à cette adresse et la propriété ne passe que quand cet administrateur le suit, connecté à son compte ; l\'ancien propriétaire devient administrateur, garde son identifiant et ne se connecte plus qu\'avec lui ; une inscription close ne se transmet plus.',
            'tests' => [
                'tests/Feature/Societe/TransfererProprieteTest.php::test_la_transmission_ne_prend_effet_qu_au_lien_suivi_par_l_administrateur_connecte_a_son_compte',
                'tests/Feature/Societe/TransfererProprieteTest.php::test_un_lien_de_transmission_expire_annule_deja_suivi_ou_ouvert_par_un_autre_compte_ne_change_rien',
                'tests/Feature/Societe/TransfererProprieteTest.php::test_la_transmission_exige_un_administrateur_actif_qui_a_renseigne_lui_meme_son_adresse',
                'tests/Feature/Societe/TransfererProprieteTest.php::test_la_transmission_exige_un_administrateur_qui_a_choisi_son_mot_de_passe',
                'tests/Feature/Societe/TransfererProprieteTest.php::test_l_ancien_proprietaire_garde_son_identifiant_perd_le_rappel_et_ne_se_connecte_plus_par_son_adresse',
                'tests/Feature/Societe/TransfererProprieteTest.php::test_la_propriete_d_une_inscription_close_ne_se_transmet_plus',
                'tests/Feature/Cabinets/CollaborateursTest.php::test_l_ancien_proprietaire_du_cabinet_devient_collaborateur_avec_tous_les_clients_confies',
            ],
        ],
        'comptes.signature-des-attestations' => [
            'puce' => 'Comptes et équipe',
            'regle' => 'Signer les attestations dans l\'application reste réservé au propriétaire qui a validé la société en saisissant le code du courrier ; un propriétaire par transmission ou validé par l\'invitation d\'un cabinet signe à la main.',
            'tests' => [
                'tests/Feature/Societe/VerificationSocieteTest.php::test_seul_le_proprietaire_qui_a_saisi_le_code_signe_les_attestations_dans_l_application',
                'tests/Feature/Cabinets/AccepterLInvitationTest.php::test_le_proprietaire_valide_par_une_invitation_signe_les_attestations_a_la_main',
            ],
        ],

        // Société ou magasin suspendu, fermé, résilié ou révoqué.
        'statuts.lecture-seule' => [
            'puce' => 'Société ou magasin suspendu, fermé, résilié ou révoqué',
            'regle' => 'Un magasin ou une société suspendus, fermés, résiliés ou révoqués passent en lecture seule (consultation et téléchargements), sans vente ni e-mail aux clients ; clôtures, statuts, déclarations et preuves d\'exonération continuent.',
            'tests' => [
                'tests/Feature/Tenancy/MagasinEnLectureSeuleTest.php::test_le_magasin_reste_consultable_et_l_annonce',
                'tests/Feature/Tenancy/MagasinEnLectureSeuleTest.php::test_aucune_saisie_n_est_possible',
                'tests/Feature/Tenancy/MagasinEnLectureSeuleTest.php::test_le_pdf_d_une_vente_emise_se_telecharge_mais_ne_s_envoie_plus',
                'tests/Feature/Tenancy/MagasinEnLectureSeuleTest.php::test_la_journee_se_cloture_toujours_a_la_main',
                'tests/Feature/Tenancy/MagasinEnLectureSeuleTest.php::test_le_vendeur_ferme_toujours_sa_caisse',
                'tests/Feature/Tenancy/MagasinEnLectureSeuleTest.php::test_un_envoi_en_file_ne_part_pas_si_la_societe_a_ete_suspendue_entre_temps',
                'tests/Feature/Facturation/TelechargementDesDocumentsTest.php::test_un_magasin_en_lecture_seule_se_telecharge_et_une_societe_non_validee_n_a_aucun_document_reel',
            ],
        ],
        'statuts.societe-suspendue' => [
            'puce' => 'Société ou magasin suspendu, fermé, résilié ou révoqué',
            'regle' => 'Une société suspendue ou résiliée met tous ses magasins en lecture seule ; son espace d\'administration reste consultable et son équipe gérable.',
            'tests' => [
                'tests/Feature/Filament/EquipeDuMagasinTest.php::test_l_equipe_reste_geree_dans_un_magasin_ferme_ou_une_societe_suspendue_mais_pas_dans_une_societe_revoquee',
                'tests/Feature/Authorization/ControleDesDroitsTest.php::test_dans_l_espace_d_une_societe_suspendue_restent_l_equipe_et_le_cabinet_jusqu_a_la_revocation',
                'tests/Feature/Tenancy/MagasinEnLectureSeuleTest.php::test_aucune_relance_automatique_pour_une_societe_suspendue_ou_non_validee',
                'tests/Feature/Societe/CaissesDeLaSocieteTest.php::test_la_page_reste_consultable_dans_une_societe_en_lecture_seule',
            ],
        ],
        'statuts.fermer-et-rouvrir' => [
            'puce' => 'Société ou magasin suspendu, fermé, résilié ou révoqué',
            'regle' => 'La société ferme et rouvre elle-même un magasin (propriétaire ou administrateur autorisé, mot de passe redemandé), après le contrôle de son établissement au répertoire Sirene, même avant la validation, sans période d\'activité tant qu\'elle n\'est pas validée ; une réouverture ne lève jamais une suspension de l\'éditeur.',
            'tests' => [
                'tests/Feature/Societe/FermerEtRouvrirMagasinTest.php::test_la_fermeture_exige_l_autorisation_dans_la_portee_et_le_mot_de_passe',
                'tests/Feature/Societe/FermerEtRouvrirMagasinTest.php::test_la_reouverture_d_un_siret_ferme_a_l_insee_est_refusee',
                'tests/Feature/Societe/FermerEtRouvrirMagasinTest.php::test_la_reouverture_attend_la_confirmation_sirene_si_l_insee_ne_repond_pas',
                'tests/Feature/Societe/FermerEtRouvrirMagasinTest.php::test_une_reouverture_ne_leve_jamais_la_suspension_de_l_editeur',
                'tests/Feature/Societe/FermerEtRouvrirMagasinTest.php::test_avant_la_validation_un_magasin_ferme_se_rouvre_sans_periode_d_activite_et_ne_se_cede_pas',
                'tests/Feature/Societe/FermerEtRouvrirMagasinTest.php::test_ni_un_responsable_ni_un_compte_de_cabinet_ne_ferment_ne_rouvrent_ni_ne_cedent_un_magasin',
            ],
        ],
        'statuts.ceder-un-magasin' => [
            'puce' => 'Société ou magasin suspendu, fermé, résilié ou révoqué',
            'regle' => 'Seul le propriétaire cède un magasin (nom retapé, mot de passe redemandé), une fois la société validée, qu\'il soit ouvert ou déjà fermé, sans le rouvrir ni le recontrôler ; un magasin cédé ne se rouvre jamais.',
            'tests' => [
                'tests/Feature/Societe/FermerEtRouvrirMagasinTest.php::test_seul_le_proprietaire_cede_un_magasin_ferme_en_retapant_son_nom',
                'tests/Feature/Societe/FermerEtRouvrirMagasinTest.php::test_un_magasin_ferme_temporairement_se_cede_sans_etre_rouvert_ni_recontrole_au_repertoire_sirene',
                'tests/Feature/Societe/FermerEtRouvrirMagasinTest.php::test_un_magasin_cede_ne_se_rouvre_pas',
                'tests/Feature/Societe/FermerEtRouvrirMagasinTest.php::test_un_magasin_cede_le_reste_meme_par_une_ecriture_directe',
                'tests/Feature/Societe/FermerEtRouvrirMagasinTest.php::test_un_magasin_ferme_avant_la_validation_se_cede_une_fois_la_societe_validee',
            ],
        ],
        'statuts.jamais-supprimes' => [
            'puce' => 'Société ou magasin suspendu, fermé, résilié ou révoqué',
            'regle' => 'Une société et un magasin ne se suppriment jamais ; un SIRET réservé par un magasin d\'une société validée ne sert jamais à un autre magasin, sauf libération par la procédure de l\'éditeur.',
            'tests' => [
                'tests/Feature/Societe/CreerEtablissementActionTest.php::test_un_magasin_ne_se_supprime_jamais_et_la_base_refuse_de_l_effacer',
                'tests/Feature/Societe/CreerEtablissementActionTest.php::test_un_siret_reserve_ne_sert_jamais_a_un_autre_magasin',
                'tests/Feature/Editeur/LibererSiretTest.php::test_un_siret_saisi_par_erreur_libere_sert_au_magasin_qui_doit_le_porter',
                'tests/Feature/Editeur/LibererSiretTest.php::test_le_siret_d_un_magasin_ouvert_ne_se_libere_pas_ni_sans_le_code_ni_sans_deux_operateurs',
            ],
        ],

        // Société et établissements.
        'societe.membre-d-un-assujetti-unique' => [
            'puce' => 'Société et établissements',
            'regle' => 'Une société membre d\'un assujetti unique (groupe TVA) le coche dans ses réglages fiscaux communs, changement inscrit au journal d\'audit et au journal des événements de chaque magasin : PILIQI refuse alors toute opération commerciale réelle, avec son message, que l\'« À faire » de chaque magasin répète ; la page d\'inscription le dit (P3.1).',
            'tests' => [
                'tests/Feature/Societe/AssujettiUniqueTest.php::test_la_case_s_inscrit_au_journal_d_audit_et_au_journal_des_evenements_de_chaque_magasin',
                'tests/Feature/Societe/AssujettiUniqueTest.php::test_case_cochee_chaque_operation_commerciale_reelle_est_refusee',
                'tests/Feature/Societe/AssujettiUniqueTest.php::test_case_decochee_la_vente_se_fait',
                'tests/Feature/Societe/AssujettiUniqueTest.php::test_la_page_d_inscription_le_dit_sans_champ',
                'tests/Feature/Societe/AssujettiUniqueTest.php::test_l_a_faire_du_magasin_dit_pourquoi_rien_ne_se_vend',
                'tests/Browser/Parcours/AssujettiUniqueTest.php › le propriétaire déclare dans « Paramètres fiscaux » la société membre d’un assujetti unique, et le vendeur, à qui son « À faire » le dit, ne peut plus émettre sa facture',
            ],
        ],
        'societe.immatriculation-lue-au-registre-national' => [
            'puce' => 'Société et établissements',
            'regle' => 'L\'immatriculation lue au registre national des entreprises est « {registre} {lieuRegistre} » quand les deux sont remplis, sinon le propriétaire la complète (T99).',
            'tests' => [
                'tests/Feature/Integrations/InpiRneTest.php::test_l_identite_d_une_societe_se_lit_dans_la_formalite',
                'tests/Feature/Integrations/InpiRneTest.php::test_sans_le_lieu_du_registre_l_immatriculation_reste_nulle',
            ],
        ],
        'societe.magasins-crees-dans-l-espace-de-la-societe' => [
            'puce' => 'Société et établissements',
            'regle' => 'Une société s\'inscrit sans magasin ; ses magasins se créent dans son espace par le propriétaire ou un administrateur autorisé de tous les magasins, avec le SIREN de la société : on ne saisit que le NIC, et le SIRET, valide, actif et rattaché à ce SIREN au répertoire Sirene, n\'est jamais celui d\'un autre magasin.',
            'tests' => [
                'tests/Feature/Societe/CreerEtablissementActionTest.php::test_le_code_demo_se_choisit_comme_un_autre_et_la_base_refuse_un_magasin_sans_siret',
                'tests/Feature/Societe/CreerEtablissementActionTest.php::test_le_proprietaire_cree_un_magasin_avec_le_siren_de_la_societe',
                'tests/Feature/Societe/CreerEtablissementActionTest.php::test_sans_autorisation_aucun_magasin_ne_se_cree',
                'tests/Feature/Societe/CreerEtablissementActionTest.php::test_un_societe_id_force_dans_la_requete_est_ignore',
                'tests/Feature/Societe/CreerEtablissementActionTest.php::test_un_etablissement_ferme_ou_inconnu_a_l_insee_est_refuse_sans_rien_creer',
                'tests/Feature/Societe/MagasinResourceTest.php::test_seuls_le_proprietaire_et_un_administrateur_de_tous_les_magasins_autorise_creent_un_magasin',
                'tests/Feature/Societe/MagasinResourceTest.php::test_la_creation_se_fait_par_le_nic_apres_le_siren_fixe',
                'tests/Feature/Societe/MagasinResourceTest.php::test_un_siret_reserve_par_une_autre_societe_est_refuse_sans_rien_en_dire',
                'tests/Feature/Societe/IdentiteSocieteTest.php::test_le_siren_ne_se_saisit_dans_aucun_ecran_de_magasin',
            ],
        ],
        'societe.liste-des-etablissements' => [
            'puce' => 'Société et établissements',
            'regle' => 'À la création d\'un magasin, PILIQI propose la liste des établissements actifs du SIREN lue au répertoire Sirene ; choisir un établissement préremplit son NIC, son nom et son adresse et propose un code ; la saisie du NIC reste possible.',
            'tests' => [
                'tests/Feature/Societe/MagasinResourceTest.php::test_la_liste_des_etablissements_actifs_vient_du_repertoire_sirene',
                'tests/Feature/Societe/MagasinResourceTest.php::test_choisir_un_etablissement_preremplit_le_nic_le_nom_l_adresse_et_le_code',
                'tests/Feature/Societe/MagasinResourceTest.php::test_sans_la_liste_du_repertoire_le_nic_se_saisit',
                'tests/Feature/Societe/MagasinResourceTest.php::test_aucune_information_sur_une_autre_societe_n_apparait_dans_la_liste_ni_dans_les_messages',
            ],
        ],
        'societe.identite-et-reglages-communs' => [
            'puce' => 'Société et établissements',
            'regle' => 'La société porte l\'identité légale et les réglages fiscaux communs (régime de TVA, option pour les débits, mois de fin d\'exercice) ; chaque changement d\'un réglage qui touche la conformité s\'inscrit au journal des événements de chacun de ses magasins ; aucun magasin n\'a de privilège, un établissement principal n\'étant qu\'une indication.',
            'tests' => [
                'tests/Feature/Societe/IdentiteSocieteTest.php::test_le_proprietaire_enregistre_l_identite_legale_de_la_societe',
                'tests/Feature/Societe/ParametresFiscauxSocieteTest.php::test_le_regime_de_la_societe_s_applique_a_tous_ses_magasins',
                'tests/Feature/Societe/ParametresFiscauxSocieteTest.php::test_un_changement_de_regime_s_inscrit_au_journal_de_chaque_magasin_avec_l_ancienne_et_la_nouvelle_valeur',
                'tests/Feature/Societe/ParametresFiscauxSocieteTest.php::test_un_parametre_inchange_n_est_pas_journalise',
                'tests/Feature/Societe/IdentiteSocieteTest.php::test_aucun_magasin_n_a_de_privilege_sur_les_reglages',
                'tests/Feature/Societe/MagasinResourceTest.php::test_l_etablissement_principal_n_a_aucun_effet_sur_les_reglages',
            ],
        ],
        'societe.code-du-magasin' => [
            'puce' => 'Société et établissements',
            'regle' => 'Chaque magasin a un code court, unique dans la société, définitif dès son premier document, inséré dans tous ses numéros (FAC-LYON1-2026-000001).',
            'tests' => [
                'tests/Feature/Societe/CreerEtablissementActionTest.php::test_le_code_demo_se_choisit_comme_un_autre_et_la_base_refuse_un_magasin_sans_siret',
                'tests/Feature/Societe/CreerEtablissementActionTest.php::test_le_code_est_unique_dans_la_societe_mais_libre_dans_une_autre',
                'tests/Feature/Societe/MagasinResourceTest.php::test_le_code_se_verrouille_au_premier_document_numerote',
                'tests/Feature/Societe/MagasinResourceTest.php::test_le_premier_document_d_un_autre_magasin_ne_rend_pas_le_code_definitif',
                'tests/Feature/Facturation/DocumentNumberingServiceTest.php::test_un_numero_de_document_porte_le_code_du_magasin_et_l_annee',
                'tests/Feature/Facturation/DocumentNumberingServiceTest.php::test_deux_magasins_du_meme_siren_ont_chacun_leur_serie_et_des_numeros_distincts',
            ],
        ],
        'societe.retour-dans-le-magasin-qui-a-vendu' => [
            'puce' => 'Société et établissements',
            'regle' => 'Un retour ou un paiement se fait dans le magasin qui a vendu.',
            'tests' => [
                'tests/Feature/Tenancy/TenantIsolationTest.php::test_un_magasin_de_la_meme_societe_ne_fait_pas_d_avoir_sur_une_vente_d_un_autre',
                'tests/Feature/Tenancy/TenantIsolationTest.php::test_un_magasin_de_la_meme_societe_n_encaisse_pas_une_vente_d_un_autre',
            ],
        ],
        'societe.siren-definitif-et-procedure' => [
            'puce' => 'Société et établissements',
            'regle' => 'Le SIREN d\'une société ne change jamais ; une erreur ou une usurpation de SIREN d\'une société validée ne se traite que par la procédure exceptionnelle de l\'éditeur, qui ne modifie ni ne supprime aucun document émis.',
            'tests' => [
                'tests/Feature/Editeur/SirenErroneTest.php::test_l_examen_liste_les_documents_concernes_sans_en_modifier_aucun',
                'tests/Feature/Editeur/SirenErroneTest.php::test_la_correction_exige_un_examen_concluant_a_une_erreur_et_deux_operateurs',
                'tests/Feature/Editeur/SirenErroneTest.php::test_aucun_document_emis_ne_change',
                'tests/Feature/Editeur/SirenErroneTest.php::test_la_correction_journalise_dans_chaque_magasin_et_garde_les_anciens_siret_reserves',
                'tests/Feature/Editeur/RevoquerSocieteTest.php::test_la_revocation_libere_le_siren_et_les_siret_sans_toucher_aux_documents',
            ],
        ],
        'societe.regularisation-apres-correction-du-siren' => [
            'puce' => 'Société et établissements',
            'regle' => 'Après une correction du SIREN, l\'avoir de régularisation reprend l\'émetteur figé de la facture d\'origine, avec sa mention, la facture rectificative porte le nouveau SIREN et est émise par un compte autorisé à vendre, jamais par le propriétaire, seulement après l\'avoir, dont elle reçoit le crédit réservé dans la transaction signée de son émission, et imprime la date de la livraison ou de la prestation d\'origine ; la contre-passation d\'un paiement de la facture régularisée reporte ce crédit sur elle, le dû se rouvrant sur la rectificative, et une facture régularisée ne se relance jamais ; aucun mouvement de stock ni encaissement compté deux fois.',
            'tests' => [
                'tests/Feature/Facturation/RegularisationDUneFactureTest.php::test_l_avoir_de_regularisation_porte_l_emetteur_choisi_par_l_editeur',
                'tests/Feature/Facturation/RegularisationDUneFactureTest.php::test_la_regularisation_ne_fait_aucun_mouvement_de_stock',
                'tests/Feature/Facturation/RegularisationDUneFactureTest.php::test_la_regularisation_ne_fait_jamais_payer_deux_fois',
                'tests/Feature/Facturation/RegularisationDUneFactureTest.php::test_une_regularisation_ne_declare_aucun_encaissement_supplementaire',
                'tests/Feature/Facturation/RegularisationDUneFactureTest.php::test_le_proprietaire_fait_l_avoir_de_regularisation_mais_jamais_la_facture_rectificative',
                'tests/Feature/Facturation/RegularisationDUneFactureTest.php::test_seules_les_factures_listees_par_l_examen_se_regularisent',
                'tests/Feature/Facturation/RegularisationDUneFactureTest.php::test_une_facture_de_plusieurs_lignes_a_deux_taux_se_regularise_ligne_par_ligne_au_centime',
                'tests/Feature/Facturation/RegularisationDUneFactureTest.php::test_un_retour_fait_avant_la_regularisation_reste_hors_de_l_avoir_et_de_la_rectificative',
                'tests/Feature/Facturation/RegularisationDUneFactureTest.php::test_la_rectificative_reprend_sans_recalcul_le_reste_des_lignes_rendues_par_plusieurs_avoirs',
                'tests/Feature/Facturation/RegularisationDUneFactureTest.php::test_tant_que_la_rectificative_manque_le_credit_lui_reste_reserve',
                'tests/Feature/Facturation/RegularisationDUneFactureTest.php::test_la_rectificative_signe_le_credit_reserve_de_l_avoir_de_regularisation',
                'tests/Feature/Facturation/RegularisationDUneFactureTest.php::test_la_rectificative_ne_s_emet_qu_apres_l_avoir_de_regularisation',
                'tests/Feature/Facturation/RegularisationDUneFactureTest.php::test_une_facture_payee_en_entier_se_rectifie_sans_rien_de_du',
                'tests/Feature/Facturation/RegularisationDUneFactureTest.php::test_une_facture_payee_en_partie_laisse_son_reste_du_a_la_rectificative',
                'tests/Feature/Facturation/RegularisationDUneFactureTest.php::test_une_contre_passation_avant_la_rectificative_se_regle_sur_le_credit_reserve',
                'tests/Feature/Facturation/RegularisationDUneFactureTest.php::test_la_contre_passation_d_un_paiement_de_la_facture_regularisee_rouvre_le_du_sur_la_rectificative',
                'tests/Feature/Facturation/RegularisationDUneFactureTest.php::test_la_contre_passation_du_seul_paiement_rouvre_toute_la_rectificative',
                'tests/Feature/Facturation/RegularisationDUneFactureTest.php::test_la_facture_regularisee_ne_se_relance_jamais_et_sa_rectificative_se_relance',
                'tests/Feature/Facturation/RegularisationDUneFactureConcurrenceTest.php::test_la_rectificative_demandee_avant_l_avoir_au_meme_instant_est_refusee',
                'tests/Feature/Facturation/RegularisationDUneFactureConcurrenceTest.php::test_deux_contre_passations_simultanees_reportent_le_credit_une_seule_fois',
            ],
        ],
        'societe.changement-de-siret' => [
            'puce' => 'Société et établissements',
            'regle' => 'Un changement de SIRET (déménagement) se fait par la société, contrôlé au répertoire Sirene, prend effet le jour même, garde le même magasin et son historique, et l\'ancien SIRET reste réservé ; un déménagement qui change le territoire passe par un nouveau magasin.',
            'tests' => [
                'tests/Feature/Societe/MagasinResourceTest.php::test_changer_le_siret_exige_sirene_garde_le_magasin_et_reserve_l_ancien',
                'tests/Feature/Societe/MagasinResourceTest.php::test_un_changement_de_siret_s_inscrit_au_jet_270_et_les_documents_emis_gardent_l_ancien',
                'tests/Feature/Societe/MagasinResourceTest.php::test_un_changement_d_adresse_qui_change_le_territoire_de_tva_est_refuse',
                'tests/Feature/Societe/TerritoireDuMagasinTest.php::test_un_nouvel_etablissement_d_un_autre_territoire_est_refuse_meme_au_meme_taux',
            ],
        ],
        'societe.cession-de-l-activite' => [
            'puce' => 'Société et établissements',
            'regle' => 'Le magasin cédé est fermé pour cession, son stock sort au coût moyen, journalisé, et cette valeur hors taxe est remise au propriétaire ; ni les factures, ni les paiements, ni les archives ne bougent.',
            'tests' => [
                'tests/Feature/Societe/FermerEtRouvrirMagasinTest.php::test_une_fermeture_pour_cession_sort_le_stock_au_cout_moyen_et_remet_la_valeur_hors_taxe',
                'tests/Feature/Editeur/AnnulerCessionTest.php::test_une_cession_annulee_rentre_le_stock_au_meme_cout_et_seulement_sans_operation_posterieure',
            ],
        ],

        // Vérification de la société.
        'verification.siren-unique-et-inscription' => [
            'puce' => 'Vérification de la société',
            'regle' => 'Un SIREN n\'appartient qu\'à une seule société dans tout PILIQI ; une société s\'inscrit avec son SIREN, son type d\'activité et l\'adresse e-mail et le mot de passe de son propriétaire, rien de plus.',
            'tests' => [
                'tests/Feature/Societe/InscriptionSocieteTest.php::test_la_demande_ne_demande_que_le_siren_le_type_d_activite_l_adresse_et_le_mot_de_passe',
                'tests/Feature/Societe/InscriptionSocieteTest.php::test_la_base_refuse_une_seconde_societe_du_meme_siren_tant_que_la_premiere_le_garde',
                'tests/Feature/Societe/InscriptionSocieteTest.php::test_une_seule_des_deux_demandes_du_meme_siren_devient_une_inscription',
                'tests/Feature/Societe/InscriptionConcurrenceTest.php::test_deux_inscriptions_simultanees_du_meme_siren_n_en_creent_qu_une',
                'tests/Feature/Societe/InscriptionSocieteTest.php::test_un_siren_a_cle_invalide_ou_fait_de_zeros_est_refuse',
                'tests/Feature/Societe/InscriptionSocieteTest.php::test_l_ecran_repond_pareil_que_l_adresse_soit_libre_ou_non',
            ],
        ],
        'verification.courrier-recommande' => [
            'puce' => 'Vérification de la société',
            'regle' => 'Une fois l\'adresse confirmée, PILIQI contrôle au répertoire Sirene que l\'entreprise existe et est active, lit à l\'INPI le représentant légal et l\'adresse officielle du siège, et y envoie une lettre recommandée au nom du représentant légal, avec un code unique, à usage unique, valable 30 jours, et un QR code qui ouvre la page où le saisir.',
            'tests' => [
                'tests/Feature/Societe/InscriptionSocieteTest.php::test_la_confirmation_cree_la_societe_qui_attend_son_code_et_envoie_le_courrier',
                'tests/Feature/Societe/InscriptionSocieteTest.php::test_une_entreprise_cessee_ou_un_numero_inconnu_est_refuse',
                'tests/Feature/Societe/VerificationSocieteTest.php::test_le_courrier_part_au_representant_legal_du_registre_a_l_adresse_officielle_du_siege',
                'tests/Feature/Societe/VerificationSocieteTest.php::test_une_personne_morale_dirigeante_recoit_le_courrier_a_l_attention_de_son_representant',
                'tests/Feature/Societe/VerificationSocieteTest.php::test_le_courrier_est_une_page_a4_avec_le_code_l_adresse_courte_et_un_qr_code_qui_n_ouvre_que_la_page',
                'tests/Feature/Societe/VerificationSocieteTest.php::test_le_code_est_hache_unique_valable_trente_jours_et_a_usage_unique',
                'tests/Feature/Societe/VerificationSocieteTest.php::test_la_page_du_code_s_ouvre_par_le_qr_code_avec_le_siren_rempli_et_connecte_le_proprietaire',
            ],
        ],
        'verification.saisie-du-code' => [
            'puce' => 'Vérification de la société',
            'regle' => 'Saisir le code valide la société qui s\'inscrit elle-même, seule preuve pour elle ; la personne qui le saisit devient propriétaire ; si ce n\'est pas la personne inscrite, tous les comptes créés avant sont retirés et l\'adresse qu\'elle choisit ne sert qu\'une fois confirmée.',
            'tests' => [
                'tests/Feature/Societe/VerificationSocieteTest.php::test_la_personne_inscrite_qui_saisit_le_code_valide_la_societe_et_garde_ses_comptes',
                'tests/Feature/Societe/VerificationSocieteTest.php::test_une_autre_personne_qui_saisit_le_code_devient_proprietaire_et_les_comptes_d_avant_sont_retires',
                'tests/Feature/Societe/VerificationSocieteTest.php::test_une_autre_personne_choisit_un_mot_de_passe_conforme_et_une_adresse_libre',
                'tests/Feature/Societe/VerificationSocieteTest.php::test_un_siren_inconnu_sans_courrier_ou_mal_forme_recoit_la_meme_reponse_qu_un_code_faux',
                'tests/Feature/Societe/VerificationSocieteTest.php::test_la_page_du_code_limite_les_saisies_par_adresse_ip',
                'tests/Feature/Societe/ValiderLaSocieteConcurrenceTest.php::test_deux_saisies_simultanees_du_bon_code_ne_valident_qu_une_fois',
            ],
        ],
        'verification.inscription-close-sans-code' => [
            'puce' => 'Vérification de la société',
            'regle' => 'Sans code au bout de 30 jours après son dernier courrier, ou par la procédure de l\'éditeur, l\'inscription est close, le SIREN libéré et l\'adresse de son propriétaire cesse d\'être une adresse de connexion ; un seul nouveau courrier peut être demandé, au plus tôt 15 jours après le premier, puis l\'éditeur traite le cas sur pièces, effacées dès sa décision.',
            'tests' => [
                'tests/Feature/Societe/VerificationSocieteTest.php::test_sans_code_trente_jours_apres_le_courrier_l_inscription_se_clot_et_libere_le_siren',
                'tests/Feature/Societe/VerificationSocieteTest.php::test_un_nouveau_courrier_repousse_la_cloture_a_trente_jours_apres_lui',
                'tests/Feature/Societe/VerificationSocieteTest.php::test_un_seul_nouveau_courrier_au_plus_tot_quinze_jours_apres_le_premier',
                'tests/Feature/Societe/VerificationSocieteTest.php::test_les_pieces_ne_se_deposent_qu_apres_le_nouveau_courrier',
                'tests/Feature/Societe/VerificationSocieteTest.php::test_les_pieces_deposees_sont_chiffrees_et_effacees_a_la_decision',
                'tests/Feature/Societe/VerificationSocieteTest.php::test_le_refus_de_l_editeur_clot_l_inscription_efface_les_pieces_et_libere_le_siren',
                'tests/Feature/Societe/InscriptionSocieteTest.php::test_l_adresse_d_une_inscription_close_recoit_le_lien_d_une_nouvelle_inscription',
                'tests/Feature/Societe/AdresseDeConnexionDuProprietaireTest.php::test_la_cloture_sans_code_retire_l_adresse_de_connexion_et_le_compte_s_ouvre_par_son_identifiant',
                'tests/Feature/Societe/AdresseDeConnexionDuProprietaireTest.php::test_la_cloture_previent_par_e_mail_l_adresse_retiree_sans_dire_l_identifiant',
            ],
        ],
        'verification.limite-des-courriers' => [
            'puce' => 'Vérification de la société',
            'regle' => 'Un courrier ne part qu\'après la confirmation de l\'adresse, une seule fois par SIREN tant qu\'une inscription attend, pour une entreprise active, dans la limite d\'inscriptions permise par adresse IP.',
            'tests' => [
                'tests/Feature/Societe/InscriptionSocieteTest.php::test_au_dela_de_cinq_courriers_par_jour_depuis_une_adresse_ip_la_confirmation_attend',
                'tests/Feature/Societe/InscriptionSocieteTest.php::test_un_tiers_ne_sature_pas_le_siren_d_une_entreprise',
                'tests/Feature/Societe/VerificationSocieteTest.php::test_un_nouveau_courrier_ne_part_que_pour_une_entreprise_encore_active_au_repertoire',
            ],
        ],
        'verification.avant-la-validation' => [
            'puce' => 'Vérification de la société',
            'regle' => 'Avant la validation, aucune opération commerciale réelle (ticket, facture, avoir, paiement, devis numéroté, PDF, e-mail à un client, transmission) : la société se configure (identité, magasins, équipe, catalogue, achats).',
            'tests' => [
                'tests/Feature/Societe/PorteDeValidationTest.php::test_une_societe_a_verifier_n_emet_ni_ticket_ni_facture_ni_avoir_ni_devis_numerote',
                'tests/Feature/Societe/PorteDeValidationTest.php::test_une_societe_a_verifier_n_enregistre_aucun_paiement_et_n_ecrit_a_aucun_client',
                'tests/Feature/Societe/PorteDeValidationTest.php::test_une_societe_a_verifier_se_configure_catalogue_equipe_parametres_et_achats',
                'tests/Feature/Societe/PorteDeValidationTest.php::test_le_registre_refuse_toute_vente_d_un_magasin_dont_la_societe_n_est_pas_validee',
                'tests/Feature/Societe/PorteDeValidationTest.php::test_aucun_pdf_d_un_magasin_ne_se_telecharge_avant_la_validation',
                'tests/Feature/Societe/VerificationSocieteTest.php::test_la_societe_se_valide_sans_aucun_magasin_et_ne_vend_rien_avant_son_premier_magasin',
            ],
        ],
        'verification.controle-sirene-et-territoire' => [
            'puce' => 'Vérification de la société',
            'regle' => 'Chaque nouveau magasin, changement de SIRET ou réouverture est contrôlé au répertoire Sirene avant toute vente ; le premier contrôle concluant fixe le territoire, lu à la commune de l\'établissement, qui ne change plus ; une revérification qui lit un autre territoire alerte sans rien changer ; l\'éditeur corrige un territoire mal lu tant qu\'aucun document n\'est numéroté.',
            'tests' => [
                'tests/Feature/Societe/TerritoireDuMagasinTest.php::test_la_creation_fixe_le_territoire_lu_a_la_commune_de_l_etablissement',
                'tests/Feature/Societe/TerritoireDuMagasinTest.php::test_un_magasin_cree_quand_l_insee_ne_repond_pas_ne_numerote_rien',
                'tests/Feature/Societe/TerritoireDuMagasinTest.php::test_la_base_et_le_modele_refusent_de_changer_un_territoire_fixe',
                'tests/Feature/Societe/TerritoireDuMagasinTest.php::test_une_reverification_qui_lit_un_autre_territoire_alerte_sans_rien_changer',
                'tests/Feature/Societe/TerritoireDuMagasinTest.php::test_l_editeur_corrige_un_territoire_mal_lu_avant_le_premier_document_numerote_et_jamais_apres',
                'tests/Feature/Societe/TerritoireDuMagasinTest.php::test_apres_un_document_numerote_le_siret_libere_par_l_editeur_sert_a_un_nouveau_magasin',
                'tests/Feature/Societe/PorteDeValidationTest.php::test_un_magasin_dont_l_etablissement_n_est_pas_verifie_ne_vend_pas',
                'tests/Feature/Societe/TerritoireDuMagasinTest.php::test_un_etablissement_en_diffusion_partielle_prend_le_territoire_de_sa_commune',
                'tests/Feature/Societe/TerritoireDuMagasinTest.php::test_un_etablissement_qu_aucune_commune_francaise_ne_situe_est_refuse',
                'tests/Feature/Societe/TerritoireDuMagasinTest.php::test_un_etablissement_d_une_collectivite_d_outre_mer_est_refuse_par_sa_commune',
                'tests/Feature/Societe/CreerEtablissementActionTest.php::test_hors_des_territoires_geres_le_magasin_est_refuse',
            ],
        ],
        'verification.reverification-et-ecarts' => [
            'puce' => 'Vérification de la société',
            'regle' => 'Une revérification négative après la validation alerte le propriétaire et l\'éditeur sans rien bloquer ; chaque écart relevé reste, une seule fois, dans l\'« À faire » de l\'espace de la société jusqu\'à « C\'est vérifié », geste inscrit au journal d\'audit.',
            'tests' => [
                'tests/Feature/Societe/VerificationSocieteTest.php::test_une_reverification_negative_n_arrete_ni_les_ventes_ni_les_paiements',
                'tests/Feature/Societe/ReverifierSireneTest.php::test_une_adresse_ou_une_categorie_differente_se_signale_au_proprietaire_et_a_l_editeur',
                'tests/Feature/Societe/AFaireDeLEspaceDeLaSocieteTest.php::test_un_ecart_dit_verifie_ne_revient_pas_a_la_reverification_suivante_qui_relit_le_meme',
                'tests/Feature/Societe/AFaireDeLEspaceDeLaSocieteTest.php::test_l_ecart_au_repertoire_sirene_reste_jusqu_a_c_est_verifie_par_qui_gere_ce_magasin',
            ],
        ],

        // Type d'activité.
        'type.choix-a-l-inscription' => [
            'puce' => 'Type d\'activité',
            'regle' => 'À l\'inscription, un menu sans valeur par défaut fait choisir le type d\'activité, dans l\'ordre « Commerce ou atelier », « Services, sans vente d\'articles », « Cabinet d\'expertise comptable » ; le choix se confirme sur la page du lien, où il peut encore changer, avec une case qui dit qu\'il sera définitif.',
            'tests' => [
                'tests/Feature/Societe/TypeDActiviteTest.php::test_le_menu_propose_les_trois_types_dans_l_ordre_sans_valeur_par_defaut',
                'tests/Feature/Societe/TypeDActiviteTest.php::test_la_demande_sans_type_ou_avec_un_type_inconnu_est_refusee',
                'tests/Feature/Societe/TypeDActiviteTest.php::test_la_page_du_lien_rappelle_le_type_et_permet_de_le_changer_sans_nouvel_e_mail',
                'tests/Feature/Societe/TypeDActiviteTest.php::test_la_confirmation_sans_la_case_du_choix_definitif_ne_cree_rien',
                'tests/Feature/Societe/TypeDActiviteTest.php::test_la_societe_nait_avec_le_type_confirme_et_societe_inscrite_retient_le_type_et_le_code',
            ],
        ],
        'type.definitif' => [
            'puce' => 'Type d\'activité',
            'regle' => 'Le type devient définitif à la création de la société : aucun écran ni aucune procédure ne le change et la base refuse toute modification ; une inscription faite avec un mauvais type se clôt, et la même personne se réinscrit sous un autre compte.',
            'tests' => [
                'tests/Feature/Authorization/GardesDesTypesDActiviteTest.php::test_la_base_refuse_un_type_inconnu_et_toute_modification_du_type',
                'tests/Feature/Societe/TypeDActiviteTest.php::test_la_verification_et_l_identite_rappellent_le_type_sans_permettre_de_le_changer',
                'tests/Feature/Societe/TypeDActiviteTest.php::test_apres_une_cloture_pour_type_errone_la_meme_personne_se_reinscrit_avec_le_meme_siren_la_meme_adresse_et_un_autre_type',
            ],
        ],
        'type.code-d-activite' => [
            'puce' => 'Type d\'activité',
            'regle' => 'Le code d\'activité lu au répertoire Sirene ne bloque que le cabinet (69.20Z, un code absent ou d\'une autre nomenclature étant contrôlé par l\'éditeur) ; pour les autres types, il n\'affiche que des avertissements.',
            'tests' => [
                'tests/Feature/Societe/TypeDActiviteTest.php::test_un_cabinet_hors_69_20z_est_refuse_au_formulaire_et_a_la_confirmation_sans_courrier_et_le_siren_reste_libre',
                'tests/Feature/Societe/TypeDActiviteTest.php::test_un_cabinet_sans_code_ou_d_une_autre_nomenclature_n_est_pas_refuse',
                'tests/Feature/Societe/TypeDActiviteTest.php::test_les_avertissements_du_code_d_activite_ne_bloquent_jamais',
                'tests/Feature/Societe/TypeDActiviteTest.php::test_aucun_avertissement_pour_un_code_absent_ou_d_une_autre_nomenclature',
                'tests/Feature/Societe/TypeDActiviteTest.php::test_le_rappel_du_choix_definitif_prend_en_charge_la_franchise_en_base_et_garde_le_refus_des_activites_exonerees',
            ],
        ],
        'type.familles-d-autorisations' => [
            'puce' => 'Type d\'activité',
            'regle' => 'Les autorisations de magasin se rangent en deux familles, « articles » et « commune », portées par le référentiel en base ; dans une société de services, les autorisations de la famille « articles » n\'existent pas.',
            'tests' => [
                'tests/Feature/Authorization/AutorisationsSelonLeTypeTest.php::test_chaque_autorisation_est_dans_une_seule_famille_et_le_referentiel_en_base_porte_la_sienne',
                'tests/Feature/Authorization/AutorisationsSelonLeTypeTest.php::test_sans_articles_aucun_role_n_a_d_autorisation_d_articles',
                'tests/Feature/Authorization/AutorisationsSelonLeTypeTest.php::test_les_cases_proposees_cochables_et_precochees_sont_celles_du_type',
                'tests/Feature/Authorization/AutorisationsSelonLeTypeTest.php::test_la_base_refuse_une_case_d_articles_dans_une_societe_sans_articles',
                'tests/Feature/Authorization/AutorisationsSelonLeTypeTest.php::test_les_services_se_voient_se_creent_et_se_modifient_par_leurs_propres_autorisations',
                'tests/Feature/Authorization/AutorisationsSelonLeTypeTest.php::test_le_commerce_garde_toutes_les_autorisations_d_aujourd_hui',
            ],
        ],
        'type.societe-de-services' => [
            'puce' => 'Type d\'activité',
            'regle' => 'Une société de services n\'a ni produits, ni stock, ni achats de marchandises, ni avoirs fournisseur, ni inventaire d\'ouverture, ni barème, ni vente sans stock, ni écran des fournisseurs, ni natures d\'opération qui portent sur des biens ; la base refuse ses produits, factures d\'achat, avoirs fournisseur et inventaires d\'ouverture.',
            'tests' => [
                'tests/Feature/Authorization/GardesDesTypesDActiviteTest.php::test_la_base_refuse_produit_facture_d_achat_avoir_fournisseur_et_inventaire_sans_articles',
                'tests/Feature/Filament/EcransSelonLeTypeTest.php::test_sans_articles_la_navigation_n_a_ni_produits_ni_achats_ni_fournisseurs_ni_inventaire_ni_prix_de_vente',
                'tests/Feature/Filament/EcransSelonLeTypeTest.php::test_sans_articles_les_adresses_des_ecrans_d_articles_repondent_403',
                'tests/Feature/Filament/EcransSelonLeTypeTest.php::test_sans_articles_la_caisse_les_devis_et_les_factures_n_ajoutent_que_des_services',
                'tests/Feature/Filament/EcransSelonLeTypeTest.php::test_sans_articles_seules_les_natures_sans_biens_sont_proposees_et_acceptees_au_brouillon',
                'tests/Feature/Filament/EcransSelonLeTypeTest.php::test_sans_articles_les_apercus_de_stock_n_apparaissent_pas',
                'tests/Feature/Facturation/AssuranceProfessionnelleTest.php::test_sans_assurance_un_devis_se_numerote_et_une_vente_s_emet_dans_le_commerce_et_les_services',
            ],
        ],
        'type.cabinet-sans-magasin' => [
            'puce' => 'Type d\'activité',
            'regle' => 'Un cabinet d\'expertise comptable n\'a aucun magasin et ne configure que son identité et ses collaborateurs ; la base refuse un magasin dans un cabinet.',
            'tests' => [
                'tests/Feature/Societe/TypeDActiviteTest.php::test_un_cabinet_n_a_jamais_de_magasin',
                'tests/Feature/Societe/TypeDActiviteTest.php::test_un_cabinet_ne_configure_que_son_identite_et_ses_collaborateurs_ni_equipe_de_magasin_ni_reglages_fiscaux',
                'tests/Feature/Authorization/GardesDesTypesDActiviteTest.php::test_la_base_refuse_un_magasin_dans_un_cabinet',
                'tests/Feature/Societe/TypeDActiviteTest.php::test_les_textes_de_la_verification_ne_parlent_a_un_cabinet_ni_de_magasins_ni_de_demonstration',
            ],
        ],
        'type.lu-pour-la-societe-courante' => [
            'puce' => 'Type d\'activité',
            'regle' => 'Le type ne se lit que pour la société courante ou celle du magasin courant, hors les lectures d\'un cabinet listées dans « Produit » ; le type d\'une société ne change rien dans une autre.',
            'tests' => [
                'tests/Feature/Tenancy/IsolationDesSocietesTest.php::test_le_type_d_une_societe_ne_change_rien_dans_une_autre',
                'tests/Feature/Authorization/AutorisationsSelonLeTypeTest.php::test_le_jet_130_ne_liste_que_les_autorisations_du_type',
            ],
        ],

        // Cabinets d'expertise comptable.
        'cabinets.fiche-de-fournisseur-dans-un-magasin-ouvert' => [
            'puce' => 'Cabinets d\'expertise comptable',
            'regle' => 'Une fiche de fournisseur, de la société, nomme qui l\'a créée et qui l\'a modifiée en dernier, et le magasin de chacune de ces écritures, nul pour l\'espace de la société ; la base refuse qu\'un compte d\'un cabinet lié ou un expert-comptable de la société y écrive dans un magasin que le client ne lui ouvre pas, ou hors d\'un magasin.',
            'tests' => [
                'tests/Feature/Cabinets/MagasinsOuvertsAuCabinetTest.php::test_la_base_refuse_une_fiche_de_fournisseur_ecrite_dans_un_magasin_non_choisi',
                'tests/Feature/Cabinets/MagasinsOuvertsAuCabinetTest.php::test_la_base_refuse_d_ecrire_une_fiche_de_fournisseur_au_nom_d_un_auteur_qui_n_ouvre_plus_le_magasin',
                'tests/Feature/Cabinets/MagasinsOuvertsAuCabinetTest.php::test_un_expert_comptable_modifie_dans_un_magasin_ouvert_une_fiche_creee_dans_un_magasin_ferme_a_lui',
                'tests/Feature/Cabinets/MagasinsOuvertsAuCabinetTest.php::test_la_base_refuse_l_auteur_d_une_ecriture_dans_un_magasin_qui_ne_lui_est_pas_ouvert_quel_que_soit_le_magasin_de_la_creation',
                'tests/Feature/Cabinets/MagasinsOuvertsAuCabinetTest.php::test_la_creation_d_une_fiche_ne_se_deplace_pas_vers_un_magasin_que_le_client_n_ouvre_pas_a_son_auteur',
                'tests/Feature/Cabinets/MagasinsOuvertsAuCabinetTest.php::test_un_collaborateur_sans_lien_actif_ou_un_expert_comptable_dont_la_declaration_a_pris_fin_n_ecrit_aucune_fiche',
                'tests/Feature/Cabinets/MagasinsOuvertsAuCabinetTest.php::test_la_garde_refuse_une_colonne_du_magasin_absente_a_l_ecriture_et_a_la_pose',
                'tests/Feature/Contacts/FournisseursDeLEspaceDeLaSocieteTest.php::test_la_base_refuse_hors_d_un_magasin_un_compte_d_un_cabinet',
                'tests/Feature/Cabinets/MagasinsOuvertsAuCabinetTest.php::test_chaque_table_ou_un_compte_agit_dans_un_magasin_porte_la_garde_des_magasins_ouverts',
            ],
        ],
        'cabinets.inscription-et-verification' => [
            'puce' => 'Cabinets d\'expertise comptable',
            'regle' => 'Un cabinet s\'inscrit et se valide comme toute société qui s\'inscrit elle-même, avec le code d\'activité 69.20Z contrôlé avant tout courrier, et son inscription au tableau de l\'Ordre vérifiée par l\'annuaire de l\'Ordre ou, à défaut, une fois par l\'éditeur ; son propriétaire arrive dans l\'espace du cabinet, sur sa liste d\'étapes.',
            'tests' => [
                'tests/Feature/Cabinets/CabinetInscriptionTest.php::test_un_cabinet_inscrit_a_sa_ligne_cabinets_avec_le_code_lu_et_son_activite_controlee',
                'tests/Feature/Cabinets/CabinetInscriptionTest.php::test_une_nomenclature_inconnue_laisse_l_activite_a_controler_par_l_editeur',
                'tests/Feature/Cabinets/CabinetInscriptionTest.php::test_le_proprietaire_d_un_cabinet_arrive_dans_l_espace_du_cabinet_et_jamais_dans_l_espace_societe',
                'tests/Feature/Cabinets/CabinetInscriptionTest.php::test_la_liste_d_etapes_du_cabinet_ne_parle_pas_de_magasins_et_finit_par_sa_demonstration',
                'tests/Feature/Cabinets/VerificationOrdreTest.php::test_avec_l_annuaire_automatique_l_ordre_se_verifie_au_meme_siren',
                'tests/Feature/Cabinets/VerificationOrdreTest.php::test_une_inscription_absente_ou_radiee_de_l_annuaire_est_refusee_sans_rien_verifier',
                'tests/Feature/Cabinets/VerificationOrdreTest.php::test_sans_annuaire_automatique_la_demande_alerte_l_editeur_et_attend_sa_procedure',
            ],
        ],
        'cabinets.rien-avant-d-etre-verifie-et-actif' => [
            'puce' => 'Cabinets d\'expertise comptable',
            'regle' => 'Tant que le cabinet n\'est pas validé, contrôlé 69.20Z, vérifié à l\'Ordre et actif, il n\'invite, ne lie, ne voit ni n\'ouvre aucun client, son propriétaire pouvant seulement mettre fin à ses liens et retirer ses invitations et demandes ouvertes ; tant qu\'il est suspendu, aucun client n\'accepte son invitation ni sa demande, qu\'il peut seulement refuser.',
            'tests' => [
                'tests/Feature/Cabinets/VerificationOrdreTest.php::test_tant_que_le_cabinet_n_est_pas_verifie_il_n_invite_ni_ne_lie_aucun_client',
                'tests/Feature/Cabinets/ClientsConfiesTest.php::test_un_cabinet_qui_n_est_plus_verifie_ne_confie_aucun_client',
                'tests/Feature/Cabinets/InvitationsTest.php::test_l_invitation_ne_part_pas_si_le_cabinet_n_est_plus_verifie_au_moment_de_l_envoi',
                'tests/Feature/Cabinets/InvitationsTest.php::test_un_cabinet_suspendu_ou_resilie_retire_ses_invitations_et_ses_demandes_ouvertes',
                'tests/Feature/Cabinets/FinDuLienTest.php::test_un_cabinet_suspendu_met_fin_a_un_lien_mais_ne_modifie_plus_son_identite',
                'tests/Feature/Cabinets/CabinetSuspenduTest.php::test_l_invitation_d_un_cabinet_suspendu_ne_s_accepte_pas_mais_se_refuse',
                'tests/Feature/Cabinets/CabinetSuspenduTest.php::test_la_demande_de_lien_d_un_cabinet_suspendu_ne_s_accepte_pas_mais_se_refuse',
                'tests/Feature/Cabinets/CabinetSuspenduTest.php::test_un_cabinet_suspendu_n_invite_ni_n_accepte_aucune_demande',
            ],
        ],
        'cabinets.correction-revocation-radiation' => [
            'puce' => 'Cabinets d\'expertise comptable',
            'regle' => 'Une correction du SIREN d\'un cabinet remet à faire le contrôle 69.20Z et la vérification à l\'Ordre ; sa révocation, ou sa radiation de l\'Ordre constatée par l\'éditeur, met fin à tous ses liens, clients et cabinet prévenus.',
            'tests' => [
                'tests/Feature/Editeur/SirenErroneTest.php::test_le_siren_d_un_cabinet_se_corrige_et_remet_a_faire_son_controle_69_20z_et_sa_verification_a_l_ordre',
                'tests/Feature/Editeur/RevoquerSocieteTest.php::test_la_revocation_d_un_cabinet_met_fin_a_tous_ses_liens_et_previent_clients_et_cabinet',
                'tests/Feature/Editeur/RevoquerSocieteTest.php::test_la_revocation_d_un_cabinet_retire_ses_demandes_et_ses_invitations_ouvertes',
                'tests/Feature/Editeur/ProceduresTest.php::test_la_radiation_d_un_cabinet_constatee_par_l_editeur_met_fin_a_tous_ses_liens',
            ],
        ],
        'cabinets.collaborateurs' => [
            'puce' => 'Cabinets d\'expertise comptable',
            'regle' => 'Un cabinet n\'a ni magasin, ni administrateur, ni membre : son propriétaire, qui voit tous ses clients, et ses collaborateurs, dont il crée, suspend, réactive, retire et réintègre seul les comptes et redonne l\'accès, en présence du collaborateur, et à qui il confie chaque client lié ; sa propriété se transmet à un collaborateur actif.',
            'tests' => [
                'tests/Feature/Cabinets/CollaborateursTest.php::test_seul_le_proprietaire_du_cabinet_cree_suspend_reactive_retire_et_reintegre_un_collaborateur',
                'tests/Feature/Cabinets/CollaborateursTest.php::test_un_collaborateur_ne_peut_pas_se_connecter_avec_son_identifiant_faute_de_poste_reconnu',
                'tests/Feature/Cabinets/CollaborateursTest.php::test_seul_le_proprietaire_du_cabinet_redonne_l_acces_a_un_collaborateur_et_seulement_en_sa_presence',
                'tests/Feature/Cabinets/CollaborateursTest.php::test_la_base_refuse_un_collaborateur_hors_d_un_cabinet_et_un_administrateur_ou_un_membre_dans_un_cabinet',
                'tests/Feature/Cabinets/CollaborateursTest.php::test_la_propriete_d_un_cabinet_se_transmet_a_un_collaborateur_qui_suit_le_lien',
                'tests/Feature/Cabinets/ClientsConfiesTest.php::test_le_proprietaire_du_cabinet_confie_et_retire_un_client_et_l_acces_suit_aussitot',
                'tests/Feature/Cabinets/ClientsConfiesTest.php::test_un_collaborateur_ne_confie_rien',
            ],
        ],
        'cabinets.comptes-du-cabinet-chez-le-client' => [
            'puce' => 'Cabinets d\'expertise comptable',
            'regle' => 'Un compte d\'un cabinet n\'est jamais membre de la société d\'un client, n\'y a ni affectation, ni case, ni autorisation de société, et n\'entre chez un client que par le lien de son cabinet ; un collaborateur ne voit que les clients qui lui sont confiés, et y ouvre chaque magasin comme s\'il y était connecté, selon les autorisations du client.',
            'tests' => [
                'tests/Feature/Cabinets/CollaborateursTest.php::test_la_base_refuse_une_affectation_ou_une_autorisation_de_societe_a_un_collaborateur',
                'tests/Feature/Cabinets/CollaborateursTest.php::test_un_collaborateur_n_ouvre_jamais_l_espace_societe_et_ne_change_jamais_de_role',
                'tests/Feature/Cabinets/AccesDuCollaborateurChezLeClientTest.php::test_un_collaborateur_ouvre_les_magasins_des_clients_confies_comme_s_il_y_etait_connecte',
                'tests/Feature/Cabinets/AccesDuCollaborateurChezLeClientTest.php::test_un_collaborateur_ne_voit_pas_un_client_qui_ne_lui_est_pas_confie_et_le_proprietaire_du_cabinet_les_voit_tous',
                'tests/Feature/Cabinets/AccesDuCollaborateurChezLeClientTest.php::test_un_collaborateur_n_ouvre_ni_l_espace_de_la_societe_du_client_ni_sa_caisse',
                'tests/Feature/Cabinets/AccesDuCollaborateurChezLeClientTest.php::test_un_collaborateur_ne_lit_ni_le_journal_d_audit_ni_les_traces_ip_et_navigateur_du_client',
            ],
        ],
        'cabinets.espace-du-cabinet' => [
            'puce' => 'Cabinets d\'expertise comptable',
            'regle' => 'L\'espace du cabinet est un panneau à lui : la liste de ses clients liés, un tableau de bord qui les réunit dans la limite de ce que chacun autorise, et l\'accès à chaque client.',
            'tests' => [
                'tests/Feature/Cabinets/PanneauCabinetTest.php::test_chaque_page_et_ressource_du_panneau_cabinet_declare_son_acces_et_a_une_policy',
                'tests/Feature/Cabinets/PanneauCabinetTest.php::test_un_compte_d_une_societe_qui_n_est_pas_un_cabinet_n_ouvre_jamais_le_panneau_cabinet',
                'tests/Feature/Cabinets/PanneauCabinetTest.php::test_un_collaborateur_voit_les_pages_du_cabinet_sans_les_actions_du_proprietaire',
                'tests/Feature/Cabinets/TableauDeBordDuCabinetTest.php::test_le_tableau_de_bord_reunit_les_clients_ouverts_au_compte_et_rien_d_autre',
                'tests/Feature/Cabinets/TableauDeBordDuCabinetTest.php::test_les_factures_a_encaisser_ne_se_montrent_que_pour_les_clients_qui_accordent_les_factures_de_toute_l_equipe',
                'tests/Feature/Cabinets/TableauDeBordDuCabinetTest.php::test_les_totaux_se_calculent_en_centimes_sans_nom_de_client_ni_numero_de_document',
            ],
        ],
        'cabinets.invitation-d-un-siren' => [
            'puce' => 'Cabinets d\'expertise comptable',
            'regle' => 'Seul le propriétaire du cabinet invite, uniquement par le SIREN du client et l\'adresse à laquelle part le lien, en redonnant son mot de passe ; l\'e-mail nomme le cabinet ; une invitation sans réponse expire après 7 jours et se retire tant qu\'elle n\'est pas acceptée ; un SIREN inscrit comme cabinet est refusé (« Ce SIREN ne peut pas être invité par votre cabinet. »).',
            'tests' => [
                'tests/Feature/Cabinets/InvitationsTest.php::test_le_proprietaire_du_cabinet_invite_un_siren_libre_et_actif_en_redonnant_son_mot_de_passe',
                'tests/Feature/Cabinets/InvitationsTest.php::test_un_mot_de_passe_faux_n_envoie_aucune_invitation',
                'tests/Feature/Cabinets/InvitationsTest.php::test_le_cabinet_n_invite_que_par_un_siren',
                'tests/Feature/Cabinets/InvitationsTest.php::test_l_e_mail_d_invitation_nomme_le_cabinet_et_le_siren_invite',
                'tests/Feature/Cabinets/InvitationsTest.php::test_une_invitation_expire_apres_sept_jours',
                'tests/Feature/Cabinets/InvitationsTest.php::test_le_cabinet_retire_une_invitation_ouverte_et_son_lien_ne_vaut_plus',
                'tests/Feature/Cabinets/InvitationsTest.php::test_un_siren_tenu_par_un_cabinet_est_refuse_par_un_message_neutre',
                'tests/Feature/Cabinets/IsolationDesCabinetsTest.php::test_seul_le_proprietaire_du_cabinet_voit_et_retire_ses_invitations',
            ],
        ],
        'cabinets.invitation-d-une-entreprise-non-inscrite' => [
            'puce' => 'Cabinets d\'expertise comptable',
            'regle' => 'Une entreprise pas encore inscrite est contrôlée au répertoire Sirene à l\'invitation puis à l\'acceptation ; en acceptant, la personne choisit son mot de passe et le type d\'activité, jamais « Cabinet d\'expertise comptable », et devient propriétaire de la société, validée sans courrier, la preuve étant l\'invitation ; les données légales sont lues à l\'INPI, ou à défaut au répertoire Sirene.',
            'tests' => [
                'tests/Feature/Cabinets/InvitationsTest.php::test_une_entreprise_cessee_ou_inconnue_n_est_pas_invitee',
                'tests/Feature/Cabinets/AccepterLInvitationTest.php::test_accepter_l_invitation_cree_la_societe_validee_sans_courrier_avec_la_preuve_de_l_invitation_du_cabinet',
                'tests/Feature/Cabinets/AccepterLInvitationTest.php::test_l_identite_de_la_societe_est_lue_au_registre_national_a_l_acceptation',
                'tests/Feature/Cabinets/AccepterLInvitationTest.php::test_un_siren_inconnu_du_registre_ou_sans_representant_legal_s_accepte_avec_l_identite_du_repertoire_sirene',
                'tests/Feature/Cabinets/AccepterLInvitationTest.php::test_un_registre_national_injoignable_refuse_l_acceptation_sans_rien_creer_et_l_invitation_reste_ouverte',
                'tests/Feature/Cabinets/AccepterLInvitationTest.php::test_l_acceptation_sans_type_avec_le_type_cabinet_ou_sans_la_case_ne_cree_rien',
            ],
        ],
        'cabinets.societe-deja-inscrite' => [
            'puce' => 'Cabinets d\'expertise comptable',
            'regle' => 'Quand le SIREN invité est déjà pris, l\'invitation devient une demande de rattachement, dont la page montre le cabinet et ses choix (accepter par défaut, en ajustant, ou refuser) ; tant que le lien n\'est pas actif, le cabinet ne connaît de cette société que le SIREN qu\'il a saisi ; le propriétaire d\'une société peut aussi désigner un cabinet vérifié, cherché par SIREN ou par nom, et le lien naît quand le cabinet accepte ; une demande sans réponse expire après 7 jours.',
            'tests' => [
                'tests/Feature/Cabinets/InvitationsTest.php::test_un_siren_pris_envoie_a_l_adresse_saisie_une_demande_de_rattachement_qui_nomme_le_cabinet',
                'tests/Feature/Cabinets/LiensAvecUneSocieteInscriteTest.php::test_la_page_de_rattachement_accepte_avec_les_autorisations_par_defaut_ou_ajustees_ou_refuse',
                'tests/Feature/Cabinets/LiensAvecUneSocieteInscriteTest.php::test_le_proprietaire_d_une_societe_trouve_un_cabinet_verifie_par_siren_ou_par_nom_sans_casse_ni_accents',
                'tests/Feature/Cabinets/LiensAvecUneSocieteInscriteTest.php::test_la_recherche_ne_montre_ni_un_cabinet_non_verifie_ni_une_societe_qui_n_est_pas_un_cabinet_et_se_limite_a_vingt',
                'tests/Feature/Cabinets/LiensAvecUneSocieteInscriteTest.php::test_designer_un_cabinet_envoie_la_demande_et_le_lien_nait_quand_le_cabinet_accepte',
                'tests/Feature/Cabinets/LiensAvecUneSocieteInscriteTest.php::test_la_page_de_rattachement_d_une_autre_societe_ou_d_une_demande_close_est_neutre',
                'tests/Feature/Cabinets/CabinetsConcurrenceTest.php::test_une_invitation_d_un_siren_pris_et_une_designation_simultanees_ne_creent_qu_une_demande',
            ],
        ],
        'cabinets.rattachement-sans-validation' => [
            'puce' => 'Cabinets d\'expertise comptable',
            'regle' => 'Un rattachement ne valide jamais une société qui attend son code ; le lien et les demandes d\'une société non validée prennent fin quand son inscription est close ou qu\'une autre personne saisit le code, et le cabinet en est prévenu.',
            'tests' => [
                'tests/Feature/Cabinets/LiensAvecUneSocieteInscriteTest.php::test_un_rattachement_ne_valide_jamais_une_societe_qui_attend_son_code',
                'tests/Feature/Cabinets/LiensAvecUneSocieteInscriteTest.php::test_un_lien_prend_fin_quand_une_autre_personne_saisit_le_code_du_courrier',
                'tests/Feature/Cabinets/LiensAvecUneSocieteInscriteTest.php::test_un_lien_prend_fin_quand_l_inscription_est_close_sans_validation',
                'tests/Feature/Cabinets/LiensAvecUneSocieteInscriteTest.php::test_la_cloture_d_une_inscription_previent_le_cabinet_de_la_fin_de_sa_demande_sans_le_motif',
            ],
        ],
        'cabinets.autorisations-accordees-par-le-client' => [
            'puce' => 'Cabinets d\'expertise comptable',
            'regle' => 'Par défaut, le cabinet a, dans chacun des magasins du client, présents et futurs, toutes les autorisations de consultation, jamais le journal d\'audit ni les traces ; le propriétaire du client en retire et, pour un client « Commerce ou atelier », en ajoute parmi celles des achats et du stock, jamais celles de la vente, de la gestion des comptes, des réglages ou de la caisse ; « voir les factures » et « voir les clôtures » sont une seule case.',
            'tests' => [
                'tests/Feature/Cabinets/AutorisationsDuCabinetTest.php::test_par_defaut_le_cabinet_a_les_consultations_dans_chaque_magasin_du_client',
                'tests/Feature/Cabinets/AutorisationsDuCabinetTest.php::test_le_cabinet_lit_un_magasin_cree_apres_le_lien',
                'tests/Feature/Cabinets/AutorisationsDuCabinetTest.php::test_le_proprietaire_du_client_retire_des_consultations_et_ajoute_des_autorisations_d_achat_et_de_stock',
                'tests/Feature/Cabinets/AutorisationsDuCabinetTest.php::test_voir_les_factures_ou_les_clotures_accorde_toutes_celles_du_magasin_et_jamais_l_une_sans_l_autre',
                'tests/Feature/Cabinets/AutorisationsDuCabinetTest.php::test_aucune_autorisation_de_vente_de_compte_de_reglage_ni_de_caisse_ne_s_accorde_au_cabinet',
                'tests/Feature/Cabinets/AutorisationsDuCabinetTest.php::test_un_client_de_services_ne_propose_ni_n_accorde_aucune_autorisation_d_articles',
                'tests/Feature/Cabinets/AutorisationsDuCabinetTest.php::test_chaque_reglage_des_autorisations_s_inscrit_au_jet_130_de_chaque_magasin_et_aux_deux_journaux',
                'tests/Feature/Authorization/GardesDesCabinetsEnBaseTest.php::test_la_base_refuse_une_autorisation_hors_du_cabinet_ou_sur_un_lien_ni_actif_ni_declare',
                'tests/Feature/Authorization/GardesDesCabinetsEnBaseTest.php::test_la_base_refuse_une_autorisation_d_articles_pour_un_client_sans_articles',
            ],
        ],
        'cabinets.magasins-choisis' => [
            'puce' => 'Cabinets d\'expertise comptable',
            'regle' => 'Le propriétaire du client choisit les magasins que voit son cabinet ou son expert-comptable déclaré : tous, présents et futurs, ou une sélection d\'au moins un magasin, avec une seule liste de cases ; un magasin non choisi n\'est ni listé, ni ouvert, ni compté, et chaque changement s\'inscrit aux journaux et au JET 130.',
            'tests' => [
                'tests/Feature/Cabinets/MagasinsOuvertsAuCabinetTest.php::test_un_magasin_non_choisi_n_est_ni_liste_ni_ouvert_et_tous_les_magasins_couvre_les_futurs',
                'tests/Feature/Cabinets/MagasinsOuvertsAuCabinetTest.php::test_le_tableau_de_bord_et_la_fiche_du_client_ignorent_un_magasin_non_choisi',
                'tests/Feature/Cabinets/MagasinsOuvertsAuCabinetTest.php::test_retirer_un_magasin_ferme_son_acces_et_s_inscrit_au_jet_130_et_aux_deux_journaux',
                'tests/Feature/Cabinets/MagasinsOuvertsAuCabinetTest.php::test_une_selection_vide_ou_un_magasin_d_une_autre_societe_sont_refuses',
                'tests/Feature/Cabinets/MagasinsOuvertsAuCabinetTest.php::test_la_base_refuse_une_autorisation_du_cabinet_utilisee_dans_un_magasin_non_choisi',
            ],
        ],
        'cabinets.au-nom-de-la-personne-et-du-cabinet' => [
            'puce' => 'Cabinets d\'expertise comptable',
            'regle' => 'Chaque action d\'un compte du cabinet ou d\'un expert-comptable de la société chez un client se fait en son nom, suivi du nom du cabinet, et suit les règles du client.',
            'tests' => [
                'tests/Feature/Tenancy/NomPourLHistoriqueTest.php::test_le_nom_fige_d_un_compte_de_cabinet_porte_le_nom_du_cabinet_au_moment_de_l_operation',
                'tests/Feature/Cabinets/AccesDuCollaborateurChezLeClientTest.php::test_un_collaborateur_telecharge_les_pdf_et_exporte_le_journal_a_son_nom_avec_celui_du_cabinet',
                'tests/Feature/Cabinets/AccesDuCollaborateurChezLeClientTest.php::test_deux_collaborateurs_du_meme_cabinet_signent_chacun_leurs_consultations',
                'tests/Feature/Cabinets/AccesDeLExpertComptableTest.php::test_l_expert_comptable_telecharge_les_pdf_et_exporte_le_journal_des_evenements_a_son_nom_avec_son_cabinet',
            ],
        ],
        'cabinets.fin-du-lien' => [
            'puce' => 'Cabinets d\'expertise comptable',
            'regle' => 'Le propriétaire du client ou celui du cabinet met fin au lien quand il veut : l\'accès s\'arrête aussitôt, chaque session le perd dès sa requête suivante, et la fin s\'inscrit au journal d\'audit des deux sociétés ; un client n\'a qu\'un cabinet à la fois, lié ou déclaré.',
            'tests' => [
                'tests/Feature/Cabinets/FinDuLienTest.php::test_le_client_met_fin_au_lien_et_l_acces_du_cabinet_s_arrete_aussitot',
                'tests/Feature/Cabinets/FinDuLienTest.php::test_le_cabinet_met_fin_au_lien',
                'tests/Feature/Cabinets/FinDuLienTest.php::test_une_session_ouverte_perd_l_acces_au_client_des_sa_requete_suivante',
                'tests/Feature/Cabinets/FinDuLienTest.php::test_la_fin_du_lien_s_inscrit_au_jet_130_de_chaque_magasin_et_aux_journaux_des_deux_societes',
                'tests/Feature/Cabinets/FinDuLienTest.php::test_la_fin_du_lien_efface_les_clients_confies_et_previent_l_autre_proprietaire_et_les_collaborateurs',
                'tests/Feature/Cabinets/ExpertComptableDeclareTest.php::test_lier_un_autre_cabinet_met_fin_a_la_declaration_et_retire_ses_comptes',
                'tests/Feature/Cabinets/ExpertsComptablesConcurrenceTest.php::test_une_declaration_et_l_acceptation_de_la_demande_d_un_autre_cabinet_simultanees_ne_laissent_qu_un_lien_en_cours',
            ],
        ],
        'cabinets.expert-comptable-declare' => [
            'puce' => 'Cabinets d\'expertise comptable',
            'regle' => 'Seul le propriétaire d\'une société validée déclare son expert-comptable, en redonnant son mot de passe, par le SIREN de son cabinet (existant, actif, 69.20Z, dénomination lue au répertoire) et le nom de chaque personne ; le SIREN d\'un cabinet déjà vérifié ne se déclare pas mais se désigne, sans révéler un cabinet inscrit qui ne l\'est pas ; déclarer remplace le cabinet lié ou déclaré après confirmation et retire la demande de lien envoyée.',
            'tests' => [
                'tests/Feature/Cabinets/ExpertComptableDeclareTest.php::test_seul_le_proprietaire_declare_son_expert_comptable_en_redonnant_son_mot_de_passe',
                'tests/Feature/Cabinets/ExpertComptableDeclareTest.php::test_le_siren_declare_doit_exister_etre_actif_et_avoir_le_code_69_20z',
                'tests/Feature/Cabinets/ExpertComptableDeclareTest.php::test_le_siren_d_un_cabinet_deja_verifie_ne_se_declare_pas_et_mene_a_la_designation',
                'tests/Feature/Cabinets/ExpertComptableDeclareTest.php::test_un_cabinet_inscrit_mais_pas_encore_verifie_se_declare_comme_un_siren_inconnu_de_piliqi',
                'tests/Feature/Cabinets/ExpertComptableDeclareTest.php::test_declarer_alors_qu_un_cabinet_est_lie_le_remplace_apres_confirmation',
                'tests/Feature/Cabinets/ExpertComptableDeclareTest.php::test_declarer_retire_la_demande_de_lien_envoyee_a_un_autre_cabinet_et_le_previent',
                'tests/Feature/Societe/CabinetComptableTest.php::test_une_societe_qui_attend_son_code_lit_pourquoi_elle_ne_declare_pas_et_peut_designer_ou_inviter',
            ],
        ],
        'cabinets.comptes-de-l-expert-comptable-declare' => [
            'puce' => 'Cabinets d\'expertise comptable',
            'regle' => 'Pour chaque personne déclarée, le propriétaire crée un compte de la société au rôle d\'expert-comptable de la société, qui n\'a jamais son identifiant pour mot de passe et le choisit par un lien de 7 jours, ne vend jamais, n\'envoie aucun e-mail aux clients, ne reçoit aucune alerte de stock, n\'ouvre jamais l\'espace de la société, ne voit ni le journal d\'audit ni les traces, lit l\'identité et les réglages fiscaux, et ouvre chaque magasin avec les autorisations de la déclaration.',
            'tests' => [
                'tests/Feature/Cabinets/ExpertComptableDeclareTest.php::test_la_declaration_cree_un_compte_de_la_societe_dont_le_mot_de_passe_n_est_jamais_l_identifiant',
                'tests/Feature/Cabinets/LienDeLExpertComptableTest.php::test_le_lien_vaut_sept_jours_a_la_meme_heure_de_paris_meme_au_changement_d_heure',
                'tests/Feature/Cabinets/LienDeLExpertComptableTest.php::test_choisir_son_mot_de_passe_consomme_le_lien_connecte_la_personne_et_montre_son_identifiant',
                'tests/Feature/Cabinets/LienDeLExpertComptableTest.php::test_ouvrir_le_lien_n_ecrit_rien_et_ne_montre_ni_l_identifiant_ni_l_adresse_ni_le_proprietaire',
                'tests/Feature/Cabinets/AccesDeLExpertComptableTest.php::test_l_expert_comptable_n_ouvre_ni_l_espace_de_la_societe_ni_la_caisse_ni_l_espace_d_un_cabinet',
                'tests/Feature/Cabinets/AccesDeLExpertComptableTest.php::test_l_expert_comptable_voit_l_identite_et_les_reglages_fiscaux_de_la_societe_en_lecture_seule',
                'tests/Feature/Cabinets/AccesDeLExpertComptableTest.php::test_l_expert_comptable_ne_lit_ni_le_journal_d_audit_ni_les_traces_ip_et_navigateur',
                'tests/Feature/Cabinets/AccesDeLExpertComptableTest.php::test_l_expert_comptable_n_envoie_aucun_e_mail_a_un_client_et_ne_recoit_aucune_alerte_de_stock',
                'tests/Feature/Cabinets/AccesDeLExpertComptableTest.php::test_l_expert_comptable_suit_la_lecture_seule_de_la_societe_et_de_ses_magasins',
            ],
        ],
        'cabinets.rattachement-de-la-declaration' => [
            'puce' => 'Cabinets d\'expertise comptable',
            'regle' => 'Le jour où un cabinet de ce SIREN est inscrit et vérifié, la déclaration devient d\'elle-même son lien avec la société, avec les mêmes autorisations, et les comptes de l\'expert-comptable de la société sont retirés, leur historique restant ; les deux propriétaires en sont prévenus et chaque personne dont le compte se ferme reçoit un e-mail ; jusque-là le cabinet n\'apprend rien des sociétés qui ont déclaré son SIREN.',
            'tests' => [
                'tests/Feature/Cabinets/RattachementDesExpertsComptablesTest.php::test_quand_le_cabinet_du_siren_devient_verifie_la_declaration_devient_le_lien_avec_les_memes_autorisations_sans_copie',
                'tests/Feature/Cabinets/RattachementDesExpertsComptablesTest.php::test_au_rattachement_les_comptes_d_expert_comptable_sont_retires_avec_leur_historique_et_leurs_liens_effaces',
                'tests/Feature/Cabinets/RattachementDesExpertsComptablesTest.php::test_le_rattachement_previent_les_deux_proprietaires_et_les_personnes_dont_le_compte_est_ferme',
                'tests/Feature/Cabinets/RattachementDesExpertsComptablesTest.php::test_le_rattachement_retire_les_demandes_en_cours_entre_la_societe_et_ce_cabinet',
                'tests/Feature/Cabinets/IsolationDesCabinetsTest.php::test_le_cabinet_n_apprend_rien_des_societes_qui_ont_declare_son_siren_avant_le_rattachement',
                'tests/Feature/Cabinets/IsolationDesCabinetsTest.php::test_une_societe_n_apprend_pas_qu_une_autre_a_declare_le_meme_siren',
            ],
        ],
        'cabinets.limites-des-invitations' => [
            'puce' => 'Cabinets d\'expertise comptable',
            'regle' => 'Au plus 50 invitations et demandes de lien par jour et par cabinet ; après un refus, un retrait ou une expiration, une partie ne renouvelle son invitation ou sa demande à la même autre partie qu\'après 7 jours.',
            'tests' => [
                'tests/Feature/Cabinets/InvitationsTest.php::test_un_cabinet_n_envoie_pas_plus_de_cinquante_invitations_par_jour',
                'tests/Feature/Cabinets/InvitationsTest.php::test_une_demande_compte_dans_les_cinquante_par_jour_et_ne_se_renouvelle_pas_avant_sept_jours',
                'tests/Feature/Cabinets/InvitationsTest.php::test_une_invitation_refusee_ne_se_renouvelle_pas_avant_sept_jours',
            ],
        ],

        // Clients, produits, fournisseurs.
        'fiches.identifiants-du-client-professionnel' => [
            'puce' => 'Clients, produits, fournisseurs',
            'regle' => 'Un client professionnel établi en France a un SIREN (ou son SIRET) ; un client établi à l\'étranger, un n° de TVA ou un autre identifiant.',
            'tests' => [
                'tests/Feature/Filament/ClientResourceTest.php::test_un_professionnel_etabli_en_france_sans_siren_ni_siret_est_refuse',
                'tests/Feature/Filament/ClientResourceTest.php::test_un_professionnel_de_guadeloupe_est_propose_comme_etabli_en_france_et_doit_avoir_un_siren',
                'tests/Feature/Contacts/ClientTest.php::test_un_professionnel_repasse_etabli_en_france_perd_son_identifiant_etranger',
                'tests/Feature/Contacts/ClientTest.php::test_un_client_repasse_en_particulier_perd_ses_identifiants_d_entreprise',
            ],
        ],
        'fiches.mode-de-paiement-prefere' => [
            'puce' => 'Clients, produits, fournisseurs',
            'regle' => 'Le mode de paiement préféré du client est présélectionné à l\'encaissement.',
            'tests' => [
                'tests/Feature/Filament/PaiementResourceTest.php::test_le_mode_de_paiement_prefere_du_client_est_preselectionne',
                'tests/Feature/Filament/CaisseTest.php::test_choisir_un_client_preselectionne_son_mode_de_paiement_prefere',
            ],
        ],
        'fiches.archivees-jamais-supprimees' => [
            'puce' => 'Clients, produits, fournisseurs',
            'regle' => 'Une fiche ne se supprime pas : elle s\'archive, n\'est plus proposée, reste lisible sur les anciens documents et se restaure.',
            'tests' => [
                'tests/Feature/Authorization/ClientPolicyTest.php::test_un_client_archive_ne_se_modifie_pas_avant_sa_restauration_et_ne_s_efface_jamais',
                'tests/Feature/Filament/PaiementResourceTest.php::test_le_client_archive_reste_affiche_sur_ses_paiements_sans_etre_propose',
                'tests/Feature/Filament/SelecteurDeClientsTest.php::test_un_client_archive_ou_d_un_autre_magasin_n_apparait_jamais',
                'tests/Feature/Facturation/EnvoyerDocumentActionTest.php::test_la_facture_d_un_client_archive_s_envoie_et_se_relance',
                'tests/Feature/Contacts/FournisseursDeLEspaceDeLaSocieteTest.php::test_la_base_refuse_la_suppression_definitive_d_une_fiche_sans_achat_ni_produit_meme_au_nom_du_proprietaire',
                'tests/Feature/Catalogue/ProduitTest.php::test_le_fournisseur_d_un_produit_ne_s_efface_jamais_de_la_base',
                'tests/Feature/Tenancy/VerificationDeLIsolationTest.php::test_la_garde_qui_refuse_d_effacer_un_fournisseur_retiree_est_signalee_par_la_base',
            ],
        ],
        'fiches.client-comptoir' => [
            'puce' => 'Clients, produits, fournisseurs',
            'regle' => 'Le client comptoir ne s\'archive jamais, n\'apparaît ni dans la liste des clients ni dans leurs sélecteurs, reste « Client comptoir » sur ses tickets et ses avoirs, et ses avoirs sont des bons d\'avoir, jamais un crédit du client.',
            'tests' => [
                'tests/Feature/Contacts/ClientTest.php::test_le_client_comptoir_ne_s_archive_jamais',
                'tests/Feature/Filament/CaisseTest.php::test_le_formulaire_propose_le_client_comptoir_par_defaut',
                'tests/Feature/Facturation/AppliquerAvoirsDisponiblesActionTest.php::test_le_client_comptoir_naccumule_et_napplique_jamais_de_credit',
                'tests/Feature/Facturation/ReimputationALaContrePassationTest.php::test_le_credit_d_un_bon_d_avoir_du_client_comptoir_ne_s_impute_jamais_sur_une_autre_vente',
                'tests/Feature/Filament/FactureResourceTest.php::test_le_client_comptoir_est_refuse_par_une_facture_ou_un_devis_forge',
            ],
        ],
        'fiches.client-comptoir-jamais-relance' => [
            'puce' => 'Clients, produits, fournisseurs',
            'regle' => 'Le client comptoir, anonyme, ne se relance jamais : « Relancer » ne s\'offre sur aucun de ses tickets et la relance est refusée, même par une requête forgée ; « Envoyer par e-mail » reste possible (décision de Claude du 13/11/2026).',
            'tests' => [
                'tests/Feature/Facturation/EnvoyerDocumentActionTest.php::test_un_ticket_du_client_comptoir_ne_se_relance_pas',
                'tests/Feature/Filament/EnvoieLesDocumentsTest.php::test_un_ticket_du_client_comptoir_ne_propose_pas_de_relancer',
                'tests/Browser/Parcours/RetardEtRelanceDesTicketsTest.php › ni le responsable ni le vendeur ne trouvent « Relancer » sur un ticket du client comptoir échu et resté dû, ni sur la liste ni sur sa fiche, quand ils le trouvent sur la facture échue d’un client nommé',
            ],
        ],
        'fiches.recherches-sans-casse-ni-accents' => [
            'puce' => 'Clients, produits, fournisseurs',
            'regle' => 'Les recherches ignorent la casse et les accents (« creme » trouve « Crème »).',
            'tests' => [
                'tests/Feature/Recherche/RechercheSansAccentsTest.php::test_la_recherche_ignore_la_casse_et_les_accents',
                'tests/Feature/Recherche/RechercheSansAccentsTest.php::test_les_ligatures_et_lettres_barrees_se_cherchent_sans_accents',
                'tests/Feature/Recherche/RechercheSansAccentsTest.php::test_la_base_plie_chaque_caractere_selon_unicode',
            ],
        ],
        'fiches.reference-produit-unique' => [
            'puce' => 'Clients, produits, fournisseurs',
            'regle' => 'Une référence produit est unique dans le magasin sans tenir compte de la casse et s\'enregistre telle que saisie.',
            'tests' => [
                'tests/Feature/Catalogue/ProduitTest.php::test_une_reference_deja_prise_sous_une_autre_casse_est_refusee',
                'tests/Feature/Catalogue/ProduitTest.php::test_une_reference_accentuee_deja_prise_sous_une_autre_casse_est_refusee',
                'tests/Feature/Catalogue/ProduitTest.php::test_la_base_refuse_une_reference_deja_prise_sous_une_autre_casse',
                'tests/Feature/Filament/ProduitResourceTest.php::test_une_reference_deja_prise_sous_une_autre_casse_est_refusee',
            ],
        ],

        'fiches.fournisseurs-de-la-societe' => [
            'puce' => 'Clients, produits, fournisseurs',
            'regle' => 'Un fournisseur facture la société, qui fait livrer l\'achat à l\'un de ses magasins : il appartient à la société (`BelongsToSociete`), jamais à un magasin, et se propose de lui-même dans chacun de ses magasins ; sa fiche retient le magasin de sa création et celui de sa dernière écriture (nul dans l\'espace de la société) ; la base fige sa naissance (auteur, nom figé, magasin et date de sa création), que rien ne change, n\'efface ni ne pose après coup ; une société sans magasin n\'a aucune fiche de fournisseur.',
            'tests' => [
                'tests/Feature/Contacts/FournisseursDeLaSocieteTest.php::test_un_fournisseur_cree_dans_un_magasin_est_propose_dans_chaque_magasin_de_la_societe_et_jamais_ailleurs',
                'tests/Feature/Contacts/FournisseursDeLaSocieteTest.php::test_une_fiche_archivee_reste_de_la_societe_et_n_est_proposee_nulle_part',
                'tests/Feature/Contacts/FournisseursDeLaSocieteTest.php::test_le_fournisseur_archive_d_un_autre_magasin_de_la_societe_se_lit_par_la_relation',
                'tests/Feature/Contacts/FournisseursDeLaSocieteTest.php::test_la_societe_d_un_produit_et_d_un_achat_est_celle_de_leur_magasin_et_ne_change_jamais',
                'tests/Feature/Contacts/FournisseursDeLaSocieteTest.php::test_une_fiche_de_fournisseur_ne_s_ecrit_pas_sans_societe_active',
                'tests/Feature/Contacts/FournisseursDeLaSocieteTest.php::test_chaque_ecriture_retient_le_magasin_ou_elle_est_faite',
                'tests/Feature/Contacts/FournisseursDeLaSocieteTest.php::test_la_base_refuse_un_magasin_d_ecriture_d_une_autre_societe',
                'tests/Feature/Contacts/FournisseursDeLaSocieteTest.php::test_une_societe_sans_magasin_n_a_aucun_fournisseur',
                'tests/Feature/Contacts/FournisseursDeLaSocieteTest.php::test_un_collaborateur_d_un_cabinet_ne_voit_dans_le_magasin_d_un_client_que_les_fournisseurs_de_ce_client',
                'tests/Feature/Contacts/FournisseursDeLaSocieteTest.php::test_le_scope_de_la_societe_echoue_ferme_sans_contexte_pour_un_fournisseur',
                'tests/Feature/Contacts/FournisseursDeLEspaceDeLaSocieteTest.php::test_une_societe_sans_magasin_ne_cree_aucun_fournisseur_depuis_son_espace',
                'tests/Feature/Contacts/FournisseursDeLEspaceDeLaSocieteTest.php::test_une_societe_ne_touche_jamais_les_fournisseurs_d_une_autre',
                'tests/Feature/Filament/FournisseurResourceTest.php::test_la_liste_montre_les_fournisseurs_de_la_societe_et_jamais_ceux_d_une_autre',
                'tests/Feature/Filament/FournisseurResourceTest.php::test_la_page_d_un_fournisseur_d_une_autre_societe_repond_404',
                'tests/Feature/Filament/FicheDUnFournisseurTest.php::test_la_fiche_d_un_fournisseur_d_une_autre_societe_repond_404',
                'tests/Feature/Filament/FournisseurDUneFactureAchatTest.php::test_le_fournisseur_d_un_autre_magasin_de_la_societe_est_propose_et_accepte_a_la_creation',
                'tests/Feature/Filament/NouveauFournisseurDepuisUnAchatTest.php::test_le_fournisseur_cree_dans_la_fenetre_est_propose_dans_les_autres_magasins_de_la_societe',
                'tests/Feature/Tenancy/ReferencesVersLaSocieteEnBaseTest.php::test_toute_reference_d_une_table_d_un_magasin_vers_une_fiche_de_societe_est_une_cle_composee',
                'tests/Feature/Tenancy/ReferencesVersLaSocieteEnBaseTest.php::test_toute_reference_d_une_fiche_de_societe_vers_un_magasin_est_une_cle_composee',
                'tests/Feature/Tenancy/ReferencesVersLaSocieteEnBaseTest.php::test_la_table_des_fournisseurs_est_de_la_societe_et_retient_ses_magasins_d_ecriture',
                'tests/Feature/Contacts/FournisseursDeLEspaceDeLaSocieteTest.php::test_la_base_refuse_de_changer_la_societe_d_une_fiche',
                'tests/Feature/Contacts/FournisseursDeLEspaceDeLaSocieteTest.php::test_la_base_refuse_de_changer_la_naissance_d_une_fiche',
                'tests/Feature/Tenancy/VerificationDeLIsolationTest.php::test_les_declencheurs_qui_figent_la_naissance_d_un_fournisseur_retires_ou_desactives_sont_signales_par_la_base',
                'tests/Feature/Tenancy/VerificationDeLIsolationTest.php::test_des_fournisseurs_partages_par_les_magasins_d_une_societe_ne_donnent_aucun_probleme',
                'tests/Browser/Parcours/FournisseursDeLaSocieteTest.php › le responsable cherche un fournisseur, ouvre sa fiche, suit le numéro d’un achat et revient, puis modifie la fiche depuis sa liste et depuis la fiche',
            ],
        ],
        'fiches.fournisseur-cree-et-modifie-depuis-un-magasin' => [
            'puce' => 'Clients, produits, fournisseurs',
            'regle' => 'Toute personne autorisée à gérer les fournisseurs dans un magasin crée la fiche, y compris à la saisie d\'un achat, et la modifie, pour toute la société ; elle ne l\'archive ni ne la restaure jamais, ni le propriétaire dans un magasin ; chaque création, modification, archivage et restauration s\'inscrit au journal d\'audit ; un enregistrement qui ne change rien à la fiche relue (aucune correction, ou une correction qu\'une autre personne a déjà faite) n\'écrit rien, ni auteur, ni magasin, ni date, ni entrée au journal d\'audit.',
            'tests' => [
                'tests/Feature/Contacts/FournisseursDeLaSocieteTest.php::test_un_membre_d_un_autre_magasin_de_la_societe_modifie_la_fiche_pour_toute_la_societe_sans_l_archiver',
                'tests/Feature/Contacts/FournisseursDeLaSocieteTest.php::test_un_compte_sans_le_droit_ou_d_une_autre_societe_ne_touche_pas_la_fiche',
                'tests/Feature/Contacts/FournisseursDeLaSocieteTest.php::test_la_policy_ne_donne_la_fiche_que_dans_sa_societe_et_n_archive_jamais_dans_un_magasin',
                'tests/Feature/Authorization/FournisseurPolicyTest.php::test_un_magasin_n_archive_aucun_fournisseur_quel_que_soit_le_role',
                'tests/Feature/Authorization/FournisseurPolicyTest.php::test_un_magasin_ne_restaure_aucun_fournisseur_quel_que_soit_le_role',
                'tests/Feature/Authorization/FournisseurPolicyTest.php::test_le_proprietaire_n_archive_ni_ne_restaure_dans_un_magasin',
                'tests/Feature/Authorization/FournisseurPolicyTest.php::test_l_ancienne_case_d_archivage_des_fournisseurs_n_existe_plus',
                'tests/Feature/Filament/FournisseurProduitResourceTest.php::test_un_observateur_n_archive_pas_de_fournisseurs_en_masse',
                'tests/Feature/Contacts/FournisseursDeLEspaceDeLaSocieteTest.php::test_un_magasin_n_archive_ni_ne_restaure_jamais_un_fournisseur',
                'tests/Feature/Contacts/FournisseursDeLEspaceDeLaSocieteTest.php::test_la_base_refuse_l_archivage_et_la_restauration_ecrits_dans_un_magasin_meme_au_nom_du_proprietaire',
                'tests/Feature/Contacts/FournisseursDeLEspaceDeLaSocieteTest.php::test_la_fiche_refuse_d_etre_archivee_ou_restauree_par_delete_ou_restore',
                'tests/Feature/Contacts/FournisseursDeLEspaceDeLaSocieteTest.php::test_le_journal_d_audit_garde_les_gestes_des_magasins_dans_leur_chaine_et_rien_d_un_refus',
                'tests/Feature/Filament/FournisseurResourceTest.php::test_un_fournisseur_d_un_autre_magasin_de_la_societe_se_modifie_depuis_ce_magasin_sans_s_archiver',
                'tests/Feature/Filament/FournisseurResourceTest.php::test_la_page_d_un_fournisseur_n_offre_aucun_archivage',
                'tests/Feature/Filament/FournisseurResourceTest.php::test_une_page_ouverte_avant_la_correction_d_un_collegue_ne_l_efface_pas',
                'tests/Feature/Filament/FournisseurResourceTest.php::test_une_correction_sur_un_attribut_change_entre_temps_est_refusee',
                'tests/Feature/Filament/FicheDUnFournisseurTest.php::test_modifier_depuis_la_fiche_selon_les_droits_et_jamais_archiver',
                'tests/Feature/Filament/FicheDUnFournisseurTest.php::test_la_ligne_mene_a_la_fiche_et_la_liste_n_archive_rien',
                'tests/Feature/Filament/NouveauFournisseurDepuisUnAchatTest.php::test_qui_peut_creer_un_fournisseur_le_cree_depuis_la_facture_d_achat_et_il_est_choisi',
                'tests/Feature/Filament/NouveauFournisseurDepuisUnAchatTest.php::test_la_fenetre_est_offerte_aussi_a_la_modification_d_une_facture_d_achat',
                'tests/Feature/Filament/NouveauFournisseurDepuisUnAchatTest.php::test_sans_le_droit_de_creer_un_fournisseur_la_fenetre_n_est_pas_offerte',
                'tests/Feature/Contacts/FournisseursDUnMagasinEnLectureSeuleTest.php::test_la_liste_et_la_fiche_se_lisent_sans_aucun_bouton_d_ecriture',
                'tests/Feature/Contacts/FournisseursDUnMagasinEnLectureSeuleTest.php::test_creer_ou_modifier_un_fournisseur_depuis_ce_magasin_est_refuse_sans_rien_ecrire',
                'tests/Feature/Contacts/FournisseursDUnMagasinEnLectureSeuleTest.php::test_un_autre_magasin_de_la_societe_modifie_toujours_la_fiche',
                'tests/Feature/Contacts/ModificationsSimultaneesDUnFournisseurConcurrenceTest.php::test_une_correction_du_magasin_sur_le_meme_attribut_est_refusee_apres_celle_de_l_espace',
                'tests/Feature/Contacts/ModificationsSimultaneesDUnFournisseurConcurrenceTest.php::test_une_correction_de_l_espace_sur_le_meme_attribut_est_refusee_apres_celle_du_magasin',
                'tests/Feature/Contacts/ModificationsSimultaneesDUnFournisseurConcurrenceTest.php::test_deux_corrections_d_attributs_differents_se_cumulent_sans_rien_perdre',
                'tests/Feature/Contacts/ModificationsSimultaneesDUnFournisseurConcurrenceTest.php::test_la_meme_valeur_envoyee_par_le_magasin_apres_l_espace_n_ecrit_rien',
                'tests/Feature/Contacts/ModificationsSimultaneesDUnFournisseurConcurrenceTest.php::test_la_meme_valeur_envoyee_par_un_autre_magasin_n_ecrit_rien',
                'tests/Feature/Contacts/EnregistrerUneFicheSansRienChangerTest.php::test_un_fournisseur_enregistre_sans_rien_changer_depuis_un_autre_magasin_garde_l_auteur_le_magasin_et_la_date_de_sa_derniere_ecriture',
                'tests/Feature/Contacts/EnregistrerUneFicheSansRienChangerTest.php::test_une_correction_qu_une_autre_personne_a_deja_faite_n_ecrit_rien',
                'tests/Feature/Contacts/EnregistrerUneFicheSansRienChangerTest.php::test_un_fournisseur_ecrit_en_dernier_dans_l_espace_de_la_societe_y_reste_apres_un_enregistrement_sans_changement_dans_un_magasin',
                'tests/Feature/Contacts/EnregistrerUneFicheSansRienChangerTest.php::test_une_vraie_correction_ecrit_son_auteur_son_magasin_sa_date_et_son_entree_au_journal',
                'tests/Feature/Filament/FournisseurResourceTest.php::test_sauvegarder_sans_rien_changer_depuis_un_autre_magasin_n_ecrit_rien',
                'tests/Browser/Parcours/FournisseursDeLaSocieteTest.php › le responsable enregistre sans rien changer la fiche d’un fournisseur écrite dans l’autre boutique, et rien ne s’écrit : ni son nom, ni sa boutique, ni la date, ni le journal d’audit',
                'tests/Browser/Parcours/FournisseursDeLaSocieteTest.php › un magasin n’archive ni ne restaure un fournisseur, et sa fiche ne dit rien des autres magasins',
                'tests/Browser/Parcours/FournisseursDeLaSocieteTest.php › le responsable crée un fournisseur depuis la facture d’achat, dans la fenêtre « Nouveau fournisseur », qui reste ouverte devant un SIRET déjà pris',
                'tests/Browser/Parcours/FournisseursDeLaSocieteTest.php › un compte qui n’a pas le droit de créer un fournisseur n’a pas le bouton « + » de la facture d’achat',
            ],
        ],
        'fiches.page-fournisseurs-de-l-espace-de-la-societe' => [
            'puce' => 'Clients, produits, fournisseurs',
            'regle' => 'La page « Fournisseurs » de l\'espace de la société, pour le propriétaire et l\'administrateur coché « Gérer les fournisseurs de la société » (jamais précochée, jamais cochée pour un cabinet ni pour un expert-comptable), crée, modifie, archive et restaure les fiches, une fiche archivée comprise ; seule elle archive et restaure ; une fiche écrite depuis l\'espace n\'a pas de magasin d\'écriture, que la base n\'accepte nul que pour ces comptes ; chaque geste s\'inscrit au journal d\'audit de la société ; une société en lecture seule ne s\'y écrit plus.',
            'tests' => [
                'tests/Feature/Contacts/FournisseursDeLEspaceDeLaSocieteTest.php::test_le_proprietaire_cree_modifie_archive_et_restaure_depuis_l_espace_de_la_societe',
                'tests/Feature/Contacts/FournisseursDeLEspaceDeLaSocieteTest.php::test_l_administrateur_coche_cree_modifie_archive_et_restaure_depuis_l_espace_de_la_societe',
                'tests/Feature/Contacts/FournisseursDeLEspaceDeLaSocieteTest.php::test_l_administrateur_non_coche_est_refuse_pour_chacun_des_quatre_gestes',
                'tests/Feature/Contacts/FournisseursDeLEspaceDeLaSocieteTest.php::test_l_administrateur_coche_suspendu_ou_retire_est_refuse_pour_chacun_des_quatre_gestes',
                'tests/Feature/Contacts/FournisseursDeLEspaceDeLaSocieteTest.php::test_un_responsable_un_vendeur_et_l_expert_comptable_de_la_societe_sont_refuses',
                'tests/Feature/Contacts/FournisseursDeLEspaceDeLaSocieteTest.php::test_un_cabinet_lie_est_toujours_refuse',
                'tests/Feature/Contacts/FournisseursDeLEspaceDeLaSocieteTest.php::test_la_case_retiree_ou_cochee_prend_effet_au_geste_suivant',
                'tests/Feature/Contacts/FournisseursDeLEspaceDeLaSocieteTest.php::test_l_autorisation_n_est_jamais_precochee_et_le_proprietaire_l_a_sans_case',
                'tests/Feature/Contacts/FournisseursDeLEspaceDeLaSocieteTest.php::test_la_base_refuse_la_case_a_tout_compte_qui_n_est_pas_administrateur',
                'tests/Feature/Contacts/FournisseursDeLEspaceDeLaSocieteTest.php::test_la_base_n_accepte_hors_d_un_magasin_que_le_proprietaire_et_l_administrateur_coche',
                'tests/Feature/Contacts/FournisseursDeLEspaceDeLaSocieteTest.php::test_la_base_refuse_hors_d_un_magasin_un_compte_d_un_cabinet',
                'tests/Feature/Contacts/FournisseursDeLEspaceDeLaSocieteTest.php::test_la_base_refuse_le_magasin_d_une_autre_societe_et_le_compte_d_une_autre_societe',
                'tests/Feature/Contacts/FournisseursDeLEspaceDeLaSocieteTest.php::test_la_base_archive_et_restaure_hors_d_un_magasin_au_nom_du_proprietaire_ou_de_l_administrateur_coche',
                'tests/Feature/Contacts/FournisseursDeLEspaceDeLaSocieteTest.php::test_la_base_refuse_l_archivage_et_la_restauration_au_nom_d_un_compte_qui_ne_gere_pas_les_fournisseurs',
                'tests/Feature/Contacts/FournisseursDeLEspaceDeLaSocieteTest.php::test_la_base_refuse_l_archivage_et_la_restauration_au_nom_d_un_compte_d_un_cabinet',
                'tests/Feature/Contacts/FournisseursDeLEspaceDeLaSocieteTest.php::test_l_archivage_et_la_restauration_ecrivent_leur_auteur_dans_la_meme_mise_a_jour_que_leur_date',
                'tests/Feature/Contacts/FournisseursDeLEspaceDeLaSocieteTest.php::test_la_policy_de_l_espace_de_la_societe_suit_le_droit_et_la_societe',
                'tests/Feature/Contacts/FournisseursDeLEspaceDeLaSocieteTest.php::test_les_refus_d_etat_disent_pourquoi',
                'tests/Feature/Contacts/FournisseursDeLEspaceDeLaSocieteTest.php::test_une_societe_suspendue_ne_gere_plus_ses_fournisseurs',
                'tests/Feature/Contacts/FournisseursDeLEspaceDeLaSocieteTest.php::test_le_journal_d_audit_garde_les_quatre_gestes_de_l_espace_de_la_societe',
                'tests/Feature/Contacts/FournisseursDeLEspaceDeLaSocieteConcurrenceTest.php::test_deux_archivages_simultanes_n_archivent_la_fiche_qu_une_fois',
                'tests/Feature/Contacts/FournisseursDeLEspaceDeLaSocieteConcurrenceTest.php::test_la_case_retiree_pendant_un_archivage_le_fait_refuser',
                'tests/Feature/Contacts/FournisseursDeLEspaceDeLaSocieteConcurrenceTest.php::test_un_changement_des_droits_de_l_auteur_pendant_un_archivage_ecrit_en_base_le_fait_refuser',
                'tests/Feature/Societe/FournisseursDeLaSocietePageTest.php::test_seuls_le_proprietaire_et_l_administrateur_coche_ouvrent_les_pages',
                'tests/Feature/Societe/FournisseursDeLaSocietePageTest.php::test_l_expert_comptable_de_la_societe_n_ouvre_aucune_page',
                'tests/Feature/Societe/FournisseursDeLaSocietePageTest.php::test_les_adresses_des_pages_repondent_403_a_un_compte_sans_le_droit',
                'tests/Feature/Societe/FournisseursDeLaSocietePageTest.php::test_une_societe_de_services_ou_sans_magasin_n_a_pas_la_page',
                'tests/Feature/Societe/FournisseursDeLaSocietePageTest.php::test_le_menu_ne_montre_a_l_administrateur_que_ce_que_ses_autorisations_ouvrent',
                'tests/Feature/Societe/FournisseursDeLaSocietePageTest.php::test_le_proprietaire_cree_une_fiche_dans_la_fenetre',
                'tests/Feature/Societe/FournisseursDeLaSocietePageTest.php::test_l_administrateur_coche_cree_une_fiche_dans_la_fenetre',
                'tests/Feature/Societe/FournisseursDeLaSocietePageTest.php::test_le_proprietaire_modifie_une_fiche_et_revient_a_la_liste',
                'tests/Feature/Societe/FournisseursDeLaSocietePageTest.php::test_archiver_et_restaurer_depuis_la_liste',
                'tests/Feature/Societe/FournisseursDeLaSocietePageTest.php::test_archiver_et_restaurer_depuis_la_fiche',
                'tests/Feature/Societe/FournisseursDeLaSocietePageTest.php::test_un_archivage_ou_une_restauration_devenu_sans_objet_est_refuse',
                'tests/Feature/Societe/FournisseursDeLaSocietePageTest.php::test_une_societe_en_lecture_seule_se_consulte_sans_aucun_bouton_d_ecriture',
                'tests/Feature/Societe/FournisseursDeLaSocietePageTest.php::test_une_societe_en_lecture_seule_refuse_chaque_geste_avec_son_message',
                'tests/Feature/Societe/FournisseursDeLaSocietePageTest.php::test_la_case_est_proposee_et_jamais_precochee',
                'tests/Feature/Tenancy/VerificationDeLIsolationTest.php::test_des_fournisseurs_ecrits_dans_l_espace_de_la_societe_ne_donnent_aucun_probleme',
                'tests/Feature/Tenancy/VerificationDeLIsolationTest.php::test_une_fiche_de_fournisseur_ecrite_hors_d_un_magasin_par_un_compte_qui_ne_les_gere_pas_est_signalee_par_la_base',
                'tests/Feature/Tenancy/VerificationDeLIsolationTest.php::test_un_auteur_permis_au_moment_de_l_ecriture_le_reste_et_un_compte_hors_de_la_societe_un_cabinet_ou_un_expert_comptable_est_signale',
                'tests/Feature/Tenancy/VerificationDeLIsolationTest.php::test_une_ecriture_hors_d_un_magasin_sans_son_entree_au_journal_d_audit_est_signalee_meme_au_nom_du_proprietaire',
                'tests/Feature/Tenancy/VerificationDeLIsolationTest.php::test_une_ecriture_dont_l_entree_a_pu_expirer_n_est_pas_signalee_et_une_ecriture_posterieure_l_est',
                'tests/Feature/Tenancy/VerificationDeLIsolationTest.php::test_un_archivage_ou_une_restauration_sans_les_evenements_de_la_fiche_est_signale',
                'tests/Feature/Contacts/FournisseursDeLEspaceDeLaSocieteTest.php::test_la_base_refuse_une_fiche_de_fournisseur_qui_nait_archivee',
                'tests/Feature/Contacts/FournisseursDeLEspaceDeLaSocieteTest.php::test_une_modification_qui_ne_change_rien_n_ecrit_rien',
                'tests/Browser/Parcours/FournisseursDeLaSocieteTest.php › le propriétaire crée, cherche, modifie, archive et restaure un fournisseur depuis la page « Fournisseurs » de l’espace de la société',
                'tests/Browser/Parcours/FournisseursDeLaSocieteTest.php › un administrateur sans la case « Gérer les fournisseurs de la société » n’a ni l’entrée du menu ni la page',
                'tests/Browser/Parcours/FournisseursDeLaSocieteTest.php › la case « Gérer les fournisseurs de la société » est proposée, jamais cochée d’avance, à qui crée un administrateur',
                'tests/Browser/Parcours/FournisseursDeLaSocieteTest.php › le tri par nom de la liste des fournisseurs de l’espace de la société : croissant, décroissant, puis retour à l’ordre par défaut',
                'tests/Browser/Parcours/FournisseursDeLaSocieteTest.php › le tri par nom de la liste des fournisseurs d’un magasin : croissant, puis décroissant',
            ],
        ],
        'fiches.modifier-un-fournisseur-exige-de-le-voir' => [
            'puce' => 'Clients, produits, fournisseurs',
            'regle' => 'Dans un magasin, modifier une fiche de fournisseur exige « Fournisseurs : modifier » et aussi « Fournisseurs : voir » (décision du 06/12/2026), pour un compte de la société comme pour un compte d\'un cabinet ou un expert-comptable de la société à qui le client accorde l\'une sans l\'autre ; l\'action qui relit l\'auteur sous verrou refuse sans rien écrire ; la règle ne vaut que dans le magasin où le compte a ces cases, jamais dans un autre magasin ni pour la fiche d\'une autre société ; l\'espace de la société passe toujours par « Gérer les fournisseurs de la société ».',
            'tests' => [
                'tests/Feature/Authorization/FournisseurPolicyTest.php::test_modifier_une_fiche_dans_un_magasin_exige_de_voir_et_de_modifier',
                'tests/Feature/Authorization/FournisseurPolicyTest.php::test_voir_et_modifier_dans_un_magasin_ne_modifient_rien_ailleurs',
                'tests/Feature/Cabinets/FournisseursModifiesParUnCabinetTest.php::test_avec_la_modification_sans_la_consultation_le_compte_ne_modifie_aucune_fiche',
                'tests/Feature/Proprietes/DroitsEtIsolationAuHasardTest.php::test_un_compte_tire_au_hasard_ne_sort_jamais_de_son_magasin_ni_de_ses_droits',
            ],
        ],
        'fiches.fournisseur-archive' => [
            'puce' => 'Clients, produits, fournisseurs',
            'regle' => 'Un fournisseur archivé n\'est plus proposé dans aucun magasin ni montré dans leur panneau, reste lisible sur ses anciens documents et modifiable dans l\'espace de la société, où il reste archivé ; un achat en brouillon chez lui ne se valide plus avant sa restauration, avec une alerte claire qui ne nomme personne.',
            'tests' => [
                'tests/Feature/Contacts/FournisseursDeLaSocieteTest.php::test_une_fiche_archivee_reste_de_la_societe_et_n_est_proposee_nulle_part',
                'tests/Feature/Contacts/FournisseursDeLaSocieteTest.php::test_un_achat_en_brouillon_d_un_autre_magasin_ne_se_valide_plus_apres_l_archivage',
                'tests/Feature/Contacts/FournisseursDeLaSocieteTest.php::test_le_fournisseur_archive_d_un_autre_magasin_de_la_societe_se_lit_par_la_relation',
                'tests/Feature/Authorization/FournisseurPolicyTest.php::test_un_fournisseur_archive_ne_se_modifie_pas_dans_un_magasin_et_ne_s_efface_jamais',
                'tests/Feature/Contacts/FournisseursDeLEspaceDeLaSocieteTest.php::test_une_fiche_archivee_se_modifie_depuis_l_espace_et_reste_archivee',
                'tests/Feature/Contacts/FournisseursDeLEspaceDeLaSocieteTest.php::test_un_magasin_ne_montre_ni_ne_modifie_une_fiche_archivee',
                'tests/Feature/Contacts/FournisseursDeLEspaceDeLaSocieteTest.php::test_un_brouillon_d_achat_ne_se_valide_qu_apres_la_restauration_par_la_societe',
                'tests/Feature/Contacts/FournisseursDeLEspaceDeLaSocieteTest.php::test_la_base_accepte_l_ecriture_d_une_fiche_archivee_hors_d_un_magasin_sans_toucher_a_son_archivage',
                'tests/Feature/Filament/FournisseurResourceTest.php::test_la_liste_ne_montre_pas_les_fournisseurs_archives_et_n_offre_ni_archivage_ni_restauration',
                'tests/Feature/Filament/FicheDUnFournisseurTest.php::test_la_fiche_d_un_fournisseur_archive_n_est_plus_lue_dans_un_magasin',
                'tests/Feature/Filament/FournisseurDUneFactureAchatTest.php::test_un_fournisseur_archive_dans_un_autre_magasin_n_est_plus_propose_mais_reste_celui_de_sa_facture',
                'tests/Feature/Achats/AchatsChezUnFournisseurTest.php::test_un_fournisseur_archive_garde_ses_totaux',
                'tests/Feature/Societe/FournisseursDeLaSocietePageTest.php::test_une_fiche_archivee_se_modifie_depuis_la_page_et_reste_archivee',
                'tests/Feature/Societe/FournisseursDeLaSocietePageTest.php::test_une_page_de_modification_restee_ouverte_enregistre_une_fiche_archivee_entre_temps',
                'tests/Feature/Societe/FournisseursDeLaSocietePageTest.php::test_une_fiche_archivee_garde_ses_totaux_sans_lien_vers_les_magasins',
                'tests/Feature/Achats/FactureAchatArchivageConcurrenceTest.php::test_l_archivage_du_fournisseur_attend_la_fin_du_geste_qui_lui_rattache_ses_produits',
            ],
        ],
        'fiches.siret-du-fournisseur-unique-dans-la-societe' => [
            'puce' => 'Clients, produits, fournisseurs',
            'regle' => 'Le SIRET d\'un fournisseur est unique dans la société, fiches archivées comprises ; une autre société peut avoir un fournisseur au même SIRET, et le refus ne révèle rien d\'elle ; dans un magasin, le refus dit de demander à la société de restaurer la fiche, sans nommer aucun magasin, et dans l\'espace de la société d\'afficher les fournisseurs archivés.',
            'tests' => [
                'tests/Feature/Contacts/FournisseursDeLaSocieteTest.php::test_le_siret_d_un_fournisseur_est_unique_dans_la_societe_et_libre_ailleurs',
                'tests/Feature/Contacts/FournisseursDeLEspaceDeLaSocieteTest.php::test_le_siret_est_unique_dans_la_societe_depuis_l_espace_et_libre_ailleurs',
                'tests/Feature/Filament/FournisseurResourceTest.php::test_le_siret_d_un_autre_fournisseur_du_magasin_est_refuse',
                'tests/Feature/Filament/FournisseurResourceTest.php::test_le_siret_d_un_fournisseur_archive_est_refuse',
                'tests/Feature/Filament/FournisseurResourceTest.php::test_la_modification_refuse_le_siret_d_un_autre_fournisseur_et_garde_le_sien',
                'tests/Feature/Filament/FournisseurResourceTest.php::test_le_siret_d_un_fournisseur_d_une_autre_societe_est_accepte',
                'tests/Feature/Filament/FournisseurResourceTest.php::test_le_siret_d_un_fournisseur_d_un_autre_magasin_de_la_societe_est_refuse',
                'tests/Feature/Filament/FournisseurResourceTest.php::test_la_modification_garde_son_propre_siret_et_ne_garde_que_lui',
                'tests/Feature/Filament/FournisseurResourceTest.php::test_le_refus_du_siret_pris_dit_de_demander_a_la_societe_sans_nommer_aucun_magasin',
                'tests/Feature/Filament/FournisseurResourceTest.php::test_un_siret_pris_entre_la_validation_et_l_ecriture_est_refuse_et_le_dit',
                'tests/Feature/Filament/NouveauFournisseurDepuisUnAchatTest.php::test_un_siret_deja_pris_dans_la_societe_est_refuse_dans_la_fenetre',
                'tests/Feature/Filament/NouveauFournisseurDepuisUnAchatTest.php::test_le_siret_d_un_fournisseur_d_une_autre_societe_est_accepte',
                'tests/Feature/Filament/NouveauFournisseurDepuisUnAchatTest.php::test_un_siret_pris_par_le_fournisseur_de_meme_identifiant_que_la_facture_est_refuse',
                'tests/Feature/Filament/NouveauFournisseurDepuisUnAchatTest.php::test_un_siret_pris_entre_la_validation_et_l_ecriture_est_refuse_par_une_notification',
                'tests/Feature/Societe/FournisseursDeLaSocietePageTest.php::test_un_siret_deja_pris_dans_la_societe_est_refuse_et_celui_d_une_autre_societe_accepte',
                'tests/Feature/Societe/FournisseursDeLaSocietePageTest.php::test_un_siret_pris_entre_la_validation_et_l_ecriture_est_refuse_par_une_notification',
                'tests/Feature/Societe/FournisseursDeLaSocietePageTest.php::test_la_modification_refuse_un_siret_pris_par_une_autre_fiche',
                'tests/Feature/Societe/FournisseursDeLaSocietePageTest.php::test_le_refus_du_siret_se_reconnait_a_son_type_et_non_a_son_message',
                'tests/Feature/Contacts/DoublonDUneFicheConcurrenceTest.php::test_un_siret_enregistre_par_un_collegue_pendant_une_modification_la_fait_refuser_avec_un_message',
                'tests/Feature/Contacts/DoublonDUneFicheConcurrenceTest.php::test_le_meme_siret_enregistre_en_meme_temps_par_deux_magasins_de_la_societe_n_est_accepte_qu_une_fois',
                'tests/Feature/Contacts/FournisseursDeLEspaceDeLaSocieteConcurrenceTest.php::test_le_meme_siret_saisi_depuis_l_espace_et_depuis_un_magasin_n_est_accepte_qu_une_fois',
                'tests/Browser/Parcours/FournisseursDeLaSocieteTest.php › le responsable crée un fournisseur depuis la facture d’achat, dans la fenêtre « Nouveau fournisseur », qui reste ouverte devant un SIRET déjà pris',
            ],
        ],
        'fiches.fiche-du-fournisseur-dans-un-magasin' => [
            'puce' => 'Clients, produits, fournisseurs',
            'regle' => 'Dans un magasin, la fiche d\'un fournisseur montre son identité et les seuls achats et avoirs fournisseur de ce magasin, sans l\'auteur ni le magasin de sa création ou de sa dernière modification : rien ne dit qu\'un autre magasin achète chez lui.',
            'tests' => [
                'tests/Feature/Filament/FicheDUnFournisseurTest.php::test_la_fiche_ne_montre_que_les_achats_et_les_avoirs_du_magasin',
                'tests/Feature/Filament/FicheDUnFournisseurTest.php::test_la_fiche_ne_montre_ni_l_auteur_ni_le_magasin_ni_les_dates_de_la_fiche',
                'tests/Feature/Filament/FicheDUnFournisseurTest.php::test_la_fiche_ecrit_le_nom_du_pays',
                'tests/Feature/Filament/FicheDUnFournisseurTest.php::test_le_total_ne_compte_que_les_achats_valides_et_les_avoirs_emis',
                'tests/Feature/Filament/FicheDUnFournisseurTest.php::test_sans_achat_ni_avoir_dans_ce_magasin_la_fiche_le_dit',
                'tests/Feature/Filament/FicheDUnFournisseurTest.php::test_un_compte_qui_ne_voit_pas_les_achats_n_a_pas_leur_tableau',
                'tests/Feature/Filament/FicheDUnFournisseurTest.php::test_le_numero_d_un_achat_mene_a_sa_fiche_pour_qui_peut_la_voir',
                'tests/Feature/Filament/FicheDUnFournisseurTest.php::test_la_colonne_dernier_achat_ici_ne_lit_que_le_magasin',
                'tests/Feature/Achats/AchatsChezUnFournisseurTest.php::test_dans_le_magasin_ne_rend_que_les_achats_et_avoirs_de_ce_magasin',
                'tests/Feature/Achats/AchatsChezUnFournisseurTest.php::test_le_total_de_lyon_1_ne_compte_ni_le_brouillon_ni_lyon_2',
                'tests/Feature/Achats/AchatsChezUnFournisseurTest.php::test_un_achat_recu_sans_date_prend_le_jour_de_sa_validation_dans_le_calendrier_du_magasin',
                'tests/Feature/Contacts/FournisseursDUnMagasinEnLectureSeuleTest.php::test_les_achats_du_magasin_restent_comptes_dans_l_espace_de_la_societe',
                'tests/Feature/TableauDeBord/SeriesDesGraphiquesTest.php::test_un_fournisseur_de_deux_magasins_n_a_qu_une_barre_sans_nom_de_magasin',
                'tests/Browser/Parcours/FournisseursDeLaSocieteTest.php › un magasin n’archive ni ne restaure un fournisseur, et sa fiche ne dit rien des autres magasins',
            ],
        ],
        'fiches.page-des-fournisseurs-achats-par-magasin-et-portee' => [
            'puce' => 'Clients, produits, fournisseurs',
            'regle' => 'La page « Fournisseurs » de la société montre, pour chaque fournisseur, le magasin de sa création (« La société » quand elle y est née) et ses achats validés, et sa fiche les achats et avoirs de chaque magasin, en centimes entiers ; un administrateur ne lit que les magasins de sa portée, la colonne « Créée dans » n\'en nomme aucun autre (« — »), la phrase grise de la fiche ne dit rien d\'une écriture faite dans un magasin hors de sa portée (ni ce magasin, ni son auteur, ni sa date, ni dans le HTML ni dans l\'état de la page), aucun tri ne suit une date d\'écriture, et aucun nom, nombre ni montant d\'un autre magasin ni d\'une autre société n\'y entre.',
            'tests' => [
                'tests/Feature/Societe/FournisseursDeLaSocietePageTest.php::test_le_proprietaire_voit_toutes_les_fiches_de_la_societe_et_jamais_celles_d_une_autre',
                'tests/Feature/Societe/FournisseursDeLaSocietePageTest.php::test_le_proprietaire_d_une_autre_societe_ne_voit_que_ses_fiches',
                'tests/Feature/Societe/FournisseursDeLaSocietePageTest.php::test_la_colonne_creee_dans_ne_nomme_que_les_magasins_de_la_portee',
                'tests/Feature/Societe/FournisseursDeLaSocietePageTest.php::test_la_colonne_des_achats_valides_ne_compte_que_les_magasins_de_la_portee',
                'tests/Feature/Societe/FournisseursDeLaSocietePageTest.php::test_la_fiche_d_une_autre_societe_repond_404',
                'tests/Feature/Societe/FournisseursDeLaSocietePageTest.php::test_la_phrase_de_la_fiche_ne_nomme_que_les_magasins_de_la_portee',
                'tests/Feature/Societe/FournisseursDeLaSocietePageTest.php::test_la_phrase_de_la_fiche_ne_dit_ni_le_magasin_ni_l_auteur_d_une_ecriture_hors_de_la_portee',
                'tests/Feature/Societe/FournisseursDeLaSocietePageTest.php::test_un_tri_force_sur_une_date_d_ecriture_ne_change_pas_l_ordre_de_la_liste',
                'tests/Feature/Societe/FournisseursDeLaSocietePageTest.php::test_le_tableau_des_achats_par_magasin_montre_les_totaux_de_chaque_magasin',
                'tests/Feature/Societe/FournisseursDeLaSocietePageTest.php::test_un_magasin_sans_achat_a_sa_ligne_a_zero',
                'tests/Feature/Societe/FournisseursDeLaSocietePageTest.php::test_le_tableau_d_un_administrateur_ne_compte_que_les_magasins_de_sa_portee',
                'tests/Feature/Societe/FournisseursDeLaSocietePageTest.php::test_le_nom_d_un_magasin_n_est_un_lien_que_si_le_compte_y_voit_les_fournisseurs',
                'tests/Feature/Societe/FournisseursDeLaSocietePageTest.php::test_les_achats_d_un_autre_fournisseur_et_d_une_autre_societe_ne_comptent_pas',
                'tests/Feature/Societe/FournisseursDeLaSocietePageTest.php::test_la_recherche_ignore_la_casse_et_les_accents',
                'tests/Feature/Societe/FournisseursDeLaSocietePageTest.php::test_la_liste_vide_le_dit',
                'tests/Feature/Achats/AchatsChezUnFournisseurTest.php::test_par_magasin_compte_les_achats_valides_et_les_avoirs_emis_de_chaque_magasin_en_centimes',
                'tests/Feature/Achats/AchatsChezUnFournisseurTest.php::test_un_magasin_sans_achat_est_une_ligne_de_zeros',
                'tests/Feature/Achats/AchatsChezUnFournisseurTest.php::test_un_administrateur_ne_lit_que_les_magasins_de_sa_portee',
                'tests/Feature/Achats/AchatsChezUnFournisseurTest.php::test_par_magasin_ne_compte_jamais_une_autre_societe',
                'tests/Browser/Parcours/FournisseursDeLaSocieteTest.php › le propriétaire lit la fiche d’un fournisseur de la société, ses achats par magasin et ses totaux, suit le lien d’un magasin, puis la modifie, l’archive et la restaure',
                'tests/Browser/Parcours/FournisseursDeLaSocieteTest.php › l’administrateur coché « Gérer les fournisseurs de la société » d’une seule boutique ne voit ni le nom ni les chiffres de l’autre, et son menu ne montre que « Fournisseurs »',
            ],
        ],
        'fiches.produits-et-stock-restent-ceux-de-chaque-magasin' => [
            'puce' => 'Clients, produits, fournisseurs',
            'regle' => 'Les produits, leur stock, leur coût moyen et leur prix de vente restent ceux de chaque magasin, même quand leur fournisseur est celui de la société.',
            'tests' => [
                'tests/Feature/Contacts/FournisseursDeLaSocieteTest.php::test_le_fournisseur_d_un_autre_magasin_de_la_societe_sert_a_un_achat_et_au_produit_de_ce_seul_magasin',
                'tests/Feature/Contacts/FournisseursDeLaSocieteTest.php::test_la_societe_d_un_produit_et_d_un_achat_est_celle_de_leur_magasin_et_ne_change_jamais',
                'tests/Feature/Filament/ProduitResourceTest.php::test_le_filtre_du_fournisseur_ne_propose_que_les_fournisseurs_des_produits_du_magasin',
                'tests/Feature/Tenancy/ReferencesVersLaSocieteEnBaseTest.php::test_toute_reference_d_une_table_d_un_magasin_vers_une_fiche_de_societe_est_une_cle_composee',
            ],
        ],

        // Documents de vente.
        'documents.note-de-calcul-du-pu-ht-d-un-article' => [
            'puce' => 'Documents de vente',
            'regle' => 'La note de calcul de la fiche de toute vente et du PDF d\'un document qui montre le PU HT ajoute, en une seule phrase quel que soit le nombre d\'articles de ses lignes, que le PU HT affiché est celui d\'un article, prix TTC moins sa TVA arrondie au centime (9,99 € TTC à 20 % : 8,32 € HT), et que la quantité × ce prix peut différer de quelques centimes du total HT de la ligne, calculé sur toute la quantité ; son PDF ajoute que le PU HT exact écrit sous chaque article est celui de la facture électronique (décisions de l\'éditeur du 14/11/2026, qui remplacent T105 ; modèle M6-b).',
            'tests' => [
                'tests/Feature/Facturation/MentionsFiscalesTest.php::test_la_note_d_un_document_qui_montre_le_pu_ht_est_la_meme_quel_que_soit_le_nombre_d_articles',
                'tests/Feature/Facturation/MentionsFiscalesTest.php::test_chaque_avoir_d_une_ligne_rendue_en_trois_fois_garde_la_note_du_pu_ht_d_un_article',
                'tests/Feature/Facturation/FacturePdfGeneratorTest.php::test_la_note_de_calcul_est_la_meme_quel_que_soit_le_nombre_d_articles',
                'tests/Feature/Facturation/FacturePdfGeneratorTest.php::test_le_pu_ht_d_un_article_s_imprime_sans_changer_le_total_de_la_ligne',
                'tests/Feature/Filament/FactureResourceTest.php::test_la_fiche_d_une_facture_a_un_professionnel_montre_le_pu_ht_d_un_article',
                'tests/Feature/Filament/FactureResourceTest.php::test_la_fiche_d_un_ticket_montre_le_pu_ht_d_un_article_et_explique_son_ecart',
            ],
        ],
        'documents.client-fige-et-facture-immuable' => [
            'puce' => 'Documents de vente',
            'regle' => 'Le client (nom, adresse, identifiants) et son type sont figés à l\'émission ; une facture émise ne change plus jamais, ne se supprime pas et se corrige par un avoir.',
            'tests' => [
                'tests/Feature/Facturation/TypeClientFigeTest.php::test_une_facture_garde_le_siren_fige_de_son_client_redevenu_particulier',
                'tests/Feature/Facturation/TypeClientFigeTest.php::test_un_ticket_reste_le_ticket_de_son_client_d_origine_quand_la_fiche_devient_professionnelle',
                'tests/Feature/CaisseSecurisee/InalterabiliteTest.php::test_une_facture_emise_ne_se_modifie_plus',
                'tests/Feature/CaisseSecurisee/InalterabiliteTest.php::test_les_lignes_d_une_facture_emise_ne_se_modifient_ni_ne_se_suppriment_ni_ne_s_ajoutent',
                'tests/Feature/Facturation/FactureNeSePasSupprimeTest.php::test_meme_le_proprietaire_ne_peut_pas_supprimer_une_facture_emise',
                'tests/Feature/Facturation/FactureNeSePasSupprimeTest.php::test_une_facture_corrigee_par_un_avoir_total_reste_definitivement_non_supprimable',
            ],
        ],
        'documents.echeance' => [
            'puce' => 'Documents de vente',
            'regle' => 'Échéance = date d\'émission + délai du client, sinon délai du magasin (30 jours, réglable).',
            'tests' => [
                'tests/Feature/Facturation/EmettreFactureActionTest.php::test_l_echeance_est_la_date_d_emission_plus_le_delai_du_client_sinon_celui_du_magasin',
                'tests/Feature/Filament/FactureResourceTest.php::test_l_echeance_s_annonce_fixee_a_l_emission_avec_le_delai_du_client',
            ],
        ],
        'documents.date-de-l-operation' => [
            'puce' => 'Documents de vente',
            'regle' => 'Une facture ou un ticket fait hors de la caisse porte la date de la livraison ou de la prestation, un jour ou une période, obligatoire pour une livraison intracommunautaire, signée à l\'émission et imprimée quand elle n\'est pas le jour de l\'émission ; une rectificative imprime toujours celle de la facture qu\'elle rectifie ; un devis note et imprime une date prévue, que la facture tirée du devis reprend (T49).',
            'tests' => [
                'tests/Feature/Facturation/DateDeLOperationTest.php::test_une_facture_note_un_jour_ou_une_periode',
                'tests/Feature/Facturation/DateDeLOperationTest.php::test_une_date_de_l_operation_incoherente_est_refusee_a_l_enregistrement',
                'tests/Feature/Facturation/DateDeLOperationTest.php::test_la_base_refuse_une_periode_dont_le_premier_jour_ne_precede_pas_le_dernier',
                'tests/Feature/Facturation/DateDeLOperationTest.php::test_la_facture_imprime_sa_date_seulement_quand_elle_n_est_pas_le_jour_de_son_emission',
                'tests/Feature/Facturation/DateDeLOperationTest.php::test_le_jour_de_l_emission_est_celui_du_calendrier_du_magasin',
                'tests/Feature/Facturation/DateDeLOperationTest.php::test_le_devis_imprime_la_date_prevue_et_la_facture_tiree_du_devis_la_reprend',
                'tests/Feature/CaisseSecurisee/EmissionSigneeTest.php::test_la_date_de_l_operation_se_signe_et_sa_mention_seulement_quand_elle_n_est_pas_le_jour_de_l_emission',
                'tests/Feature/Facturation/RegularisationDUneFactureTest.php::test_la_rectificative_d_une_prestation_de_plusieurs_jours_en_reprend_la_periode',
                'tests/Feature/Facturation/NatureOperationTest.php::test_une_livraison_intracommunautaire_sans_toutes_ses_conditions_est_refusee',
                'tests/Feature/Filament/FactureResourceTest.php::test_la_date_de_l_operation_se_saisit_dans_le_formulaire_et_se_lit_sur_la_fiche',
                'tests/Feature/Filament/DevisResourceTest.php::test_la_date_prevue_de_l_operation_se_saisit_dans_le_formulaire_du_devis',
            ],
        ],
        'documents.identite-legale-complete' => [
            'puce' => 'Documents de vente',
            'regle' => 'Une facture à un professionnel exige l\'identité légale complète de la société (capital pour toute société commerciale) et le SIRET et l\'adresse du magasin ; les tickets restent possibles.',
            'tests' => [
                'tests/Feature/Facturation/EmettreFactureActionTest.php::test_une_facture_a_un_professionnel_attend_l_identite_complete_du_magasin',
                'tests/Feature/Facturation/AvoirActionsTest.php::test_l_avoir_d_une_facture_professionnelle_attend_l_identite_complete_du_magasin',
                'tests/Feature/Societe/IdentiteSocieteTest.php::test_une_identite_incomplete_bloque_les_factures_professionnelles_de_tous_les_magasins_mais_pas_les_tickets',
                'tests/Feature/Societe/IdentiteSocieteTest.php::test_le_capital_est_exige_pour_toute_societe_commerciale',
                'tests/Feature/Societe/IdentiteSocieteTest.php::test_un_entrepreneur_individuel_n_a_pas_de_capital',
            ],
        ],
        'documents.mentions-et-assurance' => [
            'puce' => 'Documents de vente',
            'regle' => 'Une facture à un professionnel porte les mentions réglables (pénalités, indemnité de 40 €, pas d\'escompte) ; l\'assurance professionnelle, facultative, s\'imprime quand elle est renseignée et se fige à l\'émission ; la mention « EI » s\'ajoute quand elle manque, le capital s\'imprime quand il est renseigné et le siège n\'est pas répété quand il est l\'adresse du magasin.',
            'tests' => [
                'tests/Feature/Facturation/FacturePdfGeneratorTest.php::test_seule_une_facture_a_un_professionnel_imprime_les_mentions_entre_professionnels',
                'tests/Feature/Facturation/AssuranceProfessionnelleTest.php::test_sans_assurance_un_devis_se_numerote_et_une_vente_s_emet_dans_le_commerce_et_les_services',
                'tests/Feature/Facturation/AssuranceProfessionnelleTest.php::test_l_assurance_renseignee_s_imprime_dans_le_pied_des_devis_des_factures_des_tickets_et_des_avoirs',
                'tests/Feature/Facturation/AssuranceProfessionnelleTest.php::test_l_assurance_se_fige_a_l_emission_et_son_changement_s_inscrit_au_journal_d_audit',
                'tests/Feature/Facturation/EmetteurFigeTest.php::test_la_mention_ei_est_ajoutee_quand_elle_manque_et_jamais_doublee',
                'tests/Feature/Facturation/EmetteurFigeTest.php::test_un_entrepreneur_individuel_imprime_la_mention_ei_son_adresse_d_entreprise_et_aucun_capital',
                'tests/Feature/Facturation/FacturePdfGeneratorTest.php::test_un_capital_social_non_renseigne_ne_s_imprime_pas',
                'tests/Feature/Facturation/EmetteurFigeTest.php::test_le_siege_identique_a_l_adresse_du_magasin_n_est_imprime_qu_une_fois',
                'tests/Feature/Facturation/EmetteurFigeTest.php::test_le_pdf_d_une_facture_emise_garde_le_siege_la_forme_et_le_capital_du_jour_de_son_emission',
                'tests/Feature/Facturation/EmetteurFigeTest.php::test_le_pdf_d_un_ticket_emis_garde_son_emetteur',
                'tests/Feature/Facturation/FacturePdfGeneratorTest.php::test_la_mention_de_loption_pour_les_debits_suit_le_choix_du_magasin',
                'tests/Feature/Facturation/AvoirPdfGeneratorTest.php::test_lavoir_porte_la_mention_de_loption_pour_les_debits_du_magasin',
                'tests/Feature/Facturation/FacturePdfGeneratorTest.php::test_l_identite_de_la_societe_et_toutes_les_mentions_sont_dans_le_pied_de_page',
                'tests/Feature/Facturation/FacturePdfGeneratorTest.php::test_le_siege_n_est_pas_repete_quand_il_est_l_etablissement',
            ],
        ],
        'documents.pdf-en-a4' => [
            'puce' => 'Documents de vente',
            'regle' => 'Le PDF d\'une facture, d\'un ticket, d\'un avoir ou d\'un devis est une vraie page A4 en portrait, jamais réduite : le magasin en tête, l\'identité de la société et toutes les mentions dans un pied fixé en bas de chaque page, avec « Page x sur y » ; chaque ligne porte la référence du produit, entière sur une seule ligne.',
            'tests' => [
                'tests/Feature/Facturation/FacturePdfGeneratorTest.php::test_le_pdf_est_une_page_a4_meme_avec_une_seule_ligne',
                'tests/Feature/Facturation/FacturePdfGeneratorTest.php::test_l_identite_de_la_societe_et_toutes_les_mentions_sont_dans_le_pied_de_page',
                'tests/Feature/Facturation/AvoirPdfGeneratorTest.php::test_le_pdf_d_un_avoir_est_une_page_a4_numerotee',
                'tests/Feature/Facturation/FacturePdfGeneratorTest.php::test_la_reference_du_produit_est_imprimee_dans_sa_colonne_sans_retour_a_la_ligne',
                'tests/Feature/Facturation/FacturePdfGeneratorTest.php::test_une_reference_de_60_caracteres_et_de_grands_montants_laissent_toutes_les_colonnes_dans_la_page',
            ],
        ],
        'documents.colonnes-ht-ou-ttc' => [
            'puce' => 'Documents de vente',
            'regle' => 'Le PDF suit le modèle M6-b (décision de l\'éditeur du 14/11/2026) : toute facture, tout avoir sur facture et tout devis à un professionnel, et toute vente sans TVA française, montrent par ligne, dans l\'ordre, la référence (« Service » en gris pour un service), l\'article avec en petit son PU HT exact, la quantité, le PU HT, la remise (« — » sans remise), le taux de TVA et le total HT, sans PU TTC ni total TTC par ligne ; un ticket, un avoir sur ticket et tout document d\'un particulier ou du client comptoir montrent la référence, l\'article, la quantité, le PU TTC, la remise, le taux de TVA et le total TTC, sans PU HT (modèle P1) ; le reste de la page est le même : client et conditions en deux blocs, récapitulatif par taux et règlements à gauche, montant à régler à droite ; le PU HT imprimé est celui d\'un article, son PU TTC moins sa TVA arrondie au centime (8,32 € pour 9,99 € TTC à 20 %).',
            'tests' => [
                'tests/Feature/Facturation/FacturePdfGeneratorTest.php::test_une_facture_a_un_professionnel_imprime_le_pu_ht_de_54_17_euros_d_un_article',
                'tests/Feature/Facturation/FacturePdfGeneratorTest.php::test_une_facture_n_imprime_ni_pu_ttc_ni_tva_ni_total_ttc_par_ligne',
                'tests/Feature/Facturation/FacturePdfGeneratorTest.php::test_un_ticket_imprime_le_pu_ttc_et_le_total_ttc_de_chaque_ligne',
                'tests/Feature/Facturation/AvoirPdfGeneratorTest.php::test_un_avoir_sur_facture_imprime_les_colonnes_ht_et_un_avoir_sur_ticket_les_colonnes_ttc',
                'tests/Feature/Facturation/DevisPdfGeneratorTest.php::test_un_devis_a_un_professionnel_imprime_les_colonnes_ht_et_un_devis_a_un_particulier_les_colonnes_ttc',
                'tests/Feature/Facturation/NatureOperationTest.php::test_le_pdf_d_un_export_a_un_professionnel_n_imprime_que_le_pu_ht_et_le_total_ht',
                'tests/Feature/Facturation/ExempleDeQuinzeLignesTest.php::test_la_facture_a_un_professionnel_imprime_le_pu_ht_d_un_article_et_les_montants_verifies',
                'tests/Feature/Filament/FactureResourceTest.php::test_la_colonne_de_la_remise_montre_la_remise_ou_un_tiret',
                'tests/Feature/Facturation/FacturePdfGeneratorTest.php::test_les_reglements_s_impriment_a_gauche_des_totaux_sur_la_meme_bande',
                'tests/Unit/PuHtAfficheDesVentesTest.php::test_aucun_ecran_ni_aucun_pdf_ne_met_en_forme_autrement_le_pu_ht_d_une_vente',
            ],
        ],
        'documents.note-de-calcul' => [
            'puce' => 'Documents de vente',
            'regle' => 'La note de calcul imprimée sous les lignes de toute vente hors franchise dit que, pour chaque ligne, la TVA est le TTC × taux ÷ (1 + taux), arrondie une fois au centime, et le HT le TTC moins cette TVA, un centime pouvant être ajusté sur une ligne pour que la TVA de chaque taux soit celle de son TTC total, calculée de même, sans jamais promettre qu\'elle égale sa base HT × le taux (décision de Claude, D76) ; le PDF d\'un ticket, d\'un avoir sur ticket ou d\'un devis à un particulier n\'en dit pas plus (décision de l\'éditeur du 14/11/2026, modèle P1).',
            'tests' => [
                'tests/Feature/Facturation/MentionsFiscalesTest.php::test_chaque_variante_de_la_note_de_calcul_explique_son_calcul_et_le_pu_ht_du_document_qui_le_montre',
                'tests/Feature/Facturation/FacturePdfGeneratorTest.php::test_une_vente_explique_le_calcul_de_ses_lignes',
                'tests/Feature/Facturation/MentionsFiscalesTest.php::test_une_vente_en_franchise_en_base_n_a_pas_de_note_de_calcul',
                'tests/Feature/Facturation/FacturePdfGeneratorTest.php::test_la_note_de_calcul_explique_le_pu_ht_d_un_article_et_les_mentions_obligatoires_restent',
            ],
        ],
        'documents.emettre-et-encaisser' => [
            'puce' => 'Documents de vente',
            'regle' => 'Une facture ou un ticket fait hors de la caisse s\'émet et s\'encaisse d\'un seul geste (« Émettre et encaisser »), en un ou plusieurs modes, en tout ou en partie.',
            'tests' => [
                'tests/Feature/Facturation/EmettreEtEncaisserTest.php::test_une_facture_s_emet_et_s_encaisse_d_un_seul_geste_dans_un_seul_mode',
                'tests/Feature/Facturation/EmettreEtEncaisserTest.php::test_un_brouillon_s_encaisse_en_plusieurs_modes_prelevement_compris',
                'tests/Feature/Facturation/EmettreEtEncaisserTest.php::test_un_paiement_partiel_laisse_le_reste_du_avec_l_echeance_de_la_facture',
                'tests/Feature/Facturation/EmettreEtEncaisserConcurrenceTest.php::test_deux_emettre_et_encaisser_simultanes_du_meme_brouillon_n_emettent_et_n_encaissent_qu_une_fois',
                'tests/Browser/Parcours/EmettreEtEncaisserTest.php › le responsable émet et encaisse une facture en espèces et par carte depuis sa fiche, et son PDF imprime chaque règlement à gauche du montant à régler',
            ],
        ],
        'documents.reglements-imprimes-et-recus' => [
            'puce' => 'Documents de vente',
            'regle' => 'Les règlements reçus à l\'émission s\'impriment par mode, avec le crédit d\'avoir imputé et le restant dû, dans un bloc à gauche des totaux ; chaque encaissement et chaque contre-passation faits après l\'émission donnent un reçu de paiement en PDF, qui n\'est pas une facture et ne modifie jamais le document.',
            'tests' => [
                'tests/Feature/Facturation/FacturePdfGeneratorTest.php::test_les_reglements_de_l_emission_s_impriment_par_mode',
                'tests/Feature/Facturation/FacturePdfGeneratorTest.php::test_les_reglements_s_impriment_a_gauche_des_totaux_sur_la_meme_bande',
                'tests/Feature/Facturation/RecusDePaiementTest.php::test_le_pdf_du_recu_dit_tout_ce_qu_il_atteste',
                'tests/Feature/Facturation/RecusDePaiementTest.php::test_un_recu_ne_se_modifie_ni_ne_se_supprime',
            ],
        ],
        'documents.devis' => [
            'puce' => 'Documents de vente',
            'regle' => 'Seul un devis brouillon jamais numéroté se supprime ; un brouillon dont la validité est dépassée ne s\'envoie pas ; un devis envoyé expire automatiquement ; modifier un devis envoyé ou accepté le repasse en brouillon et efface son acceptation ; un devis refusé, expiré ou converti reste figé.',
            'tests' => [
                'tests/Feature/Authorization/DevisPolicyTest.php::test_supprimer_un_brouillon_jamais_envoye_selon_le_role',
                'tests/Feature/Facturation/DevisConversionTest.php::test_un_devis_dont_la_validite_est_depassee_ne_part_pas',
                'tests/Feature/Facturation/DevisConversionTest.php::test_un_devis_dont_la_validite_est_depassee_ne_s_accepte_plus',
                'tests/Feature/Facturation/ExpirerDevisTest.php::test_un_devis_envoye_expire_le_lendemain_du_dernier_jour_de_sa_validite',
                'tests/Feature/Facturation/ModifierDevisActionTest.php::test_un_devis_envoye_modifie_repasse_en_brouillon_et_repart_sous_son_numero',
                'tests/Feature/Facturation/ModifierDevisActionTest.php::test_un_devis_accepte_modifie_repasse_en_brouillon_et_perd_son_acceptation',
                'tests/Feature/Facturation/EmetteurFigeTest.php::test_un_devis_repasse_en_brouillon_perd_son_emetteur_fige_et_fige_celui_de_son_nouvel_envoi',
            ],
        ],
        'documents.reponse-du-client-au-devis' => [
            'puce' => 'Documents de vente',
            'regle' => 'Le client répond à un devis envoyé par un lien secret propre à cet envoi, valable jusqu\'à la fin de la validité du devis et caduc dès sa réponse, sa modification ou un nouvel envoi : il l\'accepte en tapant son nom et en cochant « Bon pour accord », ou le refuse ; sa réponse est enregistrée une seule fois, avec ses traces, et le magasin en est prévenu ; un second envoi de son formulaire (double clic) redit la réponse enregistrée, jamais « Ce lien n\'est plus valable » ; après une acceptation, le lien ne sert plus qu\'à montrer sa confirmation et le devis signé.',
            'tests' => [
                'tests/Feature/Facturation/ReponseAuDevisEnLigneTest.php::test_l_envoi_d_un_devis_porte_un_lien_secret_dont_seule_l_empreinte_se_garde',
                'tests/Feature/Facturation/ReponseAuDevisEnLigneTest.php::test_accepter_exige_le_nom_tape_et_bon_pour_accord',
                'tests/Feature/Facturation/ReponseAuDevisEnLigneTest.php::test_accepter_enregistre_le_nom_la_date_l_empreinte_et_les_traces_une_seule_fois',
                'tests/Feature/Facturation/ReponseAuDevisEnLigneTest.php::test_refuser_enregistre_son_motif_facultatif_confirme_et_previent',
                'tests/Feature/Facturation/ReponseAuDevisEnLigneTest.php::test_le_lien_vaut_jusqu_au_dernier_jour_de_la_validite_du_devis',
                'tests/Feature/Facturation/ReponseAuDevisEnLigneTest.php::test_un_devis_modifie_rend_son_lien_caduc_meme_renvoye_sans_e_mail',
                'tests/Feature/Facturation/ReponseAuDevisEnLigneTest.php::test_un_nouvel_envoi_donne_un_nouveau_lien_et_rend_l_ancien_caduc',
                'tests/Feature/Facturation/ReponseAuDevisEnLigneTest.php::test_le_lien_d_un_magasin_ne_montre_ni_ne_touche_rien_d_un_autre',
                'tests/Feature/Facturation/ReponseAuDevisConcurrenceTest.php::test_deux_reponses_simultanees_par_le_meme_lien_n_en_enregistrent_qu_une',
                'tests/Feature/Facturation/ReponseAuDevisEnLigneTest.php::test_un_second_envoi_du_refus_dit_encore_que_le_refus_est_enregistre',
            ],
        ],
        'documents.devis-accepte-en-ligne-signe' => [
            'puce' => 'Documents de vente',
            'regle' => 'Avant sa réponse, le client lit le devis sur la page de son lien, sans PDF, et l\'e-mail d\'envoi n\'en porte pas ; après son acceptation, le même lien ne montre plus que « Devis accepté le … par … » et le PDF du devis signé, tant que le devis garde cette acceptation, et l\'e-mail de confirmation porte ce PDF ; le cadre « Bon pour accord » du PDF porte alors le cachet « Accepté en ligne », la date et l\'heure, le nom tapé, la référence de l\'acceptation (une série par magasin et par année) et le début de l\'empreinte du devis accepté, jamais l\'adresse IP ni le navigateur, et reste vide pour tout autre devis ; un devis refusé ou expiré ne s\'envoie plus (modèle D1, demande de l\'éditeur du 14/11/2026).',
            'tests' => [
                'tests/Feature/Facturation/ReponseAuDevisEnLigneTest.php::test_la_page_du_lien_montre_le_seul_devis_envoye_sans_indexation_ni_referent',
                'tests/Feature/Facturation/ReponseAuDevisEnLigneTest.php::test_la_page_du_lien_montre_tout_ce_que_le_pdf_du_devis_imprime',
                'tests/Feature/Facturation/ReponseAuDevisEnLigneTest.php::test_la_page_du_lien_montre_la_mention_de_franchise_et_la_note_du_pu_ht',
                'tests/Feature/Facturation/ReponseAuDevisEnLigneTest.php::test_un_second_envoi_de_l_acceptation_montre_encore_sa_confirmation',
                'tests/Feature/Facturation/ReponseAuDevisEnLigneTest.php::test_un_second_envoi_du_refus_dit_encore_que_le_refus_est_enregistre',
                'tests/Feature/Facturation/ReponseAuDevisEnLigneTest.php::test_le_refus_n_est_redit_qu_a_son_propre_lien',
                'tests/Feature/Facturation/ReponseAuDevisEnLigneTest.php::test_l_envoi_d_un_devis_dont_le_lien_ne_vaut_plus_au_depart_dit_sa_vraie_cause',
                'tests/Feature/Facturation/ReponseAuDevisEnLigneTest.php::test_le_pdf_du_lien_n_existe_qu_apres_l_acceptation_et_porte_le_devis_signe',
                'tests/Feature/Facturation/ReponseAuDevisEnLigneTest.php::test_accepter_enregistre_le_nom_la_date_l_empreinte_et_les_traces_une_seule_fois',
                'tests/Feature/Facturation/ReponseAuDevisEnLigneTest.php::test_le_cadre_bon_pour_accord_du_devis_accepte_en_ligne_porte_la_date_le_nom_la_reference_et_l_empreinte',
                'tests/Feature/Facturation/ReponseAuDevisEnLigneTest.php::test_le_cadre_bon_pour_accord_reste_vide_apres_un_refus_ou_une_modification',
                'tests/Feature/Facturation/ReponseAuDevisEnLigneTest.php::test_chaque_acceptation_prend_la_reference_suivante_de_la_serie_de_son_magasin',
                'tests/Feature/Facturation/ReponseAuDevisEnLigneTest.php::test_un_devis_refuse_ou_expire_ne_s_envoie_plus',
                'tests/Feature/Facturation/ReponseAuDevisEnLigneTest.php::test_un_devis_dont_le_lien_est_retire_avant_le_depart_de_l_e_mail_ne_part_pas',
                'tests/Feature/Facturation/ReponseAuDevisEnLigneTest.php::test_l_acceptation_confirme_au_client_avec_le_devis_et_previent_le_demandeur_et_le_proprietaire',
                'tests/Feature/Facturation/EnvoyerDocumentJobTest.php::test_le_devis_part_sans_pdf_et_dit_qu_il_attend_en_ligne',
                'tests/Browser/Parcours/ReponseAuDevisEnLigneTest.php › le client ne trouve aucun PDF sur la page de son lien avant de répondre, puis télécharge le devis signé depuis la confirmation de son acceptation',
                'tests/Browser/Parcours/ReponseAuDevisEnLigneTest.php › le client lit sur la page de son lien tout ce que le PDF du devis imprime, puis l’accepte, et un second envoi de son acceptation montre encore la confirmation',
                'tests/Browser/Parcours/ReponseAuDevisEnLigneTest.php › le client particulier lit son droit de rétractation, accepte son devis en ligne en tapant son nom, en cochant « Bon pour accord » et la demande de début anticipé, puis le lien ne montre que la confirmation',
                'tests/Browser/Demonstration/DansLaCopieTest.php › la responsable envoie une facture par e-mail, la lit dans « E-mails qui seraient partis » avec sa pièce jointe, puis le client accepte le devis par le lien de son e-mail, sans PDF, et sa confirmation part avec le devis signé',
            ],
        ],
        'documents.retractation-d-un-particulier' => [
            'puce' => 'Documents de vente',
            'regle' => 'À un particulier, la page du lien d\'un devis et l\'e-mail qui confirme son acceptation donnent son droit de rétractation de quatorze jours et le formulaire type, adressé au magasin qui envoie le devis ; la page recueille sa demande que la prestation commence avant la fin du délai, gardée avec son acceptation et au journal d\'audit et dite au magasin ; rien de tout cela pour un professionnel (décision de Claude T86).',
            'tests' => [
                'tests/Feature/Facturation/ReponseAuDevisEnLigneTest.php::test_la_page_d_un_particulier_donne_son_droit_de_retractation_son_formulaire_et_la_case_du_debut_anticipe',
                'tests/Feature/Facturation/ReponseAuDevisEnLigneTest.php::test_la_page_d_un_professionnel_ne_parle_pas_de_retractation_et_n_en_garde_rien',
                'tests/Feature/Facturation/ReponseAuDevisEnLigneTest.php::test_la_demande_de_debut_anticipe_se_garde_avec_l_acceptation_et_au_journal_d_audit',
                'tests/Feature/Facturation/ReponseAuDevisEnLigneTest.php::test_l_e_mail_qui_confirme_l_acceptation_d_un_particulier_donne_son_droit_de_retractation_et_le_devis_signe',
                'tests/Browser/Parcours/ReponseAuDevisEnLigneTest.php › le client particulier lit son droit de rétractation, accepte son devis en ligne en tapant son nom, en cochant « Bon pour accord » et la demande de début anticipé, puis le lien ne montre que la confirmation',
                'tests/Browser/Parcours/ReponseAuDevisEnLigneTest.php › le client professionnel accepte son devis en ligne sans information sur la rétractation ni demande de début anticipé',
            ],
        ],
        'documents.devis-de-depannage-a-domicile' => [
            'puce' => 'Documents de vente',
            'regle' => 'Un magasin peut cocher le réglage « Dépannage, réparation ou entretien à domicile », décoché par défaut, avec le prix d\'un devis payant, vide pour un devis gratuit : chaque devis à un particulier porte alors le lieu de l\'intervention, obligatoire et prérempli avec l\'adresse du client, que celle d\'un autre client choisi remplace tant que la personne n\'a pas retapé le lieu, « Devis gratuit » ou « Devis payant : X € TTC » et le droit de garder les pièces remplacées ; un devis signé chez le client imprime aussi le droit de rétractation et son formulaire ; le réglage et le prix se figent à l\'envoi ; rien pour un professionnel (décision de Claude T51.6).',
            'tests' => [
                'tests/Feature/Facturation/DevisDeDepannageADomicileTest.php::test_sans_le_reglage_le_devis_d_un_particulier_n_imprime_aucune_mention_de_depannage',
                'tests/Feature/Facturation/DevisDeDepannageADomicileTest.php::test_le_devis_d_un_particulier_imprime_le_lieu_le_devis_gratuit_et_les_pieces_remplacees',
                'tests/Feature/Facturation/DevisDeDepannageADomicileTest.php::test_un_devis_payant_imprime_son_prix_toutes_taxes_comprises',
                'tests/Feature/Facturation/DevisDeDepannageADomicileTest.php::test_le_devis_d_un_professionnel_n_imprime_rien_meme_quand_le_magasin_a_coche_le_reglage',
                'tests/Feature/Facturation/DevisDeDepannageADomicileTest.php::test_le_reglage_et_le_prix_du_devis_se_figent_a_l_envoi',
                'tests/Feature/Facturation/DevisDeDepannageADomicileTest.php::test_un_devis_de_depannage_sans_lieu_d_intervention_est_refuse',
                'tests/Feature/Facturation/DevisDeDepannageADomicileTest.php::test_un_brouillon_devenu_un_devis_de_depannage_ne_part_pas_sans_lieu',
                'tests/Feature/Facturation/DevisDeDepannageADomicileTest.php::test_signe_chez_le_client_le_devis_imprime_le_droit_de_retractation_et_son_formulaire',
                'tests/Feature/Facturation/DevisDeDepannageADomicileTest.php::test_la_base_refuse_un_depannage_sur_un_devis_de_professionnel_et_un_prix_de_devis_nul',
                'tests/Feature/Facturation/DevisDeDepannageADomicileTest.php::test_le_formulaire_preremplit_le_lieu_avec_l_adresse_du_particulier_et_le_cache_pour_un_professionnel',
                'tests/Feature/Facturation/DevisDeDepannageADomicileTest.php::test_un_devis_qui_part_apres_que_le_magasin_a_decoche_le_reglage_perd_son_lieu_et_sa_signature',
                'tests/Feature/Facturation/DevisDeDepannageADomicileTest.php::test_le_lieu_de_l_intervention_s_imprime_une_ligne_par_ligne_saisie',
                'tests/Feature/Facturation/DevisDeDepannageADomicileTest.php::test_la_modification_d_un_brouillon_fait_avant_le_reglage_preremplit_le_lieu',
                'tests/Feature/Facturation/DevisDeDepannageADomicileTest.php::test_le_lieu_suit_le_client_choisi_tant_que_la_personne_ne_l_a_pas_retape',
                'tests/Feature/Facturation/DevisDeDepannageADomicileTest.php::test_la_modification_d_un_brouillon_change_le_lieu_avec_le_client_sauf_un_lieu_retape',
                'tests/Feature/Filament/ParametresFacturesTest.php::test_le_proprietaire_coche_le_depannage_a_domicile_et_regle_le_prix_du_devis',
                'tests/Browser/Parcours/DevisDeDepannageADomicileTest.php › chaque compte qui règle les paramètres du magasin coche le dépannage à domicile et le prix du devis dans « Factures et devis », et le réglage s’enregistre',
                'tests/Browser/Parcours/DevisDeDepannageADomicileTest.php › chaque compte qui fait un devis à un particulier y trouve le lieu de l’intervention prérempli, coche « Devis signé chez le client », et la fiche puis le PDF numéroté les montrent',
                'tests/Browser/Parcours/DevisDeDepannageADomicileTest.php › chaque compte qui modifie un brouillon fait avant le réglage y trouve le lieu de l’intervention prérempli, l’enregistre, et la fiche le montre ligne par ligne',
            ],
        ],
        'documents.devis-transforme-en-facture' => [
            'puce' => 'Documents de vente',
            'regle' => 'Un devis accepté se transforme en facture, une seule fois, par un compte autorisé à vendre ; la facture reprend ses lignes et ses prix et porte « Établie d\'après le devis n° … accepté le … » ; un devis ne réserve aucun stock, ses lignes et l\'avis de son acceptation signalent un stock insuffisant.',
            'tests' => [
                'tests/Feature/Facturation/TransformerUnDevisEnFactureTest.php::test_la_facture_reprend_les_lignes_du_devis_accepte_et_dit_d_ou_elle_vient',
                'tests/Feature/Facturation/TransformerUnDevisEnFactureTest.php::test_un_devis_ne_se_transforme_qu_une_fois',
                'tests/Feature/Facturation/TransformerUnDevisEnFactureTest.php::test_les_lignes_reprises_du_devis_ne_se_modifient_qu_avec_l_autorisation_des_remises_et_des_prix',
                'tests/Feature/Facturation/ReponseAuDevisEnLigneTest.php::test_l_avis_d_une_acceptation_dit_quels_produits_n_ont_plus_assez_de_stock',
                'tests/Feature/Facturation/DevisConversionTest.php::test_impossible_de_convertir_deux_fois_le_meme_devis',
            ],
        ],
        'documents.un-produit-une-ligne' => [
            'puce' => 'Documents de vente',
            'regle' => 'Un produit n\'a qu\'une ligne d\'un ticket, d\'une facture ou d\'un devis : le choisir de nouveau augmente la quantité de sa ligne ; un service suit la même règle, sauf un service sans prix de référence à un autre prix ; aucun document ne s\'enregistre avec deux lignes du même produit, ni du même service au même prix et au même taux, quel que soit l\'écran ou l\'API ; un avoir garde une ligne par ligne du document qu\'il corrige (décision du 26/10/2026).',
            'tests' => [
                'tests/Feature/Facturation/LignesUniquesTest.php::test_une_facture_avec_deux_lignes_du_meme_produit_est_refusee_meme_a_des_conditions_differentes',
                'tests/Feature/Facturation/LignesUniquesTest.php::test_un_brouillon_et_un_devis_modifies_avec_deux_lignes_du_meme_produit_sont_refuses',
                'tests/Feature/Facturation/LignesUniquesTest.php::test_un_service_n_a_qu_une_ligne_par_prix_et_par_taux',
                'tests/Feature/Facturation/LignesUniquesTest.php::test_le_retour_article_par_article_d_une_ligne_de_deux_rend_les_montants_de_deux_lignes',
                'tests/Feature/Filament/UnProduitUneLigneTest.php::test_le_meme_produit_ajoute_deux_fois_donne_une_seule_ligne',
                'tests/Feature/Filament/UnProduitUneLigneTest.php::test_chaque_clic_sur_un_produit_ajoute_un_a_sa_quantite_choisie',
                'tests/Feature/Filament/UnProduitUneLigneTest.php::test_sans_l_autorisation_l_ajout_a_une_ligne_remisee_ou_a_un_autre_prix_est_refuse',
                'tests/Feature/Filament/UnProduitUneLigneTest.php::test_un_brouillon_rouvert_garde_ses_lignes',
            ],
        ],

        // Prix et TVA des ventes.
        'prix.taux-par-defaut' => [
            'puce' => 'Prix et TVA des ventes',
            'regle' => 'Le taux de TVA se saisit librement, 20 % par défaut (8,5 % pour un magasin de la Guadeloupe, de la Martinique ou de La Réunion) ; une ligne de produit prend le taux de sa fiche.',
            'tests' => [
                'tests/Unit/TerritoireTvaTest.php::test_le_taux_propose_est_le_taux_normal_du_territoire',
                'tests/Unit/TerritoireTvaTest.php::test_un_taux_hors_de_ceux_en_vigueur_est_signale',
                'tests/Feature/Societe/ParametresFiscauxSocieteTest.php::test_un_magasin_de_la_martinique_propose_8_5_pour_cent_sur_un_service',
                'tests/Feature/Facturation/CreerFactureActionTest.php::test_une_ligne_de_service_prend_le_taux_de_sa_fiche',
                'tests/Feature/Facturation/CreerFactureActionTest.php::test_une_ligne_de_service_sans_taux_prend_celui_du_territoire_du_magasin',
            ],
        ],
        'prix.prix-de-vente-arrondi-une-fois' => [
            'puce' => 'Prix et TVA des ventes',
            'regle' => 'Seul le prix de vente TTC est un prix arrondi, une seule fois, quand la facture d\'achat ou l\'inventaire d\'ouverture enregistre le produit, au barème du magasin.',
            'tests' => [
                'tests/Unit/BaremePrixDeVenteTest.php::test_le_prix_de_vente_ajoute_le_benefice_au_prix_dachat_puis_la_tva',
                'tests/Unit/BaremePrixDeVenteTest.php::test_l_arrondi_ramene_le_prix_au_x9_le_plus_proche',
                'tests/Unit/BaremePrixDeVenteTest.php::test_un_montant_du_bareme_plus_precis_que_le_centime_est_refuse_jamais_arrondi',
                'tests/Feature/Filament/FactureAchatResourceTest.php::test_le_bareme_du_magasin_propose_le_prix_de_vente_dun_nouveau_produit',
                'tests/Feature/Filament/FactureAchatResourceTest.php::test_le_prix_de_vente_saisi_ne_change_jamais_le_prix_dachat',
            ],
        ],
        'prix.arrondi-du-prix-de-vente' => [
            'puce' => 'Prix et TVA des ventes',
            'regle' => 'Le barème du magasin ramène son prix de vente TTC, si le magasin coche « Arrondir le prix de vente » (décochée au départ), à un prix en 9, à l\'euro le plus proche ou au multiple de 5 € le plus proche ; la formule se calcule sur le prix exact, jamais sur le prix déjà arrondi au centime, le milieu monte, un prix qui deviendrait 0 € (pour un prix en 9, un prix sous 5 €) reste tel quel ; le choix se lit et se règle dans Paramètres > Prix de vente, et chaque changement s\'inscrit au journal d\'audit.',
            'tests' => [
                'tests/Unit/ArrondiDuPrixDeVenteTest.php::test_chaque_exemple_de_l_editeur_dans_sa_formule',
                'tests/Unit/ArrondiDuPrixDeVenteTest.php::test_le_milieu_monte',
                'tests/Unit/ArrondiDuPrixDeVenteTest.php::test_un_prix_qui_deviendrait_zero_reste_tel_quel',
                'tests/Unit/BaremePrixDeVenteTest.php::test_le_milieu_se_juge_sur_le_prix_exact_jamais_sur_le_prix_au_centime',
                'tests/Unit/ArrondiDuPrixDeVenteAuHasardTest.php::test_chaque_formule_sur_300_prix_tires_au_hasard_contre_un_calcul_independant',
                'tests/Feature/Filament/ParametresPrixDeVenteTest.php::test_le_choix_de_la_formule_ne_se_montre_que_la_case_cochee',
                'tests/Feature/Filament/ParametresPrixDeVenteTest.php::test_changer_la_formule_s_inscrit_au_journal_d_audit',
                'tests/Feature/Achats/FactureAchatActionsTest.php::test_chaque_formule_d_arrondi_donne_le_prix_de_vente_d_un_nouveau_produit',
                'tests/Feature/SemisCompletTest.php::test_le_semis_complet_remplit_toute_la_base_et_tous_les_cas',
            ],
        ],
        'prix.remises-et-prix' => [
            'puce' => 'Prix et TVA des ventes',
            'regle' => 'Accorder une remise, fixer le prix d\'un service et vendre un produit à un autre prix que sa fiche exigent l\'autorisation « accorder des remises et fixer le prix d\'un service », que les responsables et le propriétaire ont toujours, précochée pour les administrateurs, jamais pour les vendeurs et les observateurs, et qu\'un cabinet n\'a jamais ; sans elle, une ligne prend le prix de sa fiche.',
            'tests' => [
                'tests/Feature/Facturation/RemisesEtPrixTest.php::test_le_proprietaire_et_le_responsable_ont_toujours_remises_et_prix_le_modele_de_l_administrateur_la_precoche_et_aucun_autre_modele',
                'tests/Feature/Facturation/RemisesEtPrixTest.php::test_un_vendeur_n_accorde_aucune_remise_meme_par_requete_forgee',
                'tests/Feature/Facturation/RemisesEtPrixTest.php::test_seul_un_membre_autorise_vend_un_produit_a_un_autre_prix_que_celui_de_sa_fiche',
                'tests/Feature/Facturation/RemisesEtPrixTest.php::test_un_vendeur_vend_un_service_a_son_prix_de_reference_sans_pouvoir_le_changer',
                'tests/Feature/Facturation/DerogationsDePrixTest.php::test_une_ligne_deja_accordee_ne_couvre_qu_une_ligne_en_tout_point_identique',
            ],
        ],
        'prix.calcul-depuis-le-ttc' => [
            'puce' => 'Prix et TVA des ventes',
            'regle' => 'Toute vente se calcule une seule fois, à son enregistrement, depuis les prix TTC, ligne par ligne : la TVA de chaque ligne est son TTC × taux ÷ (1 + taux), arrondie une fois au centime le plus proche (un demi-centime au centime supérieur), et son HT le TTC moins cette TVA ; la somme des TVA des lignes de chaque taux se ramène à la TVA du TTC du taux (décision de Claude, D76, plutôt que le TTC moins le HT arrondi : un article seul à 9,99 € fait 8,32 € HT, comme son PU HT affiché), d\'un centime par ligne au plus, d\'abord sur la ligne dont la TVA arrondie s\'écarte le plus de sa TVA exacte, à égalité celle au plus gros TTC, puis la première ; la TVA de chaque taux s\'écarte ainsi de sa base HT × le taux d\'un demi-centime × (1 + taux) au plus ; un même panier a les mêmes montants pour tout client (décision de l\'éditeur du 14/11/2026).',
            'tests' => [
                'tests/Feature/Facturation/PolitiqueDArrondiTest.php::test_cinquante_euros_ttc_font_41_67_ht_a_l_ecran_et_sur_la_vente_quel_que_soit_le_decoupage_et_le_client',
                'tests/Feature/Facturation/PolitiqueDArrondiTest.php::test_quatre_articles_a_65_euros_ttc_font_216_67_ht_et_43_33_de_tva_en_une_ou_quatre_lignes',
                'tests/Feature/Facturation/PolitiqueDArrondiTest.php::test_le_meme_panier_donne_les_memes_montants_a_un_particulier_et_a_un_professionnel',
                'tests/Feature/Facturation/TvaLigneParLigneTest.php::test_une_facture_professionnelle_calcule_la_tva_ligne_par_ligne_et_ajuste_un_centime_par_taux',
                'tests/Feature/Facturation/TvaLigneParLigneTest.php::test_le_contenu_signe_et_le_pdf_portent_les_montants_de_chaque_ligne',
                'tests/Unit/CalculateurLigneTest.php::test_un_demi_centime_exact_arrondit_la_tva_au_centime_superieur',
                'tests/Unit/CalculateurLigneTest.php::test_la_tva_d_une_ligne_seule_s_arrondit_une_seule_fois_sur_son_ttc',
                'tests/Unit/CalculateurLigneTest.php::test_le_meme_total_donne_les_memes_montants_quel_que_soit_le_decoupage',
                'tests/Unit/CalculateurLigneTest.php::test_le_centime_d_ecart_d_un_taux_va_a_la_ligne_dont_la_tva_est_la_plus_arrondie',
                'tests/Unit/CalculateurLigneTest.php::test_a_egalite_le_centime_va_a_la_ligne_au_plus_gros_ttc',
                'tests/Unit/CalculateurLigneTest.php::test_une_somme_trop_basse_ajoute_un_centime_de_tva',
                'tests/Unit/CalculateurLigneTest.php::test_les_quinze_lignes_de_l_exemple_montre_a_l_editeur',
                'tests/Unit/CalculateurLigneAuHasardTest.php::test_2000_ventes_aleatoires_se_calculent_ligne_par_ligne_et_taux_par_taux_sur_leur_ttc',
                'tests/Feature/Facturation/ExempleDeQuinzeLignesTest.php::test_le_calcul_des_quinze_lignes_donne_les_montants_verifies',
                'tests/Feature/Facturation/ExempleDeQuinzeLignesTest.php::test_le_meme_panier_en_ticket_a_les_memes_montants_et_imprime_les_pu_ttc',
                'tests/Feature/Proprietes/CalculsAuHasardTest.php::test_la_tva_de_chaque_taux_reste_a_six_dixiemes_de_centime_de_sa_base_fois_le_taux',
                'tests/Feature/Proprietes/CalculsAuHasardTest.php::test_une_vente_tiree_au_hasard_suit_la_regle_de_la_tva_ligne_par_ligne',
            ],
        ],
        'prix.pu-ht-a-six-decimales' => [
            'puce' => 'Prix et TVA des ventes',
            'regle' => 'Le PU HT d\'une ligne est son PU TTC ÷ (1 + taux), enregistré et signé avec au plus six décimales, celui de la facture électronique : la quantité × ce PU HT s\'écarte du HT de la ligne de moins de deux centimes jusqu\'à 10 000 articles ; aucun montant ne se calcule sur un prix affiché.',
            'tests' => [
                'tests/Unit/CalculateurLigneTest.php::test_le_pu_ht_se_calcule_avec_au_plus_six_decimales',
                'tests/Unit/CalculateurLigneTest.php::test_le_pu_ht_retombe_sur_le_ht_de_la_ligne_a_moins_de_deux_centimes',
                'tests/Unit/CalculateurLigneTest.php::test_le_pu_ht_exact_retombe_a_moins_de_deux_centimes_meme_sur_une_ligne_ajustee',
                'tests/Unit/CalculateurLigneAuHasardTest.php::test_10000_lignes_aleatoires_egalent_le_calcul_exact',
                'tests/Feature/Facturation/PolitiqueDArrondiTest.php::test_quatre_articles_a_65_euros_ttc_font_216_67_ht_et_43_33_de_tva_en_une_ou_quatre_lignes',
            ],
        ],
        'prix.pu-ht-affiche-d-un-article' => [
            'puce' => 'Prix et TVA des ventes',
            'regle' => 'Le PU HT affiché d\'une vente est, partout, celui d\'un article : son PU TTC moins la TVA d\'un article, arrondie une fois au centime, un demi-centime au centime supérieur (9,99 € TTC à 20 % : 8,32 € ; 10,00 € : 8,33 € ; 0,99 € : 0,82 €), un seul calcul que la fiche du produit, la caisse, les lignes des formulaires, les fiches et les PDF des documents et la page publique du devis appellent ; aucun montant ne change (décision de l\'éditeur du 14/11/2026).',
            'tests' => [
                'tests/Unit/CalculateurLigneTest.php::test_le_pu_ht_affiche_d_une_vente_est_le_pu_ttc_moins_la_tva_d_un_article_arrondie',
                'tests/Unit/CalculateurLigneAuHasardTest.php::test_le_pu_ht_affiche_est_exact_sur_tous_les_prix_de_0_01_a_100_euros',
                'tests/Unit/PuHtAfficheDesVentesTest.php::test_le_calculateur_n_offre_qu_un_calcul_du_pu_ht_affiche_depuis_le_pu_ttc',
                'tests/Unit/PuHtAfficheDesVentesTest.php::test_aucun_ecran_ni_aucun_pdf_ne_met_en_forme_autrement_le_pu_ht_d_une_vente',
                'tests/Feature/Filament/ProduitResourceTest.php::test_la_fiche_d_un_produit_montre_le_pu_ht_d_un_article',
                'tests/Feature/Filament/CaisseTest.php::test_a_la_caisse_le_pu_ht_est_celui_d_un_article_pour_tout_client',
                'tests/Feature/Filament/FactureResourceTest.php::test_le_champ_du_pu_ht_est_celui_d_un_article_quels_que_soient_le_client_et_la_nature_de_la_vente',
                'tests/Feature/Filament/FactureResourceTest.php::test_la_fiche_d_une_facture_montre_le_pu_ht_d_un_savon_a_9_99_euros_8_32_euros',
                'tests/Feature/Facturation/FacturePdfGeneratorTest.php::test_un_savon_a_9_99_euros_ttc_imprime_un_pu_ht_de_8_32_euros',
                'tests/Feature/Facturation/FacturePdfGeneratorTest.php::test_le_pu_ht_d_un_article_s_imprime_aux_taux_reduits_et_pour_un_petit_prix',
                'tests/Feature/Facturation/ExempleDeQuinzeLignesTest.php::test_la_facture_a_un_professionnel_imprime_le_pu_ht_d_un_article_et_les_montants_verifies',
                'tests/Feature/Facturation/ReponseAuDevisEnLigneTest.php::test_la_page_du_lien_d_un_devis_a_un_professionnel_montre_le_pu_ht_d_un_article',
                'tests/Browser/Parcours/PuHtAfficheTest.php › le responsable lit le PU HT d’un article, 8,32 € pour un savon à 9,99 €, sur la fiche et sur le PDF d’une facture à un professionnel, et sur la fiche d’un ticket',
                'tests/Browser/Parcours/PuHtAfficheTest.php › le vendeur change le client de son brouillon, et le PU HT des lignes reste celui d’un article, pour un professionnel comme pour un particulier',
            ],
        ],
        'prix.retours' => [
            'puce' => 'Prix et TVA des ventes',
            'regle' => 'Un retour rend, pour tous les articles d\'une ligne rendus jusqu\'ici, le même calcul sur leur TTC (sa TVA arrondie une fois, son HT le TTC moins cette TVA), sans jamais dépasser le HT ni la TVA de la ligne, moins ce que les retours précédents ont rendu ; le retour de toute la ligne rend exactement ses montants ; dans un avoir, la TVA de chaque taux se ramène vers celle de son TTC d\'un centime par ligne au plus, seulement sur une ligne rendue en partie et seulement si ce centime garde la ligne de l\'avoir et ce qui reste de la ligne vendue dans leurs bornes (une TVA à un centime au plus de celle du TTC de ce qui reste, un HT à moins de deux centimes de la quantité × le PU HT), si bien que l\'avoir qui solde une ligne en rend une TVA à un centime au plus de celle de son TTC ; un avoir qui ne rend que des lignes entières en garde les montants, et leurs écarts s\'additionnent (9 articles à 25,00 € dont les trois premiers sont ajustés, rendus en entier : 12,48 € de TVA pour 75,00 €) (décision de Claude, D76).',
            'tests' => [
                'tests/Unit/CalculateurLigneTest.php::test_les_retours_partiels_rendent_le_calcul_de_la_vente_encadre_par_la_ligne',
                'tests/Unit/CalculateurLigneTest.php::test_un_retour_rend_le_calcul_de_la_vente_sur_les_articles_rendus',
                'tests/Unit/CalculateurLigneTest.php::test_un_retour_ne_rend_jamais_plus_que_la_tva_de_la_ligne',
                'tests/Unit/CalculateurLigneTest.php::test_aucun_retour_ne_rend_un_montant_negatif',
                'tests/Unit/CalculateurLigneTest.php::test_un_avoir_ramene_la_tva_de_son_taux_sur_une_ligne_rendue_en_partie',
                'tests/Unit/CalculateurLigneTest.php::test_un_avoir_qui_ne_rend_que_des_lignes_entieres_en_garde_les_montants',
                'tests/Unit/CalculateurLigneTest.php::test_apres_un_centime_d_ajustement_aucun_retour_ne_rend_un_montant_negatif',
                'tests/Unit/CalculateurLigneTest.php::test_un_avoir_de_plusieurs_lignes_entieres_additionne_leurs_ecarts',
                'tests/Unit/CalculateurLigneTest.php::test_des_avoirs_successifs_ne_reportent_pas_leurs_centimes_sur_celui_qui_solde_la_ligne',
                'tests/Unit/CalculateurLigneAuHasardTest.php::test_2000_ventes_creditees_par_des_avoirs_successifs_de_plusieurs_lignes_gardent_les_bornes_de_chaque_ligne',
                'tests/Feature/Facturation/AvoirActionsTest.php::test_des_avoirs_successifs_d_une_ligne_ne_reportent_pas_leurs_centimes_sur_celui_qui_la_solde',
                'tests/Feature/Facturation/TotauxDeLaNormeEuropeenneTest.php::test_un_avoir_de_lignes_entieres_d_un_meme_taux_additionne_leurs_ecarts',
                'tests/Feature/Facturation/TvaLigneParLigneTest.php::test_le_retour_d_une_ligne_ne_depasse_jamais_sa_part_de_tva',
                'tests/Feature/Facturation/PolitiqueDArrondiTest.php::test_les_retours_partiels_soldent_la_ligne_au_centime',
                'tests/Feature/Facturation/AvoirActionsTest.php::test_le_retour_d_une_ligne_ajustee_credite_exactement_ses_montants',
                'tests/Feature/Facturation/MentionsFiscalesTest.php::test_chaque_avoir_d_une_ligne_rendue_en_trois_fois_garde_la_note_du_pu_ht_d_un_article',
            ],
        ],
        'prix.exoneration-et-franchise' => [
            'puce' => 'Prix et TVA des ventes',
            'regle' => 'Une vente exonérée se paie au prix hors taxe, calculé de la même façon, sans TVA ; un magasin en franchise en base vend à 0 % au même prix TTC, avec la mention « TVA non applicable, art. 293 B du CGI ».',
            'tests' => [
                'tests/Feature/Facturation/NatureOperationTest.php::test_un_export_a_un_professionnel_se_paie_au_prix_hors_taxe_sans_tva_avec_sa_mention',
                'tests/Feature/Filament/FactureResourceTest.php::test_sortir_de_la_tva_francaise_garde_le_montant_d_un_service_a_9_99_euros_ttc',
                'tests/Feature/Filament/FactureResourceTest.php::test_un_service_a_son_prix_de_reference_sorti_de_la_tva_francaise_garde_son_montant',
                'tests/Browser/Parcours/PuHtAfficheTest.php › le responsable fait passer en prestation hors UE la facture d’un service à 9,99 € TTC, dont le prix sans TVA devient 8,32 €, son montant inchangé',
                'tests/Feature/Facturation/FranchiseEnBaseTest.php::test_un_ticket_en_franchise_est_a_zero_pour_cent_au_meme_prix_ttc_avec_la_mention',
                'tests/Feature/Facturation/FranchiseEnBaseTest.php::test_le_meme_ticket_au_reel_coute_le_meme_prix_ttc_sans_la_mention',
                'tests/Feature/Facturation/CreerFactureActionTest.php::test_une_vente_a_un_professionnel_en_franchise_est_sans_tva_au_meme_prix',
            ],
        ],
        'prix.achats-aux-montants-du-fournisseur' => [
            'puce' => 'Prix et TVA des ventes',
            'regle' => 'Un achat garde les montants qu\'écrit la facture du fournisseur : son PU HT s\'enregistre avec au plus six décimales et s\'affiche tel qu\'il est enregistré, comme le coût unitaire d\'un inventaire d\'ouverture ; PILIQI propose le HT de chaque ligne et la TVA de chaque taux, que la personne remplace par ceux de la facture, acceptés jusqu\'à 0,02 € par ligne pour le HT et 1 centime par ligne du taux pour la TVA ; au-delà, une confirmation au journal d\'audit marque le document « TVA à vérifier » ; un avoir fournisseur garde de même les montants de la note d\'avoir, sans jamais rendre plus que la TVA restante du taux.',
            'tests' => [
                'tests/Feature/Achats/TvaDuFournisseurTest.php::test_un_pu_ht_a_six_decimales_se_garde_tel_quel_et_fait_le_cout_moyen',
                'tests/Unit/CalculateurLigneTest.php::test_un_pu_ht_s_affiche_tel_qu_il_est_enregistre_sans_zero_inutile_au_dela_de_deux_decimales',
                'tests/Feature/Achats/TvaDuFournisseurTest.php::test_un_ht_de_ligne_s_accepte_jusqu_a_deux_centimes_d_ecart',
                'tests/Feature/Achats/TvaDuFournisseurTest.php::test_une_tva_s_accepte_jusqu_a_un_centime_par_ligne_du_taux',
                'tests/Feature/Achats/TvaDuFournisseurTest.php::test_sans_montant_ecrit_la_facture_garde_le_calcul_de_piliqi',
                'tests/Feature/Achats/TvaDesAvoirsFournisseurTest.php::test_la_tva_proposee_suit_le_ht_qu_ecrit_la_note_d_avoir',
                'tests/Feature/Achats/TvaDesAvoirsFournisseurTest.php::test_un_avoir_ne_rend_jamais_plus_que_la_tva_restante_du_taux',
                'tests/Unit/CalculateurLigneAuHasardTest.php::test_2000_achats_aleatoires_ont_la_tva_du_total_ht_de_chaque_taux',
            ],
        ],
        'prix.sommes-des-montants-enregistres' => [
            'puce' => 'Prix et TVA des ventes',
            'regle' => 'Ensuite plus rien ne s\'arrondit ni ne se recalcule : une clôture, un relevé, un tableau de bord additionne les montants enregistrés de ses documents ; les montants se calculent en centimes entiers, et aucun total ne s\'obtient par une somme que la base ferait sur une colonne décimale.',
            'tests' => [
                'tests/Feature/Facturation/PolitiqueDArrondiTest.php::test_deux_tickets_de_25_euros_font_41_66_ht_dans_la_cloture_qui_additionne_les_tickets',
                'tests/Feature/Filament/FacturesAEncaisserTest.php::test_le_restant_du_se_calcule_en_centimes_sans_somme_sql',
                'tests/Unit/CalculateurLigneLimitesTest.php::test_les_conversions_en_centimes_arrondissent_au_bon_endroit',
                'tests/Unit/CalculateurLigneAuHasardTest.php::test_larrondi_au_centime_est_exact_sur_tous_les_demi_centimes_jusqua_100_euros',
            ],
        ],

        // Ventes hors de France.
        'hors-france.natures-d-operation' => [
            'puce' => 'Ventes hors de France',
            'regle' => 'La nature d\'opération de la facture (export, livraison vers un DOM, livraison intracommunautaire, prestation autoliquidée à un professionnel de l\'UE, prestation hors UE) n\'exonère que si toutes ses conditions sont réunies, dont un n° de TVA de l\'UE valide sur VIES le jour même, consultation conservée ; une société de services ne voit et n\'accepte que les natures qui ne portent pas sur des biens.',
            'tests' => [
                'tests/Feature/Facturation/NatureOperationTest.php::test_une_livraison_intracommunautaire_retient_la_consultation_vies_du_jour',
                'tests/Feature/Facturation/NatureOperationTest.php::test_une_livraison_intracommunautaire_sans_toutes_ses_conditions_est_refusee',
                'tests/Feature/Facturation/NatureOperationTest.php::test_une_livraison_vers_un_dom_se_paie_au_prix_hors_taxe_avec_sa_mention',
                'tests/Feature/Facturation/NatureOperationTest.php::test_une_prestation_autoliquidee_exige_un_client_etabli_dans_un_autre_etat_membre',
                'tests/Feature/Facturation/NatureOperationTest.php::test_une_prestation_hors_ue_exige_l_identifiant_du_client',
                'tests/Feature/Filament/EcransSelonLeTypeTest.php::test_sans_articles_seules_les_natures_sans_biens_sont_proposees_et_acceptees_au_brouillon',
                'tests/Feature/Facturation/NatureOperationTest.php::test_un_magasin_de_martinique_ne_livre_pas_en_exoneration_dans_son_propre_departement',
            ],
        ],
        'hors-france.preuves-d-export' => [
            'puce' => 'Ventes hors de France',
            'regle' => 'Les références des preuves d\'export et de livraison sont enregistrées sur la facture et celles qui manquent sont rappelées : une vente hors de l\'Union sans sa preuve de douane est en orange dans l\'« À faire » jusqu\'au 30e jour, puis en rouge à partir du 31e ; les noter exige l\'autorisation « noter les preuves d\'exonération et les bordereaux de détaxe », possible même dans un magasin fermé.',
            'tests' => [
                'tests/Feature/Facturation/PreuvesOperationTest.php::test_un_export_avec_sa_declaration_d_export_est_complet',
                'tests/Feature/Facturation/PreuvesOperationTest.php::test_une_livraison_intracommunautaire_avec_un_seul_document_de_transport_attend_une_seconde_preuve',
                'tests/Feature/Filament/AFaireDuMagasinTest.php::test_la_preuve_d_export_est_en_orange_jusqu_au_30e_jour_puis_en_rouge_a_partir_du_31e',
                'tests/Feature/Filament/AFaireDuMagasinTest.php::test_la_preuve_d_un_export_se_note_encore_apres_la_fermeture_du_magasin',
                'tests/Feature/Facturation/PreuvesOperationTest.php::test_le_bouton_ajouter_une_preuve_est_reserve_a_qui_est_autorise_a_noter_les_preuves_d_une_vente_exoneree',
                'tests/Feature/Facturation/FacturePolicyTest.php::test_justifier_une_vente_selon_le_role',
                'tests/Feature/Facturation/PreuvesOperationTest.php::test_une_preuve_notee_apres_la_cession_du_magasin_justifie_encore_l_export',
                'tests/Feature/Facturation/PreuvesOperationTest.php::test_un_magasin_suspendu_enregistre_encore_une_preuve',
            ],
        ],
        'hors-france.exoneration-non-prouvee' => [
            'puce' => 'Ventes hors de France',
            'regle' => 'Sans preuve de sortie 150 jours après la vente, un export ou une livraison vers un DOM se régularise d\'un seul geste d\'un compte autorisé à vendre (jamais le propriétaire) : un avoir sans retour en stock et une facture à la TVA française au même prix TTC, que le crédit de l\'avoir règle ; la vente entre dans l\'« À faire » ce jour-là, en rouge.',
            'tests' => [
                'tests/Feature/Facturation/ExonerationNonProuveeTest.php::test_un_export_sans_preuve_au_150e_jour_se_regularise_a_la_tva_francaise_au_meme_prix_ttc',
                'tests/Feature/Facturation/ExonerationNonProuveeTest.php::test_avant_le_150e_jour_la_regularisation_est_refusee',
                'tests/Feature/Facturation/ExonerationNonProuveeTest.php::test_une_vente_dont_la_preuve_de_sortie_est_enregistree_ne_se_regularise_pas',
                'tests/Feature/Facturation/ExonerationNonProuveeTest.php::test_le_proprietaire_ne_regularise_pas',
                'tests/Feature/Facturation/ExonerationNonProuveeTest.php::test_une_demande_repetee_rend_la_meme_facture_sans_doublon',
                'tests/Feature/Facturation/ExonerationNonProuveeTest.php::test_l_a_faire_et_la_liste_filtree_montrent_l_exoneration_non_prouvee',
            ],
        ],
        'hors-france.detaxe' => [
            'puce' => 'Ventes hors de France',
            'regle' => 'Détaxe : le ticket reste à la TVA française, on note le n° du bordereau, la TVA n\'est régularisée qu\'après le visa, dont la date se note une fois par bordereau, inscrite au journal d\'audit ; jusque-là, le ticket attend son visa dans l\'« À faire ».',
            'tests' => [
                'tests/Feature/Facturation/BordereauDetaxeTest.php::test_noter_le_bordereau_ne_change_pas_le_ticket',
                'tests/Feature/Facturation/BordereauDetaxeTest.php::test_le_bouton_noter_le_bordereau_est_reserve_a_qui_est_autorise_a_noter_les_preuves_sur_un_ticket_detaxable',
                'tests/Feature/Facturation/VisaDuBordereauTest.php::test_le_visa_se_note_une_fois_sur_le_bordereau_qui_fait_foi_et_s_inscrit_au_journal_d_audit',
                'tests/Feature/Facturation/VisaDuBordereauTest.php::test_le_ticket_detaxe_attend_son_visa_dans_l_a_faire_jusqu_a_ce_qu_il_soit_note',
                'tests/Feature/Facturation/VisaDuBordereauTest.php::test_la_fiche_note_le_visa_meme_dans_un_magasin_ferme',
                'tests/Feature/Facturation/BordereauDetaxeTest.php::test_un_magasin_suspendu_note_encore_un_bordereau',
            ],
        ],

        // Paiements et avoirs.
        'paiements.montant-egal-au-total-impute' => [
            'puce' => 'Paiements et avoirs',
            'regle' => 'Le montant d\'un paiement est égal au total imputé sur les factures, sans jamais dépasser le restant dû.',
            'tests' => [
                'tests/Feature/Facturation/EnregistrerPaiementActionTest.php::test_un_montant_recu_superieur_au_total_impute_est_refuse',
                'tests/Feature/Facturation/EnregistrerPaiementActionTest.php::test_un_montant_recu_egal_au_total_impute_sur_deux_factures_les_regle_toutes_les_deux',
                'tests/Feature/Facturation/EnregistrerPaiementActionTest.php::test_impossible_dallouer_plus_que_le_solde_restant_dune_facture',
                'tests/Feature/Facturation/EnregistrerPaiementActionTest.php::test_impossible_dallouer_un_paiement_a_la_facture_dun_autre_client',
            ],
        ],
        'paiements.plusieurs-modes' => [
            'puce' => 'Paiements et avoirs',
            'regle' => 'Une vente se règle en un ou plusieurs modes (espèces, carte bancaire, chèque, virement, prélèvement, qui n\'est pas proposé à la caisse), d\'un seul geste, chaque part étant un paiement ; à la caisse, les parts et le crédit d\'avoir égalent exactement le total et seule la part en espèces rend la monnaie ; sur une facture, leur somme ne dépasse jamais le restant dû.',
            'tests' => [
                'tests/Feature/Facturation/ReglementEnPlusieursModesTest.php::test_un_ticket_se_regle_moitie_en_especes_moitie_par_carte',
                'tests/Feature/Facturation/ReglementEnPlusieursModesTest.php::test_la_somme_des_parts_doit_egaler_le_reste_a_payer',
                'tests/Feature/Facturation/ReglementEnPlusieursModesTest.php::test_seule_la_part_en_especes_rend_la_monnaie',
                'tests/Feature/Facturation/ReglementEnPlusieursModesTest.php::test_une_facture_s_encaisse_en_deux_modes_d_un_seul_geste',
                'tests/Feature/Facturation/ReglementEnPlusieursModesTest.php::test_les_parts_d_une_facture_ne_depassent_jamais_ce_qui_reste_du',
                'tests/Feature/Filament/CaisseTest.php::test_le_prelevement_n_est_pas_propose_a_la_caisse',
                'tests/Unit/ReglementComptantTest.php::test_a_la_caisse_le_prelevement_est_refuse_et_hors_de_la_caisse_chaque_mode_regle',
            ],
        ],
        'paiements.mode-avoir' => [
            'puce' => 'Paiements et avoirs',
            'regle' => 'Le crédit d\'avoir ne fait entrer aucun argent : il s\'affiche comme le mode « Avoir » (crédit du client imputé d\'office, ou bon d\'avoir dont on saisit le numéro) et s\'enregistre comme une imputation, jamais comme un paiement d\'un mode.',
            'tests' => [
                'tests/Feature/Facturation/ReglementEnPlusieursModesTest.php::test_le_credit_du_client_s_affiche_comme_avoir_et_s_impute_d_office',
                'tests/Feature/Facturation/ReglementEnPlusieursModesTest.php::test_un_reglement_par_avoir_ne_cree_aucun_paiement_d_un_mode',
                'tests/Feature/Facturation/ReglementEnPlusieursModesTest.php::test_un_bon_d_avoir_et_deux_modes_reglent_un_meme_ticket',
                'tests/Feature/Facturation/ReglementEnPlusieursModesTest.php::test_un_credit_consomme_entre_l_ecran_et_la_validation_refuse_la_vente_sans_rien_enregistrer',
            ],
        ],
        'paiements.contre-passation' => [
            'puce' => 'Paiements et avoirs',
            'regle' => 'Un paiement erroné se corrige par une contre-passation (paiement opposé, lié à l\'original et signé), puis par le bon paiement ; à la contre-passation, le crédit d\'avoir disponible du client s\'impute aussitôt sur ce qui reste dû, dans la même transaction signée.',
            'tests' => [
                'tests/Feature/Facturation/ContrePasserPaiementActionTest.php::test_la_contre_passation_annule_le_paiement_errone_et_rouvre_la_facture',
                'tests/Feature/Facturation/ContrePasserPaiementActionTest.php::test_un_paiement_ne_se_contre_passe_qu_une_fois',
                'tests/Feature/Facturation/ContrePasserPaiementActionTest.php::test_la_contre_passation_est_signee_dans_la_chaine_des_encaissements',
                'tests/Feature/Facturation/ContrePasserPaiementActionTest.php::test_le_paiement_contre_passe_reste_inalterable_en_base',
                'tests/Feature/Facturation/ReimputationALaContrePassationTest.php::test_le_credit_d_avoir_disponible_s_impute_sur_la_facture_rouverte_par_la_contre_passation',
                'tests/Feature/Facturation/ReimputationALaContrePassationTest.php::test_la_reimputation_est_signee_avec_la_contre_passation_et_le_verificateur_la_retrouve',
            ],
        ],
        'paiements.rien-n-est-rembourse' => [
            'puce' => 'Paiements et avoirs',
            'regle' => 'Rien n\'est jamais remboursé : un retour donne un crédit, imputé d\'abord sur ce qui reste dû des factures qu\'il corrige, puis sur les autres factures impayées du client, de la plus ancienne à la plus récente (pour le client comptoir, seulement sur les tickets qu\'il corrige).',
            'tests' => [
                'tests/Feature/Facturation/ImputerAvoirSurSesFacturesActionTest.php::test_un_avoir_reduit_le_reste_a_payer_de_sa_facture_impayee',
                'tests/Feature/Facturation/ImputerAvoirSurSesFacturesActionTest.php::test_l_avoir_d_une_facture_payee_regle_la_plus_ancienne_facture_impayee_du_client',
                'tests/Feature/Facturation/ImputerAvoirSurSesFacturesActionTest.php::test_l_avoir_solde_sa_facture_puis_les_suivantes_et_garde_le_reste_en_credit',
                'tests/Feature/Facturation/ImputerAvoirSurSesFacturesActionTest.php::test_l_avoir_d_un_ticket_du_client_comptoir_ne_regle_aucun_autre_ticket_comptoir',
                'tests/Feature/Facturation/ImputerAvoirSurSesFacturesActionTest.php::test_le_credit_ne_regle_jamais_une_facture_d_un_autre_magasin_meme_avec_un_client_id_force',
                'tests/Feature/Facturation/AppliquerAvoirsDisponiblesActionTest.php::test_plusieurs_avoirs_se_consomment_du_plus_ancien_au_plus_recent',
                'tests/Feature/Facturation/ImputerAvoirSurSesFacturesActionConcurrenceTest.php::test_deux_avoirs_simultanes_ne_reglent_jamais_deux_fois_le_meme_reste_du',
            ],
        ],
        'paiements.bon-d-avoir' => [
            'puce' => 'Paiements et avoirs',
            'regle' => 'Un avoir fait au client comptoir sert de bon d\'avoir : son numéro impute son crédit sur une prochaine vente à la caisse, quel qu\'en soit le client, ou sur un ticket du client comptoir resté dû, avec au moins une part payée, jamais sur une autre facture ; plusieurs bons peuvent régler une même vente.',
            'tests' => [
                'tests/Feature/Facturation/ReglementEnPlusieursModesTest.php::test_deux_bons_d_avoir_reglent_une_meme_vente',
                'tests/Feature/Facturation/ReglementEnPlusieursModesTest.php::test_un_ticket_du_client_comptoir_reste_du_se_regle_avec_un_bon_d_avoir_et_une_part',
                'tests/Feature/Facturation/ReglementEnPlusieursModesTest.php::test_un_bon_d_avoir_ne_regle_hors_de_la_caisse_qu_un_ticket_du_client_comptoir_avec_une_part_payee',
                'tests/Feature/Facturation/ReglementEnPlusieursModesTest.php::test_un_bon_qui_couvre_tout_ce_que_doit_un_ticket_deja_emis_est_refuse_sans_rien_enregistrer',
                'tests/Feature/Facturation/ReglementEnPlusieursModesTest.php::test_contre_passer_la_part_qui_signe_le_bon_le_rend_et_contre_passer_une_autre_part_le_laisse_impute',
                'tests/Feature/Facturation/EnregistrerVenteCaisseActionTest.php::test_une_vente_reglee_par_un_bon_d_avoir_est_taxee_en_entier',
            ],
        ],
        'paiements.facture-en-retard' => [
            'puce' => 'Paiements et avoirs',
            'regle' => 'Une facture en retard le reste tant qu\'un montant reste dû après l\'échéance.',
            'tests' => [
                'tests/Feature/Facturation/MarquerFacturesEnRetardTest.php::test_une_facture_emise_dont_lecheance_est_depassee_passe_en_retard',
                'tests/Feature/Facturation/ImputerAvoirSurSesFacturesActionTest.php::test_une_facture_en_retard_encore_due_apres_l_imputation_reste_en_retard',
                'tests/Feature/Facturation/ContrePasserPaiementActionTest.php::test_une_facture_echue_rouverte_par_la_contre_passation_est_en_retard',
                'tests/Feature/Filament/FactureEnRetardTest.php::test_une_facture_payee_en_partie_apres_son_echeance_reste_en_retard',
            ],
        ],
        'ecrans.classes-de-style-connues' => [
            'puce' => 'Écrans',
            'regle' => 'Aucun écran n\'utilise une classe de style absente de la feuille de Filament ou de nos feuilles de public/css/app (15/11/2026) : la page des charges suit le modèle C1, ses cases étant des carrés colorés de leur état, et chaque grille a les colonnes de son dessin.',
            'tests' => [
                'tests/Feature/Ecrans/ClassesDeStyleConnuesTest.php::test_aucun_ecran_n_utilise_une_classe_absente_des_feuilles',
                'tests/Feature/Filament/RessourcesServiesParPiliqiTest.php::test_chaque_panneau_sert_la_feuille_des_charges_publiee_telle_quelle',
                'tests/Browser/Parcours/StylesDesEcransTest.php › chaque case du tableau des charges est un carré coloré de son état, en clair comme en sombre',
                'tests/Browser/Parcours/StylesDesEcransTest.php › les grilles à deux colonnes de « Télécharger les documents » et de la fiche d’un client du cabinet en ont deux sur un écran de 1 024 px',
                'tests/Browser/Parcours/StylesDesEcransTest.php › la grille à deux colonnes de « La société » de l’expert-comptable déclaré en a deux sur un écran de 1 024 px',
            ],
        ],
        'ecrans.contraste-des-deux-modes' => [
            'puce' => 'Écrans',
            'regle' => 'Chaque écran, chaque fenêtre, chaque menu déroulant ouvert, chaque carte et chaque pastille se lit aussi bien en clair qu\'en sombre, au contraste AA (15/11/2026), contrôlé sur chaque page de chaque panneau dans les deux modes ; les couleurs des panneaux sont des palettes lisibles.',
            'tests' => [
                'tests/Unit/CouleursLisiblesTest.php::test_chaque_couleur_d_un_panneau_se_lit_dans_les_deux_modes',
                'tests/Browser/Balayage/ContrasteDesDeuxModesTest.php › chaque page de l’espace de la société se lit en clair et en sombre, pour son propriétaire',
                'tests/Browser/Balayage/ContrasteDesDeuxModesTest.php › chaque page de l’espace du cabinet se lit en clair et en sombre, pour son propriétaire',
                'tests/Browser/Balayage/ContrasteDesDeuxModesTest.php › chaque page de l’expert-comptable déclaré se lit en clair et en sombre',
                'tests/Browser/Balayage/ContrasteDesDeuxModesTest.php › le contrôle relève le menu déroulant nu d’avant, illisible en sombre, et un texte gris trop pâle, et rien sur la page corrigée',
            ],
        ],
        'ecrans.geste-d-affichage-sans-serveur' => [
            'puce' => 'Écrans',
            'regle' => 'Un geste d\'écran qui ne change que l\'affichage de données déjà présentes dans la page (choisir un mois de la carte « Écart des prix d\'achat », déplier, replier, ouvrir « Voir les chiffres ») n\'appelle jamais le serveur ni la base : la page contient déjà ce qu\'il montre (décision de l\'éditeur du 23/11/2026).',
            'tests' => [
                'tests/Browser/Parcours/EcartDesPrixDAchatTest.php › cliquer sur chacun des douze mois, puis Entrée et Espace, change le mois affiché sans aucune requête : ni la page, ni le serveur, ni la base ne sont appelés, le mois garde le focus et reste annoncé, et la période ou le magasin le remettent au départ',
                'tests/Browser/Parcours/EcartDesPrixDAchatTest.php › le propriétaire ajoute la carte dans l’espace de la société, la lit comme la maquette, choisit un mois au clic, à Entrée et à Espace, ouvre les liens « Voir… », et retrouve l’affichage, pas le mois, après le rechargement',
                'tests/Feature/TableauDeBord/EcartDesPrixDAchatGrilleTest.php::test_la_page_ecrit_les_deux_affichages_et_les_douze_mois_une_seule_fois_ce_qui_ne_change_pas_et_aucun_appel_du_serveur_pour_un_mois',
                'tests/Feature/TableauDeBord/SvgDeLEcartDesPrixDAchatTest.php::test_chaque_colonne_porte_le_clic_entree_et_espace_qui_placent_son_rang_sans_appeler_le_serveur',
                'tests/Feature/TableauDeBord/SvgDeLEcartDesPrixDAchatTest.php::test_chaque_attribut_que_le_choix_du_mois_change_est_lie_au_rang_de_sa_colonne',
                'tests/Browser/Balayage/ContrasteDeLaCarteEcartDesPrixDAchatTest.php › la carte « Écart des prix d’achat » se lit en clair et en sombre dans ses deux affichages, ses tableaux ouverts',
            ],
        ],
        'ecrans.geste-de-preference-sans-attente' => [
            'puce' => 'Écrans',
            'regle' => 'Un geste qui change une préférence retenue en base sans changer ce que la page contient (le type d\'un graphique, « Monter », « Descendre », la croix, « Classer par », le menu « Afficher : » de la carte « Écart des prix d\'achat ») change l\'écran aussitôt, sans attendre le serveur, qui le retient ensuite en arrière-plan sans redessiner ni recalculer la grille, dans l\'ordre où les gestes sont faits ; un redessin demandé par un autre geste ne défait pas le dernier ; si l\'enregistrement échoue, l\'écran revient à ce qui était enregistré avec une alerte claire en français ; seuls les gestes qui changent ce que la page contient (période, magasin, comparaison, graphique ajouté) attendent le serveur (décision de l\'éditeur du 23/11/2026).',
            'tests' => [
                'tests/Browser/Parcours/GestesSansAttenteTest.php › le type, « Monter », « Descendre », la croix, « Classer par » et « Afficher : » changent l’écran avant la réponse du serveur, retenue trois secondes ; le serveur les retient ensuite sans redessiner la grille, et un rechargement les redonne',
                'tests/Browser/Parcours/GestesSansAttenteTest.php › plusieurs gestes rapides s’enregistrent dans l’ordre, et le redessin d’un autre geste (la période) ne défait pas le dernier',
                'tests/Browser/Parcours/GestesSansAttenteTest.php › si l’enregistrement échoue (réseau coupé, erreur du serveur, refus), l’écran revient à ce qui est enregistré et une alerte en français le dit',
                'tests/Feature/TableauDeBord/GestesDePreferenceDeLaGrilleTest.php::test_chaque_geste_de_preference_retient_son_choix_sans_redessiner_la_grille_et_rend_ce_que_le_serveur_a_retenu',
                'tests/Feature/TableauDeBord/GestesDePreferenceDeLaGrilleTest.php::test_un_geste_de_preference_refuse_rend_null_dit_pourquoi_et_n_ecrit_rien',
                'tests/Feature/TableauDeBord/GestesDePreferenceDeLaGrilleTest.php::test_un_geste_de_preference_et_un_geste_qui_redessine_dans_la_meme_requete_redessinent_la_grille_dans_les_deux_ordres',
                'tests/Feature/TableauDeBord/GestesDePreferenceDeLaGrilleTest.php::test_la_page_ecrit_les_deux_classements_des_meilleurs_produits_et_cache_celui_qui_n_est_pas_retenu',
                'tests/Feature/TableauDeBord/GestesDePreferenceDeLaGrilleTest.php::test_la_page_ecrit_ce_que_le_serveur_a_retenu_pour_que_la_page_le_relise_apres_un_redessin',
                'tests/Feature/TableauDeBord/SeriesDesGraphiquesTest.php::test_les_meilleurs_produits_portent_leurs_deux_classements_et_aucun_autre_graphique',
            ],
        ],
        'ecrans.tableaux-des-fiches-modele-d' => [
            'puce' => 'Écrans',
            'regle' => 'Une liste d\'une fiche s\'affiche en un seul tableau, au modèle D (13/11/2026) : titres une fois en haut, une ligne par élément dans l\'ordre fixe, « – » en gris pour une valeur nulle et la ligne en gris quand toutes ses valeurs le sont, total en dernière ligne, en gras, informations dessous, en gris ; le tableau défile de côté sur un téléphone.',
            'tests' => [
                'tests/Feature/Filament/TableauxDesFichesTest.php::test_une_valeur_chiffree_nulle_s_ecrit_d_un_tiret_et_un_taux_de_zero_reste',
                'tests/Feature/Filament/TableauxDesFichesTest.php::test_les_encaissements_de_la_cloture_sont_un_seul_tableau_au_modele_d',
                'tests/Feature/Filament/TableauxDesFichesTest.php::test_les_ventes_et_avoirs_de_la_cloture_finissent_par_leur_net_puis_les_informations_en_gris',
                'tests/Feature/Filament/TableauxDesFichesTest.php::test_un_taux_de_zero_reste_ecrit_0_pour_cent_sur_la_fiche_d_un_document',
                'tests/Feature/Filament/TableauxDesFichesTest.php::test_un_taux_de_zero_reste_ecrit_0_pour_cent_dans_la_tva_par_taux_de_la_cloture',
                'tests/Feature/Filament/ClotureCaisseResourceTest.php::test_la_fiche_affiche_les_encaissements_par_mode_et_la_somme_des_avoirs',
                'tests/Feature/Filament/InventaireOuvertureResourceTest.php::test_la_fiche_dit_qu_un_produit_qui_ne_suit_pas_son_stock_ne_recoit_que_son_cout',
                'tests/Feature/Filament/RessourcesServiesParPiliqiTest.php::test_chaque_panneau_sert_la_feuille_des_tableaux_publiee_telle_quelle',
                'tests/Browser/Parcours/TableauxDesFichesTest.php › le responsable lit les encaissements de la clôture en un seul tableau au modèle D, qui défile de côté sur un téléphone',
            ],
        ],
        'ecrans.fenetres-de-selection-dans-l-ecran' => [
            'puce' => 'Écrans',
            'regle' => 'Une fenêtre de sélection en plein écran (« Ajouter des produits », « Chercher un client ») tient dans la hauteur de l\'écran : son haut et son bas restent visibles, seul le tableau défile, ses titres collés en haut, « Voir 50 de plus » au bout ; la liste des produits choisis défile à son tour quand ils sont nombreux.',
            'tests' => [
                'tests/Browser/Parcours/FenetresDeSelectionTest.php › avec 80 produits, la fenêtre « Ajouter des produits » de la caisse garde son haut et son bas visibles, et seul le tableau défile',
                'tests/Browser/Parcours/FenetresDeSelectionTest.php › avec 30 produits choisis, la liste des choisis défile et le bouton « Ajouter les 30 produits » reste visible',
                'tests/Browser/Parcours/FenetresDeSelectionTest.php › avec 80 clients, la fenêtre « Chercher un client » de la caisse garde sa recherche et sa pagination visibles, et seul le tableau défile',
                'tests/Feature/Filament/RessourcesServiesParPiliqiTest.php::test_chaque_panneau_sert_la_feuille_des_fenetres_de_selection_publiee_telle_quelle',
            ],
        ],
        'ecrans.cartes-des-notifications' => [
            'puce' => 'Écrans',
            'regle' => 'Une notification de la cloche arrivée pendant qu\'une page est ouverte se montre toute seule en carte (modèle A, 14/11/2026), dans les trois espaces, pour tout compte qui a la cloche et seulement ce que sa cloche lui montre : en haut à droite, sous la barre du haut, 8 secondes ou tant que la souris est dessus, trois au plus, une seule à l\'ouverture d\'une session, jamais deux fois ni lue ; la carte n\'écrit rien sur la notification, et seul son bouton la marque comme lue.',
            'tests' => [
                'tests/Feature/Filament/CartesDesNotificationsTest.php::test_une_notification_non_lue_arrivee_pendant_que_la_page_est_ouverte_se_montre_une_seule_fois',
                'tests/Feature/Filament/CartesDesNotificationsTest.php::test_une_notification_arrivee_dans_la_seconde_du_passage_se_montre_au_passage_suivant',
                'tests/Feature/Filament/CartesDesNotificationsTest.php::test_une_notification_deja_lue_ne_se_montre_pas',
                'tests/Feature/Filament/CartesDesNotificationsTest.php::test_une_notification_d_un_autre_compte_ne_se_montre_pas',
                'tests/Feature/Filament/CartesDesNotificationsTest.php::test_a_l_ouverture_d_une_session_une_seule_carte_se_montre_la_plus_recente',
                'tests/Feature/Filament/CartesDesNotificationsTest.php::test_au_chargement_d_une_page_les_cartes_s_empilent_la_plus_recente_en_haut',
                'tests/Feature/Filament/CartesDesNotificationsTest.php::test_une_carte_montree_ne_revient_pas_apres_une_nouvelle_session',
                'tests/Feature/Filament/CartesDesNotificationsTest.php::test_au_plus_trois_cartes_se_montrent_a_la_fois_les_plus_recentes',
                'tests/Feature/Filament/CartesDesNotificationsTest.php::test_la_carte_montree_ne_change_rien_aux_notifications_de_la_cloche',
                'tests/Feature/Filament/CartesDesNotificationsTest.php::test_le_bouton_de_la_carte_marque_sa_notification_comme_lue_par_la_cloche_et_rien_d_autre',
                'tests/Feature/Filament/CartesDesNotificationsTest.php::test_les_cartes_se_montrent_dans_l_espace_de_la_societe_et_dans_celui_du_cabinet',
                'tests/Feature/Filament/CartesDesNotificationsTest.php::test_de_deux_onglets_qui_regardent_en_meme_temps_un_seul_montre_la_carte',
                'tests/Browser/Parcours/CartesDesNotificationsTest.php › le vendeur voit glisser la carte de chaque notification arrivée, la ferme, et ouvre la fiche par son bouton',
                'tests/Browser/Parcours/CartesDesNotificationsTest.php › la responsable voit glisser la carte de chaque notification arrivée, la ferme, et ouvre la fiche par son bouton',
                'tests/Browser/Parcours/CartesDesNotificationsTest.php › la propriétaire voit glisser dans l’espace de la société la carte de chaque notification arrivée, la ferme, et ouvre la fiche par son bouton',
                'tests/Browser/Parcours/CartesDesNotificationsTest.php › le collaborateur voit glisser dans l’espace du cabinet la carte de chaque notification arrivée, la ferme, et ouvre la fiche par son bouton',
            ],
        ],
        'paiements.plus-en-retard-une-fois-reglee' => [
            'puce' => 'Paiements et avoirs',
            'regle' => 'Réglée ou soldée par un avoir, même après son échéance, une facture n\'est plus dite en retard nulle part (colonne « À faire » de la liste, filtre du statut, « À faire » du tableau de bord, totaux).',
            'tests' => [
                'tests/Feature/Filament/FactureEnRetardTest.php::test_une_facture_payee_en_entier_apres_son_echeance_n_est_plus_en_retard',
                'tests/Feature/Filament/FactureEnRetardTest.php::test_une_facture_soldee_par_un_avoir_apres_son_echeance_n_est_plus_en_retard',
                'tests/Feature/Filament/FactureEnRetardTest.php::test_un_ticket_paye_a_la_caisse_n_est_pas_en_retard_apres_son_echeance',
                'tests/Browser/Parcours/RetardEtRelanceDesTicketsTest.php › le responsable lit « En retard » sur la facture échue tant qu’il en reste un montant dû, puis plus une fois réglée, ni sur le ticket payé à la caisse',
            ],
        ],
        'paiements.avoirs-partiels-et-multiples' => [
            'puce' => 'Paiements et avoirs',
            'regle' => 'Un avoir crédite les seuls articles choisis, dans la limite de ce qui a été facturé, et plusieurs avoirs successifs peuvent reprendre le reliquat d\'une ligne.',
            'tests' => [
                'tests/Feature/Facturation/AvoirActionsTest.php::test_creer_un_avoir_partiel_ne_credite_que_la_quantite_demandee',
                'tests/Feature/Facturation/AvoirActionsTest.php::test_impossible_de_crediter_plus_que_la_quantite_facturee',
                'tests/Feature/Facturation/AvoirActionsTest.php::test_un_second_avoir_peut_crediter_le_reliquat_dune_ligne_deja_partiellement_creditee',
            ],
        ],

        // Demandes répétées.
        'demandes-repetees.jeton-unique' => [
            'puce' => 'Demandes répétées',
            'regle' => 'Chaque émission, vente à la caisse, paiement, contre-passation, avoir, envoi, fermeture de caisse, clôture du jour et validation d\'achat porte un jeton unique, lié au contenu de la demande ; une demande répétée renvoie le résultat déjà enregistré, sans doublon ; le même jeton avec une demande différente est refusé.',
            'tests' => [
                'tests/Feature/Facturation/ActionsUniquesTest.php::test_une_emission_repetee_avec_le_meme_jeton_renvoie_la_meme_facture_sans_second_numero',
                'tests/Feature/Facturation/ActionsUniquesTest.php::test_un_paiement_repete_n_est_enregistre_qu_une_fois',
                'tests/Feature/Facturation/ActionsUniquesTest.php::test_un_avoir_repete_n_est_emis_qu_une_fois',
                'tests/Feature/Facturation/ActionsUniquesTest.php::test_un_envoi_repete_ne_part_qu_une_fois',
                'tests/Feature/Facturation/ActionsUniquesTest.php::test_une_vente_a_la_caisse_repetee_ne_cree_qu_un_ticket_et_un_paiement',
                'tests/Feature/Facturation/ActionsUniquesTest.php::test_recharger_la_caisse_apres_une_reponse_perdue_ne_cree_pas_un_second_ticket',
                'tests/Feature/Facturation/ActionsUniquesTest.php::test_le_meme_jeton_avec_un_autre_montant_est_refuse',
                'tests/Feature/Facturation/ActionsUniquesTest.php::test_un_jeton_reutilise_pour_une_autre_action_ou_par_un_autre_compte_est_refuse',
                'tests/Feature/Facturation/ActionsUniquesTest.php::test_une_cloture_manuelle_repetee_ne_cree_qu_une_cloture',
                'tests/Feature/Facturation/ActionsUniquesTest.php::test_valider_deux_fois_une_facture_d_achat_n_entre_le_stock_qu_une_fois',
                'tests/Feature/Facturation/ReglementEnPlusieursModesTest.php::test_le_meme_jeton_avec_d_autres_parts_est_refuse',
                'tests/Feature/Facturation/ActionsUniquesCourseConcurrenceTest.php::test_la_demande_qui_perd_la_course_est_annulee_et_rend_le_resultat_de_l_autre',
            ],
        ],
        'demandes-repetees.autres-gestes' => [
            'puce' => 'Demandes répétées',
            'regle' => 'Les autres gestes sont protégés par leur état ou une contrainte d\'unicité ; une action échouée n\'inscrit pas son jeton, et les jetons s\'effacent après 30 jours.',
            'tests' => [
                'tests/Feature/Facturation/ActionsUniquesTest.php::test_fermer_deux_fois_un_magasin_dit_deja_fait_sans_rien_refaire',
                'tests/Feature/Facturation/ActionsUniquesTest.php::test_une_action_echouee_n_inscrit_pas_son_jeton',
                'tests/Feature/Facturation/ActionsUniquesTest.php::test_les_jetons_de_plus_de_30_jours_sont_effaces',
                'tests/Feature/Facturation/DevisConversionTest.php::test_impossible_de_convertir_deux_fois_le_meme_devis',
            ],
        ],

        // Vendeurs.
        'vendeurs.qui-vend' => [
            'puce' => 'Vendeurs',
            'regle' => 'Les ventes sont faites par les responsables et les vendeurs, et par un administrateur ou un observateur seulement si on lui a coché les autorisations de vente, jamais par le propriétaire.',
            'tests' => [
                'tests/Feature/Authorization/ProprietaireSansVenteTest.php::test_le_proprietaire_coche_les_autorisations_de_vente_d_un_vendeur_et_d_un_administrateur',
                'tests/Feature/Societe/AdministrateursTest.php::test_un_administrateur_a_qui_le_proprietaire_coche_la_vente_vend_avec_une_caisse_a_la_fois',
                'tests/Feature/Authorization/ProprietaireSansVenteTest.php::test_le_proprietaire_ne_voit_aucun_bouton_de_vente_a_l_ecran',
            ],
        ],
        'vendeurs.ses-factures' => [
            'puce' => 'Vendeurs',
            'regle' => 'Un vendeur ne voit et n\'encaisse que ses factures, sauf autorisation « voir celles de toute l\'équipe » ; son tableau de bord montre « Mes ventes » ; le chiffre d\'affaires est net des avoirs, en HT avec le TTC à côté.',
            'tests' => [
                'tests/Feature/Facturation/FacturePolicyTest.php::test_un_vendeur_sans_vue_totale_ne_voit_que_ses_propres_factures',
                'tests/Feature/Facturation/ReglementEnPlusieursModesTest.php::test_un_vendeur_n_encaisse_en_plusieurs_modes_que_ses_factures',
                'tests/Feature/Filament/FacturesApercuWidgetTest.php::test_un_vendeur_ne_lit_que_ses_ventes',
                'tests/Feature/Filament/FacturesApercuWidgetTest.php::test_le_chiffre_d_affaires_du_magasin_est_net_des_avoirs',
                'tests/Feature/Filament/FacturesApercuWidgetTest.php::test_le_widget_additionne_le_chiffre_daffaires_de_la_periode_en_ht',
            ],
        ],
        'vendeurs.releve-de-caisse' => [
            'puce' => 'Vendeurs',
            'regle' => 'Le relevé de caisse de chaque compte qui vend (« Fermer ma caisse ») sépare le TTC vendu, les encaissements par mode, le crédit d\'avoir utilisé et le reste dû.',
            'tests' => [
                'tests/Feature/Filament/ClotureCaissePersonnelleResourceTest.php::test_le_releve_montre_le_vendu_l_encaisse_par_mode_le_credit_d_avoir_et_le_reste_du',
                'tests/Feature/Filament/ClotureCaissePersonnelleResourceTest.php::test_un_vendeur_ne_voit_que_ses_propres_releves',
                'tests/Feature/Facturation/FermerSaCaisseActionTest.php::test_le_releve_part_de_la_plus_ancienne_vente_qu_il_compte',
            ],
        ],
        'vendeurs.tableau-de-bord' => [
            'puce' => 'Vendeurs',
            'regle' => 'Le tableau de bord dit le rôle de la personne après « Bonjour », puis réunit « À faire » et « À surveiller », chaque ligne avec un nombre, une phrase et le bouton qui mène à la fiche d\'un document seul ou à la liste filtrée ; ce qui se fera tout seul est en gris ; aucun menu n\'affiche de nombre ; un compte d\'un cabinet ou un expert-comptable de la société n\'en voit rien.',
            'tests' => [
                'tests/Feature/Filament/BienvenueApercuTest.php::test_le_proprietaire_lit_proprietaire',
                'tests/Feature/Filament/BienvenueApercuTest.php::test_un_vendeur_lit_vendeur',
                'tests/Feature/Filament/BienvenueApercuTest.php::test_un_responsable_lit_responsable_et_son_magasin',
                'tests/Feature/Filament/AFaireDuMagasinTest.php::test_un_brouillon_de_facture_entre_dans_l_a_faire_des_sa_creation',
                'tests/Feature/Filament/AFaireDuMagasinTest.php::test_un_devis_envoye_entre_sept_jours_avant_la_fin_de_sa_validite',
                'tests/Feature/Filament/AFaireDuMagasinTest.php::test_un_devis_accepte_entre_tout_de_suite_et_se_transforme_par_qui_cree_les_factures',
                'tests/Feature/Filament/AFaireDuMagasinTest.php::test_un_seul_produit_en_stock_negatif_ou_bas_mene_a_sa_fiche',
                'tests/Feature/Filament/AFaireDuMagasinTest.php::test_ce_qui_se_fera_tout_seul_est_en_gris_apres_le_reste',
                'tests/Feature/Filament/AFaireDuMagasinTest.php::test_aucun_menu_n_affiche_de_nombre',
                'tests/Feature/Filament/AFaireDuMagasinTest.php::test_l_a_faire_ne_lit_que_le_magasin_actif',
                'tests/Feature/Filament/FacturesAEncaisserTest.php::test_un_compte_de_cabinet_ne_voit_rien_de_l_a_faire',
                'tests/Feature/Cabinets/AccesDeLExpertComptableTest.php::test_l_expert_comptable_ne_voit_rien_de_l_a_faire_meme_avec_les_factures_de_toute_l_equipe',
                'tests/Browser/Parcours/AFaireTest.php › le vendeur encaisse sa facture depuis « À faire » et ouvre la liste filtrée ; le propriétaire la surveille avec « Voir »',
            ],
        ],
        'vendeurs.factures-a-encaisser' => [
            'puce' => 'Vendeurs',
            'regle' => 'Les factures à encaisser figurent avec leur nombre, leur restant dû, celles en retard et celles dont un paiement a été contre-passé : toutes celles du magasin pour le propriétaire, un responsable et un administrateur qui voit celles de toute l\'équipe, les siennes pour tout compte qui encaisse ; dans l\'espace de la société, magasin par magasin, sans nom de client.',
            'tests' => [
                'tests/Feature/Filament/FacturesAEncaisserTest.php::test_le_proprietaire_et_le_responsable_voient_toutes_les_factures_du_magasin',
                'tests/Feature/Filament/FacturesAEncaisserTest.php::test_un_administrateur_ne_voit_l_alerte_que_s_il_voit_toutes_les_factures',
                'tests/Feature/Filament/FacturesAEncaisserTest.php::test_une_facture_rouverte_par_une_contre_passation_apparait_avec_son_badge',
                'tests/Feature/Societe/FacturesAEncaisserDeLaSocieteTest.php::test_le_proprietaire_voit_une_ligne_par_magasin',
                'tests/Feature/Societe/FacturesAEncaisserDeLaSocieteTest.php::test_un_administrateur_d_une_selection_ne_voit_que_ses_magasins',
                'tests/Feature/Societe/FacturesAEncaisserDeLaSocieteTest.php::test_la_lecture_ne_rend_aucun_nom_de_client',
            ],
        ],
        'vendeurs.a-faire-de-la-societe' => [
            'puce' => 'Vendeurs',
            'regle' => 'Dans l\'espace d\'administration, le propriétaire et chaque administrateur voient ce qui reste à faire dans chaque magasin, en nombres par groupe, sans nom de client ni numéro de document, seulement là où ils voient les documents comptés.',
            'tests' => [
                'tests/Feature/Societe/AFaireDeLaSocieteTest.php::test_le_proprietaire_lit_les_nombres_de_chaque_magasin_sans_nom_ni_numero',
                'tests/Feature/Societe/AFaireDeLaSocieteTest.php::test_un_administrateur_ne_lit_que_sa_portee_et_les_groupes_qu_il_voit',
                'tests/Feature/Societe/AFaireDeLaSocieteTest.php::test_les_nombres_sont_isoles_entre_societes_et_sans_le_cabinet',
            ],
        ],
        'vendeurs.avoirs-non-utilises' => [
            'puce' => 'Vendeurs',
            'regle' => 'Le tableau de bord montre, à qui voit les avoirs du magasin, les avoirs non utilisés (bons d\'avoir du client comptoir et crédits des clients), et, dans l\'espace d\'administration, leur nombre et leur montant magasin par magasin, sans nom de client ni numéro.',
            'tests' => [
                'tests/Feature/Filament/AvoirsNonUtilisesTest.php::test_un_bon_d_avoir_en_partie_utilise_montre_ce_qui_reste',
                'tests/Feature/Filament/AvoirsNonUtilisesTest.php::test_le_credit_d_un_client_professionnel_se_montre_et_un_credit_entierement_impute_jamais',
                'tests/Feature/Filament/AvoirsNonUtilisesTest.php::test_les_avoirs_non_utilises_se_montrent_a_qui_voit_les_avoirs_et_jamais_au_cabinet',
                'tests/Feature/Filament/AvoirsNonUtilisesTest.php::test_l_espace_de_la_societe_montre_leur_nombre_et_leur_montant_par_magasin_isoles',
            ],
        ],

        // Achats et stock.
        'achats.produit-ne-d-un-achat-ou-d-un-inventaire' => [
            'puce' => 'Achats et stock',
            'regle' => 'Seule une société « Commerce ou atelier » a des produits ; un produit naît seulement de la validation d\'une facture d\'achat ou d\'un inventaire d\'ouverture, qui exige aussi le droit de créer des produits ; aucun écran ni aucun autre code ne crée un produit autrement.',
            'tests' => [
                'tests/Feature/Catalogue/OrigineDesProduitsTest.php::test_un_produit_cree_hors_d_un_achat_ou_d_un_inventaire_est_refuse',
                'tests/Feature/Catalogue/OrigineDesProduitsTest.php::test_valider_un_achat_cree_ses_produits',
                'tests/Feature/Catalogue/OrigineDesProduitsTest.php::test_valider_un_inventaire_d_ouverture_cree_ses_produits',
                'tests/Feature/Catalogue/OrigineDesProduitsTest.php::test_une_requete_livewire_forgee_vers_la_creation_d_un_produit_ne_cree_rien',
                'tests/Feature/Achats/FactureAchatActionsTest.php::test_valider_une_facture_qui_cree_des_produits_exige_le_droit_de_creer_des_produits',
                'tests/Feature/Achats/FactureAchatActionsTest.php::test_valider_une_facture_sans_nouveau_produit_n_exige_pas_le_droit_de_creer_des_produits',
                'tests/Feature/Authorization/GardesDesTypesDActiviteTest.php::test_la_base_refuse_produit_facture_d_achat_avoir_fournisseur_et_inventaire_sans_articles',
            ],
        ],
        'achats.piece-du-fournisseur' => [
            'puce' => 'Achats et stock',
            'regle' => 'Une facture d\'achat ou un avoir fournisseur saisi à la main porte la pièce du fournisseur, jointe à la saisie, jamais retirée après la validation, et la date de la facture du fournisseur ; sans elle, il se valide mais reste marqué « pièce du fournisseur manquante » jusqu\'à ce qu\'elle soit jointe ; un achat reçu par l\'API n\'en exige pas.',
            'tests' => [
                'tests/Feature/Achats/PiecesDuFournisseurTest.php::test_une_facture_saisie_a_la_main_exige_la_date_de_la_facture_du_fournisseur',
                'tests/Feature/Achats/PiecesDuFournisseurTest.php::test_une_piece_pdf_se_joint_a_la_saisie_rangee_par_magasin_avec_son_nom_reecrit_et_son_empreinte',
                'tests/Feature/Achats/PiecesDuFournisseurTest.php::test_sans_piece_la_facture_s_enregistre_et_se_valide_marquee_jusqu_a_l_ajout_de_la_premiere',
                'tests/Feature/Achats/PiecesDuFournisseurTest.php::test_une_piece_d_une_facture_validee_ou_d_un_avoir_emis_ne_se_retire_jamais',
                'tests/Feature/Achats/PiecesDuFournisseurTest.php::test_un_achat_recu_par_l_api_n_est_jamais_marque_et_peut_recevoir_une_piece',
                'tests/Feature/Achats/PiecesDuFournisseurTest.php::test_un_avoir_fournisseur_porte_sa_note_d_avoir_ou_en_est_marque_a_son_emission',
                'tests/Feature/Achats/PiecesDuFournisseurTest.php::test_une_piece_d_un_magasin_est_introuvable_dans_un_autre',
                'tests/Feature/Achats/PiecesDuFournisseurConcurrenceTest.php::test_un_effacement_de_piece_pendant_la_validation_de_sa_facture_l_attend_puis_est_refuse',
            ],
        ],
        'achats.inventaire-d-ouverture' => [
            'puce' => 'Achats et stock',
            'regle' => 'Un inventaire d\'ouverture se saisit et se valide jusqu\'à la première vente du magasin, par une personne autorisée à valider les achats et à créer des produits ; sa validation crée ses produits, entre leur stock au coût saisi, sans TVA ni fournisseur, et s\'inscrit au journal d\'audit.',
            'tests' => [
                'tests/Feature/Stock/InventaireOuvertureTest.php::test_un_produit_nait_de_la_validation_d_un_inventaire_d_ouverture_avec_son_cout',
                'tests/Feature/Stock/InventaireOuvertureTest.php::test_l_inventaire_d_ouverture_entre_le_stock_au_cout_saisi_et_s_inscrit_au_journal_d_audit',
                'tests/Feature/Stock/InventaireOuvertureTest.php::test_un_inventaire_d_ouverture_n_est_plus_possible_apres_la_premiere_vente',
                'tests/Feature/Stock/InventaireOuvertureTest.php::test_valider_un_inventaire_exige_les_droits_choisis',
                'tests/Feature/Stock/InventaireOuvertureTest.php::test_un_compte_de_cabinet_consulte_un_inventaire_et_ne_le_saisit_que_si_le_client_lui_accorde_achats_et_produits',
                'tests/Feature/Stock/InventaireOuvertureConcurrenceTest.php::test_une_premiere_vente_simultanee_passe_avant_ou_apres_la_validation_d_un_inventaire',
                'tests/Feature/Achats/TvaDuFournisseurTest.php::test_le_cout_d_un_inventaire_d_ouverture_se_garde_a_six_decimales',
            ],
        ],
        'achats.fiche-produit-et-fournisseur-du-dernier-achat' => [
            'puce' => 'Achats et stock',
            'regle' => 'Un produit se modifie dans « Produits », sauf son fournisseur et ses données d\'achat, que seuls les achats, les retours et les inventaires font évoluer ; le fournisseur d\'un produit est celui de son dernier achat validé, même saisi à la main ; modifier une facture d\'achat validée exige l\'autorisation de valider.',
            'tests' => [
                'tests/Feature/Filament/ProduitResourceTest.php::test_le_fournisseur_et_le_cout_ne_se_modifient_pas_dans_produits',
                'tests/Feature/Filament/ProduitResourceTest.php::test_un_fournisseur_force_sur_la_fiche_est_ignore',
                'tests/Feature/Achats/FactureAchatActionsTest.php::test_valider_une_facture_dachat_rattache_le_produit_a_son_fournisseur',
                'tests/Feature/Achats/FactureAchatActionsTest.php::test_un_achat_saisi_a_la_main_donne_son_fournisseur_a_un_produit_recu_par_api',
                'tests/Feature/Achats/FactureAchatActionsTest.php::test_corriger_une_ancienne_facture_garde_le_fournisseur_du_dernier_achat',
                'tests/Feature/Achats/FactureAchatActionsTest.php::test_un_produit_retire_de_sa_derniere_facture_reprend_le_fournisseur_de_l_achat_d_avant_ou_aucun',
                'tests/Feature/Contacts/FournisseursDeLaSocieteTest.php::test_le_fournisseur_d_un_autre_magasin_de_la_societe_sert_a_un_achat_et_au_produit_de_ce_seul_magasin',
                'tests/Feature/Filament/FactureAchatResourceTest.php::test_sans_droit_de_valider_une_facture_dachat_validee_ne_se_corrige_pas',
                'tests/Feature/Authorization/FactureAchatPolicyTest.php::test_avec_le_droit_de_valider_une_facture_validee_se_corrige',
            ],
        ],
        'achats.fournisseur-de-la-societe' => [
            'puce' => 'Achats et stock',
            'regle' => 'Le fournisseur d\'un achat, saisi à la main ou reçu par l\'API, est un fournisseur de la société, relu dans la société avant toute écriture ; la base refuse le fournisseur d\'une autre société ; un fournisseur nouveau créé à la saisie devient celui de la société ; un achat en brouillon chez un fournisseur archivé ne se valide plus avant sa restauration.',
            'tests' => [
                'tests/Feature/Contacts/FournisseursDeLaSocieteTest.php::test_le_fournisseur_d_une_autre_societe_deja_charge_est_refuse_sans_rien_ecrire',
                'tests/Feature/Contacts/FournisseursDeLaSocieteTest.php::test_la_base_refuse_qu_un_achat_ou_un_produit_vise_le_fournisseur_d_une_autre_societe',
                'tests/Feature/Contacts/FournisseursDeLaSocieteTest.php::test_le_fournisseur_d_un_autre_magasin_de_la_societe_sert_a_un_achat_et_au_produit_de_ce_seul_magasin',
                'tests/Feature/Contacts/FournisseursDeLaSocieteTest.php::test_un_achat_en_brouillon_d_un_autre_magasin_ne_se_valide_plus_apres_l_archivage',
                'tests/Feature/Contacts/FournisseursDeLEspaceDeLaSocieteTest.php::test_un_brouillon_d_achat_ne_se_valide_qu_apres_la_restauration_par_la_societe',
                'tests/Feature/Achats/AchatsRecusParLApiChezLesFournisseursDeLaSocieteTest.php::test_un_achat_recu_par_l_api_chez_un_fournisseur_cree_dans_un_autre_magasin_de_la_societe_se_valide',
                'tests/Feature/Achats/AchatsRecusParLApiChezLesFournisseursDeLaSocieteTest.php::test_un_achat_recu_par_l_api_chez_le_fournisseur_d_une_autre_societe_est_refuse_sans_rien_ecrire',
                'tests/Feature/Filament/FournisseurDUneFactureAchatTest.php::test_le_fournisseur_d_un_autre_magasin_de_la_societe_est_propose_et_accepte_a_la_creation',
                'tests/Feature/Filament/FournisseurDUneFactureAchatTest.php::test_le_fournisseur_d_un_autre_magasin_de_la_societe_est_accepte_a_la_modification',
                'tests/Feature/Filament/FournisseurDUneFactureAchatTest.php::test_le_fournisseur_d_une_autre_societe_forge_est_refuse_a_la_creation_et_a_la_modification',
                'tests/Feature/Filament/FournisseurDUneFactureAchatTest.php::test_un_fournisseur_archive_dans_un_autre_magasin_n_est_plus_propose_mais_reste_celui_de_sa_facture',
                'tests/Feature/Filament/FactureAchatResourceTest.php::test_le_fournisseur_d_une_autre_societe_est_refuse_a_la_modification',
                'tests/Feature/Filament/NouveauFournisseurDepuisUnAchatTest.php::test_qui_peut_creer_un_fournisseur_le_cree_depuis_la_facture_d_achat_et_il_est_choisi',
                'tests/Feature/Achats/FactureAchatArchivageConcurrenceTest.php::test_l_archivage_du_fournisseur_attend_la_fin_du_geste_qui_lui_rattache_ses_produits',
            ],
        ],
        'achats.creer-une-facture-d-achat-exige-de-la-voir' => [
            'puce' => 'Achats et stock',
            'regle' => 'Créer une facture d\'achat exige « Factures d\'achat : créer » et aussi « Factures d\'achat : voir » (décision du 06/12/2026) : la policy (création et suppression en masse des brouillons), la page de création, le bouton « Nouvelle facture d\'achat » et l\'action qui relit l\'auteur sous verrou la suivent, sans rien écrire quand elle refuse, jamais dans un autre magasin ni une autre société ; « Réapprovisionner », dans l\'« À faire » du stock bas, ne se propose qu\'à qui a ces deux cases (ou valide les achats ou ajuste le stock).',
            'tests' => [
                'tests/Feature/Authorization/FactureAchatPolicyTest.php::test_creer_une_facture_d_achat_exige_de_voir_et_de_creer',
                'tests/Feature/Authorization/FactureAchatPolicyTest.php::test_voir_et_creer_dans_un_magasin_ne_creent_rien_ailleurs',
                'tests/Feature/Filament/FactureAchatResourceTest.php::test_creer_une_facture_d_achat_exige_de_voir_et_de_creer',
                'tests/Feature/Filament/AFaireDuMagasinTest.php::test_reapprovisionner_exige_de_creer_et_de_voir_les_factures_d_achat',
                'tests/Feature/Proprietes/DroitsEtIsolationAuHasardTest.php::test_un_compte_tire_au_hasard_ne_sort_jamais_de_son_magasin_ni_de_ses_droits',
            ],
        ],
        'achats.une-ligne-par-produit' => [
            'puce' => 'Achats et stock',
            'regle' => 'Une facture d\'achat et un inventaire d\'ouverture n\'ont qu\'une ligne par produit (décision du 26/10/2026) : choisir de nouveau un produit ajoute sa quantité à sa ligne, au prix moyen, et PILIQI refuse, quel que soit l\'écran ou l\'API, un achat ou un inventaire qui porte deux lignes du même produit.',
            'tests' => [
                'tests/Feature/Facturation/LignesUniquesTest.php::test_une_facture_d_achat_avec_deux_lignes_du_meme_produit_est_refusee',
                'tests/Feature/Facturation/LignesUniquesTest.php::test_un_identifiant_ecrit_autrement_designe_le_meme_produit_d_une_facture_d_achat',
                'tests/Feature/Filament/FactureAchatResourceTest.php::test_un_produit_ajoute_de_nouveau_rejoint_sa_ligne_au_prix_moyen',
                'tests/Feature/Filament/FactureAchatResourceTest.php::test_avec_le_bareme_le_produit_ajoute_de_nouveau_prend_le_prix_de_vente_du_prix_moyen',
                'tests/Browser/Parcours/UnProduitUneLigneTest.php › sur une facture d’achat, le responsable ajoute de nouveau un produit, dont la ligne compte la quantité totale au prix moyen, et « Modifier » une autre ligne ne lui prend pas ce produit',
                'tests/Browser/Parcours/UnProduitUneLigneTest.php › sur un inventaire d’ouverture, le propriétaire choisit sur une seconde ligne un produit déjà inventorié : il rejoint sa ligne, dont la quantité monte',
            ],
        ],
        'achats.avoir-fournisseur' => [
            'puce' => 'Achats et stock',
            'regle' => 'Un avoir fournisseur se crée à la main, depuis le menu « Avoirs fournisseur » ou depuis la fiche d\'une facture d\'achat ; il ne porte que des lignes d\'une facture d\'achat validée du magasin, chacune liée à sa ligne d\'achat, dans la limite de ce qui reste retournable et en stock ; il garde le n° de l\'avoir du fournisseur, ne modifie jamais la facture d\'achat, s\'inscrit au journal d\'audit, et la fiche de la facture d\'achat montre sous chaque ligne, en orange, ce qui en a été retourné et par quel avoir.',
            'tests' => [
                'tests/Feature/Filament/AvoirFournisseurResourceTest.php::test_un_avoir_fournisseur_se_cree_depuis_le_menu_avoirs_fournisseur',
                'tests/Feature/Filament/AvoirFournisseurResourceTest.php::test_un_avoir_fournisseur_se_cree_depuis_la_fiche_de_la_facture_d_achat',
                'tests/Feature/Filament/AvoirFournisseurResourceTest.php::test_le_choix_d_une_facture_d_achat_se_limite_au_magasin_et_aux_factures_validees_retournables',
                'tests/Feature/Filament/AvoirFournisseurResourceTest.php::test_chaque_retour_s_affiche_en_orange_sous_sa_ligne_avec_le_numero_de_l_avoir',
                'tests/Feature/Achats/AvoirFournisseurActionsTest.php::test_impossible_de_creer_un_avoir_fournisseur_sur_une_facture_dachat_en_brouillon',
                'tests/Feature/Achats/AvoirFournisseurActionsTest.php::test_une_ligne_ne_retourne_pas_plus_que_le_stock_restant_apres_des_ventes',
                'tests/Feature/Achats/AvoirFournisseurActionsTest.php::test_impossible_de_retourner_plus_que_la_quantite_recue',
                'tests/Feature/Achats/AvoirFournisseurActionsTest.php::test_une_ligne_qui_nappartient_pas_a_la_facture_dachat_est_refusee',
                'tests/Feature/Achats/AvoirFournisseurActionsTest.php::test_le_numero_de_l_avoir_du_fournisseur_s_enregistre',
                'tests/Feature/Achats/AvoirFournisseurActionsTest.php::test_l_emission_d_un_avoir_fournisseur_s_inscrit_au_journal_d_audit',
                'tests/Feature/Stock/RetoursConcurrenceTest.php::test_deux_avoirs_fournisseur_simultanes_ne_retournent_jamais_plus_que_la_ligne_d_achat',
            ],
        ],
        'achats.retour-au-cout-de-la-ligne' => [
            'puce' => 'Achats et stock',
            'regle' => 'Un retour au fournisseur sort au coût de la ligne d\'achat retournée et recalcule le coût moyen ; la valeur d\'un stock ne descend jamais sous 0 €.',
            'tests' => [
                'tests/Feature/Stock/StockLedgerServiceTest.php::test_un_retour_fournisseur_sort_au_cout_de_sa_ligne_d_achat',
                'tests/Feature/Stock/StockLedgerServiceTest.php::test_le_cmup_apres_un_retour_s_arrondit_une_seule_fois',
                'tests/Feature/Stock/StockLedgerServiceTest.php::test_un_retour_qui_rendrait_la_valeur_du_stock_negative_la_ramene_a_zero',
                'tests/Feature/Achats/AvoirFournisseurActionsTest.php::test_un_retour_sort_du_stock_au_cout_de_sa_ligne_et_recalcule_le_cmup',
            ],
        ],
        'achats.grand-livre-du-stock' => [
            'puce' => 'Achats et stock',
            'regle' => 'Le grand livre du stock est en ajout seul et le stock d\'un produit en est la somme, tenue par la base : chaque mouvement désigne le document de son magasin qui le justifie, dans la limite de ses lignes, au nom de qui a fait ce document ; la base refuse tout autre mouvement et toute autre écriture du stock, donc tout ajustement sans document.',
            'tests' => [
                'tests/Feature/Stock/GrandLivreEnBaseTest.php::test_la_base_refuse_de_reecrire_ou_de_supprimer_un_mouvement_du_grand_livre',
                'tests/Feature/Stock/GrandLivreEnBaseTest.php::test_le_stock_d_un_produit_ne_change_que_par_un_mouvement_du_grand_livre',
                'tests/Feature/Stock/ProvenanceDuStockTest.php::test_la_base_refuse_un_mouvement_sans_document',
                'tests/Feature/Stock/ProvenanceDuStockTest.php::test_la_base_refuse_un_mouvement_justifie_par_un_document_qui_ne_le_justifie_pas',
                'tests/Feature/Stock/ProvenanceDuStockTest.php::test_la_base_refuse_un_mouvement_au_dela_de_son_document',
                'tests/Feature/Stock/ProvenanceDuStockTest.php::test_un_mouvement_survient_a_l_instant_de_son_document_au_nom_de_son_auteur',
                'tests/Feature/Stock/ProvenanceDuStockTest.php::test_la_cession_et_son_annulation_ne_sortent_et_ne_rentrent_que_tout_le_stock_une_fois',
                'tests/Feature/Stock/ProvenanceDuStockConcurrenceTest.php::test_un_second_mouvement_au_dela_de_la_ligne_attend_le_premier_puis_est_refuse',
            ],
        ],
        'achats.verification-de-chaque-nuit' => [
            'puce' => 'Achats et stock',
            'regle' => 'La vérification d\'intégrité de chaque nuit rapproche le stock, le coût moyen et le fournisseur de chaque produit de son grand livre et des achats ; un écart, ou un achat validé sans trace au journal d\'audit, prévient l\'éditeur et le propriétaire de la société, sans rien bloquer.',
            'tests' => [
                'tests/Feature/CaisseSecurisee/VerificateurIntegriteTest.php::test_un_stock_qui_ne_correspond_plus_a_son_grand_livre_est_releve',
                'tests/Feature/CaisseSecurisee/VerificateurIntegriteTest.php::test_un_achat_valide_sans_son_entree_au_journal_d_audit_est_releve',
                'tests/Feature/CaisseSecurisee/VerificateurIntegriteTest.php::test_les_parcours_legitimes_du_stock_ne_presentent_aucun_ecart',
                'tests/Feature/CaisseSecurisee/VerifierIntegriteActionTest.php::test_un_ecart_dans_le_stock_previent_le_proprietaire_sans_rien_bloquer',
            ],
        ],
        'achats.vente-sans-stock' => [
            'puce' => 'Achats et stock',
            'regle' => 'Une vente au-delà du stock disponible est refusée, sauf pour une personne autorisée à « vendre sans stock » dans ce magasin (les responsables toujours, jamais le propriétaire, jamais précochée pour les autres, jamais pour un cabinet lié) : elle voit un avertissement qui se renouvelle si le stock a encore baissé, une alerte part, la quantité négative reste visible jusqu\'à sa régularisation, la vente se journalise, et des ventes simultanées laissent le stock cohérent.',
            'tests' => [
                'tests/Feature/Stock/VenteSansStockTest.php::test_sans_l_autorisation_une_vente_au_dela_du_stock_est_refusee_sans_numero_ni_signature',
                'tests/Feature/Stock/VenteSansStockTest.php::test_avec_l_autorisation_la_vente_exige_la_confirmation_de_l_avertissement',
                'tests/Feature/Stock/VenteSansStockTest.php::test_une_confirmation_devenue_insuffisante_redemande_l_avertissement',
                'tests/Feature/Stock/VenteSansStockTest.php::test_la_vente_confirmee_rend_le_stock_negatif_alerte_et_se_journalise',
                'tests/Feature/Stock/VenteSansStockTest.php::test_le_stock_negatif_reste_visible_jusqu_a_un_achat_qui_le_regularise',
                'tests/Feature/Stock/VenteSansStockTest.php::test_un_responsable_vend_sans_stock_apres_l_avertissement',
                'tests/Feature/Stock/VenteSansStockTest.php::test_vendre_sans_stock_n_est_precoche_dans_aucun_modele_et_jamais_accordee_a_un_cabinet_lie',
                'tests/Feature/Stock/VenteSansStockConcurrenceTest.php::test_deux_ventes_simultanees_de_la_derniere_unite_sans_autorisation_n_en_laissent_passer_qu_une',
                'tests/Feature/Stock/VenteSansStockConcurrenceTest.php::test_deux_ventes_simultanees_avec_autorisation_passent_toutes_deux_et_le_stock_reste_coherent',
            ],
        ],
        'achats.tva-des-achats-recopiee' => [
            'puce' => 'Achats et stock',
            'regle' => 'Un achat garde les montants qu\'écrit la facture du fournisseur (rattachée aussi à « Prix et TVA des ventes ») : PU HT à six décimales, HT et TVA proposés puis remplacés, acceptés jusqu\'à 0,02 € par ligne et 1 centime par ligne du taux, au-delà une confirmation inscrite au journal d\'audit marque « TVA à vérifier » ; l\'avoir fournisseur garde de même sa note d\'avoir, sans jamais rendre plus que la TVA restante du taux.',
            'tests' => [
                'tests/Feature/Achats/TvaDuFournisseurTest.php::test_un_pu_ht_a_six_decimales_se_garde_tel_quel_et_fait_le_cout_moyen',
                'tests/Feature/Achats/TvaDuFournisseurTest.php::test_un_ht_de_ligne_s_accepte_jusqu_a_deux_centimes_d_ecart',
                'tests/Feature/Achats/TvaDuFournisseurTest.php::test_une_tva_s_accepte_jusqu_a_un_centime_par_ligne_du_taux',
                'tests/Feature/Achats/TvaDuFournisseurTest.php::test_un_ecart_confirme_s_enregistre_marque_la_facture_et_s_inscrit_au_journal_d_audit',
                'tests/Feature/Achats/TvaDuFournisseurTest.php::test_la_tva_retenue_se_repartit_sans_ligne_negative_ni_au_dela_de_son_ht',
                'tests/Feature/Achats/TvaDesAvoirsFournisseurTest.php::test_la_note_d_avoir_du_fournisseur_prime_dans_la_tolerance',
                'tests/Feature/Achats/TvaDesAvoirsFournisseurTest.php::test_un_avoir_ne_rend_jamais_plus_que_la_tva_restante_du_taux',
                'tests/Feature/Achats/TvaDuFournisseurConcurrenceTest.php::test_deux_confirmations_simultanees_du_meme_ecart_n_en_inscrivent_qu_une',
            ],
        ],
        'achats.identite-du-fournisseur-figee' => [
            'puce' => 'Achats et stock',
            'regle' => 'Une facture d\'achat, saisie à la main ou reçue par l\'API, fige à sa validation l\'identité de son fournisseur (nom, SIRET, n° de TVA, adresse et pays), copiée de la fiche relue sous verrou, jamais un mélange de deux versions ; un brouillon n\'en a aucune ; ses PDF, récapitulatifs et téléchargements la lisent là, jamais sur la fiche, qu\'une modification, d\'un magasin ou de l\'espace de la société, ne réécrit jamais sur un achat validé, ce que la base refuse ; seule la correction qui change son fournisseur la refige ; un avoir fournisseur reprend celle de sa facture d\'achat.',
            'tests' => [
                'tests/Feature/Achats/IdentiteDuFournisseurFigeeTest.php::test_la_validation_fige_toute_l_identite_du_fournisseur',
                'tests/Feature/Achats/IdentiteDuFournisseurFigeeTest.php::test_un_brouillon_n_a_aucune_identite_figee_et_lit_la_fiche',
                'tests/Feature/Achats/IdentiteDuFournisseurFigeeTest.php::test_une_modification_de_la_fiche_ne_reecrit_jamais_un_achat_valide',
                'tests/Feature/Achats/IdentiteDuFournisseurFigeeTest.php::test_seul_un_changement_de_fournisseur_a_la_correction_refige_l_identite',
                'tests/Feature/Achats/IdentiteDuFournisseurFigeeTest.php::test_un_achat_recu_par_l_api_fige_aussi_son_fournisseur',
                'tests/Feature/Achats/IdentiteDuFournisseurFigeeTest.php::test_la_base_refuse_d_ecrire_l_identite_figee_d_un_achat_valide',
                'tests/Feature/Achats/IdentiteDuFournisseurFigeeTest.php::test_la_base_refuse_de_recopier_la_fiche_modifiee_sur_un_achat_valide',
                'tests/Feature/Achats/IdentiteDuFournisseurFigeeTest.php::test_la_base_refuse_une_identite_sur_un_brouillon_et_une_copie_qui_n_est_pas_la_fiche',
                'tests/Feature/Achats/IdentiteDuFournisseurFigeeTest.php::test_sans_la_garde_la_contrainte_de_la_table_tient_encore',
                'tests/Feature/Achats/IdentiteDuFournisseurFigeeTest.php::test_un_achat_ne_fige_jamais_l_identite_d_une_autre_societe',
                'tests/Feature/Achats/IdentiteDuFournisseurFigeeConcurrenceTest.php::test_une_modification_d_un_autre_magasin_attend_la_validation_qui_fige_l_ancienne_identite',
                'tests/Feature/Achats/IdentiteDuFournisseurFigeeConcurrenceTest.php::test_une_validation_attend_la_modification_de_l_espace_de_la_societe_et_fige_la_nouvelle_identite',
                'tests/Feature/Filament/IdentiteDuFournisseurFigeeDesEcransTest.php::test_la_fiche_a_change_et_la_copie_de_l_achat_valide_et_de_son_avoir_garde_l_ancienne_identite',
                'tests/Feature/Filament/IdentiteDuFournisseurFigeeDesEcransTest.php::test_la_fiche_d_un_achat_valide_montre_le_fournisseur_fige_et_celle_d_un_brouillon_la_fiche',
                'tests/Feature/Filament/IdentiteDuFournisseurFigeeDesEcransTest.php::test_la_fiche_d_un_avoir_fournisseur_montre_le_fournisseur_fige_de_sa_facture_d_achat',
                'tests/Feature/Filament/IdentiteDuFournisseurFigeeDesEcransTest.php::test_la_liste_des_factures_d_achat_montre_le_nom_fige_et_celui_de_la_fiche_d_un_brouillon',
                'tests/Feature/Filament/IdentiteDuFournisseurFigeeDesEcransTest.php::test_la_liste_des_avoirs_fournisseur_montre_le_nom_fige',
                'tests/Feature/Filament/IdentiteDuFournisseurFigeeDesEcransTest.php::test_la_recherche_des_factures_d_achat_trouve_l_achat_valide_par_le_nom_fige_et_le_brouillon_par_celui_de_la_fiche',
                'tests/Feature/Filament/IdentiteDuFournisseurFigeeDesEcransTest.php::test_la_recherche_des_avoirs_fournisseur_trouve_l_avoir_par_le_nom_fige',
                'tests/Feature/Filament/IdentiteDuFournisseurFigeeDesEcransTest.php::test_le_choix_de_la_facture_d_achat_a_crediter_lit_le_nom_fige',
                'tests/Feature/Filament/IdentiteDuFournisseurFigeeDesEcransTest.php::test_aucun_fournisseur_d_une_autre_societe_ne_parait_dans_les_ecrans_d_achat',
            ],
        ],
        // E-mails.
        'emails.alertes-de-stock' => [
            'puce' => 'E-mails',
            'regle' => 'Les alertes de stock bas ou négatif vont au propriétaire, aux responsables du magasin et à toute autre personne qui a accès au magasin et y est autorisée à gérer le stock (administrateurs, vendeurs et observateurs), jamais à un compte d\'un cabinet.',
            'tests' => [
                'tests/Feature/Stock/StockLedgerServiceTest.php::test_l_alerte_de_stock_va_au_proprietaire_et_aux_personnes_autorisees_du_magasin',
                'tests/Feature/Stock/StockLedgerServiceTest.php::test_l_alerte_de_stock_va_aux_responsables_du_magasin_sans_case',
                'tests/Feature/Stock/StockLedgerServiceTest.php::test_l_alerte_de_stock_ne_va_ni_a_un_compte_suspendu_ni_retire_ni_a_un_administrateur_hors_de_sa_selection_ni_a_un_compte_du_cabinet_lie',
                'tests/Feature/Stock/StockLedgerServiceTest.php::test_un_stock_deja_bas_ne_previent_pas_a_chaque_mouvement',
            ],
        ],

        // Caisse et clôtures.
        'caisse.calendrier-du-magasin' => [
            'puce' => 'Caisse et clôtures',
            'regle' => 'Le calendrier d\'un magasin est celui de son territoire : sa journée de caisse et ses clôtures, la date de ses documents et l\'année de ses numéros suivent son heure locale, et minuit est son minuit.',
            'tests' => [
                'tests/Feature/Calendrier/HeureLocaleTest.php::test_un_magasin_de_la_martinique_vend_a_20_heures_au_jour_local_et_cloture_a_minuit_local',
                'tests/Feature/Calendrier/HeureLocaleTest.php::test_la_caisse_de_la_martinique_refuse_toute_vente_apres_sa_cloture_jusqu_a_minuit_local',
                'tests/Feature/Calendrier/HeureLocaleTest.php::test_un_magasin_de_la_reunion_numerote_sur_la_nouvelle_annee_des_minuit_local',
                'tests/Feature/Calendrier/NuitDeParisTest.php::test_une_vente_apres_minuit_a_paris_appartient_a_la_journee_de_paris',
                'tests/Feature/Facturation/CloturerCaisseActionTest.php::test_une_journee_de_caisse_va_de_minuit_a_minuit_a_paris',
            ],
        ],
        'caisse.cloture-jamais-bloquee' => [
            'puce' => 'Caisse et clôtures',
            'regle' => 'Le magasin clôture sa journée par un bouton, selon les autorisations, sans jamais être bloqué par une caisse personnelle restée ouverte : la clôture la ferme d\'office avec la mention « fermée automatiquement », son minuit ferme toute caisse personnelle qui ne l\'a pas été, et le propriétaire, un responsable ou une personne autorisée à clôturer peut la fermer pour le vendeur ; la fenêtre prévient qu\'ensuite plus aucune vente n\'est possible ce jour-là, et la caisse refuse toute vente jusqu\'à son minuit.',
            'tests' => [
                'tests/Feature/Facturation/CaissesPersonnellesFermeesDOfficeTest.php::test_la_cloture_du_jour_n_est_jamais_bloquee_et_ferme_d_office_les_caisses_personnelles_ouvertes',
                'tests/Feature/Facturation/CaissesPersonnellesFermeesDOfficeTest.php::test_le_releve_ferme_d_office_porte_la_mention_fermee_automatiquement',
                'tests/Feature/Facturation/CaissesPersonnellesFermeesDOfficeTest.php::test_minuit_ferme_les_caisses_personnelles_restees_ouvertes_meme_apres_une_cloture_manuelle',
                'tests/Feature/Facturation/CaissesPersonnellesFermeesDOfficeTest.php::test_un_responsable_ferme_la_caisse_d_un_vendeur',
                'tests/Feature/Facturation/CaissesPersonnellesFermeesDOfficeTest.php::test_un_vendeur_ne_ferme_pas_la_caisse_d_un_autre',
                'tests/Feature/Facturation/CaissesPersonnellesFermeesDOfficeTest.php::test_un_responsable_ne_ferme_jamais_la_caisse_d_un_compte_d_un_autre_magasin',
                'tests/Feature/Filament/ClotureCaisseResourceTest.php::test_la_modale_annonce_les_ventes_du_jour_et_previent_qu_ensuite_plus_aucune_vente_n_est_possible',
                'tests/Feature/Filament/ClotureCaisseResourceTest.php::test_le_bouton_reste_actif_et_la_fenetre_nomme_les_caisses_qui_seront_fermees_automatiquement',
                'tests/Feature/Filament/ClotureCaisseResourceTest.php::test_le_bouton_est_absent_pour_un_vendeur_sans_l_autorisation_de_cloturer',
                'tests/Feature/Calendrier/NuitDeParisTest.php::test_la_caisse_refuse_une_vente_apres_la_cloture_du_jour_de_paris',
            ],
        ],
        'caisse.cloture-automatique-et-rattrapage' => [
            'puce' => 'Caisse et clôtures',
            'regle' => 'Sans clôture manuelle, la clôture automatique le fait, passé son minuit, et les journées manquées sont rattrapées dans l\'ordre ; un ticket Z est produit chaque jour du calendrier à partir de la première vente, même à zéro, tant que le magasin n\'est pas fermé, numéroté selon l\'année de la journée clôturée.',
            'tests' => [
                'tests/Feature/Facturation/ClotureAutomatiqueCaisseTest.php::test_cloture_la_veille_pour_un_magasin_qui_ne_la_pas_fait_lui_meme',
                'tests/Feature/Facturation/ClotureAutomatiqueCaisseTest.php::test_ne_cloture_jamais_le_jour_meme',
                'tests/Feature/Facturation/ClotureAutomatiqueCaisseTest.php::test_aucune_journee_n_est_cloturee_avant_la_premiere_vente',
                'tests/Feature/Facturation/ClotureAutomatiqueCaisseTest.php::test_rattrape_dans_l_ordre_les_journees_que_la_commande_a_manquees',
                'tests/Feature/Facturation/ClotureAutomatiqueCaisseTest.php::test_la_cloture_du_31_decembre_est_numerotee_dans_la_serie_de_son_annee',
                'tests/Feature/Facturation/ClotureAutomatiqueCaisseTest.php::test_la_panne_d_un_magasin_n_empeche_pas_de_cloturer_les_autres',
                'tests/Feature/Facturation/CloturerCaisseActionTest.php::test_une_cloture_a_zero_inscrit_aussi_l_evenement_50',
                'tests/Feature/Facturation/CloturerCaisseActionTest.php::test_une_journee_dont_la_veille_n_est_pas_cloturee_est_refusee',
                'tests/Feature/Calendrier/IsolationDesCalendriersTest.php::test_un_passage_horaire_ne_clot_que_les_magasins_dont_le_minuit_est_passe',
            ],
        ],
        'caisse.contenu-de-la-cloture' => [
            'puce' => 'Caisse et clôtures',
            'regle' => 'Chaque clôture du jour garde, calculés une seule fois depuis les montants enregistrés et jamais recalculés : ventes aux particuliers et leurs avoirs par taux, puis leur net, base de l\'e-reporting ; factures aux professionnels et leurs avoirs à titre d\'information ; encaissements par mode, contre-passations déduites, chaque paiement dans une seule clôture ; crédit d\'avoir utilisé à part ; grands totaux perpétuels.',
            'tests' => [
                'tests/Feature/Facturation/CloturerCaisseActionTest.php::test_agrege_uniquement_les_ventes_a_des_clients_particuliers',
                'tests/Feature/Facturation/CloturerCaisseActionTest.php::test_la_cloture_separe_les_ventes_et_les_avoirs_par_taux',
                'tests/Feature/Facturation/CloturerCaisseActionTest.php::test_les_factures_aux_professionnels_sont_dans_le_recapitulatif_mais_pas_dans_le_net_declare',
                'tests/Feature/Facturation/CloturerCaisseActionTest.php::test_la_cloture_totalise_les_encaissements_de_la_journee_par_mode_de_paiement',
                'tests/Feature/Facturation/CloturerCaisseActionTest.php::test_une_contre_passation_se_deduit_du_mode_du_paiement_contre_passe',
                'tests/Feature/Facturation/CloturerCaisseActionTest.php::test_un_paiement_enregistre_apres_la_cloture_compte_dans_la_cloture_suivante',
                'tests/Feature/Facturation/CloturerCaisseActionTest.php::test_un_paiement_ne_compte_jamais_dans_deux_clotures',
                'tests/Feature/Facturation/CloturerCaisseActionTest.php::test_le_credit_d_avoir_impute_se_montre_a_part_des_encaissements_par_mode',
                'tests/Feature/Facturation/CloturerCaisseActionTest.php::test_la_cloture_reprend_les_montants_enregistres_sans_rien_recalculer',
                'tests/Feature/Facturation/CloturerCaisseActionTest.php::test_l_evenement_50_porte_les_grands_totaux_perpetuels_du_registre',
                'tests/Feature/Facturation/CloturerCaisseActionTest.php::test_deux_magasins_ne_melangent_jamais_leurs_encaissements',
            ],
        ],
        'caisse.ticket-z-inalterable-et-signe' => [
            'puce' => 'Caisse et clôtures',
            'regle' => 'Un ticket Z s\'écrit en une seule fois, numéroté, ne se modifie ni ne se supprime ; tout son contenu, séquences comprises, est signé au journal des événements ; un ticket Z qui n\'a pas été produit par la clôture de sa journée se retire sur pièces par la procédure de l\'éditeur, puis le vrai ticket Z de la journée est produit.',
            'tests' => [
                'tests/Feature/Facturation/CloturerCaisseActionTest.php::test_numerote_la_cloture',
                'tests/Feature/Facturation/CloturerCaisseActionTest.php::test_une_journee_deja_cloturee_ne_peut_pas_letre_deux_fois',
                'tests/Feature/Facturation/CloturerCaisseActionTest.php::test_une_cloture_faite_ne_se_modifie_plus_ni_ne_se_supprime',
                'tests/Feature/Facturation/CloturerCaisseActionTest.php::test_l_evenement_50_signe_tout_le_recapitulatif_et_les_sequences',
                'tests/Feature/Editeur/RetirerUnTicketZNonSigneTest.php::test_la_procedure_retire_le_ticket_z_non_signe_puis_produit_le_vrai_ticket_z_de_sa_journee',
                'tests/Feature/Editeur/RetirerUnTicketZNonSigneTest.php::test_seul_un_ticket_z_que_rien_ne_signe_se_retire',
                'tests/Feature/Editeur/RetirerUnTicketZNonSigneTest.php::test_la_commande_refuse_sans_confirmation_ni_deux_operateurs_distincts',
                'tests/Feature/CaisseSecurisee/RegistreFiscalTest.php::test_chaque_enregistrement_signe_la_signature_du_precedent_de_sa_chaine',
                'tests/Feature/CaisseSecurisee/VerificateurIntegriteTest.php::test_un_registre_intact_ne_presente_aucune_anomalie',
            ],
        ],
        'caisse.fiche-de-la-cloture-et-apercu-de-l-e-reporting' => [
            'puce' => 'Caisse et clôtures',
            'regle' => 'La fiche d\'une clôture ouvre chaque ticket et chaque avoir qu\'elle compte pour qui peut voir ce document ; une personne qui ne voit que ses ventes y voit les totaux du magasin et le détail de ses seuls documents ; la fiche montre en français l\'aperçu de ce que l\'e-reporting déclarera pour la journée, opérations non soumises à la TVA en France comprises : une vente en franchise en base, comme une vente en France à 0 % hors franchise, s\'y range selon la nature de sa ligne, au taux 0 %, et un export ou une livraison vers un DOM à un particulier parmi les opérations non soumises à la TVA en France, au taux 0 %.',
            'tests' => [
                'tests/Feature/Filament/ClotureCaisseResourceTest.php::test_les_numeros_des_tickets_et_des_avoirs_ouvrent_leur_fiche',
                'tests/Feature/Filament/ClotureCaisseResourceTest.php::test_un_vendeur_qui_ne_voit_que_ses_ventes_ne_voit_dans_la_cloture_que_le_detail_de_ses_documents',
                'tests/Feature/Filament/ClotureCaisseResourceTest.php::test_la_fiche_montre_l_apercu_de_l_e_reporting_en_francais',
                'tests/Feature/Facturation/EReportingDesParticuliersTest.php::test_une_journee_donne_une_ligne_par_categorie_et_par_taux',
                'tests/Feature/Facturation/EReportingDesParticuliersTest.php::test_l_apercu_egale_le_net_de_la_cloture',
                'tests/Feature/Facturation/EReportingDesParticuliersTest.php::test_une_vente_sans_tva_francaise_se_range_dans_les_operations_non_soumises_au_taux_zero',
                'tests/Feature/Facturation/EReportingDesParticuliersTest.php::test_une_vente_en_franchise_en_base_se_range_par_la_nature_de_sa_ligne',
                'tests/Feature/Facturation/EReportingDesParticuliersTest.php::test_une_vente_en_france_a_zero_pour_cent_se_range_par_la_nature_de_sa_ligne',
                'tests/Feature/Facturation/EReportingDesParticuliersTest.php::test_une_journee_sans_operation_n_a_rien_a_declarer',
                'tests/Feature/Facturation/EReportingDesParticuliersTest.php::test_l_apercu_ne_lit_que_les_documents_du_magasin_de_la_cloture',
                'tests/Feature/Facturation/EReportingDesParticuliersTest.php::test_un_avoir_du_jour_se_deduit_de_sa_categorie_et_de_son_taux',
                'tests/Feature/Facturation/EReportingDesParticuliersTest.php::test_une_journee_qui_n_a_que_des_avoirs_donne_des_montants_negatifs',
            ],
        ],
        'caisse.menu-ma-caisse-ou-les-caisses' => [
            'puce' => 'Caisse et clôtures',
            'regle' => 'Le menu des relevés de caisse s\'appelle « Ma caisse » pour qui tient une caisse sans voir les relevés de toute l\'équipe, « Les caisses » pour les autres, qui y voient aussi les caisses encore ouvertes ; dans l\'espace d\'administration, la page « Les caisses » réunit les relevés et les caisses ouvertes de chaque magasin de la portée où la personne voit les relevés de toute l\'équipe.',
            'tests' => [
                'tests/Feature/Filament/ClotureCaissePersonnelleResourceTest.php::test_le_menu_s_appelle_les_caisses_sauf_pour_qui_ne_voit_que_sa_caisse',
                'tests/Feature/Filament/ClotureCaissePersonnelleResourceTest.php::test_les_caisses_ouvertes_s_affichent_en_tete_de_la_page_des_caisses',
                'tests/Feature/Societe/CaissesDeLaSocieteTest.php::test_le_proprietaire_voit_les_releves_et_les_caisses_ouvertes_de_chaque_magasin',
                'tests/Feature/Calendrier/IsolationDesCalendriersTest.php::test_les_caisses_de_la_societe_ne_lisent_que_les_magasins_de_la_portee_quel_que_soit_leur_fuseau',
            ],
        ],
        'caisse.journal-des-evenements' => [
            'puce' => 'Caisse et clôtures',
            'regle' => 'L\'abandon d\'une vente, chaque ligne retirée et chaque baisse du prix d\'une ligne avant validation s\'inscrivent au journal des événements, comme chaque clôture du jour avec son numéro et ses totaux ; les simples gestes d\'écran ne s\'y inscrivent pas.',
            'tests' => [
                'tests/Feature/CaisseSecurisee/JournalEvenementsTest.php::test_supprimer_un_brouillon_inscrit_la_vente_abandonnee',
                'tests/Feature/CaisseSecurisee/JournalEvenementsTest.php::test_baisser_le_prix_d_une_ligne_avant_validation_s_inscrit_au_journal',
                'tests/Feature/CaisseSecurisee/JournalEvenementsTest.php::test_monter_le_prix_d_un_service_d_un_brouillon_ou_en_ajouter_ne_retire_rien',
                'tests/Feature/Filament/CaisseTest.php::test_retirer_une_ligne_renseignee_du_panier_l_inscrit_au_journal',
                'tests/Feature/Filament/UnProduitUneLigneTest.php::test_completer_une_ligne_n_inscrit_rien_au_journal_des_evenements',
                'tests/Feature/Facturation/CloturerCaisseActionTest.php::test_chaque_cloture_inscrit_l_evenement_50_avec_son_numero_et_ses_totaux',
                'tests/Feature/Facturation/CloturerCaisseActionTest.php::test_une_cloture_refusee_n_inscrit_aucun_evenement',
            ],
        ],
        'caisse.exercice-de-la-societe' => [
            'puce' => 'Caisse et clôtures',
            'regle' => 'Le mois de fin d\'exercice, réglage de la société, est verrouillé dès la première vente de l\'un de ses magasins ; seul un changement légal sur procès-verbal le modifie ensuite, par la procédure de l\'éditeur, journalisée dans chaque magasin, avec l\'organe qui l\'a décidé, la date et la pièce de la décision, le nom d\'un expert-comptable consulté étant facultatif, sans toucher un exercice clos ni repousser une clôture obligatoire : seul un exercice raccourci, terminé le dernier jour d\'un mois, est accepté (T28.1, T28.2).',
            'tests' => [
                'tests/Feature/Societe/ParametresFiscauxSocieteTest.php::test_le_mois_de_fin_d_exercice_se_verrouille_des_la_premiere_vente_d_un_magasin',
                'tests/Feature/Editeur/ChangerFinExerciceTest.php::test_hors_procedure_le_mois_reste_verrouille_apres_la_premiere_vente',
                'tests/Feature/Editeur/ChangerFinExerciceTest.php::test_le_changement_legal_s_inscrit_dans_chaque_magasin_avec_sa_piece',
                'tests/Feature/Editeur/ChangerFinExerciceTest.php::test_une_fin_avant_la_derniere_cloture_d_exercice_est_refusee',
                'tests/Feature/Editeur/ChangerFinExerciceTest.php::test_une_fin_qui_repousserait_la_cloture_est_refusee',
                'tests/Feature/Editeur/ChangerFinExerciceTest.php::test_un_changement_sans_expert_comptable_consulte_est_accepte',
                'tests/Feature/Editeur/ChangerFinExerciceTest.php::test_un_changement_sans_organe_de_la_decision_est_refuse',
                'tests/Feature/Editeur/ChangerFinExerciceTest.php::test_une_decision_posterieure_a_la_fin_qu_elle_fixe_est_refusee',
                'tests/Feature/Editeur/ChangerFinExerciceTest.php::test_un_changement_de_l_exercice_en_cours_prend_la_date_du_proces_verbal',
            ],
        ],
        'caisse.fermeture-et-reouverture-du-magasin' => [
            'puce' => 'Caisse et clôtures',
            'regle' => 'À la fermeture d\'un magasin, ses journées en attente sont clôturées et plus aucun ticket Z n\'est produit tant qu\'il est fermé ; à sa réouverture, sa caisse reprend au premier jour non clôturé, avec le même registre, les mêmes séries et les mêmes grands totaux.',
            'tests' => [
                'tests/Feature/Societe/FermerEtRouvrirMagasinTest.php::test_la_fermeture_cloture_les_journees_en_attente_et_s_inscrit_au_jet_270',
                'tests/Feature/Societe/FermerEtRouvrirMagasinTest.php::test_aucun_ticket_z_n_est_produit_pour_les_jours_de_fermeture',
                'tests/Feature/Societe/FermerEtRouvrirMagasinTest.php::test_la_reouverture_reprend_le_meme_registre_les_memes_series_et_les_memes_grands_totaux',
                'tests/Feature/Societe/FermerEtRouvrirMagasinTest.php::test_le_premier_ticket_z_apres_la_reouverture_est_celui_du_premier_jour_non_cloture',
                'tests/Feature/Societe/FermerEtRouvrirMagasinTest.php::test_fermer_et_rouvrir_le_meme_jour_ne_produit_qu_un_z_et_reprend_les_ventes_le_lendemain',
            ],
        ],
        'caisse.conservation-et-effacements' => [
            'puce' => 'Caisse et clôtures',
            'regle' => 'Les documents, registres, journaux des événements et le journal d\'audit des opérations se conservent 10 ans sans aucune purge ; seules s\'effacent, à leur échéance, les traces techniques (adresse IP et navigateur, après 1 an), les jetons des demandes répétées, les téléchargements par période, les invitations d\'un cabinet, les entrées d\'audit de gestion des accès et celles de la vérification d\'une société.',
            'tests' => [
                'tests/Feature/CaisseSecurisee/PurgerTracesTest.php::test_les_traces_de_plus_d_un_an_sont_effacees',
                'tests/Feature/Societe/JournalAuditTest.php::test_la_base_refuse_de_modifier_ou_d_effacer_une_entree_non_expiree',
                'tests/Feature/Societe/JournalAuditTest.php::test_l_effacement_des_entrees_expirees_garde_la_chaine_verifiable',
                'tests/Feature/Societe/JournalAuditResourceTest.php::test_la_fin_de_conservation_d_une_entree_de_la_verification_suit_le_reglage_puis_la_date_de_la_societe',
                'tests/Feature/Facturation/TelechargementDesDocumentsTest.php::test_le_lien_ne_sert_que_son_auteur_pendant_sept_jours_puis_s_efface_avec_son_fichier',
                'tests/Feature/Stock/GrandLivreEnBaseTest.php::test_la_base_refuse_de_reecrire_ou_de_supprimer_un_mouvement_du_grand_livre',
                'tests/Feature/Societe/JournalAuditTest.php::test_les_entrees_de_la_gestion_des_acces_s_effacent_apres_cinq_ans',
                'tests/Feature/Cabinets/CommandesDesCabinetsTest.php::test_la_purge_efface_les_invitations_closes_depuis_quarante_huit_heures_quel_que_soit_leur_etat',
                'tests/Feature/Facturation/ActionsUniquesTest.php::test_les_jetons_de_plus_de_30_jours_sont_effaces',
            ],
        ],

        'emails.limites-et-relances' => [
            'puce' => 'E-mails',
            'regle' => 'Au plus 60 e-mails par heure et par membre et 200 par heure et par magasin, une relance par jour et par facture ; les relances partent dans l\'ordre, chacune pas avant son délai, en respectant l\'écart entre deux relances.',
            'tests' => [
                'tests/Feature/Facturation/EnvoyerDocumentActionTest.php::test_un_membre_envoie_au_plus_60_e_mails_par_heure',
                'tests/Feature/Facturation/EnvoyerDocumentActionTest.php::test_un_magasin_envoie_au_plus_200_e_mails_par_heure',
                'tests/Feature/Facturation/RelancerFacturesImpayeesTest.php::test_chaque_niveau_echu_part_une_seule_fois',
                'tests/Feature/Facturation/RelancerFacturesImpayeesTest.php::test_une_facture_deja_tres_en_retard_recoit_les_relances_dans_l_ordre_et_au_rythme_des_delais',
                'tests/Feature/Facturation/RelancerFacturesImpayeesTest.php::test_une_relance_manuelle_n_est_jamais_redoublee',
                'tests/Feature/Facturation/RelancerFacturesImpayeesTest.php::test_un_magasin_suspendu_ne_relance_rien',
                'tests/Feature/Facturation/RelancerFacturesImpayeesTest.php::test_chaque_magasin_relance_selon_ses_reglages_et_ses_factures',
            ],
        ],
        'emails.relances-des-particuliers' => [
            'puce' => 'E-mails',
            'regle' => 'Les relances automatiques ne partent qu\'aux clients professionnels, sauf si le magasin coche « Relancer aussi les particuliers » (Paramètres du magasin, avec les relances, chaque changement inscrit au journal d\'audit), un réglage qui ne joue que pour ses factures ; le client comptoir n\'est jamais relancé ; une relance à un particulier ne parle jamais de pénalités de retard ni de l\'indemnité forfaitaire de 40 € (décision de l\'éditeur du 14/11/2026).',
            'tests' => [
                'tests/Feature/Facturation/RelancerFacturesImpayeesTest.php::test_seuls_les_professionnels_sont_relances_sauf_si_le_magasin_relance_aussi_les_particuliers',
                'tests/Feature/Facturation/RelancerFacturesImpayeesTest.php::test_une_relance_a_un_particulier_ne_parle_ni_de_penalites_ni_de_l_indemnite',
                'tests/Feature/Filament/ParametresRelancesTest.php::test_relancer_aussi_les_particuliers_se_coche_et_s_inscrit_au_journal_d_audit',
            ],
        ],
        // Facture électronique (SUPER PDP) : la connexion de chaque société, l'adresse de réception des magasins et la réception des factures sont à l'étape 2 (décisions « a_venir »).
        'pdp.transmission-par-la-passerelle' => [
            'puce' => 'Facture électronique (SUPER PDP)',
            'regle' => 'Une facture à un professionnel se transmet par la plateforme agréée, derrière son interface, avec une implémentation factice jusqu\'à l\'étape 2, qui branche la connexion unique de la société faite par son propriétaire ; une vente à un particulier ne se transmet jamais comme facture (elle se déclare par sa clôture journalière), et une facture déjà transmise ne se dépose jamais deux fois.',
            'tests' => [
                'tests/Feature/Facturation/TransmissionPdpTest.php::test_une_facture_a_un_client_professionnel_avec_mandat_actif_declenche_la_transmission',
                'tests/Feature/Facturation/TransmissionPdpTest.php::test_une_facture_a_un_client_particulier_ne_declenche_jamais_la_transmission',
                'tests/Feature/Facturation/TransmissionPdpTest.php::test_le_job_execute_reellement_cree_une_transmission_acceptee_via_la_fake_gateway',
                'tests/Feature/Facturation/TransmissionPdpTest.php::test_le_job_est_idempotent_si_rejoue_sur_une_facture_deja_transmise',
            ],
        ],
        'pdp.reprise-apres-une-panne' => [
            'puce' => 'Facture électronique (SUPER PDP)',
            'regle' => 'Une transmission interrompue par une panne se reprend d\'elle-même, sous la même référence de dépôt, sans jamais déposer deux fois la même facture ; elle ne s\'affiche « rejetée » que sur un rejet de la plateforme, et après la dernière tentative automatique elle est marquée « non transmise : incident technique », relancée chaque heure ; le propriétaire et les administrateurs qui suivent la plateforme en sont prévenus et peuvent la relancer.',
            'tests' => [
                'tests/Feature/Facturation/TransmissionPdpTest.php::test_le_job_est_idempotent_si_rejoue_sur_une_facture_deja_transmise',
                'tests/Feature/Facturation/TransmissionPdpTest.php::test_une_panne_reseau_au_premier_essai_est_reprise_au_suivant_avec_la_meme_reference',
                'tests/Feature/Facturation/TransmissionPdpTest.php::test_un_depot_recu_avant_la_panne_n_est_jamais_redepose',
                'tests/Feature/Facturation/TransmissionPdpTest.php::test_l_echec_de_toutes_les_tentatives_passe_en_echec_technique',
                'tests/Feature/Facturation/TransmissionPdpTest.php::test_un_rejet_de_la_plateforme_reste_final',
                'tests/Feature/Facturation/TransmissionPdpTest.php::test_l_echec_technique_previent_le_proprietaire_et_les_administrateurs_qui_suivent_la_plateforme_une_seule_fois',
                'tests/Feature/Facturation/TransmissionPdpTest.php::test_la_relance_a_la_main_est_permise_au_proprietaire_et_aux_administrateurs_qui_suivent_la_plateforme',
                'tests/Feature/Facturation/TransmissionPdpTest.php::test_la_relance_de_chaque_heure_reprend_les_transmissions_en_echec_de_chaque_magasin',
            ],
        ],
        'pdp.e-reporting-et-encaissements-des-services' => [
            'puce' => 'Facture électronique (SUPER PDP)',
            'regle' => 'Les ventes aux particuliers se déclarent par clôture journalière qui a des opérations ; les paiements de particuliers pour des services, sans option pour les débits, se déclarent par jour d\'encaissement, TTC par taux, seule la part des services d\'une vente mêlée, un paiement partiel réparti au prorata des TTC restant après les avoirs, en cumul, chaque part arrondie au centime le plus proche ; un crédit d\'avoir utilisé compte comme un paiement, l\'avoir d\'une prestation déjà payée se déduisant le jour où son crédit règle une autre vente ; une société qui a opté pour les débits n\'en déclare aucun ; dans l\'aperçu, une vente en franchise ou en France à 0 % se range selon la nature de sa ligne, au taux 0 %, et un export ou une livraison vers un DOM parmi les opérations non soumises à la TVA en France (décisions de Claude T1.1 à T1.4, T2.4, T2.5, T9.3, T107, T108, T112.1, D76).',
            'tests' => [
                'tests/Feature/Facturation/EReportingDesParticuliersTest.php::test_une_journee_sans_operation_n_a_rien_a_declarer',
                'tests/Feature/Facturation/EReportingDesParticuliersTest.php::test_l_encaissement_d_un_service_est_ventile_par_taux',
                'tests/Feature/Facturation/EReportingDesParticuliersTest.php::test_un_service_regle_par_un_credit_d_avoir_compte_parmi_les_encaissements_a_la_date_de_son_utilisation',
                'tests/Feature/Facturation/EReportingDesParticuliersTest.php::test_le_credit_d_un_avoir_impute_sur_le_ticket_qu_il_corrige_n_est_pas_un_encaissement',
                'tests/Feature/Facturation/EReportingDesParticuliersTest.php::test_la_contre_passation_d_un_paiement_de_service_se_deduit_a_sa_date',
                'tests/Feature/Facturation/EReportingDesParticuliersTest.php::test_un_reglement_partiel_d_un_ticket_mixte_se_repartit_au_prorata',
                'tests/Feature/Facturation/EReportingDesParticuliersTest.php::test_un_acompte_se_repartit_entre_les_taux_de_services_au_prorata',
                'tests/Feature/Facturation/EReportingDesParticuliersTest.php::test_des_paiements_successifs_se_repartissent_sur_l_encaisse_cumule',
                'tests/Feature/Facturation/EReportingDesParticuliersTest.php::test_un_acompte_se_repartit_sur_le_ttc_restant_apres_un_avoir',
                'tests/Feature/Facturation/EReportingDesParticuliersTest.php::test_un_credit_d_avoir_utilise_se_repartit_comme_un_paiement',
                'tests/Feature/Facturation/EReportingDesParticuliersTest.php::test_la_contre_passation_d_un_acompte_reparti_se_deduit_des_memes_parts',
                'tests/Feature/Facturation/EReportingDesParticuliersTest.php::test_l_avoir_d_une_prestation_deja_encaissee_se_deduit_a_l_utilisation_de_son_credit',
                'tests/Feature/Facturation/EReportingDesParticuliersTest.php::test_le_credit_jamais_utilise_d_une_prestation_annulee_ne_deduit_rien',
                'tests/Feature/Facturation/EReportingDesParticuliersTest.php::test_une_societe_qui_a_opte_pour_les_debits_ne_declare_aucun_encaissement_de_services',
                'tests/Feature/Facturation/EReportingDesParticuliersTest.php::test_une_vente_sans_tva_francaise_se_range_dans_les_operations_non_soumises_au_taux_zero',
                'tests/Feature/Facturation/EReportingDesParticuliersTest.php::test_une_vente_en_franchise_en_base_se_range_par_la_nature_de_sa_ligne',
                'tests/Feature/Facturation/EReportingDesParticuliersTest.php::test_une_vente_en_france_a_zero_pour_cent_se_range_par_la_nature_de_sa_ligne',
                'tests/Unit/CalculateurLigneTest.php::test_un_montant_se_repartit_au_prorata_en_cumul',
            ],
        ],

        // Règles légales et réglementaires.
        'regles-legales.decisions-de-claude-appliquees' => [
            'puce' => 'Règles légales et réglementaires',
            'regle' => 'Chaque point légal ou réglementaire reçoit une décision de Claude, appliquée sans attendre : aucun code, écran, mention ni règle n\'attend l\'avis d\'un expert-comptable ou d\'un professionnel (D76).',
            'tests' => [
                'tests/Feature/OutillageTest.php::test_aucun_texte_n_attend_l_avis_d_un_professionnel',
            ],
        ],

        // Journal d'audit.
        'audit.ajout-seul-chaine' => [
            'puce' => 'Journal d\'audit',
            'regle' => 'Les opérations importantes s\'inscrivent au journal d\'audit de la société, en ajout seul, chaîné par magasin et par société et protégé contre toute modification ; un échec d\'écriture annule l\'action ; la suppression des dernières entrées est détectée ; la clé se renouvelle sans perdre la vérification des anciennes entrées.',
            'tests' => [
                'tests/Feature/Societe/JournalAuditTest.php::test_la_base_refuse_de_modifier_ou_d_effacer_une_entree_non_expiree',
                'tests/Feature/Societe/JournalAuditTest.php::test_les_entrees_sont_chainees_par_magasin_par_societe_et_par_categorie',
                'tests/Feature/Societe/JournalAuditTest.php::test_un_echec_d_ecriture_du_journal_annule_l_action',
                'tests/Feature/Societe/JournalAuditTest.php::test_la_suppression_des_dernieres_entrees_est_detectee',
                'tests/Feature/Societe/JournalAuditTest.php::test_la_rotation_de_la_cle_garde_les_anciennes_entrees_verifiables',
                'tests/Feature/Societe/JournalAuditTest.php::test_l_effacement_des_entrees_expirees_garde_la_chaine_verifiable',
            ],
        ],
        'audit.consultable-par-le-proprietaire-seul' => [
            'puce' => 'Journal d\'audit',
            'regle' => 'Le journal d\'audit se consulte par le propriétaire seul (celui d\'un cabinet pour son cabinet), jamais par un administrateur, un collaborateur ni un expert-comptable de la société, et jamais celui d\'une autre société ; l\'auteur s\'y lit par son nom au moment de l\'opération.',
            'tests' => [
                'tests/Feature/Societe/JournalAuditResourceTest.php::test_seul_le_proprietaire_consulte_le_journal_et_les_traces',
                'tests/Feature/Societe/JournalAuditResourceTest.php::test_le_journal_d_une_autre_societe_ne_se_lit_jamais',
                'tests/Feature/Societe/JournalAuditResourceTest.php::test_le_proprietaire_d_un_cabinet_consulte_le_journal_de_son_cabinet_et_pas_un_collaborateur',
                'tests/Feature/Societe/JournalAuditResourceTest.php::test_l_expert_comptable_de_la_societe_n_ouvre_jamais_le_journal_d_audit',
                'tests/Feature/Societe/JournalAuditResourceTest.php::test_l_auteur_s_affiche_par_son_nom_au_moment_de_l_operation',
                'tests/Feature/Societe/JournalAuditResourceTest.php::test_l_heure_repetee_dit_l_heure_d_ete_ou_l_heure_d_hiver',
            ],
        ],
        'audit.traces-a-part-sans-donnee-inutile' => [
            'puce' => 'Journal d\'audit',
            'regle' => 'Sans donnée personnelle inutile : aucun secret ni code n\'entre au journal ; l\'adresse IP et le navigateur, du journal d\'audit comme du journal des événements de la caisse, sont rangés à part, jamais dans un contenu signé, et effacés après 1 an ; chaque catégorie se conserve selon sa durée.',
            'tests' => [
                'tests/Feature/Societe/JournalAuditTest.php::test_aucun_secret_ni_code_n_entre_jamais_au_journal',
                'tests/Feature/Societe/JournalAuditTest.php::test_l_ip_et_le_navigateur_vont_dans_la_trace_separee',
                'tests/Feature/Societe/JournalAuditTest.php::test_aucun_contenu_signe_ne_contient_d_adresse_ip_ni_de_navigateur',
                'tests/Feature/Societe/JournalAuditTest.php::test_les_traces_de_plus_d_un_an_sont_effacees_sans_toucher_aux_entrees',
                'tests/Feature/CaisseSecurisee/PurgerTracesTest.php::test_les_traces_de_plus_d_un_an_sont_effacees',
                'tests/Feature/Filament/EnregistrementFiscalResourceTest.php::test_la_fiche_annonce_la_duree_de_conservation_reglee_des_traces',
            ],
        ],

        // Téléchargement des documents par période.
        'telechargement.autorisation-du-proprietaire' => [
            'puce' => 'Téléchargement des documents par période',
            'regle' => 'L\'autorisation « télécharger les documents par période » n\'appartient d\'office qu\'au propriétaire, qui la coche compte par compte (jamais précochée, même pour un responsable), et pour le cabinet lié par le propriétaire du client ; chacun ne reçoit que les documents qu\'il peut voir encore au moment du téléchargement.',
            'tests' => [
                'tests/Feature/Facturation/TelechargementDesDocumentsTest.php::test_seul_le_proprietaire_a_l_autorisation_d_office_et_la_coche_compte_par_compte',
                'tests/Feature/Facturation/TelechargementDesDocumentsTest.php::test_un_vendeur_autorise_ne_recoit_que_les_types_qu_il_voit_et_ses_propres_documents',
                'tests/Feature/Facturation/TelechargementDesDocumentsTest.php::test_le_cabinet_lie_ne_telecharge_que_si_le_client_le_lui_coche',
                'tests/Feature/Facturation/TelechargementDesDocumentsTest.php::test_le_fichier_ne_compte_que_les_documents_que_le_compte_voit_encore',
                'tests/Feature/Filament/TelechargerLesDocumentsTest.php::test_la_page_du_magasin_s_ouvre_au_proprietaire_et_a_qui_il_coche_l_autorisation',
                'tests/Feature/Filament/TelechargerLesDocumentsTest.php::test_le_lien_est_refuse_a_qui_ne_voit_plus_les_documents_du_fichier',
                'tests/Feature/Filament/TelechargerLesDocumentsTest.php::test_le_lien_d_un_compte_du_cabinet_se_ferme_avec_le_lien_du_client',
                'tests/Browser/Parcours/TelechargerLesDocumentsTest.php › la page ne s’offre qu’au propriétaire et à qui il coche l’autorisation, ni au cabinet lié sans l’accord du client',
            ],
        ],
        'telechargement.calendrier-types-zip-et-csv' => [
            'puce' => 'Téléchargement des documents par période',
            'regle' => 'Dans chaque magasin, dans l\'espace de la société et dans celui du cabinet, un calendrier et des cases par type (avec l\'origine des achats) listent les documents, qu\'on coche un à un ou tous, puis qu\'on télécharge en PDF dans un ZIP ou en récapitulatif CSV ; chaque téléchargement s\'inscrit au journal d\'audit.',
            'tests' => [
                'tests/Feature/Facturation/TelechargementDesDocumentsTest.php::test_le_proprietaire_trouve_chaque_type_de_la_periode_dans_le_calendrier_du_magasin',
                'tests/Feature/Facturation/TelechargementDesDocumentsTest.php::test_l_origine_des_achats_et_la_periode_choisissent_les_documents',
                'tests/Feature/Facturation/TelechargementDesDocumentsTest.php::test_le_zip_range_chaque_document_par_type_et_par_mois_avec_les_pieces_telles_que_deposees',
                'tests/Feature/Facturation/TelechargementDesDocumentsTest.php::test_le_recapitulatif_csv_reprend_chaque_taux_tel_qu_enregistre_et_ce_qui_reste_du_a_la_fin_de_la_periode',
                'tests/Feature/Facturation/TelechargementDesDocumentsTest.php::test_la_preparation_previent_la_personne_et_s_inscrit_au_journal_d_audit_de_la_societe',
                'tests/Feature/Facturation/TelechargementDesDocumentsTest.php::test_une_autre_societe_ne_trouve_ni_ne_lit_rien_de_ce_magasin',
                'tests/Feature/Filament/TelechargerLesDocumentsTest.php::test_tout_selectionner_prend_tous_les_documents_trouves_au_dela_de_la_page_affichee',
                'tests/Feature/Filament/TelechargerLesDocumentsTest.php::test_l_espace_de_la_societe_propose_les_magasins_de_la_portee_ou_la_personne_telecharge',
                'tests/Feature/Filament/TelechargerLesDocumentsTest.php::test_l_espace_du_cabinet_propose_les_seuls_clients_qui_lui_accordent_le_telechargement',
                'tests/Browser/Parcours/TelechargerLesDocumentsTest.php › le propriétaire choisit le trimestre, coche tout et télécharge le ZIP des documents du magasin',
                'tests/Browser/Parcours/TelechargerLesDocumentsTest.php › dans l’espace de la société, le propriétaire télécharge le récapitulatif CSV des magasins cochés',
            ],
        ],

        // Fichiers reçus.
        'fichiers.type-lu-et-nom-reecrit' => [
            'puce' => 'Fichiers reçus',
            'regle' => 'Toute pièce déposée est contrôlée avant d\'être enregistrée : type lu dans son contenu (PDF, JPEG ou PNG), nom réécrit avec l\'extension de ce type, sans caractère invisible ; elle se télécharge toujours en pièce jointe.',
            'tests' => [
                'tests/Feature/Fichiers/ControleDesFichiersTest.php::test_un_pdf_nomme_facture_bat_s_enregistre_sous_le_nom_facture_pdf',
                'tests/Feature/Fichiers/ControleDesFichiersTest.php::test_le_nom_enregistre_est_nettoye_et_prend_l_extension_du_type_reel',
                'tests/Feature/Fichiers/ControleDesFichiersTest.php::test_un_autre_type_un_fichier_vide_ou_trop_gros_est_refuse',
                'tests/Feature/Fichiers/ControleDesFichiersTest.php::test_l_en_tete_de_telechargement_porte_un_nom_ascii_et_le_nom_utf8',
                'tests/Feature/Fichiers/EnvoisTemporairesTest.php::test_les_envois_temporaires_restent_sur_le_disque_prive_jamais_servi',
                'tests/Feature/Achats/PiecesDuFournisseurTest.php::test_seuls_un_pdf_une_photo_jpeg_ou_png_sont_admis_d_apres_leur_contenu',
            ],
        ],
        'fichiers.pdf-sans-code-actif' => [
            'puce' => 'Fichiers reçus',
            'regle' => 'Un PDF qui contient du JavaScript, un lancement de programme, une action automatique autre qu\'un affichage, un formulaire qui s\'envoie, un contenu multimédia ou un fichier joint autre que le XML d\'une Factur-X, ou qui ne se lit pas en entier, est refusé, avec un message qui dit comment obtenir une copie propre.',
            'tests' => [
                'tests/Feature/Fichiers/ControleDesFichiersTest.php::test_un_pdf_qui_contient_du_code_actif_est_refuse_en_disant_pourquoi',
                'tests/Feature/Fichiers/ControleDesFichiersTest.php::test_le_code_d_un_flux_d_objets_ou_d_une_mise_a_jour_incrementale_se_voit',
                'tests/Feature/Fichiers/ControleDesFichiersTest.php::test_une_simple_destination_un_lien_et_une_facturx_sont_admis',
                'tests/Feature/Fichiers/ControleDesFichiersTest.php::test_une_facturx_dont_le_xml_a_un_doctype_ou_une_entite_est_refusee',
                'tests/Feature/Fichiers/ControleDesFichiersTest.php::test_un_pdf_tronque_ou_suivi_d_un_autre_contenu_est_refuse',
                'tests/Feature/Fichiers/ControleDesFichiersTest.php::test_un_contenu_glisse_apres_la_fin_ou_dans_une_mise_a_jour_est_refuse',
                'tests/Feature/Fichiers/PiecesRecuesTest.php::test_l_ecran_dit_le_refus_et_comment_obtenir_une_copie_propre',
            ],
        ],
        'fichiers.photo-sans-metadonnees' => [
            'puce' => 'Fichiers reçus',
            'regle' => 'Une photo est décodée et réenregistrée sans ses métadonnées (position GPS comprise), son orientation appliquée, l\'empreinte du fichier reçu restant au journal d\'audit.',
            'tests' => [
                'tests/Feature/Fichiers/ControleDesFichiersTest.php::test_une_photo_est_reenregistree_sans_ses_metadonnees_ni_ses_donnees_ajoutees',
                'tests/Feature/Fichiers/ControleDesFichiersTest.php::test_l_orientation_de_l_appareil_est_appliquee',
                'tests/Feature/Fichiers/ControleDesFichiersTest.php::test_une_image_demesuree_ou_illisible_est_refusee',
                'tests/Feature/Fichiers/PiecesDeVerificationTest.php::test_une_piece_acceptee_porte_le_nom_de_son_type_et_l_audit_le_fichier_recu',
            ],
        ],
        'fichiers.antivirus-au-depot-et-au-telechargement' => [
            'puce' => 'Fichiers reçus',
            'regle' => 'Chaque fichier passe un antivirus (ClamAV, une implémentation factice pour les tests), au dépôt et de nouveau au téléchargement ; un antivirus injoignable refuse le dépôt ; chaque refus s\'inscrit au journal d\'audit.',
            'tests' => [
                'tests/Feature/Fichiers/ControleDesFichiersTest.php::test_l_antivirus_refuse_une_menace_et_un_antivirus_injoignable_refuse_le_depot',
                'tests/Feature/Fichiers/PiecesRecuesTest.php::test_un_refus_de_securite_s_inscrit_au_journal_d_audit_sans_rien_enregistrer',
                'tests/Feature/Fichiers/PiecesRecuesTest.php::test_une_menace_au_depot_est_refusee_et_previent_le_proprietaire',
                'tests/Feature/Fichiers/PiecesRecuesTest.php::test_une_piece_se_relit_au_telechargement_quand_sa_derniere_analyse_a_plus_de_24_heures',
                'tests/Feature/Fichiers/PiecesRecuesTest.php::test_une_piece_reconnue_plus_tard_comme_une_menace_est_bloquee_et_gardee',
                'tests/Feature/Fichiers/PiecesRecuesTest.php::test_un_autre_magasin_ne_touche_ni_la_piece_ni_son_analyse',
                'tests/Feature/Fichiers/ClamAvTest.php::test_un_clamd_injoignable_le_dit',
                'tests/Feature/Fichiers/PiecesDeVerificationTest.php::test_un_refus_de_securite_s_inscrit_au_journal_d_audit_sans_rien_enregistrer',
            ],
        ],

        // Hors de CLAUDE.md : décisions de la conversation appliquées dans le code, que CLAUDE.md n'écrit pas encore (historique/DIRECTIVES.md, § 2.2, et réponses du 26/10/2026 sur deux règles d'écran) ; leur texte est proposé à l'éditeur.
        'produit.aucun-ecran-de-magasin-ne-devine-les-autres' => [
            'puce' => 'Produit',
            'regle' => 'Aucun écran ni aucun message du panneau d\'un magasin ne laisse deviner qu\'il existe d\'autres magasins de la même société, ni d\'autres sociétés : ni nom, ni nombre, ni identifiant, ni refus qui révélerait qu\'une donnée appartient à un autre magasin ou à une autre société (réponse 2 du 26/10/2026).',
            'tests' => [
                'tests/Feature/Tenancy/IsolationDesSocietesTest.php::test_l_url_d_un_enregistrement_d_un_autre_magasin_de_la_societe_repond_404_meme_pour_un_compte_autorise_dans_les_deux',
                'tests/Feature/Tenancy/IsolationDesSocietesTest.php::test_l_espace_d_une_autre_societe_repond_404',
                'tests/Feature/Filament/RequetesRefuseesTest.php::test_la_page_d_un_magasin_que_le_compte_connecte_n_ouvre_pas_reste_introuvable_en_francais',
                'tests/Feature/Facturation/DocumentIntrouvableTest.php::test_un_geste_sur_un_devis_d_un_autre_magasin_le_dit_sans_rien_ecrire',
                'tests/Feature/Filament/AvoirResourceTest.php::test_un_numero_d_un_autre_magasin_est_introuvable',
                'tests/Feature/Filament/CaisseTest.php::test_le_bon_d_avoir_d_un_autre_magasin_est_introuvable',
                'tests/Feature/Societe/MagasinResourceTest.php::test_aucune_information_sur_une_autre_societe_n_apparait_dans_la_liste_ni_dans_les_messages',
                'tests/Feature/Societe/MagasinResourceTest.php::test_un_siret_reserve_par_une_autre_societe_est_refuse_sans_rien_en_dire',
                'tests/Browser/IsolationTest.php › le vendeur d’un magasin qui tape l’adresse d’un autre magasin de sa société reçoit la page introuvable',
                'tests/Browser/IsolationTest.php › le propriétaire d’une société qui tape l’adresse d’une facture ou de l’espace d’une autre société reçoit la page introuvable',
            ],
        ],
        'ecrans.erreurs-metier-en-alertes-claires' => [
            'puce' => 'Écrans',
            'regle' => 'Une erreur métier s\'affiche partout en alerte claire, en français, qui dit pourquoi le geste n\'a pas été accepté, jamais en erreur technique (trace, requête, page d\'erreur par défaut) (DIRECTIVES § 2.2, point 2).',
            'tests' => [
                'tests/Feature/Facturation/DocumentIntrouvableTest.php::test_un_geste_sur_un_brouillon_supprime_entre_temps_le_dit_sans_rien_ecrire',
                'tests/Feature/Filament/DocumentDisparuDeLEcranTest.php::test_un_geste_sur_la_page_d_un_document_supprime_entre_temps_revient_a_la_liste_qui_dit_pourquoi',
                'tests/Feature/Filament/CaisseTest.php::test_une_horloge_qui_recule_refuse_la_vente_avec_un_message_sans_rien_enregistrer',
                'tests/Feature/Filament/FactureResourceTest.php::test_laction_avoir_sans_aucune_ligne_affiche_une_notification',
                'tests/Feature/Filament/RequetesRefuseesTest.php::test_chaque_panneau_pose_l_avis_en_francais_des_requetes_refusees',
                'tests/Feature/Filament/ProduitResourceTest.php::test_la_reference_d_un_produit_archive_est_refusee_avec_un_message_qui_dit_ou_le_retrouver',
                'tests/Browser/AidesCommunesTest.php › une erreur du serveur fait échouer la vérification',
                'tests/Browser/Balayage/BalayageDeLEspaceDeLaSocieteTest.php › le propriétaire ouvre chaque page et chaque action de l’espace de sa société sans erreur',
            ],
        ],
        'ecrans.champ-en-cours-de-frappe' => [
            'puce' => 'Écrans',
            'regle' => 'Le champ en cours de frappe n\'est jamais modifié ; les autres champs se calculent en direct (DIRECTIVES § 2.2, point 3).',
            'tests' => [
                'tests/Feature/Filament/FactureResourceTest.php::test_les_champs_calcules_en_direct_ne_sont_jamais_reecrits_pendant_la_frappe',
                'tests/Feature/Filament/FactureResourceTest.php::test_un_taux_de_tva_en_cours_de_frappe_ne_fait_pas_tomber_la_ligne_a_zero',
                'tests/Feature/Filament/TvaDesAchatsResourceTest.php::test_les_montants_recopies_du_fournisseur_ne_sont_jamais_reecrits_pendant_la_frappe',
                'tests/Feature/Filament/UnProduitUneLigneTest.php::test_un_ajout_pendant_la_frappe_d_une_quantite_ne_cree_pas_de_seconde_ligne',
            ],
        ],
        'ecrans.retour-a-la-page-parente' => [
            'puce' => 'Écrans',
            'regle' => 'Après chaque enregistrement d\'une page de création ou de modification, retour à sa page parente, la liste de sa ressource (DIRECTIVES § 2.2, point 4, et D34).',
            'tests' => [
                'tests/Unit/RetourALaListeTest.php::test_chaque_page_de_creation_ou_de_modification_revient_a_la_liste_de_sa_ressource',
                'tests/Unit/RetourALaListeTest.php::test_revenir_a_la_liste_mene_a_l_index_de_la_ressource',
                'tests/Feature/Filament/ClientResourceTest.php::test_un_proprietaire_peut_creer_un_client_via_le_formulaire',
                'tests/Feature/Filament/FactureResourceTest.php::test_modifier_un_brouillon_depuis_le_panneau_remplace_les_lignes_et_recalcule_les_totaux',
                'tests/Feature/Filament/InventaireOuvertureResourceTest.php::test_le_proprietaire_saisit_puis_valide_un_inventaire_depuis_ses_ecrans',
                'tests/Feature/Filament/InventaireOuvertureResourceTest.php::test_un_brouillon_se_corrige_depuis_sa_page_de_modification',
                'tests/Feature/Societe/MagasinResourceTest.php::test_enregistrer_la_page_d_un_magasin_revient_a_la_liste_des_magasins',
            ],
        ],
        'documents.facture-brouillon-numerotee-a-l-emission' => [
            'puce' => 'Documents de vente',
            'regle' => 'Une facture brouillon n\'a pas de numéro définitif : elle est numérotée à son émission ; un brouillon se modifie et se supprime en entier, lignes comprises, d\'un seul geste ; une facture émise ne se supprime jamais (DIRECTIVES § 2.2, point 6).',
            'tests' => [
                'tests/Feature/Facturation/CreerFactureActionTest.php::test_une_facture_est_creee_en_brouillon_avec_ses_lignes_et_ses_totaux',
                'tests/Feature/Facturation/EmettreFactureActionTest.php::test_emettre_une_facture_lui_attribue_un_numero_et_change_son_statut',
                'tests/Feature/Facturation/FactureBrouillonSuppressionTest.php::test_supprimer_un_brouillon_supprime_aussi_ses_lignes',
                'tests/Feature/Facturation/FactureNeSePasSupprimeTest.php::test_seul_le_brouillon_est_modifiable_pas_une_facture_emise',
                'tests/Feature/Facturation/FactureNeSePasSupprimeTest.php::test_meme_le_proprietaire_ne_peut_pas_supprimer_une_facture_emise',
            ],
        ],
        'fiches.reference-produit-automatique' => [
            'puce' => 'Clients, produits, fournisseurs',
            'regle' => 'La référence d\'un produit est facultative : quand elle manque, y compris pour un produit reçu par l\'API, elle se génère comme une séquence du magasin, sans code de magasin ni année, en sautant un numéro déjà pris (DIRECTIVES § 2.2, point 7).',
            'tests' => [
                'tests/Feature/Catalogue/ProduitTest.php::test_une_reference_vide_est_generee_automatiquement',
                'tests/Feature/Catalogue/ProduitTest.php::test_deux_produits_sans_reference_dans_le_meme_magasin_recoivent_des_numeros_distincts',
                'tests/Feature/Catalogue/ProduitTest.php::test_la_reference_automatique_saute_un_numero_deja_saisi_a_la_main',
                'tests/Feature/Achats/FactureAchatActionsTest.php::test_les_references_automatiques_suivent_l_ordre_des_validations',
                'tests/Feature/Facturation/DocumentNumberingServiceTest.php::test_une_reference_de_produit_ne_porte_ni_code_de_magasin_ni_annee',
            ],
        ],
        'achats.deux-numeros-d-une-facture-d-achat' => [
            'puce' => 'Achats et stock',
            'regle' => 'Une facture d\'achat porte deux numéros : celui de la séquence du magasin, donné à sa validation, et le numéro d\'origine du fournisseur, facultatif (DIRECTIVES § 2.2, point 8).',
            'tests' => [
                'tests/Feature/Filament/FactureAchatResourceTest.php::test_creer_une_facture_dachat_depuis_le_panneau',
                'tests/Feature/Achats/FactureAchatActionsTest.php::test_valider_une_facture_dachat_lui_attribue_un_numero_et_incremente_le_stock',
            ],
        ],
        'ecrans.quantites-sans-decimales' => [
            'puce' => 'Écrans',
            'regle' => 'Les quantités s\'affichent sans décimales (« 2 », jamais « 2.000 ») et ne se saisissent qu\'entières (DIRECTIVES § 2.2, point 9).',
            'tests' => [
                'tests/Feature/Filament/FactureResourceTest.php::test_quantites_et_taux_saffichent_sans_zeros_inutiles_partout',
                'tests/Unit/QuantiteEntiereTest.php::test_une_quantite_entiere_est_acceptee_telle_quelle',
                'tests/Unit/QuantiteEntiereTest.php::test_une_quantite_non_entiere_ou_inferieure_a_1_est_refusee',
            ],
        ],
        'achats.achat-recu-par-l-api' => [
            'puce' => 'Achats et stock',
            'regle' => 'Une facture d\'achat reçue automatiquement (API, puis SUPER PDP) ne se modifie jamais ; un produit qui en vient garde ce que son fournisseur en dit (référence, code-barres, nom, taille, couleur), son prix de vente, sa TVA et son suivi du stock restant modifiables (DIRECTIVES § 2.2, point 10).',
            'tests' => [
                'tests/Feature/Achats/FactureAchatActionsTest.php::test_une_facture_dachat_recuperee_par_api_nest_jamais_modifiable',
                'tests/Feature/Filament/FactureAchatResourceTest.php::test_une_facture_dachat_recuperee_par_api_nest_jamais_modifiable',
                'tests/Feature/Authorization/FactureAchatPolicyTest.php::test_une_facture_qu_on_ne_voit_pas_ou_recuperee_par_api_ne_se_modifie_pas',
                'tests/Feature/Achats/FactureAchatActionsTest.php::test_la_fiche_dun_produit_recu_par_api_garde_ce_que_son_fournisseur_en_dit',
                'tests/Feature/Filament/ProduitResourceTest.php::test_un_produit_recu_par_api_garde_ce_que_son_fournisseur_en_dit',
                'tests/Feature/Filament/FactureAchatResourceTest.php::test_la_fiche_dun_produit_recu_par_api_ne_se_corrige_pas_depuis_une_ligne',
            ],
        ],
        'fiches.code-barres-scanne' => [
            'puce' => 'Clients, produits, fournisseurs',
            'regle' => 'Un produit se cherche aussi par son code-barres scanné, à la caisse comme dans les formulaires de vente (DIRECTIVES § 2.2, point 11).',
            'tests' => [
                'tests/Feature/Filament/CaisseTest.php::test_scanner_un_code_barres_ajoute_le_produit_sans_ouvrir_le_tableau',
                'tests/Feature/Filament/CaisseTest.php::test_un_long_code_inconnu_reste_dans_la_douchette_sans_bloquer_l_encaissement',
                'tests/Feature/Filament/DevisResourceTest.php::test_rechercher_un_produit_par_code_barres_le_retrouve',
                'tests/Feature/Filament/SelecteurDeProduitsTest.php::test_la_recherche_trouve_par_nom_reference_et_code_barres_sans_accents',
            ],
        ],
        'fiches.client-cree-depuis-la-vente' => [
            'puce' => 'Clients, produits, fournisseurs',
            'regle' => 'Toute l\'équipe qui en a le droit crée un client depuis la vente (caisse, facture, devis), dans une fenêtre, sans quitter la vente (DIRECTIVES § 2.2, point 12).',
            'tests' => [
                'tests/Feature/Filament/CaisseTest.php::test_creer_un_nouveau_client_a_la_volee_depuis_la_caisse',
                'tests/Feature/Filament/FactureResourceTest.php::test_creer_un_nouveau_client_a_la_volee_depuis_le_formulaire_facture',
                'tests/Feature/Filament/DevisResourceTest.php::test_creer_un_nouveau_client_a_la_volee_depuis_le_formulaire_devis',
                'tests/Feature/Filament/SelecteurDeClientsTest.php::test_nouveau_client_cree_le_client_dans_le_magasin_et_le_choisit',
            ],
        ],

        'ecrans.numeros-de-documents-cliquables' => [
            'puce' => 'Écrans',
            'regle' => 'Tout numéro de document affiché (avoir, ticket ou facture crédité ou réglé, clôture, facture d\'achat, avoir fournisseur, rectificative) ouvre sa fiche d\'un clic pour qui peut voir ce document ; les autres en lisent le numéro, sans lien (DIRECTIVES D38, constat C2 du 02/11/2026).',
            'tests' => [
                'tests/Feature/Filament/LiensVersLesDocumentsTest.php::test_sur_la_fiche_de_l_avoir_chaque_document_est_un_lien_pour_qui_peut_le_voir',
                'tests/Feature/Filament/LiensVersLesDocumentsTest.php::test_un_vendeur_ne_recoit_pas_de_lien_vers_un_document_qu_il_ne_voit_pas',
                'tests/Browser/Parcours/LiensVersLesDocumentsTest.php › le responsable passe d’un document à l’autre par leurs numéros : avoir, ticket crédité, ticket réglé par le crédit',
                'tests/Browser/Parcours/LiensVersLesDocumentsTest.php › un vendeur qui ne voit pas l’avoir de son ticket en lit le numéro, sans lien',
            ],
        ],
        'hors.rangees-choisies-lisibles' => [
            'puce' => 'Hors de CLAUDE.md',
            'regle' => 'La rangée choisie, la rangée survolée et la ligne cochée d\'un tableau de sélection se lisent bien, en clair et en sombre (contraste AA ; constat C5 du 03/11/2026).',
            'tests' => [
                'tests/Browser/Parcours/RangeesChoisiesTest.php › la rangée choisie, la rangée survolée et la ligne cochée se lisent bien, en clair et en sombre',
                'tests/Browser/Parcours/RangeesChoisiesTest.php › chaque texte d’une rangée choisie se lit, stock épuisé et « À régulariser » compris ; le service coché aussi, pas les autorisations',
            ],
        ],
        'hors.recu-le-passe-permis-futur-refuse' => [
            'puce' => 'Hors de CLAUDE.md',
            'regle' => 'Le champ « Reçu le » d\'un paiement (encaissement d\'une facture, page des paiements) accepte une date passée, comme un virement vu sur le relevé de la veille, et refuse une date future, au jour du calendrier du magasin (décision de Claude du 09/10/2026, constat X0 de son audit, appliquée sans attendre selon D76 et lue par l\'éditeur le 13/11/2026 sans la contester).',
            'tests' => [
                'tests/Feature/Filament/PaiementResourceTest.php::test_laction_rapide_encaisser_accepte_une_date_de_reception_passee',
                'tests/Feature/Filament/PaiementResourceTest.php::test_laction_rapide_encaisser_refuse_une_date_de_reception_future',
                'tests/Feature/Filament/PaiementResourceTest.php::test_le_formulaire_des_paiements_accepte_une_date_de_reception_passee',
                'tests/Feature/Filament/PaiementResourceTest.php::test_le_formulaire_des_paiements_refuse_une_date_de_reception_future',
                'tests/Feature/Calendrier/HeureLocaleTest.php::test_un_reglement_recu_le_jour_local_est_accepte_et_le_lendemain_local_refuse',
            ],
        ],
        'ecrans.aucun-site-tiers' => [
            'puce' => 'Écrans',
            'regle' => 'Aucune page de PILIQI ne charge rien d\'un autre site : la police est servie par PILIQI et les initiales du compte sont dessinées par le serveur (Q-TIERS du 03/11/2026).',
            'tests' => [
                'tests/Browser/AucunSiteTiersTest.php › les pages publiques ne chargent rien d’un autre site',
                'tests/Browser/AucunSiteTiersTest.php › chaque panneau ne charge rien d’un autre site, et les initiales du compte sont dessinées par PILIQI',
                'tests/Feature/Filament/RessourcesServiesParPiliqiTest.php::test_chaque_panneau_charge_la_police_servie_par_piliqi',
            ],
        ],
        'emails.envoi-des-e-mails' => [
            'puce' => 'E-mails',
            'regle' => 'Les e-mails partent par le service d\'essai choisi par l\'éditeur (Mailtrap) ou par le serveur SMTP réglé dans .env ; un envoi raté repart aussitôt, puis 30 secondes et 2 minutes plus tard, chaque cause se dit en clair et l\'expéditeur est prévenu de l\'échec (lot ML, réponses du 01/11 et du 02/11/2026).',
            'tests' => [
                'tests/Feature/Integrations/TransportMailtrapTest.php::test_le_message_part_a_la_boite_de_test_avec_ses_adresses_son_contenu_et_sa_piece_jointe',
                'tests/Feature/Integrations/TransportMailtrapTest.php::test_sans_jeton_ni_boite_rien_ne_part_et_l_exception_dit_ce_qui_manque',
                'tests/Feature/Facturation/EnvoyerDocumentJobTest.php::test_un_serveur_muet_fait_trois_tentatives_a_trente_secondes_puis_deux_minutes_d_ecart',
                'tests/Feature/Facturation/EnvoyerDocumentJobTest.php::test_chaque_refus_du_serveur_se_dit_par_sa_cause_sans_l_identifiant',
                'tests/Feature/Facturation/EnvoyerDocumentJobTest.php::test_un_echec_passe_l_envoi_en_echec_et_previent_l_expediteur',
            ],
        ],
        'hors.ecrans-de-la-vente' => [
            'puce' => 'Hors de CLAUDE.md',
            'regle' => 'Ce qu\'il reste à répartir ne s\'affiche qu\'une fois, avant comme après le clic sur « Encaisser » ; la section « Paiements reçus » d\'une fiche ne se montre qu\'à qui voit les paiements du document, « Payé » et « Restant dû » restant visibles ; « Modifier » et « Émettre » se trouvent sur la fiche d\'un brouillon pour qui peut le modifier et l\'émettre (constats C1, C8 et C9, T41 et T42 du 10/11/2026).',
            'tests' => [
                'tests/Feature/Filament/CaisseTest.php::test_ce_qu_il_reste_a_repartir_ne_s_affiche_qu_une_fois_avant_comme_apres_le_clic',
                'tests/Feature/Filament/FicheDUneFactureTest.php::test_un_vendeur_sans_le_droit_de_voir_les_paiements_ne_voit_pas_la_section_mais_voit_le_paye_et_le_restant_du',
                'tests/Feature/Filament/FicheDUneFactureTest.php::test_le_brouillon_se_modifie_et_s_emet_depuis_sa_fiche_pour_qui_le_peut',
                'tests/Feature/Filament/FicheDUneFactureTest.php::test_sans_le_droit_ni_modifier_ni_emettre_sur_la_fiche_du_brouillon',
                'tests/Browser/Parcours/FicheDUneFactureTest.php › « Paiements reçus » ne se montre qu’à qui voit les paiements du document ; « Payé » et « Restant dû » restent visibles',
                'tests/Browser/Parcours/FicheDUneFactureTest.php › « Modifier » et « Émettre » ne se montrent sur la fiche d’un brouillon qu’à qui peut le modifier et l’émettre',
            ],
        ],
        'hors.nom-du-compte-inscrit' => [
            'puce' => 'Hors de CLAUDE.md',
            'regle' => 'Le compte de la personne inscrite prend le nom du représentant légal lu au registre national (INPI), la dénomination d\'une personne morale dirigeante ; le compte d\'une autre personne qui saisit le code prend le nom du destinataire du courrier ; chacun change ensuite son nom dans son profil (réponses du 24/10/2026 au lot V2, point 1).',
            'tests' => [
                'tests/Feature/Societe/InscriptionSocieteTest.php::test_la_confirmation_cree_la_societe_qui_attend_son_code_et_envoie_le_courrier',
                'tests/Feature/Societe/VerificationSocieteTest.php::test_une_personne_morale_dirigeante_recoit_le_courrier_a_l_attention_de_son_representant',
                'tests/Feature/Societe/VerificationSocieteTest.php::test_une_autre_personne_qui_saisit_le_code_devient_proprietaire_et_les_comptes_d_avant_sont_retires',
            ],
        ],
        'hors.code-du-courrier' => [
            'puce' => 'Hors de CLAUDE.md',
            'regle' => 'Le code du courrier compte 12 caractères de l\'alphabet de Crockford et ne se garde que haché ; il n\'est jamais annulé après des saisies fausses, qui restent comptées et limitées par adresse IP (réponses du 24/10/2026 au lot V2, point 4).',
            'tests' => [
                'tests/Feature/Societe/VerificationSocieteTest.php::test_le_code_est_hache_unique_valable_trente_jours_et_a_usage_unique',
                'tests/Feature/Societe/VerificationSocieteTest.php::test_un_code_faux_se_compte_et_s_inscrit_sans_jamais_annuler_le_courrier',
                'tests/Feature/Societe/VerificationSocieteTest.php::test_la_page_du_code_limite_les_saisies_par_adresse_ip',
            ],
        ],
        'outillage.licence-et-extensions' => [
            'puce' => 'Outillage',
            'regle' => 'Licence propriétaire ; extensions PHP gd, openssl, zip, pdo_pgsql et sodium (signature Ed25519 des messages vers le site de démonstration) déclarées dans composer.json.',
            'tests' => [
                'tests/Feature/OutillageTest.php::test_composer_declare_la_licence_proprietaire_et_les_extensions_php',
            ],
        ],
        'caisse.une-seule-caisse-par-magasin' => [
            'puce' => 'Caisse et clôtures',
            'regle' => 'Une seule caisse par magasin : chaque magasin tient son propre registre, dont chaque chaîne suit sa séquence depuis 1.',
            'tests' => [
                'tests/Feature/CaisseSecurisee/RegistreFiscalTest.php::test_chaque_chaine_suit_sa_propre_sequence_depuis_1_dans_chaque_magasin',
                'tests/Feature/Facturation/CloturerCaisseActionTest.php::test_deux_magasins_ne_melangent_jamais_leurs_encaissements',
            ],
        ],
        'vendeurs.chiffre-d-affaires-net-des-avoirs' => [
            'puce' => 'Vendeurs',
            'regle' => 'Le chiffre d\'affaires est net des avoirs, en HT avec le TTC à côté.',
            'tests' => [
                'tests/Feature/Filament/FacturesApercuWidgetTest.php::test_le_chiffre_d_affaires_du_magasin_est_net_des_avoirs',
            ],
        ],
        'vendeurs.envoi-selon-les-autorisations' => [
            'puce' => 'Vendeurs',
            'regle' => 'Envoyer un document par e-mail est une autorisation de magasin que l\'on coche à chaque compte ; sans elle, les actions d\'envoi n\'apparaissent pas, et un cabinet lié n\'envoie jamais.',
            'tests' => [
                'tests/Feature/Filament/EnvoieLesDocumentsTest.php::test_sans_la_permission_d_envoyer_les_actions_d_envoi_n_apparaissent_pas',
                'tests/Feature/Authorization/AvoirPolicyTest.php::test_un_compte_de_cabinet_voit_les_avoirs_de_toute_l_equipe_sans_les_envoyer',
                'tests/Feature/Cabinets/AccesDuCollaborateurChezLeClientTest.php::test_un_collaborateur_n_envoie_aucun_e_mail_au_client_du_magasin',
            ],
        ],

        'societe.parametres-locaux-du-magasin' => [
            'puce' => 'Société et établissements',
            'regle' => 'Chaque magasin garde ses paramètres locaux (coordonnées, e-mail et téléphone, références d\'acheteur, barème, relances, échéance et mentions), réglés par qui gère le magasin, jamais par un cabinet lié ni dans un magasin fermé.',
            'tests' => [
                'tests/Feature/Filament/CoordonneesMagasinTest.php::test_le_responsable_regle_l_e_mail_et_le_telephone_du_magasin',
                'tests/Feature/Filament/CoordonneesMagasinTest.php::test_un_vendeur_n_y_accede_pas',
                'tests/Feature/Filament/CoordonneesMagasinTest.php::test_les_coordonnees_restent_celles_du_magasin_actif',
                'tests/Feature/Filament/CoordonneesMagasinTest.php::test_ni_un_compte_de_cabinet_ni_un_magasin_ferme_ne_reglent_les_coordonnees',
                'tests/Feature/Societe/MagasinResourceTest.php::test_l_etablissement_principal_n_a_aucun_effet_sur_les_reglages',
            ],
        ],

        'achats.cout-visible-avec-la-valeur-du-stock' => [
            'puce' => 'Achats et stock',
            'regle' => 'Le coût d\'un produit et le bénéfice d\'une vente ne s\'affichent qu\'à qui voit la valeur du stock (série 8, Q9).',
            'tests' => [
                'tests/Feature/Filament/SelecteurDeProduitsTest.php::test_le_cout_et_le_benefice_ne_s_affichent_qu_avec_l_autorisation_de_voir_la_valeur_du_stock',
            ],
        ],

        'outillage.tests-en-navigateur' => [
            'puce' => 'Outillage',
            'regle' => 'Aucun outil Node tant qu\'aucun thème d\'écran personnalisé n\'existe, sauf Playwright, qui ne sert qu\'aux tests en navigateur ; chaque action du code figure dans l\'inventaire des actions, qui nomme les tests en navigateur qui la cliquent.',
            'tests' => [
                'tests/Feature/OutillageTest.php::test_package_json_ne_declare_que_playwright_pour_les_tests_en_navigateur',
                'tests/Browser/InventaireDesActionsTest.php › chaque action déclarée dans le code figure dans l’inventaire',
                'tests/Browser/InventaireDesActionsTest.php › chaque entrée de l’inventaire nomme le lot de ses tests et ne cite que des tests qui existent',
            ],
        ],
        'outillage.fournisseurs-externes-derriere-une-interface' => [
            'puce' => 'Vérification de la société',
            'regle' => 'Chaque fournisseur externe (INSEE, INPI, envoi recommandé, annuaire de l\'Ordre, SUPER PDP, antivirus) est derrière une interface, avec une implémentation factice pour les tests et le développement, jamais acceptée en production ; ses clés ne sont jamais dans le dépôt.',
            'tests' => [
                'tests/Feature/Providers/FournisseursExternesServiceProviderTest.php::test_aucun_pilote_factice_n_est_accepte_en_production',
                'tests/Feature/Providers/FournisseursExternesServiceProviderTest.php::test_chaque_fournisseur_suit_son_pilote_et_un_pilote_inconnu_est_refuse',
                'tests/Feature/Providers/FournisseursExternesServiceProviderTest.php::test_la_plateforme_agreee_suit_son_pilote',
            ],
        ],
        'hors.donnees-semees' => [
            'puce' => 'Hors de CLAUDE.md',
            'regle' => 'php artisan migrate:fresh --seed remplit la base de développement par les vraies actions et les fournisseurs factices, toutes les tables et tous les cas sur plus de treize mois, toujours avec les mêmes nombres de lignes, se termine par la vérification de l\'isolation de toute la base, et donne la liste des comptes pour se connecter, chacun avec ce qu\'il faut regarder et un mot de passe tiré au hasard ou celui, commun, de PILIQI_SEMIS_MOT_DE_PASSE ; le planificateur ne lance aucune tâche tant qu\'il dure ; il refuse, sans rien écrire, la production, un fournisseur réel (répertoire Sirene, registre national des entreprises, courrier recommandé, annuaire de l\'Ordre, plateforme agréée, antivirus), une base qui a déjà des sociétés et un mot de passe commun hors de la règle (décisions de l\'éditeur du 13/11/2026 et du 15/11/2026, point 6 du protocole de rigueur).',
            'tests' => [
                'tests/Feature/SemisCompletTest.php::test_le_semis_complet_remplit_toute_la_base_et_tous_les_cas',
                'tests/Feature/Calendrier/PlanificateurTest.php::test_aucune_tache_planifiee_ne_part_pendant_le_semis',
                'tests/Feature/DatabaseSeederTest.php::test_le_semis_est_refuse_en_production_sans_rien_ecrire',
                'tests/Feature/DatabaseSeederTest.php::test_le_semis_est_refuse_avec_un_fournisseur_reel_sans_rien_ecrire',
                'tests/Feature/DatabaseSeederTest.php::test_le_semis_est_refuse_dans_une_base_qui_a_deja_des_societes',
                'tests/Feature/DatabaseSeederTest.php::test_un_mot_de_passe_commun_hors_de_la_regle_est_refuse_sans_rien_ecrire',
                'tests/Feature/DatabaseSeederTest.php::test_le_mot_de_passe_commun_va_a_chaque_compte_sauf_s_il_contient_son_identifiant',
                'tests/Feature/DatabaseSeederTest.php::test_sans_mot_de_passe_commun_chaque_compte_recoit_un_mot_de_passe_tire_au_hasard',
                'tests/Browser/Parcours/DonneesSemeesTest.php › chaque rôle de la liste du semis se connecte et retrouve ses propres données',
                'tests/Feature/Tenancy/VerificationDeLIsolationTest.php::test_deux_societes_justes_ne_donnent_aucun_probleme_et_le_code_0',
            ],
        ],

        // Hors de CLAUDE.md : décisions de Claude de l'onglet « À faire vérifier par un professionnel » (D76) appliquées dans le code, que CLAUDE.md n'écrit pas.
        'hors.version-du-module-fiscal' => [
            'puce' => 'Hors de CLAUDE.md',
            'regle' => 'Le module fiscal porte sa version « majeure.mineure », constante du code (ModuleFiscal) : la majeure change pour toute modification qui touche l\'inaltérabilité, la sécurisation, la conservation ou l\'archivage (chaînage, signature, contenu signé, déclencheurs, clôtures, archives, moteur de base de données), la mineure sinon ; chaque changement s\'inscrit au journal des événements avant l\'enregistrement suivant (JET 250 ou 255), et l\'empreinte de la caisse et des PDF signale toute sortie changée (décisions de Claude T32.5 et T69.4, D76).',
            'tests' => [
                'tests/Feature/CaisseSecurisee/RegistreFiscalTest.php::test_un_changement_de_version_du_module_est_journalise_avant_l_enregistrement',
                'tests/Feature/CaisseSecurisee/EmpreinteDeLaCaisseEtDesPdfTest.php::test_la_caisse_et_les_pdf_rendent_au_caractere_pres_leur_empreinte_d_avant_l_analyse_statique',
            ],
        ],
        'hors.limites-annoncees-a-l-ecran' => [
            'puce' => 'Hors de CLAUDE.md',
            'regle' => 'Les formulaires de devis et de facture disent qu\'un acompte reçu avant la facture ne s\'enregistre pas encore ; la liste et le formulaire des avoirs fournisseur, qu\'un rabais ou une ristourne sans retour de marchandise ne se saisit pas encore (décisions de Claude T50.1, T50.2 et T71.2, D76).',
            'tests' => [
                'tests/Feature/Filament/DevisResourceTest.php::test_les_formulaires_du_devis_et_de_la_facture_disent_qu_un_acompte_ne_s_enregistre_pas_encore',
                'tests/Feature/Filament/AvoirFournisseurResourceTest.php::test_la_liste_et_le_formulaire_disent_qu_une_ristourne_ne_se_saisit_pas_encore',
            ],
        ],
        'hors.antilles-un-seul-territoire' => [
            'puce' => 'Hors de CLAUDE.md',
            'regle' => 'La Guadeloupe et la Martinique forment un seul territoire de TVA : un magasin de l\'une ne livre à l\'autre ni en « Livraison vers un DOM » ni en export, la vente s\'y faisant comme sur place, au taux du magasin ; chaque compte qui voit « Émettre » lit le refus, et la facture reste en brouillon (décisions de Claude T2.2, P41.4 et T66.2, D76).',
            'tests' => [
                'tests/Feature/Facturation/NatureOperationTest.php::test_une_livraison_entre_la_guadeloupe_et_la_martinique_reste_au_taux_du_magasin',
                'tests/Browser/Parcours/AntillesUnSeulTerritoireTest.php › le responsable d’un magasin de la Guadeloupe ne peut pas émettre une livraison vers un DOM à Fort-de-France : l’alerte dit pourquoi et la facture reste en brouillon',
                'tests/Browser/Parcours/AntillesUnSeulTerritoireTest.php › le vendeur d’un magasin de la Guadeloupe ne peut pas émettre sa livraison vers un DOM à Fort-de-France : l’alerte dit pourquoi et la facture reste en brouillon',
                'tests/Browser/Parcours/AntillesUnSeulTerritoireTest.php › l’administrateur autorisé à vendre dans un magasin de la Guadeloupe ne peut pas émettre une livraison vers un DOM à Fort-de-France : l’alerte dit pourquoi et la facture reste en brouillon',
            ],
        ],
        'hors.taux-particuliers-du-territoire' => [
            'puce' => 'Hors de CLAUDE.md',
            'regle' => 'Les taux en vigueur du territoire du magasin se saisissent sans avertissement (10, 13 et 2,1 % en Corse ; 2,1, 1,75 et 1,05 % en Guadeloupe, en Martinique et à La Réunion), tout autre taux est signalé (décisions de Claude T25.1 à T25.6, D76).',
            'tests' => [
                'tests/Unit/TerritoireTvaTest.php::test_les_taux_particuliers_de_la_corse_et_des_departements_d_outre_mer_passent_sans_avertissement',
                'tests/Unit/TerritoireTvaTest.php::test_un_taux_hors_de_ceux_en_vigueur_est_signale',
            ],
        ],
        'hors.franchise-hors-de-france' => [
            'puce' => 'Hors de CLAUDE.md',
            'regle' => 'Un magasin en franchise en base ne vend qu\'en « Vente en France », sa franchise couvrant aussi ses ventes à un client établi hors de France, qui ne portent que la mention de la franchise, sans aucune mention d\'exonération ; ses achats dans l\'Union ne changent pas son régime (décisions de Claude T8.6 et T8.7, D76).',
            'tests' => [
                'tests/Feature/Facturation/NatureOperationTest.php::test_un_magasin_en_franchise_ne_vend_qu_en_france',
                'tests/Feature/Facturation/NatureOperationTest.php::test_une_facture_en_franchise_a_un_client_etranger_ne_porte_que_la_mention_de_franchise',
                'tests/Feature/Facturation/NatureOperationTest.php::test_un_achat_dans_l_union_ne_change_pas_la_franchise_de_la_societe',
            ],
        ],
        'hors.detaxe-outre-mer' => [
            'puce' => 'Hors de CLAUDE.md',
            'regle' => 'La détaxe vaut aussi dans un magasin de la Guadeloupe, de la Martinique ou de La Réunion : le ticket reste au taux du département, et son bordereau se note comme ailleurs (décision de Claude T5.4, D76).',
            'tests' => [
                'tests/Feature/Facturation/BordereauDetaxeTest.php::test_un_ticket_d_un_magasin_de_la_martinique_se_detaxe_au_taux_du_departement',
            ],
        ],
        'graphiques.chiffres-cles-et-catalogue' => [
            'puce' => 'Graphiques du tableau de bord',
            'regle' => 'En haut du tableau de bord, quatre chiffres clés du mois en cours (CA HT net des avoirs et sa variation sur un an, achats HT nets, TVA à payer dite « estimation », restant dû et sa part en retard), puis dix-neuf graphiques à composer, le dernier étant l\'écart des prix d\'achat, chacun calculé depuis les montants enregistrés des documents émis ou validés, additionnés en centimes, chaque opération dans le mois de son magasin, jamais un brouillon ; la comparaison ajoute la même période un an plus tôt ; un exercice décalé compte par exercice ; en franchise en base, pas de TVA à estimer ; une société de services n\'a ni achats, ni marge, ni stock (décision de l\'éditeur du 14/11/2026).',
            'tests' => [
                'tests/Feature/TableauDeBord/SeriesDesGraphiquesTest.php::test_chaque_graphique_compte_les_montants_enregistres_des_documents_emis',
                'tests/Feature/TableauDeBord/SeriesDesGraphiquesTest.php::test_les_chiffres_cles_sont_ceux_du_mois_en_cours',
                'tests/Feature/TableauDeBord/SeriesDesGraphiquesTest.php::test_la_variation_compare_le_meme_mois_un_an_plus_tot',
                'tests/Feature/TableauDeBord/SeriesDesGraphiquesTest.php::test_la_comparaison_ajoute_la_meme_periode_un_an_plus_tot',
                'tests/Feature/TableauDeBord/SeriesDesGraphiquesTest.php::test_un_brouillon_n_est_jamais_compte',
                'tests/Feature/TableauDeBord/SeriesDesGraphiquesTest.php::test_une_vente_a_23_h_30_en_martinique_le_31_janvier_compte_en_janvier',
                'tests/Feature/TableauDeBord/SeriesDesGraphiquesTest.php::test_un_exercice_decale_a_juin_compte_par_exercice',
                'tests/Feature/TableauDeBord/SeriesDesGraphiquesTest.php::test_la_franchise_en_base_n_a_pas_de_tva_a_estimer',
                'tests/Feature/TableauDeBord/SeriesDesGraphiquesTest.php::test_une_societe_de_services_n_a_ni_achats_ni_marge_ni_stock',
                'tests/Feature/TableauDeBord/EcartDesPrixDAchatLectureTest.php::test_une_societe_de_services_n_a_pas_la_carte',
                'tests/Browser/Parcours/GraphiquesDuTableauDeBordTest.php › le propriétaire voit les quatre chiffres et les graphiques par défaut, ajoute la marge, passe un graphique en camembert, en retire un, et retrouve tout après le rechargement',
            ],
        ],
        'graphiques.qui-les-voit' => [
            'puce' => 'Graphiques du tableau de bord',
            'regle' => 'Les graphiques se montrent au propriétaire, à l\'administrateur et au responsable à qui il coche la case, au cabinet lié et à l\'expert-comptable déclaré, jamais à un vendeur ni à un observateur ; un graphique ne compte que les magasins où la personne voit tous ses documents, une phrase grise dit les autres sans les nommer ; le panneau d\'un magasin n\'a ni filtre ni comparaison des magasins ; une adresse directe ne donne rien à qui ne les voit pas (décision de l\'éditeur du 14/11/2026).',
            'tests' => [
                'tests/Feature/TableauDeBord/QuiVoitLesGraphiquesTest.php::test_le_proprietaire_voit_tout_sur_tous_ses_magasins',
                'tests/Feature/TableauDeBord/QuiVoitLesGraphiquesTest.php::test_un_vendeur_ou_un_observateur_ne_les_voit_jamais',
                'tests/Feature/TableauDeBord/QuiVoitLesGraphiquesTest.php::test_l_adresse_directe_ne_donne_aucun_graphique_a_un_vendeur',
                'tests/Feature/TableauDeBord/QuiVoitLesGraphiquesTest.php::test_l_adresse_directe_ne_donne_aucun_graphique_a_un_administrateur_sans_la_case',
                'tests/Feature/TableauDeBord/SeriesDesGraphiquesTest.php::test_un_magasin_ou_l_on_ne_voit_qu_une_partie_des_ventes_sort_du_graphique_sans_etre_nomme',
                'tests/Feature/TableauDeBord/EcartDesPrixDAchatGrilleTest.php::test_la_carte_n_est_montree_ni_a_un_vendeur_ni_a_un_observateur_ni_a_une_societe_de_services_ni_a_un_responsable_sans_la_case',
                'tests/Browser/Parcours/GraphiquesDuTableauDeBordTest.php › un responsable à qui le propriétaire coche les graphiques les voit dans le panneau de son magasin, sans filtre ni comparaison des magasins',
                'tests/Browser/Parcours/GraphiquesDuTableauDeBordTest.php › un vendeur ne voit ni les chiffres clés ni les graphiques, ni la page de la société',
            ],
        ],
        'graphiques.preferences' => [
            'puce' => 'Graphiques du tableau de bord',
            'regle' => 'Les graphiques affichés, leur ordre, leur type et les filtres se retiennent en base, par compte et par écran, dans la société du compte ; une valeur forgée est refusée et rien ne change, une valeur illisible en base reprend le défaut, et le réglage d\'un compte ne touche jamais celui d\'un autre (décision de l\'éditeur du 14/11/2026).',
            'tests' => [
                'tests/Feature/TableauDeBord/PreferencesDesGraphiquesTest.php::test_ajout_retrait_type_ordre_et_filtres_sont_retenus_apres_une_nouvelle_connexion',
                'tests/Feature/TableauDeBord/PreferencesDesGraphiquesTest.php::test_une_valeur_forgee_est_refusee_et_rien_ne_change',
                'tests/Feature/TableauDeBord/PreferencesDesGraphiquesTest.php::test_une_preference_illisible_en_base_reprend_le_defaut',
                'tests/Feature/TableauDeBord/PreferencesDesGraphiquesTest.php::test_le_reglage_d_un_compte_ne_touche_jamais_celui_d_un_autre',
                'tests/Feature/TableauDeBord/EcartDesPrixDAchatGrilleTest.php::test_l_affichage_choisi_est_retenu_en_base_le_mois_choisi_non_et_le_type_ne_le_remet_pas_au_defaut',
                'tests/Browser/Parcours/GraphiquesDuTableauDeBordTest.php › le propriétaire choisit la période, un magasin et la comparaison, classe les meilleurs produits par quantité, déplace deux cartes, lit les chiffres d’une carte, et retrouve tout après le rechargement',
            ],
        ],
        'graphiques.ecart-des-prix-d-achat-catalogue-et-droits' => [
            'puce' => 'Graphiques du tableau de bord',
            'regle' => 'Le dix-neuvième graphique, « Écart des prix d\'achat » (maquette validée par l\'éditeur le 21/11/2026), est le dernier du catalogue, n\'a qu\'un type (barres), ne compare pas les magasins, n\'existe que dans une société « Commerce ou atelier » et ne se montre qu\'à qui voit les achats ; un magasin où la personne ne voit pas les achats sort du calcul, et une phrase grise le dit sans le nommer (décisions de Claude D76, B1, B2 et B4).',
            'tests' => [
                'tests/Feature/TableauDeBord/EcartDesPrixDAchatLectureTest.php::test_un_magasin_ou_l_on_ne_voit_pas_les_achats_sort_du_calcul_sans_etre_nomme',
                'tests/Feature/TableauDeBord/EcartDesPrixDAchatLectureTest.php::test_une_societe_de_services_n_a_pas_la_carte',
                'tests/Feature/TableauDeBord/EcartDesPrixDAchatGrilleTest.php::test_la_phrase_grise_des_magasins_non_comptes_est_sous_le_paragraphe_de_methode_sans_nommer_le_magasin',
                'tests/Feature/TableauDeBord/EcartDesPrixDAchatGrilleTest.php::test_la_carte_n_est_montree_ni_a_un_vendeur_ni_a_un_observateur_ni_a_une_societe_de_services_ni_a_un_responsable_sans_la_case',
                'tests/Browser/Parcours/EcartDesPrixDAchatTest.php › un vendeur, une observatrice, un responsable sans la case et une société de services n’ont ni la carte ni son menu',
            ],
        ],
        'graphiques.ecart-des-prix-d-achat-periode-et-mois' => [
            'puce' => 'Graphiques du tableau de bord',
            'regle' => 'Les douze mois de la carte sont ceux de la période du tableau de bord ; un mois à venir est un mois sans achat, sauf pour un achat qui y est daté ; le mois choisi au départ est le dernier mois de la période qui n\'est pas à venir, il se choisit dans la page sans appeler le serveur (décision de l\'éditeur du 23/11/2026), se garde d\'un affichage à l\'autre et revient à ce défaut quand la période ou le magasin change, et il ne se retient jamais en base (décisions de Claude D76, B3 et B6).',
            'tests' => [
                'tests/Feature/TableauDeBord/EcartDesPrixDAchatGrilleTest.php::test_la_page_ecrit_les_deux_affichages_et_les_douze_mois_une_seule_fois_ce_qui_ne_change_pas_et_aucun_appel_du_serveur_pour_un_mois',
                'tests/Feature/TableauDeBord/EcartDesPrixDAchatGrilleTest.php::test_le_mois_de_depart_et_la_cle_de_la_vue_changent_avec_la_periode_et_le_magasin',
                'tests/Feature/TableauDeBord/EcartDesPrixDAchatGrilleTest.php::test_un_mois_a_venir_est_un_mois_sans_achat_sauf_pour_un_achat_qui_y_est_date',
                'tests/Feature/TableauDeBord/EcartDesPrixDAchatLectureTest.php::test_un_achat_date_d_un_mois_a_venir_compte_dans_l_annee_en_cours_et_pas_dans_les_douze_derniers_mois',
                'tests/Browser/Parcours/EcartDesPrixDAchatTest.php › cliquer sur chacun des douze mois, puis Entrée et Espace, change le mois affiché sans aucune requête : ni la page, ni le serveur, ni la base ne sont appelés, le mois garde le focus et reste annoncé, et la période ou le magasin le remettent au départ',
            ],
        ],
        'graphiques.ecart-des-prix-d-achat-calcul' => [
            'puce' => 'Graphiques du tableau de bord',
            'regle' => 'Pour chaque produit de chaque magasin, chaque achat est comparé au premier achat du mois, ou, sur les 12 mois, au premier achat de la période, en centimes entiers : écart = quantité de l\'achat × (prix − prix de départ), hausses, baisses, achats au même prix cachés, produits sans écart (achetés une seule fois ou toujours au même prix) ; le pourcentage porte le signe de l\'écart, et une base nulle s\'écrit « — » ; la carte rend, texte pour texte, ce que la maquette rend (décision de l\'éditeur du 21/11/2026).',
            'tests' => [
                'tests/Unit/EcartDesPrixDAchatContreLaMaquetteTest.php::test_l_etat_de_depart_est_le_dernier_mois_par_mois',
                'tests/Unit/EcartDesPrixDAchatTest.php::test_le_premier_achat_est_le_premier_de_la_liste_meme_le_meme_jour',
                'tests/Unit/EcartDesPrixDAchatTest.php::test_l_ecart_se_calcule_avec_la_quantite_de_l_achat_compare_jamais_celle_du_depart',
                'tests/Unit/EcartDesPrixDAchatTest.php::test_les_produits_masques_d_un_mois_comptent_ceux_achetes_une_fois_comme_ceux_au_meme_prix',
                'tests/Unit/EcartDesPrixDAchatTest.php::test_un_produit_achete_une_fois_par_mois_n_est_dans_aucun_mois_mais_dans_les_douze_mois',
                'tests/Feature/TableauDeBord/EcartDesPrixDAchatLectureTest.php::test_les_achats_de_la_maquette_donnent_sa_lecture_pour_chacun_des_24_etats',
            ],
        ],
        'graphiques.ecart-des-prix-d-achat-lecture-des-achats' => [
            'puce' => 'Graphiques du tableau de bord',
            'regle' => 'Seules comptent les lignes de factures d\'achat validées, jamais un brouillon, un avoir fournisseur ni un inventaire d\'ouverture ; un achat se range à la date de sa facture, à défaut au jour de sa validation dans le calendrier de son magasin, et un achat d\'avant la période n\'est jamais un prix de départ ; son prix est son coût net (remise de ligne, escompte de facture, HT de ligne écrit) arrondi une seule fois au centime ; ses achats se rangent par jour puis par rang de validation ; le nom du produit est son nom actuel, même archivé, et, avec plusieurs magasins, « nom · magasin » sans jamais mêler les prix de deux magasins (décisions de Claude D76, B3 à B5).',
            'tests' => [
                'tests/Unit/CalculateurLigneTest.php::test_le_cout_net_en_centimes_ne_s_arrondit_qu_une_fois',
                'tests/Unit/CalculateurLigneTest.php::test_le_cout_du_ht_ecrit_en_centimes_ne_s_arrondit_qu_une_fois',
                'tests/Unit/AchatsParProduitTest.php::test_les_achats_d_un_produit_se_rangent_par_jour_puis_par_rang_de_validation',
                'tests/Unit/AchatsParProduitTest.php::test_les_produits_de_deux_magasins_ne_se_melangent_jamais_et_se_rangent_par_identifiant',
                'tests/Feature/TableauDeBord/EcartDesPrixDAchatLectureTest.php::test_un_achat_date_du_31_janvier_et_valide_le_1er_fevrier_compte_en_janvier',
                'tests/Feature/TableauDeBord/EcartDesPrixDAchatLectureTest.php::test_un_achat_sans_date_valide_a_23_h_30_en_martinique_le_31_janvier_compte_en_janvier',
                'tests/Feature/TableauDeBord/EcartDesPrixDAchatLectureTest.php::test_un_achat_d_avant_la_periode_n_est_jamais_le_prix_de_depart',
                'tests/Feature/TableauDeBord/EcartDesPrixDAchatLectureTest.php::test_le_prix_d_un_achat_se_calcule_en_centimes_avec_un_seul_arrondi',
                'tests/Feature/TableauDeBord/EcartDesPrixDAchatLectureTest.php::test_deux_achats_du_meme_jour_se_depart_agent_par_le_rang_de_validation',
                'tests/Feature/TableauDeBord/EcartDesPrixDAchatLectureTest.php::test_une_facture_validee_corrigee_apres_coup_donne_son_prix_corrige',
                'tests/Feature/TableauDeBord/EcartDesPrixDAchatLectureTest.php::test_un_produit_renomme_porte_son_nom_actuel_et_un_produit_archive_reste_nomme',
                'tests/Feature/TableauDeBord/EcartDesPrixDAchatLectureTest.php::test_deux_magasins_ne_melangent_jamais_leurs_prix_et_le_nom_dit_le_magasin',
                'tests/Feature/TableauDeBord/EcartDesPrixDAchatLectureTest.php::test_un_magasin_sans_achat_valide_ne_rend_aucune_ligne',
            ],
        ],
        'graphiques.ecart-des-prix-d-achat-reglage-et-gestes' => [
            'puce' => 'Graphiques du tableau de bord',
            'regle' => 'Le seul réglage retenu de la carte est son affichage, un total par mois ou un seul total pour les 12 mois, par compte et par écran ; une valeur forgée ou un autre graphique sont refusés, et changer le type ne remet pas l\'affichage au défaut ; la carte n\'écrit que l\'affichage choisi : par mois, les douze lectures du mois, que la page montre l\'une après l\'autre sans appeler le serveur (décisions de Claude D76, B6 et B8, et de l\'éditeur du 23/11/2026).',
            'tests' => [
                'tests/Feature/TableauDeBord/EcartDesPrixDAchatGrilleTest.php::test_l_affichage_choisi_est_retenu_en_base_le_mois_choisi_non_et_le_type_ne_le_remet_pas_au_defaut',
                'tests/Feature/TableauDeBord/EcartDesPrixDAchatGrilleTest.php::test_un_geste_forge_est_refuse_et_rien_n_est_ecrit',
                'tests/Feature/TableauDeBord/EcartDesPrixDAchatVolumeDeLaPageTest.php::test_la_page_de_12_000_achats_lit_les_lignes_une_seule_fois_ecrit_les_deux_affichages_et_reste_bornee',
                'tests/Feature/TableauDeBord/EcartDesPrixDAchatGrilleTest.php::test_le_json_des_calculs_ecrit_chaque_classe_une_fois_avec_son_prefixe_et_les_lignes_n_en_donnent_que_le_rang',
                'tests/Unit/EcartDesPrixDAchatVolumeTest.php::test_le_calcul_de_12_000_achats_donne_des_lectures_de_taille_bornee',
                'tests/Browser/Parcours/EcartDesPrixDAchatTest.php › le propriétaire ajoute la carte dans l’espace de la société, la lit comme la maquette, choisit un mois au clic, à Entrée et à Espace, ouvre les liens « Voir… », et retrouve l’affichage, pas le mois, après le rechargement',
            ],
        ],
        'graphiques.ecart-des-prix-d-achat-ecran' => [
            'puce' => 'Graphiques du tableau de bord',
            'regle' => 'La carte s\'écrit comme la maquette : un dessin écrit par le serveur, dont un élément à la position « NaN » n\'est jamais écrit, des textes, classes et nombres identiques au relevé, la lecture de chaque rôle qui la voit, sans débordement et avec le contraste AA en clair comme en sombre (décisions de l\'éditeur du 21/11/2026 et de Claude D76, B7).',
            'tests' => [
                'tests/Feature/TableauDeBord/EcartDesPrixDAchatGrilleTest.php::test_la_page_rendue_avec_les_achats_de_la_maquette_est_le_releve_de_la_maquette_pour_chaque_affichage_et_chaque_mois',
                'tests/Feature/TableauDeBord/EcartDesPrixDAchatGrilleTest.php::test_sans_aucun_achat_la_carte_dit_aucun_achat_et_le_dessin_n_a_aucun_nan',
                'tests/Feature/TableauDeBord/SvgDeLEcartDesPrixDAchatTest.php::test_un_jeu_sans_aucun_ecart_n_ecrit_aucun_nan_et_garde_les_colonnes_et_les_etiquettes',
                'tests/Unit/DessinDeLEcartDesPrixDAchatTest.php::test_l_arbre_est_celui_de_la_maquette_pour_chaque_mois_choisi',
                'tests/Unit/DessinDeLEcartDesPrixDAchatTest.php::test_ce_que_le_choix_d_un_mois_change_est_ce_qui_differe_d_un_etat_a_l_autre_de_la_maquette',
                'tests/Unit/DessinDeLEcartDesPrixDAchatTest.php::test_ecrire_une_seule_colonne_rend_celle_du_dessin_entier_sans_les_graduations',
                'tests/Browser/Parcours/EcartDesPrixDAchatTest.php › la carte, ses tableaux ouverts, ne déborde pas à 1 280, 1 024 et 390 px de large : un tableau large défile dans son cadre, jamais la page',
                'tests/Browser/Balayage/ContrasteDeLaCarteEcartDesPrixDAchatTest.php › la carte « Écart des prix d’achat » se lit en clair et en sombre dans ses deux affichages, ses tableaux ouverts',
            ],
        ],
        'graphiques.ecart-des-prix-d-achat-isolation' => [
            'puce' => 'Graphiques du tableau de bord',
            'regle' => 'La lecture des lignes d\'achat ne se fait qu\'après le contrôle du périmètre du tableau de bord, sur les seuls magasins où la personne voit les achats, filtrée par ces magasins sur chaque table lue et jointe par (magasin, identifiant) ; un achat d\'une autre société ou d\'un magasin hors de la portée ne change aucun nombre (décision de Claude D76, B9).',
            'tests' => [
                'tests/Feature/TableauDeBord/EcartDesPrixDAchatLectureTest.php::test_un_achat_d_une_autre_societe_ne_change_rien_et_un_magasin_hors_du_perimetre_est_refuse',
                'tests/Feature/TableauDeBord/EcartDesPrixDAchatGrilleTest.php::test_les_achats_d_une_autre_societe_ne_changent_aucun_nombre_de_la_page',
                'tests/Feature/TableauDeBord/EcartDesPrixDAchatLectureTest.php::test_la_lecture_des_lignes_est_une_seule_requete_quel_que_soit_le_nombre_de_magasins',
            ],
        ],
        'graphiques.ecart-des-prix-d-achat-semis' => [
            'puce' => 'Protocole de rigueur',
            'regle' => 'Le semis donne à la carte « Écart des prix d\'achat » chacun de ses états et son contraire : trois magasins de plus de Maison Ferrand (l\'Entrepôt, qui porte chaque état mois par mois, l\'Éphémère sans achat validé, le Marché dont l\'unique produit n\'est acheté qu\'une fois), des cas de lecture dans les trois autres, les préférences de la propriétaire, de Camille Laurent et du propriétaire du cabinet, et le cabinet sans consultations d\'achats pour la Boulangerie Duval (règle 6 du protocole de rigueur, décision de Claude D76, B10).',
            'tests' => [
                'tests/Feature/SemisCompletTest.php::test_le_semis_complet_remplit_toute_la_base_et_tous_les_cas',
            ],
        ],
        'comptes.case-des-graphiques' => [
            'puce' => 'Comptes et équipe',
            'regle' => '« Tableau de bord : voir les graphiques », jamais précochée, seul le propriétaire la coche, à un administrateur (sa portée) ou à un responsable (son magasin), qui ne l\'a pas d\'office ; elle ne se coche jamais à un vendeur ni à un observateur, et la base le refuse (décision de l\'éditeur du 14/11/2026).',
            'tests' => [
                'tests/Feature/TableauDeBord/QuiVoitLesGraphiquesTest.php::test_un_administrateur_ne_les_voit_qu_avec_la_case_et_dans_sa_portee',
                'tests/Feature/TableauDeBord/QuiVoitLesGraphiquesTest.php::test_un_responsable_ne_les_voit_qu_avec_la_case_dans_son_magasin',
                'tests/Feature/TableauDeBord/QuiVoitLesGraphiquesTest.php::test_un_vendeur_ou_un_observateur_ne_les_voit_jamais',
                'tests/Feature/Authorization/GardesDesDroitsEnBaseTest.php::test_la_base_refuse_la_case_des_graphiques_a_un_vendeur_ou_a_un_observateur',
                'tests/Browser/Parcours/GraphiquesDuTableauDeBordTest.php › un administrateur à qui le propriétaire coche les graphiques ne voit que les magasins de sa portée',
            ],
        ],
        'cabinets.graphiques-du-client' => [
            'puce' => 'Cabinets d\'expertise comptable',
            'regle' => 'Le cabinet lié (son propriétaire et le collaborateur à qui le client est confié) et l\'expert-comptable déclaré voient les chiffres clés et les graphiques du client, sans case à eux, sur les magasins que le client leur ouvre et selon les consultations qu\'il leur accorde ; rien pour un cabinet qui n\'est plus vérifié ni après la fin du lien (décision de l\'éditeur du 14/11/2026).',
            'tests' => [
                'tests/Feature/TableauDeBord/QuiVoitLesGraphiquesTest.php::test_seul_le_collaborateur_a_qui_le_client_est_confie_voit_ses_graphiques',
                'tests/Feature/TableauDeBord/QuiVoitLesGraphiquesTest.php::test_un_cabinet_a_qui_le_client_retire_les_achats_n_a_aucun_graphique_d_achats',
                'tests/Feature/TableauDeBord/QuiVoitLesGraphiquesTest.php::test_l_expert_comptable_declare_limite_a_un_magasin_ne_voit_que_lui',
                'tests/Feature/TableauDeBord/QuiVoitLesGraphiquesTest.php::test_un_cabinet_non_verifie_ou_dont_le_lien_a_pris_fin_ne_voit_rien',
                'tests/Feature/TableauDeBord/QuiVoitLesGraphiquesTest.php::test_l_adresse_directe_de_la_page_d_un_client_ne_s_ouvre_qu_au_collaborateur_confie',
                'tests/Browser/Parcours/GraphiquesDuTableauDeBordTest.php › le collaborateur à qui le client est confié ouvre la page de ses graphiques depuis la liste des clients',
                'tests/Browser/Parcours/GraphiquesDuTableauDeBordTest.php › le propriétaire du cabinet ouvre les graphiques d’un client depuis sa fiche',
                'tests/Browser/Parcours/GraphiquesDuTableauDeBordTest.php › l’expert-comptable déclaré ouvre « Tableau de bord de la société » depuis son menu',
            ],
        ],
        'produit.lectures-des-graphiques' => [
            'puce' => 'Produit',
            'regle' => 'Les chiffres clés et les graphiques se lisent hors du magasin courant par des requêtes filtrées par magasin, sur les seuls magasins que le périmètre du compte permet pour chaque source (un garde refuse tout autre magasin), jamais un magasin d\'une autre société, une source au plus une fois par page quel que soit le nombre de cartes ou de magasins ; seule la carte « Écart des prix d\'achat » lit, dans les magasins où la personne voit les achats, les lignes des factures d\'achat validées (jour, quantité, coût unitaire net en centimes, nom actuel du produit), par une seule requête filtrée par ces magasins et limitée aux colonnes nommées (décisions de l\'éditeur du 14/11/2026 et du 21/11/2026, D76).',
            'tests' => [
                'tests/Feature/TableauDeBord/SeriesDesGraphiquesTest.php::test_un_magasin_hors_de_la_portee_n_est_jamais_compte',
                'tests/Feature/TableauDeBord/SeriesDesGraphiquesTest.php::test_une_autre_societe_n_est_jamais_comptee',
                'tests/Feature/TableauDeBord/SeriesDesGraphiquesTest.php::test_le_garde_refuse_un_magasin_ou_une_source_hors_du_perimetre',
                'tests/Feature/TableauDeBord/EcartDesPrixDAchatLectureTest.php::test_la_lecture_des_lignes_est_une_seule_requete_quel_que_soit_le_nombre_de_magasins',
                'tests/Feature/TableauDeBord/EcartDesPrixDAchatLectureTest.php::test_un_achat_d_une_autre_societe_ne_change_rien_et_un_magasin_hors_du_perimetre_est_refuse',
                'tests/Feature/Qualite/PlafondsDeRequetesTest.php::test_la_grille_des_graphiques_lit_la_base_autant_de_fois_avec_un_magasin_ou_trois',
                'tests/Feature/Tenancy/IsolationDesSocietesTest.php::test_chaque_modele_de_societe_est_liste_ici',
            ],
        ],
        'produit.lectures-des-fournisseurs-de-la-societe' => [
            'puce' => 'Produit',
            'regle' => 'Les lectures de fournisseurs hors du magasin courant sont filtrées par la société : la page « Fournisseurs » de l\'espace de la société (chaque fournisseur, le magasin et le nom figé de l\'auteur de ses écritures, et, par magasin de la portée de la personne, le nombre et le montant hors taxe des achats validés et des avoirs fournisseur émis et le jour du dernier achat), le graphique des meilleurs fournisseurs (l\'identifiant et le seul nom des fournisseurs de la société que désignent les achats des magasins comptés, sans nom de magasin), la page des charges (le seul nom des fournisseurs non archivés de la société) et la vérification de l\'isolation de la base.',
            'tests' => [
                'tests/Feature/Achats/AchatsChezUnFournisseurTest.php::test_par_magasin_ne_compte_jamais_une_autre_societe',
                'tests/Feature/Achats/AchatsChezUnFournisseurTest.php::test_un_administrateur_ne_lit_que_les_magasins_de_sa_portee',
                'tests/Feature/Societe/FournisseursDeLaSocietePageTest.php::test_le_proprietaire_voit_toutes_les_fiches_de_la_societe_et_jamais_celles_d_une_autre',
                'tests/Feature/Societe/FournisseursDeLaSocietePageTest.php::test_la_colonne_creee_dans_ne_nomme_que_les_magasins_de_la_portee',
                'tests/Feature/Societe/FournisseursDeLaSocietePageTest.php::test_la_phrase_de_la_fiche_ne_nomme_que_les_magasins_de_la_portee',
                'tests/Feature/Societe/FournisseursDeLaSocietePageTest.php::test_la_phrase_de_la_fiche_ne_dit_ni_le_magasin_ni_l_auteur_d_une_ecriture_hors_de_la_portee',
                'tests/Feature/Societe/FournisseursDeLaSocietePageTest.php::test_le_tableau_d_un_administrateur_ne_compte_que_les_magasins_de_sa_portee',
                'tests/Feature/TableauDeBord/SeriesDesGraphiquesTest.php::test_un_fournisseur_de_deux_magasins_n_a_qu_une_barre_sans_nom_de_magasin',
                'tests/Feature/TableauDeBord/SeriesDesGraphiquesTest.php::test_les_noms_des_fournisseurs_ne_sortent_jamais_de_la_societe',
                'tests/Feature/Charges/PagesDesChargesTest.php::test_les_fournisseurs_proposes_sont_ceux_de_la_societe_et_jamais_d_une_autre',
                'tests/Feature/Tenancy/VerificationDeLIsolationTest.php::test_un_compte_qui_verrait_les_fournisseurs_d_une_autre_societe_est_une_fuite_signalee',
                'tests/Feature/Tenancy/VerificationDeLIsolationTest.php::test_les_fournisseurs_d_une_societe_se_lisent_dans_chacun_de_ses_magasins_sans_probleme',
                'tests/Feature/Tenancy/VerificationDeLIsolationTest.php::test_un_fournisseur_d_une_autre_societe_dans_un_achat_est_signale_par_la_base',
                'tests/Feature/Tenancy/VerificationDeLIsolationTest.php::test_un_magasin_d_ecriture_d_une_autre_societe_dans_une_fiche_de_fournisseur_est_signale_par_la_base',
                'tests/Feature/Tenancy/VerificationDeLIsolationTest.php::test_une_cle_simple_d_une_table_d_un_magasin_vers_une_fiche_de_sa_societe_est_signalee',
                'tests/Feature/Tenancy/VerificationDeLIsolationTest.php::test_une_cle_simple_d_une_fiche_de_societe_vers_le_magasin_de_son_ecriture_est_signalee',
                'tests/Feature/Tenancy/VerificationDeLIsolationTest.php::test_un_membre_cite_comme_auteur_d_un_fournisseur_hors_du_magasin_de_son_ecriture_est_signale_par_la_base',
                'tests/Feature/Tenancy/VerificationDeLIsolationTest.php::test_un_membre_cite_comme_auteur_d_une_ligne_d_un_autre_magasin_est_signale_par_la_base',
                'tests/Feature/Tenancy/VerificationDeLIsolationTest.php::test_les_ecritures_d_un_administrateur_devenu_membre_d_un_autre_magasin_faites_avant_son_changement_de_role_ne_sont_pas_signalees',
                'tests/Feature/Tenancy/VerificationDeLIsolationTest.php::test_une_ecriture_d_un_administrateur_devenu_membre_faite_apres_son_changement_de_role_hors_de_son_magasin_est_signalee',
                'tests/Feature/Tenancy/VerificationDeLIsolationTest.php::test_un_produit_dont_la_societe_n_est_pas_celle_de_son_magasin_n_est_signale_qu_une_fois',
            ],
        ],
        'charges.qui-les-voit-et-les-valide' => [
            'puce' => 'Charges et TVA',
            'regle' => 'Le propriétaire voit tout et ne valide que quand aucun comptable ne valide les charges (« validée par le propriétaire ») ; l\'administrateur et le responsable à qui il coche « Charges : ajouter » déposent et saisissent dans leur portée sans jamais valider, le responsable seulement pour son magasin ; le cabinet lié (son propriétaire et le collaborateur confié) et l\'expert-comptable déclaré valident, corrigent, renvoient et ajoutent sous « Charges : voir, ajouter, saisir et valider », accordée par défaut et retirable, une charge qu\'ils ajoutent naissant validée ; jamais un vendeur ni un observateur, ni un cabinet pour ses propres charges (décision de l\'éditeur du 14/11/2026 ; un comptable privé de l\'autorisation ne compte pas, décision de Claude, D76).',
            'tests' => [
                'tests/Feature/Charges/DroitsSurLesChargesTest.php::test_le_proprietaire_sans_comptable_voit_tout_ajoute_et_valide_lui_meme',
                'tests/Feature/Charges/DroitsSurLesChargesTest.php::test_le_proprietaire_dont_le_cabinet_est_lie_ne_valide_pas',
                'tests/Feature/Charges/DroitsSurLesChargesTest.php::test_le_proprietaire_valide_lui_meme_quand_son_cabinet_n_a_plus_les_charges',
                'tests/Feature/Charges/DroitsSurLesChargesTest.php::test_un_administrateur_coche_voit_la_societe_et_ses_magasins_coches_sans_jamais_valider',
                'tests/Feature/Charges/DroitsSurLesChargesTest.php::test_un_administrateur_sans_la_case_n_a_aucun_acces',
                'tests/Feature/Charges/DroitsSurLesChargesTest.php::test_un_responsable_coche_ne_voit_que_les_charges_de_son_magasin',
                'tests/Feature/Charges/DroitsSurLesChargesTest.php::test_un_responsable_sans_la_case_n_a_aucun_acces',
                'tests/Feature/Charges/DroitsSurLesChargesTest.php::test_un_vendeur_n_a_jamais_les_charges',
                'tests/Feature/Charges/DroitsSurLesChargesTest.php::test_le_collaborateur_confie_ajoute_et_valide_et_celui_qui_ne_l_est_pas_rien',
                'tests/Feature/Charges/DroitsSurLesChargesTest.php::test_l_expert_comptable_declare_ajoute_et_valide',
                'tests/Feature/Charges/DroitsSurLesChargesTest.php::test_un_cabinet_d_expertise_comptable_n_a_pas_de_charges',
                'tests/Feature/Charges/PagesDesChargesTest.php::test_le_comptable_du_cabinet_voit_la_page_du_client_valide_renvoie_et_ajoute_une_charge_validee',
                'tests/Feature/Charges/PagesDesChargesTest.php::test_un_cabinet_a_qui_le_client_retire_les_charges_ni_un_collaborateur_non_confie_n_ouvrent_la_page',
                'tests/Feature/Charges/PagesDesChargesTest.php::test_l_expert_comptable_declare_valide_sur_sa_page',
                'tests/Feature/Charges/PagesDesChargesTest.php::test_le_responsable_coche_ajoute_une_charge_de_son_magasin_sans_voir_celles_de_la_societe',
                'tests/Feature/Charges/PagesDesChargesTest.php::test_un_vendeur_et_un_responsable_non_coche_n_ont_pas_la_page',
                'tests/Feature/Charges/PagesDesChargesTest.php::test_l_administrateur_coche_ajoute_sans_valider_et_celui_sans_la_case_n_a_pas_la_page',
                'tests/Feature/Charges/PagesDesChargesTest.php::test_une_autre_societe_ne_voit_jamais_ces_charges',
                'tests/Browser/Parcours/ChargesTest.php › chaque rôle qui voit une page des charges y ajoute une charge avec sa pièce',
                'tests/Browser/Parcours/ChargesTest.php › le collaborateur à qui le client est confié ouvre ses charges depuis la liste des clients, voit la case orange, valide, et la case devient verte',
                'tests/Browser/Parcours/ChargesTest.php › l’expert-comptable déclaré voit « 1 charge à valider » sur « Tableau de bord de la société », ouvre « Charges de la société » et valide',
                'tests/Browser/Parcours/ChargesTest.php › le responsable à qui le propriétaire coche « Charges : ajouter » ajoute un plein de carburant de son magasin, pour un véhicule utilitaire',
                'tests/Browser/Parcours/ChargesTest.php › sans comptable, le propriétaire valide lui-même, supprime une charge, choisit les types habituels, ajoute un type et filtre la liste',
            ],
        ],
        'comptes.case-des-charges' => [
            'puce' => 'Comptes et équipe',
            'regle' => '« Charges : ajouter », jamais précochée, seul le propriétaire la coche, à un administrateur ou à un responsable, jamais à un vendeur ni à un observateur (la base le refuse) ; « Charges : voir, ajouter, saisir et valider » ne se coche jamais à un compte de la société, et la base le refuse (décision de l\'éditeur du 14/11/2026).',
            'tests' => [
                'tests/Feature/Charges/DroitsSurLesChargesTest.php::test_un_vendeur_n_a_jamais_les_charges',
                'tests/Feature/Charges/DroitsSurLesChargesTest.php::test_la_validation_des_charges_ne_se_coche_jamais_a_un_compte_de_la_societe',
            ],
        ],
        'charges.circuit' => [
            'puce' => 'Charges et TVA',
            'regle' => 'Déposée par le client, une charge est « à valider », ou « pièce sans chiffres » sans ses chiffres ; la pièce est obligatoire pour valider ; renvoyée au client avec un mot, elle revient « à valider » quand il la corrige ; validée, elle ne s\'efface jamais, ni sa pièce, et ne change que par une correction avec un motif, comptée et gardée par la base ; avant, qui l\'a déposée ou qui valide la supprime ; une seconde charge du même fournisseur avec le même numéro est refusée, un doublon probable sans numéro se confirme, une TVA au-delà d\'un centime se confirme et se marque ; chaque geste porte son jeton et s\'inscrit au journal d\'audit de la société (décision de l\'éditeur du 14/11/2026).',
            'tests' => [
                'tests/Feature/Charges/GestesSurLesChargesTest.php::test_le_client_depose_une_charge_a_valider_ou_sa_seule_piece',
                'tests/Feature/Charges/GestesSurLesChargesTest.php::test_une_charge_sans_piece_ne_se_valide_pas',
                'tests/Feature/Charges/GestesSurLesChargesTest.php::test_le_comptable_renvoie_la_charge_et_le_client_la_corrige',
                'tests/Feature/Charges/GestesSurLesChargesTest.php::test_le_comptable_qui_ecrit_les_chiffres_d_une_piece_la_valide',
                'tests/Feature/Charges/GestesSurLesChargesTest.php::test_une_charge_validee_ne_se_saisit_plus_et_se_corrige_avec_un_motif',
                'tests/Feature/Charges/GestesSurLesChargesTest.php::test_seuls_qui_l_a_deposee_et_le_comptable_suppriment_une_charge_non_validee',
                'tests/Feature/Charges/GestesSurLesChargesTest.php::test_une_charge_validee_ne_s_efface_jamais',
                'tests/Feature/Charges/GestesSurLesChargesTest.php::test_un_doublon_du_fournisseur_et_du_numero_est_refuse_et_un_doublon_probable_se_confirme',
                'tests/Feature/Charges/GestesSurLesChargesTest.php::test_l_avertissement_dit_les_charges_du_meme_type_deja_saisies_ce_mois',
                'tests/Feature/Charges/GestesSurLesChargesTest.php::test_une_tva_qui_s_ecarte_de_plus_d_un_centime_se_confirme_et_se_marque',
                'tests/Feature/Charges/GestesSurLesChargesTest.php::test_une_demande_repetee_rend_la_meme_charge_et_un_autre_contenu_sous_le_meme_jeton_est_refuse',
                'tests/Feature/Charges/GestesSurLesChargesTest.php::test_chaque_geste_s_inscrit_au_journal_d_audit_de_la_societe',
                'tests/Feature/Charges/GardesDesChargesEnBaseTest.php::test_une_charge_validee_ne_s_efface_ni_ne_s_ecrit_hors_d_une_correction',
                'tests/Feature/Charges/GardesDesChargesEnBaseTest.php::test_avant_sa_validation_une_charge_n_a_aucune_correction',
                'tests/Feature/Charges/GardesDesChargesEnBaseTest.php::test_une_charge_validee_a_sa_piece_et_une_charge_a_valider_ses_chiffres',
                'tests/Feature/Charges/GardesDesChargesEnBaseTest.php::test_une_charge_n_existe_ni_dans_un_cabinet_ni_dans_un_magasin_inconnu_ou_d_une_autre_societe',
                'tests/Feature/Charges/PagesDesChargesTest.php::test_le_proprietaire_ouvre_la_page_et_ajoute_une_charge_avec_sa_piece_a_valider',
                'tests/Feature/Charges/PagesDesChargesTest.php::test_sans_comptable_le_proprietaire_valide_lui_meme_et_la_case_devient_verte',
                'tests/Feature/Charges/PagesDesChargesTest.php::test_l_avertissement_dit_qu_une_charge_de_ce_type_est_deja_saisie_pour_ce_mois',
                'tests/Feature/Charges/PagesDesChargesTest.php::test_le_doublon_probable_demande_une_confirmation_puis_s_enregistre',
                'tests/Feature/Charges/PagesDesChargesTest.php::test_la_piece_se_telecharge_en_piece_jointe',
                'tests/Feature/Charges/PagesDesChargesTest.php::test_ecrire_les_chiffres_et_corriger_ouvrent_leur_fenetre_remplie_des_lignes_de_la_charge',
                'tests/Feature/Charges/AFaireDesChargesTest.php::test_sans_comptable_le_proprietaire_a_ses_charges_a_valider_menant_a_la_liste_filtree',
                'tests/Feature/Charges/AFaireDesChargesTest.php::test_avec_un_cabinet_lie_le_proprietaire_et_l_administrateur_coche_n_ont_que_les_charges_renvoyees',
                'tests/Feature/Charges/AFaireDesChargesTest.php::test_le_responsable_coche_n_a_que_les_charges_renvoyees_de_son_magasin_et_le_responsable_non_coche_rien',
                'tests/Feature/Charges/AFaireDesChargesTest.php::test_la_colonne_charges_du_tableau_de_bord_du_cabinet_ne_compte_que_les_clients_qui_les_lui_accordent',
                'tests/Feature/Charges/AFaireDesChargesTest.php::test_l_expert_comptable_declare_voit_ses_charges_a_valider_sur_sa_page',
                'tests/Feature/Charges/PiecesDesChargesTest.php::test_un_pdf_actif_est_refuse_avant_toute_ecriture_et_son_refus_s_inscrit_au_journal_d_audit',
                'tests/Feature/Charges/PiecesDesChargesTest.php::test_le_refus_d_une_piece_deposee_par_le_cabinet_s_inscrit_au_journal_du_client',
                'tests/Feature/Charges/PiecesDesChargesTest.php::test_une_photo_est_reenregistree_sans_ses_metadonnees_sous_l_extension_de_son_type',
                'tests/Feature/Charges/PiecesDesChargesTest.php::test_une_menace_au_depot_est_refusee_et_previent_le_proprietaire',
                'tests/Feature/Charges/PiecesDesChargesTest.php::test_une_piece_reconnue_plus_tard_comme_une_menace_est_bloquee_gardee_et_ne_se_telecharge_plus',
                'tests/Feature/Charges/ChargesConcurrenceTest.php::test_deux_validations_en_meme_temps_n_en_font_qu_une',
                'tests/Feature/Charges/ChargesConcurrenceTest.php::test_une_suppression_pendant_la_validation_est_refusee_et_la_charge_reste_validee',
                'tests/Feature/Qualite/PlafondsDeRequetesTest.php::test_la_page_des_charges_lit_la_base_autant_de_fois_avec_un_magasin_et_deux_charges_ou_trois_et_vingt',
                'tests/Browser/Parcours/ChargesTest.php › le propriétaire dépose une quittance de loyer avec ses chiffres, voit la case orange, filtre la liste par la case et télécharge la pièce',
                'tests/Browser/Parcours/ChargesTest.php › le propriétaire du cabinet renvoie une pièce au client avec un mot, le propriétaire la voit dans son « À faire » et en réécrit les chiffres',
                'tests/Browser/Parcours/ChargesTest.php › le collaborateur ajoute lui-même une charge, validée aussitôt, à son mois de TVA, puis la corrige avec un motif',
                'tests/Browser/Parcours/ChargesTest.php › l’avertissement de doublon s’affiche dès que le type et le mois sont choisis, et le doublon probable demande une confirmation',
                'tests/Browser/Parcours/ChargesTest.php › le propriétaire du cabinet voit sur son tableau de bord la charge à valider de son client et ouvre ses charges par ce lien',
            ],
        ],
        'charges.propositions-de-tva' => [
            'puce' => 'Charges et TVA',
            'regle' => 'PILIQI propose la TVA déductible (toute la TVA, sauf 0 € pour un véhicule de tourisme, l\'hébergement, le transport de personnes et les cadeaux, 80 % pour le carburant d\'un véhicule de tourisme, 100 % d\'un utilitaire) et le mois de TVA (la pièce pour des biens, le paiement pour des services, sinon la pièce, « à confirmer au paiement ») ; un fournisseur établi hors de France est autoliquidé, sans effet sur la TVA à payer ; le comptable corrige toujours (décisions de Claude, D76).',
            'tests' => [
                'tests/Feature/Charges/TvaDeLaPeriodeTest.php::test_les_propositions_de_tva_deductible_et_de_mois',
                'tests/Feature/Charges/TvaDeLaPeriodeTest.php::test_une_charge_de_services_prend_le_mois_de_son_paiement_et_le_carburant_80_pour_cent',
                'tests/Feature/Charges/TvaDeLaPeriodeTest.php::test_l_autoliquidation_d_un_fournisseur_hors_de_france_est_sans_effet_sur_la_tva_a_payer',
                'tests/Feature/Charges/PagesDesChargesTest.php::test_la_case_du_fournisseur_hors_de_france_recalcule_le_ttc_des_lignes_sur_leur_ht',
                'tests/Browser/Parcours/ChargesTest.php › un administrateur à qui le propriétaire coche « Charges : ajouter » ajoute une charge de toute la société auprès d’un fournisseur établi hors de France, puis filtre par magasin',
            ],
        ],
        'charges.fournisseurs-proposes' => [
            'puce' => 'Charges et TVA',
            'regle' => 'Le fournisseur d\'une charge se saisit en texte libre ou se choisit parmi les fournisseurs non archivés de la société et ceux de ses charges, leur nom seulement, sans créer de fiche.',
            'tests' => [
                'tests/Feature/Charges/PagesDesChargesTest.php::test_les_fournisseurs_proposes_sont_ceux_de_la_societe_et_jamais_d_une_autre',
                'tests/Feature/Charges/PagesDesChargesTest.php::test_le_client_voit_le_mois_et_la_deductible_proposes_et_les_fournisseurs_de_la_societe',
            ],
        ],
        'charges.tva-reelle-et-estimee' => [
            'puce' => 'Charges et TVA',
            'regle' => 'La TVA à payer d\'un mois est réelle (collectée des ventes nettes des avoirs et de l\'autoliquidation des charges validées, moins la déductible des achats et des charges validées) et estimée (avec aussi les charges à valider), en centimes additionnés dans le code, jamais une autre société, aucune en franchise en base ; le tableau de bord la montre, avec l\'estimation, à qui voit les charges, et dit « sans les charges » aux autres (décision de l\'éditeur du 14/11/2026).',
            'tests' => [
                'tests/Feature/Charges/TvaDeLaPeriodeTest.php::test_la_tva_de_la_periode_compte_les_charges_validees_et_estime_avec_celles_a_valider',
                'tests/Feature/Charges/TvaDeLaPeriodeTest.php::test_une_societe_en_franchise_n_a_pas_de_tva',
                'tests/Feature/Charges/TvaDeLaPeriodeTest.php::test_le_tableau_de_bord_montre_la_tva_reelle_et_son_estimation_pour_qui_voit_les_charges',
                'tests/Browser/Parcours/ChargesTest.php › le tableau de bord de la société montre la TVA à payer réelle, avec les charges validées, et l’estimation avec les charges à valider',
            ],
        ],
        // TVA27 : fin du réel simplifié, régime obligatoire, seuil du trimestriel, crédit de TVA reporté (choix K2 du 15/11/2026, maquette « Message TVA avant PILIQI » approuvée le 18/11/2026).
        'tva.regimes-sans-le-simplifie' => [
            'puce' => 'Société et établissements',
            'regle' => 'Le régime de TVA de la société est le réel normal, à déclaration mensuelle ou trimestrielle (CA3), ou la franchise en base : le régime simplifié, supprimé le 1er janvier 2027 (loi n° 2025-127 du 14/02/2025, art. 38), n\'existe plus dans PILIQI, sans transition (décision de Claude, D76) ; l\'aide du champ dit le choix entre le mensuel et le trimestriel.',
            'tests' => [
                'tests/Feature/Societe/ParametresFiscauxSocieteTest.php::test_le_regime_simplifie_n_existe_plus_et_le_regime_ne_redevient_jamais_vide',
                'tests/Feature/SemisCompletTest.php::test_le_semis_complet_remplit_toute_la_base_et_tous_les_cas',
            ],
        ],
        'tva.regime-obligatoire' => [
            'puce' => 'Société et établissements',
            'regle' => 'Tant que le régime de TVA n\'est pas choisi, PILIQI refuse toute opération commerciale réelle (ticket, facture, avoir, encaissement, devis numéroté), la base aussi, avec un message selon le rôle ; l\'« À faire » de la société et de chaque magasin et la liste d\'étapes du propriétaire le demandent, jamais dans une société en lecture seule ; une fois choisi, il ne redevient jamais vide (décision de Claude, D76).',
            'tests' => [
                'tests/Feature/Societe/RegimeDeTvaObligatoireTest.php::test_sans_regime_chaque_operation_commerciale_reelle_est_refusee',
                'tests/Feature/Societe/RegimeDeTvaObligatoireTest.php::test_le_refus_dit_de_choisir_le_regime_a_qui_le_regle_et_de_le_demander_aux_autres',
                'tests/Feature/Societe/RegimeDeTvaObligatoireTest.php::test_la_base_refuse_une_vente_un_encaissement_ou_un_devis_numerote_sans_regime',
                'tests/Feature/Societe/RegimeDeTvaObligatoireTest.php::test_l_a_faire_de_la_societe_et_du_magasin_demandent_le_regime',
                'tests/Feature/Societe/RegimeDeTvaObligatoireTest.php::test_la_liste_d_etapes_demande_le_regime_avant_le_premier_magasin',
                'tests/Feature/Societe/RegimeDeTvaObligatoireTest.php::test_une_societe_en_lecture_seule_ne_demande_ni_le_regime_ni_le_credit',
                'tests/Feature/SemisCompletTest.php::test_le_semis_complet_remplit_toute_la_base_et_tous_les_cas',
            ],
        ],
        'tva.seuil-du-trimestriel' => [
            'puce' => 'Société et établissements',
            'regle' => 'Au trimestriel, un chiffre d\'affaires HT de l\'année civile, tous les magasins, ventes nettes des avoirs, au-delà de 1 100 000,00 € (pas tout juste) le dit une fois par année dans l\'« À faire » de l\'espace de la société, au propriétaire et à l\'administrateur qui gère les paramètres de la société, sans aucun montant, jusqu\'à « C\'est vérifié », inscrit au journal d\'audit ; jamais au mensuel ; rien ne se bloque.',
            'tests' => [
                'tests/Feature/Societe/SeuilDuTrimestrielTest.php::test_le_seuil_tout_juste_n_avertit_pas_et_un_centime_de_plus_avertit',
                'tests/Feature/Societe/SeuilDuTrimestrielTest.php::test_au_mensuel_ou_en_franchise_jamais_d_avertissement',
                'tests/Feature/Societe/SeuilDuTrimestrielTest.php::test_la_ligne_se_montre_au_proprietaire_et_a_l_administrateur_qui_regle_la_fiscalite',
                'tests/Feature/Societe/SeuilDuTrimestrielTest.php::test_c_est_verifie_s_inscrit_au_journal_d_audit_une_fois_par_annee',
                'tests/Browser/Parcours/CreditDeTvaTest.php › le propriétaire d’une société au trimestriel dont le chiffre d’affaires de l’année dépasse 1 100 000 € lit la ligne de son « À faire » et dit « C’est vérifié »',
                'tests/Feature/SemisCompletTest.php::test_le_semis_complet_remplit_toute_la_base_et_tous_les_cas',
            ],
        ],
        'charges.report-du-credit-de-tva' => [
            'puce' => 'Charges et TVA',
            'regle' => 'Au réel normal, pour chaque période (le mois, ou le trimestre civil, ses trois mois additionnés), la TVA de la période moins le crédit reporté de la période d\'avant est la TVA à payer, ou le crédit à reporter ; la réelle et l\'estimation ont chacune leur chaîne, en centimes ; la chaîne part de la période de l\'arrivée de la société, quelle que soit la période affichée, et ne se montre que sur une TVA qui compte toute la société ; au trimestriel, le trimestre d\'un mois compte toujours ses trois mois, quel que soit le mois choisi ou la fin de la période affichée ; la période déclarée qui sert de point de départ n\'a ni crédit reporté ni TVA à payer connus ; les remboursements demandés n\'y sont pas.',
            'tests' => [
                'tests/Unit/ReportDuCreditDeTvaTest.php::test_la_chaine_mensuelle_de_la_maquette',
                'tests/Unit/ReportDuCreditDeTvaTest.php::test_un_credit_de_depart_de_1_250_euros_entre_dans_la_chaine_a_la_periode_qui_suit_sa_declaration',
                'tests/Unit/ReportDuCreditDeTvaTest.php::test_aucun_credit_declare_remet_la_chaine_a_zero',
                'tests/Unit/ReportDuCreditDeTvaTest.php::test_la_chaine_trimestrielle_additionne_les_trois_mois_avant_le_report',
                'tests/Unit/ReportDuCreditDeTvaTest.php::test_l_estimation_a_sa_propre_chaine',
                'tests/Unit/ReportDuCreditDeTvaTest.php::test_les_charges_a_valider_de_la_periode_declaree_ne_changent_pas_son_resultat',
                'tests/Feature/Charges/EtatDesChargesTest.php::test_l_etat_porte_le_report_du_credit_de_tva_comme_la_page',
                'tests/Feature/Charges/EtatDesChargesTest.php::test_au_trimestriel_le_trimestre_est_le_meme_quel_que_soit_le_mois_choisi',
                'tests/Feature/Charges/EtatDesChargesTest.php::test_l_etat_d_un_exercice_qui_finit_en_aout_ne_coupe_pas_le_trimestre',
                'tests/Feature/TableauDeBord/SeriesDesGraphiquesTest.php::test_la_periode_declaree_n_a_ni_credit_reporte_ni_tva_a_payer_connus',
                'tests/Unit/ReportDuCreditDeTvaTest.php::test_une_declaration_d_avant_l_arrivee_ne_sert_pas_de_point_de_depart',
                'tests/Feature/TableauDeBord/SeriesDesGraphiquesTest.php::test_chaque_graphique_compte_les_montants_enregistres_des_documents_emis',
                'tests/Feature/TableauDeBord/SeriesDesGraphiquesTest.php::test_les_chiffres_cles_sont_ceux_du_mois_en_cours',
                'tests/Feature/Charges/TvaDeLaPeriodeTest.php::test_le_tableau_de_bord_montre_la_tva_reelle_et_son_estimation_pour_qui_voit_les_charges',
                'tests/Feature/Charges/EcransDuCreditDeTvaTest.php::test_le_tableau_de_bord_de_la_societe_montre_le_message_et_la_carte_de_la_tva_reportee',
                'tests/Browser/Parcours/CreditDeTvaTest.php › « Voir les chiffres » du graphique de la TVA donne le crédit reporté et le crédit à reporter de chaque mois, sans crédit reporté pour le mois déclaré ; le crédit se dessine sous le zéro et la TVA du mois en pointillés',
                'tests/Browser/Parcours/CreditDeTvaTest.php › les pastilles de la carte de la TVA passent à la ligne sans rien couper, le montant du crédit à reporter d’un seul tenant, à 1 024, 1 280 et 1 440 px, en clair et en sombre',
                'tests/Feature/SemisCompletTest.php::test_le_semis_complet_remplit_toute_la_base_et_tous_les_cas',
            ],
        ],
        'charges.credit-de-tva-de-depart' => [
            'puce' => 'Charges et TVA',
            'regle' => 'La société indique le crédit de TVA d\'une de ses déclarations déposées, d\'une période de son choix depuis celle de son arrivée, une fois terminée, négatif pour un crédit, 0 € sans crédit, jamais positif ; la plus récente sert de point de départ ; le propriétaire et le comptable qui a « Charges : voir, ajouter, saisir et valider » l\'indiquent, jamais un autre compte ; le comptable le confirme ou le corrige avec un motif, ce qu\'il saisit naît vérifié ; « à vérifier par votre comptable » ou « non vérifié par un comptable » sinon ; chaque geste porte son jeton et s\'inscrit au journal d\'audit, une déclaration ne s\'efface jamais ; le message, le bloc de la page des charges, l\'étape et les « À faire » le disent, le montant seulement à qui peut l\'indiquer ou voit la TVA de toute la société, le comptable lisant des phrases qui lui sont adressées ; rien ne se bloque ; rien ne se demande à une société révoquée ou close, ni à une société membre d\'un assujetti unique, qui n\'a pas de crédit (le groupe déclare pour elle).',
            'tests' => [
                'tests/Feature/Charges/CreditDeTvaTest.php::test_le_proprietaire_sans_comptable_indique_un_credit_non_verifie_qui_passe_a_verifier_quand_un_comptable_arrive',
                'tests/Feature/Charges/CreditDeTvaTest.php::test_un_solde_positif_est_refuse_avec_son_message',
                'tests/Unit/ReportDuCreditDeTvaTest.php::test_le_mois_d_une_declaration_s_elide_devant_une_voyelle',
                'tests/Feature/Charges/CreditDeTvaTest.php::test_aucun_credit_se_declare_a_zero_euro',
                'tests/Feature/Charges/CreditDeTvaTest.php::test_une_periode_d_avant_l_arrivee_pas_encore_terminee_ou_deja_indiquee_est_refusee',
                'tests/Feature/Charges/CreditDeTvaTest.php::test_le_cabinet_confirme_ou_corrige_avec_un_motif_et_le_proprietaire_qui_change_le_repasse_a_verifier',
                'tests/Feature/Charges/CreditDeTvaTest.php::test_le_credit_saisi_par_l_expert_comptable_declare_nait_verifie',
                'tests/Feature/Charges/CreditDeTvaTest.php::test_ni_un_administrateur_ni_un_responsable_ni_un_vendeur_ni_un_observateur_ne_touchent_au_credit',
                'tests/Feature/Charges/CreditDeTvaTest.php::test_une_demande_repetee_rend_le_credit_deja_enregistre_sans_doublon',
                'tests/Feature/Charges/CreditDeTvaTest.php::test_hors_du_reel_normal_ou_dans_une_societe_revoquee_rien_ne_se_declare',
                'tests/Feature/Charges/CreditDeTvaTest.php::test_la_base_garde_chaque_declaration',
                'tests/Feature/Charges/EcransDuCreditDeTvaTest.php::test_le_proprietaire_indique_puis_modifie_son_credit_depuis_la_page_des_charges',
                'tests/Feature/Charges/EcransDuCreditDeTvaTest.php::test_un_solde_positif_ou_illisible_est_refuse_a_l_ecran',
                'tests/Feature/Charges/EcransDuCreditDeTvaTest.php::test_avant_la_fin_de_la_premiere_periode_le_bouton_est_grise_avec_sa_date',
                'tests/Feature/Charges/EcransDuCreditDeTvaTest.php::test_le_cabinet_lit_le_credit_a_verifier_le_confirme_puis_le_corrige_depuis_la_page_du_client',
                'tests/Feature/Charges/EcransDuCreditDeTvaTest.php::test_l_expert_comptable_declare_lit_le_credit_de_depart_a_verifier_sur_sa_page',
                'tests/Feature/Charges/EcransDuCreditDeTvaTest.php::test_seuls_le_proprietaire_et_le_comptable_changent_le_credit_et_le_magasin_n_a_ni_bloc_ni_report',
                'tests/Feature/Charges/EcransDuCreditDeTvaTest.php::test_le_comptable_a_le_lien_du_credit_sous_le_graphique_de_la_tva',
                'tests/Feature/Charges/EcransDuCreditDeTvaTest.php::test_l_administrateur_qui_voit_la_carte_de_la_tva_lit_le_message_sans_montant',
                'tests/Feature/Charges/EcransDuCreditDeTvaTest.php::test_le_comptable_lit_les_phrases_qui_lui_sont_adressees_avant_toute_declaration',
                'tests/Feature/Charges/EcransDuCreditDeTvaTest.php::test_le_conseil_du_bloc_ne_se_repete_pas_et_s_adresse_a_qui_le_lit',
                'tests/Feature/Charges/CreditDeTvaTest.php::test_une_societe_membre_d_un_assujetti_unique_n_a_pas_de_credit_de_tva',
                'tests/Feature/Societe/RegimeDeTvaObligatoireTest.php::test_une_societe_en_lecture_seule_ne_demande_ni_le_regime_ni_le_credit',
                'tests/Feature/Societe/JournalAuditResourceTest.php::test_les_entrees_du_credit_de_tva_et_des_charges_nomment_leur_objet',
                'tests/Browser/Parcours/CreditDeTvaTest.php › le propriétaire suit le message du tableau de bord, indique son crédit de TVA de mars et le lit à vérifier par son comptable',
                'tests/Browser/Parcours/CreditDeTvaTest.php › le collaborateur du cabinet lit le crédit de départ à vérifier sur son tableau de bord, le confirme depuis la page des charges du client, puis le corrige avec un motif',
                'tests/Browser/Parcours/CreditDeTvaTest.php › avant la fin de son premier mois, le propriétaire lit la TVA déjà calculée, en attente de sa déclaration, et le bouton grisé avec sa date',
                'tests/Browser/Parcours/CreditDeTvaTest.php › sous le graphique de la TVA, le propriétaire suit « Indiquer ou voir le crédit de TVA » et modifie son crédit vérifié, qui repasse « à vérifier » par son comptable',
                'tests/Browser/Parcours/CreditDeTvaTest.php › l’expert-comptable déclaré lit « Crédit de TVA de départ à vérifier » sur « Tableau de bord de la société » et le confirme depuis « Charges de la société »',
                'tests/Browser/Parcours/CreditDeTvaTest.php › sous le graphique de la TVA de son client, le collaborateur confié suit « Indiquer ou voir le crédit de TVA » jusqu’au bloc du crédit de la page des charges du client',
                'tests/Browser/Parcours/CreditDeTvaTest.php › sur « Tableau de bord de la société », l’expert-comptable déclaré suit « Indiquer ou voir le crédit de TVA » jusqu’au bloc du crédit de « Charges de la société »',
                'tests/Browser/Parcours/CreditDeTvaTest.php › le message de la TVA se lit en clair et en sombre quand le crédit est à vérifier, vérifié, ou que le régime reste à choisir',
                'tests/Feature/SemisCompletTest.php::test_le_semis_complet_remplit_toute_la_base_et_tous_les_cas',
            ],
        ],
        'charges.franchise-sans-tva' => [
            'puce' => 'Charges et TVA',
            'regle' => 'En franchise en base, aucune TVA ne s\'affiche, pas même zéro : ni carte, ni graphique, ni TVA de la page des charges, ni message, ni bloc du crédit ; l\'état des charges le dit ; avant le choix du régime, la page des charges demande de le choisir (décisions de l\'éditeur du 18/11/2026).',
            'tests' => [
                'tests/Feature/TableauDeBord/SeriesDesGraphiquesTest.php::test_la_franchise_en_base_n_a_pas_de_tva_a_estimer',
                'tests/Feature/Charges/EcransDuCreditDeTvaTest.php::test_en_franchise_ou_sans_regime_la_page_ne_montre_ni_tva_ni_bloc',
                'tests/Feature/Charges/EtatDesChargesTest.php::test_sans_tva_en_franchise_en_base_le_pdf_dit_non_applicable',
                'tests/Feature/Charges/TvaDeLaPeriodeTest.php::test_une_societe_en_franchise_n_a_pas_de_tva',
            ],
        ],
        'produit.lectures-du-credit-de-tva' => [
            'puce' => 'Produit',
            'regle' => 'Les déclarations du crédit de TVA se lisent par leur société, limitées aux colonnes nommées : pour le cabinet, celles d\'un client lié qui lui accorde les charges, sur la page des charges et la page « Graphiques » du client, et, au tableau de bord du cabinet, avec le type d\'activité, le régime, l\'appartenance à un assujetti unique et la date d\'arrivée du client, le seul fait que la plus récente attend sa vérification ; jamais celles d\'une autre société.',
            'tests' => [
                'tests/Feature/Cabinets/TableauDeBordDuCabinetTest.php::test_la_lecture_ne_rend_que_les_colonnes_permises',
                'tests/Feature/Charges/CreditDeTvaTest.php::test_le_credit_d_une_autre_societe_ne_se_lit_ni_ne_se_change',
                'tests/Feature/Charges/EcransDuCreditDeTvaTest.php::test_les_pages_d_un_client_du_cabinet_ne_lisent_le_credit_que_par_ses_colonnes_nommees',
            ],
        ],
        // Copie de démonstration (lot DEMO-COPIE-2, décision de l'éditeur du 15/11/2026 et choix A du 16/11/2026).
        'demonstration.copie-par-societe' => [
            'puce' => 'Copie de démonstration',
            'regle' => 'Le propriétaire d\'une société, cabinet compris, avant comme après la validation, son adresse de connexion confirmée, crée une seule copie à la fois de la base modèle de son type, sans choix ; tout autre compte est refusé ; une demande répétée ne crée qu\'une copie.',
            'tests' => [
                'tests/Feature/Demonstration/QuiDemandeTest.php::test_le_proprietaire_d_une_societe_cree_la_demonstration_de_son_type_sans_choix',
                'tests/Feature/Demonstration/QuiDemandeTest.php::test_le_proprietaire_d_un_cabinet_cree_la_demonstration_d_un_cabinet',
                'tests/Feature/Demonstration/QuiDemandeTest.php::test_tout_autre_compte_est_refuse_sans_rien_ecrire_ni_rien_envoyer',
                'tests/Feature/Demonstration/AdresseConfirmeeTest.php::test_sans_adresse_confirmee_le_bouton_est_inactif_et_l_action_forgee_est_refusee_sans_rien_envoyer',
                'tests/Feature/Demonstration/UneSeuleCopieTest.php::test_la_base_refuse_une_seconde_demonstration_en_cours_pour_la_meme_societe',
                'tests/Feature/Demonstration/UneSeuleCopieConcurrenceTest.php::test_deux_demandes_au_meme_instant_donnent_une_seule_copie',
                'tests/Feature/Demonstration/CopieParModeleTest.php::test_une_copie_se_fait_depuis_le_modele_de_son_type_sous_un_nom_tire_au_hasard_et_le_modele_reste_intact',
                'tests/Feature/Demonstration/CopieParModeleTest.php::test_une_demande_repetee_ne_cree_qu_une_copie',
                'tests/Feature/Demonstration/CopieDesFichiersDuModeleTest.php::test_les_fichiers_du_modele_se_recopient_avec_leur_contenu_leurs_droits_et_leurs_sous_dossiers',
                'tests/Feature/Demonstration/CopieDesFichiersDuModeleTest.php::test_sans_cp_la_copie_se_fait_en_php_avec_les_memes_fichiers',
                'tests/Feature/Demonstration/CopieDesFichiersDuModeleTest.php::test_la_copie_ne_demande_aucun_programme_au_systeme',
                'tests/Feature/Demonstration/CopieDesFichiersDuModeleTest.php::test_un_modele_sans_dossier_donne_une_copie_vide',
                'tests/Feature/Demonstration/CopieDesFichiersDuModeleTest.php::test_un_lien_symbolique_dans_le_modele_est_refuse_avant_toute_copie',
                'tests/Feature/Demonstration/DemandesDeLaSocieteTest.php::test_le_proprietaire_d_une_autre_societe_ne_voit_ni_ne_touche_la_demonstration',
            ],
        ],
        'demonstration.sites-separes-et-cles-propres' => [
            'puce' => 'Copie de démonstration',
            'regle' => 'Le site réel et le site de démonstration ne lisent jamais la base de l\'autre ; seuls passent des messages signés et l\'état général signé ; chaque site refuse au démarrage les réglages de l\'autre ; la démonstration a ses propres clés de caisse et d\'audit, marque son registre (JET 100 et 105), et le site réel signale tout enregistrement d\'une copie.',
            'tests' => [
                'tests/Feature/Demonstration/SiteDePiliqiTest.php::test_le_site_reel_est_le_site_par_defaut_et_une_valeur_inconnue_empeche_de_demarrer',
                'tests/Feature/Demonstration/SiteDePiliqiTest.php::test_le_nom_de_la_commande_est_le_premier_mot_qui_n_est_pas_une_option',
                'tests/Feature/Demonstration/SiteDePiliqiTest.php::test_la_commande_qui_epingle_la_cle_d_audit_demarre_avant_qu_elle_le_soit_quelle_que_soit_la_place_de_env',
                'tests/Feature/Demonstration/SiteDePiliqiTest.php::test_les_commandes_de_la_construction_du_paquet_demarrent_sans_la_garde_avec_des_options_avant_leur_nom',
                'tests/Feature/Demonstration/SiteDePiliqiTest.php::test_les_commandes_qui_preparent_le_env_demarrent_avant_la_base_sentinelle',
                'tests/Feature/Demonstration/SiteDePiliqiTest.php::test_la_base_porte_la_marque_du_site_qui_l_a_creee_et_chaque_site_refuse_celle_de_l_autre',
                'tests/Feature/Demonstration/BasesSepareesTest.php::test_une_visite_ne_lit_que_le_registre_et_la_base_de_sa_copie',
                'tests/Feature/Demonstration/BasesSepareesDuSiteReelTest.php::test_les_requetes_du_site_reel_ne_vont_qu_a_sa_base',
                'tests/Feature/Demonstration/MessagesSignesTest.php::test_une_signature_fausse_ou_d_une_autre_cle_est_refusee',
                'tests/Feature/Demonstration/MessagesSignesTest.php::test_un_message_hors_de_ses_bornes_est_refuse_avec_sa_cause_sans_rien_creer',
                'tests/Feature/Demonstration/ClesDeLaDemonstrationTest.php::test_une_copie_marque_son_registre_et_son_emetteur_et_entre_en_mode_d_entrainement',
                'tests/Feature/Demonstration/ClesDeLaDemonstrationTest.php::test_le_registre_d_une_copie_ne_se_verifie_pas_avec_une_autre_cle_que_celle_de_la_demonstration',
                'tests/Feature/Demonstration/VerificateurDuSiteReelTest.php::test_un_enregistrement_d_une_copie_dans_une_base_reelle_est_signale',
                'tests/Feature/Demonstration/SiteDePiliqiTest.php::test_en_production_le_site_de_demonstration_refuse_l_antivirus_factice',
                'tests/Feature/Demonstration/SiteDePiliqiTest.php::test_le_site_de_demonstration_refuse_de_lancer_une_commande_sur_une_base_sentinelle_qui_a_une_table',
            ],
        ],
        'demonstration.lien-renouvelable' => [
            'puce' => 'Copie de démonstration',
            'regle' => 'Un seul lien par société, de 256 bits, dont le site réel ne garde que l\'empreinte, affiché une seule fois et envoyé à l\'adresse de connexion confirmée ; son renouvellement coupe l\'ancien lien et toutes les visites dès que le site de démonstration l\'a reçu ; le bouton entre par un billet signé d\'une minute.',
            'tests' => [
                'tests/Feature/Demonstration/LienDeLaDemonstrationTest.php::test_le_lien_a_256_bits_en_base64url_et_la_base_ne_garde_que_son_empreinte',
                'tests/Feature/Demonstration/LienDeLaDemonstrationTest.php::test_la_carte_rend_le_lien_dans_la_seule_reponse_du_geste_sans_cache_et_jamais_dans_son_instantane',
                'tests/Feature/Demonstration/EnvoiDuLienTest.php::test_l_e_mail_part_a_l_adresse_de_connexion_confirmee_sans_l_identifiant_avec_le_repere_et_la_phrase_du_secret',
                'tests/Feature/Demonstration/RenouvellementTest.php::test_le_renouvellement_change_l_empreinte_et_la_generation_sans_changer_la_fin_et_attend_l_accuse',
                'tests/Feature/Demonstration/MessagesSignesTest.php::test_renouveler_le_lien_retire_l_ancien_lien_et_toutes_les_visites_et_repond_la_generation',
                'tests/Feature/Demonstration/EntreeParLeLienTest.php::test_le_lien_pose_un_temoin_de_la_copie_puis_mene_au_choix_du_compte',
                'tests/Feature/Demonstration/EntreeParLeLienTest.php::test_le_billet_du_bouton_ouvre_la_copie_une_seule_fois_et_depuis_la_seule_page_du_site_reel',
                'tests/Feature/Demonstration/BilletEtPolitiqueDeContenuTest.php::test_la_page_du_billet_porte_sa_politique_et_son_formulaire_vers_le_site_de_demonstration',
                'tests/Browser/Parcours/MaDemonstrationTest.php › le billet du bouton part vers le site de démonstration avec l’origine du site réel',
                'tests/Feature/Demonstration/MessagesSignesTest.php::test_le_lien_et_le_billet_d_une_copie_tout_juste_demandee_menent_a_la_page_d_attente_avant_le_travail_de_creation',
                'tests/Feature/Demonstration/EntreeParLeLienTest.php::test_un_lien_faux_attend_la_duree_reglee_et_seul_un_lien_valable_repond_sans_attendre',
            ],
        ],
        'demonstration.trente-jours' => [
            'puce' => 'Copie de démonstration',
            'regle' => 'Une copie vit 30 jours au calendrier de Paris, puis se termine ; la validation de la société ne la touche pas ; une société close ou révoquée perd sa copie aussitôt.',
            'tests' => [
                'tests/Feature/Demonstration/TrenteJoursTest.php::test_la_copie_vit_trente_jours_au_calendrier_de_paris_puis_se_termine_tout_juste',
                'tests/Feature/Demonstration/TrenteJoursTest.php::test_la_validation_de_la_societe_ne_touche_pas_la_copie',
                'tests/Feature/Demonstration/AdresseConfirmeeTest.php::test_la_cloture_la_revocation_et_un_nouveau_proprietaire_suppriment_la_copie',
            ],
        ],
        'demonstration.archive-avant-suppression' => [
            'puce' => 'Copie de démonstration',
            'regle' => 'Avant toute suppression ou remise à zéro d\'une copie, l\'archive signée de sa caisse est faite, relue, puis gardée six ans hors de toute base ; une archive qui échoue arrête la suppression.',
            'tests' => [
                'tests/Feature/Demonstration/ArchiveAvantSuppressionTest.php::test_le_message_supprimer_archive_la_caisse_relit_l_archive_puis_supprime_la_base',
                'tests/Feature/Demonstration/ArchiveAvantSuppressionTest.php::test_recommencer_archive_puis_refait_la_copie_avec_la_meme_reference_le_meme_lien_et_la_meme_fin',
                'tests/Feature/Demonstration/ArchiveAvantSuppressionTest.php::test_une_archive_qui_echoue_arrete_la_suppression_et_l_etat_publie_le_dit',
                'tests/Feature/Demonstration/ArchiveAvantSuppressionTest.php::test_les_archives_de_six_ans_s_effacent_et_pas_celles_d_avant',
                'tests/Feature/Demonstration/ArchiveAvantSuppressionTest.php::test_une_remise_a_zero_dont_l_archive_echoue_garde_sa_base_jusqu_a_ce_que_sa_reprise_l_archive',
                'tests/Feature/Demonstration/ArchiveAvantSuppressionTest.php::test_la_preparation_ne_supprime_jamais_une_base_qui_existait_avant_elle',
            ],
        ],
        'demonstration.identite-fictive' => [
            'puce' => 'Copie de démonstration',
            'regle' => 'Une copie ne porte jamais le nom, le SIREN ni aucune donnée de la vraie société ; le répertoire Sirene factice du site de démonstration ne connaît que les SIREN fictifs du semis.',
            'tests' => [
                'tests/Feature/Demonstration/RepertoireSireneDeLaDemonstrationTest.php::test_seuls_les_siren_fictifs_du_semis_et_leurs_etablissements_sont_connus',
                'tests/Feature/Demonstration/RepertoireSireneDeLaDemonstrationTest.php::test_chaque_siren_du_semis_est_connu_du_repertoire_du_site_de_demonstration',
                'tests/Feature/Demonstration/MessagesSignesTest.php::test_un_message_creer_signe_par_la_bonne_cle_cree_la_copie_et_repete_n_en_cree_pas_une_seconde',
            ],
        ],
        'demonstration.un-seul-type' => [
            'puce' => 'Copie de démonstration',
            'regle' => 'Chaque base modèle ne contient que les sociétés de son type (Maison Ferrand seule, Conseil Vasseur seule, le cabinet Martin et ses clients), jamais une société qu\'aucun compte de la copie n\'ouvre, avec les comptes de son bandeau et le mot de passe de démonstration du modèle ; la nuit, seuls les modèles sont refaits, à zéro problème d\'isolation.',
            'tests' => [
                'tests/Feature/Demonstration/BasesModelesTest.php::test_le_modele_commerce_ne_contient_que_maison_ferrand_avec_fort_de_france_et_son_expert_comptable_declare',
                'tests/Feature/Demonstration/BasesModelesTest.php::test_le_modele_services_ne_contient_que_conseil_vasseur_sans_article_avec_son_expert_comptable_declare',
                'tests/Feature/Demonstration/BasesModelesTest.php::test_le_modele_cabinet_contient_le_cabinet_martin_et_ses_clients_sans_compte_d_un_client_au_bandeau',
                'tests/Feature/Demonstration/ConstructionDesModelesTest.php::test_une_construction_reussie_met_un_modele_ferme_en_service_avec_son_empreinte_et_son_mot_de_passe',
                'tests/Feature/Demonstration/ConstructionDesModelesTest.php::test_un_modele_dont_l_isolation_n_est_pas_a_zero_n_est_jamais_mis_en_service',
                'tests/Feature/Demonstration/QuiDemandeTest.php::test_la_carte_decrit_la_societe_modele_de_son_type',
            ],
        ],
        'demonstration.domaine-et-temoins' => [
            'puce' => 'Copie de démonstration',
            'regle' => 'Le site de démonstration a son domaine, jamais un sous-domaine du réel, des hôtes de confiance exacts, son témoin à lui (__Host- en production), aucun témoin XSRF, et n\'ouvre rien sans témoin hors de ses adresses d\'entrée ; la connexion, l\'inscription et « Mot de passe oublié » y sont fermées.',
            'tests' => [
                'tests/Feature/Demonstration/SiteDePiliqiTest.php::test_les_hotes_de_confiance_sont_exacts_sans_sous_domaine',
                'tests/Feature/Demonstration/SiteDePiliqiTest.php::test_en_production_le_site_de_demonstration_exige_le_temoin_host_securise',
                'tests/Feature/Demonstration/PortesFermeesTest.php::test_sans_temoin_chaque_route_de_l_application_repond_introuvable',
                'tests/Feature/Demonstration/EntreeParLeLienTest.php::test_les_pages_fermees_menent_au_choix_du_compte_avec_le_temoin_et_aucun_temoin_xsrf_n_est_pose',
                'tests/Feature/Demonstration/EntreeParLeLienTest.php::test_deux_temoins_de_deux_copies_ne_voient_chacun_que_les_donnees_de_la_leur',
            ],
        ],
        'demonstration.roles-et-files' => [
            'puce' => 'Copie de démonstration',
            'regle' => 'Le rôle des pages (demo_app) ne crée ni ne supprime aucune base ; seule l\'administration (demo_admin), sur sa file à elle, crée, archive et supprime les copies ; chaque copie a ses caches, ses verrous et ses disques à elle.',
            'tests' => [
                'tests/Feature/Demonstration/RolesPostgresDeLaDemonstrationTest.php::test_le_role_des_pages_ne_cree_ni_ne_supprime_aucune_base',
                'tests/Feature/Demonstration/RolesPostgresDeLaDemonstrationTest.php::test_l_administration_supprime_une_copie_meme_pendant_qu_une_visite_la_tient_ouverte',
                'tests/Feature/Demonstration/RolesPostgresDeLaDemonstrationTest.php::test_les_travaux_de_l_administration_ont_leur_file_a_eux',
                'tests/Feature/Demonstration/CachesEtVerrousParCopieTest.php::test_la_meme_cle_de_limite_et_de_verrou_est_independante_dans_deux_copies',
                'tests/Feature/Demonstration/CachesEtVerrousParCopieTest.php::test_chaque_disque_local_est_regle_sous_le_dossier_de_la_copie_et_disparait_avec_elle',
                'tests/Feature/Demonstration/MessagesSignesTest.php::test_le_role_des_pages_n_inscrit_une_copie_que_par_sa_fonction_et_ne_la_change_jamais',
            ],
        ],
        'demonstration.etat-publie' => [
            'puce' => 'Copie de démonstration',
            'regle' => 'Le site de démonstration publie son état général signé, sans aucune donnée d\'une copie, que le site réel lit chaque heure et dont chaque problème nouveau devient une seule alerte.',
            'tests' => [
                'tests/Feature/Demonstration/EtatPublieTest.php::test_l_etat_publie_est_signe_et_ne_porte_aucune_reference_ni_donnee_d_une_copie',
                'tests/Feature/Demonstration/LectureDeLEtatTest.php::test_chaque_probleme_nouveau_du_jour_devient_une_seule_alerte',
                'tests/Feature/Demonstration/LectureDeLEtatTest.php::test_un_etat_mal_signe_ou_trop_vieux_est_une_alerte',
                'tests/Feature/Demonstration/EntreeParLeLienTest.php::test_un_nom_de_base_hors_du_motif_arrete_la_requete_en_francais_et_parait_dans_l_etat_publie',
                'tests/Feature/Demonstration/UneSeuleCopieTest.php::test_un_creer_refuse_previent_l_editeur_puis_se_renvoie_une_fois_par_heure_jusqu_au_troisieme_echec',
            ],
        ],
        'demonstration.journal-d-audit' => [
            'puce' => 'Copie de démonstration',
            'regle' => 'Chaque geste sur la démonstration s\'inscrit au journal d\'audit de la société, catégorie « gestion des accès », sans le lien ni son empreinte.',
            'tests' => [
                'tests/Feature/Demonstration/JournalDAuditDeLaDemonstrationTest.php::test_chaque_geste_s_inscrit_en_gestion_des_acces_sans_jamais_le_lien_son_empreinte_ni_la_reference',
            ],
        ],
        'demonstration.bandeau-vous-etes' => [
            'puce' => 'Copie de démonstration',
            'regle' => 'En haut de chaque page d\'une copie, le bandeau « Vous êtes : » change de compte d\'un clic, sans mot de passe, par le vrai chemin d\'une connexion, parmi les seuls comptes de la société de la copie et ceux qu\'on y crée ; il affiche le mot de passe de démonstration ; toutes les règles du vrai logiciel tiennent, ni adresse IP ni navigateur ne s\'enregistrent, chaque société ne voit que son type, et toutes les cartes permises du tableau de bord sont ouvertes ; le bandeau n\'existe pas au site réel.',
            'tests' => [
                'tests/Feature/Demonstration/BandeauVousEtesTest.php::test_choisissez_qui_vous_etes_montre_les_seuls_comptes_de_la_societe_le_proprietaire_en_premier',
                'tests/Feature/Demonstration/BandeauVousEtesTest.php::test_la_copie_d_un_cabinet_ne_montre_jamais_un_compte_d_un_client_et_refuse_d_y_passer',
                'tests/Feature/Demonstration/BandeauVousEtesTest.php::test_un_clic_change_de_compte_sans_mot_de_passe_par_le_vrai_chemin_d_une_connexion',
                'tests/Feature/Demonstration/BandeauVousEtesTest.php::test_un_compte_forge_retire_ou_suspendu_est_refuse_en_francais',
                'tests/Feature/Demonstration/BandeauVousEtesTest.php::test_un_compte_cree_dans_la_copie_entre_au_bandeau_a_la_fin_de_son_groupe',
                'tests/Feature/Demonstration/BandeauVousEtesTest.php::test_sans_temoin_le_bandeau_et_ses_pages_repondent_introuvable_et_quitter_retire_le_temoin',
                'tests/Feature/Demonstration/BandeauVousEtesTest.php::test_bonjour_dit_le_role_choisi_suivi_de_demonstration_et_la_visite_suivante_rouvre_ce_compte',
                'tests/Feature/Demonstration/BandeauVousEtesTest.php::test_le_message_de_la_copie_ne_se_montre_qu_une_fois_par_temoin',
                'tests/Feature/Demonstration/BandeauVousEtesTest.php::test_les_regles_du_vrai_logiciel_tiennent_pour_chaque_compte_choisi',
                'tests/Feature/Demonstration/BandeauVousEtesTest.php::test_chaque_role_autorise_cree_des_comptes_comme_en_vrai_et_un_role_non_autorise_est_refuse',
                'tests/Feature/Demonstration/BandeauVousEtesTest.php::test_ni_adresse_ip_ni_navigateur_ne_s_enregistrent_dans_une_copie',
                'tests/Feature/Demonstration/BandeauEtCourrielsHorsDuSiteReelTest.php::test_le_bandeau_et_le_changement_de_compte_sont_impossibles_au_site_reel',
                'tests/Feature/Demonstration/UnSeulTypeTest.php::test_les_pages_de_chaque_copie_ne_parlent_que_de_son_type',
                'tests/Feature/Demonstration/CartesOuvertesDansLaDemonstrationTest.php::test_chaque_ecran_de_la_copie_ouvre_toutes_les_cartes_que_le_compte_voit',
            ],
        ],
        'demonstration.courriels-captes' => [
            'puce' => 'Copie de démonstration',
            'regle' => 'Aucun e-mail ne part du site de démonstration : chaque e-mail que les règles d\'envoi du vrai logiciel feraient partir s\'écrit dans la copie, et la page « E-mails qui seraient partis » le montre à tout compte de la copie, dans un cadre isolé, pièces en téléchargement, jamais ceux d\'une autre société ni d\'une autre copie ; les documents et les fichiers de la copie sont marqués « Démonstration — sans valeur ».',
            'tests' => [
                'tests/Feature/Demonstration/CourrielsQuiSeraientPartisTest.php::test_aucun_transport_reseau_et_chaque_e_mail_s_ecrit_dans_la_societe_d_ou_il_part',
                'tests/Feature/Demonstration/CourrielsQuiSeraientPartisTest.php::test_tout_compte_de_la_copie_voit_les_e_mails_de_sa_societe_dans_un_cadre_isole',
                'tests/Feature/Demonstration/CourrielsQuiSeraientPartisTest.php::test_jamais_les_e_mails_d_une_autre_societe_de_la_meme_base_ni_d_une_autre_copie',
                'tests/Feature/Demonstration/CourrielsQuiSeraientPartisTest.php::test_une_piece_de_plus_de_dix_mo_est_gardee_sans_son_contenu',
                'tests/Feature/Demonstration/CourrielsQuiSeraientPartisTest.php::test_le_lien_du_mot_de_passe_d_un_expert_comptable_declare_dans_la_copie_parait_sur_la_page',
                'tests/Feature/Demonstration/CourrielsQuiSeraientPartisTest.php::test_les_limites_d_envoi_du_reel_decident_dans_chaque_copie',
                'tests/Feature/Demonstration/BandeauEtCourrielsHorsDuSiteReelTest.php::test_les_tables_de_la_demonstration_sont_absentes_et_son_transport_refuse_d_ecrire',
                'tests/Feature/Demonstration/BandeauEtCourrielsHorsDuSiteReelTest.php::test_le_site_reel_ne_marque_jamais_ses_fichiers_demonstration',
                'tests/Feature/Demonstration/MarquageDesFichiersDeLaCopieTest.php::test_l_etat_des_charges_le_recapitulatif_et_le_zip_portent_demonstration_sans_valeur',
            ],
        ],
        'demonstration.mises-a-jour' => [
            'puce' => 'Développement',
            'regle' => 'Avant la mise en production, une mise à jour refait chaque copie depuis le nouveau modèle (même référence, même lien, même fin, un message une fois) ou, quand la base réelle est recréée, efface les copies, leurs archives et le registre (refusé en production), puis le site réel renvoie les demandes en cours ; après, chaque copie reçoit les migrations après l\'archive de sa caisse, ou est refaite ; une copie pas à jour n\'est jamais servie ; une copie perdue est refaite.',
            'tests' => [
                'tests/Feature/Demonstration/MisesAJourDesCopiesTest.php::test_refaire_les_copies_garde_la_reference_le_lien_et_la_fin_et_montre_le_message_une_fois',
                'tests/Feature/Demonstration/MisesAJourDesCopiesTest.php::test_tout_effacer_vide_le_registre_et_les_archives_garde_les_modeles_et_refuse_en_production',
                'tests/Feature/Demonstration/MisesAJourDesCopiesTest.php::test_migrer_les_copies_migre_chacune_apres_son_archive_et_refait_celle_qui_echoue_sans_toucher_les_autres',
                'tests/Feature/Demonstration/MisesAJourDesCopiesTest.php::test_une_copie_pas_encore_a_jour_n_est_jamais_servie',
                'tests/Feature/Demonstration/RenvoiDesDemandesTest.php::test_chaque_demande_en_cours_repart_identique_et_une_demonstration_terminee_non',
                'tests/Feature/Demonstration/ConstructionDesModelesTest.php::test_le_nettoyage_refait_une_copie_perdue_et_supprime_les_bases_de_travail_abandonnees',
            ],
        ],
        'demonstration.taches-et-place-des-copies' => [
            'puce' => 'Copie de démonstration',
            'regle' => 'Les tâches du calendrier des magasins passent dans chaque copie, jamais par le planificateur du site de démonstration, qui ne fait passer que ses propres tâches ; une copie restée sans passe rattrape ses journées avant de s\'ouvrir ; chaque travail s\'exécute dans sa copie ; une copie arrivée à sa fin est archivée puis supprimée ; au-delà de sa place, une copie passe en lecture seule, en français ; le semis du poste pose une copie de chaque état du registre.',
            'tests' => [
                'tests/Feature/Demonstration/TachesDesSitesTest.php::test_le_site_reel_planifie_exactement_ses_taches_rangees',
                'tests/Feature/Demonstration/TachesDesSitesDeLaDemonstrationTest.php::test_le_site_de_demonstration_ne_planifie_que_ses_propres_taches',
                'tests/Feature/Demonstration/FilesDesCopiesTest.php::test_un_travail_envoye_depuis_une_copie_s_execute_dans_cette_copie_et_celui_d_une_copie_supprimee_est_abandonne',
                'tests/Feature/Demonstration/FilesDesCopiesTest.php::test_un_travail_envoye_dans_une_transaction_annulee_ne_part_pas',
                'tests/Feature/Demonstration/FilesDesCopiesTest.php::test_une_copie_restee_sans_passe_rattrape_ses_journees_dans_l_ordre_puis_s_ouvre',
                'tests/Feature/Demonstration/FilesDesCopiesTest.php::test_les_travaux_echoues_du_registre_se_purgent_a_trente_jours',
                'tests/Feature/Demonstration/ArchiveAvantSuppressionTest.php::test_la_tache_de_chaque_heure_archive_puis_supprime_la_seule_copie_arrivee_a_sa_fin',
                'tests/Feature/Demonstration/PlaceDesCopiesTest.php::test_au_dela_de_sa_place_la_copie_passe_en_lecture_seule_juste_sous_la_limite_non',
                'tests/Feature/Demonstration/PlaceDesCopiesTest.php::test_en_lecture_seule_la_consultation_reste_et_chaque_geste_qui_ecrit_est_refuse_en_francais',
                'tests/Feature/Demonstration/PlaceDesCopiesTest.php::test_la_garde_ne_refuse_que_les_gestes_d_une_copie_en_lecture_seule',
                'tests/Feature/Demonstration/PlaceDesCopiesTest.php::test_une_piece_qui_ferait_depasser_la_place_est_refusee_avec_le_meme_message',
                'tests/Feature/Demonstration/PlaceDesCopiesTest.php::test_sous_la_place_libre_minimale_du_disque_aucune_copie_neuve_ne_se_cree_et_l_editeur_est_alerte',
                'tests/Feature/Demonstration/SemisSurLeSiteDeDemonstrationTest.php::test_le_semis_lance_a_la_main_est_refuse_sur_le_site_de_demonstration',
                'tests/Feature/Demonstration/SemisSurLeSiteDeDemonstrationTest.php::test_semer_les_etats_pose_chaque_etat_du_registre_avec_son_lien_et_une_archive',
            ],
        ],
        'outillage.domaines-reserves-refuses' => [
            'puce' => 'Outillage',
            'regle' => 'En production, le site réel refuse les adresses sur un domaine réservé (example.com, example.net, example.org, .example, .test, .invalid, .localhost) ; le semis s\'en sert.',
            'tests' => [
                'tests/Feature/Demonstration/DomainesReservesTest.php::test_le_domaine_reserve_se_reconnait',
                'tests/Feature/Demonstration/DomainesReservesTest.php::test_en_production_sur_le_site_reel_chaque_saisie_d_une_adresse_d_exemple_est_refusee',
                'tests/Feature/Demonstration/DomainesReservesTest.php::test_en_test_le_semis_se_sert_des_domaines_reserves',
            ],
        ],
    ],

    'decisions' => [
        'Page d\'arbitrages du 09/10/2026 (decisions-editeur.md)' => [
            'A1' => [
                'decision' => 'Créer un membre avec l\'adresse e-mail d\'un compte qui existe déjà : Refuser l\'adresse : chaque compte n\'appartient qu\'à un seul magasin.',
                'remplacee' => 'Remplacée par l\'architecture société (série 4, S1 et V1-1 ; CLAUDE.md, « Comptes et équipe ») : un compte appartient à une société, son identifiant le désigne, et l\'adresse d\'un compte non propriétaire n\'est qu\'un contact facultatif, qui peut être celle de plusieurs comptes.',
            ],
            'A2' => [
                'decision' => 'Magasin suspendu ou fermé : Lecture seule : consultation et téléchargements possibles, plus aucune vente ; clôtures et déclarations continuent jusqu\'au bout.',
                'regles' => ['statuts.lecture-seule'],
            ],
            'B1' => [
                'decision' => 'Taux de TVA d\'une ligne de produit à la vente : Autre choix (note de l\'éditeur : « ca depend ou il vend car des fois il peux vendre à l\'etranger ou par exemple hors de la france, et je crois que dans ces peut changer la tva, je te laisse confimer toi qu\'est ce que c\'est ces regles sur les sites francais »)',
                'regles' => ['prix.taux-par-defaut', 'hors-france.natures-d-operation'],
            ],
            'B2' => [
                'decision' => 'Taux de TVA autorisés : Autre choix (note de l\'éditeur : « Garder la saisie libre mais par defaut 20% car le logiciel va etre utiliser en france, et si le logiciel sera utiliser ailleurs alors selon les regles du pay »)',
                'regles' => ['prix.taux-par-defaut'],
            ],
            'B3' => [
                'decision' => 'Paiement supérieur aux factures qu\'il règle : Refuser : le montant reçu doit être égal au total imputé sur les factures.',
                'regles' => ['paiements.montant-egal-au-total-impute'],
            ],
            'B4' => [
                'decision' => 'Paiement saisi par erreur : Contre-passation : un paiement d\'annulation, lié à l\'original et tracé, annule ses imputations ; on saisit ensuite le bon paiement.',
                'regles' => ['paiements.contre-passation'],
            ],
            'B5' => [
                'decision' => 'Remboursement d\'un retour : Seulement un crédit à valoir, comme aujourd\'hui.',
                'regles' => ['paiements.rien-n-est-rembourse'],
            ],
            'B6' => [
                'decision' => 'Crédit d\'avoir d\'un client qui a déjà une facture impayée : Appliquer automatiquement le crédit à ses factures impayées, de la plus ancienne à la plus récente.',
                'regles' => ['paiements.rien-n-est-rembourse'],
            ],
            'B7' => [
                'decision' => 'Date d\'échéance des factures : Échéance = date d\'émission + délai du client, sinon 30 jours (réglable dans les paramètres), recalculée au moment de l\'émission.',
                'regles' => ['documents.echeance'],
            ],
            'B8' => [
                'decision' => 'Mode de paiement préféré du client : Le présélectionner à l\'encaissement (choisi dans la liste des modes de paiement).',
                'regles' => ['fiches.mode-de-paiement-prefere'],
            ],
            'B9' => [
                'decision' => 'Mentions obligatoires entre professionnels : Pénalités : 3 fois le taux d\'intérêt légal ; indemnité forfaitaire de 40 € ; « Pas d\'escompte pour paiement anticipé ». Textes réglables par magasin.',
                'regles' => ['documents.mentions-et-assurance'],
            ],
            'B10' => [
                'decision' => 'Magasin en franchise en base de TVA : Ventes à 0 % avec la mention « TVA non applicable, art. 293 B du CGI » ; le prix TTC des produits ne change pas, le client paie le même prix.',
                'regles' => ['prix.exoneration-et-franchise'],
            ],
            'B11' => [
                'decision' => 'Identité légale du magasin incomplète : Bloquer l\'émission d\'une facture à un professionnel tant que ces mentions manquent ; les tickets restent possibles.',
                'regles' => ['documents.identite-legale-complete'],
            ],
            'B12' => [
                'decision' => 'SIREN des clients professionnels : Obligatoire pour un professionnel français, format contrôlé (9 ou 14 chiffres) ; n° de TVA ou autre identifiant pour un client étranger.',
                'regles' => ['fiches.identifiants-du-client-professionnel'],
            ],
            'B13' => [
                'decision' => 'Client imprimé sur une facture déjà émise : Figer à l\'émission le nom, l\'adresse, les identifiants et le type du client : une facture émise ne change plus jamais.',
                'regles' => ['documents.client-fige-et-facture-immuable'],
            ],
            'B14' => [
                'decision' => 'Suppression d\'un devis : Seul un devis brouillon se supprime ; un devis numéroté reste (refusé ou expiré).',
                'regles' => ['documents.devis'],
            ],
            'B15' => [
                'decision' => 'Devis dont la date de validité est dépassée : Passage automatique à « Expiré », plus d\'acceptation possible ; modifier un devis envoyé le repasse en brouillon.',
                'regles' => ['documents.devis'],
            ],
            'B16' => [
                'decision' => 'Confidentialité entre vendeurs : Un vendeur ne voit et n\'encaisse que ses factures ; son tableau de bord montre « Mes ventes ». La permission « voir toutes les factures » donne accès au reste.',
                'regles' => ['vendeurs.ses-factures'],
            ],
            'B17' => [
                'decision' => 'Chiffre d\'affaires du tableau de bord : Net des avoirs, en HT, avec le TTC à côté.',
                'regles' => ['vendeurs.chiffre-d-affaires-net-des-avoirs'],
            ],
            'B18' => [
                'decision' => 'Relevé « Fermer ma caisse » du vendeur : Afficher séparément le TTC vendu, les encaissements par mode de paiement, le crédit d\'avoir utilisé et le reste dû.',
                'regles' => ['vendeurs.releve-de-caisse'],
            ],
            'B19' => [
                'decision' => 'Supprimer un client ou un produit déjà utilisé : Il ne se supprime pas : il s\'archive, n\'est plus proposé, et reste lisible sur les anciens documents. Le client comptoir ne se supprime jamais.',
                'regles' => ['fiches.archivees-jamais-supprimees', 'fiches.client-comptoir'],
            ],
            'C1' => [
                'decision' => 'Retour de marchandise au fournisseur : Sortir le retour au prix de la ligne d\'achat retournée et recalculer le coût moyen.',
                'regles' => ['achats.retour-au-cout-de-la-ligne'],
            ],
            'C2' => [
                'decision' => 'Modifier une facture d\'achat déjà validée (stock déjà entré) : Exige la permission « valider les factures d\'achat ».',
                'regles' => ['achats.fiche-produit-et-fournisseur-du-dernier-achat'],
            ],
            'C3' => [
                'decision' => 'Achat manuel d\'un produit reçu par facture électronique : Autre choix (note de l\'éditeur : « Il devient celui du dernier achat, même saisi à la main. la reconnaissace du fourniseur se fait par son siret, s\'il se trouve deja le fournisseur dans la fiche fourniseur »)',
                'regles' => ['achats.fiche-produit-et-fournisseur-du-dernier-achat'],
            ],
            'C4' => [
                'decision' => 'Brouillon de facture d\'achat supprimé : Les nouveaux produits ne sont créés qu\'à la validation de la facture.',
                'regles' => ['achats.produit-ne-d-un-achat-ou-d-un-inventaire'],
            ],
            'D1' => [
                'decision' => 'Factures aux professionnels dans les clôtures de caisse : Oui : toutes les ventes et leurs règlements entrent dans les clôtures et les grands totaux ; l\'e-reporting ne déclare que la part des particuliers.',
                'regles' => ['caisse.contenu-de-la-cloture'],
            ],
            'D2' => [
                'decision' => 'Journée sans aucune vente : Autre choix (note de l\'éditeur : « il faut avoir une trace de tickte Z, donc meme zero, pour montrer que cette jour il n\'avais de vente, comme meme pour la gestion dans le magasin pour regader les jounees avec ces ventes, comme ca il marque zero. mais pour envoyer à l\'etat… »)',
                'regles' => ['caisse.cloture-automatique-et-rattrapage'],
            ],
            'D3' => [
                'decision' => 'Journée de caisse et clôture : Autre choix (note de l\'éditeur : « Créer un bouton pour clôture manuelle par le magasin en fin de journée. Si la clôture manuelle n\'est pas faite, déclencher une clôture automatique à minuit. et la cloture doit etre par rapport aux permissions selon le rôle des employés »)',
                'regles' => ['caisse.cloture-jamais-bloquee', 'caisse.cloture-automatique-et-rattrapage'],
            ],
            'D4' => [
                'decision' => 'Exercice comptable du magasin : Mois de fin d\'exercice réglable (décembre par défaut), verrouillé après la première vente.',
                'regles' => ['caisse.exercice-de-la-societe'],
            ],
            'D5' => [
                'decision' => 'Durée de conservation des données de caisse et des factures électroniques : 10 ans pour tout, sans aucune purge, même après la résiliation du magasin.',
                'regles' => ['caisse.conservation-et-effacements'],
            ],
            'D6' => [
                'decision' => 'Résiliation d\'un magasin : Clôture et archive signée finales, automatiques, à la résiliation.',
                'a_venir' => 'Étape 3 (caisse sécurisée, fin) et étape 12 (résiliation de la société) : clôtures journalière, mensuelle et de l\'exercice et archive signées finales, automatiques.',
            ],
            'D7' => [
                'decision' => 'Numéro de la clôture du 31 décembre : Numéroter selon l\'année de la journée clôturée.',
                'regles' => ['caisse.cloture-automatique-et-rattrapage'],
            ],
            'D8' => [
                'decision' => 'PDF d\'une facture ou d\'un ticket : Le PDF reproduit le document exactement comme émis (une réimpression porte la mention « Duplicata ») ; « Payé / Restant dû » reste visible sur la fiche.',
                'regles' => ['documents.client-fige-et-facture-immuable', 'documents.reglements-imprimes-et-recus'],
            ],
            'D9' => [
                'decision' => 'Ventes abandonnées en caisse : Inscrire au journal des événements l\'abandon d\'une vente et chaque ligne retirée avant validation.',
                'regles' => ['caisse.journal-des-evenements'],
            ],
            'D10' => [
                'decision' => 'Postes de caisse : Une seule caisse par magasin pour l\'instant.',
                'regles' => ['caisse.une-seule-caisse-par-magasin'],
            ],
            'D11' => [
                'decision' => 'Attestation de conformité de l\'éditeur : Une attestation par magasin. (note de l\'éditeur : « mais si la meme entreprise utilise plusieurs magasin alors comment faire? faut il enregister chaque magasin mais alors sera toujours le meme siren? »)',
                'a_venir' => 'Étape 3 : une attestation de l\'éditeur par magasin, même pour plusieurs magasins d\'une même société.',
            ],
            'D12' => [
                'decision' => 'Signature du volet 2 par le magasin : Signature électronique dans l\'application, ou à la main sur le PDF.',
                'regles' => ['comptes.signature-des-attestations'],
            ],
            'D13' => [
                'decision' => 'Extensions PHP de signature et d\'archivage : Les déclarer dans composer.json.',
                'regles' => ['outillage.licence-et-extensions'],
            ],
            'E1' => [
                'decision' => 'TVA des factures électroniques entre professionnels : Factures aux professionnels : HT de la ligne = quantité × prix TTC ÷ (1 + taux), arrondi une fois ; TVA = total HT × taux. Exemple : 833,33 € HT + 166,67 € = 1 000,00 €. Le total reste celui du prix affiché, à quelques centimes près sur une facture de nombreuses lignes.',
                'remplacee' => 'Remplacée par la série 8 (R6, politique d\'arrondi unique) : toute vente, à un professionnel comme à un particulier, se calcule depuis les prix TTC, le HT de chaque taux arrondi une fois (CLAUDE.md, « Prix et TVA des ventes »).',
            ],
            'E2' => [
                'decision' => 'Ordre de la feuille de route : Après les corrections : SUPER PDP (connexion et réception des factures d\'abord), puis la caisse sécurisée et la suite de la feuille de route.',
                'hors_logiciel' => 'Ordre de la feuille de route de CLAUDE.md, suivi par la chaîne des lots.',
            ],
            'E3' => [
                'decision' => 'Factures d\'achat reçues par la plateforme : Importées en brouillon ; l\'entrée en stock reste une validation manuelle ; un produit inconnu est créé automatiquement ; les cas non gérés (quantités décimales, kg, litres, remises de pied de facture) passent en saisie manuelle.',
                'a_venir' => 'Étape 2 (SUPER PDP) : réception des factures d\'achat, importées en brouillon, l\'entrée en stock restant une validation manuelle.',
            ],
            'E4' => [
                'decision' => 'Qui peut refuser ou contester une facture reçue : Le propriétaire et l\'administrateur.',
                'a_venir' => 'Étape 2 (SUPER PDP) : refuser ou contester une facture reçue, réservé au propriétaire et aux administrateurs autorisés.',
            ],
            'E5' => [
                'decision' => 'Statut « encaissée » des factures de services : Envoyé automatiquement à chaque paiement d\'une facture de services, avec le montant et la date, sauf pour un magasin qui a opté pour les débits.',
                'regles' => ['pdp.e-reporting-et-encaissements-des-services'],
            ],
            'E6' => [
                'decision' => 'Paiements des particuliers pour des services : Les déclarer une fois la règle confirmée avec votre expert-comptable ; rien n\'est envoyé d\'ici là.',
                'regles' => ['pdp.e-reporting-et-encaissements-des-services'],
            ],
            'E7' => [
                'decision' => 'Clients publics (mairies…) et professionnels non assujettis : Ces factures restent hors plateforme, avec un message sur la facture.',
                'a_venir' => 'Étape 2 (SUPER PDP) : factures aux clients publics et aux professionnels non assujettis hors plateforme, avec un message.',
            ],
            'E8' => [
                'decision' => 'Facture rejetée par la plateforme : Redéposer la facture corrigée sous le même numéro.',
                'a_venir' => 'Étape 2 (SUPER PDP) : redépôt sous le même numéro d\'une facture rejetée.',
            ],
            'E9' => [
                'decision' => 'Crédit d\'avoir dans le « montant déjà payé » de la facture électronique : Compté comme déjà payé, avec la note « dont X € imputés de l\'avoir N ».',
                'a_venir' => 'Étape 2 (SUPER PDP) : crédit d\'avoir compté dans le montant déjà payé de la facture électronique.',
            ],
            'E10' => [
                'decision' => 'Connecter ou déconnecter le compte SUPER PDP du magasin : Le propriétaire du magasin seulement.',
                'remplacee' => 'Remplacée par la série 4, S2 : une seule connexion par société, faite par son propriétaire (CLAUDE.md, « Facture électronique (SUPER PDP) ») ; à brancher à l\'étape 2.',
            ],
            'E11' => [
                'decision' => 'Plusieurs magasins de la même société (même SIREN) : Autorisé, avec une adresse de réception par établissement (SIRET).',
                'regles' => ['societe.magasins-crees-dans-l-espace-de-la-societe', 'societe.code-du-magasin'],
            ],
            'E12' => [
                'decision' => 'Documents émis avant la connexion à SUPER PDP : Bouton « Transmettre » pour les factures émises avant la connexion ; pas de rattrapage des clôtures antérieures.',
                'a_venir' => 'Étape 2 (SUPER PDP) : bouton « Transmettre » des factures émises avant la connexion, sans rattrapage des clôtures antérieures.',
            ],
            'E13' => [
                'decision' => 'Ventes à 0 % de TVA (export, autoliquidation…) : Transmission refusée, avec un message clair, tant que le motif d\'exonération n\'est pas géré.',
                'regles' => ['pdp.e-reporting-et-encaissements-des-services'],
            ],
            'E14' => [
                'decision' => 'Déclaration des ventes aux particuliers (e-reporting) : Une déclaration par clôture journalière, suivie jusqu\'à l\'accusé de réception ; les journées manquées sont rattrapées.',
                'regles' => ['pdp.e-reporting-et-encaissements-des-services', 'caisse.contenu-de-la-cloture'],
            ],
            'E15' => [
                'decision' => 'Vérification des envois contre la spécification SUPER PDP dans les tests : Un petit vérificateur intégré aux tests, sans nouvelle dépendance.',
                'a_venir' => 'Étape 2 (SUPER PDP) : vérificateur des envois contre la spécification, intégré aux tests, sans nouvelle dépendance.',
            ],
            'F1' => [
                'decision' => 'Paquets installés mais jamais utilisés : Les retirer de composer.json.',
                'regles' => ['outillage.aucun-paquet-inutilise'],
            ],
            'K1' => [
                'decision' => 'Retour au fournisseur qui ferait passer la valeur du stock sous zéro : Le valoriser à 0 € : un stock ne vaut jamais moins que rien.',
                'regles' => ['achats.retour-au-cout-de-la-ligne'],
            ],
            'K2' => [
                'decision' => 'Retour partiel sur une facture à un professionnel : Chaque retour se recalcule comme la facture, le dernier soldant la ligne au centime : 1er article 33,33 € HT + 6,67 € = 40,00 €, 2e article 33,34 € + 6,66 € = 40,00 €.',
                'regles' => ['prix.retours'],
            ],
            'K3' => [
                'decision' => 'Prix payé pour une vente exonérée (export, DOM, livraison intracommunautaire) : Le client paie le prix hors taxe : prix TTC du catalogue ÷ (1 + taux). Exemple : 1 000 articles à 1,00 € TTC à 20 % font 833,33 € pour un professionnel.',
                'regles' => ['prix.exoneration-et-franchise'],
            ],
            'K4' => [
                'decision' => 'Vente après la clôture manuelle de la journée : La caisse refuse tout nouveau ticket jusqu\'à minuit, avec le message « La journée du 09/10/2026 est clôturée : les ventes reprennent demain. » Chaque clôture couvre exactement sa journée. (note de l\'éditeur : « mais comme le message alert dit que si vous fermez alors vourer plus faires des ventes »)',
                'regles' => ['caisse.cloture-jamais-bloquee'],
            ],
            'K5' => [
                'decision' => 'Qui change un réglage commun à plusieurs magasins d\'une même société : Le magasin principal le change ; les autres ne peuvent plus émettre de facture tant qu\'ils ne se sont pas alignés.',
                'remplacee' => 'Remplacée par l\'architecture société (série 4) : les réglages fiscaux communs n\'existent qu\'une fois, sur la société, et aucun magasin n\'a de privilège sur les autres (CLAUDE.md, « Société et établissements »).',
            ],
            'K6' => [
                'decision' => 'Avoir sur un ticket anonyme (client comptoir) : Le n° de l\'avoir sert de bon d\'avoir : à une prochaine vente au comptoir, la caisse propose « Utiliser un bon d\'avoir » et impute son crédit restant.',
                'regles' => ['paiements.bon-d-avoir'],
            ],
            'K7' => [
                'decision' => 'Mention d\'immatriculation (RCS, RM) sur les factures : L\'exiger, comme les autres mentions, avant toute facture à un professionnel.',
                'regles' => ['documents.identite-legale-complete'],
            ],
            'K8' => [
                'decision' => 'Devis déjà accepté par le client : Modifiable comme un devis envoyé : il repasse en brouillon et perd son acceptation.',
                'regles' => ['documents.devis'],
            ],
            'K9' => [
                'decision' => 'Crédit d\'avoir disponible après une contre-passation : La contre-passation annule exactement l\'erreur ; quand le bon paiement est saisi (ex. 10,00 € en espèces), le crédit solde le reste de la facture (90,00 €) et il reste 10,00 € de crédit.',
                'regles' => ['paiements.contre-passation'],
            ],
            'K10' => [
                'decision' => 'Facture rejetée par la plateforme, redéposée sous le même numéro : Le redépôt ne corrige que les données de transmission ajoutées hors du document signé (adresse électronique du client, cadre de facturation) ; une erreur dans le document lui-même (montants, client, lignes) se corrige par un avoir et une nouvelle facture.',
                'a_venir' => 'Étape 2 (SUPER PDP) : le redépôt ne corrige que les données de transmission ajoutées hors du document signé.',
            ],
            'I1' => [
                'decision' => 'Natures d\'opération proposées sur une facture : D\'abord : Vente en France, Export hors UE expédié par le magasin, Livraison vers un DOM, Livraison intracommunautaire à un professionnel, Prestation à un professionnel de l\'UE (autoliquidation), Prestation à un professionnel hors UE. Ensuite : la vente à distance UE au-delà du seuil (OSS) et l\'export enlevé par le client.',
                'regles' => ['hors-france.natures-d-operation'],
            ],
            'I2' => [
                'decision' => 'Vérification du n° de TVA d\'un client professionnel de l\'UE : Vérification automatique sur VIES (service de la Commission européenne), consultation datée conservée ; sans n° valide, la vente reste à la TVA française.',
                'regles' => ['hors-france.natures-d-operation'],
            ],
            'I3' => [
                'decision' => 'Détaxe des voyageurs résidant hors UE : Le ticket reste à la TVA française ; on y note le n° du bordereau de détaxe ; la TVA est régularisée seulement après le visa.',
                'regles' => ['hors-france.detaxe'],
            ],
            'I4' => [
                'decision' => 'Preuves d\'export et de livraison intracommunautaire : Enregistrer les références des preuves sur la facture et rappeler celles qui manquent.',
                'regles' => ['hors-france.preuves-d-export'],
            ],
            'J1' => [
                'decision' => 'Numérotation des factures dans une société à plusieurs magasins : Chaque magasin a un code court, unique dans la société et définitif dès son premier document (ex. LYON1), inséré dans tous ses numéros : FAC-LYON1-2026-000001.',
                'regles' => ['societe.code-du-magasin'],
            ],
            'J2' => [
                'decision' => 'Réglages fiscaux communs à la société : Contrôle bloquant : un magasin ne peut pas enregistrer un réglage différent de celui des autres magasins du même SIREN (le logiciel lit seulement ces réglages chez eux).',
                'remplacee' => 'Remplacée par l\'architecture société (série 4) : les réglages fiscaux communs sont portés par la société, en un seul exemplaire (CLAUDE.md, « Société et établissements »).',
            ],
            'J3' => [
                'decision' => 'Connexion SUPER PDP de plusieurs magasins d\'une même société : Une connexion par magasin, avec sa propre adresse de réception (SIRET). Le logiciel lit seulement les adresses de réception des autres magasins du même SIREN pour ranger chaque facture reçue au bon endroit, et une même facture ne peut jamais être importée dans deux magasins.',
                'remplacee' => 'Remplacée par la série 4, S2 : une connexion par société, une adresse de réception par magasin (SIREN_SIRET) ; à brancher à l\'étape 2.',
            ],
            'J4' => [
                'decision' => 'Facture reçue adressée à la société sans préciser le magasin : Elle va au « magasin principal » que la société désigne (un seul par SIREN), qui est alerté.',
                'remplacee' => 'Remplacée par la série 4, S2 (note de l\'éditeur) : attribution automatique au magasin que désignent avec certitude le SIRET destinataire, l\'adresse électronique ou le code de routage, la liste « À attribuer » de la société pour le reste ; à brancher à l\'étape 2.',
            ],
            'J5' => [
                'decision' => 'Transfert de marchandises entre magasins de la même société : Pas pour l\'instant : chaque magasin reste séparé.',
                'regles' => ['societe.retour-dans-le-magasin-qui-a-vendu', 'produit.magasins-isoles'],
            ],
            'J6' => [
                'decision' => 'Retour ou paiement dans un autre magasin de la même société : Refusé : un retour ou un paiement se fait dans le magasin qui a vendu.',
                'regles' => ['societe.retour-dans-le-magasin-qui-a-vendu'],
            ],
            'J7' => [
                'decision' => 'SIRET d\'un magasin supprimé : Jamais réutilisable par un autre magasin.',
                'regles' => ['statuts.jamais-supprimes'],
            ],
            'J8' => [
                'decision' => 'Clôture Z à zéro : quels jours : Chaque jour du calendrier à partir de la première vente, dimanches et jours de fermeture compris.',
                'regles' => ['caisse.cloture-automatique-et-rattrapage'],
            ],
            'H1' => [
                'decision' => 'Nom et adresse e-mail de connexion d\'un membre : Le membre les change lui-même dans son profil, en donnant son mot de passe actuel.',
                'regles' => ['comptes.profil'],
            ],
            'H2' => [
                'decision' => 'Capital social sur les factures : Ajouter le capital social à l\'identité du magasin et l\'imprimer quand il est renseigné.',
                'regles' => ['documents.identite-legale-complete'],
            ],
            'H3' => [
                'decision' => 'Licence du logiciel déclarée dans composer.json : Licence propriétaire (« proprietary ») : le code reste à vous.',
                'regles' => ['outillage.licence-et-extensions'],
            ],
            'H4' => [
                'decision' => 'Outils de développement d\'interface inutilisés (Vite, Tailwind CSS…) : Les retirer maintenant ; les réinstaller seulement si un thème d\'écran personnalisé est créé (étape 15).',
                'regles' => ['outillage.aucun-paquet-inutilise'],
            ],
            'G1' => [
                'decision' => 'Facture en retard qui reçoit un paiement partiel : Elle reste « En retard » tant qu\'il reste un montant dû après l\'échéance (appliqué).',
                'regles' => ['paiements.facture-en-retard'],
            ],
            'G2' => [
                'decision' => 'Plafonds d\'envoi d\'e-mails : 60 e-mails par heure et par membre, 200 par heure et par magasin, une relance par jour et par facture (appliqué).',
                'regles' => ['emails.limites-et-relances'],
            ],
            'G3' => [
                'decision' => 'Rythme des relances automatiques : Toujours dans l\'ordre, la n°1 d\'abord, chacune pas avant son délai ; après un démarrage tardif, l\'écart entre deux relances est respecté (appliqué).',
                'regles' => ['emails.limites-et-relances'],
            ],
            'G4' => [
                'decision' => 'Qui peut envoyer les documents par e-mail : Une autre répartition (précisez dans la note). (note de l\'éditeur : « apliquer quand le magasin creer son equipe et la il leur donnes des autorisation ce qu\'il veut. donc tu ajoute tous les options des roles »)',
                'regles' => ['vendeurs.envoi-selon-les-autorisations'],
            ],
            'G5' => [
                'decision' => 'Destinataires des alertes de stock bas : Le propriétaire et l\'administrateur, et tout membre à qui vous donnez la permission de gérer le stock (appliqué).',
                'regles' => ['emails.alertes-de-stock'],
            ],
        ],
        'Quatrième série, réponses du 10/10/2026 (societe/reponses-serie4.md)' => [
            'S1' => [
                'decision' => 'Arrivée des membres : création directe, avec un mot de passe à changer à la première connexion ; un compte d\'une autre société ne se rattache pas (note de l\'éditeur).',
                'regles' => ['comptes.premier-mot-de-passe', 'comptes.un-compte-une-societe'],
            ],
            'S2' => [
                'decision' => 'Connexion SUPER PDP par société : une connexion par société, faite par le propriétaire, une adresse de réception par magasin ; attribution automatique au magasin que désignent avec certitude le SIRET destinataire, l\'adresse électronique ou le code de routage, la liste « À attribuer » pour le reste, chaque attribution journalisée (note de l\'éditeur).',
                'a_venir' => 'Étape 2 (SUPER PDP) : plan SUPER PDP révisé par le lot 21 selon cette réponse.',
            ],
            'S3' => [
                'decision' => 'Adresse du siège sur les factures : enregistrée sur la société, exigée avant une facture à un professionnel, pas répétée quand elle est celle du magasin, figée à l\'émission.',
                'regles' => ['documents.identite-legale-complete', 'documents.client-fige-et-facture-immuable'],
            ],
            'S4' => [
                'decision' => 'Capital social : sur la société, exigé et imprimé pour les formes commerciales, jamais pour un entrepreneur individuel, figé à l\'émission.',
                'regles' => ['documents.identite-legale-complete'],
            ],
            'S5' => [
                'decision' => 'Entrepreneur individuel (micro-entrepreneur compris) : mention « EI », pas de capital, adresse de l\'entreprise à la place du siège, plusieurs établissements sous son SIREN.',
                'regles' => ['documents.identite-legale-complete'],
            ],
            'S6' => [
                'decision' => 'Vérification de l\'identité de la société : contrôle au répertoire Sirene à l\'inscription et à chaque nouveau magasin, opérations commerciales réelles désactivées avant la validation, démonstration ; vérification par courrier (note de l\'éditeur, puis décision du 19/10/2026 sur le courrier recommandé).',
                'regles' => ['verification.controle-sirene-et-territoire', 'verification.avant-la-validation', 'verification.courrier-recommande'],
                'remplacee' => 'Remplacée en partie par la décision de l\'éditeur du 15/11/2026 en soirée, reprise le 16/11/2026 vers 10 h (Q2, cahier DEMO-COPIE) : le magasin de démonstration du compte réel est retiré ; la société s\'essaiera dans sa copie, sur le site de démonstration (lots DEMO-COPIE-2 et DEMO-COPIE-3).',
            ],
            'S7' => [
                'decision' => 'SIREN usurpé et SIRET saisi par erreur : procédure de l\'éditeur sur justificatif, documents jamais modifiés, SIREN et SIRET libérés, tout journalisé ; vérification par courrier recommandé (note de l\'éditeur).',
                'regles' => ['societe.siren-definitif-et-procedure', 'statuts.jamais-supprimes'],
            ],
            'S8' => [
                'decision' => 'Qui ferme et qui rouvre un magasin : la société elle-même ; l\'abonnement s\'arrête à la fermeture et reprend à la réouverture (note de l\'éditeur ; facturation à l\'étape 12, périodes d\'activité tenues dès l\'étape 1).',
                'regles' => ['statuts.fermer-et-rouvrir', 'caisse.fermeture-et-reouverture-du-magasin'],
            ],
            'S9' => [
                'decision' => 'Fin de la caisse d\'un magasin fermé : journées en attente clôturées à la fermeture, plus de ticket Z ; clôtures et archive finales à une fermeture définitive (étape 3).',
                'regles' => ['caisse.fermeture-et-reouverture-du-magasin'],
            ],
            'S10' => [
                'decision' => 'Transfert d\'un établissement à une autre société : rien ne suit ; la société qui reprend saisit son catalogue et fait un inventaire d\'ouverture ; le stock du magasin cédé sort au coût moyen, journalisé.',
                'regles' => ['societe.cession-de-l-activite', 'statuts.ceder-un-magasin'],
            ],
            'S11' => [
                'decision' => 'SIREN corrigé après le premier document : pas de correction ordinaire ; vérification avant tout document réel, SIREN verrouillé ; erreur ou usurpation découverte après la validation : procédure réservée à l\'éditeur, justificatifs, traçabilité, examen des documents (note de l\'éditeur).',
                'regles' => ['societe.siren-definitif-et-procedure', 'societe.regularisation-apres-correction-du-siren'],
            ],
            'S12' => [
                'decision' => 'Retirer le paquet spatie/laravel-permission : retiré, les autorisations de PILIQI rangées avec leur référentiel en base.',
                'regles' => ['outillage.aucun-paquet-inutilise', 'type.familles-d-autorisations'],
            ],
            'S13' => [
                'decision' => 'Adresses IP et navigateurs du journal d\'audit : rangés à part, jamais dans un contenu signé, effacés après 1 an.',
                'regles' => ['audit.traces-a-part-sans-donnee-inutile'],
            ],
            'S14' => [
                'decision' => 'Changement légal de la date de fin d\'exercice : procédure de l\'éditeur sur procès-verbal, jamais rétroactive, journalisée dans chaque magasin.',
                'regles' => ['caisse.exercice-de-la-societe'],
            ],
            'V1-1' => [
                'decision' => 'Interprétation 1 contestée : un membre est strictement rattaché au magasin où il encaisse au moment de la vente, la caisse sait toujours dans quel magasin et par qui (note de l\'éditeur) ; devenu un compte par magasin pour chaque membre (avenant S8V-A4c).',
                'regles' => ['comptes.tracabilite-des-ventes', 'comptes.un-compte-de-membre-un-magasin'],
            ],
            'V1-2' => [
                'decision' => 'Interprétation 2 contestée : l\'administrateur n\'a pas d\'office accès à toute la société ; le propriétaire choisit à la carte ses magasins et ses autorisations (note de l\'éditeur).',
                'regles' => ['comptes.administrateurs-du-proprietaire'],
            ],
            'V1-3' => [
                'decision' => 'Le responsable remplace l\'ancien administrateur de magasin ; une alerte de stock va à toute personne autorisée dans le magasin ; les factures reçues relèvent de l\'administrateur autorisé de la société.',
                'regles' => ['comptes.responsables', 'emails.alertes-de-stock'],
            ],
            'V1-4' => [
                'decision' => 'L\'établissement principal n\'est qu\'une indication, sans aucun effet.',
                'regles' => ['societe.parametres-locaux-du-magasin', 'societe.identite-et-reglages-communs'],
            ],
            'V1-5' => [
                'decision' => 'Une société suspendue ou résiliée se comporte comme un magasin suspendu ou fermé : lecture seule ; son équipe reste gérable.',
                'regles' => ['statuts.societe-suspendue'],
            ],
            'V1-6' => [
                'decision' => 'Aucun écran ne change le statut d\'une société avant l\'administration de l\'éditeur.',
                'a_venir' => 'Étape 13 (administration de l\'éditeur) : suspension, résiliation et réactivation d\'une société.',
            ],
            'V1-7' => [
                'decision' => 'Le journal d\'audit est consultable par le propriétaire seul.',
                'regles' => ['audit.consultable-par-le-proprietaire-seul'],
            ],
            'V1-8' => [
                'decision' => 'Le propriétaire transmet lui-même la propriété à un administrateur actif ; le transfert forcé par l\'éditeur vient à l\'étape 13.',
                'regles' => ['comptes.transmission-de-la-propriete'],
            ],
            'V1-9' => [
                'decision' => 'Une personne retirée d\'une société peut rejoindre une autre société avec le même compte ; un magasin ne change jamais de société.',
                'regles' => ['statuts.ceder-un-magasin'],
                'remplacee' => 'Remplacée en partie par la série 6 et l\'avenant A4 (CLAUDE.md, « Comptes et équipe ») : un compte appartient pour toujours à une seule société ; une personne qui rejoint une autre société y reçoit un nouveau compte. Qu\'un magasin ne change jamais de société tient : une activité reprise s\'ouvre dans le compte de l\'autre société, et le magasin cédé se ferme.',
            ],
            'V1-10' => [
                'decision' => 'L\'e-mail et le téléphone du magasin sont des réglages du magasin.',
                'regles' => ['societe.parametres-locaux-du-magasin'],
            ],
            'V1-11' => [
                'decision' => 'Un changement de SIRET prend effet le jour même ; un déménagement qui change le territoire de TVA passe par un nouveau magasin.',
                'regles' => ['societe.changement-de-siret'],
            ],
            'V1-12' => [
                'decision' => 'La double authentification des propriétaires et administrateurs est reportée à la mise en production.',
                'a_venir' => 'Étape 15 (mise en production) : double authentification des propriétaires et administrateurs.',
            ],
            'V2-1' => [
                'decision' => 'PostgreSQL en production, SQLite pour le développement et les tests rapides, la suite sur les deux.',
                'remplacee' => 'Remplacée par la décision de l\'éditeur du 08/11/2026 (D55) : PostgreSQL seul, en production, en développement, pour les tests et en CI.',
            ],
            'V2-2' => [
                'decision' => 'Une adresse e-mail s\'enregistre et se compare en minuscules.',
                'regles' => ['comptes.adresses-en-minuscules'],
            ],
            'V2-3' => [
                'decision' => 'Les recherches ignorent la casse et les accents.',
                'regles' => ['fiches.recherches-sans-casse-ni-accents'],
            ],
            'V2-4' => [
                'decision' => 'Une référence produit est unique dans le magasin sans tenir compte de la casse.',
                'regles' => ['fiches.reference-produit-unique'],
            ],
            'V2-5' => [
                'decision' => 'Devis : un brouillon à la validité dépassée ne s\'envoie pas ; un devis envoyé échu est expiré dès l\'échéance ; un devis repassé en brouillon perd sa date d\'émission et son PDF l\'indique.',
                'regles' => ['documents.devis'],
            ],
            'T1' => [
                'decision' => 'Place de la campagne : campagne initiale juste après l\'architecture société et les lots de décisions.',
                'a_venir' => 'Étape 1 bis (campagne de tests initiale), relancée aux étapes 2, 3, 5, 9 et 13 ; scénarios dans campagne/strategie/finale.md.',
            ],
            'T2' => [
                'decision' => 'Volume des données fictives : sur cette machine au plus grand volume qu\'elle tient, résultats au-delà signalés comme extrapolés ; campagne finale sur une machine dédiée.',
                'a_venir' => 'Étape 1 bis (campagne de tests initiale) et étape 15 (campagne finale).',
            ],
            'T3' => [
                'decision' => 'Configuration testée : d\'abord la configuration actuelle, puis Redis.',
                'a_venir' => 'Étape 1 bis (campagne de tests initiale).',
            ],
            'T4' => [
                'decision' => 'Composition des équipes fictives : par société un propriétaire, des administrateurs avec et sans vente ; par magasin un responsable et deux vendeurs, dont une même personne dans deux magasins ; comptes d\'entraînement ; un cabinet vérifié lié à deux sociétés.',
                'a_venir' => 'Étape 1 bis (campagne de tests initiale) ; composition écrite dans la feuille de route de CLAUDE.md ; les comptes du magasin de démonstration n\'existent plus depuis la décision de l\'éditeur du 15/11/2026 en soirée, reprise le 16/11/2026 vers 10 h (Q2, cahier DEMO-COPIE) : le magasin de démonstration du compte réel est retiré : la campagne s\'exerce dans les copies (lots DEMO-COPIE-2 et DEMO-COPIE-3).',
            ],
            'T5' => [
                'decision' => 'Gravité des anomalies : Claude classe et corrige, le rapport montre chaque classement, l\'éditeur ne valide que le déclassement d\'une anomalie bloquante.',
                'hors_logiciel' => 'Façon de mener la campagne (étape 1 bis), écrite dans la feuille de route de CLAUDE.md.',
            ],
            'T6' => [
                'decision' => 'Publication des preuves : après chaque palier, dans une page privée, avec leur empreinte enregistrée dans le dépôt.',
                'hors_logiciel' => 'Façon de mener la campagne (étape 1 bis), écrite dans la feuille de route de CLAUDE.md.',
            ],
            'R1' => [
                'decision' => 'Vente au-delà du stock : refusée, sauf pour qui a « vendre sans stock », avertissement, alerte, quantité négative visible, ventes simultanées cohérentes (note de l\'éditeur).',
                'regles' => ['achats.vente-sans-stock'],
            ],
            'R2' => [
                'decision' => 'Remises et prix des lignes de service : autorisation « accorder des remises et fixer le prix d\'un service ».',
                'regles' => ['prix.remises-et-prix'],
            ],
            'R3' => [
                'decision' => 'Demande répétée après une réponse perdue : un jeton unique par action, lié au contenu, le résultat déjà enregistré renvoyé sans doublon.',
                'regles' => ['demandes-repetees.jeton-unique', 'demandes-repetees.autres-gestes'],
            ],
            'R4' => [
                'decision' => 'Répartition de la TVA d\'un taux sur ses lignes : par cumul, dans l\'ordre des lignes.',
                'remplacee' => 'Remplacée le 14/11/2026 par la règle (b) (REGLE-B-14-11) : la TVA de chaque ligne s\'arrondit sur son TTC, et un centime par ligne au plus ramène la TVA de chaque taux à celle de son TTC.',
            ],
            'R5' => [
                'decision' => 'Caisse personnelle restée ouverte : la clôture du jour n\'est jamais bloquée et la ferme d\'office ; minuit ferme celle qui ne l\'a pas été (note de l\'éditeur).',
                'regles' => ['caisse.cloture-jamais-bloquee'],
            ],
        ],
        'Cinquième série, réponses du 11/10/2026 (societe/reponses-serie5.md)' => [
            'Q1' => [
                'decision' => 'Prix d\'une ligne de produit : seul qui a « accorder des remises et fixer le prix d\'un service » met sur une ligne de produit un autre prix que sa fiche.',
                'regles' => ['prix.remises-et-prix'],
            ],
            'Q2' => [
                'decision' => 'Deux caisses : une personne n\'encaisse que dans un magasin à la fois et ferme sa caisse d\'un magasin avant d\'encaisser dans un autre.',
                'regles' => ['comptes.une-caisse-a-la-fois'],
                'remplacee' => 'Remplacée en partie par l\'avenant A4 (CLAUDE.md, « Comptes et équipe ») : la règle vaut par compte autorisé à vendre, et une personne qui a un compte dans deux magasins peut avoir une caisse ouverte avec chacun.',
            ],
            'Q3' => [
                'decision' => 'Verrou du SIREN : il se corrige librement avant la validation de la société et se verrouille à sa validation.',
                'remplacee' => 'Remplacée par la décision de l\'éditeur du 19/10/2026 sur la vérification par courrier et par CLAUDE.md : le SIREN d\'une société ne change jamais ; une inscription faite sous un SIREN erroné se clôt faute de code, ce qui libère ce SIREN.',
            ],
            'Q4' => [
                'decision' => 'Durées du journal d\'audit : opérations, réglages et procédures 10 ans ; gestion des accès 5 ans ; vérifications de la société et codes de courrier 5 ans après la fin de la relation ; IP et navigateur 1 an.',
                'regles' => ['caisse.conservation-et-effacements', 'audit.traces-a-part-sans-donnee-inutile'],
            ],
            'Q5' => [
                'decision' => 'Adresse prise à l\'insu de la personne : un compte jamais utilisé peut être refusé par la personne à sa première connexion.',
                'remplacee' => 'Remplacée par l\'avenant A4 et l\'avenant S8V-A4c (CLAUDE.md, « Comptes et équipe ») : seule l\'adresse du propriétaire sert à se connecter ; celle d\'un autre compte n\'est qu\'un contact facultatif que la personne renseigne elle-même, et qui peut être celle de plusieurs comptes.',
            ],
            'Q6' => [
                'decision' => 'Avoir de régularisation après correction exceptionnelle du SIREN : il reprend l\'émetteur figé de la facture d\'origine avec sa mention ; la facture rectificative porte le nouveau SIREN.',
                'regles' => ['societe.regularisation-apres-correction-du-siren'],
            ],
            'Q7' => [
                'decision' => 'Fermeture temporaire : elle ne clôture que ses journées et arrête les tickets Z ; clôtures mensuelle et de l\'exercice et archive finales seulement pour une fermeture définitive (étape 3).',
                'regles' => ['caisse.fermeture-et-reouverture-du-magasin'],
            ],
        ],
        'Série 6, réponses du 11/10/2026 (societe/reponses-serie6.md) et compléments de l\'avenant A4 (societe/avenant-A4-complements.md)' => [
            'roles' => [
                'decision' => 'Organisation de l\'équipe : le propriétaire peut tout faire sans vérification d\'autorisation et seul crée les administrateurs ; l\'administrateur gère la société sans créer de responsables sauf autorisation du propriétaire ; le responsable a tous les droits dans son magasin et crée ses vendeurs ; le vendeur est limité à son magasin.',
                'regles' => ['comptes.proprietaire-sans-vente', 'comptes.administrateurs-du-proprietaire', 'comptes.nomination-des-responsables', 'comptes.responsables'],
            ],
            'responsables-par-magasin' => [
                'decision' => 'Plusieurs responsables par magasin, tous avec tous les droits du magasin ; une même personne peut être responsable de plusieurs magasins.',
                'regles' => ['comptes.responsables'],
            ],
            'droits-du-responsable' => [
                'decision' => 'Le responsable a tout le magasin, pas la société.',
                'regles' => ['comptes.responsables', 'comptes.gestes-reserves-au-proprietaire'],
            ],
            'membres-crees-par-le-responsable' => [
                'decision' => 'Le responsable crée aussi les observateurs de son magasin et leur coche des autorisations du magasin ; le propriétaire le peut aussi.',
                'regles' => ['comptes.responsables', 'comptes.un-compte-de-membre-un-magasin'],
            ],
            'administrateur-nomme-et-retire' => [
                'decision' => 'L\'administrateur autorisé nomme et retire les responsables, seulement dans les magasins auxquels il a accès, jamais le propriétaire ni un administrateur.',
                'regles' => ['comptes.nomination-des-responsables', 'comptes.administrateur-et-responsables'],
            ],
            'refus-d-un-compte' => [
                'decision' => 'Un compte créé par une société peut être refusé tant que son adresse n\'a jamais été confirmée.',
                'remplacee' => 'Remplacée par l\'avenant S8V-A4c (CLAUDE.md, « Comptes et équipe ») : un compte non propriétaire se connecte par son identifiant, son adresse n\'est qu\'un contact que la personne renseigne elle-même ; personne ne prend l\'adresse d\'un autre, et il n\'y a plus de compte à refuser.',
            ],
            'e-mail-reverifie' => [
                'decision' => 'Un e-mail demandé par une personne qui perd son accès avant l\'envoi ne part pas ; le propriétaire est prévenu.',
                'regles' => ['comptes.e-mail-reverifie-a-l-envoi'],
            ],
            'spatie' => [
                'decision' => 'Retrait de spatie/laravel-permission (décision déléguée à Claude) : PILIQI a son propre système d\'autorisations.',
                'regles' => ['outillage.aucun-paquet-inutilise', 'type.familles-d-autorisations'],
            ],
            'expert-comptable-du-proprietaire' => [
                'decision' => 'L\'expert-comptable de la société est créé uniquement par le propriétaire, qui seul peut le retirer (précision corrigée de l\'éditeur).',
                'regles' => ['cabinets.comptes-de-l-expert-comptable-declare'],
            ],
            'expert-comptable-en-lecture' => [
                'decision' => 'L\'expert-comptable voit tous les magasins de la société, présents et futurs, en lecture seule : il ne vend, ne modifie et ne supprime rien.',
                'regles' => ['cabinets.comptes-de-l-expert-comptable-declare', 'cabinets.autorisations-accordees-par-le-client'],
            ],
            'un-seul-role-d-expert-comptable' => [
                'decision' => 'Plus de rôle « comptable » de magasin : un seul rôle d\'expert-comptable de société.',
                'regles' => ['cabinets.comptes-de-l-expert-comptable-declare'],
            ],
            'export-comptable' => [
                'decision' => 'L\'expert-comptable produit et télécharge lui-même l\'export comptable de la société, chaque export inscrit au journal d\'audit.',
                'a_venir' => 'Étape 5 (comptabilité) : export comptable de la société (FEC).',
            ],
            'inscription-sans-magasin' => [
                'decision' => 'Inscription sans magasin : tous les magasins se créent ensuite dans l\'espace de la société, en choisissant l\'établissement dans la liste Sirene des établissements actifs du SIREN.',
                'regles' => ['societe.magasins-crees-dans-l-espace-de-la-societe', 'societe.liste-des-etablissements'],
            ],
            'plusieurs-experts-comptables' => [
                'decision' => 'Plusieurs experts-comptables : chaque personne du cabinet a son propre compte, créé et retiré par le propriétaire seul, et signe ses propres consultations.',
                'regles' => ['cabinets.comptes-de-l-expert-comptable-declare', 'cabinets.au-nom-de-la-personne-et-du-cabinet'],
            ],
            'nomination-immediate' => [
                'decision' => 'La nomination d\'un responsable par un administrateur autorisé prend effet tout de suite ; le propriétaire, prévenu, peut l\'annuler en un clic ; l\'administrateur peut annuler sa propre nomination faite par erreur.',
                'regles' => ['comptes.nomination-des-responsables'],
            ],
            'personne-dans-deux-magasins' => [
                'decision' => 'Seul le propriétaire affecte une même personne à plusieurs magasins ; un responsable ne gère que les comptes de son magasin.',
                'remplacee' => 'Remplacée par l\'avenant S8V-A4c (CLAUDE.md, « Comptes et équipe ») : un compte de membre ne vaut que pour un magasin ; une personne qui travaille dans deux magasins a un compte dans chacun, créé par qui peut y créer ce rôle ; un responsable ne voit ni ne touche jamais les comptes d\'un autre magasin.',
            ],
            'complement-1' => [
                'decision' => 'Compléments de l\'avenant A4, point 1 : plusieurs experts-comptables par société, chacun son compte, en lecture seule sur tous les magasins réels.',
                'regles' => ['cabinets.comptes-de-l-expert-comptable-declare'],
            ],
            'complement-2' => [
                'decision' => 'Compléments de l\'avenant A4, point 2 : nomination immédiate d\'un responsable par un administrateur autorisé, annulable en un clic par le propriétaire.',
                'regles' => ['comptes.nomination-des-responsables'],
            ],
            'complement-3' => [
                'decision' => 'Compléments de l\'avenant A4, point 3 : seul le propriétaire affecte une même personne à plusieurs magasins.',
                'remplacee' => 'Remplacée par l\'avenant S8V-A4c : un compte par magasin pour chaque membre (voir « personne-dans-deux-magasins »).',
            ],
            'complement-4' => [
                'decision' => 'Compléments de l\'avenant A4, point 4 : inscription sans magasin, traitée au lot A4b.',
                'regles' => ['societe.magasins-crees-dans-l-espace-de-la-societe'],
            ],
        ],
        'Série 8, réponses du 17/10/2026 et précisions des 17 et 18/10/2026 (serie8/reponses-serie8.md)' => [
            'Q1-a' => [
                'decision' => 'Un seul calcul pour toutes les ventes, particuliers et professionnels, depuis les prix TTC.',
                'regles' => ['prix.calcul-depuis-le-ttc'],
            ],
            'Q2' => [
                'decision' => 'Un demi-centime exact arrondit le HT au centime supérieur (2,97 € TTC à 20 % : 2,48 € HT et 0,49 € de TVA).',
                'regles' => ['prix.calcul-depuis-le-ttc'],
            ],
            'Q1-b' => [
                'decision' => 'Le PU HT exact, PU TTC ÷ (1 + taux), enregistré avec au plus six décimales, signé, imprimé avec ses décimales utiles ; quantité × PU HT retombe sur le total HT à moins de deux centimes.',
                'regles' => ['prix.pu-ht-a-six-decimales', 'documents.colonnes-ht-ou-ttc'],
                'remplacee' => 'Remplacée en partie le 14/11/2026 (DEMO-V-PU-HT-14-11) : le PU HT reste enregistré et signé avec six décimales, celui de la facture électronique, mais il s\'affiche et s\'imprime comme celui d\'un article, PU TTC moins sa TVA arrondie au centime.',
            ],
            'Q5' => [
                'decision' => 'Le PDF imprime les règlements reçus à l\'émission ; les paiements reçus ensuite restent sur la fiche, avec leur mode.',
                'regles' => ['documents.reglements-imprimes-et-recus'],
            ],
            'P3' => [
                'decision' => 'Ticket en TTC (référence, désignation, quantité, PU TTC, remise, taux, total TTC, puis le tableau de TVA) ; une facture passe aux colonnes HT.',
                'regles' => ['documents.colonnes-ht-ou-ttc', 'documents.pdf-en-a4'],
            ],
            'Q3-a' => [
                'decision' => 'Les autorisations de l\'administrateur se donnent à l\'ouverture de son compte ; il gère et contrôle, il ne vend que si le propriétaire le lui coche (notes de l\'éditeur).',
                'regles' => ['comptes.administrateur-sans-vente-par-defaut', 'comptes.administrateurs-du-proprietaire'],
            ],
            'Q3-b' => [
                'decision' => 'Un administrateur autorisé garde la contre-passation d\'un paiement erroné et l\'envoi ou la relance d\'un document déjà émis.',
                'regles' => ['comptes.administrateur-sans-vente-par-defaut', 'paiements.contre-passation'],
            ],
            'Q3-c' => [
                'decision' => 'Un administrateur autorisé fixe le prix de référence d\'une prestation au catalogue.',
                'regles' => ['prix.remises-et-prix'],
            ],
            'P7' => [
                'decision' => 'Dans l\'espace de la société, une page réunit les relevés et les caisses encore ouvertes de tous les magasins de la portée de la personne.',
                'regles' => ['caisse.menu-ma-caisse-ou-les-caisses'],
            ],
            'Q4-a' => [
                'decision' => 'L\'identifiant est un nombre de 8 chiffres tiré au hasard, jamais une suite, unique dans tout le logiciel (note de l\'éditeur).',
                'regles' => ['comptes.identifiant-de-huit-chiffres'],
            ],
            'Q4-b' => [
                'decision' => 'Le propriétaire se connecte avec son adresse ou son identifiant, tous les autres avec leur identifiant et leur mot de passe ; un oubli se règle auprès du propriétaire ou de qui peut redonner l\'accès (note de l\'éditeur).',
                'regles' => ['comptes.connexion-par-identifiant', 'comptes.acces-redonne'],
            ],
            'Q4-c' => [
                'decision' => 'Un compte appartient à une seule société et n\'est jamais transféré ; une personne qui rejoint une nouvelle société y reçoit un nouveau compte (note de l\'éditeur).',
                'regles' => ['comptes.un-compte-une-societe'],
            ],
            'Q4-d' => [
                'decision' => 'L\'accès d\'un responsable se renouvelle aussi par un administrateur autorisé à nommer les responsables, la personne présente tapant elle-même son mot de passe, le propriétaire prévenu.',
                'regles' => ['comptes.acces-redonne'],
            ],
            'Q4-e' => [
                'decision' => 'Le propriétaire ne vend pas : il supervise ; « une caisse à la fois » vaut pour les comptes qui vendent (note de l\'éditeur).',
                'regles' => ['comptes.proprietaire-sans-vente', 'comptes.une-caisse-a-la-fois'],
            ],
            'Q4-f' => [
                'decision' => 'Les comptes d\'un magasin cédé ou fermé définitivement sont gardés.',
                'regles' => ['comptes.magasin-cede-ou-ferme'],
            ],
            'Q4-g' => [
                'decision' => 'Comptes d\'entraînement dans le magasin de démonstration, créés par le propriétaire ou un responsable, retirés à sa fermeture.',
                'remplacee' => 'Remplacée par la décision de l\'éditeur du 15/11/2026 en soirée, reprise le 16/11/2026 vers 10 h (Q2, cahier DEMO-COPIE) : le magasin de démonstration du compte réel est retiré, et ses comptes avec lui.',
            ],
            'Q4-h' => [
                'decision' => 'Le propriétaire ne réalise pas de ventes en caisse : les ventes sont faites par les responsables, les vendeurs et qui en a l\'autorisation (note de l\'éditeur ; depuis la décision du 12/11/2026, il vend dans le magasin de démonstration).',
                'regles' => ['comptes.proprietaire-sans-vente', 'vendeurs.qui-vend'],
                'remplacee' => 'Remplacée en partie par la décision de l\'éditeur du 15/11/2026 en soirée, reprise le 16/11/2026 vers 10 h (Q2, cahier DEMO-COPIE) : le magasin de démonstration du compte réel est retiré : le propriétaire ne vend plus nulle part.',
            ],
            'Q4-i' => [
                'decision' => 'Le premier mot de passe est l\'identifiant ; l\'utilisateur le change ensuite depuis son profil (note de l\'éditeur).',
                'regles' => ['comptes.premier-mot-de-passe'],
            ],
            'Q4-j' => [
                'decision' => 'Un administrateur autorisé crée un compte de responsable et en connaît le mot de passe provisoire ; le propriétaire est prévenu de chaque compte créé et de sa première connexion.',
                'regles' => ['comptes.nomination-des-responsables', 'comptes.premiere-connexion-signalee'],
            ],
            'Q4-k' => [
                'decision' => 'Un changement de rôle garde le compte, son identifiant et son historique ; seuls le rôle et les autorisations changent (note de l\'éditeur).',
                'regles' => ['comptes.changement-de-role'],
            ],
            'Q6' => [
                'decision' => 'Un bon d\'avoir s\'utilise à la caisse (vente de tout client) et sur un ticket du client comptoir resté dû, jamais sur une facture faite depuis « Factures ».',
                'regles' => ['paiements.bon-d-avoir'],
            ],
            'Q7' => [
                'decision' => 'Paiements mixtes : une vente ou une facture se règle par plusieurs moyens à la fois (note de l\'éditeur).',
                'regles' => ['paiements.plusieurs-modes', 'paiements.mode-avoir'],
            ],
            'Q8' => [
                'decision' => 'La baisse du prix d\'une ligne avant validation s\'inscrit au journal des événements, avec le prix d\'avant et d\'après.',
                'regles' => ['caisse.journal-des-evenements'],
            ],
            'Q13' => [
                'decision' => 'Une prestation de services réglée par un crédit d\'avoir compte comme encaissée à la date où le crédit est utilisé, sauf l\'avoir de régularisation.',
                'regles' => ['pdp.e-reporting-et-encaissements-des-services'],
            ],
            'Q14' => [
                'decision' => 'Les cinq modes seulement (et « Avoir », usage d\'un crédit), sans moyen propre au magasin.',
                'regles' => ['paiements.plusieurs-modes', 'paiements.mode-avoir'],
            ],
            'Q9' => [
                'decision' => 'Le coût et le bénéfice ne s\'affichent qu\'à qui voit la valeur du stock.',
                'regles' => ['achats.cout-visible-avec-la-valeur-du-stock'],
            ],
            'Q10-a' => [
                'decision' => 'On ne retourne au fournisseur que ce qui est encore en stock.',
                'regles' => ['achats.avoir-fournisseur'],
            ],
            'Q10-b' => [
                'decision' => 'Pas d\'avoir fournisseur sans retour de marchandise pour l\'instant.',
                'regles' => ['achats.avoir-fournisseur'],
            ],
            'Q11-a' => [
                'decision' => 'L\'inventaire d\'ouverture se saisit jusqu\'à la première vente du magasin.',
                'regles' => ['achats.inventaire-d-ouverture'],
            ],
            'Q11-b' => [
                'decision' => 'Par une personne autorisée à valider les achats et à créer des produits.',
                'regles' => ['achats.inventaire-d-ouverture'],
            ],
            'Q12' => [
                'decision' => 'Aucune facture d\'achat de marchandises ne se valide sans sa pièce jointe.',
                'remplacee' => 'Remplacée par la décision de l\'éditeur F1 = b (lot EX, decision-ex.md) : sans sa pièce, une facture d\'achat se valide mais reste marquée « pièce du fournisseur manquante » dans « À faire » jusqu\'à ce qu\'elle soit jointe.',
            ],
            'P8' => [
                'decision' => 'La pièce jointe des factures d\'achat arrive avec le moteur de TVA (lot CH1).',
                'remplacee' => 'Remplacée par le lot EX (pièces du fournisseur), fait avant le moteur de TVA : voir la règle achats.piece-du-fournisseur.',
            ],
            'M1' => [
                'decision' => 'Un magasin fermé, temporairement ou pour cessation, se cède sans être rouvert ni recontrôlé, par le propriétaire seul (nom retapé, mot de passe redemandé), son stock sortant au coût moyen.',
                'regles' => ['statuts.ceder-un-magasin', 'societe.cession-de-l-activite'],
            ],
            'M2' => [
                'decision' => 'Avant la validation de la société, un magasin fermé se rouvre après le contrôle au répertoire Sirene, sans période d\'activité tant que la société n\'est pas validée ; il ne se cède pas avant.',
                'regles' => ['statuts.fermer-et-rouvrir', 'statuts.ceder-un-magasin'],
            ],
            'precision-1' => [
                'decision' => 'Le propriétaire ne vend jamais (hors du magasin de démonstration depuis le 12/11/2026) ; un entrepreneur qui vend lui-même se crée un compte de responsable.',
                'regles' => ['comptes.proprietaire-sans-vente'],
                'remplacee' => 'Remplacée en partie par la décision de l\'éditeur du 15/11/2026 en soirée, reprise le 16/11/2026 vers 10 h (Q2, cahier DEMO-COPIE) : le magasin de démonstration du compte réel est retiré : la part « jamais le propriétaire » tient, sans exception.',
            ],
            'precision-2' => [
                'decision' => 'Un vendeur qui travaille dans deux magasins de la même société a un compte et un identifiant par magasin.',
                'regles' => ['comptes.un-compte-de-membre-un-magasin', 'produit.une-personne-deux-comptes'],
            ],
            'precision-3' => [
                'decision' => 'Le mot de passe donné à la création est égal à l\'identifiant.',
                'regles' => ['comptes.premier-mot-de-passe'],
            ],
            'precision-4' => [
                'decision' => 'L\'accès d\'un vendeur ou d\'un observateur se redonne aussi par un administrateur que le propriétaire y autorise, dans les magasins réels de sa portée.',
                'regles' => ['comptes.acces-redonne'],
            ],
            'precision-5' => [
                'decision' => 'Le changement du premier mot de passe est facultatif pour un vendeur ou un observateur ; une alerte le conseille à la première connexion (précision du 18/10/2026).',
                'regles' => ['comptes.premier-mot-de-passe'],
            ],
            'Q-V1' => [
                'decision' => 'L\'avoir et le devis ne sont pas des ventes : le propriétaire fait les retours et les devis, précochés pour un administrateur.',
                'regles' => ['comptes.proprietaire-sans-vente', 'comptes.administrateur-sans-vente-par-defaut'],
            ],
            'Q-V2' => [
                'decision' => 'Une autorisation à part, « noter les preuves d\'exonération et les bordereaux de détaxe ».',
                'regles' => ['hors-france.preuves-d-export', 'hors-france.detaxe'],
            ],
            'Q-A' => [
                'decision' => 'Le mot de passe égal à l\'identifiant n\'ouvre le compte que depuis un poste du magasin reconnu, et les essais manqués font attendre.',
                'regles' => ['comptes.poste-reconnu', 'comptes.essais-de-connexion'],
            ],
        ],
        'Décision du 19/10/2026 : vérification des sociétés par courrier recommandé (serie8/decision-verification-courrier.md)' => [
            '1' => [
                'decision' => 'Un SIREN n\'appartient qu\'à une seule société dans tout PILIQI ; la page d\'inscription dit seulement que ce SIREN ne peut pas être inscrit.',
                'regles' => ['verification.siren-unique-et-inscription', 'protocole.unicites-limitees'],
            ],
            '2-A1' => [
                'decision' => 'Inscription par le SIREN, l\'adresse e-mail et le mot de passe du propriétaire, rien de plus ; l\'adresse se confirme par le lien d\'inscription, valable 24 heures.',
                'regles' => ['verification.siren-unique-et-inscription', 'comptes.inscription-par-lien'],
            ],
            '3' => [
                'decision' => 'Une fois l\'adresse confirmée : contrôle au répertoire Sirene, lecture au registre national des entreprises du représentant légal et de l\'adresse du siège, envoi aussitôt de la lettre recommandée.',
                'regles' => ['verification.courrier-recommande'],
            ],
            '4-B1' => [
                'decision' => 'Au nom du représentant légal inscrit au registre, à l\'adresse officielle du siège ; une personne morale dirigeante, à l\'attention de son représentant.',
                'regles' => ['verification.courrier-recommande'],
            ],
            '5' => [
                'decision' => 'Remise contre signature du destinataire en personne, option portée par l\'interface d\'envoi (condition à confirmer avec La Poste lors du contrat).',
                'regles' => ['verification.courrier-recommande'],
            ],
            '6' => [
                'decision' => 'Un code unique, à usage unique, valable 30 jours, et un QR code qui ouvre la page où le saisir sans contenir le code.',
                'regles' => ['verification.courrier-recommande', 'verification.saisie-du-code'],
            ],
            '7' => [
                'decision' => 'Saisir le code valide la société : seule preuve, sans prestataire de vérification d\'identité, sans accord d\'un dirigeant, sans pièces ni connexion à la plateforme agréée.',
                'regles' => ['verification.saisie-du-code'],
            ],
            '8-C1' => [
                'decision' => 'Une inscription garde le SIREN 30 jours au plus après son dernier courrier ; la personne qui saisit le code devient propriétaire ; sans code, l\'inscription se clôt et libère le SIREN.',
                'regles' => ['verification.saisie-du-code', 'verification.inscription-close-sans-code'],
            ],
            '9-D1' => [
                'decision' => 'Un seul nouveau courrier, au plus tôt 15 jours après le premier, qui annule le premier code ; ensuite l\'éditeur traite le cas à la main, sur pièces.',
                'regles' => ['verification.limite-des-courriers'],
            ],
            '10' => [
                'decision' => 'Un courrier ne part qu\'après la confirmation de l\'adresse, une fois par SIREN tant qu\'une inscription attend, pour une entreprise active, dans la limite d\'inscriptions par adresse IP.',
                'regles' => ['verification.limite-des-courriers'],
            ],
            '11-E2' => [
                'decision' => 'La propriété se transmet à un administrateur par un lien envoyé à son adresse, sans preuve de qualité de représentant.',
                'regles' => ['comptes.transmission-de-la-propriete'],
            ],
            '12' => [
                'decision' => 'Attestations signées dans l\'application par le propriétaire qui a validé la société en saisissant le code, sinon à la main.',
                'regles' => ['comptes.signature-des-attestations'],
            ],
            '13' => [
                'decision' => 'Avant la validation, aucune opération commerciale réelle ; chaque magasin réel, changement de SIRET ou réouverture est contrôlé au répertoire Sirene.',
                'regles' => ['verification.avant-la-validation', 'verification.controle-sirene-et-territoire'],
            ],
            '14' => [
                'decision' => 'Chaque fournisseur externe derrière une interface, avec une implémentation factice, sans clé dans le dépôt.',
                'regles' => ['outillage.fournisseurs-externes-derriere-une-interface'],
            ],
            '15' => [
                'decision' => 'Bibliothèque de QR code bacon/bacon-qr-code, accordée par l\'éditeur le 19/10/2026.',
                'regles' => ['verification.courrier-recommande', 'outillage.aucun-paquet-inutilise'],
            ],
            'exception-cabinet' => [
                'decision' => 'Exception : une société invitée par un cabinet d\'expertise comptable vérifié est validée sans courrier.',
                'regles' => ['cabinets.invitation-d-une-entreprise-non-inscrite'],
            ],
        ],
        'Décision du 19/10/2026 : espace des cabinets d\'expertise comptable (serie8/decision-espace-cabinets.md)' => [
            '1-F1' => [
                'decision' => 'Un cabinet est une société de type « cabinet », inscrite et validée comme toute société, code 69.20Z, inscription à l\'Ordre vérifiée.',
                'regles' => ['cabinets.inscription-et-verification', 'cabinets.rien-avant-d-etre-verifie-et-actif'],
            ],
            '2' => [
                'decision' => 'L\'espace du cabinet : un panneau à lui, la liste de ses clients liés, un tableau de bord, l\'accès à chaque client selon ses autorisations.',
                'regles' => ['cabinets.espace-du-cabinet'],
            ],
            '3-J1' => [
                'decision' => 'Le propriétaire du cabinet crée les comptes de ses collaborateurs et choisit les clients que chacun voit.',
                'regles' => ['cabinets.collaborateurs'],
            ],
            '4a-G2' => [
                'decision' => 'Invitation d\'une entreprise pas encore inscrite par son SIREN et l\'adresse de son futur propriétaire, contrôlée au répertoire Sirene, validée sans courrier.',
                'regles' => ['cabinets.invitation-d-un-siren', 'cabinets.invitation-d-une-entreprise-non-inscrite'],
            ],
            '4b' => [
                'decision' => 'Société déjà inscrite : son propriétaire désigne un cabinet vérifié ou accepte sa demande de rattachement ; l\'invitation expire après 7 jours.',
                'regles' => ['cabinets.societe-deja-inscrite', 'cabinets.limites-des-invitations'],
            ],
            '5-H1' => [
                'decision' => 'Par défaut, le cabinet a toutes les autorisations de consultation dans les magasins réels du client ; le propriétaire du client en retire, et en ajoute parmi les achats et le stock ; jamais la vente.',
                'regles' => ['cabinets.autorisations-accordees-par-le-client'],
            ],
            '6' => [
                'decision' => 'Fin du lien par le propriétaire du client ou du cabinet, aussitôt, sessions comprises, inscrite au journal d\'audit des deux.',
                'regles' => ['cabinets.fin-du-lien'],
            ],
            '7-I1' => [
                'decision' => 'Le compte d\'expert-comptable créé par le propriétaire dans sa société disparaît : l\'expert-comptable entre par le lien de son cabinet.',
                'regles' => ['cabinets.comptes-du-cabinet-chez-le-client', 'cabinets.rattachement-de-la-declaration'],
                'remplacee' => 'Remplacée en partie par la décision du 01/11/2026 (ec2/decision-expert-comptable-societe.md) : tant que son cabinet n\'est pas vérifié, l\'expert-comptable entre par un compte que la société lui crée, déclaré par le SIREN de son cabinet et fermé quand ce cabinet s\'y rattache.',
            ],
            '8-K2' => [
                'decision' => 'Isolation : un cabinet ne voit que ses clients liés et ce que chacun autorise ; un collaborateur, seulement ses clients confiés ; rien d\'un client n\'est visible d\'un autre.',
                'regles' => ['produit.cabinets-isoles', 'cabinets.comptes-du-cabinet-chez-le-client'],
            ],
            '9' => [
                'decision' => 'Facturation d\'un cabinet et des clients qu\'il invite.',
                'a_venir' => 'Étape 12 (abonnements).',
            ],
            '10' => [
                'decision' => 'Typologie des entreprises : l\'espace des cabinets n\'en dépend pas ; un client est une société « Commerce ou atelier » ou « Services, sans vente d\'articles ».',
                'regles' => ['type.choix-a-l-inscription', 'type.cabinet-sans-magasin'],
            ],
        ],
        'Réponses du 24/10/2026 aux points laissés par la relecture du lot V2 (serie8/reponses-v2.md)' => [
            '1' => [
                'decision' => 'Nom du compte inscrit : le nom du représentant légal lu au registre national, ou la dénomination d\'une personne morale dirigeante ; une autre personne qui saisit le code prend le nom du destinataire du courrier ; chacun change son nom dans son profil.',
                'regles' => ['hors.nom-du-compte-inscrit', 'comptes.profil'],
            ],
            '2' => [
                'decision' => 'L\'adresse choisie par une autre personne qui saisit le code ne sert à la connexion et à « Mot de passe oublié » qu\'après confirmation par un lien de 24 heures suivi connecté à ce compte ; en attendant, la personne se connecte avec son identifiant ; un lien expiré se redemande depuis le profil ; une adresse de connexion d\'un autre propriétaire est refusée sans rien révéler et revérifiée à la confirmation.',
                'regles' => ['comptes.adresse-de-connexion-du-proprietaire', 'verification.saisie-du-code'],
            ],
            '3' => [
                'decision' => 'À la clôture de l\'inscription, l\'adresse de son propriétaire cesse d\'être une adresse de connexion : le compte ne se connecte plus qu\'avec son identifiant et l\'adresse peut servir à une nouvelle inscription.',
                'regles' => ['verification.inscription-close-sans-code', 'comptes.adresse-de-connexion-du-proprietaire'],
            ],
            '4' => [
                'decision' => 'Un code n\'est jamais annulé après des saisies fausses ; les essais restent limités par adresse IP et comptés ; le code compte 12 caractères de l\'alphabet de Crockford.',
                'regles' => ['hors.code-du-courrier', 'verification.saisie-du-code'],
            ],
            '5' => [
                'decision' => 'Un propriétaire devenu propriétaire par transmission signe les attestations à la main.',
                'regles' => ['comptes.signature-des-attestations'],
            ],
        ],
        'Réponses du 24/10/2026 aux questions du cahier des charges des cabinets (serie8/reponses-cabinets.md)' => [
            'Q-EC1' => [
                'decision' => 'Le cabinet invite son client par son seul SIREN et un lien envoyé par e-mail qui nomme le cabinet ; le client accepte ou refuse ; une entreprise pas encore inscrite, contrôlée au répertoire Sirene, est validée sans courrier ni QR code ; une société déjà inscrite se rattache par une page qui lui montre ses choix ; le courrier ne sert qu\'aux sociétés qui s\'inscrivent elles-mêmes.',
                'regles' => ['cabinets.invitation-d-un-siren', 'cabinets.invitation-d-une-entreprise-non-inscrite', 'cabinets.societe-deja-inscrite', 'cabinets.rattachement-sans-validation'],
            ],
            'Q-EC1-qui-invite' => [
                'decision' => 'Dans le cabinet, seul son propriétaire invite.',
                'regles' => ['cabinets.invitation-d-un-siren'],
            ],
            'Q-EC2' => [
                'decision' => 'À l\'inscription, un menu fait choisir le type d\'activité de la société (cabinet d\'expertise comptable, services sans stock, activités avec stock), qui ne change plus ensuite.',
                'regles' => ['type.choix-a-l-inscription', 'type.definitif'],
            ],
            'Q-EC3' => [
                'decision' => 'La propriété d\'un cabinet se transmet à un collaborateur actif, aux mêmes conditions qu\'à un administrateur ; l\'ancien propriétaire devient collaborateur, avec tous les clients du cabinet confiés.',
                'regles' => ['cabinets.collaborateurs', 'comptes.transmission-de-la-propriete'],
            ],
            'Q-EC4' => [
                'decision' => 'Choix de Claude, que l\'éditeur peut contester : la fin d\'un lien ne ferme pas les sessions, chacune perd l\'accès à sa requête suivante ; au plus 50 invitations par jour et par cabinet ; le mot de passe est redemandé pour inviter.',
                'regles' => ['cabinets.fin-du-lien', 'cabinets.limites-des-invitations', 'cabinets.invitation-d-un-siren'],
            ],
            'Q-EC5' => [
                'decision' => 'Un cabinet qui n\'est plus vérifié n\'a plus aucun accès à ses clients ni aucun nouveau lien, son propriétaire pouvant seulement mettre fin à ses liens ; sa révocation ou sa radiation met fin à ses liens ; sa suspension ou sa résiliation suspend seulement l\'accès.',
                'regles' => ['cabinets.rien-avant-d-etre-verifie-et-actif', 'cabinets.correction-revocation-radiation'],
            ],
            'Q-EC6' => [
                'decision' => 'Une demande de rattachement sans réponse expire après 7 jours, comme l\'invitation.',
                'regles' => ['cabinets.societe-deja-inscrite', 'cabinets.invitation-d-un-siren'],
            ],
            'Q-EC7' => [
                'decision' => 'Le lien et les demandes d\'une société non validée prennent fin quand son inscription est close sans validation ou quand une autre personne saisit le code du courrier ; le cabinet est prévenu ; le nouveau propriétaire choisit lui-même son cabinet.',
                'regles' => ['cabinets.rattachement-sans-validation'],
            ],
        ],
        'Réponses du 24/10/2026 aux questions des types d\'activité (serie8/reponses-types-activite.md)' => [
            'Q-TA1' => [
                'decision' => 'Le menu ne garde que les activités qui ont besoin de stock et les activités de services sans stock, plus le cabinet d\'expertise comptable ; les métiers du bâtiment s\'inscrivent dans les services, sans règle propre.',
                'regles' => ['type.choix-a-l-inscription', 'type.societe-de-services'],
            ],
            'Q-TA2' => [
                'decision' => 'Une société de services ne passe jamais au type commerce, ni l\'inverse, ni vers ou depuis le cabinet, par aucun écran ni aucune procédure de l\'éditeur.',
                'regles' => ['type.definitif'],
            ],
            'TA-2' => [
                'decision' => 'Aucune exception pour les articles fabriqués : un produit naît seulement d\'une facture d\'achat validée ou d\'un inventaire d\'ouverture.',
                'regles' => ['achats.produit-ne-d-un-achat-ou-d-un-inventaire'],
            ],
            'TA-4' => [
                'decision' => 'Choix de Claude, que l\'éditeur peut contester : l\'assurance professionnelle reste facultative pour tous les types qui ont un magasin, imprimée dans le pied des devis et des factures quand elle est renseignée, et figée à l\'émission.',
                'regles' => ['documents.mentions-et-assurance'],
            ],
        ],
        'Réponses du 25/10/2026 aux questions Q1 à Q3 du lot T2 (t2/reponses-t2.md)' => [
            'Q1' => [
                'decision' => 'Chaque magasin suit l\'heure locale de son territoire : journée de caisse et clôture à minuit local, date de ses documents, année de ses numéros, échéances ; un seul endroit connaît le fuseau, la classe Calendrier.',
                'regles' => ['outillage.heure-locale-du-territoire', 'outillage.seul-le-calendrier-connait-un-fuseau', 'caisse.calendrier-du-magasin'],
            ],
            'Q2' => [
                'decision' => 'Un délai en jours est la même heure, n jours plus tard.',
                'regles' => ['outillage.seul-le-calendrier-connait-un-fuseau'],
            ],
            'Q3' => [
                'decision' => 'Pendant l\'heure répétée, seuls le journal des événements et le journal d\'audit ajoutent « (heure d\'été) » ou « (heure d\'hiver) ».',
                'regles' => ['outillage.heure-repetee'],
            ],
            '4' => [
                'decision' => 'Le texte de la puce « Outillage » de CLAUDE.md sur les instants, les jours, le Calendrier, l\'heure répétée, le planificateur et les tests sans heure réelle, approuvé par l\'éditeur.',
                'regles' => ['outillage.instants-en-utc', 'outillage.seul-le-calendrier-connait-un-fuseau', 'outillage.heure-repetee', 'outillage.planificateur', 'outillage.tests-sans-hasard-ni-heure-reelle'],
            ],
        ],
        'Réponses du 25/10/2026 aux questions A, B et C du lot T3 (t3/reponses-t3.md)' => [
            'A' => [
                'decision' => 'Tout changement de territoire passe par un nouveau magasin ; un changement de SIRET qui change le territoire est refusé.',
                'regles' => ['societe.changement-de-siret'],
            ],
            'B' => [
                'decision' => 'Un magasin dont l\'établissement n\'est pas encore confirmé ne valide ni facture d\'achat, ni avoir fournisseur, ni inventaire d\'ouverture : il attend la confirmation, qui fixe son territoire et l\'année de ses numéros.',
                'regles' => ['verification.controle-sirene-et-territoire'],
            ],
            'C' => [
                'decision' => 'Avant le premier document numéroté du magasin, l\'éditeur corrige un territoire mal lu par sa procédure, inscrite aux deux journaux ; après, la société ouvre un nouveau magasin et l\'éditeur libère le SIRET pour lui.',
                'regles' => ['verification.controle-sirene-et-territoire'],
            ],
        ],
        'Décision du 25/10/2026 : calcul exact, prix unitaires affichés au centime, note de calcul gardée (serie8/reponses-affichage-pu.md)' => [
            '1' => [
                'decision' => 'Calcul inchangé : pour chaque taux, le HT est le TTC de ses lignes ÷ (1 + taux), arrondi une seule fois, puis réparti par cumul ; le PU HT, enregistré avec six décimales, ne sert jamais à recalculer un total.',
                'regles' => ['prix.pu-ht-a-six-decimales'],
                'remplacee' => 'Remplacée en partie le 14/11/2026 par la règle (b) (REGLE-B-14-11) : la TVA de chaque ligne s\'arrondit sur son TTC, un centime par ligne au plus ramenant celle de chaque taux à la TVA de son TTC ; le PU HT à six décimales ne sert toujours à recalculer aucun total.',
            ],
            '2' => [
                'decision' => 'Tout prix unitaire affiché en lecture, PU HT comme PU TTC, ventes comme achats, s\'affiche arrondi au centime ; un champ de saisie montre la valeur telle qu\'elle est enregistrée.',
                'regles' => ['prix.pu-ht-a-six-decimales', 'prix.pu-ht-affiche-d-un-article'],
                'remplacee' => 'Remplacée en partie le 09/11/2026, puis le 14/11/2026 (DEMO-V-PU-HT-14-11) : le PU HT d\'une vente s\'affiche partout comme celui d\'un article, son PU TTC moins sa TVA arrondie au centime ; un champ de saisie montre toujours la valeur telle qu\'elle est enregistrée, et le PU HT d\'un achat s\'affiche tel que le fournisseur l\'écrit.',
            ],
            '3' => [
                'decision' => 'La note de calcul des PDF est gardée et explique l\'écart d\'un centime possible entre la quantité × le prix unitaire affiché et le total d\'une ligne.',
                'regles' => ['documents.note-de-calcul'],
            ],
            '4' => [
                'decision' => 'Les puces « Prix et TVA des ventes » et « Documents de vente » de CLAUDE.md disent que le PU HT, enregistré avec six décimales, s\'affiche arrondi au centime, et que la note de calcul l\'explique.',
                'regles' => ['documents.note-de-calcul', 'documents.colonnes-ht-ou-ttc'],
                'remplacee' => 'Remplacée en partie le 09/11/2026, puis le 14/11/2026 (DEMO-V-PU-HT-14-11) : CLAUDE.md dit désormais que le PU HT d\'une vente s\'affiche partout comme celui d\'un article, PU TTC moins sa TVA arrondie au centime, et que la note de calcul l\'explique.',
            ],
        ],
        'Décision du 01/11/2026 : l\'expert-comptable de la société, déclaré par le SIREN de son cabinet (ec2/decision-expert-comptable-societe.md)' => [
            'choix-1' => [
                'decision' => 'Premier mot de passe par un lien valable 7 jours envoyé à l\'adresse professionnelle de l\'expert-comptable.',
                'regles' => ['cabinets.comptes-de-l-expert-comptable-declare', 'comptes.adresse-de-l-expert-comptable'],
            ],
            'choix-2' => [
                'decision' => 'SIREN déclaré contrôlé : existant, actif au répertoire Sirene et au code 69.20Z.',
                'regles' => ['cabinets.expert-comptable-declare'],
            ],
            'choix-3' => [
                'decision' => 'Rattachement : le jour où un cabinet de ce SIREN est inscrit et vérifié, la déclaration devient son lien, et les comptes de l\'expert-comptable de la société se ferment.',
                'regles' => ['cabinets.rattachement-de-la-declaration'],
            ],
            'choix-4' => [
                'decision' => 'Un seul cabinet (un SIREN) déclaré à la fois, plusieurs personnes de ce cabinet.',
                'regles' => ['cabinets.expert-comptable-declare', 'cabinets.comptes-de-l-expert-comptable-declare'],
            ],
            'constat-10' => [
                'decision' => 'Refus d\'inviter le SIREN d\'une société inscrite comme cabinet : « Ce SIREN ne peut pas être invité par votre cabinet. »',
                'regles' => ['cabinets.invitation-d-un-siren'],
            ],
            'ecran-1' => [
                'decision' => 'Phrase des activités exonérées sous le menu du type d\'activité de l\'inscription.',
                'regles' => ['type.code-d-activite', 'type.choix-a-l-inscription'],
            ],
            'ecran-2' => [
                'decision' => 'Astérisque du mot de passe obligatoire de l\'inscription.',
                'regles' => ['comptes.inscription-par-lien', 'comptes.regle-du-mot-de-passe'],
            ],
            'ecran-3' => [
                'decision' => 'Intitulé de l\'étape des magasins dans « Vos premières étapes » de l\'espace de la société.',
                'regles' => ['societe.magasins-crees-dans-l-espace-de-la-societe'],
            ],
            'ecran-4' => [
                'decision' => '« Voir les siennes » n\'est pas proposé à un cabinet : « voir les factures » et « voir les clôtures » sont une seule case, celles de tout le magasin.',
                'regles' => ['cabinets.autorisations-accordees-par-le-client'],
            ],
            'ecran-5' => [
                'decision' => 'Étapes d\'une société validée par l\'invitation de son cabinet.',
                'regles' => ['cabinets.invitation-d-une-entreprise-non-inscrite'],
            ],
            '5-bis' => [
                'decision' => 'Un cabinet suspendu (ou non vérifié) peut encore retirer ses invitations et ses demandes ouvertes et mettre fin à ses liens (09/11/2026).',
                'regles' => ['cabinets.rien-avant-d-etre-verifie-et-actif'],
            ],
            '5-ter' => [
                'decision' => 'Magasins choisis par le client pour son cabinet ou son expert-comptable déclaré : tous, présents et futurs, ou une sélection, avec une seule liste de cases (T44 et T104, 11/11/2026).',
                'regles' => ['cabinets.magasins-choisis'],
            ],
            '5-quater' => [
                'decision' => 'Un cabinet suspendu : aucun client n\'accepte son invitation ni sa demande, qu\'il peut seulement refuser (T45, 11/11/2026).',
                'regles' => ['cabinets.rien-avant-d-etre-verifie-et-actif'],
            ],
        ],
        'Réponses du 26/10/2026 sur deux anciennes règles d\'écran (decisions/reponses-regles-ecran-26-10.md)' => [
            '1' => [
                'decision' => 'Messages d\'un magasin sans « ce magasin » (messages 19 et 20 du 3 octobre) : « Abandonner cette règle ».',
                'remplacee' => 'Abandonnée par l\'éditeur le 26/10/2026 : un message peut dire « ce magasin » ou « dans ce magasin » quand c\'est plus clair.',
            ],
            '2' => [
                'decision' => 'Aucun écran ni aucun message du panneau d\'un magasin ne laisse deviner qu\'il existe d\'autres magasins de la même société ni d\'autres sociétés : « Oui, elle tient ».',
                'regles' => ['produit.aucun-ecran-de-magasin-ne-devine-les-autres'],
            ],
        ],
        'Client comptoir et ticket transformé en facture, réponses du 01/11/2026 (decisions/client-comptoir-01-11.md)' => [
            '1a' => [
                'decision' => 'L\'avoir d\'annulation créé automatiquement quand un ticket anonyme se transforme en facture, dans le même clic, entièrement consommé par la facture.',
                'a_venir' => 'Lot C-b de la chaîne du moteur de TVA (compléments des lots 14 à 20, points 14 et 15) : « Transformer en facture » sur un ticket anonyme déjà émis, à faire avant de cocher l\'étape 1.',
            ],
            '2a' => [
                'decision' => 'Les bons d\'avoir des retours au comptoir restent, jamais affichés comme un solde du client comptoir ; les avoirs non utilisés (bons d\'avoir et crédits des clients) s\'affichent au tableau de bord.',
                'regles' => ['paiements.bon-d-avoir', 'vendeurs.avoirs-non-utilises'],
            ],
            '3' => [
                'decision' => 'Le client comptoir sort de la liste des clients et de leurs sélecteurs ; sa fiche ne se consulte ni ne se modifie.',
                'regles' => ['fiches.client-comptoir'],
            ],
        ],
        'Décisions de la conversation absentes de tout fichier de décision et de CLAUDE.md (historique/DIRECTIVES.md, § 2.2)' => [
            '1' => [
                'decision' => 'Messages à l\'utilisateur sans le mot « magasin », et aucun message ne laisse deviner d\'autres magasins ou sociétés (messages 19 et 20) ; tranché le 26/10/2026 : première règle abandonnée, seconde maintenue.',
                'regles' => ['produit.aucun-ecran-de-magasin-ne-devine-les-autres'],
            ],
            '2' => [
                'decision' => 'Erreurs métier affichées en alertes claires, jamais en erreur technique, partout (message 67).',
                'regles' => ['ecrans.erreurs-metier-en-alertes-claires'],
            ],
            '3' => [
                'decision' => 'Le champ en cours de frappe n\'est jamais modifié ; les autres champs se calculent en direct (messages 58 et 87).',
                'regles' => ['ecrans.champ-en-cours-de-frappe'],
            ],
            '4' => [
                'decision' => 'Après chaque enregistrement, retour à la page parente (messages 71 et 110).',
                'regles' => ['ecrans.retour-a-la-page-parente'],
            ],
            '5' => [
                'decision' => 'Échéance préremplie à la date du jour, et aucune date passée dans les champs de date concernés (messages 72 et 75).',
                'regles' => ['hors.recu-le-passe-permis-futur-refuse'],
                'remplacee' => 'Remplacée en partie par la décision B7 du 09/10/2026 (CLAUDE.md, « Documents de vente ») : l\'échéance se calcule à l\'émission (date d\'émission + délai du client, sinon du magasin), aucun champ ne la saisit ; et, pour le champ « Reçu le » d\'un paiement, par la décision de Claude du 09/10/2026 (constat X0 de son audit), appliquée sans attendre selon D76 et lue par l\'éditeur le 13/11/2026 sans la contester : une date passée est permise, une date future refusée.',
            ],
            '6' => [
                'decision' => 'Facture brouillon sans numéro définitif, numérotée à la validation ; brouillon modifiable et supprimable en entier d\'un seul geste (messages 14 et 19).',
                'regles' => ['documents.facture-brouillon-numerotee-a-l-emission'],
            ],
            '7' => [
                'decision' => 'Référence produit facultative, générée automatiquement comme une séquence quand elle manque, y compris pour un produit reçu par l\'API (message 55).',
                'regles' => ['fiches.reference-produit-automatique'],
            ],
            '8' => [
                'decision' => 'Deux numéros pour chaque facture d\'achat : celui de la séquence du logiciel et celui d\'origine du fournisseur (message 55).',
                'regles' => ['achats.deux-numeros-d-une-facture-d-achat'],
            ],
            '9' => [
                'decision' => 'Quantités affichées sans décimales (« 2 », jamais « 2.000 ») (message 98).',
                'regles' => ['ecrans.quantites-sans-decimales'],
            ],
            '10' => [
                'decision' => 'Une facture d\'achat récupérée automatiquement ne se modifie jamais ; un produit qui en vient garde ce que son fournisseur en dit, son prix de vente, sa TVA et son suivi du stock restant modifiables (messages 20, 110 et 112).',
                'regles' => ['achats.achat-recu-par-l-api'],
            ],
            '11' => [
                'decision' => 'Un produit se cherche aussi par son code-barres scanné (message 18).',
                'regles' => ['fiches.code-barres-scanne'],
            ],
            '12' => [
                'decision' => 'Toute l\'équipe qui en a le droit crée un client depuis la vente, dans une fenêtre (message 15).',
                'regles' => ['fiches.client-cree-depuis-la-vente'],
            ],
        ],
        'Directives permanentes de l\'éditeur sur la façon de travailler (historique/DIRECTIVES.md, § 1, et ses entrées datées du 12/11/2026)' => [
            'D1' => [
                'decision' => 'Il est l\'éditeur, jamais le propriétaire d\'un magasin : « le propriétaire » est le propriétaire d\'une société cliente.',
                'hors_logiciel' => 'Vocabulaire des réponses et des commentaires ; dans le logiciel, l\'éditeur n\'a ni société ni magasin (CLAUDE.md, « Produit »), ce que montrent les procédures de l\'éditeur, qui n\'ouvrent aucune société.',
            ],
            'D2' => [
                'decision' => 'PILIQI est un logiciel indépendant ; l\'éditeur n\'aura jamais de magasin, et l\'attestation de l\'éditeur va à chaque magasin client.',
                'a_venir' => 'L\'attestation de l\'éditeur par magasin se produit à l\'étape 3 (caisse sécurisée, fin) ; aucune donnée ni aucun exemple ne vient de la boutique où il travaille, ce que les relectures contrôlent.',
            ],
            'D3' => [
                'decision' => 'Le logiciel est à lui seul : dépôt privé, licence propriétaire, aucun secret dans le dépôt.',
                'regles' => ['outillage.licence-et-extensions', 'outillage.fournisseurs-externes-derriere-une-interface'],
            ],
            'D4' => [
                'decision' => 'Au tout début : proposer l\'architecture et attendre sa validation.',
                'remplacee' => 'Remplacée par D5 et D6 : l\'éditeur ne valide plus chaque étape technique.',
            ],
            'D5' => [
                'decision' => 'Faire mieux que ce qu\'il a écrit, lui dire quand il se trompe et proposer mieux.',
                'hors_logiciel' => 'Façon de travailler.',
            ],
            'D6' => [
                'decision' => 'Mandat d\'autonomie totale : enchaîner les lots de la feuille de route sans attendre son feu vert, s\'arrêter seulement pour une règle métier à trancher, un geste qu\'il doit faire lui-même ou un refus du classificateur.',
                'hors_logiciel' => 'Façon de travailler (README, § 2).',
            ],
            'D7' => [
                'decision' => 'Les choix techniques sont délégués, justifiés par la fiabilité et la sécurité, puis expliqués simplement.',
                'hors_logiciel' => 'Façon de travailler ; les paquets suivent D54.',
            ],
            'D8' => [
                'decision' => 'Ne jamais deviner une règle métier : calcul, arrondi, obligation légale ou droits non tranchés se posent à l\'éditeur, avec des options et une recommandation.',
                'hors_logiciel' => 'Protocole de rigueur, point 4 ; chaque compte rendu nomme les règles soumises.',
            ],
            'D9' => [
                'decision' => 'Quand il dit d\'arrêter, on arrête, jusqu\'à son ordre de reprise.',
                'hors_logiciel' => 'Conduite de la chaîne de lots.',
            ],
            'D10' => [
                'decision' => 'Le travail d\'une autre session se supprime s\'il n\'est pas bon, par git revert, jamais par une poussée forcée ; une seule session à la fois sur la branche.',
                'hors_logiciel' => 'Conduite du dépôt (README, § 1).',
            ],
            'D11' => [
                'decision' => 'Du vrai code, jamais simplifié, jamais compliqué pour rien : code complet, fonctionnalités natives de Laravel et de Filament d\'abord.',
                'regles' => ['protocole.code-complet'],
            ],
            'D12' => [
                'decision' => 'Les treize questions avant de dire qu\'une fonctionnalité est finie, posées par les relectures adversariales.',
                'hors_logiciel' => 'Méthode des relectures.',
            ],
            'D13' => [
                'decision' => 'Faire propre, pour toujours et partout : chercher la cause de chaque défaut, corriger la source commune et tous les endroits touchés ; une même règle vaut pour tous les clients.',
                'hors_logiciel' => 'Méthode de correction ; l\'égalité des clients est une règle des calculs (prix.calcul-depuis-le-ttc).',
            ],
            'D14' => [
                'decision' => 'Le protocole de rigueur de CLAUDE.md est prioritaire sur tout (code complet, isolation, tests ciblés puis suite complète au code 0, correction autonome, pint).',
                'regles' => ['protocole.code-complet', 'protocole.modeles-isoles', 'protocole.suite-complete-sans-test-saute'],
                'remplacee' => 'Remplacée en partie le 06/12/2026 (TRAVAIL-06-12) : les tests ciblés et la suite complète ne se lancent plus sur la machine de Claude, la CI de GitHub les passe tous à chaque envoi ; le reste du protocole tient.',
            ],
            'D15' => [
                'decision' => 'La voie la plus sûre, sans rien alléger : implémentation, deux relectures indépendantes, correction, suite complète, pint, poussée, CI verte.',
                'remplacee' => 'Remplacée le 06/12/2026 (TRAVAIL-06-12) : un lot ne lance plus aucun test sur la machine de Claude ; il écrit les tests de tous les cas, et la CI de GitHub les passe tous, complets et obligatoires, à chaque envoi ; seuls Pint et Larastan tournent avant le commit.',
            ],
            'D16' => [
                'decision' => 'Ne jamais sauter les tests.',
                'regles' => ['protocole.suite-complete-sans-test-saute'],
            ],
            'D17' => [
                'decision' => 'Une explication ne remplace jamais un test : chercher le chemin testable.',
                'hors_logiciel' => 'Méthode ; cette matrice nomme un test pour chaque règle du logiciel.',
            ],
            'D18' => [
                'decision' => 'Des milliers de cas pour les calculs : tests de propriétés à graine fixe, comparés à un calcul de référence exact.',
                'regles' => ['prix.calcul-depuis-le-ttc', 'outillage.tests-sans-hasard-ni-heure-reelle'],
            ],
            'D19' => [
                'decision' => 'Les fournisseurs externes : tout préparer selon leur documentation, tester avec des faux qui simulent toutes les réponses ; aucune vraie requête.',
                'regles' => ['outillage.fournisseurs-externes-derriere-une-interface'],
            ],
            'D20' => [
                'decision' => 'Les règles de la campagne de tests et de tout compte rendu (scénarios, volumes, concurrence, erreurs et corrections, temps de réponse, limites, commandes pour reproduire).',
                'a_venir' => 'Campagne de tests initiale (étape 1 bis), dont les scénarios sont écrits dans campagne/strategie/finale.md.',
            ],
            'D21' => [
                'decision' => 'Dire ce qu\'on fait des échecs : la cause, la correction, réglé ou encore ouvert.',
                'hors_logiciel' => 'Forme des comptes rendus.',
            ],
            'D22' => [
                'decision' => 'On repart de zéro à chaque changement et on code comme pour la production : une seule migration de création par table, aucun code de reprise de données.',
                'regles' => ['developpement.une-migration-de-creation-par-table', 'developpement.aucune-donnee-reelle'],
            ],
            'D23' => [
                'decision' => 'Réécrire le code dès qu\'il devient plus simple et plus lisible ; le code reste lisible par lui.',
                'hors_logiciel' => 'Méthode (CLAUDE.md, « Développement »), appliquée par chaque lot et ses relectures.',
            ],
            'D24' => [
                'decision' => 'CLAUDE.md suit les décisions, avec son accord : proposer le texte et attendre son accord, sauf les textes déjà approuvés dans un fichier de décision.',
                'hors_logiciel' => 'Tenue de CLAUDE.md.',
            ],
            'D25' => [
                'decision' => 'Pas de comptable : chercher les règles sur les sites officiels et citer la source.',
                'hors_logiciel' => 'Méthode de recherche des règles légales.',
            ],
            'D26' => [
                'decision' => 'Justifier une affirmation sur un tiers par sa source ; corriger aussitôt une affirmation fausse.',
                'hors_logiciel' => 'Forme des réponses.',
            ],
            'D27' => [
                'decision' => 'Ne pas coder les règles françaises en dur partout : les règles fiscales passent par le moteur de TVA centralisé ; le taux par défaut de 20 % reste réglable. Le moteur de TVA centralisé (série 7) reste à faire avant de cocher l\'étape 1.',
                'regles' => ['prix.taux-par-defaut'],
            ],
            'D28' => [
                'decision' => 'Isolation absolue entre sociétés et entre magasins ; même deux services identiques dans deux magasins restent deux fiches distinctes.',
                'regles' => ['protocole.modeles-isoles', 'protocole.unicites-limitees', 'produit.magasins-isoles', 'produit.societes-isolees'],
            ],
            'D29' => [
                'decision' => 'Chaque magasin doit croire qu\'il a son propre logiciel ; tranché le 26/10/2026 : un message peut dire « ce magasin », mais aucun écran ne laisse deviner d\'autres magasins ou sociétés.',
                'regles' => ['produit.aucun-ecran-de-magasin-ne-devine-les-autres'],
            ],
            'D30' => [
                'decision' => 'Les principes de sécurité du prompt maître (accès explicite et audité de l\'éditeur, secrets hors du dépôt, conservation et RGPD, cache et jobs) guident chaque lot et chaque relecture de sécurité.',
                'regles' => ['protocole.lectures-hors-du-scope-filtrees', 'outillage.fournisseurs-externes-derriere-une-interface', 'caisse.conservation-et-effacements'],
            ],
            'D31' => [
                'decision' => 'Les identifiants secrets ne passent jamais par la conversation ; seulement des variables d\'environnement.',
                'hors_logiciel' => 'Conduite de la conversation (README, § 3).',
            ],
            'D32' => [
                'decision' => 'Jamais d\'erreur technique à l\'écran : une alerte claire.',
                'regles' => ['ecrans.erreurs-metier-en-alertes-claires'],
            ],
            'D33' => [
                'decision' => 'Ne jamais changer ce que la personne tape ; calculer en direct les champs voisins.',
                'regles' => ['ecrans.champ-en-cours-de-frappe'],
            ],
            'D34' => [
                'decision' => 'Après un enregistrement, retour à la page parente.',
                'regles' => ['ecrans.retour-a-la-page-parente'],
            ],
            'D35' => [
                'decision' => 'Cases à cocher plutôt que menus déroulants quand c\'est plus rapide.',
                'explication' => 'Préférence d\'écran appliquée au cas par cas (autorisations, services, choix des magasins), sans règle propre ; chaque écran qui l\'applique a son test.',
            ],
            'D36' => [
                'decision' => 'Des écrans compacts, des nombres propres, des libellés exacts : quantités entières sans décimales, prix unitaires affichés au centime.',
                'regles' => ['ecrans.quantites-sans-decimales', 'prix.pu-ht-a-six-decimales'],
            ],
            'D37' => [
                'decision' => 'Les dates proposées et les dates interdites : la clôture sans choix de date ; l\'échéance préremplie à la date du jour ; aucune date passée dans les champs de date concernés.',
                'regles' => ['caisse.cloture-jamais-bloquee', 'hors.recu-le-passe-permis-futur-refuse'],
                'remplacee' => 'Remplacée en partie par la décision B7 du 09/10/2026 (CLAUDE.md, « Documents de vente ») : l\'échéance se calcule à l\'émission, aucun champ ne la saisit ; et, pour le champ « Reçu le » d\'un paiement, par la décision de Claude du 09/10/2026 (constat X0 de son audit), appliquée sans attendre selon D76 et lue par l\'éditeur le 13/11/2026 sans la contester : une date passée est permise, une date future refusée.',
            ],
            'D38' => [
                'decision' => 'Tout document cité s\'ouvre d\'un clic ; l\'important se voit en orange (retours sous les lignes d\'achat, numéros des tickets et des avoirs dans les clôtures).',
                'regles' => ['caisse.fiche-de-la-cloture-et-apercu-de-l-e-reporting', 'achats.avoir-fournisseur'],
            ],
            'D39' => [
                'decision' => 'Créer sur place ce qui manque, chercher vite.',
                'regles' => ['fiches.client-cree-depuis-la-vente', 'fiches.recherches-sans-casse-ni-accents'],
            ],
            'D40' => [
                'decision' => 'Avertir avant un geste irréversible.',
                'regles' => ['caisse.cloture-jamais-bloquee', 'statuts.ceder-un-magasin'],
            ],
            'D41' => [
                'decision' => 'Aucune action manuelle à retenir : tout ce qui doit être fait au déploiement est automatisé ou fait échouer le déploiement de façon visible (fuseau UTC de la base fixé par les migrations).',
                'regles' => ['outillage.instants-en-utc'],
            ],
            'D42' => [
                'decision' => 'Toutes les notes, tout de suite, pour qu\'un autre compte continue à l\'identique.',
                'hors_logiciel' => 'Tenue des notes.',
            ],
            'D43' => [
                'decision' => 'Tout en français : réponses, code, commentaires, commits, documents, interface.',
                'hors_logiciel' => 'Langue du travail, contrôlée par les relectures.',
            ],
            'D44' => [
                'decision' => 'Filament comme cadre des écrans (Filament 3.3).',
                'hors_logiciel' => 'Choix de la pile.',
            ],
            'D45' => [
                'decision' => 'SUPER PDP comme plateforme agréée.',
                'regles' => ['pdp.transmission-par-la-passerelle'],
            ],
            'D46' => [
                'decision' => 'PostgreSQL à la place de MySQL ; la part « SQLite en développement, suite sur les deux moteurs » est remplacée par D55.',
                'regles' => ['outillage.postgresql-seul'],
            ],
            'D47' => [
                'decision' => 'Le modèle Fable pour les écrans, si nécessaire.',
                'hors_logiciel' => 'Réglage de la session, choisi par l\'éditeur.',
            ],
            'D48' => [
                'decision' => 'L\'ordre du prompt maître est remplacé par la feuille de route de CLAUDE.md et la chaîne de lots.',
                'hors_logiciel' => 'Conduite du projet.',
            ],
            'D49' => [
                'decision' => 'Modèle et effort de la session : c\'est lui qui les règle.',
                'hors_logiciel' => 'Réglage de la session.',
            ],
            'D50' => [
                'decision' => 'La grille faketime reportée à la fin du logiciel ; chaque test fige toujours le temps à un instant écrit avec son fuseau.',
                'regles' => ['outillage.tests-sans-hasard-ni-heure-reelle'],
            ],
            'D51' => [
                'decision' => 'Tests en navigateur de toutes les actions, et audit final complet : chaque lot ajoute les tests en navigateur de ce qu\'il crée ou change ; les lots NAV-2 à NAV-5 balaient chaque action de chaque écran pour chaque rôle à l\'étape 15.',
                'regles' => ['outillage.tests-en-navigateur'],
            ],
            'D52' => [
                'decision' => 'Tout geste à faire à la main sur le PC de l\'éditeur lui est toujours dit, à la fin de chaque compte rendu.',
                'hors_logiciel' => 'Forme des comptes rendus.',
            ],
            'D53' => [
                'decision' => 'Mise à jour des paquets : faille connue mise à jour aussitôt ; mises à jour mineures dans un lot dédié à chaque relance de la campagne ; version majeure sur décision de l\'éditeur.',
                'remplacee' => 'Remplacée le 06/12/2026 (VERSIONS-06-12) : pendant le développement, aucun paquet ne se met à jour, sauf à la demande de l\'éditeur, et la faille d\'un paquet laisse l\'audit rouge, comme alerte, sans réparation ni blocage ; à la mise en production, tout se met à jour et se teste, puis les paquets restent toujours à jour.',
            ],
            'D54' => [
                'decision' => 'Les paquets utiles s\'installent sans demander (sécurité, fiabilité, qualité, performances), s\'ils sont maintenus, compatibles, sans faille connue et sous licence compatible.',
                'regles' => ['outillage.aucun-paquet-inutilise', 'outillage.licence-et-extensions'],
            ],
            'D55' => [
                'decision' => 'PostgreSQL seulement, plus de SQLite, en production, en développement et pour les tests.',
                'regles' => ['outillage.postgresql-seul'],
            ],
            'D56' => [
                'decision' => 'Analyse statique au plus strict (Larastan niveau 10 et ses règles strictes, Psalm niveau 1 et son analyse des flux).',
                'a_venir' => 'Étape 15 (lots TY3, PS1 et PS2), reportée par D63.',
            ],
            'D57' => [
                'decision' => 'Note « Ce qui reste à trancher » : tout point à trancher ou à soumettre vit dans le document de l\'éditeur.',
                'hors_logiciel' => 'Tenue du document de l\'éditeur.',
            ],
            'D58' => [
                'decision' => 'Le document « Ce qui reste à trancher » a trois onglets.',
                'hors_logiciel' => 'Tenue du document de l\'éditeur.',
            ],
            'D59' => [
                'decision' => 'Un onglet à part pour tout ce qui est à faire vérifier par un professionnel.',
                'hors_logiciel' => 'Tenue du document de l\'éditeur.',
            ],
            'D60' => [
                'decision' => 'Chaque question posée dans le document a sa case de réponse vide.',
                'hors_logiciel' => 'Tenue du document de l\'éditeur.',
            ],
            'D61' => [
                'decision' => 'Le moins de commits possible dans chaque lot, la suite complète toujours avant chacun.',
                'remplacee' => 'Remplacée le 06/12/2026 (TRAVAIL-06-12) : un lot ne lance plus aucun test sur la machine de Claude ; il écrit les tests de tous les cas, et la CI de GitHub les passe tous, complets et obligatoires, à chaque envoi ; seuls Pint et Larastan tournent avant le commit.',
            ],
            'D62' => [
                'decision' => 'Consommer moins sans rien changer aux tests ni aux relectures : sorties longues dans un fichier, travail par parties.',
                'hors_logiciel' => 'Méthode des agents.',
            ],
            'D63' => [
                'decision' => 'Méthode rapide : ni analyse statique, ni couverture, ni mutation pendant les lots ; tests ciblés puis une seule suite complète avant le commit du lot ; un seul commit par lot.',
                'remplacee' => 'Remplacée le 06/12/2026 (TRAVAIL-06-12) : un lot ne lance plus aucun test sur la machine de Claude ; il écrit les tests de tous les cas, et la CI de GitHub les passe tous, complets et obligatoires, à chaque envoi ; seuls Pint et Larastan tournent avant le commit.',
            ],
            'D64' => [
                'decision' => 'Un onglet du document pour tout ce qui se fait à la fin du logiciel.',
                'hors_logiciel' => 'Tenue du document de l\'éditeur.',
            ],
            'D65' => [
                'decision' => 'Le numéro T se voit dans l\'onglet des professionnels, et le numéro P dans l\'onglet 1.',
                'remplacee' => 'Remplacée dans sa forme par D66 ; son but tient.',
            ],
            'D66' => [
                'decision' => 'Une seule question par ligne, numérotée T58.1, T58.2…, sous le même numéro chez les professionnels.',
                'hors_logiciel' => 'Tenue du document de l\'éditeur.',
            ],
            'D67' => [
                'decision' => 'Ses propres règles pour la facture électronique et l\'e-reporting, sans attendre un professionnel (19 règles du 11/11/2026).',
                'remplacee' => 'Remplacée le 12/11/2026 par D72 : ses 19 textes sont remplacés par les décisions corrigées de Claude, que le code suit par le lot PRO et l\'étape 2.',
            ],
            'D68' => [
                'decision' => 'Rien de la démonstration ne doit rester après la validation : tout supprimer.',
                'remplacee' => 'Remplacée par D70 et D71, elles-mêmes remplacées par la décision de l\'éditeur du 15/11/2026 en soirée, reprise le 16/11/2026 vers 10 h (Q2, cahier DEMO-COPIE) : le magasin de démonstration du compte réel est retiré.',
            ],
            'D69' => [
                'decision' => 'Le code suit les réponses de l\'onglet professionnel, sans attendre aucune confirmation.',
                'a_venir' => 'Lot PRO, après la chaîne en cours : retirer du code, des écrans et de CLAUDE.md chaque « en attente de l\'avis de l\'expert-comptable ».',
            ],
            'D70' => [
                'decision' => 'Garder la démonstration, réservée au propriétaire, qui peut tout y faire.',
                'remplacee' => 'Remplacée par D71, puis par la décision de l\'éditeur du 15/11/2026 en soirée, reprise le 16/11/2026 vers 10 h (Q2, cahier DEMO-COPIE) : le magasin de démonstration du compte réel est retiré ; sa raison, la loi qui exige de garder les données du mode école, tient : elle deviendra l\'archive signée de chaque copie avant sa suppression (lot DEMO-COPIE-2).',
            ],
            'D71' => [
                'decision' => 'Dans la démonstration, le propriétaire a toutes les autorisations, vente comprise ; le reste ne change pas.',
                'remplacee' => 'Remplacée par la décision de l\'éditeur du 15/11/2026 en soirée, reprise le 16/11/2026 vers 10 h (Q2, cahier DEMO-COPIE) : le magasin de démonstration du compte réel est retiré.',
            ],
            'D72' => [
                'decision' => 'Une colonne à part pour les décisions de Claude dans l\'onglet professionnel ; « Réponse du professionnel » reste vide ; ses 19 textes du 11/11 supprimés.',
                'hors_logiciel' => 'Tenue du document de l\'éditeur ; le code suit par le lot PRO et par l\'étape 2.',
            ],
            'D73' => [
                'decision' => 'Le 12/11/2026 vers 02 h 50 UTC : toute nouvelle question part avec la décision de Claude, écrite dans le document de l\'éditeur et appliquée sans attendre ; le point 4 du protocole de CLAUDE.md (« la soumettre à l\'utilisateur au lieu de choisir ») est à réécrire.',
                'a_venir' => 'Lot PRO, après la chaîne en cours : réécrire le point 4 du protocole de CLAUDE.md et appliquer les décisions des questions déjà proposées.',
            ],
            'D74' => [
                'decision' => 'Le 12/11/2026 vers 02 h 55 UTC : chaque nouvelle question est toujours proposée à l\'éditeur, dans le message de la session et dans son document, avec la décision de Claude, qui s\'applique s\'il ne répond pas.',
                'hors_logiciel' => 'Façon de travailler : chaque compte rendu de lot propose ses questions à l\'éditeur.',
            ],
            'D75' => [
                'decision' => 'Le 12/11/2026 vers 03 h 00 UTC : Claude ne décide seul que sur une source officielle lue et sûre ; sinon sa décision attend celle de l\'éditeur.',
                'remplacee' => 'Remplacée par D76 : Claude décide toujours, sa certitude et ses sources écrites dans sa cellule.',
            ],
            'T105-12-11' => [
                'decision' => 'Le 12/11/2026 vers 13 h UTC : T105 tranchée (a) ; toute question sur un prix ou un montant qui change avec la multiplication ou l\'arrondi va aussi dans l\'onglet professionnel, pour information.',
                'remplacee' => 'Remplacée le 14/11/2026 par la décision de l\'éditeur sur le PU HT affiché (DEMO-V-PU-HT-14-11) : la note de calcul dit une seule phrase, quel que soit le nombre d\'articles ; la question d\'un prix qui change avec l\'arrondi va toujours dans l\'onglet professionnel.',
            ],
            'VER-12-11' => [
                'decision' => 'Le 12/11/2026 vers 14 h 30 UTC : seulement les dernières versions, PHP 8.5 et PostgreSQL 18, en développement, en test, en CI et en production.',
                'regles' => ['outillage.php-et-postgresql-dernieres-versions'],
            ],
            'PASSAGE-12-11' => [
                'decision' => 'Le 12/11/2026 vers 16 h 35 UTC : le passage à PHP 8.5 et PostgreSQL 18 attend la fin de toute la chaîne.',
                'hors_logiciel' => 'Conduite de la chaîne.',
            ],
            'D76' => [
                'decision' => 'Le 12/11/2026 vers 20 h 45 UTC : jamais attendre l\'avis du comptable ; chaque point de lois reçoit une décision de Claude, que PILIQI applique sans attendre ; une réponse du professionnel, même après la mise en production, prime ; Claude entretient le logiciel pour toujours ; remplace D75.',
                'regles' => ['regles-legales.decisions-de-claude-appliquees', 'pdp.e-reporting-et-encaissements-des-services', 'caisse.fiche-de-la-cloture-et-apercu-de-l-e-reporting', 'hors-france.exoneration-non-prouvee'],
            ],
            'ONGLET-12-11' => [
                'decision' => 'Le 12/11/2026 vers 22 h 45 UTC : onglet « À faire de votre côté (PC et mise en ligne) » du document de l\'éditeur.',
                'hors_logiciel' => 'Tenue du document de l\'éditeur.',
            ],
            'SEED-13-11' => [
                'decision' => 'Le 13/11/2026 vers 08 h 50 UTC : « donne moi la liste de --seed pour voir ici chez moi avec les donnes remplir par --seed » ; vers 09 h UTC, les identifiants pour s\'y connecter : un mot de passe commun facultatif (celui de PILIQI_SEMIS_MOT_DE_PASSE depuis le choix 21 du cahier DEMO-COPIE), sinon un mot de passe tiré au hasard par compte, affiché à la fin du semis (lot SEED, a-faire-apres-chaine.md).',
                'regles' => ['hors.donnees-semees'],
                'remplacee' => 'Remplacée le 06/12/2026 (SEMIS-ARRET-06-12) : le semis est arrêté ; aucun lot ne le met plus à jour, et sa tâche de la CI ne tourne qu\'à la main. Ses règles et ses tests restent tels quels.',
            ],
            'DEMO-V-RETARD-14-11' => [
                'decision' => 'Le 14/11/2026 vers 01 h UTC : « En retard » ne s\'écrit plus sur une facture payée (ticket TK-EPICERIE-2026-000001, payé, vu « En retard » par l\'éditeur) ; seulement tant qu\'un montant reste dû après l\'échéance (lot DEMO-V, a-faire-apres-chaine.md).',
                'regles' => ['paiements.facture-en-retard', 'paiements.plus-en-retard-une-fois-reglee'],
            ],
            'DEMO-V-RELANCE-13-11' => [
                'decision' => 'Le 13/11/2026 vers 22 h 10 UTC (décision de Claude, D74, montrée à l\'éditeur) : « Relancer » caché sur tout document du client comptoir et refusé par l\'action, même forgée ; « Envoyer par e-mail » et le statut « En retard » restent (lot DEMO-V).',
                'regles' => ['fiches.client-comptoir-jamais-relance'],
            ],
            'DEMO-V-FENETRES-14-11' => [
                'decision' => 'Le 14/11/2026 vers 03 h 45 UTC, constat de l\'éditeur sur la caisse : « quand il y a beaucoup de produits, les boutons en bas disparaissent […] la partie au-dessus du tableau des produits doit rester intacte » ; même correction pour la fenêtre des clients (lot DEMO-V).',
                'regles' => ['ecrans.fenetres-de-selection-dans-l-ecran'],
            ],
            'DEMO-V-CARTES-14-11' => [
                'decision' => 'Le 14/11/2026 vers 02 h 20 UTC : « quand une notification arrive en arrière-plan, il faut qu\'elle s\'affiche automatiquement comme une petite notification » ; modèle A choisi (carte qui glisse de la droite, en haut à droite, sous la cloche) ; précisé vers 02 h 40 UTC : « les notifications restent toujours telles qu\'elles sont », la carte ne fait qu\'avertir (lot DEMO-V).',
                'regles' => ['ecrans.cartes-des-notifications'],
            ],
            'DEMO-V-TABLEAUX-13-11' => [
                'decision' => 'Le 13/11/2026 vers 22 h UTC : « je choisis le D », pour tous les tableaux qui répètent leurs titres dans un cadre par ligne (les 19 listes des fiches), précisé vers 22 h 25 UTC : ce qui est déjà un tableau ne change pas (lot DEMO-V).',
                'regles' => ['ecrans.tableaux-des-fiches-modele-d'],
            ],
            'DEMO-V-PU-HT-14-11' => [
                'decision' => 'Le 14/11/2026 vers 00 h 35 UTC, précisé vers 02 h 10 UTC (« ce que j\'ai dit c\'est pour 8.32 et toi tu appliques tous les endroits pareil ») : le PU HT affiché d\'une vente est, partout, son PU TTC moins la TVA d\'un article arrondie au centime (9,99 € TTC à 20 % : 8,32 €) ; aucun montant ne change ; la note de calcul le dit en une phrase ; remplace la décision « exact » du 09/11/2026 et T105 (lot DEMO-V).',
                'regles' => ['prix.pu-ht-affiche-d-un-article', 'documents.note-de-calcul-du-pu-ht-d-un-article'],
            ],
            'REGLE-B-14-11' => [
                'decision' => 'Le 14/11/2026 vers 02 h 25 UTC : « Règle (b) et M6 mais sans pu ttc » ; toute vente se calcule ligne par ligne, la TVA de chaque ligne arrondie sur son TTC, son HT le TTC moins cette TVA, un centime par ligne au plus ramenant la TVA de chaque taux à celle de son TTC ; décisions de Claude (D76) : la cible du taux est la TVA de son TTC, arrondie une fois, plutôt que son TTC moins son HT arrondi (un article seul à 9,99 € fait 8,32 € HT, comme son PU HT affiché), ce qui l\'écarte de sa base HT × le taux d\'un demi-centime × (1 + taux) au plus, et la note de calcul ne promet pas leur égalité ; un avoir ne reçoit ce centime que sur une ligne rendue en partie, et seulement s\'il garde la ligne de l\'avoir et ce qui reste de la ligne vendue dans leurs bornes (lot REGLE-B, regle-b/cahier-REGLE-B.md, et sa relecture).',
                'regles' => ['prix.calcul-depuis-le-ttc', 'prix.retours', 'prix.pu-ht-a-six-decimales', 'documents.note-de-calcul'],
            ],
            'REGLE-B-M6-14-11' => [
                'decision' => 'Le 14/11/2026, modèle M6 sans colonne PU TTC choisi vers 02 h 25 UTC, M6-b (la petite ligne « PU HT exact » sous l\'article) vers 02 h 45 UTC, P1 pour les particuliers et le client comptoir vers 03 h 05 UTC (« tu fais pareil comme M6-b mais juste dans le tableau tu mets ce que je viens de te dire ») (lot REGLE-B, a-faire-apres-chaine.md).',
                'regles' => ['documents.colonnes-ht-ou-ttc', 'documents.note-de-calcul-du-pu-ht-d-un-article', 'documents.note-de-calcul'],
            ],
            'GRAPH-14-11' => [
                'decision' => 'Le 14/11/2026 vers 09 h 40 UTC : « dans le tableau de bord, pour le propriétaire, des tableaux avec Chart.js […] pour tout : comparer les ventes et les achats, la TVA redevable, par mois, par an […] un menu déroulant pour tous les modèles de graphiques […] et pareil pour les comptables » ; vers 09 h 55 UTC : modèle G1 avec les chiffres clés de G2, une case pour les administrateurs et les responsables, une page pour l\'expert-comptable déclaré, le panneau de chaque magasin ; vers 10 h 05 UTC : « oui c\'est bon, fais le lot GRAPH » (lot GRAPH).',
                'regles' => ['graphiques.chiffres-cles-et-catalogue', 'graphiques.qui-les-voit', 'graphiques.preferences', 'comptes.case-des-graphiques', 'cabinets.graphiques-du-client', 'produit.lectures-des-graphiques'],
            ],
            'ECART-PRIX-ACHAT-21-11' => [
                'decision' => 'Le 21/11/2026 : l\'éditeur valide la maquette de la carte « Écart des prix d\'achat » (dix-neuvième graphique du tableau de bord : pour chaque produit, chaque achat comparé au premier achat du mois ou de la période, un total par mois ou un seul total pour les 12 mois), seule source de ce que la carte montre, calcule et écrit ; décisions de Claude D76 pour le reste (B1 à B13 : catalogue et droits, période et mois choisi, magasins, lecture des achats et prix net arrondi une seule fois, réglage et gestes, écran, volume, isolation, semis).',
                'regles' => ['graphiques.chiffres-cles-et-catalogue', 'graphiques.ecart-des-prix-d-achat-catalogue-et-droits', 'graphiques.ecart-des-prix-d-achat-periode-et-mois', 'graphiques.ecart-des-prix-d-achat-calcul', 'graphiques.ecart-des-prix-d-achat-lecture-des-achats', 'graphiques.ecart-des-prix-d-achat-reglage-et-gestes', 'graphiques.ecart-des-prix-d-achat-ecran', 'graphiques.ecart-des-prix-d-achat-isolation', 'graphiques.ecart-des-prix-d-achat-semis', 'graphiques.preferences', 'produit.lectures-des-graphiques'],
            ],
            'CLIC-MOIS-23-11' => [
                'decision' => 'Le 23/11/2026, constat de l\'éditeur sur la carte « Écart des prix d\'achat » de la démonstration de Maison Ferrand : « quand je clique sur les mois, ça prend du temps pour afficher le mois cliqué. Apparemment à chaque clic dans les mois il récupère les données dans la base, mais ce n\'est pas normal du tout : les données doivent déjà être présentes dans la carte et ne pas aller chercher dans la base à chaque clic ! », puis, pour toutes les cartes : « quand je change de Barres à Ligne, ça prend beaucoup de temps » ; règle générale : un geste d\'écran qui ne change que l\'affichage de données déjà présentes dans la page n\'appelle jamais le serveur ni la base ; un geste de préférence (type, ordre, croix, classement, affichage) change l\'écran aussitôt et s\'enregistre en arrière-plan sans redessiner la grille ; seuls les gestes qui changent ce que la page contient attendent le serveur (lot CLIC-MOIS).',
                'regles' => ['ecrans.geste-d-affichage-sans-serveur', 'ecrans.geste-de-preference-sans-attente', 'graphiques.ecart-des-prix-d-achat-periode-et-mois', 'graphiques.ecart-des-prix-d-achat-reglage-et-gestes'],
            ],
            'CHARGES-14-11' => [
                'decision' => 'Le 14/11/2026 vers 10 h 25 UTC : le comptable et le client ajoutent les documents des charges (loyer, électricité…), téléversés, avec leurs chiffres écrits à la main, pour une TVA réelle ; on montre d\'abord ce qui est déjà saisi ; le comptable voit, analyse, valide et ajoute ; même non validées, les charges donnent une estimation ; vers 10 h 40 UTC : « oui pour tout, fais le lot CHARGES » (modèle C1 et C2, « Charges : ajouter et valider » par défaut au cabinet et à l\'expert-comptable déclaré, le propriétaire sans comptable valide, administrateurs et responsables cochés déposent sans valider, liste de types de PILIQI que la société complète) (lot CHARGES).',
                'regles' => ['charges.qui-les-voit-et-les-valide', 'comptes.case-des-charges', 'charges.circuit', 'charges.tva-reelle-et-estimee'],
            ],
            'CHARGES-D76-14-11' => [
                'decision' => 'Décisions de Claude (D76) du lot CHARGES, reportées dans l\'onglet « À faire vérifier par un professionnel » : TVA déductible proposée selon le type (véhicule de tourisme, hébergement, transport de personnes, cadeaux, carburant à 80 %), mois de TVA des biens et des services, autoliquidation d\'un fournisseur établi hors de France, pièce obligatoire pour valider.',
                'regles' => ['charges.propositions-de-tva', 'charges.circuit'],
            ],
            'RELANCES-14-11' => [
                'decision' => 'Le 14/11/2026 vers 23 h 15 à Paris, « d\'accord avec ta proposition » : « Relancer » à la main reste possible pour un client particulier qui a une adresse e-mail ; les relances automatiques ne partent qu\'aux clients professionnels, sauf si le magasin coche « Relancer aussi les particuliers » ; une relance à un particulier ne parle jamais de pénalités ni de l\'indemnité de 40 € (lot REGUL).',
                'regles' => ['emails.relances-des-particuliers'],
            ],
            'ARCHIVE-DEMO-14-11' => [
                'decision' => 'Le 14/11/2026 vers 23 h 15 à Paris, « oui pour l\'archive » : à sa fermeture définitive, le magasin de démonstration reçoit une archive finale signée, que le propriétaire seul télécharge dans l\'espace de la société, chaque téléchargement inscrit au journal d\'audit, sans jamais rouvrir l\'entrée dans ce magasin.',
                'remplacee' => 'Remplacée par la décision de l\'éditeur du 15/11/2026 en soirée, reprise le 16/11/2026 vers 10 h (Q2, cahier DEMO-COPIE) : le magasin de démonstration du compte réel est retiré ; l\'archive signée de chaque copie avant sa suppression la remplace (lot DEMO-COPIE-2).',
            ],
            'SIGN-DEVIS-14-11' => [
                'decision' => 'Le 14/11/2026 vers 00 h UTC : le devis accepté en ligne porte, dans son cadre « Bon pour accord », la date et l\'heure de l\'acceptation et le nom tapé par le client (modèle D1 choisi vers 00 h 20 UTC) ; vers 00 h 25 UTC : « le client voit le devis là où il signe et ne voit le devis en PDF que quand il accepte » : l\'e-mail d\'envoi n\'a plus de PDF, la page du lien non plus, puis le PDF signé se montre et part par e-mail après l\'acceptation (lot DEVIS-RET, ci-stat/cahier-SIGN-DEVIS-brouillon.md).',
                'regles' => ['documents.devis-accepte-en-ligne-signe'],
            ],
            'METHODE-14-11' => [
                'decision' => 'Le 14/11/2026 vers 18 h 45 UTC : « tu mette que sur github et pas ici larastan car il prend du temps » ; vers 19 h 05 UTC : avant son commit, un lot ne lance plus la suite complète mais les tests liés à son travail, les tests en navigateur de ses écrans, l\'inventaire des actions et le groupe de concurrence, sauf un lot qui touche les calculs d\'argent, la caisse sécurisée ou l\'isolation ; la CI rouge se relit au début du lot et avant son commit, et se répare dans un commit à part.',
                'remplacee' => 'Remplacée le 06/12/2026 (TRAVAIL-06-12) : un lot ne lance plus aucun test sur la machine de Claude ; il écrit les tests de tous les cas, et la CI de GitHub les passe tous, complets et obligatoires ; seuls Pint et Larastan tournent avant le commit. La relecture de la CI au début du lot et avant son commit, et sa réparation dans un commit à part, demeurent.',
            ],
            'T115' => [
                'decision' => 'Le 12/11/2026 vers 00 h 30 UTC, constat de l\'éditeur, puis décision de Claude (D76) : une fois la société validée, la démonstration disparaît de tous les écrans de la société et de ses magasins et plus personne n\'y entre, sans rien effacer (lot DEMO-V).',
                'remplacee' => 'Remplacée par la décision de l\'éditeur du 15/11/2026 en soirée, reprise le 16/11/2026 vers 10 h (Q2, cahier DEMO-COPIE) : le magasin de démonstration du compte réel est retiré : aucune société n\'a plus de magasin de démonstration.',
            ],
        ],
        'Décisions métier tranchées dans la conversation (historique/DIRECTIVES.md, § 2.1)' => [
            '2.1-001' => [
                'decision' => 'Message 3, 4 (02/10) : Factures émises et reçues par l\'API SUPER PDP ; achats et retours fournisseur récupérés automatiquement, stock mis à jour',
                'regles' => ['pdp.transmission-par-la-passerelle', 'achats.achat-recu-par-l-api'],
            ],
            '2.1-002' => [
                'decision' => 'Message 5 (02/10) : Mandat accepté d\'un clic sur le site',
                'remplacee' => 'Remplacée par la délégation OAuth de chaque société à SUPER PDP (messages 136 et 137 ; CLAUDE.md, étape 2).',
            ],
            '2.1-003' => [
                'decision' => 'Message 8 (02/10) : Envoi automatique de chaque facture à sa validation, pas groupé ; clôture automatique à minuit',
                'regles' => ['pdp.transmission-par-la-passerelle', 'caisse.cloture-automatique-et-rattrapage'],
            ],
            '2.1-004' => [
                'decision' => 'Message 8 (02/10) : Les comptables ont déjà accès par la réforme : pas d\'espace à eux',
                'remplacee' => 'Remplacée par l\'espace des cabinets d\'expertise comptable (message 230 ; décision du 19/10/2026).',
            ],
            '2.1-005' => [
                'decision' => 'Message 12 (03/10) : Devis et lignes libres sans produit enregistré',
                'remplacee' => 'Remplacée : une ligne vend un produit existant ou un service (messages 106 et 110).',
            ],
            '2.1-006' => [
                'decision' => 'Message 12 (03/10) : « Une facture ne doit jamais se supprimer car c’est interdit par la loi. »',
                'regles' => ['documents.client-fige-et-facture-immuable'],
            ],
            '2.1-007' => [
                'decision' => 'Message 12 (03/10) : Vendeurs créés par le propriétaire, sans confirmation d\'e-mail',
                'regles' => ['comptes.identifiant-de-huit-chiffres', 'comptes.premier-mot-de-passe'],
            ],
            '2.1-008' => [
                'decision' => 'Message 14 (03/10) : Facture brouillon sans numéro définitif ; numéro à la validation ; plus de suppression ensuite',
                'regles' => ['documents.facture-brouillon-numerotee-a-l-emission'],
            ],
            '2.1-009' => [
                'decision' => 'Message 15 (03/10) : Aucune modification ni suppression d\'une facture',
                'regles' => ['documents.client-fige-et-facture-immuable', 'documents.facture-brouillon-numerotee-a-l-emission'],
            ],
            '2.1-010' => [
                'decision' => 'Message 15 (03/10) : Clients visibles par toute l\'équipe ; création d\'un client depuis la facture, dans une fenêtre',
                'regles' => ['fiches.client-cree-depuis-la-vente'],
            ],
            '2.1-011' => [
                'decision' => 'Message 15 (03/10) : Valeur du stock et TVA du stock visibles du propriétaire et de qui il autorise',
                'regles' => ['achats.cout-visible-avec-la-valeur-du-stock'],
            ],
            '2.1-012' => [
                'decision' => 'Message 15 (03/10) : Le propriétaire donne des autorisations par écran à ses salariés',
                'regles' => ['type.familles-d-autorisations', 'comptes.administrateurs-du-proprietaire'],
            ],
            '2.1-013' => [
                'decision' => 'Message 18 (03/10) : Une facture peut venir d\'un devis, jamais obligatoirement ; un devis se modifie',
                'regles' => ['documents.devis', 'documents.devis-transforme-en-facture'],
            ],
            '2.1-014' => [
                'decision' => 'Message 18 (03/10) : Recherche d\'un produit par lecture du code-barres',
                'regles' => ['fiches.code-barres-scanne'],
            ],
            '2.1-015' => [
                'decision' => 'Message 19 (03/10) : Avoir fournisseur sans toucher la facture d\'achat, lié à sa facture',
                'regles' => ['achats.avoir-fournisseur'],
            ],
            '2.1-016' => [
                'decision' => 'Message 19 (03/10) : Avoir de vente sur les seuls articles choisis',
                'regles' => ['paiements.avoirs-partiels-et-multiples'],
            ],
            '2.1-017' => [
                'decision' => 'Message 19 (03/10) : Brouillon modifiable, et supprimable en entier d\'un geste',
                'regles' => ['documents.facture-brouillon-numerotee-a-l-emission'],
            ],
            '2.1-018' => [
                'decision' => 'Message 19 (03/10) : Clôtures de caisse visibles par le vendeur, le propriétaire et les autorisés',
                'regles' => ['caisse.menu-ma-caisse-ou-les-caisses', 'vendeurs.releve-de-caisse'],
            ],
            '2.1-019' => [
                'decision' => 'Message 19 (03/10) : Messages sans le mot « magasin »',
                'remplacee' => 'Abandonnée par l\'éditeur le 26/10/2026 (réponses sur deux règles d\'écran, règle 1) ; la règle 2, aucun écran ne laisse deviner d\'autres magasins ou sociétés, tient.',
            ],
            '2.1-020' => [
                'decision' => 'Message 19 (03/10) : E-reporting non quotidien ; données obligatoires à chercher',
                'regles' => ['pdp.e-reporting-et-encaissements-des-services', 'caisse.fiche-de-la-cloture-et-apercu-de-l-e-reporting'],
            ],
            '2.1-021' => [
                'decision' => 'Message 20 (04/10) : Un vendeur ne clôture pas la journée sans autorisation ; il ferme sa caisse',
                'regles' => ['caisse.cloture-jamais-bloquee'],
            ],
            '2.1-022' => [
                'decision' => 'Message 20 (04/10) : Devis figé une fois converti en facture',
                'regles' => ['documents.devis'],
            ],
            '2.1-023' => [
                'decision' => 'Message 20 (04/10) : Un avoir peut reprendre plusieurs factures ; plusieurs avoirs successifs possibles',
                'regles' => ['paiements.avoirs-partiels-et-multiples'],
            ],
            '2.1-024' => [
                'decision' => 'Message 20 (04/10) : Facture d\'achat modifiable si saisie à la main, pas si reçue par API ; avoirs non modifiables',
                'regles' => ['achats.achat-recu-par-l-api'],
            ],
            '2.1-025' => [
                'decision' => 'Message 39 (04/10) : Clôture du jour sans choix de date',
                'regles' => ['caisse.cloture-jamais-bloquee'],
            ],
            '2.1-026' => [
                'decision' => 'Message 41 (04/10) : « une vraie caisse et donc chaque vendeur sa caisse »',
                'regles' => ['vendeurs.releve-de-caisse'],
            ],
            '2.1-027' => [
                'decision' => 'Message 42, 43 (04/10) : Ticket pour un particulier, facture pour un professionnel ; numérotations séparées',
                'regles' => ['societe.code-du-magasin', 'documents.colonnes-ht-ou-ttc'],
            ],
            '2.1-028' => [
                'decision' => 'Message 55 (04/10) : Référence produit facultative, sinon générée comme un numéro de séquence',
                'regles' => ['fiches.reference-produit-automatique'],
            ],
            '2.1-029' => [
                'decision' => 'Message 55 (04/10) : Une facture d\'achat porte deux numéros : celui du logiciel et celui du fournisseur',
                'regles' => ['achats.deux-numeros-d-une-facture-d-achat'],
            ],
            '2.1-030' => [
                'decision' => 'Message 56 (04/10) : Calcul en centimes entiers',
                'regles' => ['prix.sommes-des-montants-enregistres'],
            ],
            '2.1-031' => [
                'decision' => 'Message 57, 77 (04-05/10) : Le prix de vente se saisit en TTC',
                'regles' => ['prix.calcul-depuis-le-ttc'],
            ],
            '2.1-032' => [
                'decision' => 'Message 60 (04/10) : Un avoir donne un crédit imputé sur les achats suivants ; type 381 pour l\'avoir électronique',
                'regles' => ['paiements.rien-n-est-rembourse'],
            ],
            '2.1-033' => [
                'decision' => 'Message 61 (04/10) : Alerter et attendre que toutes les caisses soient fermées avant la clôture',
                'remplacee' => 'Remplacée par R5 de la série 4 : la clôture du jour ferme d\'office les caisses personnelles ouvertes.',
            ],
            '2.1-034' => [
                'decision' => 'Message 63 (04/10) : Le PDF montre le paiement par crédit d\'avoir',
                'regles' => ['paiements.mode-avoir', 'documents.reglements-imprimes-et-recus'],
            ],
            '2.1-035' => [
                'decision' => 'Message 64, 66 (04/10) : Aucun paiement supérieur au restant dû, pas de trop-perçu en crédit',
                'regles' => ['paiements.montant-egal-au-total-impute', 'paiements.plusieurs-modes'],
            ],
            '2.1-036' => [
                'decision' => 'Message 76 (05/10) : Une facture émise ne s\'annule pas',
                'regles' => ['documents.client-fige-et-facture-immuable'],
            ],
            '2.1-037' => [
                'decision' => 'Message 77 (05/10) : « le client comptoir ne doit jamais avoir un credit »',
                'regles' => ['fiches.client-comptoir', 'paiements.bon-d-avoir'],
            ],
            '2.1-038' => [
                'decision' => 'Message 78 à 97 (05-06/10) : Calculer HT, TVA et TTC « séparément », article par article',
                'remplacee' => 'Remplacée par la politique d\'arrondi unique des ventes (série 8, Q1-a et R4 ; CLAUDE.md, « Prix et TVA des ventes »).',
            ],
            '2.1-039' => [
                'decision' => 'Message 98, 99 (06/10) : Quantités en nombres entiers',
                'regles' => ['ecrans.quantites-sans-decimales'],
            ],
            '2.1-040' => [
                'decision' => 'Message 106, 109 (07/10) : Bouton « Ajouter un service », prix TTC saisi ; un produit est un bien, un service est un service',
                'regles' => ['documents.un-produit-une-ligne', 'prix.remises-et-prix'],
            ],
            '2.1-041' => [
                'decision' => 'Message 107 (07/10) : Logiciel indépendant ; aucun mélange ; repartir de zéro',
                'regles' => ['produit.magasins-isoles', 'developpement.aucune-donnee-reelle'],
            ],
            '2.1-042' => [
                'decision' => 'Message 110 (08/10) : Une ligne de vente ne change ni la description ni le prix de la fiche',
                'regles' => ['prix.remises-et-prix'],
            ],
            '2.1-043' => [
                'decision' => 'Message 110, 111 (08/10) : Un produit naît d\'une facture d\'achat',
                'regles' => ['achats.produit-ne-d-un-achat-ou-d-un-inventaire'],
            ],
            '2.1-044' => [
                'decision' => 'Message 111, 112 (08/10) : Achats auprès de particuliers : « on laisse tomber pour l\'instant […] on va revenir »',
                'a_venir' => 'Étape 14 (achats auprès de particuliers), reportée par l\'éditeur.',
            ],
            '2.1-045' => [
                'decision' => 'Message 112 (08/10) : Coût moyen pondéré (CMUP)',
                'regles' => ['achats.retour-au-cout-de-la-ligne', 'achats.verification-de-chaque-nuit'],
            ],
            '2.1-046' => [
                'decision' => 'Message 112 à 115 (08/10) : Barème de prix de vente réglable par le magasin, exemples réels proposés, désactivé par défaut mais visible',
                'regles' => ['prix.prix-de-vente-arrondi-une-fois'],
            ],
            '2.1-047' => [
                'decision' => 'Message 116, 121 à 124 (08/10) : Seul le prix de vente TTC s\'arrondit, une fois, à l\'enregistrement de l\'achat ; ensuite rien ne se recalcule',
                'regles' => ['prix.prix-de-vente-arrondi-une-fois', 'prix.sommes-des-montants-enregistres'],
            ],
            '2.1-048' => [
                'decision' => 'Message 136, 137 (08/10) : Connexion SUPER PDP par OAuth, préparée selon la documentation et testée avec des faux',
                'regles' => ['outillage.fournisseurs-externes-derriere-une-interface'],
            ],
            '2.1-049' => [
                'decision' => 'Message 156 (10/10) : Campagne de tests très approfondie',
                'a_venir' => 'Campagne de tests initiale (étape 1 bis).',
            ],
            '2.1-050' => [
                'decision' => 'Message 157, 158 (10/10) : PostgreSQL',
                'regles' => ['outillage.postgresql-seul'],
            ],
            '2.1-051' => [
                'decision' => 'Message 167 (11/10) : SUPER PDP regroupe et transmet au PPF ; PILIQI ne tient pas de calendrier de déclaration',
                'regles' => ['pdp.e-reporting-et-encaissements-des-services'],
            ],
            '2.1-052' => [
                'decision' => 'Message 171 (11/10) : Ticket transformé en facture : réglé en totalité par l\'avoir d\'annulation ; avoirs sur tickets par un vendeur autorisé',
                'a_venir' => 'Lot C-b de la chaîne TVA (transformation d\'un ticket en facture, réglée par l\'avoir d\'annulation) ; les avoirs sur tickets existent déjà (paiements.avoirs-partiels-et-multiples).',
            ],
            '2.1-053' => [
                'decision' => 'Message 172 (11/10) : Moteur de TVA centralisé',
                'a_venir' => 'Moteur de TVA centralisé (série 7, chaîne TVA), à faire avant de cocher l\'étape 1.',
            ],
            '2.1-054' => [
                'decision' => 'Message 173, 174 (11/10) : Retrait de Spatie, autorisations propres',
                'regles' => ['type.familles-d-autorisations'],
            ],
            '2.1-055' => [
                'decision' => 'Message 176 (11/10) : « chaque magasin a un seul responsable » ; l\'administrateur ne crée pas de responsable',
                'remplacee' => 'Remplacée le jour même : plusieurs responsables par magasin, qu\'un administrateur autorisé peut nommer (CLAUDE.md, « Comptes et équipe »).',
            ],
            '2.1-056' => [
                'decision' => 'Message 177, 178 (11/10) : « l\'export comptable […] creer uniqument par le proptietaire », corrigé en « Je voulais dire expert comptable »',
                'remplacee' => 'Remplacée par l\'espace des cabinets ; l\'export comptable de la société se fait à l\'étape 5.',
            ],
            '2.1-057' => [
                'decision' => 'Message 179 (11/10) : Espace « charges du magasin »',
                'a_venir' => 'Chaîne TVA et étape 5 (charges du magasin, comptabilité).',
            ],
            '2.1-058' => [
                'decision' => 'Message 181 (11/10) : Inscription d\'une société sans magasin',
                'regles' => ['comptes.inscription-par-lien', 'societe.magasins-crees-dans-l-espace-de-la-societe'],
            ],
            '2.1-059' => [
                'decision' => 'Message 210 (17/10) : Les 26 retours de la série 8 (mode « Avoir », retours par numéro, PDF, rôle après « Bonjour », administrateur sans vente, « Les caisses », pièce jointe d\'achat, import automatique, mentions à 0 %, tableaux de sélection, journal, clôtures détaillées, factures à encaisser, équipe, produits nés d\'un achat, avoirs fournisseur à la main, identifiant de connexion, e-reporting)',
                'explication' => 'Chacun des 26 retours est repris un par un dans la source « série 8 » de cette matrice, avec ses règles.',
            ],
            '2.1-060' => [
                'decision' => 'Message 210, point 6 (17/10) : « Administratori nuk duhet leju me ba shitje » (l\'administrateur ne doit pas vendre)',
                'regles' => ['comptes.administrateur-sans-vente-par-defaut'],
            ],
            '2.1-061' => [
                'decision' => 'Message 212 (18/10) : Premier mot de passe égal à l\'identifiant, changement facultatif avec une alerte',
                'regles' => ['comptes.premier-mot-de-passe'],
            ],
            '2.1-062' => [
                'decision' => 'Message 227 à 229 (19/10) : SIREN unique ; vérification par le seul courrier recommandé, remis au dirigeant en personne ; réponses A1, B1, C1, D1, E2',
                'regles' => ['verification.siren-unique-et-inscription', 'verification.courrier-recommande', 'verification.saisie-du-code'],
            ],
            '2.1-063' => [
                'decision' => 'Message 230, 231 (19/10) : Espace des cabinets d\'expertise comptable ; réponses F1, G2, H1, I1, J1, K2',
                'regles' => ['cabinets.espace-du-cabinet', 'cabinets.expert-comptable-declare'],
            ],
            '2.1-064' => [
                'decision' => 'Message 232 (19/10) : Accord pour bacon/bacon-qr-code',
                'regles' => ['verification.courrier-recommande', 'outillage.aucun-paquet-inutilise'],
            ],
            '2.1-065' => [
                'decision' => 'Message 255 à 260 (25/10) : Prix unitaires affichés au centime, calcul exact inchangé',
                'regles' => ['prix.pu-ht-a-six-decimales'],
            ],
            '2.1-066' => [
                'decision' => 'Message 256 (25/10) : « En fait les mentions je suis contre mais je sais pas si c’est mieux ou pas »',
                'remplacee' => 'Remplacée : la note de calcul des PDF est gardée et complétée (documents.note-de-calcul).',
            ],
            '2.1-067' => [
                'decision' => 'Message 275 (26/10) : Fuseau UTC de la base fixé par les migrations, contrôlé par caisse:diagnostiquer',
                'regles' => ['outillage.instants-en-utc'],
            ],
            '2.1-068' => [
                'decision' => 'Message 321 (01/11) : « je veux que cette option existe […] l\'ajoute doit se faire par son nom et par son siren de l\'expert comptable […] il se rattache tout de suite des que l\'expert comptable ouvre son compte chez piliqi […] il doit choisir que peut voir avec des autorisation » ; choix par la fenêtre de questions : premier mot de passe par un lien envoyé à l\'adresse professionnelle (7 jours), SIREN actif et 69.20Z, compte fermé au rattachement (l\'accès passe par le cabinet), plusieurs personnes d\'un seul SIREN',
                'regles' => ['cabinets.expert-comptable-declare', 'cabinets.comptes-de-l-expert-comptable-declare', 'cabinets.rattachement-de-la-declaration'],
            ],
            '2.1-069' => [
                'decision' => 'Message 323, 325 (01/11) : Phrase de l\'inscription sur les activités exonérées réécrite (« a) d\'accord pour cette phrase, et le refus reste ») : la franchise en base (art. 293 B) est prise en charge, les activités exonérées par la loi (art. 261 à 261 E) restent refusées ; astérisque du mot de passe de l\'inscription',
                'regles' => ['type.code-d-activite'],
            ],
            '2.1-070' => [
                'decision' => 'Message 324, 325 (01/11) : TVA sur la marge : case « Bien d\'occasion – TVA sur la marge » près du prix du produit, mention et article de loi sur le PDF et la facture électronique ; « 1. Quand le faire ? le b) » (dans la chaîne TVA, avant l\'étape 2 ; achats auprès de particuliers toujours à l\'étape 14) ; « 2. Comment calculer la marge ? le a) » (article par article)',
                'a_venir' => 'Chaîne TVA (TVA sur la marge, avant l\'étape 2) et étape 14 (achats auprès de particuliers).',
            ],
            '2.1-071' => [
                'decision' => 'Message 327 (01/11) : « je veut utilier le https://mailtrap.io pour les email […] tu peux faire quelque testes mais pas à chaque fois »',
                'regles' => ['emails.envoi-des-e-mails'],
            ],
            '2.1-072' => [
                'decision' => 'Message 01/11 vers 16 h 15 UTC (01/11) : Capture de php artisan queue:listen coupé au bout de 60 s (ProcessTimedOutException) sur son PC, .env réglé sur Mailtrap',
                'regles' => ['emails.envoi-des-e-mails'],
            ],
            '2.1-073' => [
                'decision' => 'Message 01/11 vers 17 h 20 UTC (01/11) : Deux captures : SIREN d\'un vrai cabinet refusé en local (« n\'est pas 69.20Z ») ; « Créer votre premier magasin » reste affiché après le premier magasin, « laisser un texte par défaut comme "Ajouter un magasin" ou écrire par deuxième, troisième »',
                'explication' => 'Refus expliqué à l\'éditeur (le SIREN essayé n\'a pas le code d\'activité 69.20Z au répertoire) ; le libellé du premier magasin a été corrigé.',
            ],
            '2.1-074' => [
                'decision' => 'Message 01/11 vers 17 h 40 UTC (01/11) : « 1a 2a 3 oui » (questions laissées par le lot A7 : émetteur de la facture rectificative, SIREN d\'un cabinet, trois choix d\'adaptation)',
                'regles' => ['societe.regularisation-apres-correction-du-siren', 'cabinets.correction-revocation-radiation'],
            ],
            '2.1-075' => [
                'decision' => 'Message 01/11 vers 18 h 00 UTC (01/11) : Capture : « 403 Forbidden » sur /societe/{uuid} après la saisie du code du courrier d\'un cabinet',
                'regles' => ['cabinets.espace-du-cabinet'],
            ],
            '2.1-076' => [
                'decision' => 'Message 01/11 vers 18 h 55 UTC (01/11) : « pour le Le cahier des charges du lot EC2: « tout comme recommandé » » (P1 a, P2 b, P3 b, P4 à P13 a)',
                'regles' => ['cabinets.expert-comptable-declare', 'cabinets.comptes-de-l-expert-comptable-declare'],
            ],
            '2.1-077' => [
                'decision' => 'Message 01/11 vers 19 h 20 UTC (01/11) : « les durées de conservation: laisse comme ils sont » (question sur les variables CONSERVATION_* de .env.example, en commentaire, valeurs par défaut dans config/conservation.php : option c)',
                'regles' => ['caisse.conservation-et-effacements'],
            ],
            '2.1-078' => [
                'decision' => 'Message 01/11 vers 21 h 30 UTC (01/11) : Deux captures : « comment pour un comptable voir les siennes. elle peut pas faire les siennes. elle vois normalemnt tout les factures de tout ou peut etre tu as d autre proposition »',
                'regles' => ['cabinets.autorisations-accordees-par-le-client'],
            ],
            '2.1-079' => [
                'decision' => 'Message 01/11 vers 22 h 10 UTC (01/11) : Trois captures : une société validée par l\'invitation de son cabinet voit « Saisir le code du courrier recommandé » et « Essayer le magasin de démonstration », « pas besoin d\'être affichés » ; ouvrir un client depuis l\'espace du cabinet mène à une page 404',
                'regles' => ['cabinets.invitation-d-une-entreprise-non-inscrite', 'cabinets.espace-du-cabinet'],
                'remplacee' => 'Remplacée en partie par la décision de l\'éditeur du 15/11/2026 en soirée, reprise le 16/11/2026 vers 10 h (Q2, cahier DEMO-COPIE) : le magasin de démonstration du compte réel est retiré : l\'étape du courrier reste cachée après une invitation ; celle de la démonstration n\'existe plus.',
            ],
            '2.1-080' => [
                'decision' => 'Message 01/11 vers 22 h 35 UTC (01/11) : « le client comptoir […] ne doit pas pouvoir aller voir ou editer […] transformer son ticket en facture […] uniquement la transformation en facture en un clique sans pouvoir creer d\'abort l\'avoir et apres la facture […] ce client ne doit jamais avoir un avoir car c\'est inconnu »',
                'regles' => ['fiches.client-comptoir'],
            ],
            '2.1-081' => [
                'decision' => 'Message 01/11 vers 22 h 50 UTC (01/11) : « 1a 2a( mais la il faut afficher qq part (peut etre dans le tableau de bord ) les avoir des client comptoires et professionel s\'il reste des avoir sans regler […] ) 3 oui »',
                'regles' => ['vendeurs.avoirs-non-utilises', 'fiches.client-comptoir'],
            ],
            '2.1-082' => [
                'decision' => 'Message 01/11 vers 22 h 58 UTC (01/11) : Trois captures : la fenêtre « Chercher un client » (et celle des produits) s\'ouvre, mais cliquer une ligne donne « This page has expired » puis « 419 Page Expired »',
                'hors_logiciel' => 'Diagnostic d\'un écran sur le PC de l\'éditeur, corrigé par le lot SL ; les tests en navigateur rejouent ces fenêtres.',
            ],
            '2.1-083' => [
                'decision' => 'Message 01/11 vers 23 h 05 UTC (01/11) : « il faut faire tous les testes en navigateur et pas que le code […] » ; « je parle de tous les actions qui se font sur navigateurs, à chaque clique il y a un comportement donc qqch qui doit se finir comme prevu »',
                'regles' => ['outillage.tests-en-navigateur'],
            ],
            '2.1-084' => [
                'decision' => 'Message 01/11 vers 23 h 10 UTC (01/11) : « 1a 2 oui 3 oui » (Pest 4 et son module browser ; chaque action testée en navigateur, balayage, chaque lot suivant ; ordre SL, NAV, ML, EC2, S9-L, S9-A, 21)',
                'regles' => ['outillage.tests-en-navigateur'],
            ],
            '2.1-085' => [
                'decision' => 'Message 01/11 vers 23 h 20 UTC (01/11) : « il faut pas que tu oublie de notes que à la fin pour l\'audit de faire tous ces testes en navigateur et les testes que tu as deja fait comme d\'habitude »',
                'a_venir' => 'Étape 15 (lots NAV-2 à NAV-5 : chaque action de chaque écran testée en navigateur pour chaque rôle).',
            ],
            '2.1-086' => [
                'decision' => 'Message 01/11 vers 23 h 30 UTC (01/11) : « mais tout les testes il faut qu\'il passe deja à partir de mtn mais aussi à la fin »',
                'regles' => ['protocole.suite-complete-sans-test-saute', 'outillage.tests-en-navigateur'],
            ],
            '2.1-087' => [
                'decision' => 'Message 01/11 vers 23 h 40 UTC (01/11) : « fait ce qui est le meilleur donc s\'il faut ajouter alors ajoute tout pour que le logiciel soit hyper performant avec zero de faille ou erreurs. je veux que le logiciel soit le meilleur de tout »',
                'a_venir' => 'Étape 15 (couverture, tests de mutation et analyse statique au plus strict, reportés par D63).',
            ],
            '2.1-088' => [
                'decision' => 'Message 01/11 vers 23 h 50 UTC (01/11) : « mais toi tu teste tout les options alors comment peux encore avoir des inantendu »',
                'explication' => 'Réponse à une question : les combinaisons sont trop nombreuses pour être toutes écrites ; des tests au hasard à graine fixe vérifient des invariants (prix.calcul-depuis-le-ttc).',
            ],
            '2.1-089' => [
                'decision' => 'Message 02/11 vers 01 h 05 UTC (02/11) : Capture « Envoyer par e-mail : Ticket de caisse TK-PARIS-2026-000001 » : « tous les envois des mails ils s\'envoient pas, comme ex une facture ou ticket ou devis donc rien ne s\'envoie »',
                'regles' => ['emails.envoi-des-e-mails'],
            ],
            '2.1-090' => [
                'decision' => 'Message 02/11 vers 01 h 40 UTC (02/11) : « je vois que le vendeur ne vois pas ce qui reste à payer ou Factures à encaisser » ; « si je coche « Factures : voir celles de toute l\'équipe » alors il voit tous les factures des autres et je veux pas comme ca. donc par defaut il faut que chacun voit tout les siennes »',
                'regles' => ['vendeurs.factures-a-encaisser', 'vendeurs.ses-factures'],
            ],
            '2.1-091' => [
                'decision' => 'Message 02/11 vers 01 h 50 UTC (02/11) : Capture de la caisse : « Il reste 20,00 € à répartir. » affiché deux fois après le clic sur « Encaisser » ; « il faut affiche une seul fois même si cliquer sur encaisser »',
                'regles' => ['hors.ecrans-de-la-vente'],
            ],
            '2.1-092' => [
                'decision' => 'Message 02/11 vers 01 h 55 UTC (02/11) : Capture de la fiche d\'un avoir : « il faut que les factures sur Crédit appliqué soit cliquable pour aller voir la facture ou ticket comme les avoirs »',
                'regles' => ['ecrans.numeros-de-documents-cliquables'],
            ],
            '2.1-093' => [
                'decision' => 'Message 02/11 vers 02 h 30 UTC (02/11) : (suite du constat des e-mails) envoi réussi avec QUEUE_CONNECTION=sync, PDF trouvé',
                'regles' => ['emails.envoi-des-e-mails'],
            ],
            '2.1-094' => [
                'decision' => 'Message 02/11 vers 07 h 55 UTC (02/11) : « Fais comme tu proposes - recommandé » (rythme des nouvelles tentatives d\'un envoi d\'e-mail raté : option b, 0, +30 s, +2 min)',
                'regles' => ['emails.envoi-des-e-mails'],
            ],
            '2.1-095' => [
                'decision' => 'Message 02/11 vers 08 h 55 UTC (02/11) : Devis acceptés ou refusés par le client en ligne, puis payés à distance (carte, Apple Pay, Google Pay, Pay by Bank, PayPal) ; « oui » pour le lien Accepter / Refuser plus tôt, « si tu peux faire hyper sécurisé »',
                'regles' => ['documents.reponse-du-client-au-devis'],
            ],
            '2.1-096' => [
                'decision' => 'Message 02/11 vers 10 h 00 UTC (02/11) : Stock d\'un devis accepté : « je choisis le a) » ; « le devis accepté n\'a pas l\'option de le transformer en facture ! […] ajouter sur la facture […] à partir du devis accepté numéro de devis […] le devis reste toujours »',
                'regles' => ['documents.devis-transforme-en-facture'],
            ],
            '2.1-097' => [
                'decision' => 'Message 02/11 vers 10 h 15 UTC (02/11) : « j\'accepte tes propositions de 1 à 5 » (stock prévenu sans réservation, « Transformer en facture » sur la fiche et grisé expliqué, mention du devis sur la facture, devis gardé et lié, prix du devis repris)',
                'regles' => ['documents.devis-transforme-en-facture'],
            ],
            '2.1-098' => [
                'decision' => 'Message 02/11 vers 10 h 30 et 10 h 45 UTC (02/11) : « dans les factures et même dans les tickets ne marque pas les méthodes de paiements […] placer tout à gauche du TTC total » ; « je parle si le règlement de la facture est fait en plusieurs méthodes, dont par carte ou espèces etc »',
                'regles' => ['documents.reglements-imprimes-et-recus', 'paiements.plusieurs-modes'],
            ],
            '2.1-099' => [
                'decision' => 'Message 02/11 vers 11 h 25 UTC (02/11) : Capture d\'une facture (2 × 8,33 € imprimé 16,67 €) : « je suis pas content avec les calculs […] il y aura toujours des centimes d\'écart mais moi je veux pas »',
                'remplacee' => 'Tranchée ensuite : Q-CALC2 (a) et PU HT imprimé tel qu\'enregistré (réponses du 09/11/2026).',
            ],
            '2.1-100' => [
                'decision' => 'Message 02/11 vers 11 h 35 UTC (02/11) : « je veux être rassuré de ne pas avoir de problème avec l\'État […] ce que tu as récolté et ce que tu as payé comme TVA »',
                'regles' => ['prix.achats-aux-montants-du-fournisseur', 'achats.tva-des-achats-recopiee'],
            ],
            '2.1-101' => [
                'decision' => 'Message 02/11 vers 22 h 10 UTC (02/11) : « T1 = oui, T2 = oui, T3 = oui, r1 = oui, r2 = oui, les C = non »',
                'regles' => ['achats.tva-des-achats-recopiee', 'prix.achats-aux-montants-du-fournisseur'],
            ],
            '2.1-102' => [
                'decision' => 'Message 02/11 vers 22 h 25 UTC (02/11) : « s\'il y a quelque chose à faire moi à la main comme .env alors tu me dis toujours »',
                'hors_logiciel' => 'Forme des comptes rendus (D52).',
            ],
            '2.1-103' => [
                'decision' => 'Message 03/11 vers 00 h 15 UTC (03/11) : Q-TIERS (police et initiales chargées par Filament depuis des sites tiers) : « oui recommandé »',
                'regles' => ['ecrans.aucun-site-tiers'],
            ],
            '2.1-104' => [
                'decision' => 'Message 03/11 vers 00 h 50 UTC (03/11) : Q-MAJ (failles aussitôt, mises à jour régulières à chaque relance de la campagne et avant la production, versions majeures sur décision) : « oui »',
                'remplacee' => 'Remplacée le 06/12/2026 (VERSIONS-06-12) : pendant le développement, aucun paquet ne se met à jour, sauf à la demande de l\'éditeur, et la faille d\'un paquet laisse l\'audit rouge, comme alerte, sans réparation ni blocage ; à la mise en production, tout se met à jour et se teste, puis les paquets restent toujours à jour.',
            ],
            '2.1-105' => [
                'decision' => 'Message 03/11 vers 00 h 55 UTC (03/11) : Captures : rangée d\'un produit choisi « très blanc brillant […] on voit presque rien » ; « changer la couleur belle et le texte soit visible »',
                'regles' => ['hors.rangees-choisies-lisibles'],
            ],
            '2.1-106' => [
                'decision' => 'Message 03/11 vers 01 h 10 et 01 h 35 UTC (03/11) : Téléchargement des documents par période (calendrier, « Tout sélectionner ») ; réponses : « e1 = tout (… chaque création [saisie manuelle] doit avoir sa vraie facture en pièce jointe … pareil pour les avoirs des fournisseurs … option pour sélectionner uniquement "Saisie manuelle") ; E2 les deux options (zip ou CSV) ; E3 = oui c\'est le propriétaire qui doit donner leur autorisation pour chacun ; E4 = même logique ; E5 = chaque magasin pour tout le monde et le reste comme tu as dit ; E6 = comme tu veux »',
                'regles' => ['telechargement.calendrier-types-zip-et-csv', 'telechargement.autorisation-du-proprietaire', 'achats.piece-du-fournisseur'],
            ],
            '2.1-107' => [
                'decision' => 'Message 03/11 vers 01 h 55 UTC (03/11) : « F1 = b), F2 = oui »',
                'regles' => ['achats.piece-du-fournisseur'],
            ],
            '2.1-108' => [
                'decision' => 'Message 07/11 vers 22 h 35 UTC (07/11) : « ecoute je retire ce que j\'ai dit pour ca. donc tu peux installer ce que tu veux […] installe tout ce que juge utile pour securise le logiciel et rendre perfromant et sans faille et sans erreurs. donc tu est libre d installler tout ce que tu vois utile pour le logiciel »',
                'regles' => ['outillage.aucun-paquet-inutilise'],
            ],
            '2.1-109' => [
                'decision' => 'Message 07/11 vers 23 h 25 UTC (07/11) : « Un PDF peut contenir du JavaScript, des actions automatiques ou des fichiers joints, comme le XML d\'une Factur-X. Rien de cela n\'est contrôlé. alors il faut controlle les fichier car peuvent pirate le logiciel ou le sit e ou lle system »',
                'regles' => ['fichiers.pdf-sans-code-actif', 'fichiers.type-lu-et-nom-reecrit'],
            ],
            '2.1-110' => [
                'decision' => 'Message 07/11 vers 23 h 40 UTC (07/11) : Trois archives d\'audits (corrections, cabinets, audit PG17) : « il faut que tu lise tout ces que te donne. c\'est tres important pour logiciel »',
                'hors_logiciel' => 'Lecture des audits remis par l\'éditeur, appliqués par le lot AUD.',
            ],
            '2.1-111' => [
                'decision' => 'Message 12/11 à 02 h 22 et 02 h 26 UTC (12/11) : « donc cette colonne tu laisse vide car il faut remplire par l expert comptable ou etc. mais tu mets tes decision dans une colenne à part comme t as nomé toi "Réponse préparée et decidé par Claude" », puis « mais ce sont plus mes reponse car tu va enleve et tu va mettre tes reponse (decision) à la place. donc mes decision tu va juste supprimer »',
                'hors_logiciel' => 'Façon de travailler ou tenue du document de l\'éditeur, sans règle du logiciel.',
            ],
            '2.1-112' => [
                'decision' => 'Message 12/11 à 02 h 13 UTC (12/11) : « tu fait rien pour le demo, laisse comme est mtn et juste tu autorise que le proprietaire puisse faire tout dans le compte demo, vendre et tout tout les autorisation qui existe. donc les button tu laisse car les button s affiche uniquement quand on est sur le compte demo »',
                'remplacee' => 'Remplacée par la décision de l\'éditeur du 15/11/2026 en soirée, reprise le 16/11/2026 vers 10 h (Q2, cahier DEMO-COPIE) : le magasin de démonstration du compte réel est retiré.',
            ],
            '2.1-113' => [
                'decision' => 'Message 12/11 à 02 h 06 et 02 h 07 UTC (12/11) : « je pense laisser tombre pour le demo car tu me parle des loi exigant. […] on garde le demo peut etre pour toujours car la loi exige. mais le proprietaire doit pouvour faire tout dans un compte demo car sinon comment il va s entrainer si fait pas des facture et tout le reste. »',
                'remplacee' => 'Remplacée par la décision de 02 h 13 UTC le même jour (D71), puis par la décision de l\'éditeur du 15/11/2026 en soirée, reprise le 16/11/2026 vers 10 h (Q2, cahier DEMO-COPIE) : le magasin de démonstration du compte réel est retiré.',
            ],
            '2.1-114' => [
                'decision' => 'Message 12/11 à 01 h 36 et 01 h 43 UTC (12/11) : « donc tu fait le code en se basant sur "Réponse préparée par Claude" et toi regarde au fur à mesure sur la case "Réponse du professionnel" afin que tu fait ce qui dit cette case […] », puis « qunad tu remplis alors n ecris pas tres courte les phrases car je veux comprendre tes decision en detaillant un peu »',
                'a_venir' => 'Lot PRO, après la chaîne en cours (D69 et D76).',
            ],
            '2.1-115' => [
                'decision' => 'Message 12/11 de 00 h 33 à 01 h 30 UTC (12/11) : « tout ce qui est fait ou creer sur demonstration ne doit jamais passer en magasin vrai quand la societe confirme avec le code », puis « il faut supprimer ce qui se fait avec demo. peut etre il faut cherche avec son uuid tout ces fait »',
                'remplacee' => 'Remplacée par D71, puis par la décision de l\'éditeur du 15/11/2026 en soirée, reprise le 16/11/2026 vers 10 h (Q2, cahier DEMO-COPIE) : le magasin de démonstration du compte réel est retiré.',
            ],
            '2.1-116' => [
                'decision' => 'Message 12/11 à 01 h 12 UTC (12/11) : « mais re rempli aussi celles que j ai remplis car tu m as propose meilleur, donc tu remplie meme les miennes »',
                'a_venir' => 'Étape 2 et étape 15 pour T106 à T114 ; l\'aperçu de l\'e-reporting de l\'étape 1 existe (caisse.fiche-de-la-cloture-et-apercu-de-l-e-reporting).',
            ],
            '2.1-117' => [
                'decision' => 'Message 11/11 de 21 h 54 à 23 h 55 UTC (11/11) : Écrit dans la colonne « Réponse du professionnel » de 19 lignes de l\'onglet « À faire vérifier par un professionnel » (T1.1 à T1.4, T1.7, T2.1 à T2.9, T3.1 à T3.4, T4.5) : « Règle validée et imposée par le concepteur (annule et remplace l\'attente de validation par un expert-comptable) » (T1.3, T1.4 ; textes complets dans scratchpad/onglet2-844/lignes.txt)',
                'remplacee' => 'Remplacée le 12/11/2026 par D72.',
            ],
            '2.1-118' => [
                'decision' => 'Message 11/11 vers 11 h 45 UTC (11/11) : « B », à ma question « préférez-vous chercher un expert-comptable dès maintenant, ou faire une seule revue fiscale avant la mise en production (T38) ? »',
                'a_venir' => 'Étape 15 (revue fiscale unique avant la mise en production).',
            ],
            '2.1-119' => [
                'decision' => 'Message 11/11 vers 10 h 15 UTC (11/11) : T45 (écrit dans la colonne « Votre réponse » du tableau « Le plus urgent ») : « les liens doivent restés bloqué / pendant que le cabinet et suspendu / donc les clients des cabinet ne peuvent pas accepter son invitation pendant ce temps mais les client peuvent refuser s ils veulent »',
                'regles' => ['cabinets.rien-avant-d-etre-verifie-et-actif'],
            ],
            '2.1-120' => [
                'decision' => 'Message 11/11 vers 10 h 35 UTC (11/11) : « il faut qe tu mettes tous à part pour tranchar un par un et non complet car je me perd », puis « oui » à ma proposition (T58.1 à T58.4)',
                'hors_logiciel' => 'Façon de travailler ou tenue du document de l\'éditeur, sans règle du logiciel.',
            ],
            '2.1-121' => [
                'decision' => 'Message 11/11 vers 10 h 30 UTC (11/11) : « je t ai dit tout ce qui est comptable ou juriste etc tu mets la et tu note par comme T58 donc pour savoir tout de suite de quoi est à confirmer?!! »',
                'hors_logiciel' => 'Façon de travailler ou tenue du document de l\'éditeur, sans règle du logiciel.',
            ],
            '2.1-122' => [
                'decision' => 'Message 11/11 vers 10 h 15 UTC (11/11) : « tu creer un nouveau tab pour ce qu on va apliquer à la fin et que je moi je les vois et toi tu te base sur ca pour la fin du logiciel » (faketime oublié dans ma liste)',
                'hors_logiciel' => 'Façon de travailler ou tenue du document de l\'éditeur, sans règle du logiciel.',
            ],
            '2.1-123' => [
                'decision' => 'Message 11/11 vers 09 h 35 UTC (11/11) : « il faut que change ta méthode pour que tu finisse le logiciel très rapidement […] les tests se font une fois à la fin d\'un lot ou tu laisses que pour github […] tu enlèves par exemple larastan et psalm, dont ceux tu gardes juste pour la fin du logiciel […] Donc tu fais comme tu as fait au début du logiciel »',
                'hors_logiciel' => 'Méthode rapide (D63).',
            ],
            '2.1-124' => [
                'decision' => 'Message 11/11 vers 03 h 40 UTC (11/11) : « 1 et 2 » (à mes propositions pour consommer moins)',
                'hors_logiciel' => 'Méthode des agents (D62).',
            ],
            '2.1-125' => [
                'decision' => 'Message 11/11 vers 03 h 32 UTC (11/11) : « oui » (à ma proposition de passer EC2, DV et S9-L de « extra » à « max »)',
                'hors_logiciel' => 'Façon de travailler ou tenue du document de l\'éditeur, sans règle du logiciel.',
            ],
            '2.1-126' => [
                'decision' => 'Message 11/11 vers 03 h 05 UTC (11/11) : « donc tu fait pour tout jusqu à la fin du logiciel par 2 commit c est ca? »',
                'hors_logiciel' => 'Méthode des lots (D61).',
            ],
            '2.1-127' => [
                'decision' => 'Message 11/11 vers 02 h 39 UTC (11/11) : « t104:Choix A (ma proposition) : une seule liste de cases pour tous les magasins choisis. »',
                'regles' => ['cabinets.magasins-choisis'],
            ],
            '2.1-128' => [
                'decision' => 'Message 11/11 vers 02 h 00 UTC (11/11) : « il a fait quoi le TY1 car il a pris trop de temps !! » (après « il a fait qui le TY1 »)',
                'hors_logiciel' => 'Façon de travailler ou tenue du document de l\'éditeur, sans règle du logiciel.',
            ],
            '2.1-129' => [
                'decision' => 'Message 11/11 entre 00 h 10 et 00 h 30 UTC (11/11) : « quand la societe soit lié avec / l\'expert comptable alors la societe / doit poivoir avoir plusieurs case pour / cocher selon par ex: ce comptable peut voir / et analyser et telecharger de tous les magasin ou que pour pour les magasin qui doit les cocher par magasin, donc il doit appuyer tout les magasins ou à cocher par magasin et quoi peut faire. donc meme la societe doit avoir les case pour lui permetrre de voir quelles menus du magasin ou de la societe car peut etre la societe veut pas que son comptable voit tout. » (écrit dans la colonne « Votre réponse » de T44)',
                'regles' => ['cabinets.magasins-choisis', 'cabinets.autorisations-accordees-par-le-client'],
            ],
            '2.1-130' => [
                'decision' => 'Message 11/11 vers 00 h 10 UTC (11/11) : « oui » (écrit dans la colonne « Votre réponse » de T43)',
                'regles' => ['ecrans.numeros-de-documents-cliquables', 'hors.rangees-choisies-lisibles'],
            ],
            '2.1-131' => [
                'decision' => 'Message 10/11 à 23 h 59 UTC (10/11) : « voila comme ca tu ajoute toujour dans cette endroit »',
                'hors_logiciel' => 'Façon de travailler ou tenue du document de l\'éditeur, sans règle du logiciel.',
            ],
            '2.1-132' => [
                'decision' => 'Message 10/11 à 23 h 56 UTC (10/11) : « il faut que tu mettes tout les "Le plus urgent" de la fiche dans un tableux pret à ecrire ma reponse. tu mets comme dans "mes question et vosreponses" dans le tableaux pret à remplir ma reponse car comme tu as fait mtn il aller chercher et copier et ajouter la colonne, c\'est pas pratique comme ca. »',
                'hors_logiciel' => 'Façon de travailler ou tenue du document de l\'éditeur, sans règle du logiciel.',
            ],
            '2.1-133' => [
                'decision' => 'Message 10/11 vers 23 h 50 UTC (10/11) : « oui » (écrit par l\'éditeur dans le document, ligne T42 qu\'il a ajoutée dans « Mes questions et vos réponses »)',
                'regles' => ['hors.ecrans-de-la-vente'],
            ],
            '2.1-134' => [
                'decision' => 'Message 10/11 à 23 h 33 UTC (10/11) : « « T41 : cacher » pour que cette partie soit cachée à qui n’a pas le droit de voir les paiements ; »',
                'regles' => ['hors.ecrans-de-la-vente'],
            ],
            '2.1-135' => [
                'decision' => 'Message 10/11 à 23 h 08 UTC (10/11) : « pour dans la "PILIQI — Ce qui reste à trancher" il faut que tu mette ou qqpart ensemble ou strict à part: donc quand tu m \'as proposé et ce que tu vas me proposer il faut mettre à part meme si moi j\'ai repondu autrement malgre que tu m\'as dit par exemple il faut voir avec l expert comptable,donc tu me mets tout tes question ou demande pour que je demand l\'avis de l expert comptable ou juriste ou etc. car je veux toujour avoir dans un tableaux tout ce genre de question meme si moi j\'ai repondu autrement malgre ton avertissement »',
                'hors_logiciel' => 'Façon de travailler ou tenue du document de l\'éditeur, sans règle du logiciel.',
            ],
            '2.1-136' => [
                'decision' => 'Message 10/11 à 18 h 16 UTC (10/11) : « T’as dit « • Quand vous avez tranché, je range le point dans « Déjà tranché », avec la date et vos mots, et j\'applique la décision dans le logiciel. » alors tu mets tout mes décisions que j’ai fait depuis le début et aussi à part tes questions avec mes reponses ( décision) et tu mets à part ce qui reste à faire et surtout ceux qui sont liés expert comptable et ceux pour les api etc »',
                'hors_logiciel' => 'Façon de travailler ou tenue du document de l\'éditeur, sans règle du logiciel.',
            ],
            '2.1-137' => [
                'decision' => 'Message 10/11 vers 15 h 20 UTC (10/11) : « Je veux que tu mettes dans une note spéciale pour tout ce que tu m’as dit et ce que tu va dire ce que reste à confirmer par mes propos moyens […] après moi ke dois trancher car si non je vais oublier ce que tu me dis. D’accord »',
                'hors_logiciel' => 'Façon de travailler ou tenue du document de l\'éditeur, sans règle du logiciel.',
            ],
            '2.1-138' => [
                'decision' => 'Message 09/11 vers 23 h 00 UTC (09/11) : « exact, A, oui » (réponses aux trois questions : affichage du PU HT des documents aux professionnels ; couverture des branches ; invitations ouvertes d\'un cabinet suspendu)',
                'regles' => ['prix.pu-ht-a-six-decimales', 'cabinets.rien-avant-d-etre-verifie-et-actif'],
                'remplacee' => 'Remplacée en partie le 14/11/2026 (DEMO-V-PU-HT-14-11) : « exact » ne vaut plus que pour le PU HT enregistré ; le PU HT d\'une vente s\'affiche partout comme celui d\'un article. « A » et « oui » tiennent.',
            ],
            '2.1-139' => [
                'decision' => 'Message 09/11 vers 21 h 05 UTC (09/11) : « pourquoi le niveau est 6 et s’il peut monter au plus strict, 10 pour Larastan et 1 pour Psalm » (vers 20 h 34), puis, après les mesures et la proposition : « oui + Psalm 1 » (un premier envoi, interrompu et remplacé par l’éditeur, ajoutait « mais tu faise ce que tu vois la meilleurs option »)',
                'a_venir' => 'Étape 15 (lots TY3, PS1 et PS2), reportée par D63.',
            ],
            '2.1-140' => [
                'decision' => 'Message 09/11 vers 10 h 55 UTC (09/11) : « fais-le plus tôt, dans le lot suivant » (après le constat C7 : « Vos tickets de caisse restent possibles » affiché avant la validation)',
                'regles' => ['documents.identite-legale-complete', 'verification.avant-la-validation'],
            ],
            '2.1-141' => [
                'decision' => 'Message 09/11 vers 09 h 45 UTC (09/11) : « caisse à l\'étape 3 » (après « je vois que tu avance du tout avec QA ??? » et l\'explication de la durée des tests de mutation)',
                'a_venir' => 'Étape 3 (tests de mutation de la caisse sécurisée, du registre et des clôtures).',
            ],
            '2.1-142' => [
                'decision' => 'Message 09/11 vers 09 h 15 UTC (09/11) : « « (a) » pour garder l’affichage au centime ; et montre moi la meme pdf avec cette decision afin que je compare »',
                'regles' => ['prix.pu-ht-a-six-decimales'],
                'remplacee' => 'Remplacée en partie le 14/11/2026 par la règle (b) (REGLE-B-14-11) : le calcul par cumul (Q-CALC2 (a)) laisse place au calcul ligne par ligne ; l\'affichage au centime tient.',
            ],
            '2.1-143' => [
                'decision' => 'Message 09/11 vers 01 h 32 UTC (09/11) : « Et dans la facture que tu m as envoyé il y a apparemment +0.26€ de plus, alors sera accepté ou pas . Car comme j’aime bcp p’us »',
                'explication' => 'Question, pas une décision : l\'écart est accepté selon la tolérance européenne ; la règle des ventes, Q-CALC2 (a) à l\'époque, est depuis le 14/11/2026 la règle (b) (REGLE-B-14-11).',
            ],
            '2.1-144' => [
                'decision' => 'Message 09/11 vers 00 h 10 UTC (09/11) : « tout en a, Q-AUD6 oui, Q-AUD7 oui »',
                'regles' => ['protocole.lectures-hors-du-scope-filtrees', 'achats.verification-de-chaque-nuit'],
            ],
            '2.1-145' => [
                'decision' => 'Message 08/11 vers 19 h 30 UTC (08/11) : « Donc ces calcules seront appliquées pour tout »',
                'remplacee' => 'Remplacée le 09/11/2026 par Q-CALC2 (a).',
            ],
            '2.1-146' => [
                'decision' => 'Message 08/11 vers 19 h 20 UTC (08/11) : « Non tu va jamais recalculer donc tu va juste compter à partir des prix existants et pas recalculer comme par exemple tu recalcule pas à l\'inverse »',
                'remplacee' => 'Remplacée le 09/11/2026 par Q-CALC2 (a).',
            ],
            '2.1-147' => [
                'decision' => 'Message 08/11 vers 19 h 10 UTC (08/11) : « Non j\'ai dit tu fait séparément ht et ttc donc 8.33+8.33=16,66 et 10+10=20 »',
                'remplacee' => 'Remplacée le 09/11/2026 par Q-CALC2 (a).',
            ],
            '2.1-148' => [
                'decision' => 'Message 08/11 de 13 h 35 à 14 h 55 UTC (08/11) : Arrondi des factures (discussion avec un tiers sur « l\'arrondi à la ligne ») ; réponses : « non non tu calcule par linga la tva et pas par le total des article […] » ; « non tu calcule separement par ligne d accord 10€ttc et 8.33€ht » ; « mais juste il faut calcule la avec la tva ling par linge mais pas affiche 8.3333 mais 8.33€ht » ; « Je veux calcule ligne par ligne avec sa tva et arrondir par ligne et non par total. Donc 8.33ht*2=16,66 et pareil 10€ttc et après le total de calcul par rapport aux lignes »',
                'remplacee' => 'Remplacée le 09/11/2026 par Q-CALC2 (a).',
            ],
            '2.1-149' => [
                'decision' => 'Message 08/11 vers 13 h 20 UTC (08/11) : Conseil lu sur internet (précision des calculs financiers : bibliothèques décimales reconnues plutôt que des nombres à virgule flottante) : « je crois qu\'il a raison mais tu me dit aussi c\'est bien d\'apliquer ca »',
                'regles' => ['prix.calcul-depuis-le-ttc', 'prix.sommes-des-montants-enregistres'],
            ],
            '2.1-150' => [
                'decision' => 'Message 08/11 vers 00 h 00 UTC (08/11) : « et je veux pas que tu fasse sqlite car j\'utilis que postgresql pour la production et developemnet du coup pas besion sqlite »',
                'regles' => ['outillage.postgresql-seul'],
            ],
            '2.1-151' => [
                'decision' => 'Message 07/11 vers 23 h 57 UTC (07/11) : « q-fi1(a), q-fi2 (a) »',
                'regles' => ['fichiers.pdf-sans-code-actif', 'fichiers.photo-sans-metadonnees'],
            ],
            '2.1-152' => [
                'decision' => 'Message 07/11 vers 22 h 40 UTC (07/11) : « et avec phpstan tu doit alors controle tout le logiciel ? »',
                'explication' => 'Réponse à une question sur l\'analyse statique (tout le code, à chaque envoi), reportée à l\'étape 15 par D63.',
            ],
            '2.1-153' => [
                'decision' => 'Message 322 (01/11) : « 1a 2a 3a 4a » : constat 10 d\'EC (refus d\'inviter le SIREN d\'un cabinet gardé, exception écrite dans CLAUDE.md) ; Q-AF10 (rouge à partir du 31e jour sans preuve d\'export) ; Q-AF12 (preuve notée même dans un magasin fermé) ; Q-AF13 (« Garder », « C\'est vérifié », date du visa)',
                'regles' => ['cabinets.invitation-d-un-siren', 'hors-france.preuves-d-export', 'statuts.lecture-seule'],
            ],
        ],
        'Réponses de l\'éditeur à la série 9, du 26/10/2026 au 02/11/2026 (serie9/reponses-serie9.md)' => [
            'Q1' => [
                'decision' => 'Un produit n\'a qu\'une ligne partout où l\'on ajoute des produits (caisse, facture, devis, facture d\'achat, inventaire d\'ouverture) ; le choisir de nouveau, par n\'importe quel geste, augmente la quantité de sa ligne.',
                'regles' => ['documents.un-produit-une-ligne', 'achats.une-ligne-par-produit'],
            ],
            'Q2' => [
                'decision' => 'Produit déjà sur une ligne remisée ou à un autre prix que sa fiche : selon le droit ; avec l\'autorisation des remises, la quantité augmente au prix de la ligne ; sans elle, l\'ajout est refusé avec un message, jamais une seconde ligne.',
                'regles' => ['documents.un-produit-une-ligne', 'prix.remises-et-prix'],
            ],
            'Q3' => [
                'decision' => 'Services : même règle ; un service sans prix de référence saisi à un autre prix a sa propre ligne.',
                'regles' => ['documents.un-produit-une-ligne'],
            ],
            'Q4' => [
                'decision' => 'Qui voit quoi dans « À faire » : « À faire » et « À surveiller » ; l\'expert-comptable, cabinet lié comme expert-comptable de la société, n\'en voit rien.',
                'regles' => ['vendeurs.tableau-de-bord'],
            ],
            'Q5' => [
                'decision' => 'Facture d\'achat avec le même produit à deux prix : toujours une seule ligne, au prix moyen, l\'écart d\'un centime accepté ; à l\'étape 2, deux lignes du même produit d\'une facture reçue se réunissent ou passent en saisie manuelle, à trancher au lot de cette étape.',
                'regles' => ['achats.une-ligne-par-produit'],
            ],
            'Q6' => [
                'decision' => 'Vendeur qui encaisse sans pouvoir contre-passer : qui encaisse voit ses factures à encaisser.',
                'regles' => ['vendeurs.factures-a-encaisser'],
            ],
            'Q7' => [
                'decision' => 'Un brouillon ou un devis apparaît dans « À faire » tout de suite ; un devis envoyé 7 jours avant la fin de sa validité, un devis accepté aussitôt.',
                'regles' => ['vendeurs.tableau-de-bord'],
            ],
            'Q8' => [
                'decision' => 'Espace de la société : des nombres par magasin et par groupe, sans nom de client ni numéro de document.',
                'regles' => ['vendeurs.a-faire-de-la-societe'],
            ],
            'Q9' => [
                'decision' => 'Aucun menu n\'affiche plus de nombre et les listes n\'ont pas d\'onglets avec des nombres : le tableau de bord est le seul endroit où se voit ce qui reste à faire.',
                'regles' => ['vendeurs.tableau-de-bord'],
            ],
            'S9L-6' => [
                'decision' => 'Un brouillon rouvert n\'est jamais réuni d\'office ; seul un nouvel ajout se réunit ; le domaine refuse tout document qui porte deux lignes du même produit, quel que soit l\'écran ou l\'API.',
                'regles' => ['documents.un-produit-une-ligne'],
            ],
            'Q-AF10' => [
                'decision' => 'Une vente hors de l\'Union européenne sans sa preuve de douane est en orange jusqu\'au 30e jour après la date de la facture, en rouge à partir du 31e, en jours du calendrier du magasin.',
                'regles' => ['hors-france.preuves-d-export'],
            ],
            'Q-AF12' => [
                'decision' => 'Une preuve d\'exonération se note encore dans un magasin en lecture seule, par qui a l\'autorisation de la noter.',
                'regles' => ['hors-france.preuves-d-export', 'statuts.lecture-seule'],
            ],
            'Q-AF13' => [
                'decision' => '« Garder » une nomination d\'un responsable par un administrateur, « C\'est vérifié » pour un écart Sirene après la validation, date du visa d\'un ticket détaxé : chaque ligne quitte l\'« À faire » une fois le geste fait, inscrit au journal d\'audit.',
                'regles' => ['comptes.nomination-des-responsables', 'verification.reverification-et-ecarts', 'hors-france.detaxe'],
            ],
            'AVOIRS-01-11' => [
                'decision' => 'Le 01/11/2026 vers 22 h 50 : les avoirs non utilisés (bons d\'avoir du client comptoir et crédits des clients) se voient au tableau de bord du magasin et, en nombres et montants par magasin, dans l\'espace de la société ; le client comptoir n\'apparaît plus dans la liste des clients.',
                'regles' => ['vendeurs.avoirs-non-utilises', 'fiches.client-comptoir'],
            ],
            'SIENNES-02-11' => [
                'decision' => 'Le 02/11/2026 vers 01 h 40 : chacun voit toutes ses factures à encaisser ; « voir celles de toute l\'équipe » reste une autorisation à cocher.',
                'regles' => ['vendeurs.factures-a-encaisser', 'vendeurs.ses-factures'],
            ],
        ],
        'Décisions de Claude de l\'onglet « À faire vérifier par un professionnel » (D76), appliquées sans attendre ; une réponse du professionnel prime (decisions-affichage/sortie/section-*.md)' => [
            'T1.1' => [
                'decision' => 'Paiements de services par des particuliers dans l\'e-reporting : Les paiements de particuliers pour des services seront déclarés dans l\'e-reporting, TTC par taux et par jour, sauf option pour les débits ; en franchise, à 0 %, tous les deux mois.',
                'regles' => ['pdp.e-reporting-et-encaissements-des-services'],
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : envoi des paiements ; ceux des services d\'un magasin en franchise en base, vendus à 0 %, que l\'aperçu de l\'étape 1 ne compte pas (EReportingDesParticuliers), partiront tous les deux mois, avec la déclaration de la franchise chez SUPER PDP (T65.5).',
            ],
            'T1.3' => [
                'decision' => 'Paiement partiel d\'une prestation dans l\'e-reporting : Un paiement partiel se déclarera à sa date, réparti entre les taux au prorata de leur TTC dans le document ; l\'avoir d\'un service payé se déduira le jour où son crédit sert.',
                'regles' => ['pdp.e-reporting-et-encaissements-des-services'],
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : envoi des paiements ainsi répartis, que l\'aperçu de l\'étape 1 calcule déjà.',
            ],
            'T1.4' => [
                'decision' => 'Paiement d\'une vente mêlant biens et services : D\'une vente qui mêle biens et services, seule la part des services entrera dans la déclaration des paiements, au prorata en cas de paiement partiel.',
                'regles' => ['pdp.e-reporting-et-encaissements-des-services'],
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : envoi de la part des services, que l\'aperçu de l\'étape 1 calcule déjà.',
            ],
            'T2.1-comptable' => [
                'decision' => 'Codes de TVA d\'un export hors de l\'Union : Un export hors de l\'Union partira avec la catégorie G, le taux 0, le code VATEX-EU-G et sa mention d\'exonération, en facture électronique pour un client établi en France, sinon en e-reporting.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : catégorie G, code VATEX-EU-G et circuit (facture électronique pour un client établi en France, sinon e-reporting) ; l\'aperçu de l\'étape 1 range déjà l\'export à un particulier en TNT1 sans marque d\'attente.',
            ],
            'T2.2-comptable' => [
                'decision' => 'Codes de TVA d\'une livraison vers un DOM : Une livraison vers un DOM partira en catégorie G, taux 0, code VATEX-EU-G avec sa mention, en facture électronique pour un professionnel de Guadeloupe, Martinique ou La Réunion, en e-reporting vers la Guyane ou Mayotte.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : catégorie G, code VATEX-EU-G et circuit de la livraison vers un DOM.',
            ],
            'T2.3-comptable' => [
                'decision' => 'Codes de TVA d\'une société en franchise : Les factures d\'une société en franchise partiront en catégorie E, taux 0, avec « TVA non applicable, art. 293 B du CGI », le code VATEX-FR-FRANCHISE et son n° de TVA ; sans n° de TVA, autre règle (T2.10).',
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : catégorie E, code VATEX-FR-FRANCHISE et n° de TVA des factures d\'une société en franchise (T2.10 sans n° de TVA).',
            ],
            'T2.4-comptable' => [
                'decision' => 'Catégorie d\'un export à un particulier : Un export ou une livraison vers un DOM à un particulier se déclarera avec les ventes du jour en catégorie TNT1, au taux 0 %, pour le prix payé.',
                'regles' => ['caisse.fiche-de-la-cloture-et-apercu-de-l-e-reporting'],
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : envoi en TNT1 ; l\'aperçu de l\'étape 1 range déjà ainsi ces ventes, sans marque d\'attente.',
            ],
            'T2.5-comptable' => [
                'decision' => 'Catégorie des ventes en franchise aux particuliers : Les ventes aux particuliers d\'une société en franchise, comme toute vente en France à 0 %, se déclareront par nature, biens en TLB1 et services en TPS1, au taux 0.',
                'regles' => ['caisse.fiche-de-la-cloture-et-apercu-de-l-e-reporting'],
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : envoi en TLB1 et TPS1 ; l\'aperçu de l\'étape 1 range déjà ainsi ces ventes.',
            ],
            'T2.6-comptable' => [
                'decision' => 'Codes de TVA d\'une livraison intracommunautaire : Une livraison à un professionnel d\'un autre pays de l\'Union partira dans l\'e-reporting en catégorie K, taux 0, code VATEX-EU-IC, avec sa mention, les deux n° de TVA, la date et le pays de livraison.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : e-reporting international de la livraison intracommunautaire en catégorie K (VATEX-EU-IC).',
            ],
            'T2.7-comptable' => [
                'decision' => 'Catégorie E ou O d\'une prestation hors Union : Une prestation à un professionnel hors de l\'Union partira dans l\'e-reporting international en catégorie O, taux 0, code VATEX-EU-O, avec « TVA non applicable, art. 259-1° du CGI » et le n° de TVA de la société, que ce flux exige.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : e-reporting international de la prestation hors UE en catégorie O (VATEX-EU-O).',
            ],
            'T3.1-comptable' => [
                'decision' => 'Code d\'exigibilité des services vendus aux particuliers : Dans l\'e-reporting des particuliers, le code d\'exigibilité sera omis, sauf pour une société qui a opté pour les débits : 3 sur ses services, dont les encaissements ne se déclarent pas.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : code d\'exigibilité des lignes TPS1 ; l\'aperçu de l\'étape 1 ne compte déjà aucun encaissement de services d\'une société qui a opté pour les débits (règle pdp.e-reporting-et-encaissements-des-services).',
            ],
            'T4.5-comptable' => [
                'decision' => 'Achats à Monaco dans l\'e-reporting des achats : Un fournisseur de Monaco est traité comme un fournisseur français (TVA française déduite, sans autoliquidation), mais ses achats se déclareront dans l\'e-reporting des achats, sauf des biens déjà entreposés en France.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : e-reporting des achats auprès d\'un fournisseur de Monaco ; la règle est écrite dans CLAUDE.md (« Achats et stock »).',
            ],
            'T1.2-prestataire' => [
                'decision' => 'Paiements des particuliers pour des services dans l\'e-reporting : Les paiements de particuliers pour des services, sans option pour les débits, se déclareront par jour d\'encaissement, en TTC par taux, catégorie TPS1 ; l\'aperçu perdra sa marque d\'attente.',
                'regles' => ['pdp.e-reporting-et-encaissements-des-services'],
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : envoi des paiements en TPS1 par jour d\'encaissement ; l\'aperçu de l\'étape 1 les calcule déjà, sans marque d\'attente.',
            ],
            'T2.1-prestataire' => [
                'decision' => 'Catégorie G et code VATEX-EU-G pour l\'export : L\'aperçu perdra sa marque d\'attente ; à l\'étape 2, un export hors de l\'Union partira en catégorie G, taux 0, code VATEX-EU-G, avec la mention et le n° de TVA de la société.',
                'regles' => ['caisse.fiche-de-la-cloture-et-apercu-de-l-e-reporting'],
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : envoi en catégorie G, taux 0, code VATEX-EU-G, avec la mention et le n° de TVA de la société ; la marque d\'attente de l\'aperçu est déjà retirée.',
            ],
            'T2.2-prestataire' => [
                'decision' => 'Livraison vers un DOM en catégorie G : L\'aperçu perdra sa marque d\'attente ; à l\'étape 2, une livraison vers un DOM partira en catégorie G, taux 0. PILIQI refusera cette nature entre Guadeloupe et Martinique, où la vente reste à 8,5 %.',
                'regles' => ['hors.antilles-un-seul-territoire', 'caisse.fiche-de-la-cloture-et-apercu-de-l-e-reporting'],
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : envoi en catégorie G, taux 0 ; la marque d\'attente de l\'aperçu est déjà retirée, et cette nature déjà refusée entre la Guadeloupe et la Martinique.',
            ],
            'T2.4-prestataire' => [
                'decision' => 'Export ou envoi vers un DOM à un particulier : Un export ou une livraison vers un DOM à un particulier se déclare en TNT1, taux 0, base égale au prix payé, comme l\'aperçu le fait déjà ; la marque d\'attente disparaîtra.',
                'regles' => ['caisse.fiche-de-la-cloture-et-apercu-de-l-e-reporting'],
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : envoi en TNT1 ; l\'aperçu de l\'étape 1 range déjà ainsi ces ventes, sans marque d\'attente.',
            ],
            'T2.5-prestataire' => [
                'decision' => 'Ventes en franchise dans l\'e-reporting des particuliers : Une vente en franchise à un particulier se rangera en TLB1 (biens) ou TPS1 (services), taux 0, et le régime de TVA de la société sera déclaré chez SUPER PDP.',
                'regles' => ['caisse.fiche-de-la-cloture-et-apercu-de-l-e-reporting'],
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : envoi en TLB1 ou TPS1 et déclaration du régime de TVA de la société chez SUPER PDP ; l\'aperçu de l\'étape 1 range déjà ainsi ces ventes.',
            ],
            'T29.3' => [
                'decision' => 'Preuve de sortie jamais reçue : régularisation : Sans preuve 150 jours après la vente, l\'export passera dans « À faire », à régulariser par un avoir sans retour en stock et une facture à la TVA française, même prix TTC.',
                'regles' => ['hors-france.exoneration-non-prouvee'],
            ],
            'T4.1-prestataire' => [
                'decision' => 'Achat monégasque reçu par le réseau français : Tout achat de biens venus de Monaco ou de services d\'un prestataire monégasque se déclarera à l\'e-reporting des achats, même si la facture arrive par le réseau français ; un doublon est accepté.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : déclaration à l\'e-reporting des achats monégasques ; la règle est écrite dans CLAUDE.md (« Achats et stock »).',
            ],
            'T9.3' => [
                'decision' => 'TVA d\'un service payé en plusieurs fois : La TVA de chaque encaissement d\'un service se tirera de celle du document, au prorata de l\'encaissé cumulé, si bien que le dernier encaissement retombe juste ; même calcul pour l\'e-reporting des paiements.',
                'regles' => ['pdp.e-reporting-et-encaissements-des-services'],
                'a_venir' => 'Étape 2 (intégration SUPER PDP) pour l\'envoi des paiements, étape 5 (comptabilité) pour l\'état de TVA ; l\'aperçu de l\'étape 1 fait déjà ce calcul.',
            ],
            'T51.1' => [
                'decision' => 'Sous-traitance du bâtiment en autoliquidation : PILIQI ajoutera la nature « Travaux immobiliers en sous-traitance (autoliquidation) » : facture de services sans TVA, avec « Autoliquidation », à un client professionnel établi en France.',
                'a_venir' => 'Étape 1, lot BTP de la chaîne TVA, avant la campagne de tests 1 bis.',
            ],
            'T51.2' => [
                'decision' => 'Certification du client pour les travaux à taux réduit : Un service à taux réduit pourra être marqué « travaux dans un logement » : devis et facture demanderont l\'adresse et imprimeront la certification du client ; sans elle, PILIQI avertira sans refuser.',
                'a_venir' => 'Étape 1, lot BTP de la chaîne TVA, avant la campagne de tests 1 bis.',
            ],
            'T51.3' => [
                'decision' => 'Retenue de garantie sur les factures de travaux : Une facture de services pourra porter une retenue de garantie, 5 % au plus, due un an après la réception des travaux, hors retard et relances avant cette date.',
                'a_venir' => 'Étape 1, lot BTP de la chaîne TVA, avant la campagne de tests 1 bis.',
            ],
            'T51.7' => [
                'decision' => 'Facture des travaux chez un particulier : Une vente de services marquée « travaux immobiliers » à un particulier exigera une facture à son nom, avec l\'adresse et la date des travaux ; les fournitures posées pourront s\'imprimer à part.',
                'a_venir' => 'Étape 1, lot BTP de la chaîne TVA, avant la campagne de tests 1 bis.',
            ],
            'T60.1' => [
                'decision' => 'Mentions des ventes sous le régime de la marge : Une ligne sous la marge s\'imprimera sans taux ni TVA, avec la mention de son régime et « (art. 297 A du CGI) ». En facture électronique : code VATEX-EU-F, I ou J.',
                'a_venir' => 'Étape 1, lot de la marge de la chaîne TVA, avant l\'étape 2 ; registre des objets achetés à l\'étape 14.',
            ],
            'T60.2' => [
                'decision' => 'Marge négative sous le régime de la marge : Une ligne sous la marge dont la marge est négative ou nulle aura 0 € de TVA ; la perte ne se retranche d\'aucune autre ligne, clôture ni e-reporting.',
                'a_venir' => 'Étape 1, lot de la marge de la chaîne TVA, avant l\'étape 2 ; registre des objets achetés à l\'étape 14.',
            ],
            'T60.3' => [
                'decision' => 'Retour d\'un article vendu sous la marge : L\'avoir d\'une ligne sous la marge annulera seulement la TVA de sa marge, s\'imprimera sans TVA avec la mention du régime et remettra l\'objet en stock à son prix d\'achat d\'origine.',
                'a_venir' => 'Étape 1, lot de la marge de la chaîne TVA, avant l\'étape 2 ; registre des objets achetés à l\'étape 14.',
            ],
            'T60.4' => [
                'decision' => 'Déclaration des ventes sous la marge : Chaque clôture du jour gardera à part le total des ventes sous la marge (prix, marge hors taxe, TVA) ; l\'e-reporting et l\'état de TVA déclareront la marge, pas le prix.',
                'a_venir' => 'Étape 1, lot de la marge de la chaîne TVA, avant l\'étape 2 ; registre des objets achetés à l\'étape 14.',
            ],
            'T60.5' => [
                'decision' => 'Conditions de la case « marge » à l\'achat : La case « marge » sera refusée sur un achat avec TVA ; sans pièce qui prouve le prix d\'achat, la TVA portera sur tout le prix, sinon sur la marge de chaque objet.',
                'a_venir' => 'Étape 1, lot de la marge de la chaîne TVA, avant l\'étape 2 ; registre des objets achetés à l\'étape 14.',
            ],
            'T60.6' => [
                'decision' => 'Vente sous la marge à un professionnel : Un objet marqué « marge » se vendra toujours sous la marge, même à un professionnel : facture sans PU HT, taux ni TVA, avec la mention du régime.',
                'a_venir' => 'Étape 1, lot de la marge de la chaîne TVA, avant l\'étape 2 ; registre des objets achetés à l\'étape 14.',
            ],
            'T60.7' => [
                'decision' => 'Vente sous la marge hors de France : Un objet sous la marge vendu dans l\'Union reste taxé en France : PILIQI refusera « Livraison intracommunautaire » et « Livraison vers un DOM » ; l\'export hors de l\'Union restera exonéré.',
                'a_venir' => 'Étape 1, lot de la marge de la chaîne TVA, avant l\'étape 2 ; registre des objets achetés à l\'étape 14.',
            ],
            'T105' => [
                'decision' => 'Note de calcul sous les lignes des factures : La phrase « à moins de deux centimes près » ne s\'imprimera que si chaque ligne la vérifie ; sinon, une phrase dira qu\'un petit écart est possible, sans changer les montants.',
                'remplacee' => 'Remplacée le 14/11/2026 par la décision de l\'éditeur (DEMO-V-PU-HT-14-11) : le PU HT affiché est celui d\'un article, et la note de calcul de tout document qui le montre dit, en une seule phrase, que la quantité × ce prix peut différer de quelques centimes du total HT de la ligne (documents.note-de-calcul-du-pu-ht-d-un-article).',
            ],
            'T51.6' => [
                'decision' => 'Mentions du devis de dépannage à domicile : Un réglage facultatif du magasin, décoché par défaut, ajoutera aux devis à un particulier les mentions du dépannage à domicile : lieu d\'intervention, devis gratuit ou payant, frais de déplacement, pièces remplacées à garder.',
                'regles' => ['documents.devis-de-depannage-a-domicile'],
            ],
            'T13.1' => [
                'decision' => 'Escompte et TVA déductible d\'un achat : Un escompte se saisira selon trois cas ; seul l\'escompte conditionnel pris plus tard, sans mention « net de taxes », réduira la TVA déductible, le mois où il est obtenu.',
                'a_venir' => 'Étape 1, lot M5c de la chaîne TVA (escompte saisi selon son cas) ; réduction de la TVA déductible à l\'étape 5.',
            ],
            'T13.2' => [
                'decision' => 'Escompte déduit ou conditionnel sur un achat : La personne choisira le cas de l\'escompte ; un escompte conditionnel pris plus tard réduira la TVA déduite, en ligne 15 de la déclaration du mois où il est obtenu.',
                'a_venir' => 'Étape 1, lot M5c de la chaîne TVA (escompte saisi selon son cas) ; réduction de la TVA déductible à l\'étape 5.',
            ],
            'T14' => [
                'decision' => 'Coefficient de déduction des sociétés en partie exonérées : Une société qui a aussi des opérations exonérées saisira dans ses réglages fiscaux son coefficient de déduction, provisoire puis définitif avant le 25 avril ; l\'état de TVA l\'appliquera aux seules dépenses mixtes.',
                'a_venir' => 'Étape 1, lot CH2 de la chaîne TVA (coefficient de déduction) ; état de TVA à l\'étape 5.',
            ],
            'T15' => [
                'decision' => 'Coût du stock d\'une société en franchise : Une société en franchise aura son stock au coût TVA comprise, et ses marges calculées sur ce coût ; le stock restant sera revalorisé quand elle entre dans la franchise ou en sort.',
                'a_venir' => 'Étape 1, lot M7 de la chaîne TVA, puis étape 5 : aujourd\'hui le stock d\'une société en franchise est au coût hors taxe, ce que ce lot corrige.',
            ],
            'T20.1' => [
                'decision' => 'TVA des péages et parkings d\'une voiture de tourisme : La TVA des péages et parkings d\'une voiture de tourisme ne sera jamais déduite ; celle d\'un utilitaire, ou d\'un parking loué pour les clients ou l\'équipe, le sera avec le reçu complété.',
                'a_venir' => 'Étape 1, lots M5c et CH2 de la chaîne TVA (charges et TVA déductible).',
            ],
            'T20.2' => [
                'decision' => 'TVA des repas au restaurant : Un repas d\'affaires sera déductible à 100 % sur facture au nom de la société, ou note de 150 € HT au plus complétée ; repas privé ou fête d\'équipe : 0 %.',
                'a_venir' => 'Étape 1, lots M5c et CH2 de la chaîne TVA (charges et TVA déductible).',
            ],
            'T20.3' => [
                'decision' => 'TVA d\'une prime d\'assurance : La catégorie « Assurances » mettra 0 % de TVA déductible, avertira si une TVA apparaît et conseillera de ranger ailleurs un service vendu à part, comme la télésurveillance.',
                'a_venir' => 'Étape 1, lots M5c et CH2 de la chaîne TVA (charges et TVA déductible).',
            ],
            'T20.4' => [
                'decision' => 'Seuil de 73 € TTC des cadeaux : La TVA d\'un cadeau se déduira seulement si le total de l\'année au même bénéficiaire reste sous 73 € TTC ; au-delà, 0 %, et PILIQI rappellera de reverser la TVA déjà déduite.',
                'a_venir' => 'Étape 1, lots M5c et CH2 de la chaîne TVA (charges et TVA déductible).',
            ],
            'T20.5' => [
                'decision' => 'Électricité et GNV d\'une voiture de tourisme : L\'électricité d\'une voiture 100 % électrique, le GNV et le GPL seront déductibles à 100 % ; pour une hybride rechargeable, électricité à 0 % et carburant à 80 %.',
                'a_venir' => 'Étape 1, lots M5c et CH2 de la chaîne TVA (charges et TVA déductible).',
            ],
            'T20.6' => [
                'decision' => 'Déduction de la TVA de l\'électricité du magasin : La TVA de l\'électricité, du gaz ou de l\'eau se déduira à 100 %, le mois où la facture est reçue ; avec un échéancier qui montre la TVA, à chaque échéance payée.',
                'a_venir' => 'Étape 1, lots M5c et CH2 de la chaîne TVA (charges et TVA déductible), puis état de TVA à l\'étape 5.',
            ],
            'T20.7' => [
                'decision' => 'TVA du GPL carburant : La TVA du GPL d\'une voiture de tourisme se déduira à 100 %, comme l\'électricité et le GNV, et non à 80 % comme le gazole ; usage privé : 0 %.',
                'a_venir' => 'Étape 1, lots M5c et CH2 de la chaîne TVA (charges et TVA déductible).',
            ],
            'T20.8' => [
                'decision' => 'TVA d\'une charge justifiée par un simple ticket : Un ticket ordinaire donnera 0 % de TVA déductible ; reçu de péage, ticket d\'automate de parking et note de restaurant de 150 € HT au plus comptent comme facture une fois complétés.',
                'a_venir' => 'Étape 1, lots M5c et CH2 de la chaîne TVA (charges et TVA déductible).',
            ],
            'T20.9' => [
                'decision' => 'Logement et transport du personnel déductibles par exception : La TVA du logement gratuit du personnel et du transport de personnes ne se déduira pas, sauf gardien logé sur place, logement loué avec TVA et transport du personnel sous contrat ou en car.',
                'a_venir' => 'Étape 1, lots M5c et CH2 de la chaîne TVA (charges et TVA déductible).',
            ],
            'T21.1' => [
                'decision' => 'Frais de transport d\'un achat à plusieurs taux : Les frais de transport d\'un fournisseur établi en France garderont le taux et la TVA de sa facture ; s\'ils sont taxés à un seul taux pour des articles à plusieurs taux, PILIQI avertira.',
                'a_venir' => 'Étape 1, lots M5c et M7 de la chaîne TVA (frais de transport d\'un achat).',
            ],
            'T21.2' => [
                'decision' => 'Frais de transport en autoliquidation à plusieurs taux : En autoliquidation, PILIQI répartira les frais facturés avec les marchandises entre leurs taux, selon leur montant hors taxe, et laissera corriger ; un transport facturé à part par un transporteur restera au taux normal.',
                'a_venir' => 'Étape 1, lots M5c et M7 de la chaîne TVA (frais de transport d\'un achat).',
            ],
            'T23.1' => [
                'decision' => 'Taux de change d\'une facture d\'achat en devise : Le taux de change se saisira sur la facture avec sa source, que PILIQI proposera selon l\'achat (Banque centrale européenne ou douane) ; le même taux servira au coût du stock.',
                'a_venir' => 'Étape 1, lot M5e de la chaîne TVA (achats en devise et importations).',
            ],
            'T23.2' => [
                'decision' => 'Taux de change d\'une importation : Pour une importation, le taux de change et la base de la TVA seront ceux de la déclaration en douane, comme vous l\'avez décidé, et le même taux servira au coût du stock.',
                'a_venir' => 'Étape 1, lot M5e de la chaîne TVA (achats en devise et importations).',
            ],
            'T59.1' => [
                'decision' => 'Charge commune à des magasins de territoires différents : Une charge commune ne se répartira qu\'entre magasins d\'un même territoire de TVA ; si vous levez cette limite, chaque part identifiée suivra le taux de son territoire, 20 % ou 8,5 %.',
                'a_venir' => 'Étape 1, lot CH5 de la chaîne TVA (charges communes à plusieurs magasins).',
            ],
            'T49' => [
                'decision' => 'Date de livraison ou de prestation sur la facture : La facture portera une date de livraison ou de fin de prestation, ou une période, imprimée quand elle diffère de la date d\'émission ; une facture qui remplace un ticket prendra sa date.',
                'regles' => ['documents.date-de-l-operation'],
                'a_venir' => 'Étape 1, lot C-b de la chaîne TVA : une facture qui remplace un ticket prendra la date du ticket (« Transformer en facture » d\'un ticket n\'existe pas encore) ; étape 2 : la date se transmettra dans la facture électronique.',
            ],
            'T86' => [
                'decision' => 'Valeur de l\'acceptation d\'un devis en ligne : L\'acceptation en ligne (nom tapé et « Bon pour accord ») reste une signature simple, pour tout montant, sans code par SMS ; un particulier recevra l\'information sur ses 14 jours de rétractation, avec le formulaire.',
                'regles' => ['documents.reponse-du-client-au-devis', 'documents.retractation-d-un-particulier'],
            ],
            'T40.1' => [
                'decision' => 'Articles du nouveau code (CIBS) dans les mentions : Les mentions garderont les articles du CGI pour les documents émis jusqu\'au 31/12/2027, puis citeront ceux du nouveau code (CIBS), relus un à un sur Légifrance, pour les documents émis dès le 01/01/2028.',
                'a_venir' => 'Table datée des mentions de la chaîne TVA, livrée avant le 01/01/2028 par un lot de décembre 2027 (« Outillage »).',
            ],
            'T40.2' => [
                'decision' => 'Date limite des articles du CGI sur les factures : Les articles du CGI restent admis jusqu\'au 30/06/2028 selon la date d\'émission ; PILIQI passera au nouveau code (CIBS) dès le 01/01/2028, six mois avant, sans jamais changer un document déjà émis.',
                'a_venir' => 'Table datée des mentions de la chaîne TVA, livrée avant le 01/01/2028 par un lot de décembre 2027 (« Outillage »).',
            ],
            'T27.2' => [
                'decision' => 'Facture rectificative après correction du SIREN : La facture rectificative, faite sous le SIREN corrigé sans mouvement de stock, imprimera aussi la date de l\'opération d\'origine ; en facture électronique, elle partira comme facture ordinaire citant l\'originale.',
                'regles' => ['societe.regularisation-apres-correction-du-siren'],
                'a_venir' => 'Étape 2 : la rectificative partira en facture électronique comme facture ordinaire citant l\'originale.',
            ],
            'T58.1' => [
                'decision' => 'Stock quand un ticket payé devient facture : « Transformer en facture » un ticket payé fera, d\'un clic, l\'avoir d\'annulation et la facture soldée par cet avoir, sans aucun mouvement de stock : la marchandise reste sortie au jour du ticket.',
                'a_venir' => 'Étape 1, lot C-b de la chaîne TVA : « Transformer en facture » d\'un ticket payé n\'existe pas encore.',
            ],
            'T58.2' => [
                'decision' => 'Paiement d\'un ticket transformé en facture : Quand un ticket payé devient une facture, la compensation par l\'avoir ne sera jamais comptée comme un encaissement ni transmise comme « Encaissée » : l\'argent compte une seule fois, au jour du ticket.',
                'a_venir' => 'Étape 1, lot C-b de la chaîne TVA : « Transformer en facture » d\'un ticket payé n\'existe pas encore.',
            ],
            'T58.3' => [
                'decision' => 'Journée de caisse d\'un ticket transformé : L\'avoir d\'annulation et la facture compteront chacun à part dans la journée de la transformation ; le ticket reste dans la clôture de son jour, et la facture imprimera la date du ticket.',
                'a_venir' => 'Étape 1, lot C-b de la chaîne TVA : « Transformer en facture » d\'un ticket payé n\'existe pas encore.',
            ],
            'T58.4' => [
                'decision' => 'Refus de transformer un ticket déjà repris : PILIQI refusera de transformer en facture un ticket déjà transformé, déjà repris par un avoir ou pas entièrement payé, avec un message qui dit pourquoi et propose un duplicata du ticket.',
                'a_venir' => 'Étape 1, lot C-b de la chaîne TVA : « Transformer en facture » d\'un ticket payé n\'existe pas encore.',
            ],
            'T68.1' => [
                'decision' => 'Ordre de l\'avoir de régularisation et de la rectificative : La facture rectificative ne s\'émettra qu\'après l\'avoir de régularisation, dont le crédit la règle aussitôt : son PDF montrera la part imputée et le vrai reste dû.',
                'regles' => ['societe.regularisation-apres-correction-du-siren'],
            ],
            'T68.3' => [
                'decision' => 'Contre-passation d\'un paiement d\'une facture régularisée : Si un paiement d\'une facture régularisée est contre-passé, le crédit de l\'avoir quittera la rectificative pour garder cette facture soldée ; la rectificative portera le dû et sera relancée.',
                'regles' => ['societe.regularisation-apres-correction-du-siren'],
            ],
            'T28.1' => [
                'decision' => 'Validation de la durée d\'un exercice modifié : Pour un changement de fin d\'exercice, la procédure de l\'éditeur enregistrera qui a décidé, la date de la décision et sa pièce ; le nom d\'un expert-comptable deviendra facultatif.',
                'regles' => ['caisse.exercice-de-la-societe'],
                'a_venir' => 'Étape 13 (administration de l\'éditeur) : écran de la procédure, repris de la commande de l\'éditeur qui l\'applique déjà.',
            ],
            'T28.2' => [
                'decision' => 'Durée d\'un exercice de transition : PILIQI garde votre limite : la procédure n\'accepte qu\'un exercice raccourci, fini le dernier jour d\'un mois, et refuse un exercice prolongé ; ses refus diront cette limite en clair.',
                'regles' => ['caisse.exercice-de-la-societe'],
                'a_venir' => 'Étape 13 (administration de l\'éditeur) : écran de la procédure, repris de la commande de l\'éditeur qui l\'applique déjà.',
            ],
            'T38.1' => [
                'decision' => 'Revue fiscale indépendante avant la mise en production : Une seule revue indépendante, en quatre blocs, se fera avant la mise en production, sans rien bloquer : ses réponses seront appliquées ensuite.',
                'hors_logiciel' => 'Revue fiscale indépendante, une seule fois avant la mise en production, sans rien bloquer ; son dossier se prépare à l\'étape 15, et ses réponses s\'appliquent ensuite (D76).',
            ],
            'P3.1' => [
                'decision' => 'Sociétés membres d\'un groupe TVA : Une case des réglages fiscaux déclarera la société membre d\'un groupe TVA : PILIQI refusera alors toute opération commerciale réelle, avec un message, et la page d\'inscription dira que ce cas n\'est pas géré.',
                'regles' => ['societe.membre-d-un-assujetti-unique'],
            ],
            'P3.2' => [
                'decision' => 'Factures d\'une société membre d\'un groupe TVA : PILIQI ne laissera pas facturer une société membre d\'un groupe TVA, faute de savoir imprimer l\'identité du groupe et « Membre d\'un assujetti unique ».',
                'regles' => ['societe.membre-d-un-assujetti-unique'],
            ],
            'P3.3' => [
                'decision' => 'Déclarations de TVA d\'un membre de groupe TVA : Une société membre d\'un groupe TVA ne vendra pas dans PILIQI : rien ne sera déclaré ni transmis en son nom, la déclaration revenant au groupe.',
                'regles' => ['societe.membre-d-un-assujetti-unique'],
            ],
            'T99' => [
                'decision' => 'Champs du registre national lus pour l\'identité : PILIQI lit déjà l\'identité aux bons endroits du registre national ; l\'immatriculation, par exemple « RCS Lyon », se lira dans deux champs du registre, sinon le propriétaire la complète.',
                'regles' => ['societe.immatriculation-lue-au-registre-national'],
            ],
            'T36.4' => [
                'decision' => 'Refus des mots de passe courants : PILIQI refusera les mots de passe courants, d\'après une liste locale d\'au moins 10 000, sans service extérieur ; un compte qui en a un devra le changer à sa connexion.',
                'a_venir' => 'Étape 1, lot des mots de passe (T36.1 à T36.4), après le lot MAT-PRO : aujourd\'hui aucun mot de passe courant n\'est refusé.',
            ],
            'T29.1' => [
                'decision' => 'Rappel d\'une preuve de sortie manquante à l\'export : Un export hors de l\'Union sans preuve de sortie sera rappelé dans « À faire », en orange, puis en rouge dès le 31e jour après la facture, sans rien bloquer.',
                'regles' => ['hors-france.preuves-d-export'],
            ],
            'T29.2' => [
                'decision' => 'Délai légal pour la preuve de sortie : Aucun délai légal : la preuve de sortie doit seulement pouvoir être montrée lors d\'un contrôle ; PILIQI présente ses 30 jours comme un simple rappel interne et garde la preuve avec la facture, 10 ans.',
                'regles' => ['hors-france.preuves-d-export'],
            ],
            'T29.4' => [
                'decision' => 'Preuve notée après fermeture ou cession du magasin : Une preuve d\'export ou de livraison, ou un n° de bordereau, reçus après la fermeture, la cession ou la suspension du magasin pourront encore se noter, sans rouvrir les ventes.',
                'regles' => ['hors-france.preuves-d-export'],
            ],
            'T29.5' => [
                'decision' => 'Effet d\'une preuve reçue après la fermeture : Une preuve notée après la fermeture du magasin garde la vente exonérée si elle prouve la sortie : la vente passera de « preuve manquante » à « justifiée »',
                'regles' => ['hors-france.preuves-d-export'],
            ],
            'T1.2-comptable' => [
                'decision' => 'Montant TTC par taux des paiements de services : Les paiements de particuliers pour des services se déclareront pour le montant encaissé TTC, réparti par taux et additionné par jour, jamais en hors taxe.',
                'regles' => ['pdp.e-reporting-et-encaissements-des-services'],
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : envoi ; l\'aperçu de l\'étape 1 les calcule déjà ainsi.',
            ],
            'T1.7' => [
                'decision' => 'Avoirs dans l\'e-reporting journalier des ventes aux particuliers : Chaque journée déclarera ses ventes aux particuliers moins ses avoirs du jour, par catégorie et par taux ; un avoir compte le jour de son émission, même si la journée devient négative.',
                'regles' => ['caisse.fiche-de-la-cloture-et-apercu-de-l-e-reporting'],
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : envoi ; chaque clôture garde déjà ce net.',
            ],
            'T2.8-comptable' => [
                'decision' => 'Identifiants du vendeur dans la facture électronique : Chaque facture électronique et chaque déclaration portera le SIRET, le SIREN et le n° de TVA de la société, sans l\'identifiant BT-32, même en catégorie O dans l\'e-reporting international (règle G2.33) ; une société en franchise sans n° de TVA suit T2.10.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : règle corrigée le 13/11 avec T2.7 ; avec SUPER PDP.',
            ],
            'T3.2-comptable' => [
                'decision' => 'Code d\'exigibilité sous option pour les débits : Pour une société qui a opté pour les débits, chaque facture électronique avec au moins un service portera le code 3, sans note en plus ; une facture de biens seuls n\'en aura pas.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : avec SUPER PDP.',
            ],
            'T3.3-comptable' => [
                'decision' => 'Code d\'exigibilité des biens vendus aux particuliers : Pour les ventes de biens aux particuliers, le code d\'exigibilité ne sera jamais envoyé, même sous option pour les débits : le champ est omis, jamais laissé vide.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : avec SUPER PDP.',
            ],
            'T3.4-comptable' => [
                'decision' => 'Envoi ou omission des codes d\'exigibilité : Le code d\'exigibilité sera omis, sauf pour les services d\'une société qui a opté pour les débits (code 3) et dans l\'e-reporting international, toujours envoyé : 35 pour des biens, 432 pour des services sans option.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : avec SUPER PDP.',
            ],
            'P37.1' => [
                'decision' => 'Catégorie d\'un achat de marchandises dans l\'Union : Un achat de marchandises dans l\'Union se déclarera dans l\'e-reporting des achats en catégorie K, taux 0, TVA 0 ; la TVA française due ira sur la déclaration de TVA.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : avec SUPER PDP ; TVA due à l\'étape 5.',
            ],
            'P37.2' => [
                'decision' => 'TVA déclarée pour un achat dans l\'Union : L\'e-reporting d\'un achat dans l\'Union reprendra le taux 0 et la TVA 0 de la facture du fournisseur, jamais la TVA française autoliquidée, qui ira seulement sur la déclaration de TVA.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : avec SUPER PDP ; TVA due à l\'étape 5.',
            ],
            'P37.3' => [
                'decision' => 'Catégorie d\'un service acheté à l\'étranger : Un service acheté à un prestataire établi hors de France se déclarera dans l\'e-reporting des achats en catégorie AE (autoliquidation), taux 0, code VATEX-EU-AE, que PILIQI pose si la facture ne les porte pas.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : avec SUPER PDP.',
            ],
            'P37.4' => [
                'decision' => 'TVA déclarée pour un service acheté à l\'étranger : L\'e-reporting d\'un service acheté à l\'étranger reprendra le taux 0 et la TVA 0 de la facture ; la TVA française ira sur la déclaration de TVA, déduite si la société en a le droit.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : avec SUPER PDP ; TVA due à l\'étape 5.',
            ],
            'P37.5' => [
                'decision' => 'Achat en opération triangulaire dans l\'e-reporting : Dans une opération triangulaire, le magasin destinataire fera une seule transmission à l\'e-reporting : l\'intermédiaire avec son n° de TVA, catégorie AE, taux 0 ; il déclarera la TVA comme un achat dans l\'Union.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : avec SUPER PDP ; TVA due à l\'étape 5.',
            ],
            'P71.3' => [
                'decision' => 'Amende pour une transmission d\'e-reporting manquée : PILIQI ne calcule aucune amende (500 € par envoi manqué, 15 000 € par an au plus) ; il enverra chaque clôture une fois à SUPER PDP et suivra l\'envoi jusqu\'à l\'accusé de réception.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP).',
            ],
            'P71.4' => [
                'decision' => 'Amende pour un e-reporting erroné : Un envoi faux peut coûter 500 €. À l\'étape 2, PILIQI contrôlera l\'aperçu avant chaque envoi et aura une procédure de correction, à définir avec SUPER PDP.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : procédure de correction à définir avec SUPER PDP.',
            ],
            'P71.5' => [
                'decision' => 'Première infraction à l\'e-reporting réparée sans amende : Une première infraction réparée à temps échappe à l\'amende ; à l\'étape 2, PILIQI suivra chaque envoi jusqu\'à son accusé de réception, préviendra le propriétaire de tout échec et rattrapera les journées manquées.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP).',
            ],
            'T2.3-prestataire' => [
                'decision' => 'Catégorie E pour une facture en franchise en base : La facture d\'une société en franchise qui a un n° de TVA partira en catégorie E, taux 0, code VATEX-FR-FRANCHISE, avec ce numéro et « TVA non applicable, art. 293 B du CGI ».',
                'a_venir' => 'Étape 2 (intégration SUPER PDP).',
            ],
            'T2.6-prestataire' => [
                'decision' => 'Livraison intracommunautaire en catégorie K : Une livraison intracommunautaire partira dans l\'e-reporting international en catégorie K, taux 0, code VATEX-EU-IC, avec la mention, les deux n° de TVA, la date et le pays de livraison, déjà exigés.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP).',
            ],
            'T2.7-prestataire' => [
                'decision' => 'Prestation à un professionnel hors de l\'Union : Une prestation à un professionnel hors de l\'Union ira dans l\'e-reporting international en catégorie O, code VATEX-EU-O, avec la mention et le n° de TVA de la société (aujourd\'hui prévu : E sans code, que la DGFiP refuse).',
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : règle corrigée avant l\'étape 2.',
            ],
            'T2.8-prestataire' => [
                'decision' => 'Identifiant fiscal du vendeur en catégorie O : À l\'étape 2, PILIQI enverra toujours le SIRET, le SIREN et le n° de TVA de la société, même en catégorie O, et laissera vide l\'identifiant fiscal local.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP).',
            ],
            'T2.10' => [
                'decision' => 'Franchisé sans n° de TVA dans la facture électronique : La facture électronique d\'un franchisé partira en catégorie E s\'il a un n° de TVA, sinon en catégorie Z, avec son SIREN pour identifiant fiscal et la mention de l\'art. 293 B en note.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP).',
            ],
            'T3.1-prestataire' => [
                'decision' => 'Code d\'exigibilité des services aux particuliers : À l\'étape 2, l\'e-reporting des services aux particuliers n\'enverra pas de code de date d\'exigibilité, sauf pour une société qui a opté pour les débits : code 3 (date de facture).',
                'a_venir' => 'Étape 2 (intégration SUPER PDP).',
            ],
            'T3.2-prestataire' => [
                'decision' => 'Code d\'option pour les débits sur les factures : À l\'étape 2, les factures électroniques d\'une société qui a opté pour les débits porteront le code 3 (date de la facture), et l\'option sera aussi déclarée chez SUPER PDP.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP).',
            ],
            'T3.3-prestataire' => [
                'decision' => 'Code d\'exigibilité des ventes de biens aux particuliers : À l\'étape 2, l\'e-reporting des ventes de biens aux particuliers n\'enverra jamais de code de date d\'exigibilité, même pour une société qui a opté pour les débits.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP).',
            ],
            'T3.4-prestataire' => [
                'decision' => 'Codes d\'exigibilité facultatifs ou exigés par SUPER PDP : Le code d\'exigibilité sera omis, sauf option pour les débits. Dans l\'e-reporting international, où SUPER PDP l\'exige : 3 (service avec option), 35 (biens) ou 432 (service sans option), prestation hors de France comprise.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP).',
            ],
            'T4.5-prestataire' => [
                'decision' => 'Achat auprès de Monaco dans l\'e-reporting des achats : Un achat à un fournisseur monégasque garde déjà la TVA française de sa facture ; à l\'étape 2, il se déclarera à l\'e-reporting international des achats, sauf pour des biens déjà en France.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP).',
            ],
            'T30.1' => [
                'decision' => 'Prix unitaire HT à six décimales : À l\'étape 2, le prix unitaire HT partira dans la facture électronique tel qu\'enregistré, jusqu\'à six décimales ; un écart constaté au bac à sable vous serait signalé avant tout choix.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP).',
            ],
            'T30.2' => [
                'decision' => 'Règle européenne BR-CO-17 et contrôle d\'un centime : Avant chaque envoi, PILIQI contrôlera la facture selon les règles officielles, dont un écart de TVA d\'un centime au plus par taux ; une facture en échec ne partira pas et l\'écart s\'affichera.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP).',
            ],
            'T65.1' => [
                'decision' => 'Facture reçue par un magasin suspendu : Une facture reçue par un magasin suspendu sera importée chez lui, en lecture seule ; le propriétaire et les administrateurs autorisés pourront la refuser ou la contester. L\'adresse de réception restera jusqu\'à la fermeture définitive.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP).',
            ],
            'T65.2' => [
                'decision' => 'Encaissement déclaré puis contre-passé : La contre-passation d\'un paiement de service déjà déclaré enverra un statut d\'encaissement négatif, par taux, puis le bon paiement un nouveau statut positif ; pour un ticket, elle se déduit de sa journée.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP).',
            ],
            'T65.3' => [
                'decision' => 'Journée déjà transmise puis corrigée : Une journée envoyée n\'est jamais renvoyée ni retouchée, toute correction comptant à son propre jour ; après un envoi faux, PILIQI arrêtera les envois, comparera avec SUPER PDP et enverra une correction tracée.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP).',
            ],
            'T65.4' => [
                'decision' => 'Facture mêlant biens et services : Chaque ligne suit sa nature, produit ou service : une facture mixte à un professionnel partira en cadre M1, M2 ou M4, son encaissement ne déclarant que les services.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP).',
            ],
            'T65.5' => [
                'decision' => 'Calendrier de l\'e-reporting d\'une société en franchise : La franchise sera déclarée pour toute la société chez SUPER PDP, qui regroupera et transmettra par bimestre ; PILIQI enverra chaque clôture dès qu\'elle est faite, ventes et paiements de services au taux 0.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP).',
            ],
            'T65.6' => [
                'decision' => 'Périmètre de l\'e-reporting international : PILIQI déclarera par SUPER PDP les ventes à des professionnels étrangers, les achats à des fournisseurs étrangers et les paiements des prestations ; les importations n\'y entrent pas.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : phase 9, avant la mise en production.',
            ],
            'T76.3' => [
                'decision' => 'Documents déjà transmis après restauration d\'une sauvegarde : Chaque document recevra un identifiant tiré au hasard. Après une restauration, PILIQI relira SUPER PDP avant toute vente ou tout envoi, réintégrera ce qui manque et n\'enverra jamais rien deux fois.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : reprise après restauration à l\'étape 15.',
            ],
            'T87.1-prestataire-1' => [
                'decision' => 'Paramètre d\'adresse de réception à la connexion SUPER PDP : Ce paramètre, qui fixe d\'avance l\'adresse de réception ouverte à l\'inscription, est désormais documenté par SUPER PDP ; PILIQI ne l\'envoie pas, car il n\'est pas indispensable.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : CLAUDE.md et la fiche à mettre à jour.',
            ],
            'T87.1-prestataire-2' => [
                'decision' => 'Format du paramètre d\'adresse de réception : PILIQI n\'enverra jamais ce paramètre, dont le format n\'est pas documenté : après la connexion, il créera l\'adresse de réception SIREN_SIRET de chaque magasin par l\'annuaire de SUPER PDP.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP).',
            ],
            'T87.2-prestataire-1' => [
                'decision' => 'Paramètre d\'envoi et de réception à la connexion : CLAUDE.md sera corrigé et la connexion imposera la réception par SUPER PDP, si chaque société doit y recevoir ses factures ; l\'écran préviendra qu\'une réception ouverte ailleurs y sera transférée.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : le lot de cette étape réécrit la phrase de CLAUDE.md sur superpdp_send_and_receive et impose la réception par SUPER PDP à la connexion, sauf si l\'éditeur choisit de laisser la réception à une autre plateforme.',
            ],
            'T87.2-prestataire-2' => [
                'decision' => 'Adresse de réception du deuxième magasin d\'une société : Une seule connexion SUPER PDP par société : l\'adresse de réception de chaque nouveau magasin se créera par l\'annuaire, sans nouvelle autorisation.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP).',
            ],
            'T87.3' => [
                'decision' => 'Une seule connexion SUPER PDP par société : Une seule connexion à SUPER PDP par société, faite par son propriétaire, jamais une seconde ; l\'écran préviendra de la vérification de SUPER PDP, puis affichera « en vérification » ou « refusé ».',
                'a_venir' => 'Étape 2 (intégration SUPER PDP).',
            ],
            'T87.4' => [
                'decision' => 'Adresse de réception SIREN_SIRET de chaque magasin : À l\'ouverture d\'un magasin, PILIQI créera son adresse de réception SIREN_SIRET dans l\'annuaire de SUPER PDP ; un déménagement ouvrira une adresse pour le nouveau SIRET et fermera l\'ancienne.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP).',
            ],
            'T87.5' => [
                'decision' => 'Protection PKCE de la connexion à SUPER PDP : À la connexion à SUPER PDP, PILIQI ajoutera la protection PKCE contre le vol du code d\'autorisation, en plus du secret de l\'application, même si SUPER PDP ne l\'exige pas.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP).',
            ],
            'T88.1' => [
                'decision' => 'Motifs de refus et de contestation d\'une facture reçue : Pour refuser ou contester une facture reçue, PILIQI proposera les codes motifs de la DGFiP, séparés entre refus (non conforme, mal adressée) et litige (prix, quantité, qualité), avec un commentaire obligatoire pour un refus.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP).',
            ],
            'T88.2' => [
                'decision' => 'Statuts de refus, de contestation et d\'approbation : Sur une facture reçue, le propriétaire et les administrateurs autorisés pourront « Refuser » (210, motif et commentaire obligatoires), « Contester » (207) ou « Approuver » (205), chaque geste inscrit au journal d\'audit.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP).',
            ],
            'T88.3' => [
                'decision' => 'Statut de prise en charge d\'une facture reçue : PILIQI n\'enverra jamais le statut 204 (prise en charge) pour une facture reçue, ni d\'office ni par un bouton ; seuls « Refuser », « Contester » et « Approuver » existeront.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP).',
            ],
            'T88.4' => [
                'decision' => 'Facture refusée déjà importée en achat : Pas de statut à part : un brouillon d\'achat refusé sera verrouillé, puis rétablissable ; un achat validé sera marqué « facture refusée », sans TVA déduite jusqu\'à la facture de remplacement.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : TVA déductible à l\'étape 5.',
            ],
            'T89.1' => [
                'decision' => 'Facture d\'un fournisseur étranger reçue par Peppol : Une facture d\'un fournisseur étranger reçue par Peppol s\'importera comme les autres ; si un achat du magasin porte déjà ce fournisseur et ce numéro, elle en deviendra la pièce, sans second achat.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP).',
            ],
            'T89.2' => [
                'decision' => 'Magasin destinataire d\'une facture étrangère reçue : Une facture étrangère reçue suivra la même attribution : au magasin désigné avec certitude, sinon dans « À attribuer » ; chaque fiche de magasin montrera son adresse SIREN_SIRET, à donner aux fournisseurs.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP).',
            ],
            'T89.3' => [
                'decision' => 'Déclaration des achats à des fournisseurs étrangers : PILIQI déclarera lui-même les achats étrangers à déclarer (acquisitions dans l\'Union, services situés en France…), jamais les importations ; la saisie portera leur nature, et il vérifiera avant chaque envoi qu\'aucune déclaration n\'existe déjà.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : phase 9.',
            ],
            'T89.4' => [
                'decision' => 'Voie de déclaration d\'un achat étranger : Chaque achat étranger à déclarer partira en déclaration de données, aux montants de la facture, sans détail des lignes, au taux français avec la TVA autoliquidée ; jamais par envoi de la facture.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : phase 9.',
            ],
            'T90.1-prestataire-1' => [
                'decision' => 'Tolérance du contrôle de la TVA par taux : Avant chaque envoi, PILIQI bloquera toute facture dont la TVA d\'un taux s\'écarte de plus de 0,01 € de la base × le taux, au lieu de 1 €, et affichera l\'écart.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP).',
            ],
            'T90.1-prestataire-2' => [
                'decision' => 'Règles françaises plus strictes que la norme européenne : PILIQI appliquera avant l\'envoi les règles françaises, plus strictes : 0,01 € au plus entre la TVA d\'un taux et la base × le taux, et 0,01 € par ligne entre la base et ses lignes.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP).',
            ],
            'T90.1-prestataire-3' => [
                'decision' => 'Total de TVA égal à la somme des taux : Avant chaque envoi, PILIQI contrôlera sans tolérance que le total de TVA, la somme des lignes et le total TTC tombent juste ; ses totaux additionnent déjà exactement les montants enregistrés.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP).',
            ],
            'T90.1-prestataire-4' => [
                'decision' => 'Facture à un centime d\'écart de TVA : Pour toute vente de PILIQI, la TVA de chaque taux reste à 0,6 centime au plus de la base × le taux, sous le seuil français de 0,01 €, que PILIQI contrôlera aussi avant chaque envoi.',
                'regles' => ['prix.calcul-depuis-le-ttc'],
                'a_venir' => 'Étape 2 (intégration SUPER PDP), avant tout envoi : contrôle de la TVA de chaque taux et facture d\'essai déposée par l\'éditeur au bac à sable. La facture rectificative d\'une régularisation de SIREN, qui reprend sans recalcul le reste de chaque ligne (T27.6), s\'en écarte déjà de plus de 0,6 centime, et même de 0,01 € (1,4 centime : RegularisationDUneFactureTest::test_la_rectificative_reprend_sans_recalcul_le_reste_des_lignes_rendues_par_plusieurs_avoirs) ; ce lot tranche, avant son premier envoi, entre un recalcul de la rectificative par taux depuis ses TTC restants, comme une vente (HT arrondi une fois, TVA = TTC − HT), et l\'alerte prévue pour les avoirs (T90.1-prestataire-5).',
            ],
            'T90.1-prestataire-5' => [
                'decision' => 'Avoir dont la TVA dépasse un centime d\'écart : Le calcul des avoirs ne change pas : un avoir qui dépasse 0,01 € d\'écart sur un taux partira tel qu\'émis, avec une alerte au propriétaire et à l\'éditeur ; un rejet s\'affichera.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : autre calcul seulement sur votre accord.',
            ],
            'T90.1-prestataire-6' => [
                'decision' => 'Règles appliquées avant l\'envoi des factures électroniques : Avant chaque envoi, PILIQI appliquera lui-même les règles officielles européennes et françaises, mises à jour à chaque nouvelle version ; les contrôles de SUPER PDP seront relevés à la recette au bac à sable.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP).',
            ],
            'T90.2-prestataire-1' => [
                'decision' => 'Prix unitaire HT à six décimales chez SUPER PDP : PILIQI enregistre déjà le prix unitaire HT avec au plus six décimales ; à l\'étape 2, il l\'enverra tel quel dans la facture électronique, et le bac à sable vérifiera qu\'il est accepté.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP).',
            ],
            'T90.2-prestataire-2' => [
                'decision' => 'Contrôle quantité × prix de chaque ligne : Le prix unitaire HT partira tel qu\'enregistré ; avant l\'envoi, PILIQI vérifiera que quantité × prix retombe sur la ligne à 0,02 € près, sinon l\'émission conseillera de couper la ligne.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP).',
            ],
            'T90.3-prestataire-1' => [
                'decision' => 'Qualification au bac à sable et reprise sans doublon : PILIQI se qualifiera au bac à sable entre Tricatel et Burger Queen. Chaque envoi portera un identifiant tiré au hasard ; après une coupure, PILIQI relira les factures envoyées avant de renvoyer, sans doublon.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : recette faite par vous (phase 10).',
            ],
            'T90.3-prestataire-2' => [
                'decision' => 'Essais à réussir avant la production SUPER PDP : La production SUPER PDP s\'ouvrira aux sociétés après sept essais réussis au bac à sable (factures, avoirs, refus, encaissements, reprise sans doublon…) ; le label facultatif « Solution compatible » ne sera pas demandé.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : recette faite par vous (phase 10).',
            ],
            'T90.4' => [
                'decision' => 'Champs obligatoires des paiements de particuliers : Chaque paiement de particulier déclaré portera l\'identifiant de la société chez SUPER PDP, lu à la connexion, et la catégorie TPS1 par sous-total ; un refus s\'affichera et sera corrigé.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP).',
            ],
            'T90.5' => [
                'decision' => 'Journée qui ne compte que des avoirs : Une journée qui ne compte que des avoirs aux particuliers partira avec ses montants négatifs, par catégorie (biens ou services) et par taux.',
                'regles' => ['caisse.fiche-de-la-cloture-et-apercu-de-l-e-reporting'],
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : envoi des montants négatifs ; la clôture garde déjà ce net.',
            ],
            'T91.1' => [
                'decision' => 'Vente à un professionnel établi hors de France : Toute vente à un professionnel établi hors de France, hors Monaco, se déclarera une seule fois à l\'e-reporting international, jamais aussi par l\'envoi de la facture ; sa fiche le dira.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : phase 9.',
            ],
            'T91.2' => [
                'decision' => 'Circuit de transmission de chaque vente : Un circuit par vente : facture électronique (professionnel assujetti en France), e-reporting international (hors de France), déclaration du jour (particulier ou professionnel non assujetti), message renvoyant à Chorus Pro (client public).',
                'a_venir' => 'Étape 2 (intégration SUPER PDP).',
            ],
            'P71.1' => [
                'decision' => 'Échéances de l\'e-reporting selon le régime de TVA : PILIQI ne tient aucun calendrier : à l\'étape 2, il enverra chaque clôture dès qu\'elle est faite, et SUPER PDP transmettra selon le régime de TVA déclaré (décades, mois ou bimestre).',
                'a_venir' => 'Étape 2 (intégration SUPER PDP).',
            ],
            'P71.2' => [
                'decision' => 'Date limite de la deuxième décade : SUPER PDP transmet la deuxième décade (du 11 au 20) au plus tard le 30 du mois ; PILIQI enverra chaque clôture dès qu\'elle est faite, même rattrapée en retard.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP).',
            ],
            'P71.6' => [
                'decision' => 'Calendrier de l\'e-reporting tenu par SUPER PDP : SUPER PDP applique seul le calendrier du régime de TVA ; PILIQI enverra chaque clôture dès qu\'elle est faite et déclarera le régime de la société à la connexion et à chaque changement.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP).',
            ],
            'P74.1' => [
                'decision' => 'Date d\'effet de l\'adresse de réception : L\'adresse de réception d\'un magasin prendra effet le jour même, jamais plus tard, et sa fiche montrera son état (en cours, active, en erreur) ; jusque-là, l\'attribution habituelle s\'applique.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP).',
            ],
            'P74.2' => [
                'decision' => 'Relecture régulière des événements SUPER PDP : Toutes les 15 minutes, et par un bouton « Actualiser », PILIQI relira pour chaque société les factures et événements de SUPER PDP après le dernier enregistré, sans jamais reprendre par une date.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP).',
            ],
            'P74.3' => [
                'decision' => 'Mandats de facturation entre sociétés : PILIQI n\'utilisera pas les mandats de SUPER PDP : chaque société émettra et recevra ses factures par sa propre connexion, jamais au nom d\'une autre, et un cabinet lié ne facturera jamais pour son client.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP).',
            ],
            'T4.1-comptable' => [
                'decision' => 'Achat monégasque reçu par le réseau français : Tout achat de biens venus de Monaco ou de services d\'un prestataire monégasque se déclarera dans l\'e-reporting des achats, même si la facture arrive par le réseau français, quitte à être connu deux fois.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : avec SUPER PDP.',
            ],
            'T4.2-comptable' => [
                'decision' => 'Achat monégasque de biens déjà en France : La saisie d\'un achat monégasque demandera d\'où partent les biens, « de Monaco » par défaut ; « déjà en France » écarte l\'achat de l\'e-reporting et fait joindre une preuve.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : avec SUPER PDP.',
            ],
            'T4.3-comptable' => [
                'decision' => 'Biens livrés à Monaco à un client français : Des biens livrés à Monaco à un client établi en France partiront en facture électronique et aussi dans l\'e-reporting ; leur TVA ira en plus en ligne 18 de la déclaration de TVA.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : avec SUPER PDP ; ligne 18 à l\'étape 5.',
            ],
            'T4.4-comptable' => [
                'decision' => 'Vente à un professionnel établi à Monaco : Une vente à un professionnel de Monaco garde la TVA française ; biens envoyés à Monaco ou service : e-reporting ; biens remis en France : facture électronique s\'il est à l\'annuaire, sinon avec les ventes aux particuliers.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : avec SUPER PDP ; ligne 18 à l\'étape 5.',
            ],
            'T5.1' => [
                'decision' => 'Détaxe : déclaration du ticket et régularisation après visa : Un ticket détaxé se déclarera le jour de la vente avec sa TVA française ; après le visa, la TVA se régularisera sur la déclaration de TVA, sans retoucher l\'e-reporting.',
                'a_venir' => 'Étapes 2 et 5 : le ticket détaxé est déjà déclaré le jour de la vente avec sa TVA française dans l\'aperçu ; la régularisation après le visa ira sur la déclaration de TVA.',
            ],
            'T6.2' => [
                'decision' => 'Assurance ou banque étrangère hors e-reporting : Une assurance ou une opération bancaire exonérée achetée à l\'étranger restera hors de l\'e-reporting, seulement si la saisie choisit expressément cette nature ; sinon le service se déclare.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : avec SUPER PDP.',
            ],
            'T4.2-prestataire' => [
                'decision' => 'Achat monégasque de biens déjà en France : La saisie d\'un achat à un fournisseur monégasque demandera d\'où partent les biens, de Monaco par défaut ; déjà en France, l\'achat sort de l\'e-reporting et la preuve se joint.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP).',
            ],
            'T4.3-prestataire' => [
                'decision' => 'Biens livrés à Monaco à un client français : Des biens livrés à Monaco à un client établi en France auront une facture électronique et un e-reporting ; leur taxe ira aussi en ligne 18 de la déclaration de TVA.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : ligne 18 de la déclaration à l\'étape 5.',
            ],
            'T4.4-prestataire' => [
                'decision' => 'Vente à un client professionnel établi à Monaco : Un client professionnel de Monaco paie la TVA française et n\'est jamais traité comme étranger ; selon l\'opération et l\'annuaire, PILIQI choisira e-reporting, facture électronique ou déclaration du jour.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : ligne 18 de la déclaration à l\'étape 5.',
            ],
            'T25.2' => [
                'decision' => 'Taux corse de l\'électricité au-delà de 36 kVA : Au-delà de 36 kVA, l\'abonnement corse est à 10 %, taux déjà dans la liste de PILIQI. Sur une facture d\'énergie reçue, PILIQI gardera toujours la TVA écrite par le fournisseur.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : factures d\'énergie reçues, puis comptabilité à l\'étape 5.',
            ],
            'T71.1' => [
                'decision' => 'Avoir fournisseur « net de taxes » sans retour : Un avoir fournisseur sans retour « net de taxes » laissera la TVA déduite intacte ; il baissera le coût moyen des articles en stock et le coût des articles déjà vendus.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : avoirs reçus par SUPER PDP.',
            ],
            'T71.2' => [
                'decision' => 'Ristournes et remises fournisseur après la facture : L\'écran des avoirs fournisseur dira qu\'une ristourne sans retour ne se saisit pas encore ; dès l\'étape 2, elle réduira le coût et la TVA déduite de la période où elle est reçue.',
                'regles' => ['hors.limites-annoncees-a-l-ecran'],
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : une ristourne sans retour réduira le coût et la TVA déduite de la période où elle est reçue ; l\'écran dit déjà qu\'elle ne se saisit pas encore.',
            ],
            'T50.1' => [
                'decision' => 'Factures d\'acompte pour un client professionnel : Pour un client professionnel, PILIQI fera une facture d\'acompte payée en entier, avec la date du versement, puis la déduira par une ligne négative sur la facture finale.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : facture d\'acompte payée en entier pour un client professionnel, avec la date du versement, déduite par une ligne négative de la facture finale ; d\'ici là, les formulaires de devis et de facture disent qu\'un acompte reçu avant la facture ne s\'enregistre pas encore (règle hors.limites-annoncees-a-l-ecran).',
            ],
            'T50.2' => [
                'decision' => 'Acompte reçu avant la facture : Un acompte s\'enregistrera par un document d\'acompte payé en entier (facture pour un professionnel, ticket pour un particulier), compté le jour de son encaissement, puis déduit par une ligne négative du document final.',
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : document d\'acompte payé en entier (facture pour un professionnel, ticket pour un particulier), compté le jour de son encaissement, déduit par une ligne négative du document final ; d\'ici là, les formulaires de devis et de facture disent qu\'un acompte reçu avant la facture ne s\'enregistre pas encore (règle hors.limites-annoncees-a-l-ecran).',
            ],
            'T5.2' => [
                'decision' => 'Remboursement de la TVA de détaxe en caisse : Quand le magasin rend la TVA après le visa, la caisse enregistrera une opération « Remboursement de détaxe » signée, liée au ticket et au bordereau, comptée à part dans la clôture, sans toucher le ticket.',
                'a_venir' => 'Étape 3 (caisse sécurisée, fin) : caisse sécurisée ; TVA régularisée à l\'étape 5.',
            ],
            'T68.2' => [
                'decision' => 'Facture rectificative dans le relevé de caisse : La facture rectificative compte déjà dans le TTC vendu du relevé de caisse, son crédit d\'avoir n\'étant jamais un encaissement ; le relevé ajoutera « dont factures rectificatives ».',
                'a_venir' => 'Étape 3 (caisse sécurisée, fin) : le reste est déjà en place.',
            ],
            'T32.1' => [
                'decision' => 'Relecture de l\'attestation de la caisse sécurisée : L\'attestation de l\'éditeur et sa notice suivront le modèle officiel et n\'attesteront que ce que PILIQI fait, chaque condition prouvée par un test ; la revue indépendante les relira avant la mise en production.',
                'a_venir' => 'Étape 3 (caisse sécurisée, fin) : relecture dans la revue de l\'étape 15.',
            ],
            'T32.2' => [
                'decision' => 'Attestation de l\'éditeur ou certification de la caisse : La caisse sera justifiée par l\'attestation de l\'éditeur, une par magasin, sans certification avant la mise en production ; chaque version majeure aura une nouvelle attestation, et une certification reste possible plus tard, sur votre décision.',
                'a_venir' => 'Étape 3 (caisse sécurisée, fin) : certification seulement sur votre décision.',
            ],
            'T31.1' => [
                'decision' => 'Attestation de l\'éditeur admise pour la caisse : PILIQI prouvera la conformité de sa caisse par une attestation de l\'éditeur par magasin, au modèle officiel, refaite à chaque version majeure ; si un texte exigeait un jour une certification payante, elle vous serait soumise.',
                'a_venir' => 'Étape 3 (caisse sécurisée, fin).',
            ],
            'T31.2' => [
                'decision' => 'Une attestation de caisse par magasin : PILIQI garde une attestation de l\'éditeur par magasin, au texte exact du modèle officiel, chacune avec la date de mise en service du magasin ; une seule par société serait admise aussi, si vous préférez simplifier.',
                'a_venir' => 'Étape 3 (caisse sécurisée, fin) : simplification possible sur votre décision.',
            ],
            'T31.3' => [
                'decision' => 'Version du BOFiP citée dans l\'attestation : L\'attestation citera la version du BOFiP en vigueur le jour de sa signature, au 12/11/2026 celle du 25/03/2026 avec son modèle, et gardera cet identifiant daté pour savoir quand la refaire.',
                'a_venir' => 'Étape 3 (caisse sécurisée, fin) : doctrine relue juste avant la signature.',
            ],
            'T32.4' => [
                'decision' => 'Tickets Z à zéro décrits dans l\'attestation : La notice et l\'attestation de l\'éditeur diront qu\'un ticket Z est produit chaque jour, même à 0,00 €, sans transmission un jour sans opération, et décriront le mode démonstration.',
                'a_venir' => 'Étape 3 (caisse sécurisée, fin).',
            ],
            'T6.1' => [
                'decision' => 'Assurance ou banque étrangère sur la déclaration de TVA : Une assurance ou un service bancaire exonéré acheté à l\'étranger ne figurera sur aucune ligne de la déclaration de TVA ; un service taxable ira en ligne A3, TVA autoliquidée puis déduite.',
                'a_venir' => 'Étape 5 (comptabilité et état de TVA) : état de TVA.',
            ],
            'T9.1' => [
                'decision' => 'Lignes de la déclaration de TVA : L\'état de TVA placera chaque montant sur sa ligne de la déclaration de TVA, selon le territoire et la notice 2026, avec une table relue chaque année, arrondi à l\'euro, jamais négatif.',
                'a_venir' => 'Étape 5 (comptabilité et état de TVA) : état de TVA.',
            ],
            'T9.2' => [
                'decision' => 'Avoirs clients sur la déclaration de TVA : Sur la déclaration de TVA, les ventes ne seront pas diminuées des avoirs : tous les avoirs clients, de la même période ou non, iront en ligne B5 (base) et 21 (TVA).',
                'a_venir' => 'Étape 5 (comptabilité et état de TVA) : état de TVA.',
            ],
            'T11.1' => [
                'decision' => 'Une seule déclaration de TVA par société : PILIQI préparera une seule déclaration de TVA par société, chaque magasin sur les lignes de son territoire, et donnera aussi l\'état par territoire pour qui déclare à part en outre-mer.',
                'a_venir' => 'Étape 5 (comptabilité et état de TVA) : état de TVA.',
            ],
            'T11.2' => [
                'decision' => 'Taux de chaque territoire sur la déclaration de TVA : Sur la même déclaration de TVA, chaque territoire portera ses taux sur ses lignes (métropole, Corse, outre-mer) ; une vente de Corse à 20 % ou 5,5 % ira sur les lignes de la métropole.',
                'a_venir' => 'Étape 5 (comptabilité et état de TVA) : état de TVA.',
            ],
            'T10.1' => [
                'decision' => 'Date de la TVA d\'un service acheté à l\'étranger : La TVA autoliquidée d\'un service acheté à l\'étranger sera due et déduite à son exécution ou à un acompte versé avant ; certains services (immeuble, transport de personnes, restauration…) le seront au paiement.',
                'a_venir' => 'Étape 5 (comptabilité et état de TVA) : comptabilité et état de TVA.',
            ],
            'T10.2' => [
                'decision' => 'Date de déduction de la TVA de l\'énergie : La TVA de l\'énergie se déduira à chaque acompte payé avec sa pièce (facture ou échéancier), puis le solde en fin de période ; sans pièce, à la facture de régularisation.',
                'a_venir' => 'Étape 5 (comptabilité et état de TVA) : factures d\'énergie reçues dès l\'étape 2.',
            ],
            'T10.3' => [
                'decision' => 'Date de la TVA d\'un achat dans l\'Union : Pour un achat dans l\'Union, la TVA sera due et déduite le 15 du mois suivant la livraison, ou à la date de la facture si elle tombe entre les deux.',
                'a_venir' => 'Étape 5 (comptabilité et état de TVA).',
            ],
            'T10.4' => [
                'decision' => 'Déduction de la TVA d\'un service acheté en France : La TVA d\'un service acheté en France se déduira à chaque paiement ou acompte, ou à la date de la facture si le fournisseur y écrit l\'option pour les débits.',
                'a_venir' => 'Étape 5 (comptabilité et état de TVA).',
            ],
            'T12.1' => [
                'decision' => 'Comptes proposés pour les catégories de charges : PILIQI proposera par défaut un compte du plan comptable pour chaque charge (loyer 6132, eau et énergie 6061, salaires 641, assurances 616…), modifiable par chaque société.',
                'a_venir' => 'Étape 5 (comptabilité et état de TVA).',
            ],
            'T12.2' => [
                'decision' => 'Écritures comptables générées depuis chaque document : Chaque document produira une fois ses écritures en partie double, avec sa référence, jamais modifiées, dans des journaux de ventes, d\'achats et de caisse par magasin et un journal de banque.',
                'a_venir' => 'Étape 5 (comptabilité et état de TVA) : avec des écritures d\'essai.',
            ],
            'T12.3' => [
                'decision' => 'Format de l\'export comptable (FEC) : PILIQI produira un export comptable (FEC) par exercice et par société, au format officiel, écritures numérotées sans trou, avec sa notice, contrôlé par un test et par l\'outil officiel Test Compta Demat.',
                'a_venir' => 'Étape 5 (comptabilité et état de TVA).',
            ],
            'T12.4' => [
                'decision' => 'Un seul FEC par société, journaux par magasin : PILIQI produira un seul FEC par SIREN et par exercice, tous magasins réunis, avec des journaux par magasin numérotés chacun à part et expliqués dans la notice ; la démonstration n\'y entre jamais.',
                'a_venir' => 'Étape 5 (comptabilité et état de TVA).',
            ],
            'T16.1' => [
                'decision' => 'TVA à reverser sur les marchandises disparues : Chaque sortie hors vente portera un motif : vol avec plainte, destruction prouvée, don ou démarque inconnue évitent de reverser la TVA déduite ; une casse ou perte sans preuve l\'oblige.',
                'a_venir' => 'Étape 7 (stock) : TVA à reverser portée à l\'étape 5.',
            ],
            'T16.2' => [
                'decision' => 'Preuves des marchandises volées, cassées ou détruites : Chaque sortie hors vente recevra ses preuves en pièces jointes gardées 10 ans (plainte, procès-verbal et photos, attestation de don…) ; sans preuve en fin de période, la TVA sera à reverser.',
                'a_venir' => 'Étape 7 (stock).',
            ],
            'T51.5' => [
                'decision' => 'Attestation d\'assurance décennale jointe aux devis et factures : Toute société pourra déposer son attestation d\'assurance décennale : PILIQI la joindra d\'office aux devis et factures envoyés par e-mail et préviendra avant sa fin de validité ; rien n\'est exigé.',
                'a_venir' => 'Étape 8 (pièces jointes) : avec les pièces jointes.',
            ],
            'T33.1' => [
                'decision' => 'Analyse d\'impact de la vérification par courrier : PILIQI fera l\'analyse d\'impact de la vérification des sociétés par courrier, comme si elle était obligatoire, terminée avant de brancher le vrai envoi recommandé ; d\'ici là, seul l\'envoi factice fonctionne.',
                'a_venir' => 'Étape 9 (RGPD).',
            ],
            'T33.2' => [
                'decision' => 'Rédaction et mise à jour de l\'analyse d\'impact : Claude rédigera l\'analyse d\'impact selon la méthode de la CNIL, en quatre parties ; vous la signerez comme responsable du traitement, et elle sera revue chaque année et avant tout changement du traitement.',
                'a_venir' => 'Étape 9 (RGPD).',
            ],
            'T33.3' => [
                'decision' => 'Information des personnes vérifiées par courrier : La page d\'inscription informera le propriétaire sur ses données ; la lettre recommandée informera le représentant légal en quelques lignes, avec son droit d\'opposition, un lien et un QR code vers la notice complète.',
                'a_venir' => 'Étape 9 (RGPD) : avant le vrai envoi recommandé.',
            ],
            'T33.4' => [
                'decision' => 'Consultation de la CNIL sur la vérification : PILIQI ne consultera la CNIL que si l\'analyse d\'impact de l\'étape 9 montre un risque élevé que les mesures prises ne réduisent pas.',
                'a_venir' => 'Étape 9 : consultation de la CNIL seulement si l\'analyse d\'impact montre un risque élevé que les mesures ne réduisent pas.',
            ],
            'T34.4' => [
                'decision' => 'Durée de garde des preuves de vérification : La vérification d\'une société et ses codes de courrier s\'effaceront cinq ans après la fin de la relation, y compris quand une inscription se clôt sans validation.',
                'a_venir' => 'Étape 9 (RGPD) : avec les délais des inscriptions closes (T35.3).',
            ],
            'T35.1' => [
                'decision' => 'Données d\'une inscription close sans validation : Douze mois après la clôture d\'une inscription jamais validée, ses comptes seront rendus anonymes et ses données sans document effacées, après un e-mail un mois avant ; ses documents restent gardés dix ans.',
                'a_venir' => 'Étape 9 (RGPD).',
            ],
            'T35.2' => [
                'decision' => 'Démonstration d\'une inscription close sans validation : La démonstration d\'une inscription close sera gardée fermée comme un registre de caisse, dix ans après sa dernière opération, puis effacée en bloc, avec une trace au journal d\'audit.',
                'remplacee' => 'Remplacée par la décision de l\'éditeur du 15/11/2026 en soirée, reprise le 16/11/2026 vers 10 h (Q2, cahier DEMO-COPIE) : le magasin de démonstration du compte réel est retiré ; la copie d\'une inscription close est archivée puis supprimée (lot DEMO-COPIE-2).',
            ],
            'T35.3' => [
                'decision' => 'Délais d\'effacement d\'une inscription close : Pour une inscription close : comptes anonymisés et données sans document effacées après 12 mois, vérification après 5 ans, documents et registres 10 ans après leur dernière opération.',
                'a_venir' => 'Étape 9 (RGPD).',
            ],
            'T37.1' => [
                'decision' => 'Paiement en ligne sans agrément de paiement : Chaque société reliera son propre compte chez un prestataire de paiement agréé : l\'argent ira directement sur ce compte, jamais chez l\'éditeur, et PILIQI n\'enregistrera que le paiement confirmé.',
                'a_venir' => 'Étape 11 (intégrations externes).',
            ],
            'T37.2' => [
                'decision' => 'Autres obligations de l\'éditeur pour le paiement en ligne : La carte se tapera chez le prestataire de paiement, jamais dans PILIQI ; chaque paiement confirmé sera signé au registre du magasin, et un contrat de sous-traitance des données liera l\'éditeur à chaque société.',
                'a_venir' => 'Étape 11 (intégrations externes) : contrat de sous-traitance à l\'étape 9.',
            ],
            'T100.4' => [
                'decision' => 'Prix d\'un recommandé de La Poste : Le prix ne change rien au code, et le courrier reste factice. Au tarif public 2026, un courrier d\'une page avec avis de réception coûte environ 8,60 €, coût à compter dans les abonnements de l\'étape 12.',
                'a_venir' => 'Étape 12 : le coût du courrier recommandé (environ 8,60 €) entre dans les abonnements ; le courrier reste factice et le prix ne change rien au code.',
            ],
            'T75.1' => [
                'decision' => 'Registre des objets achetés à des particuliers : PILIQI tiendra le registre des objets achetés, conforme au modèle officiel, rempli le jour même, en ajout seul et gardé 10 ans, et rappellera la déclaration à la préfecture.',
                'a_venir' => 'Étape 14 (achats auprès de particuliers).',
            ],
            'T75.2' => [
                'decision' => 'Pièces à demander au particulier qui vend : À chaque achat à un particulier, PILIQI enregistrera les références de sa pièce d\'identité, sans copie, fera signer un bon d\'achat et refusera les espèces au-delà de 1 000 €.',
                'a_venir' => 'Étape 14 (achats auprès de particuliers).',
            ],
            'T75.3' => [
                'decision' => 'Achat à un particulier et régime de la marge : Un objet acheté à un particulier gardera son prix d\'achat, tiré du registre et du bon d\'achat, pour la TVA sur sa marge ; sans prix prouvé, TVA sur tout le prix.',
                'a_venir' => 'Étape 14 (achats auprès de particuliers).',
            ],
            'T76.2' => [
                'decision' => 'Numérotation après la restauration d\'une sauvegarde : Les sauvegardes ne perdront aucun document validé ; si une restauration en perd, une procédure de l\'éditeur reprendra chaque série après le plus grand numéro remis et reconstituera les documents perdus sous leur numéro.',
                'a_venir' => 'Étape 15 (mise en production) : procédure décrite dans l\'attestation à l\'étape 3.',
            ],
            'T38.3' => [
                'decision' => 'Date de la revue fiscale indépendante : La revue se fera une fois, avant la mise en production, après les étapes 2 et 3 et avant le premier client réel ; la facture électronique sera relue au plus tard avant le 01/09/2027.',
                'hors_logiciel' => 'Calendrier de la revue fiscale indépendante : une fois, avant la mise en production, après les étapes 2 et 3 ; rien dans le code n\'en dépend.',
            ],
            'T38.4' => [
                'decision' => 'Budget de la revue fiscale indépendante : À l\'étape 15, Claude préparera un dossier en quatre blocs, à envoyer à deux ou trois professionnels pour un forfait écrit par bloc ; vous choisirez le montant au vu des devis, rien dans PILIQI n\'en dépend.',
                'hors_logiciel' => 'Budget de la revue fiscale : dossier en quatre blocs préparé à l\'étape 15, montant choisi par l\'éditeur ; rien dans le code n\'en dépend.',
            ],
            'T76.1' => [
                'decision' => 'Reprise de la caisse après restauration d\'une sauvegarde : La base se restaurera au dernier instant ; s\'il manque des opérations, chaque série reprendra après le plus grand numéro remis, sans rien réécrire, et les opérations perdues seront ressaisies, marquées « reconstituées ».',
                'a_venir' => 'Étape 15 (mise en production) : procédure décrite dans la notice de l\'attestation.',
            ],
            'T95.1' => [
                'decision' => 'Audit de sécurité et test d\'intrusion : À l\'étape 15, Claude fera un audit de sécurité interne (méthode OWASP, niveau 2) et corrigera chaque faille avec un test ; un test d\'intrusion extérieur, payant, se fera si vous le commandez.',
                'a_venir' => 'Étape 15 (mise en production) : test extérieur sur votre commande, sans bloquer la production.',
            ],
            'T95.5' => [
                'decision' => 'Périmètre de l\'audit et du test d\'intrusion : L\'audit interne de l\'étape 15, et un éventuel test d\'intrusion, couvriront sept points : isolation, droits des rôles, pages publiques, fichiers déposés, retour de SUPER PDP puis l\'API, espace de l\'éditeur, configuration.',
                'a_venir' => 'Étape 15 (mise en production).',
            ],
            'P14.5' => [
                'decision' => 'Immatriculation imprimée sur les factures : Avec votre accord, PILIQI n\'exigera l\'immatriculation que d\'une entreprise inscrite au RCS (aide « RCS suivi de la ville du greffe ») ; « RM » et « mention de dispense » disparaîtront.',
                'a_venir' => 'Étape 1, lot des mentions d\'identité, après le lot MAT-PRO, sur l\'accord de l\'éditeur (CLAUDE.md, « Documents de vente », changé seulement avec lui) ; d\'ici là, la règle de CLAUDE.md s\'applique : l\'immatriculation (RCS, RM ou mention de dispense) reste exigée de toute entreprise (règle documents.identite-legale-complete).',
            ],
            'T81.1' => [
                'decision' => 'Magasins en Guyane ou à Mayotte : PILIQI refuse déjà les magasins de Guyane et de Mayotte, où la TVA ne s\'applique pas. Si vous les ouvrez : ventes sans TVA, mention « TVA non applicable, art. 294 du CGI », aucun envoi à SUPER PDP.',
                'regles' => ['verification.controle-sirene-et-territoire'],
            ],
            'T81.2' => [
                'decision' => 'Magasins dans les collectivités d\'outre-mer : PILIQI refuse déjà les magasins des collectivités d\'outre-mer et de Nouvelle-Calédonie : la TVA française ne s\'y applique pas et aucune ne passe par SUPER PDP. Chacune ne s\'ouvrirait que comme un produit à part, sur votre décision.',
                'regles' => ['verification.controle-sirene-et-territoire'],
            ],
            'T100.2' => [
                'decision' => 'Remise du recommandé au représentant légal en personne : La Poste ne garantit pas la remise au seul représentant légal : un mandataire ou une personne habilitée peut signer. Vous choisirez d\'accepter cette remise ou de chercher une autre garantie.',
                'hors_logiciel' => 'Choix contractuel de l\'éditeur sur la remise du recommandé (La Poste) ; le courrier reste factice jusque-là (seule implémentation de l\'envoi recommandé).',
            ],
            'T100.3' => [
                'decision' => 'Clauses RGPD du contrat de La Poste : Aucun vrai courrier ne partira avant un accord de sous-traitance des données à jour avec La Poste, complété des clauses manquantes (confidentialité, violations de données, suppression en fin de contrat…) ; d\'ici là, le courrier reste factice.',
                'hors_logiciel' => 'Accord de sous-traitance des données à signer avec La Poste avant tout vrai courrier ; d\'ici là, seule l\'implémentation factice de l\'envoi recommandé existe.',
            ],
            'T95.3' => [
                'decision' => 'Calendrier de l\'audit et du test d\'intrusion : L\'audit interne de Claude se fera à l\'étape 15 ; un test d\'intrusion commandé suivrait : devis fin de l\'étape 13, essais à l\'étape 14, corrections et second passage avant la campagne finale.',
                'hors_logiciel' => 'Calendrier d\'un test d\'intrusion commandé par l\'éditeur ; l\'audit interne se fait à l\'étape 15 dans tous les cas.',
            ],
            'T95.4' => [
                'decision' => 'Prix de l\'audit et du test d\'intrusion : L\'audit interne de Claude ne coûte rien de plus. Un test d\'intrusion extérieur, payant, ne se commande que sur votre décision, après deux ou trois devis comparés sur un cahier des charges rédigé par Claude.',
                'hors_logiciel' => 'Prix d\'un test d\'intrusion extérieur, commandé seulement sur décision de l\'éditeur ; rien dans le code n\'en dépend.',
            ],
            'T5.3' => [
                'decision' => 'Bordereau de détaxe jamais visé : PILIQI garde déjà la TVA sur le ticket : sans visa au bout de six mois, elle reste acquise à l\'État et il n\'y a rien à faire, sauf signaler la vente dans le relevé mensuel des détaxes.',
                'regles' => ['hors-france.detaxe'],
            ],
            'T5.4' => [
                'decision' => 'Détaxe dans un magasin d\'outre-mer : La détaxe vaut aussi dans un magasin de Guadeloupe, de Martinique ou de La Réunion, au taux du département, pour un voyageur résidant hors de France et de l\'Union ; PILIQI la traite déjà comme ailleurs.',
                'regles' => ['hors-france.detaxe', 'hors.detaxe-outre-mer'],
            ],
            'T5.5' => [
                'decision' => 'Regroupement des achats pour la détaxe : Le regroupement reste permis, mais le bordereau d\'un centre commercial est émis par la société du centre, pas par le magasin ; PILIQI note déjà le n° du bordereau sur chaque ticket, sans regroupement.',
                'regles' => ['hors-france.detaxe'],
            ],
            'T8.6' => [
                'decision' => 'Franchise gardée malgré les achats étrangers : Une société en franchise la garde même si elle achète dans l\'Union ou importe : ces achats ne changent jamais son régime, et ses ventes restent avec la mention de franchise ; PILIQI le fait déjà.',
                'regles' => ['hors.franchise-hors-de-france'],
                'a_venir' => 'Chaîne TVA, lot M9 (après l\'étape 2) : TVA de ces achats calculée, sans déduction (T8.2 à T8.5).',
            ],
            'T8.7' => [
                'decision' => 'Franchise : mention sur les ventes hors de France : Une société en franchise met déjà la seule mention « TVA non applicable, art. 293 B du CGI » sur toutes ses factures de marchandises, même vendues hors de France.',
                'regles' => ['prix.exoneration-et-franchise', 'hors.franchise-hors-de-france'],
            ],
            'T25.1' => [
                'decision' => 'Taux de l\'alcool servi sur place en Corse : En Corse, l\'alcool servi sur place est à 10 % et l\'alcool à emporter à 20 %. PILIQI laisse déjà saisir le taux, 20 % par défaut, et accepte 10 % sans avertissement dans un magasin corse.',
                'regles' => ['prix.taux-par-defaut', 'hors.taux-particuliers-du-territoire'],
            ],
            'T25.3' => [
                'decision' => 'Produits à 2,1 % en Corse : En Corse, presque toute l\'alimentation, les livres et certains services sont à 2,1 %, la confiserie à 20 %. PILIQI n\'a pas de liste de produits : il accepte déjà 2,1 % sans avertissement.',
                'regles' => ['hors.taux-particuliers-du-territoire'],
            ],
            'T25.4' => [
                'decision' => 'Taux de 1,05 % et 1,75 % des DOM : En Guadeloupe, en Martinique et à La Réunion, 1,05 % vise la presse et certains spectacles nouveaux, 1,75 % les animaux vivants de boucherie vendus à des particuliers. PILIQI accepte déjà ces taux sans avertissement.',
                'regles' => ['hors.taux-particuliers-du-territoire'],
            ],
            'T25.5' => [
                'decision' => 'Taux par défaut de 8,5 % des DOM : PILIQI propose déjà 8,5 % par défaut en Guadeloupe, en Martinique et à La Réunion, accepte 2,1 ; 1,75 et 1,05 % sans avertissement, et tire le HT en divisant exactement par 1,085.',
                'regles' => ['prix.taux-par-defaut', 'hors.taux-particuliers-du-territoire'],
            ],
            'T25.6' => [
                'decision' => 'Loi de finances 2026 et table des taux : La loi de finances 2026 n\'a changé aucun taux : la table reste juste. PILIQI retirera 13 % des taux corses à la date fixée par un décret, et revoira au 01/01/2027 les articles cités dans ses mentions.',
                'regles' => ['hors.taux-particuliers-du-territoire'],
                'a_venir' => 'Lot qui suit la parution du décret corse, relevée dans le Journal officiel relu à chaque relance de la campagne de tests (« Outillage ») : 13 % retiré des taux de la Corse à la date qu\'il fixe ; lot daté du 01/01/2027 : articles cités dans les mentions relus sur Légifrance.',
            ],
            'T26' => [
                'decision' => 'Calcul des ventes depuis les prix TTC : PILIQI calcule déjà toute vente une fois depuis les prix TTC : HT de chaque taux arrondi une fois, TVA = TTC − HT. Si SUPER PDP refuse l\'écart d\'un centime à l\'étape 2, le choix vous sera soumis.',
                'regles' => ['prix.calcul-depuis-le-ttc'],
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : facture d\'essai chez SUPER PDP ; si elle refuse l\'écart d\'un centime, le choix est soumis à l\'éditeur.',
            ],
            'T51.4' => [
                'decision' => 'Factures de situation de travaux : Une situation de travaux est une facture ordinaire : une société de services la fait déjà, avec son taux ; le récapitulatif du marché peut s\'écrire en note, sans être imposé.',
                'regles' => ['type.societe-de-services', 'type.code-d-activite'],
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : statut « encaissée » de chaque situation transmis à chaque paiement ; l\'avertissement des codes d\'activité du bâtiment ne dit plus que les factures de situation manquent.',
            ],
            'P8.1' => [
                'decision' => 'TVA des cartes cadeaux à plusieurs taux : PILIQI ne vend aucune carte cadeau, selon votre choix. Son bon d\'avoir n\'est pas un bon au sens de la loi : la vente où il sert est taxée en entier, le crédit ne servant qu\'à payer.',
                'regles' => ['paiements.bon-d-avoir', 'paiements.mode-avoir'],
                'a_venir' => 'Chaîne TVA, lot M0 (étape 1) : la règle « jamais de cartes cadeaux » à écrire dans CLAUDE.md.',
            ],
            'P8.2' => [
                'decision' => 'TVA d\'une carte cadeau jamais utilisée : PILIQI ne vend pas de cartes cadeaux, selon votre choix : la question ne se pose pas. Si vous changiez d\'avis, chaque bon vendu devrait être suivi jusqu\'à son emploi ou son expiration.',
                'explication' => 'PILIQI ne vend aucune carte cadeau : la question de la TVA d\'une carte jamais utilisée ne se pose pas ; le bon d\'avoir suit P8.1.',
            ],
            'P77' => [
                'decision' => 'PU HT à six décimales sur les factures : PILIQI imprime déjà le PU HT tel qu\'il est enregistré, jusqu\'à six décimales, sur les factures, avoirs sur facture et devis à un professionnel et sur les ventes sans TVA française ; les montants restent au centime.',
                'regles' => ['prix.pu-ht-a-six-decimales', 'documents.colonnes-ht-ou-ttc'],
                'remplacee' => 'Remplacée en partie le 14/11/2026 par la décision de l\'éditeur (DEMO-V-PU-HT-14-11) : le PU HT imprimé est celui d\'un article, PU TTC moins sa TVA arrondie au centime ; le PU HT à six décimales reste enregistré et signé, celui de la facture électronique, essayée à l\'étape 2 (intégration SUPER PDP, T90.2-prestataire-1).',
            ],
            'P78' => [
                'decision' => 'Répartition du HT entre les lignes d\'une facture : PILIQI calcule déjà le HT de chaque taux une fois, puis le répartit sur les lignes par cumul : deux lignes de 25,00 € TTC à 20 % reçoivent 20,83 € et 20,84 € HT.',
                'remplacee' => 'Remplacée le 14/11/2026 par la règle (b) de l\'éditeur (REGLE-B-14-11) : la TVA de chaque ligne s\'arrondit sur son TTC, un centime par ligne au plus ramenant celle du taux à la TVA de son TTC ; deux lignes de 25,00 € reçoivent 20,84 € et 20,83 € HT.',
            ],
            'P79' => [
                'decision' => 'Totaux des clôtures et déclarations par addition : Clôtures, relevés et tableaux de bord additionnent déjà les montants enregistrés des documents, sans recalculer la TVA d\'un total ; l\'e-reporting (étape 2) et l\'état de TVA (étape 5) feront de même.',
                'regles' => ['prix.sommes-des-montants-enregistres'],
                'a_venir' => 'Étape 2 (intégration SUPER PDP) pour l\'e-reporting, étape 5 (comptabilité) pour l\'état de TVA : mêmes sommes des montants enregistrés.',
            ],
            'P80' => [
                'decision' => 'Prix hors taxe d\'une vente exonérée : Une vente exonérée (export, livraison vers un DOM ou intracommunautaire) se paie déjà au HT tiré une fois par taux des prix TTC du catalogue, sans TVA : 30,00 € TTC à 20 % donnent 25,00 €.',
                'regles' => ['prix.exoneration-et-franchise'],
            ],
            'P81' => [
                'decision' => 'Tolérances de saisie des factures d\'achat : PILIQI garde déjà les montants de la facture du fournisseur. Il accepte 2 centimes d\'écart par ligne pour le HT et 1 centime par ligne du taux pour la TVA ; au-delà, l\'achat porte « TVA à vérifier ».',
                'regles' => ['achats.tva-des-achats-recopiee'],
                'a_venir' => 'Étape 5 (comptabilité) : achats marqués « TVA à vérifier » listés dans l\'état de TVA.',
            ],
            'P82' => [
                'decision' => 'TVA des avoirs fournisseur en plusieurs retours : Pour des retours en plusieurs fois, PILIQI propose déjà la TVA de tous les articles retournés moins celle des avoirs précédents ; la note d\'avoir du fournisseur prime, sans jamais rendre plus que la TVA restante.',
                'regles' => ['achats.avoir-fournisseur', 'achats.tva-des-achats-recopiee'],
                'a_venir' => 'Étape 5 (comptabilité) : période du reversement de la TVA d\'un avoir fournisseur.',
            ],
            'T17' => [
                'decision' => 'Mention de l\'option pour les débits : Quand la société a opté pour les débits, PILIQI imprime déjà « Option pour le paiement de la taxe d\'après les débits » sur tous ses tickets, factures et avoirs, même de biens seuls.',
                'regles' => ['documents.mentions-et-assurance'],
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : mention aussi transmise dans la facture électronique.',
            ],
            'P14.2' => [
                'decision' => 'Place de la mention « à capital variable » : PILIQI imprime déjà « à capital variable » collé au nom et à la forme de la société, avec le capital, dans le pied répété sur chaque page ; ce pied doit rester lisible.',
                'regles' => ['documents.mentions-et-assurance'],
            ],
            'P14.6' => [
                'decision' => 'Adresse du siège et adresse du magasin : Quand le siège est au magasin, PILIQI n\'imprime déjà qu\'une adresse, avec « Siège social et établissement » ; sinon il imprime les deux, figées à l\'émission.',
                'regles' => ['documents.mentions-et-assurance'],
            ],
            'T56' => [
                'decision' => 'Assurance professionnelle sur les devis et factures : L\'assurance professionnelle reste facultative : PILIQI l\'imprime déjà au pied des devis et factures quand elle est renseignée, avec un rappel pour le bâtiment ; les conditions générales diront que l\'utilisateur répond de ses mentions.',
                'regles' => ['documents.mentions-et-assurance'],
                'a_venir' => 'Étape 12 (abonnements SaaS) : clause des conditions générales qui dit que l\'utilisateur répond de ses mentions.',
            ],
            'T40.3' => [
                'decision' => 'Décret sur les mentions par nature d\'opération : Tant que le décret n\'est pas paru, PILIQI garde les mentions actuelles du CGI ; à sa parution, une nouvelle version datée des mentions vaudra pour les documents émis ensuite, sans toucher aux anciens.',
                'regles' => ['prix.exoneration-et-franchise', 'hors-france.natures-d-operation'],
                'a_venir' => 'Lot qui suit la parution du décret (« Outillage », Journal officiel relu à chaque relance de la campagne de tests et avant la mise en production) : nouvelle version datée des mentions pour les documents émis ensuite, dans la table datée des mentions de la chaîne TVA.',
            ],
            'T1.6' => [
                'decision' => 'Service réglé par un crédit d\'avoir et encaissement : Une prestation réglée par un crédit d\'avoir compte comme encaissée le jour où le crédit est utilisé, sauf l\'avoir de régularisation ; l\'aperçu de la clôture la range déjà parmi les encaissements.',
                'regles' => ['pdp.e-reporting-et-encaissements-des-services'],
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : transmission ; l\'aperçu de la clôture la range déjà parmi les encaissements.',
            ],
            'T27.1' => [
                'decision' => 'Avoir de régularisation sous l\'ancien SIREN : L\'avoir de régularisation reprend déjà l\'ancien SIREN de la facture, avec la mention du SIREN correct. À l\'étape 2, il sera essayé chez SUPER PDP ; en cas de refus, une autre voie vous sera proposée.',
                'regles' => ['societe.regularisation-apres-correction-du-siren'],
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : avoir de régularisation essayé chez SUPER PDP ; en cas de refus, une autre voie est proposée à l\'éditeur.',
            ],
            'T27.3' => [
                'decision' => 'Crédit réservé de l\'avoir de régularisation : Le crédit de l\'avoir de régularisation sert déjà d\'abord à ce que doit encore la facture régularisée, puis à sa rectificative, dont le PDF montre le crédit imputé et le reste dû.',
                'regles' => ['societe.regularisation-apres-correction-du-siren'],
            ],
            'T27.4' => [
                'decision' => 'Crédit de régularisation jamais déclaré comme encaissement : PILIQI ne compte déjà jamais l\'imputation du crédit d\'un avoir de régularisation comme un encaissement ; seul un vrai paiement reçu ensuite sur la rectificative le sera, à sa date.',
                'regles' => ['societe.regularisation-apres-correction-du-siren'],
                'a_venir' => 'Étape 2 (intégration SUPER PDP) : statuts transmis à SUPER PDP, seul un vrai paiement de la rectificative y étant déclaré encaissé.',
            ],
            'T27.5' => [
                'decision' => 'Factures à régulariser après correction du SIREN : PILIQI ne régularise déjà que les factures à un professionnel listées par l\'examen du SIREN, jamais les tickets. Chaque avoir de régularisation et rectificative s\'inscrira au journal d\'audit.',
                'regles' => ['societe.regularisation-apres-correction-du-siren'],
            ],
            'T27.6' => [
                'decision' => 'Calcul de la facture rectificative : La facture rectificative reprend déjà, ligne par ligne, le HT, la TVA et le TTC d\'origine moins ceux des avoirs déjà émis, exactement ce que l\'avoir de régularisation retire, sans recalcul.',
                'regles' => ['societe.regularisation-apres-correction-du-siren'],
            ],
            'P19' => [
                'decision' => 'Avoirs partiels calculés par cumul : PILIQI calcule déjà chaque avoir partiel par cumul : tous les articles rendus jusqu\'ici, moins les avoirs précédents ; jamais trop de TVA, et quand tout est rendu, les avoirs égalent exactement la facture.',
                'regles' => ['prix.retours', 'paiements.avoirs-partiels-et-multiples'],
            ],
            'T28.3' => [
                'decision' => 'Date d\'effet d\'un changement de fin d\'exercice : PILIQI applique déjà un changement de date de clôture dès la décision, sur procès-verbal, sans attendre sa publication ; il refuse une décision prise après la fin qu\'elle fixe ou qui touche un exercice clos.',
                'regles' => ['caisse.exercice-de-la-societe'],
                'a_venir' => 'Étape 13 (administration de l\'éditeur) : écran de la procédure, repris de la commande de l\'éditeur qui l\'applique déjà.',
            ],
            'T28.4' => [
                'decision' => 'Modification d\'un exercice après sa date de clôture : Un changement de date de clôture n\'est jamais rétroactif : PILIQI ne touche déjà jamais un exercice clos, une clôture ni une archive, et accepte un procès-verbal transmis tard si la décision précède la fin fixée.',
                'regles' => ['caisse.exercice-de-la-societe'],
                'a_venir' => 'Étape 13 (administration de l\'éditeur) : écran de la procédure, repris de la commande de l\'éditeur qui l\'applique déjà.',
            ],
            'T32.3' => [
                'decision' => 'Ticket Z chaque jour, même à zéro : PILIQI produit déjà un ticket Z chaque jour du calendrier depuis la première vente, dimanches et jours de fermeture compris, même à 0,00 €, signé et chaîné ; rien n\'est transmis pour un jour sans opération.',
                'regles' => ['caisse.cloture-automatique-et-rattrapage'],
                'a_venir' => 'Étape 3 (caisse sécurisée, fin) : décrit dans la notice.',
            ],
            'T32.5' => [
                'decision' => 'Changements qui imposent une nouvelle attestation : PILIQI classe déjà en version majeure, qui exige une nouvelle attestation, tout changement du chaînage, de la signature, du contenu signé, des déclencheurs, des clôtures, des archives ou du moteur de base de données ; un écran reste mineur.',
                'regles' => ['hors.version-du-module-fiscal'],
                'a_venir' => 'Étape 3 (caisse sécurisée, fin) : racine et versions écrites dans l\'attestation.',
            ],
            'T69.4' => [
                'decision' => 'Heure locale d\'outre-mer et version du module fiscal : Le passage des magasins d\'outre-mer à leur heure locale, fait avant toute attestation, reste mineur ; ensuite, tout changement des dates signées ou de la journée de caisse sera classé majeur.',
                'regles' => ['hors.version-du-module-fiscal'],
                'a_venir' => 'Étape 3 (caisse sécurisée, fin) : classement des changements des dates signées fixé avec l\'attestation.',
            ],
            'T34.2' => [
                'decision' => 'Un an pour l\'adresse IP et le navigateur : PILIQI garde déjà un an l\'adresse IP et le navigateur des journaux d\'audit et de caisse, à part du contenu signé, puis les efface ; leur accès reste limité à ceux qui en ont besoin.',
                'regles' => ['audit.traces-a-part-sans-donnee-inutile'],
                'a_venir' => 'Étape 9 (RGPD) : durée inscrite au registre des traitements.',
            ],
            'T34.3' => [
                'decision' => 'Cinq ans pour l\'audit de la gestion des accès : PILIQI garde déjà cinq ans les entrées d\'audit de la gestion des accès (droits donnés, suspensions, mots de passe redonnés), lisibles par le seul propriétaire, puis les efface.',
                'regles' => ['caisse.conservation-et-effacements'],
                'a_venir' => 'Étape 9 (RGPD) : justification de la durée écrite au registre des traitements.',
            ],
            'T34.5' => [
                'decision' => 'Effacement des invitations d\'un cabinet : PILIQI efface déjà une invitation de cabinet 48 heures après sa fin, ou sept jours après un refus ; le journal d\'audit ne garde que le SIREN, jamais l\'adresse e-mail.',
                'regles' => ['caisse.conservation-et-effacements', 'cabinets.invitation-d-un-siren'],
            ],
            'T34.6' => [
                'decision' => 'Trente jours pour les jetons des demandes répétées : PILIQI garde déjà trente jours les jetons qui évitent un doublon quand une réponse se perd, puis les efface chaque nuit.',
                'regles' => ['demandes-repetees.autres-gestes'],
                'a_venir' => 'Étape 9 (RGPD) : durée inscrite au registre des traitements.',
            ],
            'T34.7' => [
                'decision' => 'Sept jours pour les téléchargements par période : PILIQI garde déjà sept jours le fichier des documents par période, servi au seul compte qui l\'a demandé s\'il a encore le droit de les voir, puis l\'efface ; chaque téléchargement reste au journal d\'audit.',
                'regles' => ['caisse.conservation-et-effacements', 'telechargement.calendrier-types-zip-et-csv'],
            ],
            'T35.4' => [
                'decision' => 'Conservation des données du magasin de démonstration : Les tickets, avoirs et clôtures d\'entraînement de la démonstration sont des données de caisse : PILIQI les sécurise, les marque et les garde dix ans comme les autres, même pour une inscription jamais validée.',
                'a_venir' => 'Lot DEMO-COPIE-2 : remplacée en partie par la décision de l\'éditeur du 15/11/2026 en soirée, reprise le 16/11/2026 vers 10 h (Q2, cahier DEMO-COPIE) : le magasin de démonstration du compte réel est retiré ; que la loi exige de garder les données du mode école tient : avant toute suppression d\'une copie, l\'archive signée de sa caisse se garde six ans (C.18) ; étape 3 pour la notice et l\'attestation.',
            ],
            'T98' => [
                'decision' => 'Commune d\'un établissement en diffusion partielle : PILIQI situe déjà le magasin d\'après le code commune donné par l\'INSEE, même en diffusion partielle ; sans commune, il refuse l\'établissement, sans jamais deviner le territoire, et vous décidez.',
                'regles' => ['verification.controle-sirene-et-territoire'],
                'a_venir' => 'Étape 15 (mise en production) : API réelle de l\'INSEE branchée ; l\'implémentation factice suit déjà la même règle.',
            ],
            'T100.1' => [
                'decision' => 'Contrat de La Poste pour le recommandé en ligne : Le courrier de vérification part par une interface d\'envoi recommandé, factice tant que le contrat avec La Poste n\'est pas signé ; sa page A4 respecte déjà les limites de l\'offre, la transmission de l\'adresse restant à vérifier.',
                'regles' => ['verification.courrier-recommande', 'outillage.fournisseurs-externes-derriere-une-interface'],
                'a_venir' => 'Étape 15 (mise en production) : implémentation réelle de l\'envoi recommandé, après le contrat de l\'éditeur avec La Poste (T100.2, T100.3) ; la transmission de l\'adresse y reste à vérifier.',
            ],
            'T101.1' => [
                'decision' => 'Accès automatique à l\'annuaire de l\'Ordre : Faute d\'accès officiel à l\'annuaire de l\'Ordre, PILIQI fait déjà vérifier l\'inscription d\'un cabinet par la procédure de l\'éditeur, inscrite au journal d\'audit, jamais par un robot ; un accès officiel pourra se brancher plus tard.',
                'regles' => ['cabinets.inscription-et-verification'],
            ],
            'T101.2' => [
                'decision' => 'Vérification à la main de l\'inscription à l\'Ordre : Vous vérifiez un cabinet en trois temps : sa fiche dans l\'annuaire de l\'Ordre, la comparaison avec le répertoire Sirene et le registre national, au besoin une confirmation écrite du conseil régional ; preuve au journal d\'audit.',
                'regles' => ['cabinets.inscription-et-verification'],
            ],
            'T2.9-comptable' => [
                'decision' => 'Catégorie des ventes à distance déclarées à l\'OSS : Quand le guichet OSS existera, une vente à distance à un particulier de l\'Union se déclarera en TNT1, hors taxe, au taux 0, la TVA étrangère restant à part pour l\'OSS.',
                'a_venir' => 'Lot du guichet OSS, après l\'étape 2 : aujourd\'hui PILIQI n\'a pas de guichet OSS.',
            ],
            'T2.9-prestataire' => [
                'decision' => 'Ventes à distance sous le guichet OSS : Au-delà du seuil européen de 10 000 €, une vente à distance à un particulier de l\'Union se déclarera en TNT1, hors taxe, taux 0 ; la TVA étrangère passera par le guichet OSS.',
                'a_venir' => 'Lot du guichet OSS, après l\'étape 2 : aujourd\'hui PILIQI n\'a pas de guichet OSS.',
            ],
            'T6.3' => [
                'decision' => 'Assurance ou banque étrangère sans TVA : Une assurance ou une opération bancaire exonérée achetée à l\'étranger ne portera aucune TVA, ni autoliquidée ni déductible : c\'est une charge pour son total ; PILIQI rappellera seulement la taxe sur les conventions d\'assurance.',
                'a_venir' => 'Chaîne TVA, lot M5c (étape 1).',
            ],
            'T7.1' => [
                'decision' => 'TVA d\'un export emporté par le client : Un client qui emporte les biens hors de France sera facturé avec la TVA française ; à la preuve de sortie, un avoir sans retour en stock et une facture exonérée suivront, l\'écart restant son crédit.',
                'a_venir' => 'Chaîne TVA, lot M9 (après l\'étape 2).',
            ],
            'T7.2' => [
                'decision' => 'Conditions d\'exonération d\'un export emporté par le client : La facture exonérée ne s\'émettra qu\'avec ses preuves : hors de l\'Union, la déclaration d\'export certifiée ; dans l\'Union, un n° de TVA valide, la déclaration du client et deux preuves de tiers indépendants.',
                'a_venir' => 'Chaîne TVA, lot M9 (après l\'étape 2).',
            ],
            'T7.3' => [
                'decision' => 'Export emporté : documents transmis à l\'e-reporting : Chaque document de l\'export emporté sera transmis une fois : facture taxée, avoir, puis facture exonérée ; pour un particulier, l\'avoir et la vente exonérée iront en TNT1 au taux 0.',
                'a_venir' => 'Chaîne TVA, lot M9 (après l\'étape 2).',
            ],
            'T8.1' => [
                'decision' => 'Coût du stock d\'une société en franchise : Dans une société en franchise, toute TVA payée sur un achat, française ou étrangère, entrera dans le coût du stock, faute de pouvoir la déduire.',
                'a_venir' => 'Chaîne TVA, lot M7 (étape 1) : aujourd\'hui le coût du stock d\'une société en franchise est hors taxe, ce que ce lot corrige.',
            ],
            'T8.2' => [
                'decision' => 'Franchise : achats dans l\'Union au-delà du seuil : Au-delà de 10 000 € HT d\'achats de biens dans l\'Union par an, tous magasins réunis, la société en franchise déclarera la TVA française de ces achats, sans la déduire, ajoutée au coût.',
                'a_venir' => 'Chaîne TVA : refus au lot M5c (étape 1), calcul au lot M9 (après l\'étape 2).',
            ],
            'T8.3' => [
                'decision' => 'Franchise : option pour taxer les achats dans l\'Union : Une société en franchise pourra noter son option pour taxer ses achats dans l\'Union, datée, valable l\'année en cours et les deux suivantes ; PILIQI taxera alors ces achats même sous le seuil, sans déduction.',
                'a_venir' => 'Chaîne TVA, lot M9 (après l\'étape 2).',
            ],
            'T8.4' => [
                'decision' => 'Franchise : achats dans l\'Union et e-reporting : Une société en franchise déclarera tous les deux mois ses achats dans l\'Union taxables en France (au-delà du seuil, sur option ou en opération triangulaire) ; les autres ne se déclarent pas.',
                'a_venir' => 'Chaîne TVA, lot M9 (après l\'étape 2).',
            ],
            'T8.5' => [
                'decision' => 'Franchise : TVA à l\'importation : Pour une société en franchise, la TVA d\'importation se déclarera sur la déclaration de TVA, sans déduction, et s\'ajoutera au coût du stock avec les droits de douane ; hors e-reporting.',
                'a_venir' => 'Chaîne TVA : refus au lot M5c (étape 1), calcul au lot M9 (après l\'étape 2).',
            ],
            'T8.8' => [
                'decision' => 'Franchise : services vendus à un professionnel étranger : Une société en franchise pourra facturer un service à un professionnel étranger sans mention de franchise : « Autoliquidation » et deux n° de TVA dans l\'Union, aucune TVA française ailleurs.',
                'a_venir' => 'Chaîne TVA, lot M4 (étape 1).',
            ],
            'T8.9' => [
                'decision' => 'Franchise : service acheté à l\'étranger : Une société en franchise qui achète un service à l\'étranger doit la TVA française, sans jamais la déduire : PILIQI la calculera ainsi, comme une charge.',
                'a_venir' => 'Chaîne TVA, lots M3 et M5 (étape 1).',
            ],
            'T18.1' => [
                'decision' => 'Service immatériel vendu à un particulier hors Union : Un service immatériel (conseil, licence, publicité…) pour un particulier domicilié hors de l\'Union se vendra sans TVA française, avec « TVA non applicable, art. 259 B du CGI », preuve du domicile notée.',
                'a_venir' => 'Chaîne TVA, lot M9 (après l\'étape 2).',
            ],
            'T18.2' => [
                'decision' => 'Marqueur « service immatériel » sur les services : La fiche d\'un service portera si besoin sa catégorie de service immatériel, choisie dans une liste fermée, chaque changement au journal d\'audit ; seul un service marqué se vendra sans TVA française à un particulier hors Union.',
                'a_venir' => 'Chaîne TVA, lot M9 (après l\'étape 2).',
            ],
            'T22.1' => [
                'decision' => 'TVA étrangère facturée par erreur par un fournisseur : Une facture d\'un fournisseur de l\'Union portant sa TVA par erreur se validera : TVA étrangère notée à part, TVA française calculée et déduite, facture dans la liste « TVA étrangère à régulariser »',
                'a_venir' => 'Chaîne TVA, lots M5e et M6 (étape 1).',
            ],
            'T22.2' => [
                'decision' => 'Récupération de la TVA étrangère facturée à tort : La TVA étrangère facturée à tort se réclamera au fournisseur, demande et réponse jointes à l\'achat ; l\'achat quittera la liste une fois la facture rectifiée, la TVA remboursée ou notée perdue, alors une charge.',
                'a_venir' => 'Chaîne TVA, lots M5e et M6 (étape 1) ; charge à l\'étape 5 (comptabilité).',
            ],
            'T22.3' => [
                'decision' => 'Fournisseur de l\'Union en franchise : TVA due : Un achat à un fournisseur de l\'Union en franchise ou non assujetti ne porte aucune TVA ; à un professionnel ordinaire sans n° affiché, la TVA s\'autoliquide et se déduit ; la saisie choisit le cas.',
                'a_venir' => 'Chaîne TVA, lot M5e (étape 1).',
            ],
            'T22.4' => [
                'decision' => 'Fournisseur de l\'Union en franchise : e-reporting : Un achat à un fournisseur de l\'Union en franchise ou non assujetti ne se déclarera pas à l\'e-reporting ; celui d\'un professionnel ordinaire sans n° affiché se déclarera comme un achat dans l\'Union.',
                'a_venir' => 'Chaîne TVA, lot M5e (étape 1), puis envoi à l\'étape 2 (intégration SUPER PDP).',
            ],
            'T24.1' => [
                'decision' => 'Preuve d\'un transport d\'importation facturé à 0 % : Pour un transport d\'importation facturé à 0 %, PILIQI rattachera la facture du transporteur à l\'importation, avec la déclaration en douane qui compte ce transport et l\'attestation remise au transporteur.',
                'a_venir' => 'Chaîne TVA, lot M7 (étape 1).',
            ],
            'T24.2' => [
                'decision' => 'Transport à 0 % non compté par la douane : Si le transporteur facture à 0 % et que la déclaration en douane ne compte aucun frais, PILIQI avertira sans bloquer et conseillera une facture du transporteur avec TVA française, ou la rectification de la déclaration.',
                'a_venir' => 'Chaîne TVA, lot M7 (étape 1).',
            ],
            'T66.1' => [
                'decision' => 'Prix payé par un client européen sous l\'OSS : Avec le guichet OSS, un particulier d\'un autre pays de l\'Union paiera le même prix TTC ; PILIQI en tirera le HT et la TVA au taux de son pays.',
                'a_venir' => 'Chaîne TVA, lot M9 (après l\'étape 2).',
            ],
            'T66.2' => [
                'decision' => 'Expéditions d\'un magasin d\'outre-mer hors de son département : Un magasin des DOM pourra expédier hors de son département en exportation exonérée, preuve de sortie gardée, sauf vente à distance à un particulier de métropole, refusée ; Guadeloupe-Martinique : comme sur place.',
                'regles' => ['hors.antilles-un-seul-territoire'],
                'a_venir' => 'Chaîne TVA, lot M9 (après l\'étape 2) : expédition d\'un magasin des DOM hors de son département en exportation exonérée, preuve de sortie gardée, et refus de la vente à distance à un particulier de métropole ; la part Guadeloupe-Martinique est faite (vente comme sur place, au taux du magasin).',
            ],
            'P41.1' => [
                'decision' => 'Importation par un magasin d\'outre-mer : L\'importation d\'un magasin des DOM se saisira à la main avec sa TVA au taux du département, autoliquidée et déduite comme en métropole, octroi de mer compris dans la base.',
                'a_venir' => 'Chaîne TVA, lot M5e (étape 1) ; état de TVA à l\'étape 5 (comptabilité).',
            ],
            'P41.2' => [
                'decision' => 'Marchandises de métropole reçues outre-mer : Un magasin des DOM qui reçoit des marchandises de métropole saisira la facture sans TVA et, à part, la TVA d\'importation du département, autoliquidée et déduite.',
                'a_venir' => 'Chaîne TVA, lot M5e (étape 1).',
            ],
            'P41.3' => [
                'decision' => 'Octroi de mer dans le coût du stock : L\'octroi de mer payé à l\'importation entrera dans le coût des articles, réparti au prorata de leur HT net ; seul un fabricant au-delà du seuil peut le déduire, cas que PILIQI rappelle sans le gérer.',
                'a_venir' => 'Chaîne TVA, lots M5c et M7 (étape 1).',
            ],
            'P41.4' => [
                'decision' => 'Échanges entre la Guadeloupe et la Martinique : Entre la Guadeloupe et la Martinique, les ventes se feront comme sur place, au taux du magasin (8,5 % ou 2,1 %), sans export ni import.',
                'regles' => ['hors.antilles-un-seul-territoire'],
                'a_venir' => 'Chaîne TVA, lot M9 (après l\'étape 2) : la part des achats, sans importation entre la Guadeloupe et la Martinique ; la part des ventes est faite (livraison vers un DOM et export refusés entre ces deux départements, la vente restant en « Vente en France » au taux du magasin).',
            ],
            'P47' => [
                'decision' => 'Date de la vérification VIES d\'une livraison intracommunautaire : PILIQI permettra de joindre à la facture une consultation VIES datée d\'avant le départ des biens, et la demandera quand la livraison précède la facture, en plus de celle du jour d\'émission.',
                'a_venir' => 'Étape 1, lot VIES avant le départ des biens, après le lot MAT-PRO : aujourd\'hui seule la consultation du jour de l\'émission est retenue.',
            ],
            'T19' => [
                'decision' => 'Documents émis après la fin de la franchise : À la sortie de franchise, PILIQI listera par magasin les documents émis sans TVA depuis le dépassement : avoir et nouvelle facture pour un client professionnel, TVA comprise dans le prix déclarée pour un particulier.',
                'a_venir' => 'Chaîne TVA, lot M5a (étape 1).',
            ],
            'P14.1' => [
                'decision' => 'Mention « à capital variable » sur les factures : PILIQI imprimera « à capital variable » dès que la case est cochée, même sans montant, et n\'exigera plus le capital d\'une société à capital variable.',
                'a_venir' => 'Étape 1, lot des mentions d\'identité, après le lot MAT-PRO (CLAUDE.md, « Documents de vente » et « Société et établissements », à réécrire avec lui).',
            ],
            'P14.3' => [
                'decision' => 'Formes de société qui doivent imprimer le capital : PILIQI n\'exigera le capital que des SARL, EURL, SA, SAS, SASU, SCA et SE, hors capital variable ; pour une SNC ou une SCS, il l\'imprimera seulement s\'il est saisi.',
                'a_venir' => 'Étape 1, lot des mentions d\'identité, après le lot MAT-PRO (CLAUDE.md, « Documents de vente » et « Société et établissements », à réécrire avec lui).',
            ],
            'P14.4' => [
                'decision' => 'Dénomination d\'un entrepreneur individuel et mention « EI » : La dénomination d\'un entrepreneur individuel devra contenir son nom, prérempli depuis le répertoire Sirene, et PILIQI n\'ajoutera plus « EI » à un nom qui porte « EIRL ».',
                'a_venir' => 'Étape 1, lot des mentions d\'identité, après le lot MAT-PRO (CLAUDE.md, « Documents de vente » et « Société et établissements », à réécrire avec lui).',
            ],
            'P14.7' => [
                'decision' => 'Mentions d\'identité à ajouter dans certains cas : L\'identité de la société aura des cases facultatives (en liquidation, locataire-gérant ou gérant-mandataire, EIRL et objet, membre d\'un groupe TVA), imprimées dans le pied quand elles sont remplies.',
                'a_venir' => 'Étape 1, lot des mentions d\'identité, après le lot MAT-PRO (CLAUDE.md, « Documents de vente » et « Société et établissements », à réécrire avec lui).',
            ],
            'P4.1' => [
                'decision' => 'Cession d\'un magasin avec son stock : Avant une cession, PILIQI préviendra que le stock vendu seul se facture avec TVA et permettra cette facture, même depuis un magasin fermé ; céder le magasin entier reste sans TVA.',
                'a_venir' => 'Étape 1, lot de la cession, après le lot MAT-PRO : aujourd\'hui le stock sort sans facture et l\'avis part après la cession.',
            ],
            'P4.2' => [
                'decision' => 'Message au propriétaire à la cession d\'un magasin : Le message viendra avant de confirmer la cession, distinguera la transmission sans TVA de la vente du stock seul à facturer avant, et citera le nouveau code (CIBS) dès le 01/01/2027.',
                'a_venir' => 'Étape 1, lot de la cession, après le lot MAT-PRO : aujourd\'hui le stock sort sans facture et l\'avis part après la cession.',
            ],
            'T36.1' => [
                'decision' => 'Premier mot de passe égal à l\'identifiant : Chaque compte, vendeurs et observateurs compris, devra choisir son mot de passe à la première connexion, ou recevra un mot de passe provisoire tiré au hasard, à usage unique et de courte durée.',
                'a_venir' => 'Étape 1, lot des mots de passe (T36.1 à T36.4), après le lot MAT-PRO, qui réécrit la règle de CLAUDE.md (« Comptes et équipe ») : aujourd\'hui le premier mot de passe est l\'identifiant, 8 caractères suffisent et les plafonds d\'essais sont plus larges.',
            ],
            'T36.2' => [
                'decision' => 'Longueur et composition des mots de passe : Un mot de passe choisi devra compter au moins 12 caractères, ou 8 de trois sortes parmi majuscules, minuscules, chiffres et signes, et ne pas être courant, avec la nouvelle limite des essais.',
                'a_venir' => 'Étape 1, lot des mots de passe (T36.1 à T36.4), après le lot MAT-PRO, qui réécrit la règle de CLAUDE.md (« Comptes et équipe ») : aujourd\'hui le premier mot de passe est l\'identifiant, 8 caractères suffisent et les plafonds d\'essais sont plus larges.',
            ],
            'T36.3' => [
                'decision' => 'Limitation des essais de connexion manqués : Les essais manqués feront toujours attendre sans blocage définitif, mais plus d\'une minute au 5e échec, avec au plus environ 10 essais par heure et 25 par jour par identifiant hors poste connu.',
                'a_venir' => 'Étape 1, lot des mots de passe (T36.1 à T36.4), après le lot MAT-PRO, qui réécrit la règle de CLAUDE.md (« Comptes et équipe ») : aujourd\'hui le premier mot de passe est l\'identifiant, 8 caractères suffisent et les plafonds d\'essais sont plus larges.',
            ],
            'T34.1' => [
                'decision' => 'Conservation dix ans des documents et registres : Documents et registres restent gardés dix ans, même après la résiliation, puis seront effacés ou anonymisés, avec un export proposé avant ; le contrat de sous-traitance réglera cette garde et la restitution.',
                'a_venir' => 'Étape 9 (RGPD) : effacement ou anonymisation des documents et registres au bout de leurs dix ans, avec un export proposé avant.',
            ],
            'T39.1' => [
                'decision' => 'Code NAF 2025 des cabinets d\'expertise comptable : PILIQI acceptera 69.20Y, le code NAF 2025 qui remplace 69.20Z, pour reconnaître un cabinet, et traduira la table des avertissements ; la vérification à l\'Ordre reste nécessaire.',
                'a_venir' => 'Étape 1, lot du code d\'activité NAF 2025, à livrer avant le 5 janvier 2027 : aujourd\'hui seul 69.20Z reconnaît un cabinet.',
            ],
            'T39.2' => [
                'decision' => 'Passage du répertoire Sirene à la NAF 2025 : PILIQI lira les codes d\'activité en NAF 2025 tout en acceptant l\'ancienne nomenclature : 69.20Y pour les cabinets, table des avertissements traduite pour les autres types.',
                'a_venir' => 'Étape 1, lot du code d\'activité NAF 2025, à livrer avant le 5 janvier 2027 : aujourd\'hui seul 69.20Z reconnaît un cabinet.',
            ],
        ],
        'Décision du 15/11/2026 en soirée, confirmée le 16/11/2026 vers 0 h 50, précisée vers 1 h 30 et 1 h 40, reprise vers 10 h : une démonstration par société, copiée d\'une société modèle, sur un site à part (demo-copie/cahier-DEMO-COPIE.md)' => [
            'Q1' => [
                'decision' => 'Un seul lien par société, que le propriétaire tient, donne à son équipe et renouvelle ; 256 bits tirés au hasard, dont le site réel ne garde que l\'empreinte, échangés contre un témoin à la première visite ; 30 jours.',
                'regles' => ['demonstration.lien-renouvelable', 'demonstration.copie-par-societe'],
            ],
            'Q2' => [
                'decision' => 'Le magasin de démonstration du compte réel est retiré (« tu supprime le demo du site reel ») : plus d\'exception « le propriétaire vend dans le magasin de démonstration », plus de comptes d\'entraînement, plus d\'archive finale de ce magasin, plus de JET 100 ni 105 dans une société réelle.',
                'regles' => ['comptes.proprietaire-sans-vente', 'vendeurs.qui-vend', 'comptes.magasin-cede-ou-ferme'],
            ],
            'Q2-copie' => [
                'decision' => 'Une société non validée s\'essaie désormais dans sa copie, sur le site de démonstration.',
                'regles' => ['demonstration.copie-par-societe', 'demonstration.bandeau-vous-etes'],
            ],
            'Q3' => [
                'decision' => 'La copie est supprimée en entier au bout de 30 jours ; « Recommencer à zéro » pendant le mois ; une nouvelle copie sur demande ensuite, une seule à la fois ; l\'archive signée de sa caisse est gardée six ans avant chaque suppression (option (a), D76).',
                'regles' => ['demonstration.trente-jours', 'demonstration.archive-avant-suppression', 'demonstration.mises-a-jour'],
            ],
            'Q4' => [
                'decision' => 'Identité entièrement fictive dans la copie : jamais le nom, le SIREN ni aucune donnée de la vraie société.',
                'regles' => ['demonstration.identite-fictive', 'demonstration.courriels-captes'],
            ],
            'type-unique' => [
                'decision' => 'Vers 1 h 30 et 1 h 40 : chaque société ne voit que la démonstration de son type, copiée de la société modèle de ce type, et aucun texte ne parle des autres types.',
                'regles' => ['demonstration.un-seul-type', 'demonstration.bandeau-vous-etes'],
            ],
            'choix-A' => [
                'decision' => 'Le 16/11/2026 vers 10 h : une base PostgreSQL par société, copiée de la base modèle de son type (CREATE DATABASE … TEMPLATE), sur un site de démonstration séparé, même code ; la nuit, seuls les trois modèles sont refaits.',
                'regles' => ['demonstration.copie-par-societe', 'demonstration.taches-et-place-des-copies'],
            ],
            'C.13-taches-des-copies' => [
                'decision' => 'Les tâches du calendrier des magasins (clôture du jour et caisses personnelles, passage en retard, expiration des devis, relances) tournent dans chaque copie, qui rattrape ses journées dans l\'ordre.',
                'regles' => ['demonstration.taches-et-place-des-copies'],
            ],
            'C.17-ni-adresse-ip-ni-navigateur' => [
                'decision' => 'En mode démonstration, ni l\'adresse IP ni le navigateur ne s\'enregistrent, ni au journal d\'audit, ni au journal des événements, ni dans les sessions.',
                'regles' => ['demonstration.bandeau-vous-etes'],
            ],
            'choix-21' => [
                'decision' => 'Choix 21 du cahier (D76) : le mot « démonstration » du semis du poste devient « semis » (SemisComplet, comptes-du-semis.txt, PILIQI_SEMIS_MOT_DE_PASSE, piliqi.semis_mot_de_passe, DonneesSemeesTest).',
                'regles' => ['hors.donnees-semees'],
            ],
            'choix-23' => [
                'decision' => 'Choix 23 du cahier (D76) : la relation des magasins réels de la société devient magasins(), et le mot « réel » ne sert plus à exclure un magasin.',
                'hors_logiciel' => 'Un nom du code et des textes, sans effet sur une règle : chaque magasin d\'une société est un vrai magasin.',
            ],
            'choix-24-25' => [
                'decision' => 'Choix 24 et 25 du cahier (D76) : DEMO redevient un code de magasin libre, et magasins.siret devient obligatoire.',
                'regles' => ['societe.code-du-magasin', 'societe.magasins-crees-dans-l-espace-de-la-societe'],
            ],
            'choix' => [
                'decision' => 'Les autres choix du cahier (1 à 20, 22, 26 à 34), décisions de Claude (D76), en attendant les réponses de l\'éditeur à demo-copie/questions-editeur.md.',
                'regles' => ['demonstration.copie-par-societe', 'demonstration.domaine-et-temoins', 'demonstration.bandeau-vous-etes', 'demonstration.courriels-captes', 'demonstration.taches-et-place-des-copies', 'demonstration.mises-a-jour'],
            ],
        ],
        'Décision du 22/11/2026 : l\'arrondi du prix de vente a trois formules (arrondi-prix/maquette-arrondi-du-prix-de-vente.html)' => [
            'A1' => [
                'decision' => 'Arrondi du prix de vente : la case « Arrondir le prix de vente » reste un interrupteur, décoché par défaut ; cochée, elle propose « Un prix en 9 » (la formule actuelle), « L\'euro le plus proche » et « Le multiple de 5 € le plus proche » ; le milieu monte pour les deux nouvelles, se juge sur le prix exact (le prix d\'achat au dix-millième × (1 + TVA)), jamais sur le prix déjà arrondi au centime ; un prix qui deviendrait 0 € reste tel quel ; l\'arrondi porte sur le prix de vente TTC.',
                'regles' => ['prix.arrondi-du-prix-de-vente', 'prix.prix-de-vente-arrondi-une-fois'],
            ],
            'A2' => [
                'decision' => 'Page « Prix de vente » : « Essayer le barème » montre le prix avant et après l\'arrondi et le tableau d\'exemples de la formule choisie ; case décochée, une seule valeur, « Prix de vente TTC (sans arrondi) » ; une ligne grise dit quand le prix exact a plus de deux décimales.',
                'regles' => ['prix.arrondi-du-prix-de-vente'],
            ],
        ],
        'Lot TVA27, fin du réel simplifié et crédit de TVA reporté (a-faire-apres-chaine.md, maquette « Message TVA avant PILIQI » du 18/11/2026)' => [
            'TVA27-15-11' => [
                'decision' => 'Le 15/11/2026 vers 14 h 10 à Paris, « il faut pas oublier » : le régime simplifié de TVA disparaît le 1er janvier 2027 (loi n° 2025-127 du 14/02/2025, art. 38) ; PILIQI ne garde que le réel normal mensuel ou trimestriel et la franchise en base, et avertit une société au trimestriel qui dépasse 1 100 000 € de chiffre d\'affaires de l\'année.',
                'regles' => ['tva.regimes-sans-le-simplifie', 'tva.seuil-du-trimestriel'],
            ],
            'TVA27-K2-15-11' => [
                'decision' => 'Le 15/11/2026 vers 15 h 10 à Paris, « mon choix est K2 », puis vers 15 h 35 : le crédit de TVA se reporte sur la période suivante, et la société indique dès son arrivée le crédit de TVA qu\'elle a déjà, même négatif, conseillé vérifié par l\'expert-comptable, chez la société et chez le comptable.',
                'regles' => ['charges.report-du-credit-de-tva', 'charges.credit-de-tva-de-depart', 'produit.lectures-du-credit-de-tva'],
            ],
            'TVA27-DEMONSTRATION-15-11' => [
                'decision' => 'Le 15/11/2026 vers 15 h 45 à Paris : la démonstration n\'est jamais bloquée par les étapes de la TVA ; seule l\'activité réelle l\'est (réécrit par le lot DEMO-COPIE : chaque société modèle a déjà son régime et sa réponse au crédit de départ).',
                'regles' => ['tva.regime-obligatoire', 'charges.credit-de-tva-de-depart'],
            ],
            'TVA27-18-11' => [
                'decision' => 'Le 18/11/2026 : régime obligatoire avant la première vente ; le crédit de TVA ne bloque plus rien ; il se déclare pour un mois (ou un trimestre) de son choix depuis l\'arrivée, la déclaration la plus récente servant de point de départ, tout se calculant à chaque affichage, sans cache ; une société en franchise en base ne voit aucune TVA, pas même zéro ; la maquette « Message TVA avant PILIQI » est approuvée, à appliquer dans TVA27.',
                'regles' => ['tva.regime-obligatoire', 'charges.report-du-credit-de-tva', 'charges.credit-de-tva-de-depart', 'charges.franchise-sans-tva'],
            ],
            'TVA27-D76' => [
                'decision' => 'Décisions de Claude (D76) du lot TVA27 : le régime simplifié retiré sans transition ; le régime obligatoire refusé aussi par la base, avec un message selon le rôle ; l\'arrivée est le jour de la création de la société ; le report ne se montre que sur une TVA qui compte toute la société ; l\'estimation d\'une période se montre dès qu\'elle change son résultat, même par le crédit estimé d\'une période d\'avant, jamais pour la période déclarée ; plusieurs déclarations, aucune effacée, « Modifier » pour le propriétaire, « Confirmer » et « Corriger » pour le comptable ; le seuil vérifié au journal d\'audit, sans aucun montant à l\'écran ; une société membre d\'un assujetti unique n\'a pas de crédit de TVA de départ, le groupe déclarant pour elle (la base le refuse aussi) ; le message du crédit se lit sans son montant pour qui ne voit que la carte de la TVA ; rien de la TVA ne se demande à une société en lecture seule (le régime) ou révoquée ou close (le crédit).',
                'regles' => ['tva.regimes-sans-le-simplifie', 'tva.regime-obligatoire', 'tva.seuil-du-trimestriel', 'charges.report-du-credit-de-tva', 'charges.credit-de-tva-de-depart'],
            ],
            'TVA27-PERIODE-COMMENCEE-AVANT-PILIQI' => [
                'decision' => 'Point ouvert du 18/11/2026 : la période de l\'arrivée, commencée avant PILIQI (la TVA de ses jours d\'avant l\'arrivée a été comptée ailleurs).',
                'a_trancher' => 'Question à l\'éditeur : PILIQI compte-t-il la période de l\'arrivée (la déclaration de cette période, ou d\'une suivante, la remplaçant), ou seulement la première période complète qui suit ? En attendant, PILIQI la compte dès le jour de l\'arrivée, en estimation, et l\'accepte comme période déclarée (CreditsDeTva::premierePeriode(), seul point d\'entrée de la réponse).',
                'regles' => ['charges.report-du-credit-de-tva', 'charges.credit-de-tva-de-depart'],
            ],
        ],
        'Décisions de l\'éditeur du 28/11/2026 (nouvelle-session/historique/DIRECTIVES.md)' => [
            'VERSIONS-28-11' => [
                'decision' => 'Le 28/11/2026 : « tu passe toujours au dernier version sans me demander mais avant passer tu analyse ces comportements » ; chaque paquet passe à sa dernière version, version majeure comprise, sans attendre l\'accord de l\'éditeur, après l\'analyse de ce qui change et la suite complète des tests, et l\'éditeur en est informé dans le compte rendu (CLAUDE.md, « Outillage »).',
                'remplacee' => 'Remplacée le 06/12/2026 (VERSIONS-06-12) : plus aucune mise à jour pendant le développement, sauf à la demande de l\'éditeur ; la mise à jour de la mise en production passe toujours chaque paquet à sa dernière version, après l\'analyse de ce qui change, et teste tout ; ensuite, les paquets restent toujours à jour.',
            ],
            'MODELES-28-11' => [
                'decision' => 'Le 28/11/2026 : « tu utilises le modèle le plus adapté pour chaque tâche ou lot » ; Haiku pour les gestes mécaniques et les maquettes rapides, Sonnet pour le travail courant et les mises à jour de versions, Opus pour les plans, la TVA, l\'argent, la caisse sécurisée, l\'isolation et les points de droit (CLAUDE.md, protocole de rigueur, point 9).',
                'remplacee' => 'Remplacée le 06/12/2026 (TRAVAIL-06-12) : planification, revue indépendante et corrections critiques par Opus 5.5 en effort xhigh, développement, corrections simples et tout le reste par Sonnet 5.5 en effort high ; Haiku ne sert plus, les maquettes préalables sont remplacées par des images des écrans.',
            ],
        ],
        'Décisions de l\'éditeur du 06/12/2026 (conversation, vers 00 h 40 et 01 h 10 à Paris)' => [
            'VERSIONS-06-12' => [
                'decision' => 'Paquets : aucune mise à jour pendant le développement, sauf à la demande de l\'éditeur ; la faille d\'un paquet laisse l\'audit rouge, comme alerte, sans réparation ni blocage ; à la mise en production, tout passe à la dernière version et la CI passe tout ; ensuite, les paquets restent toujours à jour. Remplace D53, 2.1-104 et VERSIONS-28-11.',
                'hors_logiciel' => 'Entretien des dépendances : seul composer install installe les versions de composer.lock pendant le développement ; l\'audit des dépendances de la CI alerte sans bloquer ; la mise à jour de la mise en production se prouve par la suite complète des tests et toute la suite en navigateur.',
            ],
            'CI-UNE-COURSE-06-12' => [
                'decision' => 'La CI tourne une seule fois par envoi (push, jamais pull_request) : le dépôt est privé.',
                'hors_logiciel' => 'Façon de faire tourner la CI, contrôlée par OutilDeQualiteTest (aucun déclencheur pull_request dans tests.yml).',
            ],
            'TRAVAIL-06-12' => [
                'decision' => 'Planification de A à Z, revue indépendante, corrections critiques et relecteurs (TVA et caisse, sécurité de l\'isolation, second contrôle d\'une faille) : Opus 5.5, xhigh ; développement, corrections simples et tout le reste : Sonnet 5.5, high. Claude ne lance aucun test : chaque lot écrit les tests de tous les cas, la CI les passe tous ; Pint et Larastan avant le commit. Pas de maquette : une image de chaque écran, codé une fois l\'image acceptée, et comme elle. Lois fiscales en vigueur cherchées sur Internet, lois à venir appliquées à leur date. Démonstrations seulement à la demande ; Ultracode désactivé. Remplace MODELES-28-11 et METHODE-14-11.',
                'hors_logiciel' => 'Façon de travailler : modèles et efforts des agents, plans, relectures, tests écrits par les lots et passés par la CI, images des écrans, démonstrations sur demande.',
            ],
            'DEMO-CI-06-12' => [
                'decision' => 'La tâche « Bases modèles de la démonstration » de la CI ne tourne qu\'à la main ; le code de la démonstration reste tel quel.',
                'hors_logiciel' => 'Façon de faire tourner la CI : une tâche lancée à la main tant que les démonstrations sont désactivées.',
            ],
            'SEMIS-ARRET-06-12' => [
                'decision' => 'Le semis est arrêté : aucun lot ne crée ni ne met à jour le semis, la tâche « Semis complet » de la CI ne tourne qu\'à la main, et le code du semis reste tel quel ; la vérification de l\'isolation de toute la base reste, tenue à jour par chaque lot qui crée ou change une table.',
                'hors_logiciel' => 'Façon de travailler : le point 6 du protocole de rigueur ne demande plus de semer chaque cas.',
            ],
            'VOIR-EXIGE-06-12' => [
                'decision' => 'Dans un magasin, modifier une fiche de fournisseur exige aussi « Fournisseurs : voir », et créer une facture d\'achat exige aussi « Factures d\'achat : voir » ; rien ne change dans l\'espace de la société, où le propriétaire et l\'administrateur coché « Gérer les fournisseurs de la société » passent par leur propre autorisation, ni dans les écrans des cases.',
                'regles' => ['fiches.modifier-un-fournisseur-exige-de-le-voir', 'achats.creer-une-facture-d-achat-exige-de-la-voir'],
            ],
            'FOURNISSEURS-SOCIETE-06-12' => [
                'decision' => 'Les fournisseurs sont ceux de la société, jamais d\'un magasin : le fournisseur facture la société, qui fait livrer l\'achat à un magasin ; ils se proposent d\'eux-mêmes dans chaque magasin, toute personne autorisée à gérer les fournisseurs dans un magasin crée et modifie la fiche pour toute la société, au journal d\'audit, le SIRET est unique dans la société, et la fiche ne montre dans un magasin que ses propres achats et avoirs fournisseur. La plateforme agréée reste liée à la société, chaque magasin avec son adresse de réception SIREN_SIRET. Produits, stock, coût moyen et prix de vente restent ceux de chaque magasin. Une société sans magasin n\'a aucune fiche de fournisseur, et ses charges nomment leur fournisseur en texte libre.',
                'regles' => ['fiches.fournisseurs-de-la-societe', 'fiches.fournisseur-cree-et-modifie-depuis-un-magasin', 'fiches.page-fournisseurs-de-l-espace-de-la-societe', 'fiches.fournisseur-archive', 'fiches.siret-du-fournisseur-unique-dans-la-societe', 'fiches.fiche-du-fournisseur-dans-un-magasin', 'fiches.page-des-fournisseurs-achats-par-magasin-et-portee', 'fiches.produits-et-stock-restent-ceux-de-chaque-magasin', 'achats.fournisseur-de-la-societe', 'achats.fiche-produit-et-fournisseur-du-dernier-achat', 'charges.fournisseurs-proposes', 'produit.magasins-isoles', 'produit.lectures-des-fournisseurs-de-la-societe', 'protocole.cles-composees', 'protocole.fiche-relue-dans-le-magasin-actif', 'cabinets.fiche-de-fournisseur-dans-un-magasin-ouvert'],
            ],
        ],
    ],
];
