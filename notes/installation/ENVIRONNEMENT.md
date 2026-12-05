# Environnement de travail de PILIQI : ce qui doit être en route

Mise à jour du 05/12/2026 (l'ancienne fiche décrivait le conteneur d'octobre : PHP 8.3, PostgreSQL 16 ; elle reste dans l'historique git de cette branche).

Deux fichiers vont ensemble, sur la branche `claude/pilotage-reprise`, dossier `notes/installation/` :

- `ENVIRONNEMENT.md` : cette fiche ;
- `installer-session.sh` : il vérifie chaque condition sans rien modifier (`--verifier`), ou installe tout ce qui manque (sans option), sans jamais rien supprimer qui contienne des données.

## 1. Premier geste de toute session qui reprend le travail

Après un `/clear`, sur une nouvelle machine ou sur un autre compte Claude, avant tout travail :

```bash
bash <copie des notes>/notes/installation/installer-session.sh --verifier; echo $?
```

- Code 0 (« Tout est en place ») : travailler.
- Code 1 : lancer `bash <copie des notes>/notes/installation/installer-session.sh`, puis de nouveau `--verifier`, jusqu'au code 0. Dire à l'éditeur ce qui manquait et ce qui a été installé.
- Pas encore de copie des notes (machine neuve) : `git -C /home/user/piliqiediteur fetch origin claude/pilotage-reprise`, puis `git -C /home/user/piliqiediteur show FETCH_HEAD:notes/installation/installer-session.sh > /tmp/installer-session.sh && bash /tmp/installer-session.sh` ; le script crée lui-même la copie des notes (`/home/user/piliqi-notes`).

Ensuite seulement : lire `notes/REPRISE-2026-11-23.md` (dernière section d'abord) et reprendre où elle dit.

## 2. Les conditions que le script contrôle et met en place

| Condition | Contrôle | Si elle manque, le script… |
|---|---|---|
| Ubuntu 24.04, root, au moins 10 Go libres | système, droits, `df` | signale (rien à installer) |
| PHP 8.5 et ses extensions (celles de `composer.json`, de `composer.lock` et de la CI, dont sodium, sockets, pcntl, gd, pdo_pgsql) | version, extensions chargées | ajoute le dépôt ondrej/php s'il manque, installe les paquets `php8.5-*` |
| Composer 2 | présence | installe le paquet Ubuntu |
| PostgreSQL 18 seulement, cluster `main` en UTF8 et C.UTF-8 sur le port 5432, démarré | version, cluster, port, `template1`, serveur | ajoute apt.postgresql.org, installe `postgresql-18`, supprime un cluster **vide** d'une autre version qui tient le port, crée le cluster, le démarre (il s'arrête parfois seul) |
| Rôle `piliqi` (LOGIN CREATEDB, pas superutilisateur), base `piliqi_test`, rôles `demo_admin` et `demo_app` | lecture dans PostgreSQL, connexion | les crée, comme la CI |
| Mot de passe de la base de test dans `~/.profile` (`PILIQI_PG_MOT_DE_PASSE`), lu par `bash -lc` | lecture sans exécuter le fichier | en tire un au hasard (jamais affiché, jamais sur GitHub) |
| faketime, tzdata, fuseaux de Paris, de la Guadeloupe, de la Martinique et de La Réunion | présence | installe |
| qpdf (lit les PDF reçus : tests, semis, modèles de démonstration) | présence | installe |
| Dépôt sur la branche de travail `claude/saas-invoice-editor-architecture-q6eizh`, exclusion des tests jetables | branche, `.git/info/exclude` | écrit l'exclusion (ne change jamais de branche) |
| `vendor` conforme à `composer.lock`, `.env` et `APP_KEY` | comparaison au verrou | `composer install` (jamais `update`), après avoir refait dans le cache les archives que GitHub refuse (phpstan) ; copie `.env.example`, génère la clé |
| Node 22 ou 24, Playwright à la version de `package.json` et son Chromium | versions, dossiers des navigateurs | `npm ci`, `npx playwright install chromium` |
| Une copie de travail de la branche des notes (note de reprise, `sauvegarder.sh`) | `git worktree list` | la crée à côté du dépôt (`piliqi-notes`), sans jamais écraser une branche locale qui a des commits non poussés |

Le script ne lance jamais la suite de tests, `composer update`, ni `caisse:generer-cle`, ne change jamais de branche, ne touche à aucun fichier suivi par git et n'affiche jamais le mot de passe.

## 3. Réglages du compte Claude (une seule fois, par l'éditeur)

Ils appartiennent au compte, pas au dépôt : sur un autre compte, ils se refont.

1. **Accès au dépôt.** Le compte Claude est relié à un compte GitHub qui voit `besnikpiliqi/piliqiediteur`, et l'application Claude est installée sur ce dépôt.
2. **Accès réseau.** « Sans restriction » (le réglage actuel), ou, en accès limité, avec les gestionnaires de paquets autorisés et ces domaines : `github.com`, `keyserver.ubuntu.com`, `ppa.launchpadcontent.net`, `apt.postgresql.org`, `www.postgresql.org`, `cdn.playwright.dev`, `playwright.download.prss.microsoft.com`.
3. **Clés des services** (Mailtrap, SUPER PDP) : dans les variables de l'environnement, saisies par l'éditeur lui-même, jamais dans la conversation, le dépôt ou les notes. Les tests n'en ont pas besoin (services factices dans `phpunit.xml`).
4. **Facultatif : installation automatique.** Dans le champ « Setup script » d'un environnement réservé à PILIQI (pas l'environnement par défaut, que partagent tous les projets), ce texte installe tout à chaque nouvelle machine, avant que Claude ne commence :

```bash
#!/bin/bash
# PILIQI : met en place l'environnement de travail (installer-session.sh de la branche des notes).
if [ -d piliqiediteur ]; then
  (cd piliqiediteur && git fetch -q origin claude/pilotage-reprise \
    && git show FETCH_HEAD:notes/installation/installer-session.sh > /tmp/installer-session.sh \
    && PILIQI_DEPOT="$PWD" bash /tmp/installer-session.sh) \
    || echo "PILIQI : installation incomplète, la session la reprendra (ENVIRONNEMENT.md, section 1)"
fi
true
```

Sans lui, rien n'est perdu : la session fait elle-même la section 1, à chaque nouvelle machine.

## 4. Premier essai, puis le travail

```bash
bash -lc 'cd /home/user/piliqiediteur && DB_PASSWORD="$PILIQI_PG_MOT_DE_PASSE" php artisan test --compact tests/Feature/OutillageTest.php'; echo $?
```

Toute commande de test passe par `bash -lc '…'` (l'outil Bash de Claude Code ne lit pas `~/.profile`) et son code de sortie se contrôle juste après. Avant les tests en navigateur : `php artisan view:cache`, puis `php artisan view:clear` après (README du dépôt).

## 5. Pièges connus

1. **Composer et GitHub.** Le proxy refuse parfois les archives de GitHub (« Could not authenticate against github.com ») : Composer passe alors par des clones git (`--prefer-source`), lents. phpstan/phpstan n'existe qu'en archive : le script la refait depuis le clone de la référence exacte de `composer.lock`. Après une mise à jour interrompue, un clone de `vendor` peut se dire modifié (« has uncommitted changes », vu sur `nesbot/carbon/bin/carbon`) : le script le remet à neuf (`COMPOSER_DISCARD_CHANGES`).
2. **PostgreSQL s'arrête.** Le serveur s'arrête parfois seul (fichier de verrou périmé) : `pg_ctlcluster 18 main start`, ou le script.
3. **Collation.** Les bases des tests parallèles se créent depuis `template1` : tout le cluster doit être en C.UTF-8, pas seulement `piliqi_test`.
4. **Mot de passe.** Seulement sous `bash -lc`. Un `~/.bash_profile` ou `~/.bash_login` empêcherait `bash -l` de lire `~/.profile` (le script le signale).
5. **Playwright.** `package.json` fixe la version exacte (1.65.1) ; le Chromium de l'image est celui d'une autre version : `npx playwright install chromium` ajoute le bon (révision 1255) à côté. Node 26 fige cette installation : rester sur 22 ou 24.
6. **Disque.** `vendor` installé depuis les sources et les bases des tests parallèles prennent de la place : au moins 10 Go libres avant une suite complète.
7. **faketime.** Toujours `TZ=UTC NO_FAKE_STAT=1`, et `FAKETIME_DONT_RESET=1` sous PostgreSQL (README du dépôt).
8. **Clé de développement.** `caisse:generer-cle` écrit dans `resources/caisse-securisee/cles` : ne jamais la committer.
9. **Valeurs secrètes.** Jamais une clé, un jeton ou un mot de passe dans la conversation, le dépôt ou les notes : `sauvegarder.sh` pousse tout le dossier des notes sur GitHub.
