# Rapport · début du cahier des tests de PILIQI (`cahier/7-tests-de-piliqi/`)

8 décembre 2026. Copie de travail : `/tmp/claude-0/s/776445562285/scratchpad/cahier7/copie` (branche
`travail-cahier7`, depuis 3ff8c981). Aucun commit, aucune commande git. Règles lues : celles du dépôt principal
(`/home/user/piliqiediteur/.claude/rules/*.md` et `/home/user/piliqiediteur/CLAUDE.md`), jamais celles de la copie.

## 1. Ce qui est écrit

Dans la copie, et seulement là :

| Fichier | Contenu |
| --- | --- |
| `maquette-et-cahier/cahier/7-tests-de-piliqi/0-lire-ce-cahier.md` | à quoi sert le cahier, ses fichiers (registre, tests généraux, 19 fichiers de modules et quand chacun s'écrit), la forme d'une entrée (clé, sept champs, exemple), le registre et ses commandes, la tenue à jour, `tests/Fixtures/cahier-des-tests.json`, les huit points de C16 |
| `maquette-et-cahier/cahier/7-tests-de-piliqi/registre.md` | 1 490 lignes, une par puce (en-tête, colonnes Niv., Section, Extrait, Cahier des tests, Lots, Sorte) |
| `maquette-et-cahier/cahier/7-tests-de-piliqi/tests-generaux.md` | 114 entrées complètes, en 15 parties |
| `maquette-et-cahier/maquette/outils/registre_cahier7.py` | commandes `puces`, `squelette`, `completer`, `controler` (C16), `cles` |

Pas de `module-01-*.md`, comme demandé. Aucun autre fichier de la copie n'est touché.

Outils de travail hors de la copie (à ne pas commiter ; ils ont servi à remplir le registre une première fois, ensuite
`completer` suffit) : `/tmp/claude-0/s/776445562285/scratchpad/cahier7/outils/affectations.py` (mes choix de lots, de
sorte et de « aucun test », puce par puce), `/tmp/claude-0/s/776445562285/scratchpad/cahier7/outils/remplir.py`,
`/tmp/claude-0/s/776445562285/scratchpad/cahier7/outils/entete-du-registre.md`.

C16 passe contre les règles du dépôt principal : `python3 maquette-et-cahier/maquette/outils/registre_cahier7.py controler
/home/user/piliqiediteur/.claude/rules --claude /home/user/piliqiediteur/CLAUDE.md --cahier maquette-et-cahier/cahier`
rend 0 échec et 20 notes (186 clés de `cahier/6` et 19 fichiers de modules en attente), en 0,2 s.
Contre les règles de la copie (périmées), il rend 1 197 échecs : voir 6.3.

## 2. Les nombres

### 2.1 Puces des règles : 1 490

| Fichier | Puces | | Fichier | Puces |
| --- | --- | --- | --- | --- |
| achats-et-stock.md | 86 | | facture-electronique.md | 46 |
| cabinets.md | 106 | | isolation-et-lectures.md | 95 |
| caisse-et-clotures.md | 82 | | outillage.md | 43 |
| catalogue.md | 41 | | paiements-et-avoirs.md | 48 |
| charges-et-tva.md | 131 | | prix-et-tva.md | 154 |
| comptes-et-equipe.md | 88 | | societe-et-etablissements.md | 139 |
| demonstration.md | 31 | | tableau-de-bord.md | 41 |
| documents-de-vente.md | 116 | | territoires-et-ventes-hors-de-france.md | 61 |
| ecrans.md | 36 | | tva-exigible-et-regimes.md | 64 |
| emails-audit-fichiers.md | 44 | | CLAUDE.md (protocole, Produit, Décisions) | 38 |

### 2.2 Lignes du registre par sorte

Une ligne peut avoir plusieurs sortes ; 1 454 lignes ont un test, 36 n'en ont aucun.

| Sorte | Lignes |
| --- | --- |
| action | 964 |
| calcul | 320 |
| écran ou geste | 137 |
| base | 98 |
| général | 63 |
| concurrence | 15 |
| aucun test | 36 |

### 2.3 Lignes du registre par fichier de `cahier/7`

`tests-generaux.md` 122 (toutes citées par une entrée) ; module 1 : 227 ; 2 : 121 ; 3 : 58 ; 4 : 46 ; 5 : 56 ; 6 : 401 ;
7 : 53 ; 8 : 108 ; 9 : 65 ; 10 : 253 ; 11 : 88 ; 12 : 82 ; 13 : 120 ; 14 : 62 ; 15 : 26 ; 16 : 23 ; 17 : 23 ; 18 : 2 ;
19 : 76. Une ligne de sorte « général » seule ne nomme que `tests-generaux.md`, même quand son lot est du module 1.

### 2.4 Tests généraux : 114 entrées

| Partie | Entrées |
| --- | --- |
| Socle technique | 10 |
| Qualité du code | 12 |
| Instants et calendrier | 4 |
| Schéma réel de PostgreSQL | 9 |
| Modèles, scopes et requêtes | 7 |
| Vérification de nuit | 5 |
| Désignation par uuid et pages refusées | 8 |
| Messages et erreurs | 6 |
| Demandes répétées | 11 |
| Concurrence et sécurité du serveur | 3 |
| Cas de référence (format, couverture, et une entrée de rejeu par famille de 2.11 : 19) | 22 |
| Écrans en navigateur | 9 |
| Exports | 2 |
| Conservation et effacements | 2 |
| Production et protections | 4 |

Groupes : `concurrence` 2, `navigateurs` 3, `protections` 3, aucun 106. Lots : L01 25, L02 3, L03 28, L05 2, L06 14, L07 2,
L08 13, L12 1, L16 2, L17 2, L19 1, L21 1, L22 1, L23 1, L26 1, L28 2, L31 1, L32 2, L34 1, L35 2, L37 1, L41 1, L42 2,
L43 1, L53 1, L87 3.

Clés de `cahier/6` : 20 des 206 sont décrites dans `tests-generaux.md` (les neuf `DemandesRepeteesTest`,
`DemandesRepeteesConcurrenceTest`, les deux `DesignationParUuidTest`, les deux `ReponseDesGestesTest`, les deux
`RefusDeLaBaseTest`, `CatalogueDesMessagesTest`, `VerifierIsolationTest` · `test_chaque_defaut_plante_est_trouve_et_nomme`,
les deux `SecuriteDuServeurTest`). Les 186 autres attendent leur module, presque toutes le module 1 : chaque
`ReglesDeLaBase/<Modèle>Test`, et `ChaineDuJournalTest`, `EffacementDesEntreesTest`, `EffacementDesTracesTest`,
`InscrireAuJournalConcurrenceTest`, `CocherLesAutorisationsTest`, `ConnexionTest` (limite de débit),
`CreerUnCompte(Concurrence)Test`, `DroitsDansLaTransactionConcurrenceTest`, `FermetureDesSessionsTest`,
`IdentifiantDeConnexionConcurrenceTest`, `ModifierUnCompteTest`, `PorteeDUnAdministrateurTest`, `SessionEtTransactionTest`,
`TransmettreLaProprieteTest`, `RegistreSigneTest`, `NumerotationConcurrenceTest`, `InscrireUneSociete(Concurrence)Test`,
`CocherLesActivitesTest`, `CreerUnEtablissement(Concurrence)Test`, `EffacementDesJetonsTest`,
`ModifierUnEtablissementTest`, `RouvrirUnEtablissementTest`.

## 3. Les 36 puces « aucun test »

| Fichier | Ligne | Extrait | Raison |
| --- | --- | --- | --- |
| `achats-et-stock.md` | 105 | L'ordre de construction : le livre de police, | ordre de construction des lots, sans règle propre ; chaque partie a ses lignes |
| `charges-et-tva.md` | 142 | L'état de TVA officiel reste à l'étape 5. | renvoi de l'état de TVA officiel à l'étape 5, sans règle propre ; la CA3 a ses lignes |
| `demonstration.md` | 12 | Montrer PILIQI qui tourne : seulement à la | règle d'organisation du travail, que suit Claude ; aucun code de PILIQI ne la porte (qui voit la maquette et quand) |
| `demonstration.md` | 13 | La maquette de travail (branche `claude/sauvegarde-maquette-cahier`, publiée à | règle d'organisation du travail, que suit Claude ; aucun code de PILIQI ne la porte (qui voit la maquette et quand) |
| `demonstration.md` | 25 | elle garde ce qui n'existe que pour la | règle de la seule maquette ; ses tests sont ceux de maquette/run-all.sh |
| `demonstration.md` | 27 | Sa base est dans le navigateur (décision du | règle de la seule maquette ; ses tests sont ceux de maquette/run-all.sh |
| `demonstration.md` | 29 | Aucun écran ne lit une table directement : | règle de la seule maquette ; ses tests sont ceux de maquette/run-all.sh |
| `demonstration.md` | 30 | Les règles de la base (clés composées, unicités | règle de la seule maquette ; ses tests sont ceux de maquette/run-all.sh |
| `demonstration.md` | 31 | Les autorisations sont celles de PILIQI, compte par | règle de la seule maquette ; ses tests sont ceux de maquette/run-all.sh |
| `demonstration.md` | 32 | Chaque geste qui enregistre passe par une seule | règle de la seule maquette ; ses tests sont ceux de maquette/run-all.sh |
| `demonstration.md` | 33 | Les tables vivent en mémoire et s'enregistrent dans | règle de la seule maquette ; ses tests sont ceux de maquette/run-all.sh |
| `demonstration.md` | 40 | Données : | règle de la seule maquette ; ses tests sont ceux de maquette/run-all.sh (données fictives de la démonstration) |
| `demonstration.md` | 41 | sociétés, personnes, clients et fournisseurs entièrement fictifs, aux | règle de la seule maquette ; ses tests sont ceux de maquette/run-all.sh (données fictives de la démonstration) |
| `demonstration.md` | 42 | aucun numéro n'appartient à une vraie entreprise ni | règle de la seule maquette ; ses tests sont ceux de maquette/run-all.sh (données fictives de la démonstration) |
| `demonstration.md` | 43 | les données se datent par rapport au jour | règle de la seule maquette ; ses tests sont ceux de maquette/run-all.sh (données fictives de la démonstration) |
| `ecrans.md` | 15 | Images des écrans : pas de maquette. Claude | règle de conception des écrans : l'éditeur accepte l'image, aucun test ne juge un dessin |
| `ecrans.md` | 16 | Exception : les 229 écrans de la maquette | règle de conception des écrans : l'éditeur accepte l'image, aucun test ne juge un dessin |
| `ecrans.md` | 17 | Écrans nouveaux (décision du 08/12/2026) : tout écran | règle de conception des écrans : l'éditeur accepte l'image, aucun test ne juge un dessin |
| `ecrans.md` | 19 | Le code des écrans ne commence que quand | règle d'organisation du travail, que suit Claude ; aucun code de PILIQI ne la porte (le code des écrans attend la phrase de l'éditeur) |
| `emails-audit-fichiers.md` | 21 | L'adresse de collecte d'un dossier et la réception | renvoi à un lot à part dont le service attend l'accord de l'éditeur ; rien à tester avant lui |
| `emails-audit-fichiers.md` | 60 | La lecture des pièces par reconnaissance de texte | le service de reconnaissance de texte attend l'accord de l'éditeur ; aucun code avant lui |
| `outillage.md` | 23 | Outillage : aucun paquet inutilisé. | règle de choix des paquets ; la relecture de composer.json par le lot la vérifie, aucun test ne dit qu'un paquet sert |
| `outillage.md` | 24 | Ajout de paquets : | règle de choix et de justification des paquets, vérifiée à la relecture du lot |
| `outillage.md` | 25 | tout paquet ou toute extension utile à la | règle de choix et de justification des paquets, vérifiée à la relecture du lot |
| `outillage.md` | 26 | les outils de développement vont en dépendances de | règle de choix et de justification des paquets, vérifiée à la relecture du lot |
| `outillage.md` | 27 | restent soumis à l'éditeur un paquet ou un | décision réservée à l'éditeur, sans code |
| `outillage.md` | 36 | Cette règle et l'interdiction des outils Node visent | règle de portée : elle dit seulement que la règle précédente ne vise pas la maquette |
| `outillage.md` | 51 | Chaque nouvelle version de la NAF ou de | tâche de relecture de la NAF sur insee.fr avant chaque campagne, sans code |
| `outillage.md` | 59 | Paquets : pendant le développement, aucune mise à | règle de travail sur les versions des paquets (composer install, jamais update), sans code |
| `outillage.md` | 60 | Une CI rouge ne se répare que si | règle d'organisation du travail, que suit Claude ; aucun code de PILIQI ne la porte (CI rouge et audit des dépendances) |
| `CLAUDE.md` | 17 | 5. Avant chaque commit, lancer `vendor/bin/pint --dirty --format agent`. | règle d'organisation du travail, que suit Claude ; aucun code de PILIQI ne la porte ; la tâche Pint de la CI refuse un fichier mal formaté |
| `CLAUDE.md` | 21 | 9. Modèles des agents (paramètres `model` et `effort` | règle d'organisation du travail, que suit Claude ; aucun code de PILIQI ne la porte (modèles des agents) |
| `CLAUDE.md` | 197 | Règles légales et réglementaires : chaque point reçoit | règle d'organisation du travail, que suit Claude ; aucun code de PILIQI ne la porte (décisions de droit écrites dans le document de pilotage) |
| `CLAUDE.md` | 198 | La décision s'écrit dans l'onglet « À faire | règle d'organisation du travail, que suit Claude ; aucun code de PILIQI ne la porte (décisions de droit écrites dans le document de pilotage) |
| `CLAUDE.md` | 199 | Aucun code, écran, mention ni règle n'attend l'avis | règle d'organisation du travail, que suit Claude ; aucun code de PILIQI ne la porte (décisions de droit écrites dans le document de pilotage) |
| `CLAUDE.md` | 200 | Une réponse d'un professionnel écrite dans cet onglet, | règle d'organisation du travail, que suit Claude ; aucun code de PILIQI ne la porte (décisions de droit écrites dans le document de pilotage) |

`CLAUDE.md`, point 4 (« Si un test échoue dans la CI ») n'est pas dans cette liste : `CahierDesTestsTest` ·
`test_chaque_entree_d_un_lot_fait_est_ecrite` refuse un test décrit qu'un lot fait aurait supprimé ou renommé, et
`QualiteTest` · `test_resume_des_tests_refuse_un_test_saute` un test sauté.

## 4. Les règles qu'aucun lot de `cahier/5` ne cite

Aucune puce n'est restée sans lot : chacune a reçu un lot, ou « aucun test ». Mais 476 puces ne sont désignées par
aucune citation de `cahier/5` (ni elles, ni une puce de tête qui les couvre) : je leur ai donné le lot qui écrit leur
sujet. Le plan doit les citer dans les « Règles appliquées » de ces lots (liste complète en annexe A, avec la ligne de
la règle et le lot donné) :

| Fichier | Puces non citées |
| --- | --- |
| achats-et-stock.md | 51 |
| cabinets.md | 48 |
| caisse-et-clotures.md | 17 |
| catalogue.md | 10 |
| charges-et-tva.md | 35 |
| comptes-et-equipe.md | 7 |
| emails-audit-fichiers.md | 4 |
| facture-electronique.md | 11 |
| isolation-et-lectures.md | 32 |
| paiements-et-avoirs.md | 20 |
| prix-et-tva.md | 62 |
| societe-et-etablissements.md | 50 |
| territoires-et-ventes-hors-de-france.md | 61 |
| tva-exigible-et-regimes.md | 37 |
| CLAUDE.md | 32 |

Citations de `cahier/5` qui ne désignent plus aucune puce (règle réécrite ou déplacée) :

- L11 : `societe-et-etablissements.md`, « Création des établissements » ;
- L21 : `prix-et-tva.md`, « Preuves d'export et de livraison » (la partie est dans `territoires-et-ventes-hors-de-france.md`) ;
  et « Ventes hors de France », qui désigne cinq puces de `prix-et-tva.md` alors que la partie est dans le fichier des territoires ;
- L24 : `achats-et-stock.md`, « Une vente au-delà du stock disponible est refusée » (la règle dit maintenant « Une vente
  d'un produit suivi en stock au-delà… ») ; `prix-et-tva.md`, « Détaxe » ;
- L38 : `facture-electronique.md`, « Facture électronique (SUPER PDP) : chaque société a une seule connexion » ;
- L47 : `cabinets.md`, « Un cabinet n'a ni établissement » (contraire à la règle d'aujourd'hui : un cabinet a au moins un établissement) ;
- L48 : `cabinets.md`, « Il invite uniquement par le SIREN » ;
- L49 et L50 : `cabinets.md`, « Nouveau PILIQI » ;
- L69 : `cabinets.md`, « L'abonnement d'un cabinet et la facturation des clients » ;
- L78 : `achats-et-stock.md`, « Un produit naît seulement » ;
- L83 : `societe-et-etablissements.md`, « Une société sans établissement ne vend rien et n'est jamais facturée ».

Règles qu'aucun lot ne réalise, et le lot que leur donnent le registre et les tests généraux :

- la course de la suite sous faketime (`outillage.md`, « la suite passe aussi, sur PostgreSQL, sous faketime ») : L02
  la cite, mais la CI de 2.9 n'a aucune tâche qui le fasse ; `DepotTest` · `test_ci_passe_la_suite_sous_faketime`
  l'exige (L01) ;
- la politique de contenu de PILIQI (`ecrans.md`, « Aucune page ne charge rien d'un autre site », « Aucun formulaire ne
  part vers un autre site… `form-action` ») : seule la démonstration (L88) en a une ; `PolitiqueDeContenuTest` la
  place en L06 ;
- « Articles fabriqués » (aucun stock pour un article fabriqué ou préparé) : aucun lot ; donné à L15 ;
- qpdf et ClamAV dans `caisse:diagnostiquer` (`outillage.md`, « Programmes du système ») : la commande naît en L26 ;
  le test y est placé, ClamAV en L87.

## 5. Contradictions et points pour l'éditeur

Je n'ai tranché aucun de ces points ; les tests suivent la maquette et les règles d'aujourd'hui là où il fallait écrire.

1. **Page d'un écran non ouvert : maquette contre `cahier/5` (à soumettre à l'éditeur).** `cahier/5` (2.5, ligne 171 ;
   L05, ligne 468 ; L06, ligne 488 ; L10, ligne 596 ; S105, ligne 2705) montre « Accès refusé », y compris pour un
   locataire d'une autre société. La maquette (`page.pas_ouverte`, `page.introuvable`, PLAN D6) et `ecrans.md` disent
   « Cette page n'est pas ouverte à votre compte. » pour un écran que le compte n'a pas, et « Page introuvable » pour
   toute donnée hors de sa portée. `PagesRefuseesTest` suit la maquette et `ecrans.md`, et ses deux entrées concernées
   portent la marque « Attend le choix de l'éditeur ».
2. **`cahier/3`, « Le socle »** : « tests Pest 4 » pour tout PILIQI et `migrate:fresh --seed` (lignes 11, 14 et 53),
   contre le protocole (semis arrêté, qui prime), `outillage.md` et `cahier/5` 2.8 (PHPUnit pour Unit et Feature, Pest
   pour le navigateur seulement). `cahier/3` est à corriger.
3. **Extensions PHP** : `outillage.md` nomme gd, openssl, zip et pdo_pgsql ; `cahier/5` 2.2 y ajoute `sodium` (signature
   Ed25519 du registre signé, L20). Le cahier primant, la règle est à réécrire avec `sodium`. `DepotTest` suit `cahier/5`.
4. **`outillage.md`, « Programmes du système »** dit que l'absence de qpdf se dit « au semis » ; le semis est arrêté :
   la règle est à réécrire (`caisse:diagnostiquer` et le premier dépôt seulement).
5. **L02** : l'énumération `Territoire` n'a que cinq territoires ; `outillage.md`, « Heure des territoires »
   (décision du 08/12/2026), en a dix fuseaux (Guyane, Mayotte, Saint-Martin, Saint-Barthélemy et Saint-Pierre-et-Miquelon
   en plus), et `cahier/5` parle déjà de la Guyane et de Mayotte ailleurs (L21, TA). L02 est à mettre à jour.
6. **Famille `prorata`** : 2.11 la donne à L35, mais la ligne « Cas de référence » de L35 ne nomme que `tva_periode`.
7. **Modules qui se partagent un lot** : L35 est dans les modules 3 et 10, L57 dans les modules 10 et 16 ; j'ai donné
   L35 et L57 au module 10, L45 au module 7. À confirmer dans `cahier/5` 4.2.
8. **Copie de la maquette** : `cahier/5` ne dit pas que PILIQI garde `tests/Fixtures/maquette/messages-fr.json` (le
   catalogue de la maquette, pour `CatalogueDesMessagesTest`) ni `tests/Fixtures/schema-du-cahier.json` (pour
   `SchemaReelTest` · `test_tables_et_colonnes_egales_au_cahier`).

## 6. Ce que je propose de changer ailleurs

### 6.1 `cahier/5`

- **1.3, « Tests »**, ajouter : « Chaque test de PILIQI est d'abord décrit dans `cahier/7-tests-de-piliqi/` ; sa clé
  (fichier · méthode) y est son nom, et le lot l'écrit tel qu'il y est décrit. Un écart nécessaire se corrige d'abord
  dans `cahier/7`, dans le commit du lot. PILIQI garde la liste des entrées dans `tests/Fixtures/cahier-des-tests.json`
  (`registre_cahier7.py cles --cahier cahier`), et chaque lot ajoute son nom à `tests/Fixtures/lots-faits.json` dans son
  dernier commit. »
- **1.4, étape 1**, ajouter « le fichier de `cahier/7-tests-de-piliqi/` de son module et `tests-generaux.md` ».
- **1.4, étape 12**, remplacer par : « Écrire les tests dont le champ « Lot » de `cahier/7-tests-de-piliqi/` nomme ce
  lot, tels qu'ils y sont décrits, et étendre les tests généraux que ce lot complète (`tests-generaux.md`, « Ce que
  chaque lot y ajoute » : `ReglesDIsolation`, `JeuDIsolation`, `GestesAJeton::LISTE`, `GestesDAffichage`,
  `Effacements::LISTE`, cas de référence) ; recopier `cahier-des-tests.json` s'il a changé. »
- **2.5** (et L05, L06, L10, S105) : selon la réponse de l'éditeur au point 5.1 ; si la maquette l'emporte, « Accès
  refusé » devient « Cette page n'est pas ouverte à votre compte. » pour un écran non ouvert, et « Page introuvable »
  pour un locataire ou une fiche hors de la portée.
- **2.7**, ajouter à l'infrastructure : `ReglesDIsolation::UNICITES_DANS_TOUT_PILIQI` (la liste fermée de RG-BD-06),
  `UNICITES_D_ACCES` (uuid et jetons hachés), `GARDES_SECURITY_DEFINER`, `CONTROLES` (un défaut planté par contrôle de
  `app:verifier-isolation`) ; l'exception `App\Domain\Tenancy\Exceptions\ContexteAbsent` (un scope sans contexte actif
  ne lit rien) ; `App\Domain\Tenancy\Support\Regles` (règles `unique`/`exists` limitées, `Regles::DANS_TOUT_PILIQI`) ;
  `RefusDeLaBase::CATALOGUE` et `RefusMetier` ; `App\Domain\Tenancy\GestesAJeton::LISTE` (geste, action, portée du
  jeton) ; `App\Domain\Rgpd\Effacements::LISTE` ; chaque service de `LecturesPermises/` avec ses constantes `REGLE`,
  `NUMERO` et `CHAMPS` ; `App\Domain\Fichiers\Export` (outil commun des exports) ; `App\Filament\CouleursLisibles`.
- **2.8**, ajouter les supports des tests : `Tests\TestCase` (`INSTANT_DE_DEPART` = 2027-03-15T10:00:00+01:00, Faker
  semé par test, `figerA()`), `Tests\Support\JeuDIsolation`, `Tests\Support\Concurrence` (deux processus réels, barrière
  `pg_advisory_lock`, une minute au plus), `Tests\Browser\Support\CompteurDeRequetes`, `GestesDAffichage`,
  `ElementsOuverts`, `ChampsDeQuantite` ; les fichiers d'essai `tests/Fixtures/GestesEssai/`, `PagesEssai/`,
  `rapports-essai/`, `cas-de-reference-essai/` ; et `cahier-des-tests.json`, `lots-faits.json`, `schema-du-cahier.json`,
  `maquette/messages-fr.json`.
- **2.9**, ajouter la tâche « Faketime » : la suite sur PostgreSQL sous faketime aux huit instants de
  `DepotTest` · `test_ci_passe_la_suite_sous_faketime` (changement d'année, changements d'heure de Paris et de
  Saint-Pierre-et-Miquelon, nuits où le jour de Paris ou d'un territoire d'outre-mer n'est pas celui de l'UTC).
- **2.11**, ajouter `CasDeReference::SERVICES` (famille → service de PILIQI que le rejeu appelle) et l'exception
  `CasDeReference\FichierInvalide` ; nommer `prorata` dans la ligne « Cas de référence » de L35.
- **L01**, « Ce que le lot écrit » et « Tests » : les tests de `tests-generaux.md` dont le lot est L01 (`DepotTest`,
  `QualiteTest`, `CodeCompletTest`, `VocabulaireTest`, `DemonstrationAbsenteTest`, `OrganisationDesTestsTest`,
  `CahierDesTestsTest`, `TestsDeterministesTest`, `FormatTest`, `CouvertureDesFamillesTest`, `BaseDeDonneesTest`,
  `ConfigurationTest`).
- **L02** : les dix fuseaux (point 5.5).
- **L06** : la politique de contenu et les en-têtes (`PolitiqueDeContenuTest`), `PagesRefuseesTest`,
  `ErreursMetierTest`, le harnais du navigateur, `ModesClairEtSombreTest`, `CouleursLisiblesTest`,
  `ClassesDeStyleTest`, `FormulairesTest`, `AutresSitesTest`, `GestesDAffichageTest`.
- **L26** : le diagnostic de qpdf dans `caisse:diagnostiquer` ; **L87** : ClamAV, `AjoutSeulTest`,
  `DiagnosticDeProductionTest`, `RestaurationTest`.
- Les 13 citations périmées de la partie 4, et les 476 puces de l'annexe A dans les « Règles appliquées » de leur lot.

### 6.2 `PLAN-BASE-DANS-LE-NAVIGATEUR.md`

- **1.2 Fichiers** : ajouter `maquette/outils/registre_cahier7.py` (registre et C16) et le dossier
  `cahier/7-tests-de-piliqi/`.
- **1.16** : ajouter la ligne de C16 (6.3) et dire « C1 à C16 » partout où le plan dit « C1 à C15 » (2.0, « Fin du module »).
- **1.19**, colonne « Test de PILIQI », remplacer la dernière phrase par : « Ce test n'existe pas encore : son nom est
  une commande du plan de construction, et sa clé dans `cahier/7-tests-de-piliqi/`, où le fichier du module décrit son
  entrée en entier (C16 le contrôle). »
- **2.0, « Les écrits du même envoi »**, ajouter : « Le fichier `cahier/7-tests-de-piliqi/module-NN-<nom>.md` du
  module (nom dans `0-lire-ce-cahier.md`) : une entrée complète pour chaque clé de la colonne « Test de PILIQI » de ses
  lignes de `cahier/6`, et pour chaque ligne du registre qui nomme ce fichier, citée dans ses « Règles protégées » ; le
  registre remis à jour par `registre_cahier7.py completer` quand le module réécrit une règle, chaque ligne nouvelle ou
  reprise remplie à la main. »
- **2.0, « Avant le code »**, étape 1 : lire aussi `0-lire-ce-cahier.md` et `tests-generaux.md`.
- **Module 1** : son fichier `module-01-socle.md` décrit les 186 clés de `cahier/6` qui attendent (toutes les clés
  actuelles hors des 20 de `tests-generaux.md`) et cite les 227 lignes du registre qui le nomment.

### 6.3 Le contrôle C16 dans `verifier.py`

Préalable : C16 lit les règles de la branche (`.claude/rules/` et `CLAUDE.md` à la racine du dépôt, comme le chemin
`regle` de `chemins()`). Celles de la copie sont périmées (`societe-et-magasins.md` encore, extraits différents) :
contre elles C16 rend 1 197 échecs. La branche doit recevoir les règles réécrites du dépôt principal avant que C16 soit
branché, puis les garder égales à chaque changement des règles.

Ligne du tableau de 1.16 :

```
| C16 | Cahier des tests | `registre_cahier7.py controler` (`cahier/7-tests-de-piliqi/0-lire-ce-cahier.md`, « Le contrôle C16 ») : une puce de `.claude/rules/` ou de `CLAUDE.md` sans sa ligne au registre ou avec deux ; un extrait qui ne désigne plus sa puce, en désigne deux, ou compte moins de huit mots sans être toute la puce ; une colonne vide ou hors de ses valeurs ; une entrée sans l'un de ses sept champs, décrite deux fois, hors de `tests/Unit`, `tests/Feature` ou `tests/Browser`, au lot ou au groupe inconnu ; une entrée qui cite un extrait absent du registre ou dont la ligne ne nomme pas son fichier ; une ligne du registre qui nomme un fichier écrit sans qu'aucune de ses entrées la cite ; une entrée citée ni par `cahier/6` ni par le registre ; une clé de `cahier/6` sans entrée, une fois tous les fichiers des modules écrits (avant, une note) |
```

Code, en trois endroits de `verifier.py` :

```python
# en tête, après « import generer_schema  # noqa: E402 »
import registre_cahier7  # noqa: E402
```

```python
# dans chemins(), deux clés de plus
        'regles': maquette.parent.parent / '.claude' / 'rules',
        'claude': maquette.parent.parent / 'CLAUDE.md',
```

```python
def c16_cahier_des_tests(c):
    """C16 : le registre et les entrées de cahier/7-tests-de-piliqi/ contre les règles de l'éditeur et cahier/6
    (0-lire-ce-cahier.md, « Le contrôle C16 ») ; les fichiers des modules pas encore écrits vont dans NOTES."""
    echecs, notes = registre_cahier7.controler(c['regles'], c['claude'], c['cahier'])
    NOTES.extend(notes)
    return echecs
```

et, dans `verifier()`, `c16_cahier_des_tests` ajouté à la fin de la boucle, après `c14_referentiels` ; la première
ligne du module et la docstring de `verifier()` disent « C1 à C16 » (« C0 à C16 »).

## 7. Annexe A · les 476 puces qu'aucune citation de `cahier/5` ne désigne

#### `achats-et-stock.md` (51)

| Ligne | Lots donnés par le registre | Extrait |
| --- | --- | --- |
| 48 | L24 | Une vente d'un produit suivi en stock au-delà |
| 49 | L24 | les responsables de l'établissement le sont toujours ; |
| 50 | L24 | cette personne voit un avertissement avant de valider, |
| 51 | L24 | ces ventes sont journalisées, et des ventes simultanées |
| 58 | L42 | Livre de police et objets d'occasion, dans un |
| 59 | L42 | Le livre : |
| 60 | L42 | la déclaration préalable à la préfecture appartient à |
| 61 | L42 | le livre, ses rachats et leurs objets appartiennent |
| 62 | L42 | inscrire un rachat n'exige que la case « |
| 63 | L42 | chaque inscription, mention, ouverture, clôture et saisie du |
| 64 | L42 | Les clés : la facture, sa ligne de |
| 65 | L42 | Le rachat d'un professionnel vise sa ligne de |
| 66 | L42 | Le rachat : |
| 67 | L42 | il s'inscrit le jour même, au moment où |
| 68 | L42 | sans pièce d'identité produite, il est refusé : |
| 69 | L42 | un rachat à un professionnel s'inscrit sur sa |
| 70 | L42 | chaque objet reçoit un numéro d'ordre, reporté sur |
| 71 | L42 | un IMEI compte 15 chiffres avec une clé |
| 72 | L42 | le bon de rachat, imprimé prérempli depuis la |
| 73 | L42 | Une ligne inscrite ne se modifie ni ne |
| 74 | L42 | Une mention qui corrige le prix ou l'objet |
| 75 | L42 | L'identité du vendeur (nom, prénoms, domicile, nature, numéro, |
| 76 | L42 | La ligne reste, avec son numéro d'ordre, sa |
| 77 | L42 | La base ne permet sur la ligne que |
| 78 | L42 | Les espèces : un rachat ou un lot |
| 79 | L42 | Un achat de métaux, au poids ou pour |
| 80 | L42 | Le règlement d'un déposant suit le même plafond. |
| 81 | L42 | La facture d'un particulier : son rachat crée |
| 82 | L42 | Le lot d'un professionnel : |
| 83 | L42 | sa facture d'achat, saisie et validée d'abord, porte |
| 84 | L42 | le livre l'inscrit ensuite, en une ou plusieurs |
| 85 | L42 | la facture montre ses objets inscrits au livre |
| 86 | L42 L43 | Le partage du prix d'un lot : il |
| 87 | L42 L43 | PILIQI propose un partage au prorata des prix |
| 88 | L42 L43 | Les parts se changent avant la validation de |
| 89 | L42 L43 | Pour un lot facturé avec TVA, chaque inscription |
| 90 | L42 L43 | Un lot hétérogène, dont la nature des objets |
| 91 | L43 | Le régime de revente : |
| 92 | L43 | un objet acheté à un particulier, ou sur |
| 93 | L43 | tout objet d'occasion revendu sur la marge passe |
| 94 | L43 | le prix d'achat d'un objet, base de sa |
| 95 | L43 | un objet dont le prix d'achat n'a aucune |
| 96 | L43 | Le produit d'occasion : |
| 97 | L43 | chaque objet racheté devient un produit d'occasion, lié |
| 98 | L43 | un produit d'occasion, de l'inventaire d'ouverture compris, a |
| 99 | L43 | le prix de vente d'un objet inscrit au |
| 100 | L44 | Le registre des objets est une vue des |
| 101 | L44 | Le dépôt-vente, avec la partie 7 de la |
| 102 | L44 | un objet reçu en dépôt s'inscrit au livre |
| 103 | L44 | l'établissement le vend en son propre nom, sur |
| 104 | L44 | un invendu rendu au déposant sort du stock |

#### `cabinets.md` (48)

| Ligne | Lots donnés par le registre | Extrait |
| --- | --- | --- |
| 15 | L49 | Le cabinet hors des établissements de son client |
| 16 | L49 | Les huit cases, clés d'un référentiel fermé : |
| 17 | L49 | Ils ne voient ni les fiches des clients, |
| 18 | L42 L49 | Un rachat au livre de police est une |
| 19 | L49 | Ils ne saisissent rien dans un établissement (ni |
| 20 | L29 L49 L50 | Ni le cabinet lié ni l'expert-comptable déclaré ne |
| 21 | L49 | « Ventes et achats » du dossier a |
| 22 | L49 | Le ZIP du mois d'un journal passe par |
| 23 | L49 | Sur un rachat, le cabinet n'est alerté que |
| 24 | L52 | Répond à une question du cabinet, par un |
| 26 | L49 L52 | Le client règle aussi, à part des huit |
| 27 | L53 L70 | La production du cabinet (dossiers, exercices, écritures, rapprochements, |
| 28 | L52 | Messagerie : un fil par sujet, rattaché au |
| 29 | L37 L49 | L'export comptable de l'étape 5 reste au propriétaire |
| 87 | L47 | Le propriétaire seul crée, suspend, réactive, retire et |
| 88 | L07 L47 | La double authentification est obligatoire pour tout compte |
| 89 | L47 | Qualité d'un membre du cabinet ou du propriétaire |
| 90 | L47 | Le propriétaire la déclare avec le n° d'inscription |
| 91 | L47 | Le n° d'inscription est unique dans le cabinet, |
| 92 | L47 | La radiation ou la suspension constatée par l'annuaire |
| 93 | L47 | Une qualité déclarée et non vérifiée ne sort |
| 94 | L47 L69 | Responsable du dispositif anti-blanchiment, seul rôle donné au |
| 95 | L47 L53 | Rôles d'un dossier : signataire, chef de mission, |
| 96 | L47 L53 | Signataire : un seul par dossier, responsable de |
| 97 | L47 L53 | Il signe seul pour le cabinet la lettre |
| 98 | L47 L53 | Il fait seul la clôture définitive de l'exercice |
| 99 | L47 L53 | Il tient la vigilance anti-blanchiment du dossier : |
| 100 | L47 L53 | Chaque télétransmission et chaque dépôt de DSN du |
| 101 | L47 L53 | Sans signataire valable, un dossier n'accepte que la |
| 102 | L47 L53 | Les autres rôles d'un dossier : |
| 103 | L47 L53 | chef de mission (un au plus) : supervise, |
| 104 | L47 L53 | collaborateur comptable : traite les pièces (les marque |
| 105 | L47 L53 | assistant : collecte et trie les pièces, saisit |
| 106 | L47 L53 | consultation : lit le dossier, pièces et charges |
| 107 | L47 L53 | gestionnaire de paie : la paie, la DSN |
| 108 | L28 L49 | Le téléchargement des documents par période que le |
| 109 | L47 L53 | Un membre du cabinet ne voit que les |
| 110 | L47 L69 | La vigilance anti-blanchiment d'un dossier ne se lit |
| 111 | L69 | Le propriétaire règle seul les méthodes du cabinet |
| 112 | L51 | Chaque geste sur un rôle ou une qualité |
| 113 | L47 | Un avis, jamais un refus, prévient le propriétaire |
| 114 | L47 | Un membre du cabinet suspendu garde ses rôles, |
| 115 | L12 L47 | La propriété d'un cabinet se transmet comme celle |
| 116 | L48 L53 | Dossiers du cabinet : un cabinet tient ses |
| 117 | L48 L53 | Créer un dossier ne lit jamais les sociétés |
| 118 | L48 L53 | Un dossier est non lié, en invitation, lié |
| 119 | L48 L53 | À la fin d'un lien, le dossier et |
| 120 | L69 L80 | Le cabinet est responsable du traitement des données |

#### `caisse-et-clotures.md` (17)

| Ligne | Lots donnés par le registre | Extrait |
| --- | --- | --- |
| 17 | L24 L46 | Tout établissement, cabinet d'expertise comptable compris, a la |
| 18 | L04 L24 | Le propriétaire qui a coché « Je vends |
| 19 | L22 L24 | Les titres-restaurant et les chèques-vacances sont des modes |
| 43 | L26 | Clôtures du mois et de l'exercice : |
| 44 | L26 | Chaque mois et chaque exercice de l'établissement ont |
| 45 | L26 | Elle additionne les montants de leurs clôtures du |
| 46 | L21 L26 | Grands totaux perpétuels de l'établissement, en centimes, depuis |
| 47 | L21 L26 | ventes TTC, avoirs en moins ; ventes en |
| 48 | L21 L26 | TTC et TVA par taux (à Saint-Martin, par |
| 49 | L21 L26 | acomptes ; débours ; taxe de séjour ; |
| 50 | L21 L26 | dépôts de garantie reçus, rendus et gardés ; |
| 51 | L21 L26 | encaissements par mode, contre-passations déduites ; |
| 52 | L21 L26 | crédits d'avoir utilisés ; remboursements de détaxe. |
| 60 | L24 | Menus : |
| 61 | L24 | Le menu des relevés de caisse s'appelle « |
| 62 | L24 L36 | Dans l'espace d'administration, la page « Les caisses |
| 92 | L01 | Mode d'entraînement de la caisse : aucun. La |

#### `catalogue.md` (10)

| Ligne | Lots donnés par le registre | Extrait |
| --- | --- | --- |
| 20 | L13 L31 | Dans un établissement de Saint-Martin, la fiche d'un |
| 24 | L15 L16 | Article fabriqué ou préparé par l'entreprise (pain, plat, |
| 25 | L15 L16 | tout établissement en crée au catalogue, à côté |
| 26 | L15 L16 | il se vend à son prix TTC et |
| 27 | L15 L16 | sa vente est une livraison de biens, sauf, |
| 28 | L15 L17 | il n'a jamais de stock : la base |
| 29 | L15 | sa référence suit la règle des références des |
| 30 | L30 | Dans un établissement qui a coché « Restauration |
| 31 | L32 | Dans un établissement qui a coché « Chantiers |
| 44 | L43 | Quand la liste des produits montre une marge |

#### `charges-et-tva.md` (35)

| Ligne | Lots donnés par le registre | Extrait |
| --- | --- | --- |
| 12 | L34 | Charges et TVA : dans toute société, cabinet |
| 64 | L34 L35 | Société mixte : prorata de déduction (décision du |
| 65 | L34 L35 | Est mixte une société au réel normal ou |
| 66 | L34 L35 | Chaque ligne de ses charges dit à quelles |
| 67 | L34 L35 | Le prorata d'une année civile est le rapport |
| 68 | L34 L35 | Le prorata est le rapport de ses deux |
| 69 | L34 L35 | En cours d'année, une ligne prend le prorata |
| 70 | L34 L35 | L'année finie, le prorata définitif se calcule ; |
| 71 | L34 L35 | L'option de L. 223-15 et les secteurs distincts |
| 72 | L34 L35 | Le prorata, le prévisionnel, la marque « mixte |
| 73 | L34 L35 | Le prorata, son prévisionnel, ses confirmations et ses |
| 107 | L35 | Page « TVA » |
| 108 | L35 | Elle est dans l'espace de la société et |
| 109 | L35 | Elle porte le bloc du crédit de TVA |
| 110 | L35 L60 | Déclaration de TVA (CA3) |
| 111 | L35 L60 | Le cabinet lié prépare la CA3 de la |
| 112 | L35 L60 | Circuit : à préparer, préparée, validée et envoyée |
| 113 | L35 L60 | Seul le propriétaire donne l'accord de la société |
| 114 | L35 L60 | Une CA3 préparée fige ses montants ; si |
| 115 | L35 L60 | Une CA3 qui attend l'accord entre dans l'« |
| 116 | L35 L60 | Chaque geste du circuit porte son jeton de |
| 117 | L35 | CA3 notée : une société sans cabinet lié, |
| 118 | L35 | Seuls le propriétaire et l'expert-comptable déclaré qui voit |
| 119 | L35 | La période est alors déclarée, et sa ligne |
| 120 | L35 L60 | Elle reprend les montants enregistrés que compte `TvaDeLaPeriode` |
| 121 | L35 L60 | chaque base et chaque taxe sur la ligne |
| 122 | L35 L60 | une vente sur la marge, dépôt-vente compris : |
| 123 | L35 L60 | les débours n'entrent dans aucune ligne ; une |
| 124 | L35 L60 | une charge de sous-traitance de travaux autoliquidée : |
| 125 | L35 L60 | Arrondi : tout se calcule et s'enregistre en |
| 126 | L35 L60 | chaque base et chaque taxe de chaque ligne, |
| 127 | L35 L60 | la taxe de chaque ligne de taux est, |
| 128 | L35 L60 | ses totaux sont les sommes de ces lignes |
| 129 | L35 L60 | la ligne 22 de la déclaration suivante reprend |
| 130 | L35 L60 | l'écart entre la TVA nette en centimes et |

#### `comptes-et-equipe.md` (7)

| Ligne | Lots donnés par le registre | Extrait |
| --- | --- | --- |
| 64 | L04 L34 | « Charges : déposer mes notes de frais |
| 65 | L04 L15 | « Articles fabriqués : créer et modifier », |
| 66 | L04 L42 | « Livre de police : inscrire un rachat |
| 67 | L35 L36 L52 | Finances, TVA de la société et « Mon |
| 68 | L52 | Dans « Mon cabinet », l'administrateur de tous |
| 69 | L52 | Répond à une question du cabinet sur une |
| 70 | L71 L74 | Paie et foyer fiscal du dirigeant : côté |

#### `emails-audit-fichiers.md` (4)

| Ligne | Lots donnés par le registre | Extrait |
| --- | --- | --- |
| 45 | L28 L34 L59 | Exports : les éditions et les listes s'exportent |
| 46 | L28 L34 L59 | Tout CSV et tout tableur fait précéder d'une |
| 47 | L28 L34 L51 L59 | Chaque export s'inscrit au journal d'audit de la |
| 48 | L35 | Le téléchargement de l'état de la TGCA (PDF |

#### `facture-electronique.md` (11)

| Ligne | Lots donnés par le registre | Extrait |
| --- | --- | --- |
| 14 | L38 | Facture électronique (SUPER PDP) : toute société, cabinet |
| 15 | L38 L39 | Toute société qui a au moins un établissement |
| 16 | L38 | Une société dont aucun établissement n'est dans un |
| 17 | L40 L56 | Le cabinet peut recevoir, pour ses dossiers non |
| 38 | L39 L41 | Acomptes : une facture d'acompte se transmet comme |
| 50 | L39 L41 | Hors du dispositif (décision du 08/12/2026) : |
| 51 | L39 L41 | Une ligne exonérée par un motif des anciens |
| 52 | L39 L41 | Un établissement de Guyane, de Mayotte, de Saint-Martin, |
| 53 | L39 L41 | Les débours, la taxe de séjour et les |
| 54 | L39 L41 | Une ligne d'article fabriqué ou préparé par l'entreprise |
| 55 | L39 L43 | Une ligne sur la marge se transmet sans |

#### `isolation-et-lectures.md` (32)

| Ligne | Lots donnés par le registre | Extrait |
| --- | --- | --- |
| 22 | L06 | Aucun identifiant interne (`id`) d'une ligne ne sort |
| 23 | L03 L11 | Une donnée d'un établissement qui dit quelque chose |
| 24 | L03 L06 | Une référence vers une ligne qu'un compte ne |
| 33 | L48 L49 | Les tables d'un lien entre un cabinet et |
| 34 | L48 L53 | Dans un cabinet, chaque dossier est isolé : |
| 35 | L49 | Les comptes d'un cabinet appartiennent au cabinet et |
| 37 | L03 | Seules lectures permises hors de l'établissement ou de |
| 54 | L08 L10 L21 L35 L36 L37 L38 L39 L45 L50 | Société : |
| 55 | L21 | l'existence d'une première vente de la société ; |
| 56 | L08 | les destinataires des notifications ; |
| 57 | L38 L39 | les SIRET, adresses de réception SUPER PDP, codes |
| 58 | L37 | à l'étape 5, les écritures et les documents |
| 59 | L35 | pour savoir si la TVA d'un écran compte |
| 60 | L35 L36 | dans l'« À faire » de l'espace de la société, pour |
| 61 | L45 | le cumul, en centimes HT, des ventes à |
| 62 | L35 | le prorata de déduction d'une société qui fait |
| 63 | L10 L35 | les cumuls de la franchise en base de |
| 64 | L35 | au remboursement forfaitaire agricole, la liste des encaissements |
| 65 | L35 | les CA3 notées par la société, données de |
| 66 | L35 | l'état de la TGCA d'une société qui a |
| 67 | L36 | dans l'espace de la société, les écrans « |
| 68 | L36 L50 | sur la page « Ventes et achats » |
| 99 | L52 | « Mon cabinet » d'une société liée, tant |
| 100 | L52 | du cabinet lié, son identité, son état de |
| 101 | L70 | la production que le cabinet tient sur ce |
| 102 | L71 L74 | les données de paie et le foyer fiscal |
| 103 | L52 | les fils de messages du dossier, selon les |
| 111 | L84 | Éditeur : l'examen exceptionnel d'un SIREN. |
| 112 | L09 L11 L48 | Pour un même SIREN : |
| 113 | L09 L48 | l'existence d'une autre inscription (sans jamais son identité), |
| 114 | L48 | quand ce SIREN est celui d'une société inscrite |
| 115 | L09 L11 | l'existence d'un code d'établissement d'une autre société qui |

#### `paiements-et-avoirs.md` (20)

| Ligne | Lots donnés par le registre | Extrait |
| --- | --- | --- |
| 21 | L04 L22 | Qui encaisse : |
| 22 | L04 L22 | Un compte autorisé à vendre dans l'établissement, le |
| 23 | L21 L22 | Acompte : |
| 24 | L21 L22 | Un acompte reçu avant la facture est un |
| 25 | L21 L22 | Paiement reçu avant tout document de sa vente |
| 26 | L21 L22 | reçu avant la livraison ou la prestation, c'est |
| 27 | L21 L22 | reçu après, il règle la facture, ou le |
| 28 | L21 L22 | exemples : un virement de 1 200,00 € |
| 45 | L22 L32 | Retenue de garantie (établissement « Chantiers », décision |
| 46 | L22 L32 | C'est la dernière part du dû de sa |
| 47 | L22 L32 | Son encaissement rend exigible la TVA de sa |
| 48 | L33 | Dépôts de garantie (établissement « Location », décision |
| 49 | L33 | Un dépôt reçu ou rendu n'est ni une |
| 50 | L33 | Il désigne son contrat de location et son |
| 51 | L33 | La part gardée l'est avec son motif, par |
| 52 | L33 | pour un dommage au bien loué, une indemnité |
| 53 | L33 | pour régler une facture restée due du même |
| 54 | L33 | le reste se rend (voir l'exemple de « |
| 55 | L08 L33 | Chaque geste porte le jeton du dépôt gardé |
| 56 | L33 | Un dépôt enregistré par erreur se corrige par |

#### `prix-et-tva.md` (62)

| Ligne | Lots donnés par le registre | Extrait |
| --- | --- | --- |
| 17 | L10 L16 | Lois fiscales : tout code de fiscalité, de |
| 18 | L10 L16 | Une loi à venir déjà publiée s'applique d'elle-même |
| 22 | L16 | Prix et TVA des ventes : seul le |
| 23 | L15 L16 | Le prix TTC d'un article fabriqué ou préparé |
| 95 | L21 L22 | Acomptes |
| 96 | L21 L22 | La TVA d'un acompte reçu avant la facture, |
| 97 | L22 L25 | Les acomptes d'un devis se répartissent sur ses |
| 98 | L22 L25 | Les biens et les services portent leur TVA |
| 99 | L21 L22 | La facture finale se calcule comme toute vente, |
| 100 | L21 L22 | Ses acomptes s'y répartissent de nouveau, en cumul, |
| 101 | L21 L22 | La TVA qui reste à chaque taux, exigible |
| 102 | L21 L22 | Le TTC d'une facture finale n'est jamais inférieur |
| 103 | L21 L22 | Exemples : |
| 104 | L21 L22 | un devis de 1 000,00 € TTC à |
| 105 | L21 L22 | un devis de 1 100,00 € (1 000,00 |
| 106 | L32 | Chantiers (établissement « Chantiers », décision du 08/12/2026) |
| 107 | L32 | Une facture de situation facture l'avancement depuis la |
| 108 | L32 | La TVA et le HT de chaque ligne |
| 109 | L32 | Un avoir sur une situation dit, pour chaque |
| 110 | L32 | La retenue de garantie est au plus 5 |
| 111 | L32 | Elle ne change ni le TTC, ni la |
| 112 | L32 | Les acomptes d'un chantier s'imputent sur ses situations |
| 113 | L32 | Exemple : un devis de 20 000,00 € |
| 114 | L16 L22 L35 | Biens et services |
| 115 | L16 L22 L35 | Une ligne de produit ou d'article fabriqué ou |
| 116 | L16 L22 L35 | Une livraison de biens a sa TVA exigible |
| 117 | L16 L22 L35 | Exemple : un banquet de 2 200,00 € |
| 127 | L31 L33 | Sommes hors vente |
| 128 | L16 L21 | Débours : toute facture, dans tout établissement, peut |
| 129 | L31 | Taxe de séjour au réel (établissement « Hébergement |
| 130 | L31 | l'établissement saisit, pour chaque catégorie et chaque période, |
| 131 | L31 | tarif proportionnel par personne, pour chaque nuit = |
| 132 | L31 | chaque ticket ou facture d'hébergement porte une ligne |
| 133 | L31 | sont exonérés les mineurs, les saisonniers employés dans |
| 134 | L31 | PILIQI établit l'état de chaque période, avec ce |
| 135 | L31 | exemples : deux adultes et un enfant, trois |
| 136 | L31 | Taxe de séjour au forfait (mêmes établissements) : |
| 137 | L33 | Dépôts de garantie (établissement « Location ») : |
| 138 | L33 | pour un dommage au bien loué, c'est une |
| 139 | L33 | pour régler une facture restée due du même |
| 140 | L33 | le reste se rend ; |
| 141 | L33 | exemple : dépôt de 500,00 €, loyer impayé |
| 142 | L43 | TVA sur la marge (biens d'occasion) |
| 143 | L43 | Hors franchise en base, se taxent de plein |
| 144 | L43 | Taux : celui que le bien aurait neuf |
| 145 | L43 | Base, objet par objet : la marge d'une |
| 146 | L43 | Le prix d'achat est celui que facture le |
| 147 | L43 | Une marge négative donne une base nulle et |
| 148 | L43 | Un objet dont le prix d'achat n'a aucune |
| 149 | L43 | Calcul : la ligne se calcule une seule |
| 150 | L43 | Sa TVA est sa base (sa marge, zéro |
| 151 | L43 | Les lignes sur la marge se totalisent à |
| 152 | L43 | Exemples à 20 % en métropole : acheté |
| 153 | L43 | La ligne garde sa marge, son taux, sa |
| 154 | L43 | Option pour le régime général : la case |
| 155 | L43 | Aucun document que voit le client ne montre |
| 156 | L44 | Dépôt-vente : un objet déposé se vend seulement |
| 157 | L44 | Globalisation : un réglage daté de la société, |
| 158 | L44 | La ligne n'a alors ni marge ni TVA |
| 159 | L44 | À la clôture de la période, un relevé |
| 160 | L44 | C'est une des exceptions écrites à la règle |
| 161 | L44 | L'option pour le régime général et la globalisation |

#### `societe-et-etablissements.md` (50)

| Ligne | Lots donnés par le registre | Extrait |
| --- | --- | --- |
| 33 | L09 L11 | Premier établissement : |
| 34 | L09 L11 | Sur la page du lien d'inscription, une fois |
| 35 | L09 L11 | Pour une société invitée par un cabinet d'expertise |
| 36 | L09 L11 | Un établissement en diffusion partielle (nom et adresse |
| 37 | L09 L11 | Un commerçant ambulant, un artisan qui travaille chez |
| 38 | L11 | Création des autres établissements : |
| 39 | L11 | Ils se créent dans l'espace d'administration de la |
| 40 | L11 | Le SIRET, à clé de contrôle valide, actif |
| 41 | L11 | À la création, PILIQI propose la liste des |
| 42 | L11 | Aucun établissement ne rejoint une société par la |
| 43 | L02 L09 L10 L11 L16 | Territoires : |
| 44 | L02 L10 L11 | Les territoires de la TVA sont la métropole, |
| 45 | L02 L11 L16 | Guyane et Mayotte entrent dans PILIQI : la |
| 46 | L02 L11 L16 | Saint-Martin, Saint-Barthélemy et Saint-Pierre-et-Miquelon entrent dans PILIQI (décision |
| 47 | L09 L11 | Les entreprises de Nouvelle-Calédonie, de Polynésie française et |
| 48 | L83 | L'abonnement (étape 12) compte les établissements de toute |
| 55 | L10 L21 | Numéro d'identification TGCA (décision du 08/12/2026) : il |
| 79 | L11 L21 L22 L23 | Établissements : |
| 80 | L11 | Chacun garde sa caisse, ses stocks, ses ventes, |
| 81 | L11 L21 | Il a un code court, unique dans la |
| 82 | L22 L23 | Un retour ou un paiement se fait dans |
| 83 | L03 L09 | SIREN : il ne change jamais. |
| 84 | L09 | Une inscription faite sous un SIREN erroné se |
| 85 | L84 | Une erreur ou une usurpation de SIREN d'une |
| 86 | L23 L84 | Cet avoir de régularisation se fait comme tout |
| 87 | L21 L84 | La facture rectificative, émise par un compte autorisé |
| 88 | L22 L84 | La contre-passation d'un paiement de la facture régularisée |
| 139 | L09 L11 L46 | Code d'activité : |
| 140 | L09 L11 L46 | PILIQI lit et garde le code d'activité de |
| 141 | L09 L11 L46 | Il ne bloque que le cabinet d'expertise comptable |
| 143 | L11 | Activités de l'établissement (décision du 08/12/2026) : six |
| 144 | L11 | Elles se cochent à la création de l'établissement, |
| 145 | L11 | Les six cases : |
| 146 | L11 L17 | « Revente d'articles » : produits suivis en |
| 147 | L11 L42 | « Objets d'occasion », qui exige « Revente |
| 148 | L11 L30 | « Restauration » : « Sur place » |
| 149 | L11 L31 | « Hébergement » : nuitées, taxe de séjour, |
| 150 | L11 L32 | « Chantiers » : chantiers, factures de situation, |
| 151 | L11 L33 | « Location » : contrats de location à |
| 152 | L11 L15 | Ce qu'a tout établissement, sans case : services |
| 153 | L04 L11 | Les autorisations d'établissement se rangent en deux familles, |
| 154 | L11 L17 | Un établissement qui n'a pas coché « Revente |
| 156 | L09 L11 | Limites connues, dites à l'inscription ou à la |
| 157 | L09 L11 | feuilles de soins électroniques et tiers payant (santé, |
| 158 | L09 L11 | taximètre : le taxi garde son taximètre et |
| 159 | L09 L11 | tabac, jeux d'argent, presse, timbres et titres de |
| 160 | L09 L11 | fiche individuelle de police des clients étrangers d'un |
| 161 | L09 L11 L45 | octroi de mer en Guyane et à Mayotte |
| 162 | L09 L11 | à Saint-Martin, à Saint-Barthélemy et à Saint-Pierre-et-Miquelon : |
| 163 | L09 L11 | TVA des services achetés à l'étranger par une |

#### `territoires-et-ventes-hors-de-france.md` (61)

| Ligne | Lots donnés par le registre | Extrait |
| --- | --- | --- |
| 15 | L02 L10 L11 L16 L21 L22 L31 L35 | Territoires |
| 16 | L02 L10 L11 | Territoires de la TVA (décision du 08/12/2026) : |
| 17 | L02 L11 L16 | Guyane et Mayotte (décision du 08/12/2026) : la |
| 18 | L16 L21 | Saint-Martin, Saint-Barthélemy et Saint-Pierre-et-Miquelon (décision du 08/12/2026) : |
| 19 | L16 L21 | Pour les trois : aucune ligne de TVA, |
| 20 | L16 L21 | Saint-Martin : chaque ligne porte la taxe générale |
| 21 | L16 L21 | Taux, dans une liste datée : 4 % |
| 22 | L16 L21 | Une ligne ne se vend sans TGCA qu'avec |
| 23 | L16 L21 | expédition par l'établissement, ou sur son ordre, à |
| 24 | L16 L21 | livraison à un assujetti pour son stock, jamais |
| 25 | L16 L21 | livraison d'un article fabriqué, transformé, extrait, cultivé ou |
| 26 | L16 L21 | première livraison après importation d'un bien que la |
| 27 | L16 L21 | service non utilisé à Saint-Martin, à un preneur |
| 28 | L16 L21 | exonération des art. 253 et 253 bis, choisie |
| 29 | L16 L31 | Hébergement : nuitée à 4 %, sans taxe |
| 30 | L22 L35 | Exigibilité : à l'encaissement, biens compris, sauf option |
| 31 | L35 | État de la TGCA : un état de |
| 32 | L35 | Mensuel, ou trimestriel au choix quand la TGCA |
| 33 | L35 | Il reprend, depuis les montants enregistrés, les lignes |
| 34 | L35 | Arrondi, exception écrite (voir « Prix et TVA |
| 35 | L35 | Document de travail, en PDF et en Excel, |
| 36 | L31 | Saint-Barthélemy et Saint-Pierre-et-Miquelon : aucune taxe sur les |
| 37 | L31 | Un établissement « Hébergement » ajoute à la |
| 38 | L31 | Exonérés, par une case du document : à |
| 39 | L31 | Le numéro d'enregistrement à 13 chiffres d'un meublé |
| 40 | L31 | PILIQI établit l'état de chaque mois (nuitées, prix |
| 41 | L16 L21 | Depuis ces collectivités, un service taxé là où |
| 42 | L16 L21 | Siège de la société hors des territoires de |
| 43 | L16 L21 | Siège dans un territoire de la TVA : |
| 45 | L16 L21 | Ventes hors de France : les natures qui |
| 46 | L16 L21 | Natures d'opération |
| 47 | L16 L21 | La nature d'opération de la facture (vente en |
| 48 | L16 L21 | Sinon la vente reste à la TVA française. |
| 49 | L16 L21 | Territoire tiers (CIBS L. 112-2) : hors du |
| 50 | L16 L21 | Un client professionnel des trois collectivités, sans n° |
| 51 | L16 L21 | Dans un établissement de ces collectivités, la livraison |
| 52 | L16 L21 | Pour la TVA, les cinq territoires de L. |
| 53 | L16 L21 | « Livraison vers un autre territoire français » |
| 54 | L16 L21 | Dans un établissement de la Guadeloupe, de la |
| 55 | L16 L21 | Un service de la règle générale à un |
| 56 | L45 | Vente à distance dans l'Union (décision du 08/12/2026 |
| 57 | L45 | Les ventes à distance de biens à des |
| 58 | L45 | Le propriétaire coche la case datée « Le |
| 59 | L45 | PILIQI prévient à 8 000 € sur l'année |
| 60 | L45 | Dans un établissement, l'avertissement et le refus ne |
| 61 | L45 | Exemples : 9 500 € vendus en Belgique |
| 62 | L21 | Une boutique en ligne en France vend comme |
| 63 | L21 | Preuves d'export et de livraison |
| 64 | L21 | Les références des preuves d'export et de livraison |
| 65 | L21 | Un export vers un territoire tiers sans sa |
| 66 | L21 | Sans preuve de sortie 150 jours après la |
| 67 | L21 | Une expédition hors de Saint-Martin sans TGCA (art. |
| 68 | L04 L21 | Noter ces preuves, comme le n° du bordereau |
| 69 | L04 L21 | Le propriétaire et les responsables de l'établissement l'ont |
| 70 | L24 | Détaxe |
| 71 | L24 | Le ticket reste à la TVA française ; |
| 72 | L24 | La TVA n'est régularisée qu'après le visa, dont |
| 73 | L24 | Jusque-là, le ticket attend son visa dans l'« |
| 74 | L24 | Au visa noté, la vente devient une exportation |
| 75 | L08 L24 | Le visa et le remboursement au voyageur portent |
| 76 | L24 L35 | Exemple : un ticket de 1 200,00 € |

#### `tva-exigible-et-regimes.md` (37)

| Ligne | Lots donnés par le registre | Extrait |
| --- | --- | --- |
| 33 | L22 L35 | La TVA exigible d'un encaissement se calcule une |
| 34 | L22 L35 | Parts d'un document, dans cet ordre : chaque |
| 35 | L22 L35 | Pour chaque part k : P(k), son TTC, |
| 36 | L22 L35 | E est le cumul des paiements du document, |
| 37 | L22 L35 | Après chaque événement (paiement, contre-passation, avoir, utilisation d'un |
| 38 | L22 L35 | C(0) = 0 et C(k) = arrondi(E' × |
| 39 | L22 L35 | la TVA cumulée de k est arrondi(V(k) × |
| 40 | L22 L35 | la base HT cumulée de k est sa |
| 41 | L22 L35 | Chaque événement garde, par part et par taux, |
| 42 | L22 L35 | Seule la TVA des parts de services devient |
| 43 | L22 L35 | Avoir sur un document de services : la |
| 44 | L22 L35 | Crédit resté au client : R est la |
| 45 | L22 L35 | Tant qu'il n'est pas utilisé, il garde sa |
| 46 | L22 L35 | La part exigible cumulée d'un document est celle |
| 47 | L22 L35 | À une contre-passation, le crédit disponible du client |
| 48 | L22 L35 | Exemples, en euros : |
| 49 | L22 L35 | main-d'œuvre de 120,00 € TTC à 20 % |
| 50 | L22 L35 | réparation de 60,00 € (TVA 10,00 €) et |
| 51 | L22 L35 | la même facture payée 100,00 €, puis la |
| 52 | L22 L35 | la même facture payée 70,00 € (réparation 42,00 |
| 53 | L22 L35 | Saint-Martin : facture de 1 040,00 € à |
| 65 | L10 L35 | Rythme de la CA3 |
| 66 | L10 L35 | Au réel normal, il se choisit dans les |
| 67 | L10 L35 | PILIQI compte ces seuils en HT, sur les |
| 68 | L10 L35 | Le passage au mensuel est d'office, dès le |
| 69 | L10 L35 | Quand les ventes que PILIQI voit franchissent un |
| 70 | L10 L35 | L'option pour le mensuel prend effet le premier |
| 72 | L10 L35 | Fin du régime simplifié |
| 73 | L10 L35 | PILIQI n'offre pas le régime simplifié d'imposition, supprimé |
| 74 | L10 L35 | Exercice civil : la dernière CA12, celle de |
| 75 | L10 L35 | Exercice ouvert en 2026 et clos entre janvier |
| 76 | L10 L35 | la dernière CA12E, à déposer dans les 3 |
| 77 | L10 L35 | la première CA3, au titre du premier mois |
| 78 | L10 L35 | l'acompte de juillet 2027, dû seulement pour une |
| 79 | L10 L35 | aucun acompte en décembre 2027. |
| 80 | L10 L35 | Jusqu'à cette clôture, la page TVA montre la |
| 81 | L10 L35 | PILIQI demande la date de clôture de l'exercice |

#### `CLAUDE.md` (32)

| Ligne | Lots donnés par le registre | Extrait |
| --- | --- | --- |
| 3 | L01 | 1. Jamais de raccourci : pas de `// ...`, |
| 4 | L03 | 2. À chaque modification, vérifier l'isolation des sociétés |
| 5 | L03 | Modèles : tout modèle de données d'un établissement |
| 6 | L03 | Requêtes : toute requête qui contourne `EtablissementScope` ou |
| 7 | L03 L07 | Règles `unique`/`exists` : limitées à l'établissement ou à |
| 8 | L09 | Le refus d'inscrire un SIREN déjà pris, qui |
| 9 | L48 | À l'invitation d'un cabinet d'expertise comptable, le fait |
| 10 | L48 | À cette même invitation, quand ce SIREN est |
| 11 | L50 | À la déclaration de l'expert-comptable d'une société, le |
| 12 | L50 | Aucune règle d'unicité ne porte, hors de la |
| 13 | L03 | Clés : en base, toute référence d'une table |
| 14 | L13 L14 L15 L17 | Fiches : une action qui reçoit une fiche |
| 15 | L01 CT1 | 3. Tests : Claude ne lance aucun test |
| 16 | L01 | 4. Si un test échoue dans la CI, |
| 18 | L03 CT1 | 6. Semis : arrêté. Aucun lot ne crée |
| 19 | L01 | 7. Types : jamais de `@var`, `@phpstan-var` ni |
| 20 | L06 L86 | 8. Écrans et gestes : pas de maquette, |
| 192 | L03 L09 L11 L84 | Logiciel indépendant (SaaS) vendu à des entreprises — |
| 193 | L03 | Chaque société est strictement isolée des autres, et |
| 194 | L06 | Aucun écran ni aucun message du panneau d'un |
| 202 | L01 | Vocabulaire (décision du 07/12/2026) : PILIQI parle d'établissements, |
| 203 | L03 L04 L21 L22 L24 L49 L50 | Le propriétaire ne vend que dans les établissements |
| 204 | L03 L11 L13 L14 L15 L21 L23 | Une facture émise ne change plus jamais et |
| 205 | L16 L21 L31 | Toute vente (ticket, facture, avoir ou devis) se |
| 206 | L16 L21 L26 L35 | Les montants se calculent en centimes entiers, et |
| 207 | L30 L35 | Une ligne « Sur place » d'un établissement |
| 208 | L17 L19 L42 | Un produit suivi en stock naît seulement de |
| 209 | L09 L10 L21 | Aucune opération commerciale réelle avant la validation de |
| 210 | L02 L26 L80 | Le calendrier d'un établissement est celui de son |
| 211 | L08 L17 L21 L22 L23 L24 L25 L26 L27 L33 L35 | Chaque émission, vente à la caisse, émission de |
| 212 | L06 | Une erreur métier s'affiche partout en alerte claire, |
| 213 | L01 L02 | Les instants s'enregistrent, se comparent et se calculent |
