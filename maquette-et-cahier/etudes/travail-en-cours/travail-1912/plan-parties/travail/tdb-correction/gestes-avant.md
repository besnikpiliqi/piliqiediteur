### Gestes : chaque bouton

Les 552 boutons du relevé et les 373 gestes dessinés hors du relevé sont nommés écran par écran dans `tableau-de-bord.ecrans.md`, sous le code de leur geste. Un bouton ne se montre que si le serveur accepterait son geste (`ecrans.md`, « Un bouton suit la garde de son geste »). Aucun geste de cette partie ne porte de jeton unique sauf W2 : la liste de `demandes-repetees.md` ne nomme ni une navigation ni une préférence.

| Geste | Boutons (relevé + hors relevé) | Ce qu'il fait | Droit | Écrit | Jeton | Journal d'audit |
|---|---|---|---|---|---|---|
| A1 | « (sans libellé) » 24 | voile du menu en petit écran : ferme le menu, sans serveur | aucun | rien | non | non |
| A2 | « En savoir plus : … » 48 | ouvre la bulle « i » au toucher, au clic, au clavier (`ecrans.md:68`), sans serveur | aucun | rien | non | non |
| A3 | « Tout », « Urgent », « En attente », « Pour information » 94 + 20 | filtre d'urgence, « Tout » par défaut, sans serveur ; à 0, désactivé (`tableau-de-bord.md:24`) | aucun | rien | non | non |
| A4 | « Voir les chiffres » 4 | tableau du graphique au centime, sur la page, sans serveur ni export (`tableau-de-bord.md:79`, `:87`, `:89`) ; la cible N9.8 de la maquette ne se code pas | voir les graphiques | rien | non | non |
| A5 | « Type du graphique » 0 + 4 | barres ou lignes, sans serveur, puis W1 | voir les graphiques | W1 | non | non |
| A6 | « Tout cocher » 1 | coche toutes les fiches de N4.6, sans serveur | anonymiser | rien | non | non |
| A7 | « Fermer » 1 | ferme la fenêtre N4.6 | aucun | rien | non | non |
| A9 | filtres de N7.5 0 + 10 | n'affichent qu'un groupe, « Tout » par défaut, sans serveur | voir la page | rien | non | non |
| A10 | case d'une fiche de N4.6 0 + 4 | coche ou décoche ; « N fiches cochées sur M » calculé sans serveur | anonymiser | rien | non | non |
| A8 | non dessinés | période, « Comparer avec l'année précédente », « Ajouter un graphique », « Monter », « Descendre », croix, clic sur une barre, affichage de l'écart des prix (mois ou 12 mois) : dans le navigateur, sur les totaux reçus à l'ouverture (`tableau-de-bord.md:74`–`83`, `:87`), puis W1 | voir les graphiques | W1 | non | non |
| L1 | « Ouvrir la fiche », « Voir » 3 | ouvre N4.6, qui lit les fiches de particuliers inactives depuis 3 ans (lecture seule) | anonymiser : propriétaire ou responsable de l'établissement (`catalogue.md:33`) | rien | non | non |
| W1 | aucun bouton à lui | retient en arrière-plan graphiques affichés, ordre, type, filtres, l'écran n'attendant pas (`tableau-de-bord.md:87`, `:88`) | voir les graphiques | `preferences_tableau_de_bord` (`reglages`, `ecran = 'etablissement'`), action de societe/tableau-de-bord | non | non |
| W2 | « Anonymiser les fiches cochées » 1 | anonymise chaque fiche cochée, relue dans l'établissement actif ; refusée, avec son message, pour une facture due, un devis en cours ou un brouillon (`catalogue.md:34`) | anonymiser | `clients` (`anonymise_le`, colonnes vidées), action de etablissement/clients | oui (`demandes-repetees.md:30`) | oui, sans les données effacées (`catalogue.md:33`) |
| W3 | « Garder » 1 | sortirait la fiche de la liste pour un an (note de la maquette) | anonymiser | aucune colonne : point ouvert 7 | — | — |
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
| N12a à N12n | « Voir », « Voir les retenues », « Ouvrir la demande » 118 + 17 | la fiche quand il n'y a qu'un document, sinon la liste filtrée exacte (`tableau-de-bord.md:19`) : a factures (E6.2), b devis (E7.1), c factures d'achat (E5.4, onglet « Reçues »), d produits et stock (E5.1, E19.1), e avoirs (E6.4, jamais « Nouvel avoir »), f caisses (E6.6, les-caisses), g retenues (N8.6, retenues-a-encaisser), h taxe de séjour (N8.1, taxe-de-sejour), i attestation (N8.10, attestations-d-assurance), j contrats (N8.7, contrats-de-location), k N15.5 (cette partie), l N7.5 (cette partie), m dépôt-vente (point ouvert 8), n N21.1 (societe/donnees-personnelles) | voir ce que l'entrée montre | rien | non | non |
| N12o | « Ouvrir le jeton » 0 + 1 | carte d'un jeton d'API : ne se code pas (`api-et-webhooks.md`) | — | — | — | — |
| N13 | « Émettre », « Facturer », « Valider », « Compter », « Répondre », et hors relevé « Reprendre », « Relancer », « Noter », « Reconnecter » 12 + 13 | mène à l'écran du geste, qui le fait avec sa garde, son jeton et son journal : brouillon de facture (factures), transformation du devis (factures), facture d'achat ou facture reçue (factures-d-achat), fiche de comptage N19.2 (produits), réponse N15.5 (factures-d-achat), brouillon repris, relance (relances), remboursement à noter (paiement-en-ligne), compte à reconnecter (point ouvert 19) | la garde du geste visé | rien ici | non ici | non ici |
| N14 | « Les caisses », « Nouveau devis », « Voir » en « hors » 4 | dans l'établissement d'un cabinet : jamais montrés (`cabinets.md:99`) | — | — | — | — |
| X | 33 boutons de pages E12.6 d'etablissement/caisse (13), factures (10), factures-d-achat (6), produits (4) | décrits dans leur partie | — | — | — | — |
