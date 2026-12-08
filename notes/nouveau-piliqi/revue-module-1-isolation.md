# Revue de la sécurité de l'isolation, module 1 de la maquette (tête bdef59b3)

## Résumé

1. **Faille.** Le rejeu d'un jeton (`serveur.js:167-172`) rend le résultat enregistré sans refaire ni le contrôle de la portée ni celui de l'autorisation, que les gestes du module 1 font tous dans leur action. Exemples : un administrateur dont l'accès ne comprend plus l'établissement reçoit l'identifiant, le rôle actuel et l'`etablissement_id` d'un compte qu'il ne voit plus ; un responsable redevenu vendeur reçoit l'identifiant d'un autre vendeur, qui est aussi son premier mot de passe. Le défaut vaudra pour chaque futur geste à jeton.
2. **Important.** LP-16 (`lectures-permises.js:126-131`) répond différemment pour un établissement de la société hors de la portée (le propriétaire) et pour un établissement absent (Introuvable) : c'est un oracle d'existence. Le test `lectures-permises.test.js:144` affirme ce comportement.
3. **Important, à soumettre à l'éditeur.** Un administrateur d'une sélection peut changer le code d'un établissement de sa portée. Le refus « Un établissement de la société a déjà ce code. » lui apprend le code et l'existence d'établissements hors de sa portée.
4. **Important.** Le contrôle C7 ne voit pas les lectures sans portée qu'un écran peut faire par `Demonstration.comptes()`, `FICTIF.generer()`, `__piliqi.lire` ou `globalThis['…']`. Vérifié sur une copie : C7 reste vide.
5. **Important, à trancher par l'éditeur.** Les `id` viennent d'un compteur par table, commun à toutes les sociétés. Chaque société reçoit les siens et compte ainsi ce que les autres créent : 2 comptes et 8 entrées du journal d'audit entre deux gestes de la société B. Dans la maquette, l'`uuid` se calcule depuis l'`id`.
6. **Mineurs.** Le tirage de l'identifiant de connexion est prévisible et dit si une valeur est prise ailleurs ; `?test=1` ouvre `__piliqi.lire` sans portée dans la page publique ; la maquette écrit `'users'` là où `cahier/2` écrit `'utilisateur'` ; trois mutants survivent faute de test (M03, M04, M28).
7. Ce qui tient : la validation de la session, les politiques de lecture, LP-01 et les clés composées des 19 tables. Les clés simples vers `users` ne laissent rien fuir au module 1. Au départ, `node --test 'tests/base/*.test.js'` donne 2006 tests passés, 0 en échec.

---

## Méthode

- J'ai lu les règles (point 2 de `CLAUDE.md`, `isolation-et-lectures.md`, `comptes-et-equipe.md`, `cabinets.md`, `societe-et-etablissements.md`), les sections 1.6 à 1.9, 1.13 à 1.15 et « Module 1 » du plan, puis le code et les tests nommés.
- J'ai écrit neuf sondes (`sondes/s1` à `s9`, chemins plus bas). Chacune ouvre une page par `tests/base/plateau.js` de la copie de travail, sans rien y modifier, et rejoue un scénario. Chaque constat ci-dessous a été vu en sortie de sonde.
- J'ai lancé 30 mutations ciblées sur une copie à part (`git worktree`, dossier `mutants/`), avec toute la suite de la base pour chacune. Une seconde copie (`c7-essai/`) a servi à l'essai de C7, à M03 et M04 et à la sonde 7. Une troisième copie jetable (`m28-essai/`) a servi à la sonde 9 sous M28. J'ai retiré les trois copies à la fin ; la copie de travail n'a pas été modifiée.

---

## Constats

### F1 · Faille · Le rejeu d'un jeton contourne la portée et l'autorisation

- **Où**
  - `demo/base/serveur.js:163-173` (`executer`). Quand une trace existe pour le même jeton, le même compte, le même geste et la même empreinte, le serveur rend `definition.rejouer(tx, deja, session, outils)` sans appeler l'action.
  - Or tous les gestes du module 1 ont `autorisation: null` : la recherche de la cible dans la portée (`compteVise`, `etablissementVise`) et le contrôle de l'autorisation se font **dans l'action**.
  - Les fonctions `rejouer` de `compte.creer` (`gestes/m01.js:350-355`) et de `administrateur.creer` (`gestes/m01.js:944-947`) lisent par `tx.un` et `identifiantDu`, sans `outils.lire`.
- **Scénario 1, perte de portée** (`sondes/s1-rejeu.js`)
  1. Le propriétaire coche « nommer les responsables » à l'administrateur de tous les établissements (AT).
  2. AT crée « Rita Resp », responsable de A2, avec le jeton J. Il reçoit l'identifiant 44615991.
  3. Le propriétaire réduit l'accès de AT à A1, puis fait de Rita une vendeuse.
  4. AT ne la voit plus : `Lire.un('users', id)` et `Lire.un('etablissements', A2)` rendent `null`.
  5. La même demande avec un jeton neuf rend `page.introuvable`, comme un établissement absent.
  6. **Le rejeu avec J rend `ok: true`**, avec `{ id: 4013, identifiant: "44615991", role: "vendeur", nom: "Rita Resp", etablissement_id: 3002 }`. La confirmation dit : « Vendeur Rita Resp créé. Son identifiant est 44615991 ; c'est aussi son premier mot de passe… ».
  7. AT apprend donc le rôle **actuel**, que le propriétaire a changé après sa perte de portée. Il apprend aussi que le compte existe, avec son établissement hors de sa portée.
- **Scénario 2, perte de droits** (`sondes/s6-rejeu-retrograde.js`)
  1. Le responsable de A1 crée un vendeur avec le jeton J.
  2. Le propriétaire fait de ce responsable un vendeur. Sa session tient toujours, et il ne lit plus que son propre identifiant.
  3. Une demande neuve est refusée : « Votre compte n'a pas l'autorisation « Gérer les vendeurs et les observateurs de l'établissement » ».
  4. **Le rejeu avec J rend l'identifiant 24001791 du vendeur**, qui est aussi son mot de passe tant que `mot_de_passe_est_l_identifiant` reste vrai. Dans PILIQI, ce sont les moyens de connexion d'un autre compte.
- **Ce qui est enfreint**
  - « Une donnée hors portée se traite exactement comme une donnée absente » (`CLAUDE.md`, isolation).
  - `comptes-et-equipe.md:20` : un identifiant ne se montre à un administrateur que par un geste inscrit au journal d'audit. Le rejeu n'inscrit rien, comme les tests de `jetons.test.js` le vérifient.
- **Portée du défaut**
  - Les jetons sont rangés par société (`actions_traitees_de_la_societe`) ou par établissement (`actions_traitees`) : rien ne passe d'une société à l'autre.
  - En revanche, tout geste à jeton futur (vente, émission, paiement, avoir, clôture…) dont l'action contrôle elle-même portée et autorisation aura le même défaut.
- **Correction proposée**
  - Dans `executer`, avant de rejouer, refaire le contrôle du geste et ne rendre le résultat que si la session voit encore la cible. Deux voies :
    - (a) chaque définition à jeton déclare `cible(donnees, outils)`, qui lève Introuvable ou RefusAutorisation exactement comme l'action, et que le serveur appelle avant `rejouer` ;
    - (b) `rejouer` reçoit `outils.lire`, ne lit que par lui, lève Introuvable quand la ligne n'est plus visible et refait le contrôle d'autorisation de l'action.
  - La voie (a) est plus sûre pour les modules suivants : le contrôle s'écrit une fois et sert à l'action comme au rejeu.
  - Écrire la règle dans le plan (1.9) et dans `cahier/3` : PILIQI fait de même, la politique est relue avant de rendre une action déjà traitée.
- **Tests qui le prouveraient**
  - Dans `jetons.test.js`, les deux scénarios ci-dessus, plus un rejeu après suspension puis réactivation de l'auteur.
  - Attendu : le rejeu rend exactement la réponse d'une demande neuve, `page.introuvable` dans le scénario 1 et `refus.autorisation` avec « Gérer les vendeurs et les observateurs de l'établissement » dans le scénario 2.
  - Rien n'est écrit, le compteur des appels compte un appel, la console reste vide.
  - Ajouter le rejeu aux `SONDES` de `isolation.test.js` : un jeton déjà traité, rejoué par une session qui ne voit plus la cible.

### F2 · Important · LP-16 est un oracle d'existence des établissements de la société

- **Où** : `demo/base/lectures-permises.js:126-131`. L'enveloppe publique `LP.destinatairesNotifications` (`:148-154`) passe tel quel l'`etablissement_id` de la demande. La seule vérification est « de la société de l'acteur ».
- **Scénario** (`sondes/s2-codes-et-lp16.js`), session du vendeur de A1 :
  - `LP.destinatairesNotifications({ evenement: 'premiere_connexion', etablissement_id: A2 })` rend `[{ user_id: 4001 }]` ;
  - avec `999999`, ou avec B1 d'une autre société, la réponse est `Introuvable`.
  - Le vendeur distingue ainsi un établissement de sa société qu'il ne voit pas d'un établissement absent. Il apprend aussi l'identifiant interne du propriétaire.
- **Ce qui l'affirme** : `tests/base/lectures-permises.test.js:144` attend `[pA]` pour A2. Corriger cette attente renforce l'isolation, ce n'est pas affaiblir un test.
- **Atteinte aujourd'hui** : aucun écran n'appelle LP-16. Seul `prevenir` (`gestes.js:267-288`) l'appelle, par `__base.lp`, avec un établissement que l'action a déjà trouvé dans la portée. Mais l'enveloppe `LP` est la lecture des écrans, et son contrat (plan 1.7 : « vérifie d'abord la session ») doit fermer ce chemin.
- **Correction** : l'enveloppe `LP.destinatairesNotifications` lève Introuvable pour tout `etablissement_id` que `Lire.un('etablissements', …)` ne rend pas. Plus simple encore, elle n'accepte plus ce paramètre, qui ne sert qu'à la vérification et que seul `prevenir` passe.
- **Test** : dans `lectures-permises.test.js`, A2 vu du vendeur de A1 rend la même erreur Introuvable, de même message, que `999999` et B1. `prevenir` continue de prévenir le propriétaire pour une création dans A2 par un administrateur dont l'accès comprend A2.

### F3 · Important, à soumettre à l'éditeur · Le code d'établissement est un oracle pour un administrateur d'une sélection

- **Où** : `gestes/m01.js:1216-1265` (`etablissement.modifier`). `CHAMPS_DE_LA_SOCIETE` (`:1160`) contient `code`. Dans l'espace de la société, `exigerLaGestionDesEtablissements(…, false)` (`:1241`) n'exige pas l'accès à tous les établissements. L'unicité `etablissements_societe_id_code_unique` porte sur la société.
- **Scénario** (`sondes/s2-codes-et-lp16.js`)
  1. Le propriétaire coche « Établissements : créer, modifier, fermer et rouvrir » à l'administrateur de la sélection {A1}.
  2. Cet administrateur ne voit pas A2 : `Lire.un` rend `null`, et LP-01 rend les codes `["A1"]`.
  3. Il demande que A1 prenne le code « A2 ». Refus `refus.etablissements.etablissements_societe_id_code_unique` : « Un établissement de la société a déjà ce code. »
  4. Le code « ZZ9 » passe.
  5. En essayant des codes courts (2 à 10 caractères, souvent trois lettres), il compte les établissements hors de sa portée et apprend leurs codes. `isolation-et-lectures.md` lui refuse « le nom, le nombre » d'un établissement hors de sa portée.
- **Ce qui est déjà fermé** : le même chemin par le SIRET, puisque `etablissement.creer` exige l'accès à tous (`:1080`).
- **Correction proposée** : exiger l'accès à tous les établissements pour changer `code` (et `nom`, par cohérence avec la création), comme pour `etablissement.creer` et `etablissement.activites`. L'administrateur d'une sélection garde les coordonnées, les mentions et les relances. C'est une règle d'autorisation nouvelle : à écrire dans `comptes-et-equipe.md` après accord de l'éditeur.
- **Test** : dans `gestes.test.js`, l'administrateur de la sélection {A1} ne change ni le code ni le nom de A1 et reçoit `refus.autorisation` (« accès à tous les établissements »). La réponse est la même, que le code voulu soit pris ou libre.

### F4 · Important · C7 ne voit pas les lectures sans portée qui passent par la démonstration

- **Où** : `outils/verifier.py:293-319`. Dans `app-*.js`, C7 ne cherche que `moteur`, `SCHEMA.tables`, `tx.` et `__base`.
- **Essai** sur la copie `c7-essai/`. J'ai ajouté à `demo/app-core.js` une fonction qui appelle :
  - `Demonstration.comptes()` : tous les comptes de toutes les sociétés, avec leur identifiant de connexion ;
  - `FICTIF.generer('2027-12-03')` : toutes les lignes fictives de toutes les sociétés ;
  - `window.__piliqi.lire('users')` ;
  - `globalThis['__ba' + 'se']`.

  `c7_lectures_directes` rend `[]`, avant comme après.
- **Pourquoi c'est important** : le module 1 doit encore rebrancher `pgComptes`, `pgMembre`, `pgEtabs`… (plan, « Écrans à rebrancher »). Un écran d'équipe qui prendrait `Demonstration.comptes()` montrerait les comptes des autres sociétés, et C7 laisserait passer.
- **Correction** : dans `app-*.js`, C7 refuse aussi :
  - `Demonstration.comptes` hors du code de « Qui regarde », que le plan met dans `demonstration.js` ;
  - `__piliqi` ;
  - `FICTIF` ;
  - `Persistance` ;
  - `Moteur` ;
  - `DECLENCHEURS` ;
  - `GESTES.declarer` ;
  - les accès calculés `globalThis[` et `window[`.

  Dans `demonstration.js`, C7 contrôle aussi `moteur` : `interdits[1:]` (`:313`) le saute.
- **Test** : un test Python de `verifier.py` (ou un cas de `run-all.sh`) écrit un faux `app-essai.js` avec chacun de ces appels et attend un échec C7 par appel.

### F5 · Important, à trancher par l'éditeur · Les `id` globaux comptent l'activité des autres sociétés

- **Où**
  - `moteur.js`, et plan 1.4 : un compteur par table, qui ne recule jamais, partagé par toutes les sociétés, comme une séquence PostgreSQL.
  - Les `id` sortent vers la page de trois façons : les résultats des gestes (`{ type, id }`), les lignes de `Lire` et LP-01.
- **Scénario** (`sondes/s4-compteurs.js`)
  1. Le propriétaire de B crée deux comptes, entre lesquels A crée deux comptes et se connecte trois fois.
  2. B reçoit les `id` 4013 puis 4016 : il en déduit que 2 comptes ont été créés ailleurs.
  3. Dans son journal d'audit, l'`id` saute de 10006 à 10015 : 8 entrées écrites ailleurs.
  4. Le vendeur de B1 lit l'`id` 3003 pour le seul établissement de sa société.
- **Dans la maquette** : l'`uuid` d'une ligne vaut `Empreinte.uuid('<table>:<id>')` (`demonstration.js:145`). On retrouve donc l'`id` depuis l'adresse d'une page en quelques millisecondes.
- **Règle concernée** : « ni nom, ni nombre, ni identifiant ». Dans PILIQI, une séquence PostgreSQL fera de même dès qu'un `id` atteint le navigateur (Livewire, adresses).
- **Décision à demander**
  - (a) Aucun `id` ne sort de la base vers un écran : les gestes rendent l'`uuid`, `Lire` et les LP rendent l'`uuid` à la place de l'`id`. Les uuid de la maquette se tirent d'une graine secrète du jeu de données, pas de l'`id`. PILIQI garde des uuid aléatoires.
  - (b) Ou bien l'éditeur accepte ce compte comme limite, écrite dans `cahier/6` (« ce que la maquette ne prouve pas ») et dans la règle.
- **Test, si (a)** : aucune réponse de `serveur` ni aucune ligne de `Lire` ou d'une LP ne contient de clé `id` ni de colonne `*_id`. On peut parcourir les réponses de la matrice de `gestes.test.js`.

### F6 · Mineur · L'identifiant de connexion tiré est prévisible et sert d'oracle d'unicité

- **Où** : `gestes.js:193-202`. `tirerIdentifiant(tx, graine)` avec `graine = empreinte:jeton` (`m01.js:320`, `:921`). La personne choisit le jeton et les données ; `Empreinte.sha256` est le SHA-256 standard.
- **Scénario** (`sondes/s3-identifiant.js`)
  1. La personne calcule d'avance les candidats 89338056 puis 29463354.
  2. Une autre société a l'identifiant 89338056.
  3. La création rend 29463354 : elle apprend que 89338056 est pris dans PILIQI.
  4. Viser une valeur donnée coûte environ 90 millions d'essais, soit environ 70 s sur un cœur (mesuré).
- **Ce qui est enfreint** : l'identifiant de connexion est une unicité de tout le logiciel, qu'« aucun écran ni aucun message ne révèle à un tiers ».
- **Portée** : propre à la maquette, où tout est déterministe et où le visiteur a déjà toute la base. Le vrai enjeu est la spécification de PILIQI.
- **Correction** : écrire dans le plan (1.9) et dans `cahier/6` que PILIQI tire l'identifiant par `random_int`, sans rien prendre de la demande. Dans la maquette, mêler à la graine un secret du jeu de données (gardé dans `meta`, fixé par les tests).
- **Tests**
  - Maquette : deux bases de secrets différents, la même demande (même jeton, mêmes données) tirent deux identifiants différents ; la même base, deux fois, tire le même.
  - PILIQI : la même demande, rejouée sur deux bases vides, tire des identifiants indépendants. Le tirage passe par un générateur injecté que le test fixe, et le test vérifie que ce générateur ne reçoit rien de la demande.

### F7 · Mineur · `?test=1` ouvre une lecture sans portée dans la page publique

- **Où** : `demonstration.js:104-123` et `:128-149`. `piliqi-demo-publique.html:17013-17028` contient `autoriserLeModeTest` et `brancherLAccesDesTests`. `build.py --publique` ne les retire pas.
- **Effet** : sur la démonstration publique, `?test=1` donne `window.__piliqi.lire` (toutes les lignes de toutes les tables, sans portée), `connecter` et `horloge.avancer`. La base est celle du navigateur du visiteur : aucune donnée d'un autre visiteur n'est exposée. En revanche, la promesse « ne voit que ce que ce compte verrait » (`demonstration.md:31`) se contourne sans outil de développement.
- **Correction** : `build.py --publique` construit sans `brancherLAccesDesTests` ni le mode test de l'horloge, par exemple avec une constante `PAGE_PUBLIQUE` que `demarrer` lit.
- **Test** : `tests/publique.js` vérifie que la page publique ouverte avec `?test=1` n'a pas `window.__piliqi`.

### F8 · Mineur · Noms polymorphes : la maquette écrit `'users'`, `cahier/2` écrit `'utilisateur'`

- **Où**
  - La maquette écrit `'users'` dans `notifiable_type` (`gestes.js:280`, `lire.js:147`, `fictif/m01.js:559`).
  - Elle écrit `'users'` et `'etablissements'` dans `journal_audit.cible_type` et dans `actions_traitees*.resultat_type`.
  - `cahier/2:10336`, `:10341` et `:10353` disent que la colonne enregistre le nom de `NomsPolymorphes` (`'utilisateur'`, `'etablissement'`). La vérification nocturne de l'isolation filtre sur `'utilisateur'`.
- **Effet** : un PILIQI codé comme la maquette échapperait à la vérification `app:verifier-isolation` des notifications, et le contrôle « nom polymorphe sans modèle » signalerait `'users'`.
- **Correction** : une seule source. Soit la maquette écrit les noms de `NomsPolymorphes`, soit `cahier/2` est corrigé, dans le même envoi que `cahier/6`.
- **Test** : après la matrice de `gestes.test.js` et sur les données fictives des deux jours d'ancrage, chaque valeur de `notifications.notifiable_type`, `journal_audit.cible_type`, `actions_traitees.resultat_type` et `actions_traitees_de_la_societe.resultat_type` appartient à une liste unique, la même que celle de `cahier/2` (`NomsPolymorphes`), lue par le test et par la vérification de l'isolation.

### F9 · Mineur · Trois contrôles sans test qui les tienne (M03, M04, M28)

- **M03** : retirer le filtre d'établissement des affectations dans le panneau (`lire.js:114-115`) ne fait échouer aucun test.
- **M04** : donner au membre du cabinet tous les établissements du cabinet dans son espace (`lire.js:106`) ne fait échouer aucun test.
- **Sonde 7** (`sondes/s7-m03-m04.js`) : on ajoute à `adminSelA` une affectation à A2, et au cabinet un second établissement C2.
  - Code intact : le propriétaire, dans le panneau de A1, voit `['A1']` pour l'administrateur ; le membre du cabinet voit `['C1']`.
  - Code muté : `['A1', 'A2']` et `['C1', 'C2']`.
- **M28** : dans `droits.peut` (`autorisations.js:111`), une autorisation de société avec un établissement visé ne vaut que dans la portée de l'administrateur. Rendre `true` à la place ne fait échouer aucun test.
  - **Sonde 8** (`sondes/s8-peut-hors-portee.js`) : on donne à l'administrateur de la sélection {A1} les cases « nommer les responsables » et « gérer les établissements ». On appelle ensuite `Autorisations.peut(clé, { etablissement_id })`.
  - Code intact : vrai pour A1, faux pour A2, B1 et un établissement absent.
  - Code muté : vrai pour les quatre.
  - Les gestes restent fermés malgré la mutation. **Sonde 9** (`sondes/s9-gestes-sous-m28.js`), lancée sur une copie jetable avec M28 puis sur le code intact : `compte.creer` d'un responsable et `etablissement.modifier` passent pour A1 et rendent `page.introuvable` pour A2, B1 et l'absent, dans les deux cas. Ils cherchent la cible par `Lire` avant d'appeler `peut`, qui n'y est qu'une seconde défense.
  - Les écrans, eux, liront `Autorisations.peut` pour montrer un bouton. La réponse est la même pour A2, B1 et l'absent, donc ce n'est pas un oracle.
- **Ce qui manque** : le monde des tests (`contexte.js`) n'a ni administrateur de deux établissements, ni second établissement du cabinet. `autorisations.test.js` ne teste pas une autorisation de société avec une cible hors de la portée.
- **Effet** : aujourd'hui, le seul lecteur touché par M03 serait le propriétaire, qui voit déjà tout. M04 ouvrirait au membre du cabinet des établissements de son cabinet où il n'est pas affecté.
- **Correction**
  - Ajouter ces deux lignes au monde, puis mettre à jour `attendus/isolation.json` (et une session `MC@C2`, que la session doit refuser).
  - Pour M28, ajouter un test : `Autorisations.peut` et `Autorisations.raison` avec une clé de société et une cible A2, B1 ou absente, vues de l'administrateur de la sélection {A1}. Attendu : faux, et le même refus dans les trois cas.
- **Ajouter aussi aux `SONDES` de `isolation.test.js:147`** les huit gestes absents : `compte.modifier`, `compte.reactiver`, `compte.retirer`, `compte.reintegrer`, `compte.annuler_nomination`, `compte.garder_nomination`, `etablissement.activites`, `etablissement.rouvrir`. La matrice de `gestes.test.js` les essaie aujourd'hui : les mutants M21 à M25 sont tués, et M13 fait échouer `matrice : compte.reactiver`. Je n'ai pas muté `compte.retirer` ni `compte.reintegrer`. La matrice n'essaie chaque geste que sur une seule cible, pas sur toutes les lignes cachées.

---

## Clés simples vers `users`

Les clés sont `actions_traitees*.user_id`, `periodes_activite.ouverte_par` et `fermee_par`, et `journal_audit.auteur_id`.

- **Aucune fuite au module 1.**
  - Chaque écriture de ces colonnes prend le compte de la session (`outils.moi`, `session.user_id` : `serveur.js:180-189`, `m01.js:1028`, `:1363`, `gestes.js:242`). Aucune donnée saisie n'y arrive.
  - Le refus de la clé étrangère (compte absent, accepté pour un compte d'une autre société) n'est donc pas un oracle.
  - Les données fictives respectent la société de chaque ligne aux deux jours d'ancrage (`sondes/s5-fictif.js` : 0 écart, 0 affectation hors société).
- **À noter**
  - La base ne refuse pas un compte d'une autre société dans ces colonnes. Seule la vérification nocturne de `cahier/2` le signale (`:8290-8296`, `:8345`, `:8969-8971`, `:9387`), et la maquette n'a pas d'équivalent. Proposition : un test de la maquette rejoue ces requêtes « Compte cité » sur le moteur après les scénarios de `gestes.test.js`. Un geste futur qui écrirait le compte d'une autre société serait alors pris.
  - À trancher avant le module 14 : `cahier/2:1379` prévoit des jetons de `actions_traitees_de_la_societe` « au nom d'un compte du cabinet ». Le contrôle `:9387` (`u.societe_id <> t.societe_id`) les signalerait comme une faute, sans l'exception du lien que porte `journal_audit` (`:8345`).

## Lectures permises LP-01 et LP-16

- **LP-01**
  - Elle tient la session (Introuvable hors de l'espace de la société, `page.pas_ouverte` pour l'expert-comptable).
  - Elle ne lit que la société du compte, se limite à la portée (établissements et membres) et construit chaque objet champ par champ (les tests vérifient les clés).
  - Les mutants M14 et M15 sont tués.
  - Rien à redire au module 1.
- **LP-16** : la société de l'acteur et la liste des événements sont tenues (mutants M16 et M17 tués). Il reste l'oracle F2.
- Aucune autre lecture hors de la portée n'a été trouvée dans `base/`. `etablissement.activites` lit tous les établissements de la société (`m01.js:1294`) et les affectations « tous » (`:1295-1300`), mais ce geste exige l'accès à tous les établissements.

## `window.__piliqi` et `Demonstration.comptes()`

- **`window.__piliqi`** n'existe qu'avec `?test=1`. La page publique l'a aussi (F7).
- **`Demonstration.comptes()`** existe dans tous les modes.
  - Elle rend chaque compte de toutes les sociétés : nom, rôle, statut, société, codes des établissements et **identifiant de connexion**.
  - C'est voulu pour « Qui regarde », où le visiteur est tout le monde (`demonstration.md:25`).
  - Le risque est son emploi par un écran de PILIQI, que C7 ne voit pas (F4). Proposition : retirer `identifiant` si « Qui regarde » ne le montre pas, et l'interdire dans `app-*.js` par C7.
- **Globaux** : `__base`, `Lire`, `LP`, `serveur`, `GESTES` et `Session` sont accessibles depuis la console, et `GESTES.declarer` reste ouvert après le chargement. C'est sans effet sur d'autres personnes (base locale), mais à écrire dans `cahier/6` (« ce que la maquette ne prouve pas »), avec la session forgée.

## Session, IndexedDB et onglets

- **Session forgée dans `sessionStorage`.**
  - `__base.sessions.valider` (`session.js:228-256`) relit tout dans les tables : compte actif, société du compte, numéro des sessions, espace permis, établissement ouvrable, `dossier_id` nul, forme exacte.
  - Les 27 cas de `session.test.js` le tiennent, et les mutants M01 et M02 sont tués.
  - Il n'y a pas de secret : on peut se faire passer pour n'importe quel compte en écrivant sa session. C'est ce que permet déjà `connexion.demonstration` (« Qui regarde »), donc ce n'est pas une fuite dans la maquette. C'est une limite à écrire dans `cahier/6`, avec son test de PILIQI (session côté serveur).
- **BroadcastChannel** (`onglets.js:90-95`) : un message ne fait que déclencher un rattrapage depuis IndexedDB, et son contenu n'est pas lu (hors `n` entier). On ne peut rien injecter par ce canal.
- **IndexedDB** : la surcouche se charge sans déclencheurs (`persistance.js`). Une base modifiée à la main dans le navigateur passe donc. C'est hors du modèle de menace (la base du visiteur), à écrire comme limite.
- **Jetons** : leur portée est la société ou l'établissement de la session (`serveur.js:130-138`, `:166`). Le même jeton est libre dans une autre société, et le compte et le geste sont contrôlés (mutants M18 et M19 tués). Il reste F1.

## Mutations

Sur la copie `mutants/`, chaque mutation a été lancée avec toute la suite `tests/base/*.test.js`.

| N° | Mutation | Résultat |
| --- | --- | --- |
| M01 | session : société forgée acceptée | tuée |
| M02 | session : établissement non ouvrable accepté | tuée |
| M03 | panneau : affectations sans filtre d'établissement | **survit** (F9) |
| M04 | cabinet : le membre voit tous les établissements du cabinet | **survit** (F9) |
| M05 | administrateur : voit tous les membres | tuée |
| M06 | responsable : identifiants de tous les membres | tuée |
| M07 à M12 | régimes, autorisations de société, journal, traces, notifications, périodes : sans filtre de société ou d'établissement | tuées |
| M13 | panneau, propriétaire : comptes sans rôle ici | tuée |
| M14, M15 | LP-01 : membres et établissements hors de la portée | tuées |
| M16, M17 | LP-16 : établissement ou propriétaires d'une autre société | tuées |
| M18, M19 | jeton : sans contrôle du compte, sans portée | tuées |
| M20 | `notification.lue` sans portée | tuée |
| M21, M22 | annuler ou garder une nomination sans portée | tuées |
| M23 | `etablissement.rouvrir` sans portée | tuée |
| M24 | `etablissement.activites` sans portée | tuée |
| M25 | `compte.modifier` sans portée | tuée |
| M26 | portée saisie d'un administrateur sans contrôle de la société | tuée |
| M27 | `espace.ouvrir` accepte tout établissement existant | tuée |
| M28 | `droits.peut` : autorisation de société sans portée | **survit** (F9) |
| M29 | panneau, responsable : comptes sans rôle de membre ici | tuée |
| M30 | `etablissement.modifier` sans portée | tuée |

Bilan : 27 mutants tués, 3 survivants (M03, M04, M28). Pour chacun des trois, une sonde montre la différence que la mutation fait (sondes 7 et 8). La sonde 9 montre que M28 ne rouvre aucun geste.

Mutants équivalents, non lancés : le filtre `societe_id` des politiques `etablissements`, `users`, `identifiants` et `affectations`. L'ensemble visible se construit déjà depuis la société, donc ce filtre est redondant.

## Non vérifié, limites

- **Les écrans ne lisent pas encore la base.** Aucun `app-*.js` n'appelle `Lire`, `LP`, `serveur` ni `Session` : l'isolation n'est prouvée qu'au niveau de `base/`. L'oracle de F3 et les champs qui laisseraient deviner un autre établissement dans le panneau (par exemple `est_etablissement_principal` à faux, lisible par `Lire.ici('etablissements')`) sont à revoir quand les écrans seront rebranchés.
- **Le navigateur n'est pas réel.** Les tests tournent dans `faux-navigateur.js`, pas dans un vrai BroadcastChannel ni un vrai IndexedDB, et je n'ai pas ouvert la page dans un navigateur.
- **Une IndexedDB ou un `sessionStorage` modifiés à la main** restent hors du modèle de menace : ce sont les données du visiteur.
- **Un SIRET réservé par une autre société du même SIREN** (`sirets_etablissements_siret_reserve`, global, sans message au catalogue, donc `refus.base.structure`) ne s'atteint pas au module 1 (aucune société fermée ou révoquée du même SIREN). C'est à revoir avec LP-61 au module 2.
- **Les temps de réponse** n'ont pas été mesurés comme oracle. Les écarts possibles (boucle de `tirerIdentifiant`, lecture de la portée) sont de l'ordre de la microseconde dans une page locale.
- **Hors isolation, pour mémoire** : `Lire.ici('users')` rend les lignes entières (`password`, `remember_token`, `jeton_acces_redonne`) au propriétaire et au responsable. PILIQI les cache (`$hidden`). Les écrans ne devraient pas les recevoir.

## Fichiers

- Sondes :
  - `/tmp/claude-0/s/776445562285/scratchpad/revue-module-1/sondes/s1-rejeu.js`
  - `/tmp/claude-0/s/776445562285/scratchpad/revue-module-1/sondes/s2-codes-et-lp16.js`
  - `/tmp/claude-0/s/776445562285/scratchpad/revue-module-1/sondes/s3-identifiant.js`
  - `/tmp/claude-0/s/776445562285/scratchpad/revue-module-1/sondes/s4-compteurs.js`
  - `/tmp/claude-0/s/776445562285/scratchpad/revue-module-1/sondes/s5-fictif.js`
  - `/tmp/claude-0/s/776445562285/scratchpad/revue-module-1/sondes/s6-rejeu-retrograde.js`
  - `/tmp/claude-0/s/776445562285/scratchpad/revue-module-1/sondes/s7-m03-m04.js`
  - `/tmp/claude-0/s/776445562285/scratchpad/revue-module-1/sondes/s8-peut-hors-portee.js`
  - `/tmp/claude-0/s/776445562285/scratchpad/revue-module-1/sondes/s9-gestes-sous-m28.js`
- Lancement de chaque sonde : `node <sonde> /tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/maquette`
- Mutations :
  - `/tmp/claude-0/s/776445562285/scratchpad/revue-module-1/outils/mutations.json`
  - `/tmp/claude-0/s/776445562285/scratchpad/revue-module-1/outils/muter.py`
  - `/tmp/claude-0/s/776445562285/scratchpad/revue-module-1/outils/resultats-mutations.txt`
