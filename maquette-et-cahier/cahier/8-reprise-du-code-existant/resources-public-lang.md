# Code existant : `resources`, `public`, `lang`

175 fichiers : 58 à garder, 95 à adapter, 1 à remplacer, 21 à retirer. Méthode, sorts et totaux : `0-index.md`.

| Fichier | Sort | Lot | Ce qui change |
| --- | --- | --- | --- |
| `lang/fr.json` | garder | L01 | messages en français clair (validation, mots de passe) |
| `lang/fr/passwords.php` | garder | L01 | messages en français clair (validation, mots de passe) |
| `lang/fr/validation.php` | garder | L01 | messages en français clair (validation, mots de passe) |
| `public/.htaccess` | garder | L01 | rien |
| `public/css/app/arrondi-du-prix-de-vente.css` | adapter | L19 | copie publiée de `resources/css/arrondi-du-prix-de-vente.css` par `php artisan filament:assets` ; suit sa source |
| `public/css/app/bandeau-de-la-demonstration.css` | retirer | L01 | retiré : ancien site de démonstration, remplacé par la maquette (décision de l'éditeur du 07/12/2026, `demonstration.md`) |
| `public/css/app/cartes-des-notifications.css` | adapter | L08 | copie publiée de `resources/css/cartes-des-notifications.css` par `php artisan filament:assets` ; suit sa source |
| `public/css/app/charges.css` | adapter | L34 | copie publiée de `resources/css/charges.css` par `php artisan filament:assets` ; suit sa source |
| `public/css/app/demonstration.css` | retirer | L01 | retiré : ancien site de démonstration, remplacé par la maquette (décision de l'éditeur du 07/12/2026, `demonstration.md`) |
| `public/css/app/deux-modes.css` | adapter | L06 | copie publiée de `resources/css/deux-modes.css` par `php artisan filament:assets` ; suit sa source |
| `public/css/app/fenetres-de-selection.css` | adapter | L21 | copie publiée de `resources/css/fenetres-de-selection.css` par `php artisan filament:assets` ; suit sa source |
| `public/css/app/graphiques.css` | adapter | L29 | copie publiée de `resources/css/graphiques.css` par `php artisan filament:assets` ; suit sa source |
| `public/css/app/pied-du-site.css` | retirer | L01 | retiré : ancien site de démonstration, remplacé par la maquette (décision de l'éditeur du 07/12/2026, `demonstration.md`) |
| `public/css/app/rangees-choisies.css` | adapter | L06 | copie publiée de `resources/css/rangees-choisies.css` par `php artisan filament:assets` ; suit sa source |
| `public/css/app/releves-de-caisse.css` | adapter | L24 | copie publiée de `resources/css/releves-de-caisse.css` par `php artisan filament:assets` ; suit sa source |
| `public/css/app/tableaux.css` | adapter | L06 | copie publiée de `resources/css/tableaux.css` par `php artisan filament:assets` ; suit sa source |
| `public/css/filament/filament/app.css` | garder | L01 | ressource publiée par Filament 3.3.55 (`php artisan filament:assets`), jamais modifiée à la main |
| `public/css/filament/forms/forms.css` | garder | L01 | ressource publiée par Filament 3.3.55 (`php artisan filament:assets`), jamais modifiée à la main |
| `public/css/filament/support/support.css` | garder | L01 | ressource publiée par Filament 3.3.55 (`php artisan filament:assets`), jamais modifiée à la main |
| `public/favicon.ico` | garder | L01 | rien |
| `public/fonts/inter/LICENSE.txt` | garder | L06 | police Inter servie par PILIQI, jamais par un autre site (S157) |
| `public/fonts/inter/inter-latin-ext-wght-italic.woff2` | garder | L06 | police Inter servie par PILIQI, jamais par un autre site (S157) |
| `public/fonts/inter/inter-latin-ext-wght-normal.woff2` | garder | L06 | police Inter servie par PILIQI, jamais par un autre site (S157) |
| `public/fonts/inter/inter-latin-wght-italic.woff2` | garder | L06 | police Inter servie par PILIQI, jamais par un autre site (S157) |
| `public/fonts/inter/inter-latin-wght-normal.woff2` | garder | L06 | police Inter servie par PILIQI, jamais par un autre site (S157) |
| `public/fonts/inter/inter.css` | garder | L06 | police Inter servie par PILIQI, jamais par un autre site (S157) |
| `public/index.php` | garder | L01 | rien |
| `public/js/demonstration/entrer-dans-la-demonstration.js` | retirer | L01 | retiré : ancien site de démonstration, remplacé par la maquette (décision de l'éditeur du 07/12/2026, `demonstration.md`) |
| `public/js/demonstration/envoyer-le-billet.js` | retirer | L01 | retiré : ancien site de démonstration, remplacé par la maquette (décision de l'éditeur du 07/12/2026, `demonstration.md`) |
| `public/js/filament/filament/app.js` | garder | L01 | ressource publiée par Filament 3.3.55 (`php artisan filament:assets`), jamais modifiée à la main |
| `public/js/filament/filament/echo.js` | garder | L01 | ressource publiée par Filament 3.3.55 (`php artisan filament:assets`), jamais modifiée à la main |
| `public/js/filament/forms/components/color-picker.js` | garder | L01 | ressource publiée par Filament 3.3.55 (`php artisan filament:assets`), jamais modifiée à la main |
| `public/js/filament/forms/components/date-time-picker.js` | garder | L01 | ressource publiée par Filament 3.3.55 (`php artisan filament:assets`), jamais modifiée à la main |
| `public/js/filament/forms/components/file-upload.js` | garder | L01 | ressource publiée par Filament 3.3.55 (`php artisan filament:assets`), jamais modifiée à la main |
| `public/js/filament/forms/components/key-value.js` | garder | L01 | ressource publiée par Filament 3.3.55 (`php artisan filament:assets`), jamais modifiée à la main |
| `public/js/filament/forms/components/markdown-editor.js` | garder | L01 | ressource publiée par Filament 3.3.55 (`php artisan filament:assets`), jamais modifiée à la main |
| `public/js/filament/forms/components/rich-editor.js` | garder | L01 | ressource publiée par Filament 3.3.55 (`php artisan filament:assets`), jamais modifiée à la main |
| `public/js/filament/forms/components/select.js` | garder | L01 | ressource publiée par Filament 3.3.55 (`php artisan filament:assets`), jamais modifiée à la main |
| `public/js/filament/forms/components/tags-input.js` | garder | L01 | ressource publiée par Filament 3.3.55 (`php artisan filament:assets`), jamais modifiée à la main |
| `public/js/filament/forms/components/textarea.js` | garder | L01 | ressource publiée par Filament 3.3.55 (`php artisan filament:assets`), jamais modifiée à la main |
| `public/js/filament/notifications/notifications.js` | garder | L01 | ressource publiée par Filament 3.3.55 (`php artisan filament:assets`), jamais modifiée à la main |
| `public/js/filament/support/support.js` | garder | L01 | ressource publiée par Filament 3.3.55 (`php artisan filament:assets`), jamais modifiée à la main |
| `public/js/filament/tables/components/table.js` | garder | L01 | ressource publiée par Filament 3.3.55 (`php artisan filament:assets`), jamais modifiée à la main |
| `public/js/filament/widgets/components/chart.js` | garder | L01 | ressource publiée par Filament 3.3.55 (`php artisan filament:assets`), jamais modifiée à la main |
| `public/js/filament/widgets/components/stats-overview/stat/chart.js` | garder | L01 | ressource publiée par Filament 3.3.55 (`php artisan filament:assets`), jamais modifiée à la main |
| `resources/caisse-securisee/cles-demonstration/.gitkeep` | retirer | L01 | retiré : clés de la caisse de l'ancien site de démonstration, remplacé par la maquette (décision de l'éditeur du 07/12/2026, `demonstration.md`) |
| `resources/caisse-securisee/cles/.gitkeep` | garder | L20 | dossier des clés de la caisse sécurisée, vide dans le dépôt |
| `resources/css/arrondi-du-prix-de-vente.css` | adapter | L19 | feuille écrite à la main (S56), réécrite avec les jetons de couleur et le gris Gray de la maquette (`REPRODUIRE.md`, S55), en clair et en sombre |
| `resources/css/cartes-des-notifications.css` | adapter | L08 | feuille écrite à la main (S56), réécrite avec les jetons de couleur et le gris Gray de la maquette (`REPRODUIRE.md`, S55), en clair et en sombre |
| `resources/css/charges.css` | adapter | L34 | feuille écrite à la main (S56), réécrite avec les jetons de couleur et le gris Gray de la maquette (`REPRODUIRE.md`, S55), en clair et en sombre |
| `resources/css/deux-modes.css` | adapter | L06 | feuille écrite à la main (S56), réécrite avec les jetons de couleur et le gris Gray de la maquette (`REPRODUIRE.md`, S55), en clair et en sombre |
| `resources/css/fenetres-de-selection.css` | adapter | L21 | feuille écrite à la main (S56), réécrite avec les jetons de couleur et le gris Gray de la maquette (`REPRODUIRE.md`, S55), en clair et en sombre |
| `resources/css/graphiques.css` | adapter | L29 | feuille écrite à la main (S56), réécrite avec les jetons de couleur et le gris Gray de la maquette (`REPRODUIRE.md`, S55), en clair et en sombre |
| `resources/css/rangees-choisies.css` | adapter | L06 | feuille écrite à la main (S56), réécrite avec les jetons de couleur et le gris Gray de la maquette (`REPRODUIRE.md`, S55), en clair et en sombre |
| `resources/css/releves-de-caisse.css` | adapter | L24 | feuille écrite à la main (S56), réécrite avec les jetons de couleur et le gris Gray de la maquette (`REPRODUIRE.md`, S55), en clair et en sombre |
| `resources/css/tableaux.css` | adapter | L06 | feuille écrite à la main (S56), réécrite avec les jetons de couleur et le gris Gray de la maquette (`REPRODUIRE.md`, S55), en clair et en sombre |
| `resources/views/achats/fiche-de-saisie.blade.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (1 occurrence) · L17 : rien d'autre : il suit déjà la maquette et les règles |
| `resources/views/avoirs/pdf.blade.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (2 occurrences) · L23 : rien d'autre : il suit déjà la maquette et les règles |
| `resources/views/cabinets/invitation-invalide.blade.php` | adapter | L01 | L01 : perd ses renvois aux fichiers retirés (`pied-de-page-du-site`) · L48 : rien d'autre : il suit déjà la maquette et les règles |
| `resources/views/cabinets/invitation-refusee.blade.php` | adapter | L01 | L01 : perd ses renvois aux fichiers retirés (`pied-de-page-du-site`) · L48 : rien d'autre : il suit déjà la maquette et les règles |
| `resources/views/cabinets/invitation.blade.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (1 occurrence) ; perd ses renvois aux fichiers retirés (`pied-de-page-du-site`) · L48 : rien d'autre : il suit déjà la maquette et les règles |
| `resources/views/cabinets/lien-expert-comptable-invalide.blade.php` | adapter | L01 | L01 : perd ses renvois aux fichiers retirés (`pied-de-page-du-site`) · L50 : rien d'autre : il suit déjà la maquette et les règles |
| `resources/views/cabinets/lien-expert-comptable.blade.php` | adapter | L01 | L01 : perd ses renvois aux fichiers retirés (`pied-de-page-du-site`) · L50 : rien d'autre : il suit déjà la maquette et les règles |
| `resources/views/cabinets/rattachement-invalide.blade.php` | adapter | L01 | L01 : perd ses renvois aux fichiers retirés (`pied-de-page-du-site`) · L50 : rien d'autre : il suit déjà la maquette et les règles |
| `resources/views/cabinets/rattachement.blade.php` | adapter | L01 | L01 : perd ses renvois aux fichiers retirés (`pied-de-page-du-site`) · L50 : rien d'autre : il suit déjà la maquette et les règles |
| `resources/views/charges/etat-pdf.blade.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (4 occurrences) · L34 : rien d'autre : il suit déjà la maquette et les règles |
| `resources/views/clotures/pdf.blade.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (1 occurrence) · L21 : rien d'autre : il suit déjà la maquette et les règles |
| `resources/views/code/saisir.blade.php` | adapter | L01 | L01 : perd ses renvois aux fichiers retirés (`pied-de-page-du-site`) · L09 : rien d'autre : il suit déjà la maquette et les règles |
| `resources/views/components/obligatoire.blade.php` | garder | L06 | rien : il suit déjà la maquette et les règles |
| `resources/views/courriers/code.blade.php` | garder | L09 | rien : il suit déjà la maquette et les règles |
| `resources/views/demonstration/attente.blade.php` | retirer | L01 | retiré : ancien site de démonstration, remplacé par la maquette (décision de l'éditeur du 07/12/2026, `demonstration.md`) |
| `resources/views/demonstration/bandeau.blade.php` | retirer | L01 | retiré : ancien site de démonstration, remplacé par la maquette (décision de l'éditeur du 07/12/2026, `demonstration.md`) |
| `resources/views/demonstration/billet.blade.php` | retirer | L01 | retiré : ancien site de démonstration, remplacé par la maquette (décision de l'éditeur du 07/12/2026, `demonstration.md`) |
| `resources/views/demonstration/choisir.blade.php` | retirer | L01 | retiré : ancien site de démonstration, remplacé par la maquette (décision de l'éditeur du 07/12/2026, `demonstration.md`) |
| `resources/views/demonstration/courriel.blade.php` | retirer | L01 | retiré : ancien site de démonstration, remplacé par la maquette (décision de l'éditeur du 07/12/2026, `demonstration.md`) |
| `resources/views/demonstration/courriels.blade.php` | retirer | L01 | retiré : ancien site de démonstration, remplacé par la maquette (décision de l'éditeur du 07/12/2026, `demonstration.md`) |
| `resources/views/demonstration/entrer.blade.php` | retirer | L01 | retiré : ancien site de démonstration, remplacé par la maquette (décision de l'éditeur du 07/12/2026, `demonstration.md`) |
| `resources/views/demonstration/invitation-du-cabinet.blade.php` | retirer | L01 | retiré : ancien site de démonstration, remplacé par la maquette (décision de l'éditeur du 07/12/2026, `demonstration.md`) |
| `resources/views/demonstration/quittee.blade.php` | retirer | L01 | retiré : ancien site de démonstration, remplacé par la maquette (décision de l'éditeur du 07/12/2026, `demonstration.md`) |
| `resources/views/devis/document.blade.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (4 occurrences) · L25 : rien d'autre : il suit déjà la maquette et les règles |
| `resources/views/devis/pdf.blade.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (1 occurrence) · L25 : rien d'autre : il suit déjà la maquette et les règles |
| `resources/views/devis/reponse-enregistree.blade.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (5 occurrences) ; perd ses renvois aux fichiers retirés (`pied-de-page-du-site`) · L25 : rien d'autre : il suit déjà la maquette et les règles |
| `resources/views/devis/reponse-invalide.blade.php` | adapter | L01 | L01 : perd ses renvois aux fichiers retirés (`pied-de-page-du-site`) · L25 : rien d'autre : il suit déjà la maquette et les règles |
| `resources/views/devis/reponse.blade.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (5 occurrences) ; perd ses renvois aux fichiers retirés (`pied-de-page-du-site`) · L25 : rien d'autre : il suit déjà la maquette et les règles |
| `resources/views/documents/pdf/blocs.blade.php` | garder | L21 | rien : il suit déjà la maquette et les règles |
| `resources/views/documents/pdf/client.blade.php` | garder | L21 | rien : il suit déjà la maquette et les règles |
| `resources/views/documents/pdf/en-tete.blade.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (4 occurrences) ; retire ce qui sert l'ancien site de démonstration, remplacé par la maquette (décision de l'éditeur du 07/12/2026, `demonstration.md`) · L21 : rien d'autre : il suit déjà la maquette et les règles |
| `resources/views/documents/pdf/lignes.blade.php` | garder | L21 | rien : il suit déjà la maquette et les règles |
| `resources/views/documents/pdf/livraison.blade.php` | garder | L21 | rien : il suit déjà la maquette et les règles |
| `resources/views/documents/pdf/pied.blade.php` | garder | L21 | rien : il suit déjà la maquette et les règles |
| `resources/views/documents/pdf/reglements.blade.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (1 occurrence) · L21 : rien d'autre : il suit déjà la maquette et les règles |
| `resources/views/documents/pdf/styles.blade.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (3 occurrences) · L21 : rien d'autre : il suit déjà la maquette et les règles |
| `resources/views/documents/pdf/tableau-des-reglements.blade.php` | garder | L21 | rien : il suit déjà la maquette et les règles |
| `resources/views/documents/pdf/totaux.blade.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (1 occurrence) · L21 : rien d'autre : il suit déjà la maquette et les règles |
| `resources/views/encaissements/pdf.blade.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (2 occurrences) · L24 : rien d'autre : il suit déjà la maquette et les règles |
| `resources/views/errors/404.blade.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (3 occurrences) · L06 : rien d'autre : il suit déjà la maquette et les règles |
| `resources/views/errors/419.blade.php` | garder | L06 | rien : il suit déjà la maquette et les règles |
| `resources/views/errors/mise-en-page.blade.php` | adapter | L01 | L01 : perd ses renvois aux fichiers retirés (`pied-de-page-du-site`) · L06 : rien d'autre : il suit déjà la maquette et les règles |
| `resources/views/factures/pdf.blade.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (3 occurrences) · L21 : rien d'autre : il suit déjà la maquette et les règles |
| `resources/views/filament/app/clients/consultations-vies.blade.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (1 occurrence) · L13 : rien d'autre : il suit déjà la maquette et les règles |
| `resources/views/filament/app/infolists/contenu-signe.blade.php` | adapter | L20 | mise en page refaite comme l'écran de la maquette qu'elle sert (`REPRODUIRE.md`) |
| `resources/views/filament/app/lignes-cochees-gardees.blade.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (1 occurrence) · L06 : rien d'autre : il suit déjà la maquette et les règles |
| `resources/views/filament/app/livewire/fenetre-du-selecteur-de-clients.blade.php` | adapter | L21 | mise en page refaite comme l'écran de la maquette qu'elle sert (`REPRODUIRE.md`) |
| `resources/views/filament/app/livewire/fenetre-du-selecteur-de-produits.blade.php` | adapter | L21 | mise en page refaite comme l'écran de la maquette qu'elle sert (`REPRODUIRE.md`) |
| `resources/views/filament/app/livewire/selecteur-de-clients.blade.php` | adapter | L21 | mise en page refaite comme l'écran de la maquette qu'elle sert (`REPRODUIRE.md`) |
| `resources/views/filament/app/livewire/selecteur-de-produits.blade.php` | adapter | L21 | mise en page refaite comme l'écran de la maquette qu'elle sert (`REPRODUIRE.md`) |
| `resources/views/filament/app/livewire/voir-plus-de-produits.blade.php` | adapter | L21 | mise en page refaite comme l'écran de la maquette qu'elle sert (`REPRODUIRE.md`) |
| `resources/views/filament/app/magasin-en-lecture-seule.blade.php` | adapter | L01 | L01 : renommé `resources/views/filament/app/etablissement-en-lecture-seule.blade.php` ; « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (4 occurrences) · L11 : rien d'autre : il suit déjà la maquette et les règles |
| `resources/views/filament/app/pages/aucun-magasin.blade.php` | retirer | L50 | retiré avec `AucunMagasin` : `cabinets.md`, « Le cabinet hors des établissements de son client » : aucun compte d'un cabinet ni de l'expert-comptable déclaré n'ouvre le panneau d'un établissement d'un client |
| `resources/views/filament/app/pages/auth/inscription-societe.blade.php` | adapter | L09 | mise en page refaite comme l'écran de la maquette qu'elle sert (`REPRODUIRE.md`) |
| `resources/views/filament/app/pages/caisse.blade.php` | adapter | L24 | mise en page refaite comme l'écran de la maquette qu'elle sert (`REPRODUIRE.md`) |
| `resources/views/filament/app/pages/essai-du-bareme.blade.php` | adapter | L19 | mise en page refaite comme l'écran de la maquette qu'elle sert (`REPRODUIRE.md`) |
| `resources/views/filament/app/pages/formulaire-de-parametres.blade.php` | adapter | L11 | mise en page refaite comme l'écran de la maquette qu'elle sert (`REPRODUIRE.md`) |
| `resources/views/filament/app/pages/la-societe.blade.php` | adapter | L11 | mise en page refaite comme l'écran de la maquette qu'elle sert (`REPRODUIRE.md`) |
| `resources/views/filament/app/pages/tableau-de-bord-de-la-societe.blade.php` | retirer | L50 | L29 : perd ses graphiques et ses chiffres clés (`cabinets.md` : ni le cabinet lié ni l'expert-comptable déclaré ne voient les chiffres clés ni les graphiques du tableau de bord de leur client) · L50 : retiré avec `TableauDeBordDeLaSociete` : `cabinets.md`, « Le cabinet hors des établissements de son client » : aucun compte d'un cabinet ni de l'expert-comptable déclaré n'ouvre le panneau d'un établissement d'un client |
| `resources/views/filament/app/saisie-protegee.blade.php` | adapter | L12 | mise en page refaite comme l'écran de la maquette qu'elle sert (`REPRODUIRE.md`) |
| `resources/views/filament/app/widgets/a-faire-apercu.blade.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (1 occurrence) · L29 : rien d'autre : il suit déjà la maquette et les règles |
| `resources/views/filament/app/widgets/bienvenue-apercu.blade.php` | adapter | L29 | mise en page refaite comme l'écran de la maquette qu'elle sert (`REPRODUIRE.md`) |
| `resources/views/filament/bienvenue.blade.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (1 occurrence) ; retire ce qui sert l'ancien site de démonstration, remplacé par la maquette (décision de l'éditeur du 07/12/2026, `demonstration.md`) ; perd ses renvois aux fichiers retirés (`SiteDePiliqi`) · L29 : rien d'autre : il suit déjà la maquette et les règles |
| `resources/views/filament/cabinet/pages/invitations-et-demandes.blade.php` | adapter | L48 | mise en page refaite comme l'écran de la maquette qu'elle sert (`REPRODUIRE.md`) |
| `resources/views/filament/cabinet/pages/tableau-de-bord-du-cabinet.blade.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (2 occurrences) ; retire ce qui sert l'ancien site de démonstration, remplacé par la maquette (décision de l'éditeur du 07/12/2026, `demonstration.md`) ; perd ses renvois aux fichiers retirés (`MaDemonstration`) · L48 : rien d'autre : il suit déjà la maquette et les règles |
| `resources/views/filament/cabinet/pages/verification-du-cabinet.blade.php` | adapter | L46 | mise en page refaite comme l'écran de la maquette qu'elle sert (`REPRODUIRE.md`) |
| `resources/views/filament/cabinet/resources/fiche-du-client.blade.php` | remplacer | L48 | L48 : remplacé par `resources/views/filament/cabinet/resources/fiche-du-dossier.blade.php`, sans autre changement · L53 : refait comme 112 et suivants « Fiche » |
| `resources/views/filament/cabinet/resources/graphiques-du-client.blade.php` | retirer | L29 | retiré avec `GraphiquesDuClient` : `cabinets.md` : ni le cabinet lié ni l'expert-comptable déclaré ne voient les chiffres clés ni les graphiques du tableau de bord de leur client |
| `resources/views/filament/carte-de-notification.blade.php` | adapter | L08 | mise en page refaite comme l'écran de la maquette qu'elle sert (`REPRODUIRE.md`) |
| `resources/views/filament/cartes-des-notifications-du-panneau.blade.php` | adapter | L08 | mise en page refaite comme l'écran de la maquette qu'elle sert (`REPRODUIRE.md`) |
| `resources/views/filament/cartes-des-notifications.blade.php` | adapter | L08 | mise en page refaite comme l'écran de la maquette qu'elle sert (`REPRODUIRE.md`) |
| `resources/views/filament/charges/page.blade.php` | adapter | L34 | mise en page refaite comme l'écran de la maquette qu'elle sert (`REPRODUIRE.md`) |
| `resources/views/filament/ecart-des-prix-d-achat.blade.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (3 occurrences) · L29 : rien d'autre : il suit déjà la maquette et les règles |
| `resources/views/filament/encaisse-par-mode.blade.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (1 occurrence) · L24 : rien d'autre : il suit déjà la maquette et les règles |
| `resources/views/filament/graphiques-du-panneau.blade.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (1 occurrence) · L29 : rien d'autre : il suit déjà la maquette et les règles |
| `resources/views/filament/grille-des-graphiques.blade.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (8 occurrences) · L29 : rien d'autre : il suit déjà la maquette et les règles |
| `resources/views/filament/ma-demonstration.blade.php` | retirer | L01 | retiré : ancien site de démonstration, remplacé par la maquette (décision de l'éditeur du 07/12/2026, `demonstration.md`) |
| `resources/views/filament/page-des-charges.blade.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (6 occurrences) · L34 : rien d'autre : il suit déjà la maquette et les règles · L50 : ses renvois à `ChargesDeLaSociete` vont à 080 « Charges » de l'espace de la société (`app/Filament/Societe/Pages/Charges.php`) |
| `resources/views/filament/pages/auth/choisir-son-mot-de-passe.blade.php` | adapter | L07 | mise en page refaite comme l'écran de la maquette qu'elle sert (`REPRODUIRE.md`) |
| `resources/views/filament/pages/auth/page-du-lien.blade.php` | adapter | L07 | mise en page refaite comme l'écran de la maquette qu'elle sert (`REPRODUIRE.md`) |
| `resources/views/filament/rappel-du-type.blade.php` | adapter | L06 | mise en page refaite comme l'écran de la maquette qu'elle sert (`REPRODUIRE.md`) |
| `resources/views/filament/requete-refusee.blade.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (1 occurrence) · L06 : rien d'autre : il suit déjà la maquette et les règles |
| `resources/views/filament/societe/courrier-de-verification.blade.php` | adapter | L09 | mise en page refaite comme l'écran de la maquette qu'elle sert (`REPRODUIRE.md`) |
| `resources/views/filament/societe/pages/accepter-la-transmission.blade.php` | adapter | L12 | mise en page refaite comme l'écran de la maquette qu'elle sert (`REPRODUIRE.md`) |
| `resources/views/filament/societe/pages/cabinet-comptable.blade.php` | adapter | L48 | mise en page refaite comme l'écran de la maquette qu'elle sert (`REPRODUIRE.md`) |
| `resources/views/filament/societe/pages/les-caisses.blade.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (19 occurrences) · L24 : rien d'autre : il suit déjà la maquette et les règles |
| `resources/views/filament/societe/pages/rattachement-d-un-cabinet.blade.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (1 occurrence) · L48 : rien d'autre : il suit déjà la maquette et les règles |
| `resources/views/filament/societe/pages/tableau-de-bord.blade.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (20 occurrences) ; retire ce qui sert l'ancien site de démonstration, remplacé par la maquette (décision de l'éditeur du 07/12/2026, `demonstration.md`) ; perd ses renvois aux fichiers retirés (`MaDemonstration`) · L36 : rien d'autre : il suit déjà la maquette et les règles |
| `resources/views/filament/societe/pages/verification-societe.blade.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (5 occurrences) · L09 : rien d'autre : il suit déjà la maquette et les règles |
| `resources/views/filament/tableau-entry.blade.php` | adapter | L06 | mise en page refaite comme l'écran de la maquette qu'elle sert (`REPRODUIRE.md`) |
| `resources/views/filament/telecharger-les-documents.blade.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (19 occurrences) · L28 : rien d'autre : il suit déjà la maquette et les règles |
| `resources/views/filament/tva/message-du-credit.blade.php` | adapter | L35 | mise en page refaite comme l'écran de la maquette qu'elle sert (`REPRODUIRE.md`) |
| `resources/views/filament/verification-en-cours.blade.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (1 occurrence) · L09 : rien d'autre : il suit déjà la maquette et les règles |
| `resources/views/filament/vos-telechargements.blade.php` | adapter | L28 | mise en page refaite comme l'écran de la maquette qu'elle sert (`REPRODUIRE.md`) |
| `resources/views/inscription/confirmer.blade.php` | adapter | L01 | L01 : perd ses renvois aux fichiers retirés (`pied-de-page-du-site`) · L09 : rien d'autre : il suit déjà la maquette et les règles |
| `resources/views/mail/adresse-changee.blade.php` | garder | L07 | rien : il suit déjà la maquette et les règles |
| `resources/views/mail/alerte-editeur.blade.php` | garder | L08 | rien : il suit déjà la maquette et les règles |
| `resources/views/mail/compte-d-expert-comptable-ferme.blade.php` | garder | L50 | rien : il suit déjà la maquette et les règles |
| `resources/views/mail/compte-existant.blade.php` | garder | L09 | rien : il suit déjà la maquette et les règles |
| `resources/views/mail/confirmation-nouvelle-adresse.blade.php` | garder | L07 | rien : il suit déjà la maquette et les règles |
| `resources/views/mail/demande-de-rattachement.blade.php` | garder | L48 | rien : il suit déjà la maquette et les règles |
| `resources/views/mail/document.blade.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (2 occurrences) · L27 : rien d'autre : il suit déjà la maquette et les règles |
| `resources/views/mail/essai.blade.php` | garder | L08 | rien : il suit déjà la maquette et les règles |
| `resources/views/mail/inscription-close.blade.php` | garder | L09 | rien : il suit déjà la maquette et les règles |
| `resources/views/mail/inscription-demande.blade.php` | garder | L09 | rien : il suit déjà la maquette et les règles |
| `resources/views/mail/invitation-a-creer-un-espace.blade.php` | garder | L50 | rien : il suit déjà la maquette et les règles |
| `resources/views/mail/invitation-du-cabinet.blade.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (1 occurrence) · L48 : rien d'autre : il suit déjà la maquette et les règles |
| `resources/views/mail/lien-de-la-demonstration.blade.php` | retirer | L01 | retiré : ancien site de démonstration, remplacé par la maquette (décision de l'éditeur du 07/12/2026, `demonstration.md`) |
| `resources/views/mail/lien-du-mot-de-passe-de-l-expert-comptable.blade.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (1 occurrence) · L50 : rien d'autre : il suit déjà la maquette et les règles |
| `resources/views/mail/transmission-de-la-propriete.blade.php` | garder | L12 | rien : il suit déjà la maquette et les règles |
| `resources/views/pied-de-page-du-site.blade.php` | retirer | L01 | retiré : ancien site de démonstration, remplacé par la maquette (décision de l'éditeur du 07/12/2026, `demonstration.md`) |
| `resources/views/profil/adresse.blade.php` | adapter | L01 | L01 : perd ses renvois aux fichiers retirés (`pied-de-page-du-site`) · L07 : rien d'autre : il suit déjà la maquette et les règles |
| `resources/views/recus/pdf.blade.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (1 occurrence) · L22 : rien d'autre : il suit déjà la maquette et les règles |
| `resources/views/telechargements/indisponible.blade.php` | garder | L28 | rien : il suit déjà la maquette et les règles |
| `resources/views/vendor/filament-notifications/components/close-button.blade.php` | garder | L08 | rien : il suit déjà la maquette et les règles |
| `resources/views/vendor/filament-notifications/components/database/modal/index.blade.php` | garder | L08 | rien : il suit déjà la maquette et les règles |
| `resources/views/vendor/filament-panels/components/topbar/database-notifications-trigger.blade.php` | garder | L08 | rien : il suit déjà la maquette et les règles |
| `resources/views/vendor/mail/html/message.blade.php` | garder | L08 | rien : il suit déjà la maquette et les règles |
| `resources/views/vendor/mail/text/message.blade.php` | garder | L08 | rien : il suit déjà la maquette et les règles |
