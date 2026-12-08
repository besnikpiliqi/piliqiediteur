# Rapport : état des lieux des tests existants et contrôle C18

Copie : `/tmp/claude-0/s/776445562285/scratchpad/tests-existants/copie` (branche locale `travail-tests-existants`, depuis c3aaca6b). Aucun commit. Aucune commande git qui écrit. Ni `CLAUDE.md` ni `.claude/rules/` ne sont modifiés.

## En bref

- Chaque fichier de `tests/` a son fichier miroir dans `maquette-et-cahier/cahier/7-tests-de-piliqi/tests-existants/`. Il y en a 635, plus `0-index.md`.
- Les 5 626 tests y sont, chacun avec toutes ses assertions. Il y a 22 057 appels écrits dans le code. Développés test par test, cela fait 52 436 assertions.
- Le grep brut ne trouve rien que l'analyse n'explique. L'analyse ne trouve rien que le grep ne voie.
- Sorts : 892 tests « garder », 4 448 « adapter », 8 « remplacer », 278 « retirer ».
- C18 est écrit dans `verifier.py` et testé dans `verifier.test.js`. Les trois contrôles passent.
- Les entrées du module 1 et des tests généraux ne portent presque aucune assertion des tests existants :
  - seuls 2 tests sur 1 255 y sont portés en entier ;
  - 9 883 assertions sont à écrire ;
  - 264 entrées sont à créer.
  - La liste complète est dans `/tmp/claude-0/s/776445562285/scratchpad/tests-existants/assertions-manquantes.md`.
- Il reste deux contradictions à trancher par l'éditeur : le semis, et la « société sans établissement » des données de départ du module 1.

## Fichiers modifiés ou créés dans la copie

- `maquette-et-cahier/cahier/7-tests-de-piliqi/tests-existants/` : nouveau dossier, avec `0-index.md` et 635 fichiers miroirs (environ 14 Mo).
- `maquette-et-cahier/maquette/outils/verifier.py` : C18 ajouté. `verifier()` le lance après C16. La docstring dit « C0 à C16 et C18 ». Les mentions « C0 à C16 » ailleurs sont inchangées.
- `maquette-et-cahier/maquette/tests/base/verifier.test.js` : un test C18 ajouté.
- `maquette-et-cahier/cahier/7-tests-de-piliqi/0-lire-ce-cahier.md` :
  - une ligne `tests-existants/` dans le tableau des fichiers ;
  - un paragraphe sur la reprise des tests existants par chaque module ;
  - une section « Le contrôle C18 ».
- `maquette-et-cahier/cahier/7-tests-de-piliqi/registre.md` : un paragraphe dans la partie qui décrit le format. Les lignes du registre sont inchangées.
- `build.py` réécrit `maquette/piliqi-demo.html` à chaque contrôle demandé. Git ne le voit pas changé.
- Rien d'autre n'est modifié : ni `cahier/2`, `5`, `6`, `8`, ni `module-01-socle.md`, ni `tests-generaux.md`, ni un autre code de la maquette. `git status` ne montre que les quatre fichiers modifiés et le dossier nouveau.

Les scripts et les journaux sont hors de la copie, dans `/tmp/claude-0/s/776445562285/scratchpad/tests-existants/` :
- `scripts/analyse.py` : l'analyseur ;
- `scripts/etat.py` : le développement des aides ;
- `scripts/preuve.py` : le rapprochement avec le grep ;
- `scripts/traits.py` : les données, les gestes et les codes ;
- `scripts/decisions.py` : les sorts, les modules et les exceptions lues à la main ;
- `scripts/candidats.py`, `scripts/generer.py`, `scripts/index.py` et `scripts/annexe.py` ;
- `scripts/rapport.py` : ce rapport, refait depuis `rapport-modele.md` avec les nombres à jour ;
- les journaux `build.log`, `verifier.log`, `registre.log` et `node.log`.

## Format d'une entrée

Chaque fichier miroir commence par son titre « # `tests/…` ». Viennent ensuite le sort du fichier, son ou ses modules, son objet et ses tests.

Pour chaque test, l'entrée donne :
- son nom exact : « ## `test_…` » pour une méthode PHPUnit, « ## « … » » pour un test Pest ;
- sa ligne ;
- son sort ;
- son module ;
- sa clé ;
- ses données de départ (fabriques, états, horloge, comptes) ;
- son geste ;
- ce qui change (codes A1 à A12), ou, s'il est retiré, la raison, la règle et ce que l'assertion devient ;
- toutes ses assertions, dans l'ordre, telles qu'écrites, chacune avec la chaîne des aides qui la porte (« ⟵ via »).

Une classe de base, une aide, une fixture ou un outil a un sort et aucune entrée de test.

## Totaux

- Fichiers de `tests/` : 635, dont 600 en PHP et 557 avec des tests.
  - Sorts des fichiers : garder 125, adapter 453, remplacer 2, retirer 55.
- Tests : 5 626, dont 5 269 méthodes PHPUnit et 357 tests Pest.
- Assertions :
  - 22 057 appels dans le code ;
  - 52 436 une fois développées test par test. Chaque test reçoit celles de ses aides, de son `setUp`, de son `tearDown` et de ses jeux de données.

### Par sort

| Sort | Tests | Assertions |
|---|---:|---:|
| garder | 892 | 5 013 |
| adapter | 4 448 | 44 394 |
| remplacer | 8 | 34 |
| retirer | 278 | 2 995 |

### Par module

| Module | garder | adapter | remplacer | retirer | Tests | Assertions |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 141 | 772 | 0 | 3 | 916 | 7 763 |
| 2 | 62 | 112 | 0 | 0 | 174 | 1 649 |
| 3 | 11 | 52 | 0 | 0 | 63 | 584 |
| 4 | 11 | 297 | 0 | 2 | 310 | 2 910 |
| 5 | 68 | 512 | 0 | 0 | 580 | 4 995 |
| 6 | 178 | 1 157 | 0 | 0 | 1 335 | 9 418 |
| 7 | 8 | 423 | 0 | 0 | 431 | 4 343 |
| 9 | 0 | 70 | 0 | 0 | 70 | 527 |
| 10 | 12 | 145 | 0 | 0 | 157 | 2 491 |
| 11 | 81 | 255 | 0 | 0 | 336 | 4 331 |
| 13 | 73 | 146 | 0 | 5 | 224 | 2 427 |
| 14 | 11 | 213 | 0 | 35 | 259 | 3 149 |
| 15 | 0 | 11 | 0 | 0 | 11 | 91 |
| 19 | 19 | 166 | 0 | 233 | 418 | 5 189 |
| tests généraux | 217 | 117 | 8 | 0 | 342 | 2 569 |
| **Total** | 892 | 4 448 | 8 | 278 | **5 626** | **52 436** |

Aucun test existant ne revient aux modules 8, 12, 16, 17 et 18. Le tableau par dossier de tests est dans `0-index.md`.

### Codes d'adaptation (nombre de tests)

- A1 3 964 : « magasin » devient « établissement ».
- A2 1 870 : l'écran est refait comme celui de la maquette.
- A3 261 : un refus de page devient `page.introuvable` ou `page.pas_ouverte`.
- A4 521 : « collaborateur » devient « membre du cabinet ».
- A5 263 : le type d'activité devient le type de la société et les activités de chaque établissement.
- A6 30 : « Je vends moi-même ici ».
- A7 7 : le cabinet a ses établissements.
- A8 123 : le cabinet reste hors des établissements de son client.
- A9 11 : la part qui touche au site de démonstration sort.
- A10 77 : le message devient celui du catalogue de la maquette (module 1).
- A11 39 : ce que le test permet au cabinet chez son client, hors des huit cases, devient refusé.
- A12 3 : la part qui touche à une société sans établissement sort.

Les textes longs et leurs règles sont dans `0-index.md`.

### Les 8 tests « remplacer »

Ce sont les 8 tests de `tests/Unit/MatriceDesDecisionsTest.php`. La matrice des décisions est remplacée par le registre de `cahier/7` et C16. Ils citent les entrées `tests/Unit/Qualite/CahierDesTestsTest` · `test_chaque_test_a_son_entree_dans_le_cahier` et `test_chaque_entree_d_un_lot_fait_est_ecrite`.

## La preuve que l'extraction n'a rien perdu

Les tests relevés sont exactement ceux que lit C18. Le générateur refuse d'écrire si les deux listes diffèrent.

Le grep est lancé ainsi :

~~~~~
grep -rboE 'assert[A-Z][A-Za-z]*\(|expect[A-Za-z]*\(|->fail\(|::fail\(|->throws\(|AssertionFailedError\(|ExpectationFailedException\(|shouldReceive\(|shouldNotReceive\(|shouldHaveReceived\(|shouldNotHaveReceived\(|markTestSkipped\(|markTestIncomplete\(' tests --include=*.php
~~~~~

Il trouve 22 155 appels, et chacun est expliqué :

| Ce que le grep trouve | Appels |
|---|---:|
| assertion relevée par l'analyse | 22 057 |
| déclaration d'une aide (`function assert…`) | 81 |
| fin d'un autre nom (`UnexpectedResponseException(`) | 10 |
| commentaire | 4 |
| texte entre guillemets | 3 |
| **Total** | **22 155** |

- Aucun appel du grep n'est inexpliqué.
- L'analyse ne relève aucune assertion que le grep ne voie pas : 0.
- Chacun des 22 057 appels est dans un test, une aide atteinte, un crochet ou un jeu de données.
  - Aucun appel n'est hors d'une fonction.
  - Aucune aide qui contient des assertions n'est sans test qui l'atteigne : 0.
- Ce que l'analyse relève :
  - `assert…`, `expect(…)->…`, `->assert…` et `$this->expectException…` ;
  - `fail(…)`, `markTestSkipped` et `markTestIncomplete` ;
  - `shouldReceive` et ses pareils de Mockery ;
  - `->throws(…)` de Pest ;
  - `throw new AssertionFailedError(…)`.
- Vérifications à la main :
  - `GesteCommenceAvantLaFermetureTest` : le jeu de données et les aides appelées par `$this->{$geste}()` sont bien développés ;
  - `TestCase::ouvrirUneSociete()` : ses assertions arrivent dans chaque test qui l'appelle.

## Comment les sorts ont été décidés, et les limites

Les sorts ne viennent pas seulement des noms.

1. Le chemin du fichier donne son module et son sort par défaut : des règles ordonnées, du plus précis au plus général.
2. Le corps de chaque test donne ses codes. Le script y lit les données de départ, les gestes, les assertions, les constantes de classe utilisées et les fournisseurs de données.
3. J'ai lu à la main, puis tranché dans `decisions.py`, les tests de chaque cas douteux :
   - la démonstration ;
   - le cabinet chez son client ;
   - le cabinet sans établissement ;
   - le propriétaire qui vend ;
   - la société sans établissement ;
   - l'inscription du SIREN.

Limites :
- Je n'ai pas relu un à un, à l'œil, les 5 626 tests. Les codes A1 à A5 se posent sur ce que le script trouve dans le corps du test.
- La clé du module 1 et des tests généraux est choisie par une note : les mots du nom, des gestes et des assertions, contre le texte des entrées des fichiers du cahier qui reprennent ce fichier.
  - Sous une note de 3, 264 tests n'ont pas d'entrée qui leur ressemble vraiment. Leur fichier dit « Entrée à créer », avec une clé proposée, et cite l'entrée la plus proche.
  - Même au-dessus de 3, un rapprochement peut être approximatif. Exemple : `tests/Feature/Societe/JournalAuditResourceTest.php` · `test_l_auteur_s_affiche_par_son_nom_au_moment_de_l_operation` (note 5,4) cite l'entrée navigateur `tests/Browser/Audit/JournalDAuditTest` · `test_dans_le_style_de_la_maquette_unique`.
- Une assertion est « portée » par une entrée quand chacun de ses littéraux se lit dans le texte de l'entrée, après normalisation. Une assertion sans littéral ne se prouve pas ainsi : elle est comptée à écrire.

## Les tests « retirer », un par un

Il y en a 278 : R1 233, R2 18, R3 4, R4 15, R5 8.

R4 et R5 viennent d'une relecture à la fin. Plusieurs tests marqués « adapter » vérifiaient un geste que les règles interdisent désormais :
- `cabinets.md` : le cabinet ne voit ni n'écrit les fiches de fournisseurs, les achats, les pièces ou l'inventaire de son client, et ne voit ni ses chiffres clés ni ses graphiques ;
- `societe-et-etablissements.md` : une société naît avec au moins un établissement.

Les tests mêlés, qui vérifient un permis puis un refus, restent « adapter », avec A11 ou A12.

### R1 : 233 tests

- Raison : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions ».
- Règle : `demonstration.md`.
- Ce que l'assertion devient : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).

- `tests/Browser/Demonstration/BalayageDesCopiesTest.php` (module 19, 1) :
  - « chaque compte du bandeau ouvre chaque page et chaque action de sa copie sans erreur » (l. 30)
- `tests/Browser/Demonstration/ContrasteDesPagesDeLaCopieTest.php` (module 19, 2) :
  - « les pages de la copie, le bandeau et son menu ouvert se lisent en clair et en sombre » (l. 46)
  - « la page du lien d’une invitation, dans la copie d’un cabinet, se lit en clair et en sombre » (l. 75)
- `tests/Browser/Demonstration/DansLaCopieTest.php` (module 19, 5) :
  - « le visiteur entre par le lien, choisit la vendeuse, vend à la caisse en son nom, puis passe au propriétaire, qui voit sa caisse ouverte » (l. 88)
  - « la responsable envoie une facture par e-mail, la lit dans « E-mails qui seraient partis » avec sa pièce jointe, puis le client accepte le devis par le lien de son e-mail, sans PDF, et sa confirmation part avec le devis signé » (l. 124)
  - « « E-mails qui seraient partis » se lit par pages de cinquante » (l. 191)
  - « le propriétaire ferme un magasin avec le mot de passe de démonstration, l’expert-comptable déclaré valide une charge, puis « Quitter » retire le témoin » (l. 226)
  - « dans la copie d’un cabinet, le lien d’une invitation ne crée aucune société et « Revenir à la démonstration » ramène au choix des comptes » (l. 287)
- `tests/Browser/Parcours/MaDemonstrationTest.php` (module 19, 6) :
  - « le propriétaire d’une société crée sa démonstration et lit son lien une seule fois » (l. 34)
  - « le propriétaire renouvelle le lien avec son mot de passe, puis remet sa démonstration à zéro » (l. 49)
  - « le propriétaire ouvre sa démonstration par le bouton, dans un nouvel onglet » (l. 71)
  - « le billet du bouton part vers le site de démonstration avec l’origine du site réel » (l. 87)
  - « le propriétaire d’un cabinet crée la démonstration de son cabinet » (l. 111)
  - « un administrateur ne voit pas la carte, et sans adresse confirmée la carte mène au profil » (l. 124)
- `tests/Feature/Demonstration/AdresseConfirmeeTest.php` (module 19, 5) :
  - `test_sans_adresse_confirmee_le_bouton_est_inactif_et_l_action_forgee_est_refusee_sans_rien_envoyer` (l. 52)
  - `test_une_societe_non_validee_et_sans_magasin_demande_sa_copie` (l. 75)
  - `test_la_cloture_la_revocation_et_un_nouveau_proprietaire_suppriment_la_copie` (l. 101)
  - `test_une_societe_suspendue_ou_resiliee_garde_sa_copie_l_ouvre_et_en_renouvelle_le_lien_sans_en_creer_ni_la_remettre_a_zero` (l. 133)
  - `test_une_transmission_de_la_propriete_garde_la_copie_et_le_renouvellement_du_nouveau_proprietaire_coupe_l_ancien` (l. 154)
- `tests/Feature/Demonstration/ArchiveAvantSuppressionTest.php` (module 19, 9) :
  - `test_le_message_supprimer_archive_la_caisse_relit_l_archive_puis_supprime_la_base` (l. 51)
  - `test_la_tache_de_chaque_heure_archive_puis_supprime_la_seule_copie_arrivee_a_sa_fin` (l. 104)
  - `test_recommencer_archive_puis_refait_la_copie_avec_la_meme_reference_le_meme_lien_et_la_meme_fin` (l. 122)
  - `test_recommencer_dit_en_preparation_tant_que_le_travail_attend_son_tour_et_n_en_lance_qu_un` (l. 150)
  - `test_une_archive_qui_echoue_arrete_la_suppression_et_l_etat_publie_le_dit` (l. 166)
  - `test_une_remise_a_zero_dont_l_archive_echoue_garde_sa_base_jusqu_a_ce_que_sa_reprise_l_archive` (l. 189)
  - `test_la_preparation_ne_supprime_jamais_une_base_qui_existait_avant_elle` (l. 239)
  - `test_une_archive_modifiee_ne_se_relit_plus` (l. 256)
  - `test_les_archives_de_six_ans_s_effacent_et_pas_celles_d_avant` (l. 273)
- `tests/Feature/Demonstration/BandeauEtCourrielsHorsDuSiteReelTest.php` (module 19, 3) :
  - `test_le_bandeau_et_le_changement_de_compte_sont_impossibles_au_site_reel` (l. 32)
  - `test_le_site_reel_ne_marque_jamais_ses_fichiers_demonstration` (l. 53)
  - `test_les_tables_de_la_demonstration_sont_absentes_et_son_transport_refuse_d_ecrire` (l. 64)
- `tests/Feature/Demonstration/BandeauVousEtesTest.php` (module 19, 17) :
  - `test_choisissez_qui_vous_etes_montre_les_seuls_comptes_de_la_societe_le_proprietaire_en_premier` (l. 58)
  - `test_la_copie_d_un_cabinet_ne_montre_jamais_un_compte_d_un_client_et_refuse_d_y_passer` (l. 74)
  - `test_un_clic_change_de_compte_sans_mot_de_passe_par_le_vrai_chemin_d_une_connexion` (l. 91)
  - `test_un_compte_forge_retire_ou_suspendu_est_refuse_en_francais` (l. 129)
  - `test_un_compte_suspendu_ne_porte_qu_une_mention_dans_la_page_et_dans_le_menu` (l. 157)
  - `test_aucun_libelle_de_role_du_semis_ne_repete_la_mention_d_etat_de_la_vue` (l. 178)
  - `test_un_compte_cree_dans_la_copie_entre_au_bandeau_a_la_fin_de_son_groupe` (l. 198)
  - `test_sans_temoin_le_bandeau_et_ses_pages_repondent_introuvable_et_quitter_retire_le_temoin` (l. 217)
  - `test_bonjour_dit_le_role_choisi_suivi_de_demonstration_et_la_visite_suivante_rouvre_ce_compte` (l. 237)
  - `test_le_message_de_la_copie_ne_se_montre_qu_une_fois_par_temoin` (l. 266)
  - `test_les_regles_du_vrai_logiciel_tiennent_pour_chaque_compte_choisi` (l. 280)
  - `test_chaque_role_autorise_cree_des_comptes_comme_en_vrai_et_un_role_non_autorise_est_refuse` (l. 317)
  - `test_un_administrateur_autorise_nomme_un_responsable_et_les_roles_non_autorises_sont_refuses` (l. 358)
  - `test_un_collaborateur_cree_dans_la_copie_d_un_cabinet_entre_a_la_fin_du_groupe_du_cabinet` (l. 410)
  - `test_le_bandeau_lit_le_role_actuel_et_commencer_en_tant_que_proprietaire_ouvre_le_nouveau_proprietaire` (l. 436)
  - `test_un_compte_cree_dans_la_copie_n_ouvre_jamais_le_site_reel` (l. 475)
  - `test_ni_adresse_ip_ni_navigateur_ne_s_enregistrent_dans_une_copie` (l. 517)
- `tests/Feature/Demonstration/BasesModelesTest.php` (module 19, 3) :
  - `test_le_modele_commerce_ne_contient_que_maison_ferrand_avec_fort_de_france_et_son_expert_comptable_declare` (l. 49)
  - `test_le_modele_services_ne_contient_que_conseil_vasseur_sans_article_avec_son_expert_comptable_declare` (l. 96)
  - `test_le_modele_cabinet_contient_le_cabinet_martin_et_ses_clients_sans_compte_d_un_client_au_bandeau` (l. 115)
- `tests/Feature/Demonstration/BasesSepareesDuSiteReelTest.php` (module 19, 2) :
  - `test_les_requetes_du_site_reel_ne_vont_qu_a_sa_base` (l. 23)
  - `test_en_production_le_diagnostic_refuse_un_serveur_partage_avec_le_site_de_demonstration` (l. 40)
- `tests/Feature/Demonstration/BasesSepareesTest.php` (module 19, 2) :
  - `test_une_visite_ne_lit_que_le_registre_et_la_base_de_sa_copie` (l. 22)
  - `test_la_base_sentinelle_ne_rend_aucune_ligne` (l. 41)
- `tests/Feature/Demonstration/BilletEtPolitiqueDeContenuTest.php` (module 19, 2) :
  - `test_la_page_du_billet_porte_sa_politique_et_son_formulaire_vers_le_site_de_demonstration` (l. 32)
  - `test_aucune_autre_page_n_elargit_form_action_et_un_refus_ne_montre_que_son_message` (l. 63)
- `tests/Feature/Demonstration/CachesEtVerrousParCopieTest.php` (module 19, 4) :
  - `test_la_meme_cle_de_limite_et_de_verrou_est_independante_dans_deux_copies` (l. 28)
  - `test_chaque_disque_local_est_regle_sous_le_dossier_de_la_copie_et_disparait_avec_elle` (l. 51)
  - `test_ce_qu_une_requete_a_resolu_pour_une_copie_ne_sert_pas_a_la_requete_suivante_d_une_autre` (l. 74)
  - `test_aucun_code_n_ecrit_par_le_dossier_storage_app_hors_d_un_disque` (l. 92)
- `tests/Feature/Demonstration/CartesOuvertesDansLaDemonstrationTest.php` (module 19, 1) :
  - `test_chaque_ecran_de_la_copie_ouvre_toutes_les_cartes_que_le_compte_voit` (l. 28)
- `tests/Feature/Demonstration/ClesDeLaDemonstrationTest.php` (module 19, 4) :
  - `test_une_copie_marque_son_registre_et_son_emetteur_et_entre_en_mode_d_entrainement` (l. 34)
  - `test_le_registre_d_une_copie_ne_se_verifie_pas_avec_une_autre_cle_que_celle_de_la_demonstration` (l. 64)
  - `test_le_module_fiscal_est_en_version_3_0` (l. 86)
  - `test_journal_audit_epingler_la_cle_epingle_l_empreinte_des_cles_une_seule_fois_et_jamais_la_cle` (l. 91)
- `tests/Feature/Demonstration/ConstructionDesModelesTest.php` (module 19, 11) :
  - `test_une_construction_reussie_met_un_modele_ferme_en_service_avec_son_empreinte_et_son_mot_de_passe` (l. 45)
  - `test_une_etape_qui_echoue_garde_l_ancien_modele_en_service_et_supprime_la_base_de_travail` (l. 59)
  - `test_une_construction_sans_qpdf_s_arrete_d_entree_en_disant_quoi_ecrire` (l. 92)
  - `test_un_modele_dont_l_isolation_n_est_pas_a_zero_n_est_jamais_mis_en_service` (l. 125)
  - `test_un_modele_dont_une_chaine_du_journal_d_audit_est_cassee_n_est_jamais_mis_en_service` (l. 152)
  - `test_la_bascule_rend_l_ancien_modele_precedent_puis_supprime_celui_d_avant` (l. 190)
  - `test_la_construction_et_le_nettoyage_ne_sont_planifies_que_sur_le_site_de_demonstration_la_nuit_sur_un_seul_serveur` (l. 214)
  - `test_le_nettoyage_archive_puis_supprime_une_copie_orpheline_et_ne_touche_rien_hors_du_motif_exact` (l. 229)
  - `test_le_nettoyage_refuse_d_agir_quand_le_registre_est_vide_alors_que_des_copies_existent` (l. 259)
  - `test_le_nettoyage_refuse_quand_plus_de_dix_pour_cent_des_copies_vivantes_seraient_supprimees` (l. 274)
  - `test_le_nettoyage_refait_une_copie_perdue_et_supprime_les_bases_de_travail_abandonnees` (l. 292)
- `tests/Feature/Demonstration/CopieDesFichiersDuModeleTest.php` (module 19, 6) :
  - `test_les_fichiers_du_modele_se_recopient_avec_leur_contenu_leurs_droits_et_leurs_sous_dossiers` (l. 42)
  - `test_sans_cp_la_copie_se_fait_en_php_avec_les_memes_fichiers` (l. 68)
  - `test_la_copie_ne_demande_aucun_programme_au_systeme` (l. 84)
  - `test_un_modele_sans_dossier_donne_une_copie_vide` (l. 99)
  - `test_un_lien_symbolique_dans_le_modele_est_refuse_avant_toute_copie` (l. 118)
  - `test_un_dossier_de_modele_qui_est_un_lien_symbolique_est_refuse` (l. 142)
- `tests/Feature/Demonstration/CopieParModeleTest.php` (module 19, 9) :
  - `test_une_copie_se_fait_depuis_le_modele_de_son_type_sous_un_nom_tire_au_hasard_et_le_modele_reste_intact` (l. 35)
  - `test_une_copie_a_les_reglages_de_la_base_que_la_copie_par_template_ne_reprend_pas` (l. 64)
  - `test_une_demande_repetee_ne_cree_qu_une_copie` (l. 88)
  - `test_sans_modele_en_service_la_creation_echoue_sans_laisser_de_base_et_compte_l_essai` (l. 100)
  - `test_le_plafond_met_la_demande_en_attente_et_la_part_reservee_laisse_passer_une_societe_validee` (l. 122)
  - `test_la_place_liberee_par_une_suppression_va_a_la_demande_qui_l_attend_en_premier` (l. 145)
  - `test_une_copie_en_echec_reprend_une_heure_apres_son_dernier_essai` (l. 161)
  - `test_au_dela_de_cinquante_visites_la_plus_ancienne_est_retiree` (l. 183)
  - `test_le_role_des_pages_ne_cree_aucune_base_et_n_ecrit_au_registre_que_les_temoins_les_nonces_et_les_travaux` (l. 198)
- `tests/Feature/Demonstration/CopiesConcurrenceTest.php` (module 19, 6) :
  - `test_une_remise_a_zero_pendant_une_visite_montre_se_prepare_puis_la_copie_refaite` (l. 39)
  - `test_la_suppression_a_trente_jours_pendant_une_requete_ne_montre_jamais_une_erreur` (l. 71)
  - `test_la_migration_d_une_copie_pendant_une_visite_montre_la_mise_a_jour_puis_la_copie_migree` (l. 104)
  - `test_deux_visites_de_deux_copies_en_parallele_ne_voient_jamais_les_lignes_l_une_de_l_autre` (l. 163)
  - `test_le_meme_travail_unique_dans_deux_copies_en_meme_temps_passe_dans_chacune` (l. 194)
  - `test_la_mesure_de_la_place_ne_remet_jamais_prete_une_copie_qu_une_refection_change_en_meme_temps` (l. 222)
- `tests/Feature/Demonstration/CopiesDUnMemeModeleTest.php` (module 19, 2) :
  - `test_deux_copies_du_meme_modele_n_ecrivent_chacune_que_dans_sa_base` (l. 34)
  - `test_la_reconstruction_des_modeles_laisse_chaque_copie_existante_intacte` (l. 50)
- `tests/Feature/Demonstration/CourrielsQuiSeraientPartisTest.php` (module 19, 7) :
  - `test_aucun_transport_reseau_et_chaque_e_mail_s_ecrit_dans_la_societe_d_ou_il_part` (l. 36)
  - `test_tout_compte_de_la_copie_voit_les_e_mails_de_sa_societe_dans_un_cadre_isole` (l. 50)
  - `test_jamais_les_e_mails_d_une_autre_societe_de_la_meme_base_ni_d_une_autre_copie` (l. 84)
  - `test_une_piece_de_plus_de_dix_mo_est_gardee_sans_son_contenu` (l. 109)
  - `test_le_lien_du_mot_de_passe_d_un_expert_comptable_declare_dans_la_copie_parait_sur_la_page` (l. 119)
  - `test_l_invitation_d_un_cabinet_envoyee_hors_de_tout_contexte_et_sans_compte_connecte_s_ecrit_chez_le_cabinet` (l. 149)
  - `test_les_limites_d_envoi_du_reel_decident_dans_chaque_copie` (l. 170)
- `tests/Feature/Demonstration/DemandesDeLaSocieteTest.php` (module 19, 5) :
  - `test_le_proprietaire_d_une_autre_societe_ne_voit_ni_ne_touche_la_demonstration` (l. 45)
  - `test_les_deux_tables_sont_des_donnees_de_la_societe_controlees_par_l_application` (l. 61)
  - `test_une_demande_dont_le_compte_est_d_une_autre_societe_est_signalee_par_la_base` (l. 74)
  - `test_un_message_dont_la_demande_est_d_une_autre_societe_est_signale_par_la_base` (l. 86)
  - `test_la_tache_des_fins_n_ecrit_qu_au_journal_de_la_societe_de_chaque_ligne` (l. 98)
- `tests/Feature/Demonstration/DomainesReservesTest.php` (module 19, 3) :
  - `test_le_domaine_reserve_se_reconnait` (l. 49)
  - `test_en_production_sur_le_site_reel_chaque_saisie_d_une_adresse_d_exemple_est_refusee` (l. 54)
  - `test_en_test_le_semis_se_sert_des_domaines_reserves` (l. 82)
- `tests/Feature/Demonstration/EntreeParLeLienTest.php` (module 19, 12) :
  - `test_la_page_du_lien_porte_sa_politique_de_contenu_stricte_et_charge_un_fichier_du_site` (l. 37)
  - `test_le_lien_pose_un_temoin_de_la_copie_puis_mene_au_choix_du_compte` (l. 53)
  - `test_un_lien_faux_ancien_ou_d_une_copie_supprimee_repond_la_meme_chose` (l. 71)
  - `test_un_lien_faux_attend_la_duree_reglee_et_seul_un_lien_valable_repond_sans_attendre` (l. 88)
  - `test_l_entree_exige_l_origine_du_site_et_se_limite_a_dix_essais_par_minute` (l. 106)
  - `test_un_temoin_valable_d_une_autre_copie_fait_d_abord_demander_laquelle_ouvrir` (l. 124)
  - `test_sans_temoin_rien_ne_repond_hors_des_adresses_d_entree` (l. 139)
  - `test_deux_temoins_de_deux_copies_ne_voient_chacun_que_les_donnees_de_la_leur` (l. 148)
  - `test_une_copie_qui_ne_se_sert_pas_montre_sa_page_d_attente_et_une_copie_finie_dit_qu_elle_est_terminee` (l. 160)
  - `test_un_nom_de_base_hors_du_motif_arrete_la_requete_en_francais_et_parait_dans_l_etat_publie` (l. 177)
  - `test_le_billet_du_bouton_ouvre_la_copie_une_seule_fois_et_depuis_la_seule_page_du_site_reel` (l. 204)
  - `test_les_pages_fermees_menent_au_choix_du_compte_avec_le_temoin_et_aucun_temoin_xsrf_n_est_pose` (l. 225)
- `tests/Feature/Demonstration/EnvoiDuLienTest.php` (module 19, 3) :
  - `test_l_e_mail_part_a_l_adresse_de_connexion_confirmee_sans_l_identifiant_avec_le_repere_et_la_phrase_du_secret` (l. 32)
  - `test_cinq_renouvellements_par_jour_le_sixieme_est_refuse_en_clair` (l. 55)
  - `test_avec_le_transport_log_le_lien_est_masque_dans_le_journal` (l. 71)
- `tests/Feature/Demonstration/EtatPublieTest.php` (module 19, 2) :
  - `test_l_etat_publie_est_signe_et_ne_porte_aucune_reference_ni_donnee_d_une_copie` (l. 21)
  - `test_une_file_du_registre_qui_ne_part_plus_parait_dans_l_etat_publie_sans_aucun_e_mail` (l. 54)
- `tests/Feature/Demonstration/FilesDesCopiesTest.php` (module 19, 8) :
  - `test_un_travail_envoye_depuis_une_copie_s_execute_dans_cette_copie_et_celui_d_une_copie_supprimee_est_abandonne` (l. 59)
  - `test_un_travail_envoye_avant_une_refection_n_est_jamais_execute_dans_la_copie_refaite` (l. 87)
  - `test_un_travail_envoye_dans_une_transaction_annulee_ne_part_pas` (l. 118)
  - `test_une_copie_restee_sans_passe_rattrape_ses_journees_dans_l_ordre_puis_s_ouvre` (l. 141)
  - `test_les_taches_des_copies_passent_chaque_heure_la_nuit_comprise` (l. 174)
  - `test_une_copie_passee_depuis_la_passe_de_l_heure_precedente_reste_a_l_heure_et_livewire_n_attend_jamais` (l. 186)
  - `test_les_travaux_echoues_du_registre_se_purgent_a_trente_jours` (l. 208)
  - `test_un_travail_d_une_copie_qui_echoue_dans_le_travailleur_est_garde_au_registre_avec_sa_reference` (l. 221)
- `tests/Feature/Demonstration/JournalDAuditDeLaDemonstrationTest.php` (module 19, 1) :
  - `test_chaque_geste_s_inscrit_en_gestion_des_acces_sans_jamais_le_lien_son_empreinte_ni_la_reference` (l. 29)
- `tests/Feature/Demonstration/LectureDeLEtatTest.php` (module 19, 2) :
  - `test_chaque_probleme_nouveau_du_jour_devient_une_seule_alerte` (l. 37)
  - `test_un_etat_mal_signe_ou_trop_vieux_est_une_alerte` (l. 47)
- `tests/Feature/Demonstration/LienDeLaDemonstrationTest.php` (module 19, 3) :
  - `test_le_lien_a_256_bits_en_base64url_et_la_base_ne_garde_que_son_empreinte` (l. 47)
  - `test_la_carte_rend_le_lien_dans_la_seule_reponse_du_geste_sans_cache_et_jamais_dans_son_instantane` (l. 68)
  - `test_le_travail_de_l_e_mail_est_chiffre_et_ne_laisse_aucune_ligne_apres_son_dernier_echec` (l. 93)
- `tests/Feature/Demonstration/MarquageDesFichiersDeLaCopieTest.php` (module 19, 1) :
  - `test_l_etat_des_charges_le_recapitulatif_et_le_zip_portent_demonstration_sans_valeur` (l. 25)
- `tests/Feature/Demonstration/MessagesSignesTest.php` (module 19, 9) :
  - `test_un_message_creer_signe_par_la_bonne_cle_cree_la_copie_et_repete_n_en_cree_pas_une_seconde` (l. 31)
  - `test_le_lien_et_le_billet_d_une_copie_tout_juste_demandee_menent_a_la_page_d_attente_avant_le_travail_de_creation` (l. 49)
  - `test_le_role_des_pages_n_inscrit_une_copie_que_par_sa_fonction_et_ne_la_change_jamais` (l. 73)
  - `test_un_message_hors_de_ses_bornes_est_refuse_avec_sa_cause_sans_rien_creer` (l. 120)
  - `test_une_signature_fausse_ou_d_une_autre_cle_est_refusee` (l. 130)
  - `test_un_message_rejoue_trop_ancien_ou_venu_du_futur_est_refuse` (l. 144)
  - `test_au_dela_de_trente_refus_dans_la_minute_l_adresse_recoit_429_sans_que_rien_ne_soit_lu` (l. 159)
  - `test_etat_ne_change_rien_et_rend_l_etat_de_la_copie` (l. 179)
  - `test_renouveler_le_lien_retire_l_ancien_lien_et_toutes_les_visites_et_repond_la_generation` (l. 188)
- `tests/Feature/Demonstration/MisesAJourDesCopiesTest.php` (module 19, 6) :
  - `test_refaire_les_copies_garde_la_reference_le_lien_et_la_fin_et_montre_le_message_une_fois` (l. 47)
  - `test_tout_effacer_vide_le_registre_et_les_archives_garde_les_modeles_et_refuse_en_production` (l. 74)
  - `test_migrer_les_copies_migre_chacune_apres_son_archive_et_refait_celle_qui_echoue_sans_toucher_les_autres` (l. 99)
  - `test_une_copie_pas_encore_a_jour_n_est_jamais_servie` (l. 146)
  - `test_une_copie_dont_la_base_a_disparu_est_refaite_a_la_visite_suivante_sans_erreur_technique` (l. 162)
  - `test_une_copie_perdue_ne_demande_sa_refection_qu_une_fois_tant_qu_elle_n_est_pas_finie` (l. 188)
- `tests/Feature/Demonstration/PlaceDesCopiesTest.php` (module 19, 6) :
  - `test_au_dela_de_sa_place_la_copie_passe_en_lecture_seule_juste_sous_la_limite_non` (l. 42)
  - `test_en_lecture_seule_la_consultation_reste_et_chaque_geste_qui_ecrit_est_refuse_en_francais` (l. 63)
  - `test_la_garde_ne_refuse_que_les_gestes_d_une_copie_en_lecture_seule` (l. 91)
  - `test_une_piece_qui_ferait_depasser_la_place_est_refusee_avec_le_meme_message` (l. 122)
  - `test_sous_la_place_libre_minimale_du_disque_aucune_copie_neuve_ne_se_cree_et_l_editeur_est_alerte` (l. 153)
  - `test_une_copie_se_cree_quand_le_dossier_des_copies_et_son_parent_n_existent_pas_encore` (l. 168)
- `tests/Feature/Demonstration/PortesFermeesTest.php` (module 19, 1) :
  - `test_sans_temoin_chaque_route_de_l_application_repond_introuvable` (l. 21)
- `tests/Feature/Demonstration/QuiDemandeTest.php` (module 19, 5) :
  - `test_le_proprietaire_d_une_societe_cree_la_demonstration_de_son_type_sans_choix` (l. 58)
  - `test_la_carte_decrit_la_societe_modele_de_son_type` (l. 76)
  - `test_le_proprietaire_d_un_cabinet_cree_la_demonstration_d_un_cabinet` (l. 88)
  - `test_tout_autre_compte_est_refuse_sans_rien_ecrire_ni_rien_envoyer` (l. 117)
  - `test_la_carte_ne_propose_jamais_de_m_envoyer_le_lien_par_e_mail_et_seul_le_proprietaire_la_voit` (l. 138)
- `tests/Feature/Demonstration/RenouvellementTest.php` (module 19, 2) :
  - `test_le_renouvellement_change_l_empreinte_et_la_generation_sans_changer_la_fin_et_attend_l_accuse` (l. 37)
  - `test_sans_accuse_en_quinze_minutes_l_editeur_est_prevenu_une_fois_et_la_carte_le_dit` (l. 63)
- `tests/Feature/Demonstration/RenvoiDesDemandesTest.php` (module 19, 2) :
  - `test_chaque_demande_en_cours_repart_identique_et_une_demonstration_terminee_non` (l. 36)
  - `test_apres_un_renouvellement_le_creer_renvoye_porte_le_lien_en_cours_jamais_l_ancien` (l. 69)
- `tests/Feature/Demonstration/RepertoireSireneDeLaDemonstrationTest.php` (module 19, 2) :
  - `test_seuls_les_siren_fictifs_du_semis_et_leurs_etablissements_sont_connus` (l. 22)
  - `test_chaque_siren_du_semis_est_connu_du_repertoire_du_site_de_demonstration` (l. 37)
- `tests/Feature/Demonstration/RolesPostgresDeLaDemonstrationTest.php` (module 19, 3) :
  - `test_le_role_des_pages_ne_cree_ni_ne_supprime_aucune_base` (l. 28)
  - `test_l_administration_supprime_une_copie_meme_pendant_qu_une_visite_la_tient_ouverte` (l. 45)
  - `test_les_travaux_de_l_administration_ont_leur_file_a_eux` (l. 58)
- `tests/Feature/Demonstration/SemisSurLeSiteDeDemonstrationTest.php` (module 19, 2) :
  - `test_le_semis_lance_a_la_main_est_refuse_sur_le_site_de_demonstration` (l. 26)
  - `test_semer_les_etats_pose_chaque_etat_du_registre_avec_son_lien_et_une_archive` (l. 31)
- `tests/Feature/Demonstration/SiteDePiliqiTest.php` (module 19, 30) :
  - `test_le_site_reel_est_le_site_par_defaut_et_une_valeur_inconnue_empeche_de_demarrer` (l. 65)
  - `test_une_operation_propre_a_un_site_s_arrete_sur_l_autre` (l. 79)
  - `test_le_site_de_demonstration_demarre_avec_ses_seuls_fournisseurs_factices_meme_en_production` (l. 90)
  - `test_le_site_de_demonstration_refuse_chaque_vrai_fournisseur_sans_le_remplacer` (l. 117)
  - `test_le_site_de_demonstration_refuse_de_demarrer_avec_une_configuration_du_reel` (l. 157)
  - `test_le_site_de_demonstration_refuse_l_hote_smtp_ecrit_dans_l_environnement` (l. 165)
  - `test_le_site_de_demonstration_refuse_une_cle_de_caisse_qui_n_est_pas_epinglee_pour_lui` (l. 180)
  - `test_le_site_de_demonstration_refuse_une_cle_d_audit_dont_l_empreinte_n_est_pas_epinglee` (l. 200)
  - `test_le_site_de_demonstration_refuse_un_serveur_qui_garde_l_application_en_memoire` (l. 219)
  - `test_en_production_le_site_de_demonstration_refuse_l_antivirus_factice` (l. 227)
  - `test_la_base_sentinelle_est_refusee_des_qu_elle_a_une_table` (l. 241)
  - `test_le_site_de_demonstration_refuse_de_lancer_une_commande_sur_une_base_sentinelle_qui_a_une_table` (l. 258)
  - `test_les_commandes_qui_preparent_le_env_demarrent_avant_la_base_sentinelle` (l. 299)
  - `test_en_production_le_site_de_demonstration_exige_le_temoin_host_securise` (l. 317)
  - `test_le_site_reel_refuse_de_demarrer_avec_une_configuration_de_la_demonstration` (l. 348)
  - `test_le_site_reel_refuse_une_cle_de_caisse_ou_d_audit_epinglee_pour_la_demonstration` (l. 355)
  - `test_le_site_reel_s_arrete_devant_une_route_de_la_demonstration` (l. 381)
  - `test_en_production_le_site_reel_exige_le_temoin_host_et_des_hotes_de_confiance_exacts` (l. 392)
  - `test_seules_les_commandes_de_la_construction_du_paquet_demarrent_sans_la_garde` (l. 411)
  - `test_le_nom_de_la_commande_est_le_premier_mot_qui_n_est_pas_une_option` (l. 473)
  - `test_la_commande_qui_epingle_la_cle_d_audit_demarre_avant_qu_elle_le_soit_quelle_que_soit_la_place_de_env` (l. 486)
  - `test_les_commandes_de_la_construction_du_paquet_demarrent_sans_la_garde_avec_des_options_avant_leur_nom` (l. 523)
  - `test_composer_construit_le_paquet_en_production_sans_env` (l. 544)
  - `test_les_hotes_de_confiance_sont_exacts_sans_sous_domaine` (l. 563)
  - `test_la_base_porte_la_marque_du_site_qui_l_a_creee_et_chaque_site_refuse_celle_de_l_autre` (l. 602)
  - `test_la_base_refuse_toute_ecriture_de_sa_marque` (l. 639)
  - `test_le_pied_de_page_dit_la_version_et_le_site_servi` (l. 649)
  - `test_le_site_de_demonstration_ne_s_indexe_pas` (l. 666)
  - `test_le_site_de_demonstration_ne_migre_que_les_copies_les_modeles_et_son_registre` (l. 712)
  - `test_le_site_de_demonstration_arrete_une_commande_du_schema_avant_qu_elle_ne_touche_la_base` (l. 732)
- `tests/Feature/Demonstration/TachesDesSitesDeLaDemonstrationTest.php` (module 19, 1) :
  - `test_le_site_de_demonstration_ne_planifie_que_ses_propres_taches` (l. 19)
- `tests/Feature/Demonstration/TachesDesSitesTest.php` (module 19, 1) :
  - `test_le_site_reel_planifie_exactement_ses_taches_rangees` (l. 20)
- `tests/Feature/Demonstration/TrenteJoursTest.php` (module 19, 2) :
  - `test_la_copie_vit_trente_jours_au_calendrier_de_paris_puis_se_termine_tout_juste` (l. 49)
  - `test_la_validation_de_la_societe_ne_touche_pas_la_copie` (l. 79)
- `tests/Feature/Demonstration/UnSeulTypeTest.php` (module 19, 2) :
  - `test_les_pages_de_chaque_copie_ne_parlent_que_de_son_type` (l. 30)
  - `test_le_lien_d_une_invitation_du_cabinet_ne_nomme_aucun_type_et_n_ouvre_aucune_societe` (l. 73)
- `tests/Feature/Demonstration/UneSeuleCopieConcurrenceTest.php` (module 19, 1) :
  - `test_deux_demandes_au_meme_instant_donnent_une_seule_copie` (l. 31)
- `tests/Feature/Demonstration/UneSeuleCopieTest.php` (module 19, 7) :
  - `test_une_seconde_demande_montre_la_copie_en_cours_sans_second_message` (l. 41)
  - `test_le_meme_jeton_apres_une_reponse_perdue_rend_la_meme_copie_sans_le_lien` (l. 54)
  - `test_la_base_refuse_une_seconde_demonstration_en_cours_pour_la_meme_societe` (l. 70)
  - `test_apres_trois_echecs_a_une_heure_d_ecart_la_copie_se_termine_et_une_nouvelle_demande_est_permise` (l. 81)
  - `test_un_creer_refuse_previent_l_editeur_puis_se_renvoie_une_fois_par_heure_jusqu_au_troisieme_echec` (l. 107)
  - `test_un_envoi_qui_trouve_celui_de_sa_demonstration_en_cours_s_arrete_sans_echec_et_la_tache_reprend_son_message` (l. 138)
  - `test_au_plus_trois_creations_par_heure_depuis_la_meme_adresse_ip_toutes_societes_confondues` (l. 168)
- `tests/Feature/Demonstration/VerificateurDuSiteReelTest.php` (module 19, 2) :
  - `test_le_registre_du_site_reel_ne_porte_jamais_le_marqueur_de_la_demonstration` (l. 24)
  - `test_un_enregistrement_d_une_copie_dans_une_base_reelle_est_signale` (l. 37)
- `tests/Unit/IdentifiantSqlTest.php` (module 19, 2) :
  - `test_un_nom_de_base_ou_de_role_s_ecrit_entre_guillemets_tel_quel` (l. 19)
  - `test_un_nom_qui_porte_un_autre_caractere_est_refuse_sans_etre_echappe` (l. 41)

### R2 : 18 tests

- Raison : le test vérifie qu'un compte d'un cabinet lié, ou l'expert-comptable déclaré, ouvre le panneau d'un établissement de son client : c'est désormais interdit.
- Règle : `cabinets.md`, « Le cabinet hors des établissements de son client (décision du 07/12/2026) ».
- Ce que l'assertion devient : le même compte qui tape l'adresse du panneau d'un établissement de son client reçoit `page.introuvable` (« Page introuvable. », HTTP 404) ; ce qu'il lisait se lit dans le dossier du client, espace du cabinet (« Ventes et achats »), au module 14.

- `tests/Browser/Balayage/BalayageDuMagasinParLeCabinetTest.php` (module 14, 3) :
  - « le propriétaire du cabinet lié ouvre chaque page et chaque action du magasin de son client sans erreur » (l. 24)
  - « le collaborateur du cabinet lié ouvre chaque page et chaque action du magasin de son client sans erreur » (l. 34)
  - « l’expert-comptable déclaré par la société ouvre chaque page et chaque action du magasin sans erreur » (l. 44)
- `tests/Feature/Cabinets/AccesDeLExpertComptableTest.php` (module 14, 6) :
  - `test_l_expert_comptable_ouvre_les_magasins_presents_et_futurs_avec_les_autorisations_declarees` (l. 97)
  - `test_le_tableau_de_bord_dit_expert_comptable_declare_par_la_societe_et_le_nom_du_magasin` (l. 174)
  - `test_chaque_ressource_et_page_du_panneau_app_a_une_reponse_attendue_pour_un_expert_comptable` (l. 249)
  - `test_avec_les_achats_declares_l_expert_comptable_cree_et_valide_une_facture_d_achat_a_son_nom` (l. 350)
  - `test_l_expert_comptable_suit_la_lecture_seule_de_la_societe_et_de_ses_magasins` (l. 366)
  - `test_un_nouveau_magasin_inscrit_les_droits_implicites_des_experts_comptables_ouverts` (l. 448)
- `tests/Feature/Cabinets/AccesDuCollaborateurChezLeClientTest.php` (module 14, 7) :
  - `test_un_collaborateur_ouvre_les_magasins_des_clients_confies_comme_s_il_y_etait_connecte` (l. 56)
  - `test_avec_les_achats_accordes_un_collaborateur_cree_et_valide_une_facture_d_achat_a_son_nom_avec_celui_du_cabinet` (l. 146)
  - `test_un_collaborateur_suit_la_lecture_seule_du_client` (l. 163)
  - `test_le_selecteur_d_un_collaborateur_ne_montre_que_les_magasins_du_client_ouvert` (l. 220)
  - `test_peut_ouvrir_se_lit_sans_contexte_et_dans_le_contexte_d_un_client` (l. 269)
  - `test_un_collaborateur_ouvre_un_magasin_du_client_par_son_url` (l. 282)
  - `test_la_fin_de_session_d_un_collaborateur_s_inscrit_dans_les_magasins_du_client_qu_il_a_ouverts` (l. 292)
- `tests/Feature/Cabinets/PanneauCabinetTest.php` (module 13, 1) :
  - `test_chaque_ressource_et_page_du_panneau_app_a_une_reponse_attendue_pour_un_compte_de_cabinet` (l. 261)
- `tests/Feature/Filament/BienvenueApercuTest.php` (module 14, 1) :
  - `test_un_collaborateur_lit_collaborateur_du_cabinet_et_le_nom_du_magasin` (l. 45)

### R3 : 4 tests

- Raison : le test vérifie qu'un cabinet d'expertise comptable n'a jamais de magasin : un cabinet a désormais ses propres établissements.
- Règle : `CLAUDE.md`, « Produit » (« qui a, comme toute société, au moins un établissement, où il facture ses honoraires ») ; `cabinets.md`.
- Ce que l'assertion devient : un cabinet crée son établissement comme toute société (module 1, `Feature/Tenancy/CreerUnEtablissementTest`, variante du cabinet) ; la base n'a plus de garde qui refuse un établissement dans un cabinet.

- `tests/Feature/Authorization/GardesDesTypesDActiviteTest.php` (module 1, 1) :
  - `test_la_base_refuse_un_magasin_dans_un_cabinet` (l. 126)
- `tests/Feature/Societe/TypeDActiviteTest.php` (module 13, 3) :
  - `test_un_cabinet_n_a_jamais_de_magasin` (l. 328)
  - `test_un_cabinet_ne_configure_que_son_identite_et_ses_collaborateurs_ni_equipe_de_magasin_ni_reglages_fiscaux` (l. 370)
  - `test_les_textes_de_la_verification_ne_parlent_a_un_cabinet_ni_de_magasins_ni_de_demonstration` (l. 422)

### R4 : 15 tests

- Raison : le test vérifie qu'un compte d'un cabinet lié, ou l'expert-comptable déclaré, écrit ou lit dans un établissement de son client ce que la règle lui interdit : une fiche de fournisseur, un achat, une pièce, un inventaire, les fiches des fournisseurs, les chiffres clés ou les graphiques du client.
- Règle : `cabinets.md`, « Le cabinet hors des établissements de son client (décision du 07/12/2026) » : « Ils ne voient ni les fiches des clients, des fournisseurs, des produits ou des services… », « Ils ne saisissent rien dans un établissement (ni vente, ni achat, ni fournisseur, ni inventaire, ni produit, ni réglage), et la base le refuse », « Ni le cabinet lié ni l'expert-comptable déclaré ne voient les chiffres clés ni les graphiques du tableau de bord de leur client ».
- Ce que l'assertion devient : le même geste est refusé : la base refuse l'écriture au nom d'un compte d'un cabinet ou de l'expert-comptable déclaré, et le panneau de l'établissement du client rend `page.introuvable` ; le cabinet ne lit que les pièces des huit cases, dans le dossier du client (« Ventes et achats »), au module 14.
- Les sept tests de concurrence restent retirés : l'écriture du cabinet est refusée avant de commencer, la course ne se monte plus. Leurs refus (« la refuse sans rien écrire ») deviennent le refus simple du module 14.

- `tests/Browser/Parcours/GraphiquesDuTableauDeBordTest.php` (module 14, 6) :
  - « le collaborateur à qui le client est confié ouvre la page de ses graphiques depuis la liste des clients » (l. 122)
  - « l’expert-comptable déclaré ouvre « Tableau de bord de la société » depuis son menu » (l. 134)
  - « le propriétaire du cabinet ouvre les graphiques d’un client depuis sa fiche » (l. 186)
  - « le propriétaire du cabinet compose la page des graphiques d’un client, la retrouve après le rechargement, puis compose celle du panneau d’un magasin du client » (l. 230)
  - « le collaborateur à qui le client est confié compose la page des graphiques du client, la retrouve après le rechargement, puis compose celle du panneau d’un magasin du client » (l. 242)
  - « l’expert-comptable déclaré compose « Tableau de bord de la société », la retrouve après le rechargement, puis compose la grille du panneau de son magasin » (l. 254)
- `tests/Feature/Cabinets/AutorisationsDuCabinetTest.php` (module 14, 1) :
  - `test_le_proprietaire_du_client_retire_des_consultations_et_ajoute_des_autorisations_d_achat_et_de_stock` (l. 88)
- `tests/Feature/Cabinets/CabinetsConcurrenceTest.php` (module 14, 2) :
  - `test_une_fin_de_lien_pendant_la_validation_d_un_achat_par_le_cabinet_passe_avant_ou_apres` (l. 154)
  - `test_suspendre_un_collaborateur_pendant_qu_il_valide_un_achat_chez_un_client` (l. 237)
- `tests/Feature/Cabinets/ExpertsComptablesConcurrenceTest.php` (module 14, 2) :
  - `test_suspendre_un_expert_comptable_pendant_qu_il_valide_un_achat_passe_avant_ou_apres` (l. 485)
  - `test_une_facture_d_achat_validee_par_l_expert_comptable_pendant_le_retrait_de_cette_autorisation_passe_avant_ou_apres` (l. 501)
- `tests/Feature/Cabinets/FournisseursModifiesParUnCabinetConcurrenceTest.php` (module 14, 3) :
  - `test_la_case_retiree_pendant_que_la_modification_attend_la_refuse_sans_rien_ecrire` (l. 130)
  - `test_un_lien_termine_pendant_que_la_modification_attend_la_refuse_sans_rien_ecrire` (l. 158)
  - `test_la_modification_qui_tient_le_compte_passe_avant_le_retrait_de_la_case` (l. 188)
- `tests/Feature/TableauDeBord/QuiVoitLesGraphiquesTest.php` (module 14, 1) :
  - `test_un_cabinet_aux_consultations_par_defaut_voit_la_carte_de_l_ecart_des_prix_d_achat` (l. 175)

### R5 : 8 tests

- Raison : le test part d'une société inscrite sans aucun établissement : cet état n'existe plus.
- Règle : `societe-et-etablissements.md`, « Société et établissements » : « naît avec au moins un établissement (décision du 08/12/2026) » ; module 1, `tests/Feature/Inscription/PremierEtablissementTest` · `test_etablissements_choisis_a_l_inscription` (« au moins un »).
- Ce que l'assertion devient : l'inscription crée le ou les établissements cochés (module 1, `PremierEtablissementTest`) ; aucun écran ni aucune redirection « aucun établissement » ne sert à une société ; le cas réel qui reste, un compte sans établissement actif (tous fermés, ou aucun dans sa portée), est celui des tests « sans établissement actif ».

- `tests/Browser/Parcours/ExpertComptableDeclareTest.php` (module 14, 1) :
  - « la personne de l’expert-comptable d’une société sans magasin arrive sur la page qui le lui dit et s’en déconnecte » (l. 173)
- `tests/Feature/Cabinets/AccepterLInvitationTest.php` (module 13, 1) :
  - `test_l_acceptation_d_une_societe_sans_magasin_ne_verrouille_aucun_registre_et_active_le_lien` (l. 464)
- `tests/Feature/Cabinets/AccesDeLExpertComptableTest.php` (module 14, 1) :
  - `test_l_expert_comptable_d_une_societe_sans_magasin_arrive_sur_une_page_qui_le_lui_dit` (l. 199)
- `tests/Feature/Cabinets/LienDeLExpertComptableTest.php` (module 14, 1) :
  - `test_sans_magasin_le_mot_de_passe_choisi_mene_a_l_accueil_du_panneau_des_magasins` (l. 147)
- `tests/Feature/Contacts/FournisseursDeLEspaceDeLaSocieteTest.php` (module 4, 1) :
  - `test_une_societe_sans_magasin_ne_cree_aucun_fournisseur_depuis_son_espace` (l. 855)
- `tests/Feature/Contacts/FournisseursDeLaSocieteTest.php` (module 4, 1) :
  - `test_une_societe_sans_magasin_n_a_aucun_fournisseur` (l. 425)
- `tests/Feature/Tenancy/AccesAuxPanneauxTest.php` (module 1, 2) :
  - `test_un_proprietaire_sans_magasin_ouvre_app_et_va_a_l_espace_de_sa_societe` (l. 153)
  - `test_un_administrateur_sans_magasin_ouvre_app_et_va_a_l_espace_de_sa_societe` (l. 176)

## Les assertions du module 1 et des tests généraux qui manquent à `cahier/7`

La liste complète est en annexe : `/tmp/claude-0/s/776445562285/scratchpad/tests-existants/assertions-manquantes.md` (14 662 lignes, 1,4 Mo). Pour chaque assertion, elle donne le test existant, l'entrée à compléter ou à créer, et le texte à écrire.

### Les chiffres

- Tests concernés : 1 255 tests du module 1 et des tests généraux, gardés, adaptés ou remplacés. Ils ont 10 310 assertions développées.
- 427 assertions sont portées par l'entrée citée : chacun de leurs littéraux s'y lit.
- 9 883 assertions sont à écrire :
  - 5 209 dont au moins un littéral manque au texte de l'entrée ;
  - 4 674 sans littéral (`assertTrue($ok)`, `assertNull($x)`), que le texte ne permet pas de prouver.
- Elles viennent de 1 253 tests. Seuls 2 tests sur 1 255 sont portés en entier par leur entrée.
- 264 tests n'ont pas d'entrée qui leur ressemble. Leur entrée est à créer, à la clé proposée dans l'annexe et dans leur fichier miroir (« Entrée à créer »).
- Les assertions à écrire se rangent sous 264 entrées citées. Ce nombre est égal, par hasard, à celui des 264 entrées à créer : ce sont deux comptes différents.

### L'annexe

Partie 1 : les 4 458 assertions écrites dans les tests eux-mêmes.
- Elles sont rangées par entrée de `cahier/7`, puis par test existant.
- Pour chaque test, l'annexe donne : sa ligne, son sort, ses codes, l'entrée à compléter ou à créer, chaque assertion (« ce qu'elle vérifie : l'assertion telle qu'écrite ») et les aides dont il reçoit des assertions.

Partie 2 : les 5 425 assertions venues des aides.
- Elles viennent de 136 aides, soit 380 assertions distinctes, chacune écrite une fois.
- Une aide commune (`tests/TestCase.php`, `tests/Browser/Support/`) s'écrit une fois, dans « Données communes » de `tests-generaux.md`. Les plus fréquentes :
  - `TestCase::faireJouerLesGardesDifferees()` : 1 100 fois ;
  - `TestCase::refuserLesEcrituresSansBaseDeTest()` : 1 100 ;
  - `TestCase::ouvrirUneSociete()` : 822 ;
  - `Navigation::attendre()` : 479 ;
  - `Navigation::geste()` : 251 ;
  - `TestCase::codeDuCourrier()` : 140.
- Une aide propre à un fichier de test s'écrit dans l'entrée des tests qui l'appellent.

### Deux exemples

Premier exemple : entrée à compléter `tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_cede_ne_se_rouvre_pas`, depuis `tests/Feature/Societe/MagasinResourceTest.php` · `test_un_magasin_ferme_se_cede_depuis_sa_fiche` (adapter, A1 et A10). Texte à écrire, adapté :
- l'écran dit « l'établissement, déjà fermé, ne se rouvrira plus, et il n'est ni rouvert ni recontrôlé au répertoire Sirene pour être cédé. » ;
- la notification dit « L'établissement Ma Boutique est cédé : la valeur de son stock sorti vous est remise dans vos notifications. » (ou son message du catalogue de la maquette) ;
- le geste « Céder » n'est plus proposé ;
- le motif de fermeture est « Cession ».

Second exemple : « Données communes » de `tests-generaux.md`, aide `TestCase::ouvrirUneSociete()`. Texte à écrire : « le SIREN et le type d'une société existante ne changent jamais » (`assertFalse(… array_key_exists('siren', $options) || array_key_exists('type', $options) …)`).

## Contradictions que je n'ai pas pu trancher par une règle écrite

### 1. Le semis

Les tests concernés :
- `tests/Feature/DatabaseSeederTest.php` ;
- `tests/Feature/SemisCompletTest.php` ;
- `tests/Feature/SemisAchatDUnMoisAVenirTest.php` ;
- `tests/Browser/Parcours/DonneesSemeesTest.php`.

Deux règles s'opposent :
- `CLAUDE.md`, point 6 : « le code du semis reste tel quel ». Aucun lot ne crée ni ne met à jour le semis.
- Le vocabulaire (« magasin » devient « établissement » partout) et la maquette changent les tables que le semis remplit.

Je les ai marqués « adapter » (A1). Leur clé est l'entrée la plus proche des tests généraux (`OrganisationDesTestsTest`). Aucune entrée de `tests-generaux.md` ne reprend ces tests. Ce fichier ne cite le semis que par le point 6 de `CLAUDE.md` et par la tâche « Semis complet » de la CI.

À trancher par l'éditeur : le semis s'adapte-t-il au nouveau PILIQI, ou ses tests sortent-ils de la CI jusqu'à sa reprise ?

### 2. La « société sans établissement »

La règle et le module 1 disent qu'une société naît avec au moins un établissement :
- `societe-et-etablissements.md`, l. 32 (décision du 08/12/2026) ;
- `PremierEtablissementTest` · `test_etablissements_choisis_a_l_inscription` (« au moins un »).

J'en ai tiré R5 : 8 tests partent d'une société inscrite sans établissement et sont retirés.

Mais `module-01-socle.md`, que je ne modifie pas, part encore d'« une société N sans établissement » :
- dans `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_premier_etablissement_principal_et_periode_si_la_societe_est_validee` ;
- dans son test de concurrence du premier établissement.

À trancher : ces données de départ sont-elles un état de base permis (le premier établissement s'écrit dans la transaction de l'inscription), ou ces entrées doivent-elles partir d'une société qui a déjà son établissement ?

Cela commande R5 : si l'éditeur décide qu'une société sans établissement est un état permis, les tests R5 reviennent à « adapter », avec A12.

Ce point ne touche pas les tests « sans établissement actif » :
- `CaissesDeLaSocieteTest`, `ChangementDeRoleTest`, `LimitesDesDroitsTest`, `EnregistrementFiscalPolicyTest`, `JournalEvenementsTest`, `AutorisationsDesMembresTest`, `AccesAuxPanneauxTest::test_sans_aucun_magasin_actif_le_panneau_est_refuse`.
- Ce cas existe toujours : aucun contexte actif, tous les établissements fermés, ou aucun dans la portée. Ces tests restent « adapter ».

### Points tranchés par une règle écrite, signalés pour le coordinateur

- Le cabinet chez son client (R4, A11) est tranché par `cabinets.md` :
  - « Ils ne voient ni les fiches… » ;
  - « Ils ne saisissent rien dans un établissement… et la base le refuse » ;
  - « Ni le cabinet lié ni l'expert-comptable déclaré ne voient les chiffres clés ni les graphiques… ».
  - En conséquence, la modification des fournisseurs par un cabinet, ses autorisations d'achat, de produit et de stock, et ses graphiques chez le client disparaissent. Seuls restent les refus, sans condition de case.
  - Les charges (« voir, ajouter, saisir et valider ») et le téléchargement des documents restent permis : ils ne changent pas.
- L'expert-comptable déclaré lit en lecture seule l'identité et les réglages fiscaux de la société, dans l'espace de la société (`cabinets.md`). Le test qui le vérifie reste « adapter » (A8).
- La phrase de `cabinets.md` sur l'expert-comptable dit encore « son type d'activité ». Les autres règles parlent du type de la société et des activités de chaque établissement. Les tests suivent A5.

## Résultats des contrôles

Les contrôles ont été relancés après la dernière génération.

1. `python3 -B maquette/demo/build.py`, depuis `maquette-et-cahier/`.
   - Code 0, page écrite (3 261 492 octets).
   - `verifier()` lance C0 à C16 et C18. Le build s'arrête au premier échec ; aucun.
   - `python3 maquette/outils/verifier.py` seul : code 0, aucun échec, 20 notes (modules de `cahier/7` encore à écrire).
   - Plus tôt, j'ai vérifié qu'un fichier miroir absent arrête le build sur un message C18.
2. `PYTHONDONTWRITEBYTECODE=1 python3 maquette/outils/registre_cahier7.py controler ../.claude/rules --claude ../CLAUDE.md --cahier cahier`, lancé depuis `maquette-et-cahier/` : ce sont les mêmes chemins que depuis la racine.
   - Code 0, aucun échec.
   - Seulement des notes C16 : les modules 2 à 19 de `cahier/7` ne sont pas encore écrits.
3. `node --test 'tests/base/*.test.js'`, depuis `maquette-et-cahier/maquette/` : 2 786 tests, 2 786 passés, 0 échec.
   - Le test C18 passe sur la copie.
   - Sur un faux `tests/`, chacun de ces cas échoue exactement une fois : test oublié, en double, inexistant, sans sort, sort inconnu, sans module, clé absente, clé d'un autre fichier, clé d'un module non écrit, mauvais numéro de module, titre PHPUnit pour un test Pest, fichier sans état, état sans fichier, mauvais titre, sans sort du fichier.

L'audit des dépendances et les tests de PILIQI n'ont pas été lancés : ce n'était pas demandé, et `CLAUDE.md` l'interdit sur la machine.
