# Relevé : les écrans modernisés de l’espace du cabinet suivent-ils leur modèle ?

Relevé en lecture seule, fait le 21/12/2026. Rien n’a été changé dans les pages ni les règles. Les captures des modèles sont dans `modeles/` (dossier de ce rapport) ; les scripts sont à côté du rapport.

**Comment j’ai lu** : chaque page modernisée a été ouverte dans le navigateur (1280 de large) ; chaque vue du modèle a été ouverte dans `piliqi-demo.html` avec le compte qui la voit ; j’ai comparé côte à côte la page principale de chaque groupe (cartes, onglets et leurs nombres, puces, tuiles de chiffres, blocs, liste ou tableau, boutons), puis, pour les autres pages du groupe, les titres de blocs et les boutons (comparaison par script) pour trouver celles dont la disposition change. Pour « Charges » et « TVA » du dossier, le modèle est, comme demandé, l’écran de la société (compte S. Haddad) : le dossier du modèle (compte Paul R.) est le même écran.

Gravité : « nette » = un bloc entier du modèle disparaît ; « moyenne » ou « partielle » = la mise en page change (colonnes, tableau au lieu de liste, frise) mais les blocs restent.

## 1. Tableau : une ligne par vue du modèle

| # | Vue du modèle (comment l’ouvrir) | Capture | Pages modernisées qui la redessinent | Verdict |
|---|---|---|---|---|
| 1 | Accueil du cabinet (écran 209 « Cabinet Exemple ») — `{v:"c",t:"dash"}`, compte Claire D. | `modeles/accueil-c-209.png` | 12 : R13.1-accueil-cabinet-non-actif, R13.1-accueil-cabinet-suspendu, R13.1-accueil-proprietaire, R13.1-accueil-proprietaire-etapes-depliees, R13.1-accueil-sans-dossier, R13.2-accueil-assistante-paie, R13.2-accueil-chef-de-mission, R13.2-accueil-membre-sans-role, R24.2-accueil-du-cabinet-espace-du-cabinet, R24.2-accueil-du-cabinet-menu-et-a-faire (+ 2 copies corrigées F26.22/F14.11a/F18.19/F17.12) | **s’en écarte** (nette) |
| 2 | Portefeuille (écran 110 « Bonjour Claire ») — `{v:"home"}`, compte Claire D. | `modeles/accueil-portefeuille-110.png` | 12 : R13.1-accueil-cabinet-non-actif, R13.1-accueil-cabinet-suspendu, R13.1-accueil-proprietaire, R13.1-accueil-proprietaire-etapes-depliees, R13.1-accueil-sans-dossier, R13.2-accueil-assistante-paie, R13.2-accueil-chef-de-mission, R13.2-accueil-membre-sans-role, R24.2-accueil-du-cabinet-espace-du-cabinet, R24.2-accueil-du-cabinet-menu-et-a-faire (+ 2 copies corrigées F26.22/F14.11a/F18.19/F17.12) | **suit son modèle** |
| 3 | Collaborateurs (écran 210) — `{v:"c",t:"collab"}`, Claire D. | `modeles/collaborateurs-210.png` | 5 : R13.4-membres, R13.4-membres-avis-quinze-fois, R13.4-membres-vue-membre, R13.4-nouveau-membre (+ 1 copie corrigée F26.22/F14.11a/F18.19/F17.12) | **suit son modèle** |
| 4 | Équipe et droits (écran 219) — `{v:"team"}`, Claire D. | `modeles/equipe-droits-219.png` | 3 : R13.4-designer-responsable, R13.4-equipes-des-dossiers (+ 1 copie corrigée F26.22/F14.11a/F18.19/F17.12) | **s’en écarte** (nette) |
| 5 | Vérification du cabinet (écran 211) — `{v:"c",t:"verif"}`, Claire D. | `modeles/verification-211.png` | 2 : 2d-VC7-membre-a-declarer, 2d-VC7-membre-verifiee | **suit son modèle** |
| 6 | Identité du cabinet (écran 212) — `{v:"c",t:"id"}`, Claire D. | `modeles/identite-212.png` | 2 : R13.5-identite-du-cabinet, R13.5-identite-du-cabinet-membre | **suit son modèle** |
| 7 | Clients (écran 213) et son bloc « Invitations et demandes » — `{v:"c",t:"clients"}`, Claire D. | `modeles/clients-213.png` | 11 : R13.3-dossiers-membre, R13.3-dossiers-proprietaire, R13.3-dossiers-vide, R13.3-inviter-limite-du-jour, R13.3-inviter-sur-piliqi, R13.3-mettre-fin-au-lien, R13.3-nouveau-dossier, R24.1-dossiers-invitations-envoyees-qui-paie, R24.1-inviter-sur-piliqi-qui-paie (+ 2 copies corrigées F26.22/F14.11a/F18.19/F17.12) | **suit son modèle** |
| 8 | Télécharger les documents (écran 214) — `{v:"c",t:"dl"}`, Claire D. | `modeles/telecharger-214.png` | 5 : R14.4-aucun-dossier, R14.4-clients-du-membre, R14.4-telechargement-pret-et-expire, R14.4-telecharger-les-documents (+ 1 copie corrigée F26.22/F14.11a/F18.19/F17.12) | **s’en écarte** (nette) |
| 9 | Journal d’audit (écran 215) — `{v:"c",t:"audit"}`, Claire D. | `modeles/journal-audit-215.png` | 3 : R13.6-journal-d-audit, R13.6-journal-d-audit-periode-vide, R25.1-journal-du-cabinet-actes-de-l-editeur | **suit son modèle** |
| 10 | À traiter (écran 216) — `{v:"queue"}`, Claire D. | `modeles/a-traiter-216.png` | 6 : R15.2-a-faire-borne-au-role, R15.2-a-faire-du-cabinet, R15.2-a-faire-filtre-par-dossier, R15.2-a-faire-vide, R15.2-a-traiter-retire (+ 1 copie corrigée F26.22/F14.11a/F18.19/F17.12) | **s’en écarte** (nette) |
| 11 | Échéancier (écran 217) — `{v:"ech"}`, Paul R. | `modeles/echeancier-217.png` | 6 : R17.5-echeancier-chef-de-mission, R17.5-echeancier-dates-2028-a-confirmer, R17.5-echeancier-etats-et-natures, R17.5-echeancier-gestionnaire-de-paie, R17.5-echeancier-juriste (+ 1 copie corrigée F26.22/F14.11a/F18.19/F17.12) | **suit son modèle** |
| 12 | Messagerie (écran 218) — `{v:"msgs"}`, Claire D. | `modeles/messagerie-218.png` | 5 : R15.3-messagerie, R15.3-messagerie-cabinet-non-verifie, R15.3-messagerie-gestionnaire-de-paie, R15.3-messagerie-vide, R15.3-nouveau-fil | **suit son modèle** |
| 13 | Journal des dossiers (écran 221) — `{v:"audit"}`, Claire D. | `modeles/journal-dossiers-221.png` | 4 : R16.7-journal-des-dossiers-membre, R16.7-journal-des-dossiers-periode-vide, R16.7-journal-des-dossiers-proprietaire (+ 1 copie corrigée F26.22/F14.11a/F18.19/F17.12) | **s’en écarte** (partielle) |
| 14 | Juridique (portefeuille, écran 229) — `{v:"jur"}`, Marc L. | `modeles/juridique-229.png` | 3 : R18.4-juridique-portefeuille-juriste, R18.4-juridique-portefeuille-signataire (+ 1 copie corrigée F26.22/F14.11a/F18.19/F17.12) | **suit son modèle** |
| 15 | Dossier · Synthèse — `{v:"dos",d:"0427",t:"syn"}`, Paul R. | `modeles/dos-synthese.png` | 11 : R16.1-synthese-a-faire-de-la-comptabilite, R16.1-synthese-client-non-lie, R16.1-synthese-lien-insuffisant, R16.1-synthese-lien-termine, R16.1-synthese-sans-signataire, R16.1-synthese-societe-suspendue, R16.1-synthese-tenue-dans-piliqi, R16.1-synthese-tenue-hors-de-piliqi, R16.1-synthese-tenue-par-mon-cabinet (+ 2 copies corrigées F26.22/F14.11a/F18.19/F17.12) | **s’en écarte** (nette) |
| 16 | Dossier · Fiche — `{v:"dos",d:"0427",t:"fiche"}`, Paul R. | `modeles/dos-fiche.png` | 6 : R13.3-dossier-equipe-proposee, R13.3-dossier-lien-termine, R16.2-fiche-chef-de-mission, R16.2-fiche-collaboratrice (+ 2 copies corrigées F26.22/F14.11a/F18.19/F17.12) | **s’en écarte** (moyenne) |
| 17 | Dossier · Pièces — `{v:"dos",d:"0427",t:"pieces"}`, Paul R. | `modeles/dos-pieces.png` | 4 : R16.3-pieces-assistante, R16.3-pieces-sans-signataire, R16.3-pieces-tenue-dans-piliqi, R16.3-pieces-tenue-par-mon-cabinet | **suit son modèle** |
| 18 | Dossier · Charges (même écran que « Charges » de la société) — `{v:"dos",d:"0427",t:"charges"}` ; société : `{v:"fin",t:"charges"}` (compte S. Haddad) | `modeles/dos-charges.png` | 8 : R14.2-charges-assistante, R14.2-charges-collaboratrice, R14.2-charges-sans-report-du-credit, R14.2-charges-sans-signataire, R14.2-renvoyer-une-charge, R14.2-role-sans-acces (+ 2 copies corrigées F26.22/F14.11a/F18.19/F17.12) | **s’en écarte** (nette) |
| 19 | Dossier · Banque — `{v:"dos",d:"0427",t:"banque"}`, Paul R. | `modeles/dos-banque.png` | 7 : N13.4-comptabilite-tenue-par-le-cabinet-banque, R16.4-banque-non-partagee, R16.4-banque-tenue-dans-piliqi, R16.4-banque-tenue-par-mon-cabinet, R16.4-recettes-et-depenses, R23.2-banque-versement-du-prestataire-a-affecter, R23.2-banque-versement-du-prestataire-affecte | **suit son modèle** |
| 20 | Dossier · Écritures — `{v:"dos",d:"0427",t:"ecr"}`, Paul R. | `modeles/dos-ecritures.png` | 5 : N13.4-comptabilite-tenue-par-le-cabinet-ecritures, R16.5-ecritures-brouillards, R16.5-ecritures-copie-au-rattachement, R16.5-ecritures-exercice-clos, R16.5-ecritures-validees-et-extourne | **suit son modèle** |
| 21 | Dossier · Comptes — `{v:"dos",d:"0427",t:"comptes"}`, Paul R. | `modeles/dos-comptes.png` | 6 : N13.4-comptabilite-tenue-par-le-cabinet-comptes, R16.6-comptes-balance, R16.6-comptes-clients, R16.6-comptes-fournisseurs, R16.6-comptes-grand-livre, R16.6-comptes-grand-livre-sans-mouvement | **suit son modèle** |
| 22 | Dossier · TVA (même écran que « TVA » de la société, seuls les gestes changent) — `{v:"dos",d:"0427",t:"tva"}` ; société : `{v:"fin",t:"tva"}` (compte S. Haddad) | `modeles/dos-tva.png` | 24 : N17.1-tva-dossier-non-lie-apres-note-depot-ca3-etat-de, R17.1-tva-a-preparer, R17.1-tva-accord-donne, R17.1-tva-collaboratrice-prepare-sans-valider, R17.1-tva-dossier-non-lie, R17.1-tva-envoyee-pour-accord, R17.1-tva-lettre-de-mission-non-signee, R17.1-tva-lien-partiel, R17.1-tva-lien-termine, R17.1-tva-noter-le-depot, R17.1-tva-preparee, R17.1-tva-rectificative-a-la-baisse, R17.1-tva-rectificative-apres-la-date-limite, R17.1-tva-rejetee, R17.1-tva-rejetee-apres-l-echeance, R17.1-tva-relance-envoyee, R17.1-tva-remplace-un-depot, R17.1-tva-sans-chef-de-mission, R17.1-tva-sans-signataire, R17.1-tva-societe-suspendue, R17.1-tva-teletransmise, R17.1-tva-trimestrielle-marge-et-ventes-dans-l-union (+ 2 copies corrigées F26.22/F14.11a/F18.19/F17.12) | **s’en écarte** (nette) |
| 23 | Dossier · Contrôles — `{v:"dos",d:"0427",t:"ctrl"}`, Paul R. | `modeles/dos-controles.png` | 7 : N13.4-comptabilite-tenue-par-le-cabinet-controles, R17.2-controles, R17.2-controles-assistante-lecture, R17.2-controles-collaboratrice-comptable, R17.2-controles-dossier-bnc, R17.2-controles-exercice-clos, R17.2-revision-cycles-et-visas | **suit son modèle** |
| 24 | Dossier · Déclaration 2035 (dossier non lié 0388) — `{v:"dos",d:"0388",t:"bnc"}`, Paul R. | `modeles/dos-declaration-2035.png` | 4 : R17.3-declaration-2035-a-preparer, R17.3-declaration-2035-deposee-et-notee, R17.3-declaration-2035-noter-le-depot, R17.3-declaration-2035-preparee | **suit son modèle** |
| 25 | Dossier · Mission — `{v:"dos",d:"0427",t:"mission"}`, Paul R. | `modeles/dos-mission.png` | 6 : R17.4-mission-chef-de-mission, R17.4-mission-collaboratrice-son-temps, R17.4-mission-lettre-non-signee, R17.4-mission-signataire-lettre-a-signer, R17.4-mission-signee-hors-de-piliqi, R17.4-mission-temps-au-dela-du-budget | **s’en écarte** (partielle) |
| 26 | Dossier · Échanges — `{v:"dos",d:"0427",t:"echanges"}`, Claire D. | `modeles/dos-echanges.png` | 18 : R15.1-annuler-une-demande, R15.1-echanges-cabinet-non-verifie, R15.1-echanges-consultation, R15.1-echanges-dossier-non-relie, R15.1-echanges-du-dossier, R15.1-echanges-gestionnaire-de-paie, R15.1-echanges-lien-termine, R15.1-echanges-membre-retire, R15.1-echanges-proprietaire-en-lecture, R15.1-echanges-question-close-et-fil-clos, R15.1-echanges-sans-echange, R15.1-echanges-sans-paie, R15.1-joindre-des-fichiers, R15.1-nouveau-fil, R15.1-passer-en-paie, R15.1-redemander, F16.10-echanges-dossier-non-relie (+ 1 copie corrigée F26.22/F14.11a/F18.19/F17.12) | **suit son modèle** |
| 27 | Dossier · Conseil et IS — `{v:"dos",d:"0427",t:"conseil"}`, Paul R. | `modeles/dos-conseil.png` | 15 : R18.1-conseil-et-is-dispense-du-4e-acompte, R18.1-conseil-et-is-dossier-non-lie, R18.1-conseil-et-is-estimation-preparee, R18.1-conseil-et-is-estimation-remise, R18.1-conseil-et-is-hotel-des-tilleuls-collaboratrice, R18.1-conseil-et-is-taux-normal-conditions-non-cochees, R18.1-onglets-dossier-sans-signataire, R18.1-onglets-lettre-de-mission-sans-conseil, R18.1-onglets-lettre-de-mission-sans-juridique, R18.1-onglets-lettre-de-mission-sans-paie, R18.1-onglets-lien-termine, R18.1-onglets-partage-ferme-juridique, R18.1-onglets-partage-ferme-paie, R18.1-onglets-sans-role-page-introuvable, R18.1-onglets-societe-suspendue | **s’en écarte** (partielle) |
| 28 | Dossier · Paie et DSN — `{v:"dos",d:"0427",t:"paie"}`, Claire D. | `modeles/dos-paie.png` | 11 : R18.2-paie-et-dsn-aucune-paie, R18.2-paie-et-dsn-depot-remplace, R18.2-paie-et-dsn-dsn-a-deposer, R18.2-paie-et-dsn-dsn-deposee, R18.2-paie-et-dsn-dsn-rejetee, R18.2-paie-et-dsn-etablissements-employeurs, R18.2-paie-et-dsn-proprietaire-sans-role, R21.2-222-paie-et-dsn-pieces-d-un-salarie, R21.2-222-paie-et-dsn-pieces-d-un-salarie-pret (+ 2 copies corrigées F26.22/F14.11a/F18.19/F17.12) | **s’en écarte** (partielle) |
| 29 | Dossier · Juridique — `{v:"dos",d:"0427",t:"juridique"}`, Marc L. | `modeles/dos-juridique.png` | 8 : R18.3-juridique-associe-unique-dirigeant, R18.3-juridique-comptes-a-approuver, R18.3-juridique-comptes-approuves, R18.3-juridique-delai-passe, R18.3-juridique-distribution, R18.3-juridique-fenetre-distribution, R18.3-juridique-fenetre-formalite, R18.3-juridique-fenetre-programmer | **s’en écarte** (partielle) |
| 30 | Société · Charges (la référence du dossier) — `{v:"fin",t:"charges"}`, S. Haddad | `modeles/soc-charges.png` | 3 : F17.12-E14.1-charges-expert-comptable, F17.12-F14.10-tva-du-mois-votre-tableau-de-bord, F17.12-F14.9-types-de-charge-montres-au-comptable | **suit son modèle** |
| 31 | Société · TVA (la référence du dossier) — `{v:"fin",t:"tva"}`, S. Haddad | `modeles/soc-tva.png` | 8 : F17.4-E14.2-noter-une-ca3, F17.4-E14.2-tva-credit-a-verifier, N17.1-saisie-ou-modification-credit-tva-societe-son-pr, N17.1-saisie-ou-modification-credit-tva-societe-son-pr-apres, N17.8-accord-sur-la-ca3-compte-et-montant, N17.8-accord-sur-la-ca3-paiement-partiel, N17.8-accord-sur-la-ca3-sans-compte, N17.8-accord-sur-une-rectificative-a-la-baisse | **suit son modèle** |
| 32 | Menu latéral du cabinet — barre latérale de `{v:"c",t:"dash"}`, Claire D. (et Paul R.) | `modeles/menu-cabinet-claire.png` | 6 : REF-11-menu-proprietaire-espace-du-cabinet, REF-12-menu-membre-chef-de-mission-espace-du-cabinet, R21.1-menu-du-cabinet-donnees-personnelles, R22.1-menu-du-cabinet-api-et-webhooks, R25.2-menu-du-cabinet-assistance-de-piliqi, R24.2-accueil-du-cabinet-menu-et-a-faire | **s’en écarte** (nette) |
| 33 | Menu du compte (nom + rôle, liste de boutons) — clic sur le nom en haut à droite | `modeles/menu-du-compte.png` | 2 : R26.1-menu-du-compte-du-cabinet-informations-legales, R26.1-menu-du-compte-du-cabinet-ouvert | **suit son modèle** |
| 34 | Fenêtre « Nouveau client » — bouton « Nouveau client » de Clients | `modeles/fenetre-nouveau-client.png` | 1 fenêtre : R13.3-nouveau-dossier | **s’en écarte** (nette) |
| 35 | Fenêtre « Inviter un client » — bouton « Inviter par SIREN » de Clients | `modeles/fenetre-inviter-par-siren.png` | 1 fenêtre : R13.3-inviter-sur-piliqi | **suit son modèle** |
| 36 | Fenêtre « Créer un collaborateur » — bouton « Créer un collaborateur » de Collaborateurs | `modeles/fenetre-creer-collaborateur.png` | 1 fenêtre : R13.4-nouveau-membre | **suit son modèle** |

## 2. Pour chaque vue qui s’écarte : ce que le modèle a et que la page n’a plus / ce que la page a de plus

### 1. Accueil du cabinet (écran 209 « Cabinet Exemple ») — s’en écarte (nette)
**Le modèle a, la page n’a plus :**
- carte « Ma démonstration » (« Créer ma démonstration »)
- carte « Vérification du cabinet » (phrase d’état + SIREN)
- tableau « Vos clients » (Client, SIREN, Statut, Fin d’exercice, Établissements, Factures à encaisser, Charges, Lié le, Ouvrir)
- salutation « Bonjour Claire D. » et bouton « Déconnexion »
- la carte « Vos étapes » n’est plus qu’une ligne repliée (« les huit sont faites », Afficher/Masquer)
**La page a de plus :**
- quatre tuiles de chiffres (À faire, Pièces à traiter, Opérations à affecter, Échéances des 20 jours)
- carte « Votre société »
- carte « À faire » (puces Tout / Urgent / En attente / Pour information et une puce par dossier, avec leur nombre)
- « Mes signatures », « Échéances à venir », « Activité récente »
- pastille « Cabinet actif », bouton « Nouveau dossier », états cabinet non actif / suspendu / sans dossier / membre sans rôle

### 4. Équipe et droits (écran 219) — s’en écarte (nette)
**Le modèle a, la page n’a plus :**
- carte « Droits par personne » : la matrice (Production comptable, Télétransmission, Signature des missions, Paie et DSN, Juridique, Inviter un client) à cases « Modifier / Autorisé »
- note « En clair » sous la matrice
- colonnes séparées « Comptable au quotidien », « Gestionnaire de paie », « Juriste » et « Accès au dossier » (fondues en une colonne « Autres rôles »)
**La page a de plus :**
- onglets Membres / Équipes des dossiers
- bandeau rouge « Un dossier est sans signataire »
- bouton « Équipe du dossier » par ligne, état du dossier (Lié, Invitation envoyée, Lien terminé)

### 8. Télécharger les documents (écran 214) — s’en écarte (nette)
**Le modèle a, la page n’a plus :**
- carte « Documents trouvés : 1482 » : tableau avec cases, Tout sélectionner / Tout désélectionner, pagination, total de la sélection
- carte « Format et téléchargement » (PDF ZIP ou récapitulatif CSV, bouton « Télécharger »)
- bloc « Vos téléchargements des sept derniers jours » sur la même page (il est dessiné à part : R14.4-telechargement-pret-et-expire)
- groupes « Origine des factures d’achat et des avoirs fournisseurs » et « Charges validées / toutes »
- le choix du client dans une carte à part en tête
**La page a de plus :**
- puces de période (Ce mois, Mois dernier, Trimestre en cours, Exercice en cours, Exercice précédent)
- bloc « État du stock à une date » (date, origine Toutes / Rachat / Dépôt-vente)
- bouton « Préparer le téléchargement »
- liste de clients limitée au rôle (page à part)

### 10. À traiter (écran 216) — s’en écarte (nette)
**Le modèle a, la page n’a plus :**
- l’écran à part (retiré, ses lignes passent dans l’« À faire » de l’accueil)
- les trois blocs titrés « Urgent 4 », « Cette semaine 15 », « À planifier 11 », chacun avec sa liste de lignes « code · titre · société · Ouvrir »
**La page a de plus :**
- une seule liste de 44 lignes avec puces Tout / Urgent / En attente / Pour information (les puces par dossier avec leur nombre du modèle sont gardées)
- lignes à icône et boutons propres au type (Accepter/Refuser, Composer l’équipe, Noter la date, Ouvrir les échanges)

### 13. Journal des dossiers (écran 221) — s’en écarte (partielle)
**Le modèle a, la page n’a plus :**
- la liste « Dernières actions » en phrases (avatar + phrase + pastille du dossier, lisible d’un coup d’œil)
**La page a de plus :**
- un tableau à cinq colonnes (Quand, Qui, Dossier, Nature, Action) avec filtres Du / au, Dossier, Membre, Nature
- pagination « Page suivante », « trois mois au plus par lecture »

### 15. Dossier · Synthèse — s’en écarte (nette)
**Le modèle a, la page n’a plus :**
- six tuiles de chiffres (Chiffre d’affaires 2027, Résultat provisoire, Trésorerie, Clients à encaisser, Fournisseurs à payer, TVA de novembre) — la bande cite F13.21 « ni chiffres clés ni graphiques d’un client pour le cabinet »
- graphique « Chiffre d’affaires par mois » (12 barres, « Voir le tableau »)
**La page a de plus :**
- carte « Tenue de l’exercice » (12 mois en puces Figé / Ouvert), bandeau « Tenue par mon cabinet », ligne « Votre rôle dans ce dossier »
- fil d’Ariane « Dossiers › Dossier 0427 », onglet « Ventes et achats »
- bannières d’état (lien terminé, sans signataire, société suspendue, lien insuffisant, client non lié)
- blocs gardés : Avancement de novembre, Prochaines échéances, Équipe, Contrôles en continu, Mission 2027, Activité

### 16. Dossier · Fiche — s’en écarte (moyenne)
**Le modèle a, la page n’a plus :**
- grille à deux colonnes (Identité | Fiscalité, Mission et équipe | Social + Lien avec le client, Dossier permanent | Prochaines obligations) : tout passe en une colonne de cartes pleine largeur
- titre « Fiche du dossier » avec sa phrase d’introduction ; badge « 6/6 » du dossier permanent
**La page a de plus :**
- « Lien avec le client » détaillé : huit cases cochées par la société, cinq partages, « Mettre fin au lien »
- cartes « Comptabilité » et « Banques »
- « Équipe proposée » et « Fin de la relation avec le client » (pages d’état)

### 18. Dossier · Charges (même écran que « Charges » de la société) — s’en écarte (nette)
**Le modèle a, la page n’a plus :**
- les trois sélecteurs « Période », « Vue », « Établissement » (devenus des pastilles)
- boutons « Types de charge » et « Ajouter un type » (« Supprimer un type » n’existe que dans la société)
- la ligne de mois cliquable (Janv. … Déc.) sous « Charges de novembre 2027 »
- la colonne « Établissement » des dossiers à plusieurs établissements (le modèle du dossier 0641 la montre ; les pages R14.2 des dossiers 0641 et 0702 n’en ont pas ; le dossier 0427 du modèle n’en a pas non plus)
- boutons d’icônes en ligne (document, modifier, renvoyer, supprimer, « Valider » vert) : remplacés par des boutons à texte empilés (Pièce, Corriger / Modifier, Renvoyer, Supprimer, Valider)
- dans « La TVA du mois » : le sélecteur « Mois » et le tableau « TVA du mois après le report du crédit » (lignes Réelle / Estimation, 6 colonnes), réduits à une phrase
- le titre « La TVA du mois » (devient « …telle que la société la compte »)
**La page a de plus :**
- en-tête du dossier + onglets, « Votre rôle dans ce dossier »
- tuiles avec icônes, pastilles « À valider 2 » et « Renvoyées au client 0 »
- fenêtre « Renvoyer » avec mot obligatoire (page à part)

### 22. Dossier · TVA (même écran que « TVA » de la société, seuls les gestes changent) — s’en écarte (nette)
**Le modèle a, la page n’a plus :**
- le gros montant « Montant à payer » à droite du titre et la phrase sous le titre
- carte « Déclaration CA3 · calculée en direct depuis la comptabilité » (retitrée « TVA de la période, calculée par PILIQI… », lignes A1, 08, 16, 19, 20, 22, 23, 28, 32 gardées ; libellés explicatifs raccourcis)
- tuiles « Selon la comptabilité » / « Avec les pièces en attente » (devenues « TVA de la période » / « Estimation avec les charges à valider »)
- frise des six étapes (devenue six cartes encadrées)
- « Comment ce montant est calculé » (replié) et « Règles appliquées » (liste de puces → un seul paragraphe)
- dans l’écran TVA de la société : carte « Votre crédit de TVA » avec tableau Déclaration / Solde / État / Gestes et bouton « Modifier » (le dossier du modèle a « Le crédit de TVA de la société » et « Indiquer le crédit de TVA », que la page garde)
**La page a de plus :**
- en-tête du dossier, bandeau « Tenue par mon cabinet », « Votre rôle dans ce dossier »
- boutons « Valider et envoyer au client », « Recalculer », « Relancer le client », « Noter le dépôt »
- colonne « État » et sous-lignes dans « Déclarations de TVA 2027 »
- états : rejetée, rectificative, lien terminé, société suspendue, TVA sur la marge, ventes dans l’Union

### 25. Dossier · Mission — s’en écarte (partielle)
**Le modèle a, la page n’a plus :**
- grille à deux colonnes (Lettre de mission | Temps passé ; Lettre de mission 2028 | Honoraires facturés) : tout passe en une colonne
- barre de progression « 118,5 h sur 142 h » (devient « 83 % »)
**La page a de plus :**
- sélecteur d’exercice, « Mandat de télétransmission », temps par mission / par mois / par membre
- tableau des honoraires complet (11 lignes, états « Restant dû » / « Payée ») au lieu de 4
- alerte temps au-delà du budget, bouton « Télécharger le PDF »

### 27. Dossier · Conseil et IS — s’en écarte (partielle)
**Le modèle a, la page n’a plus :**
- grille à deux colonnes (Estimation | « Pistes pour 2028 » avec trois coches et note « En clair ») : « Pistes pour 2028 » devient « Notes de conseil », carte pleine largeur placée plus bas
- bouton « Publier dans l’espace du client » (devient « Remettre au client », avec « Enregistrer l’estimation »)
**La page a de plus :**
- les trois conditions du taux réduit à cocher
- carte « Historique des estimations » (En cours / Remplacée), « Modifier les notes »

### 28. Dossier · Paie et DSN — s’en écarte (partielle)
**Le modèle a, la page n’a plus :**
- grille à deux colonnes (DSN de novembre | Décembre 2027)
- frise à trois étapes (Bulletins publiés / DSN contrôlée, prête / Déposée) : devient une ligne « État »
- bouton « Déposer la DSN » (devient « Noter le dépôt de la DSN »)
- tableau « Bulletins de novembre » (devient « Pièces de paie » avec « Ouvrir » par salarié)
**La page a de plus :**
- carte « À faire » en tête
- carte « DSN des mois passés » (« Ouvrir le compte rendu »), « Décembre 2027 : variables » avec « Demander les variables »
- états : DSN déposée / rejetée / à déposer, établissements employeurs, aucune paie

### 29. Dossier · Juridique — s’en écarte (partielle)
**Le modèle a, la page n’a plus :**
- grille à deux colonnes (Vie sociale | « Fiche juridique » : forme, dirigeant, associés, SIREN, siège, clôture, résultat provisoire) : devient une colonne ; la fiche devient « Associés et réglages juridiques » (formulaire à cocher)
**La page a de plus :**
- quatre boutons (Programmer l’approbation, Déposer une décision signée, Noter une distribution, Noter une formalité), « Ouvrir la décision », « Ouvrir le récépissé »
- distribution des dividendes, états Fait / À programmer

### 32. Menu latéral du cabinet — s’en écarte (nette)
**Le modèle a, la page n’a plus :**
- les deux blocs du modèle (« Tableau de bord, Collaborateurs, Vérification, Identité, Clients, Télécharger, Journal d’audit » puis « Proposé · cahier des charges : Portefeuille, À traiter, Échéancier, Messagerie »)
- « À traiter » (retiré)
- les noms : Tableau de bord → Accueil, Clients → Dossiers, Collaborateurs et droits → Membres et équipes, Identité → Identité du cabinet
**La page a de plus :**
- entrée « Juridique », « Abonnement », « Données personnelles », « Assistance de PILIQI », « API et webhooks »
- groupes « Dossiers » et « Cabinet », pied « Règles fiscales 2027.4 »

### 34. Fenêtre « Nouveau client » — s’en écarte (nette)
**Le modèle a, la page n’a plus :**
- grande fenêtre en deux étapes : annuaire de démonstration (SIREN ou nom + suggestions), dénomination, forme, SIRET, activité, siège, date de création, dirigeant
- étape « Le type de dossier » (type, chiffre d’affaires, salariés, TVA, paie)
- panneau « Ce que Piliqi paramètre seul » (régime, exercice, plan comptable, journaux, déclaration, honoraires, échéancier généré)
**La page a de plus :**
- petite fenêtre « Nouveau dossier » : SIREN, dénomination, « Établissement du cabinet où le dossier se facture »

## 3. Pour mémoire : les vues qui suivent leur modèle (écarts de détail)

- **2. Portefeuille (écran 110 « Bonjour Claire »)** — perd : salutation « Bonjour Claire D. » (devient « Accueil ») ; boutons « Nouveau client » et « Rechercher » ; liste « Vos priorités » (7 lignes + « Voir les 30 actions ») : remplacée par la carte « À faire » complète — gagne : même contenu que la ligne précédente (les écrans 209 et 110 sont fondus en une page : tuiles, échéances à venir et activité récente de 110 sont gardées).
- **3. Collaborateurs (écran 210)** — perd : colonnes « Clients confiés » et « À surveiller » (remplacées par Qualité, Rôles, Double authentification) ; sélecteur « par page » (devient une phrase « par page : 10 ») — gagne : deux onglets avec nombre « Membres 7 » / « Équipes des dossiers 9 » ; puces « Tous 7 / Actifs 6 / Retirés 1 » ; carte « Responsable du dispositif anti-blanchiment » ; avis « quinze fois ».
- **5. Vérification du cabinet (écran 211)** — perd : la phrase d’état seule « Votre cabinet est validé depuis… » (devient un parcours) — gagne : parcours en 4 pastilles (« 3 sur 4 »), badges Fait / À faire ; bandeau « Seul le propriétaire du cabinet mène la vérification » ; cartes « Code d’activité » et « Inscription à l’Ordre » côte à côte, avec version NAF, numéro et conseil régional.
- **6. Identité du cabinet (écran 212)** — perd : champs sur deux colonnes (ils passent sur une seule colonne, pleine largeur) — gagne : cartes « Inscription à l’Ordre », « Code d’activité », « Établissements » sous « Siège social ».
- **7. Clients (écran 213) et son bloc « Invitations et demandes »** — perd : barre de progression de la colonne « Novembre » (devient « 94 pièces… 60 % traitées » en texte) ; pastille carrée colorée du code dossier (devient un point + le code) ; chevron de fin de ligne (devient le bouton « Ouvrir ») ; bouton « Inviter par SIREN » (retiré par F13.12) — gagne : nombres dans les puces (Tous 9, Liés 6…) et puces « Invitations envoyées », « Liens terminés » ; sélecteur « Établissement de facturation », colonne « État et mon rôle » ; « Invitations et demandes » avec états Envoyée, Non activée, Refusée, Close, Expirée ; pagination « 50 par page ».
- **9. Journal d’audit (écran 215)** — perd : colonne « Auteur » (devient « Qui ») — gagne : période obligatoire, filtres Membre et Dossier, bouton « Télécharger la période (CSV) » ; puces de catégorie et d’origine ; lignes « Avant / Après » dépliées.
- **11. Échéancier (écran 217)** — perd : la liste de tous les mois à la suite (la page lit 20 jours, avec « Vingt jours précédents / suivants ») ; puces Social / Juridique / Local / Ventes (le rôle de Paul R. ne lit que le fiscal ; les autres rôles ont leur page) — gagne : carte « Mes échéances » et quatre tuiles (CA3 à préparer, En attente d’accord, Rejetées, Échéances passées) ; filtres « Dossier » et « Rôle » ; groupe « Échéances passées » ; états À faire / En attente d’accord / Passée sans dépôt.
- **12. Messagerie (écran 218)** — perd : liste par dossier (une conversation par dossier) : devient une liste de fils par sujet — gagne : puces Tous / Non lus / Mes dossiers, filtre « Dossier », recherche ; boutons « Nouveau fil », « Clore le fil », « Joindre des fichiers », pièces jointes visibles ; marque « Paie ».
- **14. Juridique (portefeuille, écran 229)** — perd : la carte « Dernières actions » (vide dans le modèle) ; colonne « Société » (devient « Dossier ») — gagne : colonne « Votre rôle » ; carte « À faire du juridique » (5 lignes) et phrase de pied.
- **17. Dossier · Pièces** — perd : l’aperçu du document (facture dessinée) : devient une fiche « Pièce sélectionnée » en champs ; la proposition d’écriture modifiable (liste de comptes, montant HT, TVA) : devient un tableau d’écriture en lecture ; phrase « 15 factures de novembre déjà comptabilisées automatiquement » — gagne : sélecteur de mois, recherche, bandeau « 12 propositions prêtes » + « Valider les 12 propositions prêtes » ; boutons « Rejeter », « Poser une question », « Rapprocher aussi l’opération bancaire ».
- **19. Dossier · Banque** — perd : puce « Rapprochées 24 » (renommée « Affectées 24 ») — gagne : sélecteur de compte, bouton « Règles de ce dossier » ; cartes « Compte d’attente 4711 » et « États arrêtés », bouton « Arrêter l’état au 30/11 » ; états : banque non partagée, versement du prestataire à affecter.
- **20. Dossier · Écritures** — perd : boutons « Filtrer » et « Nouvelle écriture » ; pastille du code de journal sur chaque ligne — gagne : ruban des 12 mois (Figé / Ouvert), « Figer novembre », filtre « État » ; lignes d’écriture dépliées avec états Brouillard / Validée / Déséquilibrée ; carte « Remise du FEC à la société ».
- **21. Dossier · Comptes** — perd : la balance complète de toutes les classes (la page s’ouvre sur les comptes 60 et 70 : 9 sur 57) ; numéros de compte en liens, ligne « Total » en bas du tableau (déplacée dans une carte « Totaux ») — gagne : sous-onglets « Lettrage » et « Éditions » ; filtres d’exercice, de période, de comptes et recherche ; bandeau « Compte d’attente 4711 non soldé », colonnes Ouverture et Mouvements.
- **23. Dossier · Contrôles** — perd : note « En clair » (relance des contrôles) — gagne : sélecteur d’exercice, ligne « Contrôles calculés le… », bouton « Relancer les contrôles » ; pastilles d’état par ligne, regroupement « Immobilisations, personnel et écritures » ; carte « Clôture de l’exercice » avec « Ouvrir la clôture ».
- **24. Dossier · Déclaration 2035 (dossier non lié 0388)** — perd : le texte d’accueil avec ses trois coches (relevés d’un coup, partage arrêtable, déclaration au fil de l’eau) — gagne : cartes « Déclaration 2035 des revenus 2027 » (état, échéance, « Préparer la 2035 ») et « Rubriques de la 2035 » ; bandeau « Client non lié », bouton « Inviter… » gardé.
- **26. Dossier · Échanges** — perd : le formulaire « Nouvelle demande au client » en bas (Objet, Message, Réponse attendue avant le) : devient le bouton « Nouvelle demande » + fenêtre ; le fil unique « Messages avec J. Morel » : devient « Fils » par sujet + « Fil ouvert » — gagne : quatre tuiles (En attente du client, En retard, Réponse reçue, Non lus) ; « Questions sur les pièces », « Dépôts du client », « Déjà traité », boutons Relancer / Annuler / Redemander / Clore, marque « Paie ».
- **30. Société · Charges (la référence du dossier)** — perd : (rien : ces pages sont des écrans de la société corrigés, pas des écrans du cabinet) — gagne : marques « Correction proposée » en pointillés, « Types de charge » montrés au comptable.
- **31. Société · TVA (la référence du dossier)** — perd : (rien : mêmes blocs, même ordre) — gagne : bandeau « Crédit de TVA saisi… à vérifier » avec Confirmer / Corriger, carte « Noter une CA3 », TVA du 4e trimestre, fenêtres d’accord sur la CA3.
- **33. Menu du compte (nom + rôle, liste de boutons)** — perd : « Changer de personne (démonstration) » (outil de la démonstration) — gagne : « Votre profil », « Administration de la société », « Mes établissements », « Aide et contact », « Écrire à l’éditeur », « Informations légales ».
- **35. Fenêtre « Inviter un client »** — perd : (depuis la fiche du dossier, plus depuis la liste) — gagne : établissements à ouvrir au lien (répertoire Sirene), activités à cocher par établissement, bandeau « le client n’est pas encore inscrit ».
- **36. Fenêtre « Créer un collaborateur »** — perd : (rien) — gagne : mot de passe en présence du propriétaire et sa répétition, code de double authentification, identifiant expliqué.
