# F · Écrans et gestes, e-mails, journal d'audit, téléchargements, fichiers reçus, outillage, protocole général

> Écrit avant le renommage du 07/12/2026 : « magasin » s'y lit « établissement ». Les citations restent telles qu'elles étaient.

Référence lue : `maquette-et-cahier/` (README.md, REPRODUIRE.md, ETAT.md, COMPTES.md, ECRANS.md, cahier/1, 2 et 3, code de `maquette/demo/`, images de `modeles/ecrans/`).
Règles lues : `CLAUDE.md`, `.claude/rules/ecrans.md`, `emails-audit-fichiers.md`, `outillage.md`, et les passages utiles de `tableau-de-bord.md`, `caisse-et-clotures.md`, `charges-et-tva.md`.
Chaque citation a été retrouvée par `grep -F`, dans l'état des fichiers à la fin de ce relevé. Pendant le relevé, `CLAUDE.md` et plusieurs règles ont changé dans la copie de travail (non commité, sur `faa9212b`) : le site de démonstration est remplacé par la maquette. Les citations suivent la nouvelle version ; un ancien point sur les unicités de la démonstration est retiré, devenu sans objet. Dans le code de la maquette, les apostrophes sont souvent typographiques (’) : elles sont recopiées telles quelles.

---

## Protocole général et outillage

### ECR-01 · Le semis est exigé par la nouvelle référence
- Règle actuelle : `CLAUDE.md` — « Semis : arrêté. Aucun lot ne crée ni ne met à jour le semis (`php artisan db:seed`, `SemisComplet`, ses tests du groupe `semis`) ; »
- Maquette / cahier : « **Le semis** : chaque état, chaque rôle, chaque type d'activité, sur au moins treize mois. » (cahier/3-realisation.md, étape 11) ; « `php artisan migrate:fresh --seed` remplit toutes les tables » (cahier/3-realisation.md, socle) ; « Chaque nouvelle table entre dans `app:verifier-isolation` (Laravel et SQL) et dans le semis, qui doit trouver zéro problème. » (cahier/2-base-de-donnees.md, RG-BD-08) ; « le semis ; » (README.md, liste de ce qu'il faut faire) ; « chaque nuit et après chaque semis » (cahier/3-realisation.md).
- Nature : Maquette contre cahier
- Proposition : README et cahier contre CLAUDE.md : le protocole prime. Le cahier et le README retirent le semis et `--seed`. `app:verifier-isolation` tourne sur la base des tests dans la CI et chaque nuit. RG-BD-08 devient : « Chaque nouvelle table entre dans `app:verifier-isolation` (Laravel et SQL). »

### ECR-02 · Tests lancés sur la machine et captures côte à côte
- Règle actuelle : `CLAUDE.md` — « Tests : Claude ne lance aucun test sur sa machine. » et « Avant le commit, seuls Pint (`vendor/bin/pint --dirty --format agent`) et Larastan (`vendor/bin/phpstan analyse --no-progress --memory-limit=3G`) se lancent. »
- Maquette / cahier : « **La vérification et les tests** : `migrate:fresh --seed`, puis `app:verifier-isolation`, puis les tests ciblés, puis Pint. » (cahier/3-realisation.md, étape 12) ; « `migrate:fresh --seed`, `app:verifier-isolation`, les tests et Pint. » (README.md) ; « **Comparer côte à côte.** Capturer l'écran construit dans PILIQI à 1440 px et à 390 px, en clair et en sombre, avec un test Pest en navigateur ou Playwright. » (REPRODUIRE.md, étape 6)
- Nature : Maquette contre cahier
- Proposition : README, cahier et REPRODUIRE contre CLAUDE.md : le protocole prime. L'étape de vérification devient : Pint, puis Larastan, sur la machine ; tests et `app:verifier-isolation` dans la CI. Les captures à 1440 et 390 px, en clair et en sombre, sont faites par un test en navigateur dans la CI et gardées comme fichiers de la course. Larastan, absent du cahier, s'y ajoute.

### ECR-03 · Tests en Pest ou en PHPUnit
- Règle actuelle : `CLAUDE.md` — « This project uses PHPUnit. Create tests with `php artisan make:test --phpunit {name}`. » (aujourd'hui : `tests/Feature` et `tests/Unit` en classes PHPUnit, `tests/Browser` en Pest, d'après `tests/Pest.php`)
- Maquette / cahier : « tests Pest 4, dont des tests en navigateur » (cahier/3-realisation.md, socle) ; « **Garder la preuve.** Un test Pest vérifie les textes clés, l'accès refusé aux autres rôles et chaque action. » (REPRODUIRE.md, étape 7)
- Nature : Point non tranché
- Proposition : Question. (a) Garder la convention actuelle : PHPUnit pour Feature et Unit, Pest seulement pour le navigateur. (b) Tout écrire en Pest. Recommandation : (a), conforme à CLAUDE.md, rien à réécrire ; le cahier dit « tests PHPUnit, et Pest 4 pour les tests en navigateur ».

### ECR-04 · Une migration qui retire des lignes déjà enregistrées
- Règle actuelle : `CLAUDE.md` — « (jamais de migration `add_x_to_y`, de renommage de colonne ni de reprise de données) » et « Aucun code, cast, règle de validation, commentaire ou test qui n'existe que pour gérer des données enregistrées avant un changement. »
- Maquette / cahier : « La migration retire les lignes déjà enregistrées hors de ces huit clés et l'écrit au journal d'audit de chaque client concerné. » (cahier/2-base-de-donnees.md) ; « et la migration qui retire les autres lignes. » (README.md)
- Nature : Maquette contre cahier
- Proposition : Cahier et README contre CLAUDE.md : le protocole prime. Pas de migration de reprise ni d'entrée d'audit « lignes retirées ». La migration de création de `referentiel_autorisations_cabinet` ne contient que les huit clés, puis `migrate:fresh`.

### ECR-05 · Des fournisseurs rattachés au magasin dans le cahier
- Règle actuelle : `CLAUDE.md` — « vers une fiche de sa société (un fournisseur), une clé composée (societe_id, …) vers une unicité (societe_id, id). »
- Maquette / cahier : « references(['magasin_id', 'id'])->on('fournisseurs') » (cahier/3-realisation.md, exemple de migration) ; « (magasin\_id, fournisseur\_id) → fournisseurs » (cahier/2-base-de-donnees.md, table des rachats)
- Nature : Maquette contre cahier
- Proposition : Cahier contre CLAUDE.md, déjà tranché : les fournisseurs sont de la société. Le cahier écrit partout `(societe_id, fournisseur_id) → fournisseurs (societe_id, id)`. Une table d'un magasin qui désigne un fournisseur porte aussi `societe_id`, rachats compris.

### ECR-06 · Le menu de la société n'a plus « Fournisseurs »
- Règle actuelle : `.claude/rules/ecrans.md` — « Le menu de l'espace de la société ne montre à un administrateur que les entrées que ses autorisations lui ouvrent (« Fournisseurs » s'il a « Gérer les fournisseurs de la société ») »
- Maquette / cahier : le menu `sideSoc` (maquette/demo/app-real.js, l. 233 à 265) va de « Tableau de bord » à « Journal d’audit », puis la partie proposée « Avec votre cabinet », sans entrée « Fournisseurs » ; le mot « Fournisseurs » n'apparaît nulle part dans app-real.js. PILIQI a aujourd'hui `FournisseurDeLaSocieteResource` dans ce panneau.
- Nature : Fonction de PILIQI retirée
- Proposition : « Fournisseurs » reste dans le menu de la société, sous l'autorisation « Gérer les fournisseurs de la société ». L'écran s'ajoute à la maquette.

### ECR-07 · Quelle source prime : maquette, cahier ou règles
- Règle actuelle : `CLAUDE.md` — « La maquette et le cahier priment sur une règle de `.claude/rules/` qu'ils contredisent » et « Une contradiction entre la maquette et le cahier, ou un point qu'aucun des deux ne tranche, se soumet à l'éditeur. »
- Maquette / cahier : « Les règles de PILIQI (voir [README.md](README.md)) passent avant la maquette. » (REPRODUIRE.md) ; « On ne retire jamais une fonction qui existe déjà dans PILIQI pour coller à la maquette : on la signale. » (REPRODUIRE.md) ; « Si elle contredit le cahier, c'est le cahier qui a raison : il faut le signaler au propriétaire, sans trancher seul. » (README.md)
- Nature : Maquette contre cahier
- Proposition : REPRODUIRE et README contre CLAUDE.md. REPRODUIRE et README se réécrivent : la maquette et le cahier priment sur `.claude/rules/`, le protocole prime sur eux, une contradiction entre maquette et cahier se soumet à l'éditeur sans présumer que le cahier a raison. La phrase « on ne retire jamais une fonction… on la signale » reste : elle s'accorde avec ETAT (« Un design moderne et efficace, sans rien retirer. »).

---

## Écrans : référence, style, mise en page

### ECR-08 · Le cahier renvoie à l'ancienne page des maquettes
- Règle actuelle : `.claude/rules/ecrans.md` — « Exception : les écrans de la maquette du nouveau PILIQI » (dernière version publiée, galeries de `maquette-et-cahier/modeles/`)
- Maquette / cahier : cahier §4.5 : « Chaque écran suit la maquette du même numéro dans la [page illustrée](https://claude.ai/artifact/MNWcFhweESPMRQy9QXPdHX) : la maquette fixe le contenu et la disposition, la charte graphique de Piliqi fixe le style. » ; README.md donne ce même lien comme « ancienne page de présentation ».
- Nature : Maquette contre cahier
- Proposition : Le §4.5 renvoie à la maquette Version 31 (galeries de `modeles/`). Question : qui fixe le style ? (a) la maquette (Inter, gris de Tailwind, 14 px), rendue par Filament ; (b) la charte actuelle de PILIQI. Recommandation : (a), car REPRODUIRE dit que la maquette a déjà l'apparence de Filament.

### ECR-09 · Quelle version des écrans coder, refonte inachevée
- Règle actuelle : `.claude/rules/ecrans.md` — « Exception : les écrans de la maquette du nouveau PILIQI »
- Maquette / cahier : « **Refonte de tous les écrans (#42, commencé).** » et « **Fusion des écrans du cabinet (#30, commencé).** » (ETAT.md) ; la toile de style (#33) est aussi « commencé ». ECRANS.md garde des doublons : 210 Collaborateurs et 219 Équipe et droits, 215 et 221 « Journal d’audit ».
- Nature : Point non tranché
- Proposition : Question. (a) Coder chaque écran tel qu'il est dans la Version 31. (b) Attendre la fin de #42, #30 et #33 pour les espaces touchés. (c) Coder d'abord le magasin, déjà refait, et le cabinet après la fusion. Recommandation : (c).

### ECR-10 · Gris Zinc de PILIQI ou gris Gray de la maquette
- Règle actuelle : code de PILIQI `app/Filament/CouleursLisibles.php`, l. 58 — « 'gray' => Color::Zinc, » (aucune règle écrite)
- Maquette / cahier : « **La maquette a déjà l'apparence de Filament** : police Inter, gris de Tailwind, texte de 14 px. » (REPRODUIRE.md) ; jetons `--bg` #F9FAFB et `--sf3` #F3F4F6 (REPRODUIRE.md), qui sont les gris Gray de Tailwind, pas Zinc.
- Nature : Point non tranché
- Proposition : Question. (a) Passer à `Color::Gray`, le contrôle AA gardé. (b) Garder Zinc et accepter un léger écart. Recommandation : (a), la maquette est la référence.

### ECR-11 · La maquette charge sa police depuis Google
- Règle actuelle : `.claude/rules/ecrans.md` — « Aucune page ne charge rien d'un autre site. » ; `.claude/rules/demonstration.md` — « aucune mesure d'audience, aucun traceur, aucune ressource d'un autre site : polices, images et scripts sont dans la page. »
- Maquette / cahier : « https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap » (maquette/piliqi-demo.html, l. 6)
- Nature : Écart probable de la maquette
- Proposition : La règle reste. PILIQI sert déjà Inter lui-même (`PoliceServieParPiliqi`) : rien à changer dans PILIQI. La maquette, qui devient la démonstration publique, met Inter dans sa page.

### ECR-12 · Feuilles de style propres à la maquette, thème personnalisé
- Règle actuelle : `.claude/rules/ecrans.md` — « Aucun écran n'utilise une classe de style absente de la feuille de Filament ou de nos feuilles de public/css/app (un test le contrôle) : un écran se dessine comme son modèle choisi. » ; `.claude/rules/outillage.md` — « Aucun outil Node (Vite, Tailwind) tant qu'aucun thème d'écran personnalisé n'existe, sauf Playwright, qui ne sert qu'aux tests en navigateur. »
- Maquette / cahier : « Le reste passe par des vues Blade et des feuilles CSS enregistrées par `FilamentAsset` » (REPRODUIRE.md). La maquette a beaucoup de classes à elle (cartes de liste, boutons segmentés, tuiles, bandeau du dossier).
- Nature : Point non tranché
- Proposition : Question. (a) Feuilles CSS écrites à la main, enregistrées par `FilamentAsset` dans `public/css/app`, sans Node. (b) Un thème Filament personnalisé, avec Vite et Tailwind, ce qui lève la règle d'outillage. Recommandation : (a), conforme aux deux règles.

### ECR-13 · Des nombres dans les listes
- Règle actuelle : `.claude/rules/tableau-de-bord.md` — « Le tableau de bord est le seul endroit où se voit ce qui reste à faire : aucun menu n'affiche de nombre, et les listes n'ont pas d'onglets avec des nombres. »
- Maquette / cahier : « des compteurs qui filtrent, la recherche, le tri d'un clic sur l'en-tête, les colonnes au choix, une vraie » (maquette/demo/app-listes.js, l. 3) ; boutons segmentés avec un nombre (`<span class="n">…`, app-listes.js, l. 58) ; README.md garde « Aucun menu n'affiche de nombre. »
- Nature : Changement voulu
- Proposition : Nouvelle règle : aucun menu n'affiche de nombre. Une liste peut montrer, sur ses filtres rapides, combien de fiches chacun garde. Ce qui reste à faire ne se voit toujours qu'au tableau de bord.

### ECR-14 · Une puce « 1 invitation » dans le menu
- Règle actuelle : `.claude/rules/tableau-de-bord.md` — « aucun menu n'affiche de nombre »
- Maquette / cahier : « <span class="chip info s">1 invitation</span> » après « Mon cabinet » (maquette/demo/app-fin2.js, l. 152, et app-ui.js, l. 168) ; la note du menu dit pourtant « Les nombres n’y sont que dans la proposition : PILIQI n’en met aucun dans ses menus. » (app-real.js)
- Nature : Écart probable de la maquette
- Proposition : La maquette contredit aussi son README. Pas de puce dans le menu. L'invitation en attente se montre au tableau de bord de la société.

### ECR-15 · Après l'enregistrement : la fiche ou la liste
- Règle actuelle : `.claude/rules/ecrans.md` — « Après chaque enregistrement, l'écran revient à la liste de la ressource. »
- Maquette / cahier : « go(JSON.parse(RM('produits', { x: p.id }))); » (maquette/demo/app-mag2.js, l. 242) et « go(JSON.parse(RM('fournisseurs', { x: x.id }))); » (l. 287) : la fiche s'ouvre. Clients et services reviennent à la liste.
- Nature : Point non tranché
- Proposition : Question. (a) Toujours la liste (règle actuelle). (b) La fiche après une création, la liste après une modification. (c) Suivre la maquette ressource par ressource. Recommandation : (a) ; la maquette n'est pas cohérente d'une ressource à l'autre.

### ECR-16 · Sur téléphone : des cartes, et des images à refaire
- Règle actuelle : `.claude/rules/ecrans.md` — « sur un téléphone, le tableau défile de côté dans son cadre. »
- Maquette / cahier : « Sur téléphone, ils s'affichent en cartes. » (ETAT.md, listes #46) ; « les 74 écrans du magasin aussi sur téléphone, à 390 px. » (REPRODUIRE.md) ; « Sur mobile : l'espace société et la consultation ; la production se fait sur ordinateur. » (cahier §4.5)
- Nature : Changement voulu
- Proposition : Nouvelle règle : sur téléphone, les listes du magasin s'affichent en cartes ; les autres tableaux défilent dans leur cadre. À signaler, sans certitude : piliqi-demo.html n'a pas de balise `viewport`, et les images de `modeles/ecrans/telephone/` font 1960 px de large (980 px × 2). Elles montrent probablement la mise en page d'ordinateur, pas celle du téléphone : à refaire avec la balise. Il n'y a aucune image téléphone pour la société, que le cahier veut sur mobile.

### ECR-17 · Une application mobile, ou pas
- Règle actuelle : aucune règle de `.claude/rules/` ne parle d'une application mobile.
- Maquette / cahier : « les deux passent par le web ou l'application mobile de Piliqi. » (cahier §1, Hypothèses) ; « Déposer une pièce depuis l'application Piliqi (photo recadrée, PDF, plusieurs pages) » (EF-M18-05) ; mais « Un logiciel ou une application à part : tout se fait dans Piliqi, dans l'espace cabinet et l'espace société. » (cahier §1, Hors périmètre). La maquette n'a aucun écran d'application, seulement « Photo (application mobile) » (app-cab.js).
- Nature : Maquette contre cahier
- Proposition : Question. (a) « L'application Piliqi » est le site sur téléphone ; la photo se prend avec le champ de fichier du navigateur. (b) Une application iOS et Android à part. Recommandation : (a), seule compatible avec le hors-périmètre.

### ECR-18 · La double authentification
- Règle actuelle : aucune règle de `.claude/rules/` ne parle de double authentification.
- Maquette / cahier : « RG-DR-02 : la double authentification est obligatoire pour tous les rôles du cabinet. » ; « la double authentification est proposée aux utilisateurs de la société, et obligatoire pour signer ou gérer la liaison. » (RG-M18-03) ; « Double authentification pour le cabinet ; SSO SAML ou OpenID Connect en option » (ENF-08). La maquette n'en montre aucun écran.
- Nature : Maquette contre cahier
- Proposition : Nouvelle règle : code à usage unique par application (TOTP), obligatoire pour les comptes du cabinet, proposé aux autres, exigé pour signer ou gérer la liaison. Les écrans s'ajoutent à la maquette. Le SSO est un service extérieur : soumis à l'éditeur (voir ECR-42).

---

## Gestes et notifications

### ECR-19 · Les cartes de notification (modèle A) ne sont pas montrées
- Règle actuelle : `.claude/rules/ecrans.md` — « Une notification de la cloche arrivée pendant qu'une page est ouverte s'y montre toute seule en carte (modèle A), dans les trois espaces »
- Maquette / cahier : la maquette n'a pas de carte qui arrive dans la page ; seules la cloche et des messages brefs (`fiNotify`, 4,2 s, app-real.js) existent.
- Nature : Fonction de PILIQI retirée
- Proposition : Les cartes du modèle A restent, dans les trois espaces. La maquette les ajoute.

### ECR-20 · Le clic dans la cloche marque la notification comme lue
- Règle actuelle : `.claude/rules/ecrans.md` — « la carte n'écrit rien sur la notification, que la cloche garde telle quelle, et seul son bouton la marque comme lue, comme dans la cloche ; »
- Maquette / cahier : « (S.rd[S.per] = S.rd[S.per] || []).push(ds.id); if (n && n.r) go(n.r); » (maquette/demo/app-ui.js, l. 324, `A.ntgo`) : un clic sur la notification la marque lue et ouvre sa page.
- Nature : Point non tranché
- Proposition : Question. (a) Dans la cloche, ouvrir une notification la marque lue (maquette) ; la carte du modèle A, elle, n'écrit rien. (b) Seul le bouton marque lu, partout (règle). Recommandation : (a). Ce geste appelle le serveur et change une donnée retenue : le compte rendu le dit.

### ECR-21 · Filtrer, trier, chercher, paginer : un appel au serveur
- Règle actuelle : `.claude/rules/ecrans.md` — « Un geste d'écran qui ne change que l'affichage de données déjà présentes dans la page (choisir un mois, déplier, replier, ouvrir « Voir les chiffres ») n'appelle jamais le serveur ni la base : la page contient déjà ce qu'il montre. » ; `CLAUDE.md` — « tout geste qui appelle le serveur change des données retenues, et le compte rendu du lot le dit. »
- Maquette / cahier : « des compteurs qui filtrent, la recherche, le tri d'un clic sur l'en-tête, les colonnes au choix, une vraie » (app-listes.js, l. 3 ; suite : pagination et total de la sélection)
- Nature : Point non tranché
- Proposition : Dans Filament, filtrer, trier, chercher, changer de page ou de colonnes appelle le serveur sans rien enregistrer. Question. (a) Ces gestes appellent le serveur ; le protocole 8 devient « change des données retenues ou charge des données absentes de la page ». (b) Charger toute la liste dans la page. Recommandation : (a). Le protocole prime sur la maquette : seul l'éditeur peut changer son point 8. Le total de la sélection se calcule dans la page, sans appel (zéro requête testée).

### ECR-22 · Les bulles d'information « i »
- Règle actuelle : `CLAUDE.md` — « Un geste qui ne change que l'affichage de données déjà présentes dans la page (choisir un mois, déplier, replier, ouvrir « Voir les chiffres ») n'appelle jamais le serveur »
- Maquette / cahier : « Une longue explication sous un champ devient une bulle d'information (« i ») qu'on ouvre en appuyant. » (README.md) ; « sur téléphone, un survol ne suffit pas, il faut une `hintAction` ou un petit composant Blade qui s'ouvre au toucher » (REPRODUIRE.md). Une `hintAction` de Filament ouvre sa fenêtre par le serveur.
- Nature : Changement voulu
- Proposition : Nouvelle règle : une longue explication sous un champ devient une bulle « i », qui s'ouvre au toucher, au clic et au clavier, par un composant Blade, sans appel au serveur (zéro requête testée). Jamais une `hintAction`.

### ECR-23 · La page « Accès refusé » et le refus générique
- Règle actuelle : `CLAUDE.md` — « ni refus qui révélerait qu'une donnée appartient à un autre magasin ou à une autre société » ; `.claude/rules/ecrans.md` — « Écrans : une erreur métier s'affiche partout en alerte claire, en français, qui dit pourquoi le geste est refusé, jamais en erreur technique. »
- Maquette / cahier : « Cette page n’est pas ouverte à votre compte. » (app-real.js, `fi403`) ; « 'Votre compte ne peut pas faire cela.' » (app-clients.js) ; « la policy refuse, et l'entrée n'est pas dans le menu » (REPRODUIRE.md). PILIQI n'a aujourd'hui qu'une page 404 et une page 419.
- Nature : Point non tranché
- Proposition : Nouvelle règle : une page 403 en français (« Cette page n'est pas ouverte à votre compte. ») pour un écran de l'espace courant que le rôle n'a pas. Une fiche d'un autre magasin ou d'une autre société reste « Page introuvable ». Un geste refusé dit quelle autorisation manque, jamais « Votre compte ne peut pas faire cela. » seul.

### ECR-24 · La version des règles n'est affichée que dans le bandeau de démonstration
- Règle actuelle : `.claude/rules/ecrans.md` — « Ce qui n'est que de la démonstration dans la maquette ne se reproduit pas »
- Maquette / cahier : « Version des règles affichée en permanence (2027.4, du 1er décembre 2027) et appliquée sans action du cabinet » (cahier §4.6) ; dans la maquette, « Règles à jour · ${RULES_V} » est un bouton de `band()`, le bandeau « Démonstration » (app-fin2.js, l. 68), qui ne se reproduit pas.
- Nature : Maquette contre cahier
- Proposition : La version des règles s'affiche hors du bandeau, en bas du menu, avec un lien vers « Veille et mises à jour ». Question : dans le cabinet seul, ou aussi dans la société ? Recommandation : les deux.

### ECR-25 · Clavier, chiffres alignés, états, confirmations, accessibilité
- Règle actuelle : `.claude/rules/ecrans.md` — « contraste AA (4,5:1 pour le texte, 3:1 pour les grands textes et les bordures utiles) » (seule exigence d'accessibilité écrite)
- Maquette / cahier : « Production entièrement utilisable au clavier ; tableaux denses ; montants alignés à droite, en chiffres de largeur fixe. » ; « Chaque état est dit par une couleur et par un mot » ; « Actions irréversibles (validation, clôture, télétransmission) toujours confirmées. » (cahier §4.5) ; « WCAG 2.1 niveau AA » (ENF-19)
- Nature : Changement voulu
- Proposition : Nouvelles règles d'écran : tout se fait au clavier ; montants à droite en chiffres de largeur fixe ; chaque état a une couleur et un mot ; tout geste irréversible se confirme ; WCAG 2.1 AA complet pour la société et le téléphone. Un test automatique WCAG (axe-core) serait un outil Node : il faut l'accord de l'éditeur (règle d'outillage).

### ECR-26 · Navigateurs à tenir
- Règle actuelle : `.claude/rules/outillage.md` — « Aucun outil Node (Vite, Tailwind) tant qu'aucun thème d'écran personnalisé n'existe, sauf Playwright, qui ne sert qu'aux tests en navigateur. » (les tests tournent aujourd'hui sous Chromium seul ; aucune règle ne fixe les navigateurs)
- Maquette / cahier : « Chrome, Edge, Firefox, Safari (deux dernières versions) ; iOS et Android » (ENF-20)
- Nature : Point non tranché
- Proposition : Question. (a) Tous les tests en navigateur sous Chromium, plus un petit groupe sous Firefox et WebKit dans la CI. (b) Chromium seul, les autres vérifiés à la main avant la production. Recommandation : (a).

### ECR-27 · La recherche Ctrl K
- Règle actuelle : aucune règle écrite ; PILIQI coupe la recherche globale de ses ressources (`$isGloballySearchable = false`, 10 fois dans `app/`).
- Maquette / cahier : « Menus de Piliqi, société en vert et cabinet en bleu, police Inter, mode sombre, téléphone, recherche au clavier (Ctrl K) » (cahier §4.6). Dans la maquette, Ctrl K ouvre une palette qui mène aux écrans (`paletteItems`, app-fin2.js), avec « Qui regarde », qui est de la démonstration.
- Nature : Point non tranché
- Proposition : Nouvelle règle : Ctrl K ouvre une palette des écrans permis au compte, sans appel au serveur, sans « Qui regarde ». Question : chercher aussi des fiches (clients, factures) du magasin actif ? Recommandation : les écrans seuls, comme la maquette.

---

## Journal d'audit

### ECR-28 · Durée de conservation affichée : 6 ans pour tout
- Règle actuelle : `.claude/rules/caisse-et-clotures.md` — « Les documents, registres, journaux des événements et le journal d'audit des opérations se conservent 10 ans, sans aucune purge, même après la résiliation. » et « les entrées d'audit de gestion des accès (après 5 ans) ; »
- Maquette / cahier : « ['Conservée jusqu’au', fd(addDays(x.at.slice(0, 10), 6 * 365 + 1))] » (maquette/demo/app-real4.js, `pgAuditView`) : 6 ans pour toute entrée ; le cahier dit « Inaltérable, conservée 10 ans » (ENF-14).
- Nature : Écart probable de la maquette
- Proposition : La maquette contredit aussi le cahier (10 ans). La règle par catégorie reste : opérations 10 ans, accès 5 ans, vérification 5 ans après la fin de la relation. « Conservée jusqu'au » se calcule par catégorie. ENF-14 se lit « jusqu'à 10 ans selon la catégorie ».

### ECR-29 · L'adresse d'origine des actions sensibles
- Règle actuelle : `.claude/rules/emails-audit-fichiers.md` — « L'adresse IP et le navigateur, du journal d'audit comme du journal des événements de la caisse, sont rangés à part, jamais dans un contenu signé, et effacés après 1 an. »
- Maquette / cahier : « les actions sensibles (validation, clôture, télétransmission, export du FEC, changement de droits, liaison) sont tracées : qui, quand, quoi, depuis quelle adresse. » (RG-DR-03) ; la maquette s'accorde avec la règle : « Hors de l’empreinte de l’entrée, effacée 12 mois après elle. » (app-real4.js)
- Nature : Point non tranché
- Proposition : Pas de vraie contradiction si « adresse » veut dire adresse IP. Règle proposée : l'adresse IP des actions sensibles du cabinet est notée, à part, et effacée après 1 an, comme les autres.

### ECR-30 · Qui lit le journal d'audit dans le cabinet
- Règle actuelle : `.claude/rules/emails-audit-fichiers.md` — « Il est en ajout seul, chaîné par magasin et par société et protégé contre toute modification, consultable par le propriétaire seul. » ; `.claude/rules/ecrans.md` — « jamais celles des gestes réservés au propriétaire (journal d'audit, administrateurs, expert-comptable de la société). »
- Maquette / cahier : ECRANS.md ouvre l'écran 221 « Journal d’audit » à « claire, paul, ines » et le 215 à « claire » seule ; le 221 dit « Rien ne s’efface : une correction est une nouvelle ligne. » et montre « Chaque action faite sur un dossier, par le cabinet comme par le client » (app-fin2.js, `cabAudit`) ; le menu proposé le renomme « Journal des dossiers » (app-cabr.js) ; « chaque événement de liaison (invitation, acceptation, changement de partage, fin) est tracé et visible des deux côtés. » (RG-LI-11)
- Nature : Changement voulu
- Proposition : Nouvelle règle : le journal d'audit de la société reste au propriétaire ; le journal du cabinet entier reste au propriétaire du cabinet ; un « Journal des dossiers » montre à chaque compte du cabinet les entrées des dossiers qui lui sont ouverts. Question : y voit-il (a) les actions du cabinet et les événements de liaison seulement, ou (b) aussi les actions du client ? Recommandation : (a), la lecture hors de la société reste au plus juste.

### ECR-31 · De nouvelles entrées d'audit
- Règle actuelle : `.claude/rules/emails-audit-fichiers.md` — « Journal d'audit : les opérations importantes (factures, paiements, autorisations, liens avec un cabinet, procédures, réglages de la société et paramètres des magasins) s'inscrivent au journal d'audit de la société. »
- Maquette / cahier : « Accès limité aux rôles habilités ; chaque consultation tracée » (ENF-23, données des salariés et foyers fiscaux) ; « Piste d'audit sur toutes les données comptables et les paramètres (auteur, date, avant, après) » (ENF-14) ; « Chaque interface journalise ses échanges (date, contenu envoyé, réponse) et se rejoue sans doublon en cas d'échec. » (§30) ; livre de police : inscription, mention, ouverture, clôture et présentation notées au journal d'audit (§4.7).
- Nature : Changement voulu
- Proposition : La liste s'élargit : écritures comptables, livre de police, consultations des données des salariés et des foyers fiscaux, valeur avant et après d'un paramètre. Les échanges des interfaces vont dans un journal à part, pas dans l'audit. Toujours « sans donnée personnelle inutile ».

### ECR-32 · L'export CSV d'un journal ne laisse pas de trace dans la maquette
- Règle actuelle : `.claude/rules/emails-audit-fichiers.md` — « Chacun ne reçoit que les documents qu'il peut voir ; chaque téléchargement s'inscrit au journal d'audit. »
- Maquette / cahier : « L'export CSV d'un journal n'a pas de table : il s'écrit au journal d'audit du client, avec le compte du cabinet qui l'a fait. » (cahier/2-base-de-donnees.md) ; « Non : pas d'autorisation à part. Il reste écrit au journal d'audit du client, avec le compte du cabinet qui l'a fait. » (ETAT.md, réponse 13) ; mais `A.cptcsv` (maquette/demo/app-compta.js, l. 185) n'appelle jamais `audit(` (aucune occurrence dans le fichier).
- Nature : Maquette contre cahier
- Proposition : Le cahier a raison : chaque export CSV d'un journal s'inscrit au journal d'audit du client, au nom du compte du cabinet. La maquette se corrige.

---

## Téléchargements

### ECR-33 · L'autorisation de télécharger est accordée d'office
- Règle actuelle : `.claude/rules/emails-audit-fichiers.md` — « L'autorisation « télécharger les documents par période » n'appartient d'office qu'au propriétaire, qui la coche compte par compte (jamais précochée, même pour un responsable), et pour le cabinet lié par le propriétaire du client. »
- Maquette / cahier : « dl: prop || admin || resp » (maquette/demo/app-mag.js, l. 180) ; « h += fiNav('Télécharger les documents', 'download', { v: 's', t: 'dl' }, r); » sans condition (app-real.js, l. 246) ; ECRANS.md ouvre 014 et 053 aux responsables et 108 aux administrateurs. Contre : « const AUT_PROPRIO = ['documents.telecharger', 'tableau_de_bord.graphiques', 'charges.ajouter']; » (app-auts.js, l. 34), « Trois cases sont réservées au propriétaire : télécharger les documents, voir les graphiques du tableau de bord, ajouter les charges. » (COMPTES.md) et « jamais accordée par défaut » (app-zip.js).
- Nature : Écart probable de la maquette
- Proposition : La règle reste. Les écrans 014, 053 et 108 et l'entrée du menu ne s'ouvrent qu'aux comptes qui ont la case. La maquette corrige `droitsMag` et `sideSoc`.

### ECR-34 · Le ZIP du mois en un clic, depuis « Ventes et achats »
- Règle actuelle : `.claude/rules/emails-audit-fichiers.md` — « La liste de ses téléchargements se relit d'elle-même tant que l'un d'eux est en préparation, et dit, au bout de deux minutes, que le service des tâches en arrière-plan doit tourner. » et « Les pièces des charges vont, telles qu'enregistrées, dans le dossier « Charges » du ZIP ; une charge sans pièce est dite « Manquante » dans le récapitulatif. »
- Maquette / cahier : « enregistre en un seul fichier ZIP les documents du mois » ; « le ZIP contient aussi « sommaire.csv » : une ligne par pièce ; » ; « aucun outil extérieur : le PDF et le ZIP s'écrivent ici. » (maquette/demo/app-zip.js, en-tête) : un second chemin de téléchargement, immédiat, avec un autre sommaire.
- Nature : Point non tranché
- Proposition : Question. (a) Le bouton du journal passe par la même machinerie que « Télécharger les documents » : préparé en arrière-plan, lien 7 jours, même récapitulatif. (b) Un ZIP immédiat dans la page. Recommandation : (a), une seule façon de faire et de tracer.

### ECR-35 · Les CSV de la maquette ne désamorcent pas les formules
- Règle actuelle : `.claude/rules/charges-et-tva.md` — « un texte qui commencerait comme une formule précédé d'une apostrophe » (PILIQI le fait aussi dans ses CSV, par `CelluleDeTableur`)
- Maquette / cahier : « return /[;"\n]/.test(s) ? '"' + s.replace(/"/g, '""') + '"' : s; » (maquette/demo/app-compta.js, l. 187, et app-zip.js, l. 361)
- Nature : Écart probable de la maquette
- Proposition : Règle générale : tout CSV et tout tableur de PILIQI fait précéder d'une apostrophe un texte qui commence comme une formule.

### ECR-36 · Des exports XLSX
- Règle actuelle : `.claude/rules/emails-audit-fichiers.md` — « puis qu'on télécharge en PDF dans un ZIP ou en récapitulatif CSV. »
- Maquette / cahier : « Exports d'éditions et de listes » en « XLSX, CSV » (cahier §30, tableau des interfaces)
- Nature : Changement voulu
- Proposition : Nouvelle règle : les éditions et les listes s'exportent aussi en XLSX, avec le même outil que l'état des charges en Excel et le même désamorçage.

---

## Fichiers reçus

### ECR-37 · Le format HEIC
- Règle actuelle : `.claude/rules/emails-audit-fichiers.md` — « Type lu dans son contenu (PDF, JPEG ou PNG), nom réécrit avec l'extension de ce type, sans caractère invisible. »
- Maquette / cahier : « La copie de la pièce d’identité se joint en PDF ou en photo (JPG, PNG, HEIC). » (maquette/demo/app-livre.js, l. 270) ; « accept=".pdf,.jpg,.jpeg,.png,.heic" » (app-livre.js)
- Nature : Point non tranché
- Proposition : Question. (a) Accepter HEIC et le convertir en JPEG à la réception ; il faut une bibliothèque HEIC sur le serveur et sur le poste Windows. (b) Refuser HEIC avec un message clair ; le champ photo du navigateur envoie en général du JPEG. Recommandation : (b), sans certitude sur le comportement de chaque téléphone.

### ECR-38 · Une pièce reçue affichée dans la page
- Règle actuelle : `.claude/rules/emails-audit-fichiers.md` — « Une pièce reçue se télécharge toujours en pièce jointe, jamais affichée dans une page de PILIQI. »
- Maquette / cahier : « Dans PILIQI, le fichier s’affiche ici et s’imprime avec cette page. » (maquette/demo/app-livre.js, l. 906, récépissé) ; photos des objets affichées et imprimées dans la fiche du rachat (app-livre.js, l. 800 à 806) ; « la pièce à gauche avec les zones lues, la proposition d'écriture à droite. » (E-M03-02)
- Nature : Changement voulu
- Proposition : Nouvelle règle : une photo reçue, déjà réenregistrée sans métadonnées par PILIQI, peut s'afficher dans une page, servie par PILIQI avec un type fixe et `nosniff`. Question pour un PDF reçu : (a) jamais affiché ; (b) montré en images rendues par le serveur. Recommandation : (b) seulement pour l'écran de lecture des pièces (E-M03-02), (a) ailleurs.

### ECR-39 · Garder l'original sans modification
- Règle actuelle : `.claude/rules/emails-audit-fichiers.md` — « Une photo est décodée et réenregistrée sans ses métadonnées (position GPS comprise), l'empreinte du fichier reçu restant au journal d'audit. »
- Maquette / cahier : « le fichier d'origine est conservé sans modification, avec son empreinte SHA-256 et sa date de réception. » (RG-M03-01)
- Nature : Point non tranché
- Proposition : Question. (a) Garder l'original tel quel, jamais servi, et ne servir que la copie nettoyée. (b) Ne garder que la copie nettoyée et l'empreinte de l'original (règle actuelle). Recommandation : (b) pour les photos ; un PDF ou un XML reçu n'est déjà jamais modifié. Je ne suis pas sûr de l'exigence légale pour une photo d'une facture papier : à vérifier.

### ECR-40 · De nouvelles sortes de pièces reçues
- Règle actuelle : `.claude/rules/emails-audit-fichiers.md` — « Fichiers reçus : toute pièce déposée (pièce du fournisseur, à l'écran ou par l'API, pièce de la vérification de la société) est contrôlée avant d'être enregistrée. »
- Maquette / cahier : « La copie de la pièce d’identité se joint en PDF ou en photo (JPG, PNG, HEIC). » (app-livre.js) ; « Déposer une pièce depuis l'application Piliqi (photo recadrée, PDF, plusieurs pages) » (EF-M18-05) ; « une adresse e-mail propre à chaque dossier et des connecteurs. » (EF-M03-01) ; « Lire par OCR les PDF et les photos » (EF-M03-03)
- Nature : Changement voulu
- Proposition : La règle vaut pour toute pièce reçue : livre de police (pièce d'identité, photos, bon signé, récépissé), pièces du cabinet et de la société, pièces jointes des messages, pièces reçues par e-mail. Même contrôle et même antivirus. La durée de conservation d'une copie de pièce d'identité est à fixer. L'OCR, extérieur ou local, se soumet à l'éditeur.

---

## E-mails et services extérieurs

### ECR-41 · E-mails : comptes du cabinet et adresse de collecte
- Règle actuelle : `.claude/rules/emails-audit-fichiers.md` — « E-mails : au plus 60 e-mails par heure et par membre et 200 par heure et par magasin, une relance par jour et par facture. »
- Maquette / cahier : « Adresse de collecte par dossier, notifications » (cahier §30) ; « une adresse e-mail propre à chaque dossier et des connecteurs. » (EF-M03-01) ; « notification et relance » (EF-M18-04, questions du cabinet). Un cabinet n'a pas de magasin : la limite par magasin ne s'applique pas.
- Nature : Point non tranché
- Proposition : Nouvelle règle : au plus 60 e-mails par heure et par compte du cabinet, 200 par heure et par cabinet, une relance par jour et par question. L'adresse de collecte demande un service de réception des e-mails : soumis à l'éditeur, dans un lot à part.

### ECR-42 · Les services extérieurs du cahier
- Règle actuelle : `.claude/rules/outillage.md` — « restent soumis à l'éditeur un paquet ou un service payant et un service extérieur qui recevrait des données de PILIQI. » ; `.claude/rules/ecrans.md` — « Aucun formulaire ne part vers un autre site, et aucune page n'élargit `form-action` dans sa politique de contenu. »
- Maquette / cahier : « Prestataire conforme au règlement eIDAS » ; « EBICS, API DSP2 par un agrégateur agréé » ; « Double authentification pour le cabinet ; SSO SAML ou OpenID Connect en option » (cahier §30 et §31). La maquette dit l'inverse pour le ZIP : « aucun outil extérieur : le PDF et le ZIP s'écrivent ici. »
- Nature : Point non tranché
- Proposition : Chaque service se soumet à l'éditeur, un par un, avant son lot : signature eIDAS, agrégateur bancaire, OCR, réception d'e-mails, plateformes agréées, SSO. Un passage par un prestataire (signature, SSO, banque) envoie un formulaire vers un autre site : la règle d'écran se réécrit avec la liste des sites permis.

### ECR-43 · Réversibilité et effacement contre conservation sans purge
- Règle actuelle : `.claude/rules/caisse-et-clotures.md` — « Les documents, registres, journaux des événements et le journal d'audit des opérations se conservent 10 ans, sans aucune purge, même après la résiliation. »
- Maquette / cahier : « Export de tout le cabinet en une fois, livré dans les 30 jours de la demande ; données supprimées ensuite avec une attestation. » (cahier §32) ; « export et effacement des données personnelles hors obligations légales » (ENF-16)
- Nature : Point non tranché
- Proposition : Question. (a) L'export se livre, puis seules les données sans obligation de conservation s'effacent ; l'attestation dit ce qui est gardé et jusqu'à quand. (b) Tout s'efface après l'export. Recommandation : (a), seule compatible avec la règle des 10 ans.

### ECR-44 · Hébergement, chiffrement, sauvegardes
- Règle actuelle : aucune règle de `.claude/rules/` ne fixe l'hébergement, le chiffrement ni les sauvegardes.
- Maquette / cahier : « TLS 1.2 minimum en transit, AES-256 au repos » (ENF-09) ; « RPO 1 h, RTO 4 h ; sauvegardes chiffrées sur un second site ; test de restauration chaque trimestre » (ENF-13) ; données en France ou dans l'Union européenne (ENF-12)
- Nature : Point non tranché
- Proposition : Règles à écrire avant la mise en production, reprises du cahier. Le choix de l'hébergeur, payant, se soumet à l'éditeur.

### ECR-45 · La messagerie : qui voit les messages d'un dossier
- Règle actuelle : aucune règle de `.claude/rules/` ne parle d'une messagerie.
- Maquette / cahier : « Les messages sont rattachés au dossier : toute l’équipe du cabinet les voit » (maquette/demo/app-cab.js, `cabMsgs`) ; le même code filtre les dossiers avec « DLIST.filter(dosVisible) », donc par compte ; « Messagerie avec le cabinet, un fil par sujet, rattaché au dossier. » (EF-M18-10)
- Nature : Écart probable de la maquette
- Proposition : Le texte de la maquette contredit son code. Nouvelle règle : un compte du cabinet ne voit les fils que des dossiers qui lui sont ouverts ; côté société, les comptes autorisés du client. Le texte de l'écran se corrige.

---

## Outillage et divers

### ECR-46 · Les outils de la maquette contre la règle du poste Windows
- Règle actuelle : `.claude/rules/outillage.md` — « Poste de l'éditeur sous Windows (XAMPP) : aucun code ni aucune commande n'y exige un programme Unix »
- Maquette / cahier : README.md demande Node, Playwright, Python 3 et `pdftotext`, et `run-all.sh` ; `CLAUDE.md` le permet : « passe les tests de la maquette (`maquette/run-all.sh`, qui se lancent sur la machine, à la différence de ceux de PILIQI) ».
- Nature : Point non tranché
- Proposition : Écrire dans outillage.md que la règle du poste Windows et la règle « aucun outil Node » visent PILIQI, pas la maquette, qui se construit et se teste sur la machine de Claude.

### ECR-47 · Quantités entières et heures
- Règle actuelle : `.claude/rules/ecrans.md` — « Les quantités s'affichent et se saisissent entières (« 2 », jamais « 2.000 »). »
- Maquette / cahier : « absences, heures et primes par salarié » (EF-M19-04) ; honoraires au « temps passé » (EF-M17-05)
- Nature : Point non tranché
- Proposition : La règle vise les quantités de produits. Les heures se saisissent en heures et minutes (« 7 h 30 »), jamais en décimales. À confirmer.

### ECR-48 · Écrans de PILIQI que la maquette ne montre pas
- Règle actuelle : `.claude/rules/ecrans.md` — « Exception : les écrans de la maquette du nouveau PILIQI »
- Maquette / cahier : aucun écran de connexion, de mot de passe oublié ni de profil dans `maquette/demo/` (aucune occurrence de « Mot de passe oublié » ni de « Profil ») ; ETAT.md annonce des pages « Hors connexion » dans la toile de style, inachevée (#33).
- Nature : Fonction de PILIQI retirée
- Proposition : Fonction non montrée plutôt que retirée. Ces écrans restent tels quels dans PILIQI tant que la maquette ne les montre pas. La maquette les ajoute avec la double authentification (ECR-18).

---

## Bilan par nature

- Écart probable de la maquette : 6 (ECR-11, 14, 28, 33, 35, 45)
- Fonction de PILIQI retirée : 3 (ECR-06, 19, 48)
- Maquette contre cahier (dont README, REPRODUIRE ou cahier contre CLAUDE.md) : 10 (ECR-01, 02, 04, 05, 07, 08, 17, 18, 24, 32)
- Changement voulu : 9 (ECR-13, 16, 22, 25, 30, 31, 36, 38, 40)
- Point non tranché : 20 (ECR-03, 09, 10, 12, 15, 20, 21, 23, 26, 27, 29, 34, 37, 39, 41, 42, 43, 44, 46, 47)

---

## Nouveautés sans règle

- Messagerie avec le cabinet, un fil par sujet, rattachée au dossier (EF-M18-10).
- Échéancier du cabinet.
- Questions du cabinet avec notification et relance (EF-M18-04).
- Palette Ctrl K vers les écrans.
- Bulles d'information « i ».
- Version des règles affichée et écran « Veille et mises à jour ».
- Double authentification, SSO en option.
- Adresse e-mail de collecte par dossier.
- Lecture des pièces par OCR, pièce et proposition côte à côte.
- Exports XLSX des éditions et des listes.
- API publique REST, webhooks, OAuth 2.0.
- Signature électronique par un prestataire eIDAS.
- Utilisation complète au clavier, WCAG 2.1 AA.
- Journal des échanges de chaque interface, rejoué sans doublon.
- Consultations tracées pour les salariés et les foyers fiscaux.
- « Journal des dossiers » pour les comptes du cabinet.
- Photo d'une pièce depuis le téléphone, recadrée, sur plusieurs pages.
- Présentation du livre de police en PDF, notée au journal d'audit.
- Hébergement en France ou UE, chiffrement, sauvegardes, RPO et RTO.
- Réversibilité du cabinet : export complet en 30 jours et attestation.
- Listes du magasin en cartes sur téléphone, compteurs qui filtrent, colonnes au choix, total de la sélection.
- ZIP du mois depuis « Ventes et achats » avec son sommaire.
