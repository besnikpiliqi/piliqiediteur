# En cours : le client qui n'est pas sur PILIQI (décision du 7 décembre 2026)

## La décision du propriétaire

Réponse à la question 12 d'`ETAT.md` :

- Le cabinet travaille pour son client **même si le client n'est pas sur PILIQI**. Il travaille par son **SIREN** : il a déjà saisi toutes ses coordonnées dans le dossier.
- Si un jour la société vient sur PILIQI, ou si le cabinet l'invite, le cabinet lui envoie **une invitation par e-mail**. Le client clique sur le lien de l'e-mail et **active son compte**. Ses coordonnées sont **déjà remplies** par le cabinet.

Précision du propriétaire, le même jour : **le comptable choisit tout**, y compris le type d'activité dans PILIQI ; **le client n'a qu'à ouvrir son compte avec son adresse e-mail et son mot de passe**.

Réponse à la question 13 : **non**, l'export CSV d'un journal ne demande pas d'autorisation à part. Il reste écrit au journal d'audit du client, avec le compte du cabinet qui l'a fait.

## Ce qui existe déjà dans le vrai PILIQI (lu, sans rien changer)

- Table `invitations_cabinet` (migration `2026_10_02_100022`) : SIREN, adresse e-mail, empreinte du jeton, état, expiration à 7 jours, une seule invitation ouverte par cabinet et par SIREN.
- `InviterUneEntrepriseAction`, `AccepterLInvitationAction`, `RefuserLInvitationAction`, `RetirerLInvitationAction`.
- E-mail `resources/views/mail/invitation-du-cabinet.blade.php` ; page `resources/views/cabinets/invitation.blade.php` (route `/invitation-cabinet/{jeton}`).
- À l'acceptation : la société naît validée, identité lue au répertoire Sirene et au registre national des entreprises ; le client choisit son mot de passe et son type d'activité (« Commerce ou atelier » ou « Services, sans vente d'articles », sans valeur par défaut, case du choix définitif) ; le lien avec le cabinet naît actif avec les autorisations par défaut.

## Ce qui change

1. **Le dossier du cabinet existe sans société PILIQI.** Le cabinet tient un dossier par SIREN, avec les coordonnées qu'il a saisies (dénomination, forme, siège, dirigeant, e-mail, téléphone, activité proposée dans PILIQI). Nouvelle table au niveau du cabinet, par exemple `dossiers_cabinet` : `societe_id` (le cabinet) ; unique (societe_id, siren) ; `lien_id` facultatif, rempli à la liaison, par (societe_id, lien_id) → liens_cabinet (cabinet_id, id) comme `clients_confies`. Le cabinet travaille sur les pièces et les relevés que le client lui envoie (par e-mail ou papier) : il les ajoute lui-même au dossier.
2. **L'invitation part du dossier.** `invitations_cabinet` « À changer » : ajouter `dossier_id`, clé composée (societe_id, dossier_id) → dossiers_cabinet, et `type_activite` (choisi par le cabinet). L'adresse e-mail est proposée depuis le dossier.
3. **Le comptable choisit tout, le client n'ouvre que son compte.** Dans la fenêtre « Inviter sur PILIQI », le cabinet choisit le type d'activité (« Commerce ou atelier » ou « Services, sans vente d'articles ») et coche la case du choix définitif (« J'ai compris que ce type d'activité ne pourra plus changer »). La page d'activation ne montre au client que ce qui est déjà rempli (son entreprise, ses coordonnées, le type choisi par le cabinet, les autorisations du cabinet), son adresse e-mail (celle de l'invitation, non modifiable) et deux champs : son mot de passe et sa confirmation. Bouton « Activer mon compte » ; « Refuser l'invitation » reste à part. L'identité légale est toujours relue au répertoire Sirene et au registre national des entreprises. Changements dans le vrai PILIQI : `invitations_cabinet` garde le type choisi (`type_activite`, non nul) ; `AccepterLInvitationAction` prend ce type au lieu de le demander ; la page `invitation.blade.php` perd le menu « Votre activité » et la case du choix définitif.
4. Les coordonnées sont **copiées** dans la nouvelle société à l'activation, jamais partagées entre les deux niveaux (isolation stricte).
5. États d'un dossier vis-à-vis de PILIQI : `hors` (pas sur PILIQI, nouveau), `inv` (invitation envoyée), `liee` (relié), `autonome` (sur PILIQI mais pas relié : on demande le rattachement, on n'invite pas).

## Où en est la maquette

Le fichier `client-pas-sur-piliqi.patch` (à appliquer depuis `maquette-et-cahier/` avec `git apply en-cours/client-pas-sur-piliqi.patch`) contient la première moitié, dans `maquette/demo/app-fin4.js` :

- formulaire « Nouveau client » : champs « E-mail du dirigeant », « Téléphone », « Activité dans PILIQI », et « Compte PILIQI du client » (« Pas maintenant : le cabinet travaille par le SIREN » par défaut, ou « Inviter le dirigeant par e-mail dès la création ») ;
- fonction `dossierDepuis()` qui construit le dossier (aussi pour un dossier de départ) ;
- un nouveau dossier sans invitation est à l'état `hors` ;
- fiche du dossier : e-mail, téléphone, activité dans PILIQI.

**Il ne se construit pas encore seul** : il appelle `TYPES_PILIQI`, `AIDE_ACTIVITE_PILIQI`, `AIDE_COMPTE_PILIQI` et `envoyerInvitationPiliqi()`, prévus dans un nouveau fichier `maquette/demo/app-hors.js` (à ajouter dans `build.py` avant `app-init.js`). Ce fichier reste à écrire :

1. `TYPES_PILIQI` (libellés, exemples et aides repris de `TypeDActivite` du vrai PILIQI), type par défaut selon le type de dossier (commerce pour `shop` et `ei`, sinon services) ; mettre à jour le choix quand on change le type ou qu'on choisit une entreprise de l'annuaire.
2. Dossier de départ « pas sur PILIQI » : dossier `0708`, SARL Plomberie Vasseur, SIREN 503 184 277, gérant É. Vasseur, activité « Services, sans vente d'articles », reprise d'un autre cabinet ; identification, lettre de mission, lettre au confrère et reprise du FEC faites ; relevés importés par le cabinet. Semé en enveloppant `initState()`. Changer `VERSION` en `piliqi-demo-2027-v9`.
3. Mise en place du dossier : l'étape « Espace PILIQI du client » sort du compte des étapes (elle est facultative) ; une carte « Compte PILIQI du client · facultatif » en haut. Étape « Banque » pour un client non relié : « Importer un relevé » (PDF, CSV ou OFX) par le cabinet.
4. Pastilles : « Pas sur PILIQI » en gris (plus « Espace client non relié » en rouge) dans l'en-tête du dossier, la fiche et la liste des clients (« le cabinet travaille par le SIREN »).
5. « Inviter sur PILIQI » depuis le dossier : fenêtre avec ce qui sera déjà rempli, le type d'activité choisi par le cabinet et la case du choix définitif, l'adresse e-mail (proposée depuis le dossier), le mot de passe du collaborateur ; une seule invitation ouverte par SIREN ; journal d'audit ; ligne dans « Invitations et demandes ».
6. « Voir l'e-mail » : reprend `invitation-du-cabinet.blade.php`, avec la phrase sur les coordonnées déjà saisies.
7. « Ouvrir le lien comme le client (démo) » : page hors connexion qui reprend la mise en page de `invitation.blade.php` : le cabinet qui invite, « Votre entreprise et vos coordonnées, saisies par votre cabinet » (lecture seule, avec le type d'activité choisi par le cabinet), les autorisations du cabinet, l'adresse e-mail de connexion, puis seulement « Votre mot de passe » et « Confirmez votre mot de passe ». Bouton « Activer mon compte » ; « Refuser l'invitation » à part. Activer : dossier `liee` (origine « Invitation du cabinet acceptée »), équipe de base confiée. Refuser : retour à `hors`.
8. « Relancer » et « Retirer » ; « Inviter par SIREN » (écran Clients) : un SIREN suivi en `hors` devient une invitation liée à son dossier, pas une demande de rattachement.
9. Tests : `tests/flows.js` et `outils/captures/newcli.js` prennent `NLIST()[0]` pour le dossier créé ; avec le dossier de départ, prendre le dernier (`NLIST().slice(-1)[0]`). Ajouter un parcours : inviter, voir l'e-mail, activer, dossier relié.
10. Puis : reconstruire, lancer `run-all.sh`, republier la maquette (version 32), refaire les images (voir `ETAT.md`, point 11).

## Dans le cahier (doc publié)

- Onglet « Base de données », Partie 2 : `dossiers_cabinet` (Nouvelle), `invitations_cabinet` (À changer : `dossier_id` et `type_activite`) ; décrire les trois sortes de clients : pas sur PILIQI, sur PILIQI sans établissement, sur PILIQI avec établissements.
- Partie 3 : l'export CSV d'un journal n'a pas d'autorisation à part (décision du 7 décembre 2026).
- Onglet « Réalisation » : le cas du client pas sur PILIQI.
