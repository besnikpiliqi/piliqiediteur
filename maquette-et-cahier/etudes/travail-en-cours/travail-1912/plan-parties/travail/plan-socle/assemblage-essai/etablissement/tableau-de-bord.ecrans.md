---
paths:
  - "app/Filament/App/**/*{TableauDeBord,Widget,AFaire}*"
  - "tests/Browser/**/*{TableauDeBord,Widget,AFaire}*"
  - "app/Filament/App/**/Widgets/**"
---

# Tableau de bord de l'établissement · écrans et boutons

Annexe de `tableau-de-bord.md`, sections 3 et 5 : le catalogue des gestes (A, L, W, N, X) et ses écarts de la maquette, le tableau « Geste × rôle », puis chaque bouton du relevé (`donnees/parties/etablissement/tableau-de-bord.ecrans.json`) sous le code de son geste, avec son nombre. Chaque page est `<dossier>/<page>.html`, le dossier donné à chaque écran, avec ses images `<page>-clair-1280.webp`, `-sombre-1280`, `-clair-390` et `-sombre-390` à côté (les 41 pages et leurs 164 images vérifiées). « → E6.2 » note la cible de la maquette ; quand elle diffère de celle du geste, le code suit le geste : la fiche quand il n'y a qu'un document, sinon la liste filtrée qui montre exactement ces documents (`tableau-de-bord.md:19`).

- 25 écrans, 41 pages.
- 552 boutons du relevé : 519 sur les pages de la partie, 33 sur des pages E12.6 d'autres parties (codes « X· », décrits dans leur partie ; « (sans libellé) », présent sur toutes les pages, est compté ici).
- 373 gestes dessinés que le relevé ne porte pas, rangés sous leur geste à la fin de chaque écran : 221 numéros ou lignes de documents, 21 noms de produits, 131 autres (raccourcis, filtres, cases, gestes et « Voir » de l'« À faire », chacun rendu à son entrée) ; ils s'ajoutent au relevé au prochain passage de `outils/donnees_ecrans.py`, rien à trancher par l'éditeur.
- Écrans E3.8 à N9.8 : `tableau-de-bord.ecrans-2.md`, même forme.
- Écart de la maquette : sur chaque page de tableau de bord, la carte « Cette année » est dessinée sans comparaison ; le code suit `tableau-de-bord.md:29` (l'année comparée à l'année précédente arrêtée au même jour) ; image à refaire accepter (protocole, point 8).
- Les gestes des graphiques que la règle demande sans dessin (A8) n'ont pas de page : catalogue ci-dessous.

## Catalogue des gestes

Chaque geste : ce qu'il fait, son droit (rôle par rôle : `tableau-de-bord.md`, section 5, « Geste × rôle »), ce qu'il écrit, son jeton et sa ligne au journal d'audit ; les nombres sont ceux des boutons du relevé, puis des gestes dessinés hors du relevé. Un bouton ne se montre que si le serveur accepterait son geste (`ecrans.md`, « Un bouton suit la garde de son geste »). Aucun geste de cette partie ne porte de jeton unique sauf W2 : la liste de `demandes-repetees.md` ne nomme ni une navigation ni une préférence.

| Geste | Boutons (relevé + hors relevé) | Ce qu'il fait | Droit | Écrit | Jeton | Journal d'audit |
|---|---|---|---|---|---|---|
| A1 | « (sans libellé) » 24 | voile du menu en petit écran : ferme le menu, sans serveur | aucun | rien | non | non |
| A2 | « En savoir plus : … » 48 | ouvre la bulle « i » au toucher, au clic, au clavier (`ecrans.md:68`), sans serveur | aucun | rien | non | non |
| A3 | « Tout », « Urgent », « En attente », « Pour information » 94 + 20 | filtre d'urgence, « Tout » par défaut, sans serveur ; à 0, désactivé (`tableau-de-bord.md:24`) | aucun | rien | non | non |
| A4 | « Voir les chiffres » 4 | tableau du graphique au centime, sur la page, sans serveur ni export (section 2, « Graphiques et chiffres clés du tableau de bord », `:87`, `:89`) ; la cible d'E23.9, N9.8 « Chiffres détaillés d'un graphique » (`images-module-24/`, societe/tableau-de-bord), ne se code pas | voir les graphiques | rien | non | non |
| A5 | « Type du graphique » 0 + 4 | barres ou lignes, sans serveur, puis W1 | voir les graphiques | W1 | non | non |
| A6 | « Tout cocher » 1 | coche toutes les fiches de N4.6, sans serveur | anonymiser | rien | non | non |
| A7 | « Fermer » 1 | ferme la fenêtre N4.6 | aucun | rien | non | non |
| A9 | filtres de N7.5 0 + 10 | n'affichent qu'un groupe, « Tout » par défaut, sans serveur | voir la page | rien | non | non |
| A10 | case d'une fiche de N4.6 0 + 4 | coche ou décoche ; « N fiches cochées sur M » calculé sans serveur | anonymiser | rien | non | non |
| A8 | non dessinés | période, « Comparer avec l'année précédente », « Ajouter un graphique », « Monter », « Descendre », croix, clic sur une barre, affichage de l'écart des prix (mois ou 12 mois) : dans le navigateur, sur les totaux reçus à l'ouverture (`tableau-de-bord.md:74`–`83`, `:87`), puis W1 | voir les graphiques | W1 | non | non |
| L1 | « Ouvrir la fiche », « Voir » 3 | ouvre N4.6, qui lit les fiches de particuliers inactives depuis 3 ans (lecture seule) | anonymiser : propriétaire ou responsable de l'établissement (`catalogue.md:33`), jamais un administrateur (écart de la maquette, E22.9) | rien | non | non |
| W1 | aucun bouton à lui | retient en arrière-plan graphiques affichés, ordre, type, filtres, l'écran n'attendant pas (section 2, « Graphiques et chiffres clés du tableau de bord », `:88`) | voir les graphiques | `preferences_tableau_de_bord` (`reglages`, `ecran = 'etablissement'`), action de societe/tableau-de-bord | non | non |
| W2 | « Anonymiser les fiches cochées » 1 | anonymise chaque fiche cochée, relue dans l'établissement actif ; refusée, avec son message, pour une facture due, un devis en cours ou un brouillon (`catalogue.md:34`) | anonymiser | `clients` (`anonymise_le`, colonnes vidées), action de etablissement/clients | oui (`demandes-repetees.md:30`) | oui, sans les données effacées (`catalogue.md:33`) |
| W3 | « Garder » 1 | sortirait la fiche de la liste pour un an (note de la maquette) | anonymiser | aucune colonne : point ouvert 8 | — | — |
| N1 | « Déconnexion » 23 | mène à C1 (acces/connexion), qui ferme la session ; dans le menu du compte, jamais parmi les raccourcis (`ecrans.md:79`, F11.1) | tout compte | session, par acces/connexion | non | celui de acces/connexion |
| N2 | « Caisse » 15 + 6 | mène à E5.10 (etablissement/caisse) | vendre à la caisse ; jamais dans un cabinet (`cabinets.md:99`) | rien | non | non |
| N3 | « Nouvelle facture » 16 + 6 | mène à E6.9 « Créer Facture » (etablissement/factures) | créer une facture | rien | non | non |
| N4 | « Nouveau devis » 14 + 12 | mène à E7.3 « Créer Devis » (etablissement/devis) | créer un devis ; jamais dans un cabinet | rien | non | non |
| N5 | « Facture d'achat » 15 + 8 | mène à E4.11 (etablissement/factures-d-achat) | saisir un achat | rien | non | non |
| N6 | « Les caisses », « Ma caisse », « Fermer ma caisse » 24 + 7 | mène à E6.6 (etablissement/les-caisses), où « Fermer ma caisse » se fait | voir les relevés de l'équipe, ou tenir une caisse (`caisse-et-clotures.md:84`) | rien | non | non |
| N7 | numéro d'un ticket ou d'une facture, ligne de N7.5 33 + 221 | mène à la fiche du document ou du bordereau (etablissement/factures ; fiche d'un ticket N6.3 d'etablissement/caisse) | voir ce document | rien | non | non |
| N8 | « Toutes les factures » 22 + 3 | mène à la liste E6.2 (etablissement/factures), jamais à « Créer Facture » | voir les factures | rien | non | non |
| N9 | « Voir les factures à encaisser » 17 + 6 | mène à E6.2 filtrée sur les factures à encaisser | voir ces factures | rien | non | non |
| N10 | « Produits en stock bas », nom d'un produit 28 + 32 | mène à E5.1 filtrée « stock bas », ou à la fiche E5.2 (etablissement/produits) | voir les achats | rien | non | non |
| N11 | « Voir les avoirs » 1 + 3 | mène à E6.4 filtrée « non utilisés » (etablissement/avoirs) | voir les avoirs | rien | non | non |
| N12a à N12n | « Voir », « Voir les retenues », « Ouvrir la demande » 120 + 17 | la fiche quand il n'y a qu'un document, sinon la liste filtrée exacte (`tableau-de-bord.md:19`) : a factures (E6.2 : en retard, brouillons, facture rejetée ; honoraires d'un cabinet), b devis (E7.1), c factures d'achat (E5.4, onglet « Reçues » ; sans « Revente d'articles », les seules factures reçues), d produits et stock (E5.1 filtrée « stock bas », E19.1 ; fiches de stock en brouillon et don sans attestation : liste des fiches d'etablissement/produits filtrée), e avoirs (E6.4, jamais « Nouvel avoir »), f caisses (E6.6, les-caisses), g retenues (N8.6, retenues-a-encaisser), h taxe de séjour (N8.1, taxe-de-sejour), i attestation (N8.10, attestations-d-assurance), j contrats (N8.7, contrats-de-location), k N15.5 (cette partie), l N7.5 (cette partie), m dépôt-vente (le dépôt dans le livre de police de l'établissement, etablissement/livre-de-police ; écart de la maquette, E12.6), n N21.1 (societe/donnees-personnelles) | voir ce que l'entrée montre | rien | non | non |
| N12o | « Ouvrir le jeton » 0 + 1 | carte d'un jeton d'API : ne se code pas (`api-et-webhooks.md`) | — | — | — | — |
| N13 | « Émettre », « Facturer », « Valider », « Compter », « Répondre », et hors relevé « Reprendre », « Relancer », « Noter », « Reconnecter » 12 + 13 | mène à l'écran du geste, qui le fait avec sa garde, son jeton et son journal : brouillon de facture (factures), transformation du devis (factures), facture d'achat ou facture reçue (factures-d-achat), fiche de comptage N19.2 (produits), réponse N15.5 (factures-d-achat), brouillon repris, relance (relances), remboursement à noter (paiement-en-ligne) ; « Reconnecter » ne se code pas dans le panneau (point ouvert 4) | la garde du geste visé | rien ici | non ici | non ici |
| N14 | « Les caisses », « Nouveau devis » de N26.1 2 | dans l'établissement d'un cabinet : jamais montrés (`cabinets.md:99`, `:100`) ; le « Voir » de N26.1 est N12a, celui d'E19.5 N12d | — | — | — | — |
| X | 33 boutons de pages E12.6 d'etablissement/caisse (13), factures (10), factures-d-achat (6), produits (4) | décrits dans leur partie | — | — | — | — |

Écarts de la maquette sur les gestes du catalogue :

- Écart de la maquette : N1, « Déconnexion » est dessinée parmi les raccourcis sur 23 pages ; le code suit `ecrans.md:79` (dans le menu du compte seulement, F11.1) ; image à refaire accepter (protocole, point 8).
- Écart de la maquette : N8, N9, N12e, A4, « Toutes les factures » mène à « Créer Facture », le « Voir » des avoirs à « Nouvel avoir », et « Voir les chiffres » d'E23.9 à N9.8 « Chiffres détaillés d'un graphique » (`images-module-24/N9.8-chiffres-detailles-graphique-tableau-bord.html`, de societe/tableau-de-bord) ; le code suit `tableau-de-bord.md:19` (la liste, jamais une création) et `:87` (le tableau du graphique sur la page) ; image à refaire accepter (protocole, point 8).
- Écart de la maquette : N12o, E22.9 dessine la carte « Jeton [nom] » d'une API et « Ouvrir le jeton » ; le code suit `api-et-webhooks.md:16` (aucun jeton, aucun écran de l'API) : ni carte ni bouton ; image à refaire accepter (protocole, point 8).

## Geste × rôle

P+ et P− : propriétaire avec et sans « Je vends moi-même ici » ; AT, AS : administrateur de tous les établissements, d'une sélection ; R : responsable ; V : vendeur ; O : observateur ; C : propriétaire ou membre autorisé d'un cabinet dans son établissement. « case » : selon l'autorisation cochée (`comptes-et-equipe.md` ; noter une preuve : `societe-et-etablissements.md:19`) ; « entrée » : pour qui le tableau des entrées de l'annexe données le dit ; « non » : bouton absent.

| Gestes | P+ | P− | AT | AS | R | V | O | C |
|---|---|---|---|---|---|---|---|---|
| A1, A2, A3, A7, N1 | oui | oui | oui | oui | oui | oui | oui | oui |
| A4, A5, A8, W1 (avec « Chiffres clés ») | oui | oui | case des graphiques | case des graphiques | case des graphiques | non | non | propriétaire ; membre : case (point ouvert 2) |
| A6, A10, L1, W2, W3 | oui | oui | non (écart de la maquette, E22.9) | non | oui | non | non | propriétaire |
| A9, N12l | oui | oui | case | case | oui | case | case | case |
| N2 « Caisse » | oui | non | case de vente | case de vente | oui | oui | case de vente | non |
| N3 « Nouvelle facture » | oui | non (`comptes-et-equipe.md:33`) | case de vente | case de vente | oui | oui | case de vente | « Facturer » |
| N4 « Nouveau devis » | oui | garde du devis | case | case | oui | case | case | non |
| N5, N10, N12d, N12c des achats (« Revente d'articles ») | oui | oui | case des achats | case des achats | oui | case | case | non |
| N12c des factures reçues | oui | oui | case des achats | case des achats | oui | case | case | case (point ouvert 7) |
| N6 | « Les caisses » | « Les caisses » | case des relevés | case des relevés | « Les caisses » | « Ma caisse » | case | non |
| N7, N8, N9, N12a | oui | oui | case | case | oui | les siennes | case | oui |
| N11, N12e | oui | oui | case | case | oui | case | case | oui |
| N12b, N12f à N12k, N12m, N12n | entrée | entrée | entrée | entrée | entrée | entrée | entrée | N12n seul |
| N13 | garde du geste visé | vente refusée (écarts de la maquette, E11.1 et N9.8) | garde | garde | garde | garde | garde | garde |
| N14 | — | — | — | — | — | — | — | jamais montré |

- Graphiques et chiffres clés : fonction « Chiffres clés » prise (hors cabinet, point ouvert 2), et propriétaire, ou administrateur ou responsable à qui le propriétaire a coché « Tableau de bord : voir les graphiques » (`comptes-et-equipe.md:50`, `:56`), qui voit tous les documents que le graphique compte (section 2, « Graphiques et chiffres clés du tableau de bord ») ; la base refuse cette case à un vendeur ou un observateur (`comptes-et-equipe.md:54`).
- TVA : propriétaire et administrateur de tous les établissements seulement ; rien hors des territoires de la TVA, en franchise, au remboursement forfaitaire, en activité exonérée, ni avant le choix du régime (section 2, « Graphiques et chiffres clés du tableau de bord », `:85`) ; dans une société à plusieurs établissements, l'estimation de ses seuls documents (point ouvert 6).
- Rien ne laisse deviner un autre établissement ou une autre société : ni nom, ni nombre ; une ligne se désigne par son uuid.

## Écrans et boutons

Chaque écran : ses pages, qui le voit et ses états, ses écarts de la maquette, puis ses boutons du relevé sous leur geste et ses gestes dessinés hors du relevé.

### C21b.1 · Tableau de bord d’un établissement : demandes et fiches à anonymiser · 27 boutons

- Pages (1), `en-cours/images-module-22/` : `C21b.1-tableau-de-bord-d-un-etablissement-demandes-et-fiches-a-anonymiser`.
- Qui le voit : responsable (Montreuil). États : « À faire » : demande notée d’une personne, fiches à anonymiser.
- Écart de la maquette : la carte « À anonymiser » dit que la fiche s'anonymisera une fois sa facture due réglée, avant ce règlement ; le code suit `tableau-de-bord.md:57` (l'entrée ne naît qu'une fois la facture réglée, le devis répondu ou le brouillon clos) ; image à refaire accepter (protocole, point 8).
- A1 (1) : (sans libellé).
- A2 (2) : En savoir plus : aujourd’hui · En savoir plus : le chiffre d’affaires.
- A3 (4) : En attente5 · Pour information3 · Tout9 · Urgent1.
- L1 (1) : Ouvrir la fiche.
- N1 (1) : Déconnexion.
- N10 (2) : Carte microSD 128 Go → E5.2 · Produits en stock bas → E5.1.
- N12a (1) : Voir → E6.2.
- N12b (2) : Voir → F7.8 · Voir → E7.1.
- N12d (1) : Voir → E5.1.
- N12e (1) : Voir → E6.10.
- N12f (1) : Voir → E6.6.
- N12n (1) : Ouvrir la demande.
- N2 (1) : Caisse.
- N3 (1) : Nouvelle facture → E4.10.
- N4 (1) : Nouveau devis → F7.1.
- N5 (1) : Facture d’achat → E4.11.
- N6 (1) : Les caisses → E6.6.
- N7 (2) : FAC-MTR-2027-000391 → E23.1 · TK-MTR-2027-008192 → E6.3.
- N8 (1) : Toutes les factures → E4.10.
- N9 (1) : Voir les factures à encaisser → E6.2.
- Dessinés hors du relevé (5) : n° d’un document de la liste ×5 (N7).

### E11.1 · Tableau de bord · 34 boutons

- Pages (3), `en-cours/images-module-11/` : `E11.1-tableau-de-bord-d-un-etablissement`, `E11.1-tableau-de-bord-de-lyon`, `E11.1-tableau-de-bord-du-proprietaire`.
- Qui le voit : responsable (deux établissements) ; propriétaire, avec la carte d’un graphique. États : complet ; sans « Je vends moi-même ici » ; carte d’un graphique.
- Écart de la maquette : une seule carte de graphique, sans les quatre chiffres clés, les filtres, « Ajouter un graphique », « Monter », « Descendre », la croix ni les dix-neuf graphiques ; le code suit `tableau-de-bord.md:69`–`83` ; image à refaire accepter (protocole, point 8).
- Écart de la maquette : la page du propriétaire sans « Je vends moi-même ici » lui donne « Émettre » et « Facturer » dans son « À faire » ; le code suit `comptes-et-equipe.md:33` et `tableau-de-bord.md:33` (aucun geste de vente sans la case : ces entrées vont à son « À surveiller », avec « Voir ») ; image à refaire accepter (protocole, point 8).
- A1 (1) : (sans libellé).
- A2 (2) : En savoir plus : aujourd’hui · En savoir plus : le chiffre d’affaires.
- A3 (4) : En attente5 · Pour information3 · Tout9 · Urgent1.
- A4 (1) : Voir les chiffres.
- N1 (1) : Déconnexion.
- N10 (2) : Carte microSD 128 Go → E5.2 · Produits en stock bas → E5.1.
- N11 (1) : Voir les avoirs → E6.4.
- N12a (1) : Voir → E6.2.
- N12b (1) : Voir → E7.1.
- N12c (1) : Voir → E5.4.
- N12d (1) : Voir → E5.1.
- N12e (2) : Voir → E6.10 · Voir → N6.10.
- N12f (2) : Voir → E6.6 · Voir → N6.10.
- N13 (3) : Facturer → E6.9 · Valider → E5.6 · Émettre → E6.9.
- N2 (1) : Caisse.
- N3 (1) : Nouvelle facture → E6.9.
- N4 (1) : Nouveau devis → E7.3.
- N5 (1) : Facture d’achat → E4.11.
- N6 (2) : Les caisses → E6.6 · Les caisses → N6.10.
- N7 (2) : FAC-MTR-2027-000391 → E7.6 · TK-MTR-2027-008192 → N6.3.
- N8 (2) : Toutes les factures → E4.10 · Toutes les factures → F6.10.
- N9 (1) : Voir les factures à encaisser → E6.2.
- Dessinés hors du relevé (24) : « Type du graphique » ×1 (A5) · nom d’un produit de la liste ×4 (N10) · n° d’un document de la liste ×19 (N7).

### E11.2 · Tableau de bord · 10 boutons

- Pages (1), `en-cours/images-module-11/` : `E11.2-tableau-de-bord-d-un-vendeur`.
- Qui le voit : vendeur (« Mes ventes »). États : vendeur sans encaissement : pas de factures à encaisser.
- A1 (1) : (sans libellé).
- A2 (2) : En savoir plus : aujourd’hui · En savoir plus : le chiffre d’affaires.
- A3 (4) : En attente3 · Pour information1 · Tout4 · Urgent0 (désactivé).
- N1 (1) : Déconnexion.
- N6 (2) : Fermer ma caisse → E6.6 · Ma caisse → E6.6.
- Dessinés hors du relevé (13) : Caisse ×1 (N2) · Facturer ×1 (N13) · Nouveau devis ×1 (N4) · Nouvelle facture ×1 (N3) · Relancer ×1 (N13) · Reprendre ×1 (N13) · Toutes les factures ×1 (N8) · n° d’un document de la liste ×6 (N7).

### E12.6 · L’occasion dans les autres écrans · 43 boutons

- Pages (1), `en-cours/images-module-12/` : `E12.6-a-faire-depots`.
- Qui le voit : propriétaire qui ne vend pas, établissement « Objets d’occasion ». États : dépôts à rendre, à prolonger, à régler.
- Écart de la maquette : le « Voir » d'un dépôt-vente (N12m) mène à E12.4, page de l'espace de la société, que le panneau n'ouvre pas ; le code suit `ecrans.md:73` et `livre-de-police-et-occasion.md:87` (le dépôt dans le livre de police de l'établissement) ; image à refaire accepter (protocole, point 8).
- A1 (1) : (sans libellé).
- A2 (2) : En savoir plus : aujourd’hui · En savoir plus : le chiffre d’affaires.
- A3 (4) : En attente7 · Pour information3 · Tout11 · Urgent1.
- A4 (1) : Voir les chiffres.
- N1 (1) : Déconnexion.
- N12m (1) : Voir.
- X·etablissement/caisse (13) : Ajouter un mode de paiement · Ajouter un produit · Ajouter un service · Chercher un client · Client comptoir · Déplacer · En savoir plus : TVA % · Encaisser · Proposer la détaxe · Retour d’un ticket · Supprimer · Abandonner la vente · Nouveau client.
- X·etablissement/factures (10) : Créer · Encaisser · EncaisserRestant dû : 156,40 €. Un encaissement fait après l’émission donne un reçu de paiement en PDF, qui n’est pas un · Sélectionnez une option · Annuler · Avoir · Créer · Créer & Ajouter un autre · Envoyer par e-mail · Factures.
- X·etablissement/factures-d-achat (6) : Ajouter le lot · Ajouter le lot · En savoir plus : le lot d’occasion · Factures d’achat · Annuler · Créer.
- X·etablissement/produits (4) : ACH-MTR-2027-000095 · Fixer le prix de vente · Produits · Voir la ligne du livre MTR-086.
- Dessinés hors du relevé (17) : « Type du graphique » ×1 (A5) · Facture d’achat ×1 (N5) · Les caisses ×1 (N6) · Nouveau devis ×1 (N4) · Produits en stock bas ×1 (N10) · Toutes les factures ×1 (N8) · Voir les factures à encaisser ×1 (N9) · nom d’un produit de la liste ×1 (N10) · n° d’un document de la liste ×9 (N7).

### E15.6 · Tableau de bord · 25 boutons

- Pages (1), `en-cours/images-module-15/` : `E15.6-001-a-faire-question-du-comptable`.
- Qui le voit : responsable. États : question du comptable sur une pièce.
- A1 (1) : (sans libellé).
- A2 (2) : En savoir plus : aujourd’hui · En savoir plus : le chiffre d’affaires.
- A3 (4) : En attente6 · Pour information3 · Tout10 · Urgent1.
- N1 (1) : Déconnexion.
- N10 (1) : Produits en stock bas → E5.11.
- N12a (1) : Voir → E6.2.
- N12b (1) : Voir → E7.1.
- N12c (1) : Voir → E5.4.
- N12d (1) : Voir → E5.11.
- N12e (1) : Voir → E6.10.
- N12f (1) : Voir → E6.6.
- N12k (1) : Voir.
- N2 (1) : Caisse.
- N3 (1) : Nouvelle facture → F7.1.
- N4 (1) : Nouveau devis → F7.1.
- N5 (1) : Facture d’achat → E4.11.
- N6 (1) : Les caisses → E6.6.
- N7 (2) : FAC-MTR-2027-000391 → E6.3 · TK-MTR-2027-008192 → E6.3.
- N8 (1) : Toutes les factures → E4.10.
- N9 (1) : Voir les factures à encaisser → E6.2.
- Dessinés hors du relevé (6) : nom d’un produit de la liste ×1 (N10) · n° d’un document de la liste ×5 (N7).

### E19.5 · Tableau de bord · rappel d’inventaire urgent · 26 boutons

- Pages (3), `en-cours/images-module-19/` : `E19.5-a-faire-inventaire-douze-mois`, `E19.5-a-faire-inventaire-onze-mois`, `E19.5-a-faire`.
- Qui le voit : responsable (aussi tout compte qui ajuste le stock). États : inventaire à onze mois (en attente), à douze mois (urgent), stock.
- A1 (1) : (sans libellé).
- A2 (2) : En savoir plus : aujourd’hui · En savoir plus : le chiffre d’affaires.
- A3 (4) : En attente5 · Pour information3 · Tout10 · Urgent2.
- N1 (1) : Déconnexion.
- N10 (2) : Carte microSD 128 Go → E19.2 · Produits en stock bas → E5.1.
- N12a (1) : Voir → E4.10.
- N12b (1) : Voir → E7.1.
- N12d (2) : Voir → E19.1 · Voir (dessiné non relié sur `E19.5-a-faire` : fiche de comptage et fiche de casse en brouillon, don sans attestation ; les autres entrées de cette page sont celles des N12a, N12b, N12c, N12e, N12f déjà rangés).
- N12e (1) : Voir → E6.10.
- N12f (1) : Voir → E6.6.
- N13 (1) : Compter → N19.2.
- N2 (1) : Caisse.
- N3 (1) : Nouvelle facture → E4.10.
- N4 (1) : Nouveau devis → E7.3.
- N5 (1) : Facture d’achat → E4.11.
- N6 (1) : Les caisses → E6.6.
- N7 (2) : FAC-MTR-2027-000391 → E7.6 · TK-MTR-2027-008192 → E6.3.
- N8 (1) : Toutes les factures → E4.10.
- N9 (1) : Voir les factures à encaisser → E4.10.
- Dessinés hors du relevé (20) : En attente N (filtre) ×2 (A3) · Tout N (filtre) ×1 (A3) · Urgent N (filtre) ×2 (A3) · n° d’un document de la liste ×15 (N7).

### E22.9 · Tableau de bord d’un établissement : « À faire » · 14 boutons

- Pages (1), `en-cours/images-module-22/` : `E22.9-tableau-de-bord-d-un-etablissement-a-faire`.
- Qui le voit : administrateur de tous les établissements. États : demande de données personnelles ; carte de jeton d’API (à ne pas coder : écart N12o, catalogue).
- Écart de la maquette : l'administrateur y voit la demande d'une personne (« Ouvrir la demande ») et « Ouvrir la fiche » (anonymisation) ; le code suit `tableau-de-bord.md:55` et `catalogue.md:33` (au responsable, et au propriétaire, seulement) ; image à refaire accepter (protocole, point 8).
- A1 (1) : (sans libellé).
- A2 (2) : En savoir plus : aujourd’hui · En savoir plus : le chiffre d’affaires.
- A3 (4) : En attente5 · Pour information3 · Tout9 · Urgent1.
- A4 (1) : Voir les chiffres.
- L1 (1) : Ouvrir la fiche (refusé à l'administrateur : écart ci-dessus).
- N1 (1) : Déconnexion.
- N12e (1) : Voir → N26.20.
- N12f (1) : Voir → N26.20.
- N6 (1) : Les caisses → N26.20.
- N8 (1) : Toutes les factures → N26.20.
- Dessinés hors du relevé (15) : « Type du graphique » ×1 (A5) · Facture d’achat ×1 (N5) · Nouveau devis ×1 (N4) · Ouvrir la demande ×1 (N12n, au responsable seul : écart ci-dessus) · Ouvrir le jeton ×1 (N12o) · Produits en stock bas ×1 (N10) · Voir les factures à encaisser ×1 (N9) · nom d’un produit de la liste ×1 (N10) · n° d’un document de la liste ×7 (N7).

### E23.9 · « À faire » de l’établissement : propriétaire · 35 boutons

- Pages (2), `en-cours/images-module-23/` : `E23.9-a-faire-etablissement-proprietaire`, `E23.9-a-faire-etablissement-responsable`.
- Qui le voit : propriétaire ; responsable. États : entrées du paiement par lien (compte à reconnecter : à l'« À faire » de l'espace de la société, point ouvert 4).
- A1 (1) : (sans libellé).
- A2 (2) : En savoir plus : aujourd’hui · En savoir plus : le chiffre d’affaires.
- A3 (4) : En attente7 · Pour information3 · Tout12 · Urgent2.
- A4 (1) : Voir les chiffres (maquette : N9.8 « Chiffres détaillés d'un graphique », `images-module-24/N9.8-chiffres-detailles-graphique-tableau-bord.html` ; écart de la maquette, catalogue A4).
- N1 (1) : Déconnexion.
- N12a (2) : Voir → F6.10 · Voir → E4.10.
- N12c (2) : Voir → X9.0 · Voir → E4.11.
- N12e (2) : Voir → N6.10 · Voir → E6.4.
- N12f (2) : Voir → N6.10 · Voir → E6.6.
- N13 (4) : Valider → X9.0 · Valider → E4.11 · Émettre → F6.10 · Émettre → E4.10.
- N2 (1) : Caisse.
- N3 (1) : Nouvelle facture → E4.10.
- N5 (2) : Facture d’achat → X9.0 · Facture d’achat → E4.11.
- N6 (2) : Les caisses → N6.10 · Les caisses → E6.6.
- N7 (4) : FAC-MTR-2027-000391 → F6.10 · FAC-MTR-2027-000391 → E4.10 · TK-MTR-2027-008192 → F6.10 · TK-MTR-2027-008192 → E6.3.
- N8 (2) : Toutes les factures → F6.10 · Toutes les factures → E6.2.
- N9 (2) : Voir les factures à encaisser → F6.10 · Voir les factures à encaisser → E4.10.
- Dessinés hors du relevé (26) : « Type du graphique » ×1 (A5) · En attente N (filtre) ×1 (A3) · Facturer ×2 (N13) · Noter ×2 (N13) · Nouveau devis ×2 (N4) · Produits en stock bas ×2 (N10) · Reconnecter ×1 (N13, ne se code pas : point ouvert 4) · Tout N (filtre) ×1 (A3) · Voir les avoirs ×2 (N11) · nom d’un produit de la liste ×2 (N10) · n° d’un document de la liste ×10 (N7).

