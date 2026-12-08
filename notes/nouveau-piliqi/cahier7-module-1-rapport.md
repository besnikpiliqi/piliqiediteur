# Cahier des tests de PILIQI : `module-01-socle.md` (rapport)

Copie : `/tmp/claude-0/s/776445562285/scratchpad/cahier7/copie`, branche locale `travail-cahier7-module-1` (depuis 7d7df123). Aucun commit, aucune commande git qui écrit.

## 1. Ce qui change dans la copie

`git status --short` dans `copie/maquette-et-cahier` :

```
 M cahier/7-tests-de-piliqi/registre.md
 M cahier/7-tests-de-piliqi/tests-generaux.md
?? cahier/7-tests-de-piliqi/module-01-socle.md
```

- `cahier/7-tests-de-piliqi/module-01-socle.md` : nouveau fichier, 468 entrées, environ 785 Ko. Il contient l'en-tête (deux jeux de données, `JeuDIsolation` pour les tests du serveur et `JeuDesEcransDuModule1` pour les écrans, avec l'horloge au 2027-12-03T09:00:00+01:00), les conventions, puis les entrées au format de `0-lire-ce-cahier.md`.
- `registre.md` : registre aligné sur la table 1.7 à 65 lignes (premier message en cours de travail) pour LP-04, LP-24, LP-48, LP-49, LP-53 et LP-62.
- `tests-generaux.md` : renvoi « `LP-01` à `LP-65` ».
- `maquette/outils/registre_cahier7.py` n'a pas changé : aucune règle n'a changé, donc `completer` n'a pas tourné.
- Le fichier est produit par des scripts de travail rangés hors de la copie, dans `/tmp/claude-0/s/776445562285/scratchpad/cahier7/outils/m01/` (`base.py`, `regles.py`, `comptes.py`, `autorisations.py`, `etablissements.py`, `socle.py`, `ecrans.py`, `entete.md`, `ecrire.py`). Les comptes sont dans `/tmp/claude-0/s/776445562285/scratchpad/cahier7/comptes-module-1.json`.

## 2. Contrôles

- C16, lancé depuis `copie/maquette-et-cahier` avec `PYTHONDONTWRITEBYTECODE=1 python3 maquette/outils/registre_cahier7.py controler /home/user/piliqiediteur/.claude/rules --claude /home/user/piliqiediteur/CLAUDE.md --cahier cahier` :
  - code de sortie 0, aucun échec ;
  - aucune note ne porte sur une clé de `cahier/6` du module 1 ;
  - il reste 18 notes, toutes du type « module-NN-….md n'est pas encore écrit » (modules 2 à 19) ;
  - le journal est dans `/tmp/claude-0/s/776445562285/scratchpad/cahier7/c16.log`.
- `registre_cahier7.py cles --cahier cahier` :
  - code de sortie 0 ;
  - 582 clés dans tout le cahier (468 du module 1 et 114 des tests généraux), aucun doublon (fichier, test).
- Contrôles des scripts de travail :
  - toutes les 275 clés de `cahier/6` attendues sont présentes ;
  - toutes les 227 lignes du registre qui nomment le module 1 sont citées ;
  - un nombre entier dans « Règles protégées » est toujours un numéro du registre, jamais un numéro de ligne de `cahier/6` ;
  - une entrée du groupe `concurrence` est toujours dans un fichier `…ConcurrenceTest`.

## 3. Entrées

**Total** : 468 entrées dans 111 fichiers de test.

**Par sorte** :

| Sorte | Entrées |
|---|---|
| Règle de la base | 158 |
| Clé de la société | 21 |
| Geste ou action | 215 |
| Concurrence | 10 |
| Unitaire | 5 |
| Écran (navigateur) | 59 |

**Par groupe** :

| Groupe | Entrées |
|---|---|
| Aucun | 399 |
| `concurrence` | 10 |
| `navigateurs` | 59 |

**Par lot** :

| Lot | Entrées |
|---|---|
| L01 | 1 |
| L02 | 5 |
| L03 | 47 |
| L04 | 86 |
| L05 | 40 |
| L06 | 18 |
| L07 | 14 |
| L08 | 25 |
| L09 | 6 |
| L10 | 12 |
| L11 | 98 |
| L12 | 91 |
| L16 | 1 |
| L17 | 4 |
| L20 | 1 |
| L21 | 4 |
| L24 | 1 |
| L26 | 1 |
| L27 | 1 |
| L34 | 5 |
| L46 | 1 |
| L47 | 2 |
| L50 | 3 |
| L51 | 1 |

Le fichier du module 1 contient aussi des entrées de lots plus tardifs, parce que le registre range au module 1 la puce qu'elles protègent :

- L09 : inscription, SIREN déjà pris, SIREN figé, premier établissement ;
- L16 : photo d'une facture rangée dans un PDF ;
- L17 : activité gardée par ses documents, alertes de stock ;
- L20 : registre signé ;
- L21 : `sequences_documents` et la numérotation en concurrence ;
- L24 : la transmission de la propriété attend que les caisses soient fermées ;
- L26 : attestations ;
- L27 : relances ;
- L34 : `actions_traitees_de_la_societe` ;
- L46 et L47 : cabinet ;
- L50 : expert-comptable déclaré ;
- L51 : journal du cabinet.

## 4. Clés de `cahier/6` décrites

- **Toutes les clés présentes** : les 275 clés de `cahier/6` qui ne sont pas dans `tests-generaux.md` ont chacune leur entrée (C16 le confirme) :
  - règles de la base de `societes`, `etablissements`, `sirets_etablissements`, `periodes_activite`, `users`, `identifiants`, `affectations`, `autorisations_affectations`, `autorisations_societe`, les deux référentiels, `journal_audit`, `tetes_journal_audit`, `traces_audit`, `notifications`, `actions_traitees`, `actions_traitees_de_la_societe`, `regimes_tva_societe` et `sequences_documents` ;
  - les 21 tests de `ClesDeLaSocieteTest` (une clé de la société, une entrée) ;
  - `VerifierIsolationTest` et les clés relues ;
  - les tests de geste que `cahier/6` nomme.
- **193 entrées nouvelles** : elles ne sont pas dans `cahier/6`. Ce sont des tests de geste, d'écran, de concurrence et des tests unitaires que le registre, les gestes et les écrans demandent. `cahier/6` ne recense que les règles de la base, donc rien n'est à y ajouter. Le sens « clé de `cahier/7` vers ligne de `cahier/6` » n'est pas contrôlé, et il n'a pas à l'être.

## 5. Lignes du registre couvertes

- Les 227 lignes du registre qui nomment `module-01-socle.md` sont toutes citées par au moins une entrée, mot pour mot (C16).
- Alignement LP (premier message en cours de travail) :
  - table 1.7 à 65 lignes ;
  - LP-04, LP-24, LP-48, LP-49 et LP-53 alignées sur le module de chaque lecture ;
  - LP-62 va aux modules 6 et 10 : `module-03` est remplacé par `module-06 ; module-10` ;
  - la colonne des lots n'a pas changé.
- Modules gardés en plus, parce que la puce couvre plus que la lecture (consigne « garde les deux modules et dis-le ») :

  | Puce | Module de la lecture | Module gardé en plus | Pourquoi |
  |---|---|---|---|
  | LP-04 | 14 | module-11 | La puce couvre aussi des gestes. |
  | LP-24 | 19 | module-11 | La puce couvre aussi des gestes. |
  | LP-48 | 13 | module-15 | Échanges et « Mon cabinet ». |
  | LP-49 | 13 | 16, 17 et 18 | Production comptable et autres missions. |
  | LP-53 | 17 | module-14 | La puce couvre aussi ce module. |

## 6. Gestes couverts

Chaque geste de `maquette/demo/base/gestes/m01.js` a son test du serveur, permis et refusé, et un test en navigateur qui le fait (hors `compte.annuler_nomination` et `compte.garder_nomination`, dont l'écran est attendu). Ses variantes sont décrites dans l'entrée ou par les conventions de l'en-tête :

- l'ordre des refus : d'abord `page.introuvable`, puis `refus.autorisation`, puis l'état ou la saisie, enfin la base ;
- une autre société, un autre établissement, un autre compte (« Autre compte : … », 12 entrées, là où le geste lit ou écrit une ligne propre à un compte : notification, session, profil, mot de passe, identifiant, rejeu ; quand la cible est elle-même un compte, la portée et les autorisations retirées la couvrent, convention de l'en-tête) ;
- chaque autorisation retirée une à une ;
- un compte d'un cabinet, depuis L46 ;
- l'expert-comptable déclaré, depuis L50 ;
- le jeton et les demandes répétées.

| Geste de la maquette | Tests de PILIQI |
|---|---|
| `espace.ouvrir` | `OuvrirUnEspaceTest` (3), `EspacesDesGestesTest`, `Browser/Coquille/OuvrirUnEspaceTest` |
| `deconnexion` | `ConnexionTest` (Feature, 3) et `Browser/Connexion/ConnexionTest` |
| `compte.creer` (jeton de la société) | `CreerUnCompteTest` (13), `CreerUnCompteConcurrenceTest`, `IdentifiantDeConnexionTest` (4) et sa concurrence, `PremierMotDePasseTest` (3), `Browser/Equipe/EquipeDeLEtablissementTest::test_creer_un_compte_et_remettre_l_identifiant` |
| `compte.modifier` | `ModifierUnCompteTest` (11), `Browser/Comptes/FicheDUnCompteTest` (« Changer de rôle », autorisations de la société) |
| `compte.suspendre`, `compte.reactiver`, `compte.retirer`, `compte.reintegrer` | `ChangerLeStatutDUnCompteTest` (9), `FermetureDesSessionsTest` (2), `Browser/Equipe/EquipeDeLEtablissementTest::test_suspendre_reactiver_retirer_et_reintegrer_un_vendeur` |
| `compte.redonner_acces` | `RedonnerLAccesTest` (6), `Browser/Equipe/EquipeDeLEtablissementTest::test_redonner_l_acces_present_puis_absent` |
| `compte.nommer_responsable` | `NommerUnResponsableTest` (8), `Browser/Equipe/EquipeDeLEtablissementTest::test_nommer_responsable` |
| `compte.annuler_nomination`, `compte.garder_nomination` | `AnnulerUneNominationTest` (3). Leur écran est le « À faire » du tableau de bord (marqué). |
| `autorisations.cocher` | `CocherLesAutorisationsTest` (13), `AutorisationsDesGestesTest`, `DroitsDansLaTransactionConcurrenceTest` (2), `Browser/Equipe/RoleEtAutorisationsTest` |
| `administrateur.creer` (jeton de la société) | `CreerUnAdministrateurTest` (8), `Browser/Comptes/PageComptesTest::test_creer_un_administrateur` (double clic : une seule demande retenue) |
| `administrateur.portee` | `PorteeDUnAdministrateurTest` (7), `Browser/Comptes/FicheDUnCompteTest::test_modifier_la_portee_et_les_autorisations_de_societe` |
| « Afficher l'identifiant » (geste audité de la correction 1) | `IdentifiantDeConnexionTest::test_administrateur_voit_l_identifiant_par_un_geste_inscrit`, `Browser/Comptes/FicheDUnCompteTest::test_afficher_l_identifiant_par_un_administrateur` |
| `etablissement.creer` | `CreerUnEtablissementTest` (24), `CreerUnEtablissementConcurrenceTest` (3), `ControleAuRepertoireTest` (2), `TerritoireDUnEtablissementTest` (2), `Browser/Etablissements/CreationDUnEtablissementTest` (7) |
| `etablissement.modifier` | `ModifierUnEtablissementTest` (14), `Browser/Etablissements/FicheDUnEtablissementTest::test_enregistrer_l_etablissement` |
| `etablissement.activites` | `CocherLesActivitesTest` (7), `Browser/Etablissements/FicheDUnEtablissementTest` (retrait confirmé, activité gardée, C5) |
| `etablissement.proprietaire_vend` | `JeVendsMoiMemeIciTest` (4), `Browser/Equipe/EquipeDeLEtablissementTest::test_je_vends_moi_meme_ici` |
| `etablissement.fermer` | `FermerUnEtablissementTest` (2), `Browser/Etablissements/ListeDesEtablissementsTest::test_fermer_et_rouvrir_depuis_la_carte` |
| `etablissement.rouvrir` | `RouvrirUnEtablissementTest` (3), même test en navigateur |
| `notification.lue` | `NotificationsTest` (2), `Browser/Notifications/CarteDeNotificationTest` (2) |
| Transitions vers les modules suivants | `TransmettreLaProprieteTest` (5), `CederUnEtablissementTest`, `ChangerLeSiretTest` |

**Tests qui valent pour tous les gestes** :

- `GestesDuProprietaireTest` ;
- `DroitsDesRolesTest` (3) ;
- `PorteeDesGestesTest` ;
- `GestesSansJetonTest` ;
- `GestesAJetonAuJournalTest` ;
- `SessionEtTransactionTest` (2) ;
- `FigeLeNomDeSesAuteursTest` ;
- `SocieteQuiNEstPlusActiveTest` (2) ;
- `Browser/Comptes/GestesMontresEtAcceptesTest` : un geste montré est un geste accepté, et l'inverse.

**Gestes de la démonstration seule, sans test de PILIQI** : `connexion.demonstration` et le sélecteur « Qui regarde ». L'en-tête le dit.

## 7. Écrans couverts (`tests/Browser`, 59 entrées dans 24 fichiers)

| Écran | Tests |
|---|---|
| Coquille | `PanneauDUnAutreEtablissementTest` (2 : « Page introuvable » sans rien de l'autre établissement, homonyme qui n'hérite de rien), `PagesDuModule1Test`, `MenuEtPaletteTest` (2), `BullesTest`, `ErreursDesGestesTest` (2 : refus métier en alerte, erreur inattendue en `refus.base.structure` sans texte technique), `ModesEtLargeursTest` (2), `ChampsEnDirectTest`, `RetourALaListeTest`, `ListesTest`, `TableauDeBordDeLaSocieteTest`, `OuvrirUnEspaceTest` |
| Notifications | `CarteDeNotificationTest` (2) |
| Établissements | `ListeDesEtablissementsTest` (5, dont « Fermé le » au calendrier de l'établissement), `CreationDUnEtablissementTest` (7 : quatre étapes, tuile du répertoire, saisir un NIC, activités, « Votre vente », récapitulatif, Guyane), `FicheDUnEtablissementTest` (6), `LaSocieteTest` |
| Équipe | `EquipeDeLEtablissementTest` (8 : image, « Je vends moi-même ici », créer un compte, menu d'un membre, recherche, suspendre/réactiver/retirer/réintégrer, redonner l'accès présent et absent, nommer responsable), `RoleEtAutorisationsTest` (3), `PostesReconnusTest` |
| Comptes | `PageComptesTest` (2 : style de la maquette unique, créer un administrateur), `FicheDUnCompteTest` (4 : style de la maquette unique, portée et autorisations de la société, « Changer de rôle », « Afficher l'identifiant »), `GestesMontresEtAcceptesTest` |
| Audit | `JournalDAuditTest` (3) |
| Connexion | `ConnexionTest` |

**Gestes d'affichage seul** : 27 entrées comptent zéro requête réseau pendant le geste :

- déplier une entrée du journal ;
- palette ;
- filtrer, trier, chercher ;
- choisir une tuile ;
- basculer le mode ;
- frappe en direct ;
- cocher, chercher et « revenir au modèle » avant d'enregistrer ;
- recherche « Nom ou identifiant » ;
- ouvrir un menu ou une fenêtre de confirmation, et l'annuler.

Tout geste qui appelle le serveur y est dit « un seul appel, qui change des données retenues ». Les gestes de compte en navigateur testent aussi le refus métier en alerte à l'endroit du geste, provoqué par un autre navigateur (compte suspendu entre-temps : `refus.comptes.pas_actif`).

**Mode clair et mode sombre à 390 px** :

- Chaque écran qui a une image acceptée (11 entrées) est comparé à son image, en clair puis en sombre, à 1280 puis à 390 px.
- Ajouté dans ce tour : `ModesEtLargeursTest::test_chaque_page_du_module_1_a_390_pixels_en_clair_et_en_sombre`. Il passe chaque page du module 1 en revue pour trois comptes (propriétaire, administrateur, responsable), y compris celles qui n'ont pas d'image : tableau de bord, connexion, notifications, menu et palette. Il attend :
  - aucun défilement de côté ;
  - les listes de l'établissement en cartes ;
  - le contraste AA.

## 8. Ce que décrivent les entrées (consignes du coordinateur)

Les entrées décrivent ce que PILIQI doit faire selon les règles, pas la maquette d'aujourd'hui (second message en cours de travail) :

1. **Panneau d'un autre établissement** : « Page introuvable », sans rien de lui ; un homonyme n'hérite de rien.
2. **`etablissement.creer`** lit tout au répertoire Sirene :
   - territoire, commune, code postal, code d'activité, nomenclature ;
   - `verifie_le` seulement pour une entrée active du répertoire ;
   - le client n'envoie que le NIC, ses choix et, en diffusion partielle, la ligne de rue ;
   - un NIC inconnu ou fermé est refusé avec sa propre clé ;
   - toute saisie forgée est refusée et rien n'en est gardé : `refus.base.structure`, HTTP 422, journalisée. Le test le vérifie.
3. **Gestes** : un geste montré est un geste accepté, et l'inverse.
4. **Identifiant** :
   - il est montré à la personne, au propriétaire, et au responsable pour un vendeur ou un observateur de son établissement ;
   - un administrateur ne le voit que par « Afficher l'identifiant », geste inscrit au journal d'audit ;
   - la recherche ne trouve que ce que le lecteur lit.
5. **Comptes, fiche d'un compte, journal d'audit** : « Comptes », la fiche d'un compte et le « Journal d'audit » restent dans le style de la maquette unique. La fiche porte `administrateur.portee`, `compte.modifier` (autorisations de la société) et « Changer de rôle ».
6. **Textes à l'écran** : aucun texte technique ni anglais ; une erreur inattendue donne `refus.base.structure`.
7. **Page d'un écran non ouvert** : elle suit `ecrans.md`. La marque « Attend le choix de l'éditeur » ne reste que sur le libellé de cette page, dans 9 entrées. La marque HEIC est retirée dans ce tour : la bibliothèque se choisit selon la règle des paquets (`outillage.md`), et le test ne dépend pas d'elle.

**Tests ajoutés à la demande des décisions de `a-faire-apres-tva.md`** :

- adresse du répertoire en lecture seule, création et fiche ;
- `Saisir un NIC` qui lit le répertoire ;
- code postal 98 jamais « Métropole » ;
- « Fermé le » d'une carte, lu à `periodes_activite.fin` ;
- « N membres de l'équipe » ;
- confirmation qui nomme les autorisations retirées et leurs comptes, avec un bouton vert ;
- fiche sans aucune activité permise ;
- C1 et C3, avec leurs textes en « Entrée » ;
- `livre_police.inscrire` dans la grille ;
- « Votre vente » en lecture avec un lien vers l'équipe ;
- nom fait seulement d'espaces insécables refusé ;
- 14 clés simples vers `users` lues d'un seul endroit (`ReglesDIsolation`) ;
- `SchemaDesClesTest` ;
- une entrée par clé de la société ;
- rejeu qui ne rend que ce que le rejoueur lit ;
- portée d'un administrateur modifiable dans un établissement fermé ;
- vendeur qui ne devient pas administrateur dans un établissement fermé ;
- déclencheurs différés (`DatabaseMigrations` pour ces cas).

## 9. Points à trancher

### 9.1 Pour l'éditeur

1. **Libellé de la page d'un écran non ouvert de l'espace courant** (question déjà posée) :
   - `cahier/5` (2.5, L05, L06, L10, S105) dit « Accès refusé » ;
   - `ecrans.md` et la maquette disent « Cette page n'est pas ouverte à votre compte. ».
   - Les tests suivent `ecrans.md`. Les 9 entrées qui portent la marque :
     - `CreerUnAdministrateurTest::test_seul_le_proprietaire_cree_un_administrateur` ;
     - `DroitsDesRolesTest::test_responsable_a_tous_les_droits_de_son_etablissement_jamais_de_la_societe` ;
     - `EspacesDesGestesTest::test_geste_hors_de_son_espace_refuse` ;
     - `OuvrirUnEspaceTest::test_espace_qui_n_est_pas_celui_du_compte` ;
     - `CreerUnEtablissementTest::test_seuls_le_proprietaire_et_un_administrateur_avec_l_acces_a_tous_creent` ;
     - `CocherLesActivitesTest::test_proprietaire_et_administrateur_avec_l_acces_a_tous_cochent` ;
     - `Browser/Coquille/PagesDuModule1Test` ;
     - `Browser/Audit/JournalDAuditTest::test_ouvert_au_seul_proprietaire` ;
     - `Browser/Coquille/OuvrirUnEspaceTest::test_passer_de_l_espace_de_la_societe_au_panneau_d_un_etablissement`.
   - La même marque sert quand l'espace demandé n'est pas celui du compte : même libellé.
2. **Adresse d'un établissement en diffusion partielle** : `cahier/2` et le second message se contredisent.
   - `cahier/2` (colonne `diffusion_partielle`, l. 429, et `etablissements_adresse_du_repertoire`, l. 508 et 512) : l'adresse, le complément, le code postal, la commune et la ville se tapent, et se modifient ensuite.
   - Une décision antérieure du coordinateur dit aussi « la ville se tape ».
   - Le second message du coordinateur dit : le client n'envoie que la ligne de rue.
   - La règle (`societe-et-etablissements.md` l. 41) sépare « son adresse » de « sa commune et son territoire », qui restent ceux du répertoire.
   - Les tests de geste suivent le second message :
     - commune, code postal et ville viennent du répertoire même en diffusion partielle ;
     - les modifier est refusé par `refus.etablissements.adresse_du_repertoire` ;
     - c'est aussi ce qui empêche le client de choisir son territoire.
   - Le test de la règle de la base suit `cahier/2` : la base, plus large, laisse passer.
   - Proposition : réécrire `cahier/2` (l. 429, 508, 512) sur « seule la ligne de rue et son complément se tapent ».
   - Ces tests supposent que le répertoire Sirene donne la commune, le code postal et la ville d'un établissement en diffusion partielle. La fiche simulée les donne (commune 69123, code postal 69002, Lyon ; nom et ligne de rue cachés). C'est à vérifier contre la documentation de l'API Sirene au lot du répertoire (L09). Si le répertoire cache aussi la commune, la lecture de `cahier/2` est la seule possible, et ces tests changent avec elle.

### 9.2 Messages et clés absents du catalogue (marque « Entrée : … »)

Ces textes sont décrits par leur effet et attendent leur clé et leur texte :

- NIC inconnu au répertoire et NIC fermé : clés proposées dans les entrées ;
- C1 (décocher « Je vends moi-même ici » quand la caisse est ouverte) ;
- C3 (activité gardée par ses documents) ;
- textes de la fenêtre de retrait des autorisations ;
- limites connues ;
- limites des collectivités ;
- refus d'un SIREN déjà pris (module 2) ;
- SIRET réservé par une autre société, sans rien dire d'elle (module 2) ;
- code de l'établissement figé après le premier document (L21).

Les tests attendent qu'un champ forgé soit refusé, et non ignoré. La correction de la maquette doit encore le dire dans `cahier/6` : c'est en attente, et l'entrée porte la marque « Entrée : … ».

### 9.3 La maquette fait autrement que les règles (les tests suivent les règles)

1. **F1** : panneau et barre latérale d'un autre établissement ; route héritée par un homonyme.
2. **F2** : `etablissement.creer` prend au client le territoire, la commune et le code d'activité, et date la vérification sans condition.
3. **I1** : les gestes sont montrés selon le rôle, pas selon ce que le serveur accepte.
4. **« Afficher l'identifiant » d'un administrateur** : le nom de l'événement du geste est laissé à la correction 1. Aucune image n'est à demander, puisque l'ancienne fiche avait `memident`.
5. **Réouverture d'un établissement** : la règle demande de relire le répertoire (`societe-et-etablissements.md`) ; la maquette ne le fait pas encore. L'entrée porte « Entrée : … ».
6. **« Saisir un NIC »** :
   - l'étape 1 et le récapitulatif ne peuvent montrer l'adresse d'un NIC tapé que par un appel au serveur qui n'écrit rien ;
   - le point 8 du protocole veut que tout appel change des données retenues ;
   - l'entrée est marquée « Attend l'écran de la maquette ».
7. **« Fermé le » d'un établissement fermé sans période** : marqué « Entrée ».
8. **C5** :
   - l'image montre le refus `acces_a_tous_les_etablissements` pour L. Ferrand, ainsi que « Enregistrer » et « Fermer l'établissement » ;
   - dans `fictif/m01.js` de la copie, L. Ferrand n'a que `societe.acces.redonner`, et le geste contrôle `societe.etablissements.gerer` d'abord ;
   - corrigé dans ce tour : le jeu des écrans de l'en-tête donne maintenant `societe.etablissements.gerer` à L. Ferrand (décision C5 du coordinateur) ;
   - les entrées qui en dépendent suivent : C5 sans écart, menu de la carte de `FDF` avec « Modifier » et « Fermer l'établissement », `GestesMontresEtAcceptesTest` ;
   - toucher une tuile affiche l'alerte sans appel au serveur ; le même geste envoyé par son adresse rend le refus, HTTP 403 ;
   - il reste à faire dans la maquette : donner la case à L. Ferrand dans `fictif/m01.js`, au rebranchement.
9. **Boutons laissés sur leur transition**, marqués « Attend l'écran de la maquette » : « Céder », « Indiquer comme principal », « Changer de SIRET », « Transmettre la propriété ».
10. **Écrans encore attendus de la maquette** : 18 entrées portent la marque.
    - Connexion, profil, mot de passe oublié et premier mot de passe (S139).
    - Acceptation de la transmission de la propriété (S139).
    - Carte de notification du modèle A dans les trois espaces.
    - « À faire » des nominations, du tableau de bord et de l'espace de la société.

### 9.4 `cahier/5` (à reprendre en fin de module 1)

1. **Fuseaux de L02** : L02 n'a que cinq territoires, il en faut dix.
2. **Choix de la période en L05** : L05 fait retenir ce choix par le serveur, contre `ecrans.md` (le choix d'une période est un geste d'affichage).
3. **« Accès refusé » en L06** : L06 l'écrit même pour une autre société ; il faut « Page introuvable ».
4. **Collectivités en L11** : L11 les refuse, la règle les accepte maintenant.
5. **Tables avancées au socle** (décision du coordinateur) :
   - `actions_traitees_de_la_societe` (L34), `sequences_documents` (L21), `regimes_tva_societe` (L10) ;
   - le champ « Lot » de leurs entrées le dit, et suivra le lot que `cahier/5` donnera.
6. **Règle `etablissements_activite_gardee_par_ses_documents`** : elle naît en L03 ; ses premiers documents arrivent en L17.
7. **Tests non placés par `cahier/5`** : `SessionEtTransactionTest` (placé en L06 ici) et `DroitsDansLaTransactionConcurrenceTest` (L11 et L04 ici).
8. **Ligne 52 du registre** (lien de l'expert-comptable) : elle a pour lots L07 et L12, alors que l'expert-comptable n'existe qu'en L50. L'entrée est mise en L50.
9. **Nommage des refus des déclencheurs** : `RAISE … USING CONSTRAINT`, que `RefusDeLaBase` lit, n'est pas encore écrit dans `cahier/5`.
10. **HEIC (S60)** : la bibliothèque relève de la règle des paquets, ce n'est pas un choix de l'éditeur à attendre.

### 9.5 `cahier/2`

1. **`~ '\S'`** : cette expression laisse passer un nom fait seulement d'espaces insécables, alors que le test attend un refus (décision du coordinateur). Les contrôles `…_non_vide` sont à réécrire avec une expression qui ne dépend pas de la locale.
2. **Codes d'activité** : la table des codes (NAF rév. 2 et NAF 2025) n'est pas encore dans `cahier/2`.
3. **`societes_siren_fige`** : le déclencheur entre au module 2 ; le champ « Lot » de `SirenFigeTest` (L09) le dit.
4. **`etablissements_numero_enregistrement_a_13_chiffres`** : le test suit `cahier/2` (`^[0-9]{13}$`).
   - La vérification demandée (Corse 2A/2B, territoires concernés) revient au module 8 (L31), à qui le registre donne la puce.
   - La règle limite ce numéro à Saint-Barthélemy et à Saint-Pierre-et-Miquelon, dont les codes de commune sont tout en chiffres. Il n'y a donc pas de conflit au module 1.

## 10. Rappels

- Aucune décision de l'éditeur n'a été prise.
- Rien n'a été écrit hors de `cahier/7-tests-de-piliqi/` dans la copie.
- Aucun commit n'a été fait.
