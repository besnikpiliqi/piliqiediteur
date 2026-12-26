# Relecture · etablissement/tableau-de-bord

Relecture indépendante et adversariale de `tableau-de-bord.md`, `tableau-de-bord.ecrans.md`, `tableau-de-bord.donnees.md` et `tableau-de-bord.regles.json`. Aucun fichier de la partie n'est changé. Constats détaillés : `tableau-de-bord.relecture.json`.

Constats : 25, dont 4 bloquants, 14 importants, 7 mineurs.

## Bloquants

- R01 (8. Lot) : parties.json donne à la partie les lots L29, L91 et L92 ; la section 8 ne planifie que L29 et traite L91 et L92 comme de simples dépendances. L92 (compteurs des listes) n'appartient à aucune autre partie : son code (composant de liste, tuiles, pied, total, compte par la base) n'a ni plan, ni paths, ni tests nulle part. L91 (contrat TableDeTotaux, RegistreDesTotaux, app:verifier-totaux) n'est pas décrit non plus ici, alors que cette partie le tient avec editeur/statistiques.
- R02 (4. Données (TvaDeLaPeriode) ; 5. Droits ; 7. Tests) : Le chiffre clé et le graphique de la TVA ne se montrent qu'au propriétaire et à l'administrateur de tous les établissements (tableau-de-bord.md:85) ; mais même pour eux, dans le panneau d'un établissement, l'annexe lit dans TvaDeLaPeriode « TVA collectée moins déductible du mois, période, report du crédit » sans condition. La période, le report du crédit et, pour une période déclarée, le montant de la CA3 déposée sont des chiffres de toute la société : montrés dans le panneau d'une société à plusieurs établissements, ils mêlent au panneau les ventes et achats des autres établissements, contre la règle du panneau (CLAUDE.md, Produit) ; la règle ne donne la période et le report que « sur une TVA qui compte toute la société ».
- R03 (4. Données (Entrées de l'« À faire ») ; 7. Tests) : Le tableau des entrées de l'« À faire » et de l'« À surveiller » omet des entrées dessinées sur presque chaque page et demandées par les règles : « N factures en retard de paiement » (Urgent ; aussi « Honoraires » d'un cabinet), « brouillon de devis » (règle explicite), « N produits en stock bas » (Pour information), « N avoirs non utilisés » (Pour information) et « N caisses encore ouvertes » (À surveiller, distincte de « Caisse à fermer »). Le code qui suit l'annexe ne les ferait pas, et les tests (« chaque entrée de l'annexe ») ne les verraient pas.
- R04 (3. Écrans (geste N14) ; annexe écrans) : Le geste N14 (« jamais montrés ») range à tort deux « Voir » : sur N26.1 (établissement d'un cabinet), le « Voir » des entrées « facture d'honoraires en retard de paiement », « brouillon de facture » et « avoir non utilisé », que le cabinet garde ; sur E19.5 (Montreuil, établissement d'une société, pas d'un cabinet), le « Voir » non relié de E19.5-a-faire.html, qui vaut pour les douze entrées de la page, dont les trois seules dessinées là : « 1 fiche de comptage en brouillon », « 1 fiche de casse en brouillon », « Don n° CAS-MTR-2027-0003 … joignez l'attestation ». Le code qui suit N14 cacherait des entrées que la règle montre.

## Contrôles faits

| Contrôle | Résultat |
|---|---|
| Forme du fichier principal (CONSIGNES.md) : paths, titre, « À lire aussi », sections 1 à 9 dans l'ordre, marqueur des règles | conforme, sauf section 5 sans tableau geste × rôle (R16) et « À lire aussi » incomplet (R18) |
| Forme des annexes | sans l'en-tête paths (R05) |
| Tailles (wc -m) | tableau-de-bord.md 31 575 ; ecrans.md 27 607 ; donnees.md 17 431 : sous 40 000 |
| regles.json contre regles-par-partie.tsv | 25 lignes, toutes de la partie, chacune une fois, aucune d'une autre partie ; sous-puces 69, 70, 75, 76, 79-83 après leur mère ; sous-titre vide du second groupe (R25) |
| Boutons du relevé (ecrans.json) | 25 écrans, 41 pages, 552 boutons : même multiensemble de libellés dans l'annexe, même compte par écran ; cibles « → » conformes au relevé ; mauvais rangement N14 sur N26.1 et E19.5 (R04) |
| Boutons X (dessinés dans une autre partie) | 33 : caisse 13, factures 10, factures-d-achat 6, produits 4 ; les pages E12.6 de ces boutons sont bien au relevé de caisse, factures, factures-d-achat et produits |
| Pages de la maquette | les 41 pages existent ; N9.8 est dans images-module-09-exemples (R20) |
| Données affichées reliées à une colonne, un total ou un calcul | manquent : entrées de l'« À faire » (R03), retenues à encaisser (R14), valeur du stock et rupture (R15), fin d'exercice et établissement (R13), état « Contrôle échoué » (R12) |
| Index nommés | plusieurs entrées sans index nommé ou avec un index faux (R11) |
| Fiches de table | la partie n'a aucune table (parties.json : "tables": []) : aucune fiche à contrôler |
| SQL rejoué sur PostgreSQL 18 | aucun SQL dans la partie : aucune grappe lancée |
| Propriétaires des tables lues | conformes à tables-par-partie.tsv (totaux_ventes_jour, totaux_ventes_taux_jour, totaux_produits_jour, totaux_clients_jour → factures ; totaux_encaissements_jour, totaux_a_encaisser → paiements ; totaux_avoirs_ouverts → avoirs ; totaux_stock_jour → produits ; totaux_achats_jour → factures-d-achat ; preferences_tableau_de_bord → societe/tableau-de-bord ; etc.) |
| Lectures permises citées | citations de ligne exactes, sauf R22, mais la plupart hors des fichiers d'isolation et de vitesse ; questions_pieces sans isolation-cabinets.md:82-83 (R10) |
| Isolation | fuite de la TVA de toute la société dans le panneau (R02) ; aucune autre lecture hors portée ; aucun nom ni nombre d'autres établissements |
| Droits par rôle | observateur et vendeur (R06), propriétaire sans « Je vends moi-même ici » (R07), administrateur et « Ouvrir la fiche » (R23) |
| Tests | manquent les cas de R06 à R09, R12, R17 |
| Décisions silencieuses | aucune décision inventée trouvée ; points ouverts sans option a (R19) |
| Formules et prix de cabinet | aucune trace de « Simple », « Essentielle », « Étendue », « Complète » ni de « formule » ; aucun prix de cabinet |
| Totaux | chaque chiffre clé et graphique nomme sa table de totaux et sa partie ; aucun ne lit les documents ; la période et le report de la TVA (R02) et la valeur du stock (R15) restent à relier |
| Geste « Répondre » (N15.5) | conforme : N13 mène à l'écran N15.5 d'etablissement/factures-d-achat, qui porte jeton et journal (demandes-repetees.md:24) ; rien ne s'écrit ici |

## Ce que montre le tableau de bord de l'établissement, selon les règles

Par fonction prise (abonnements-formules.md:24, :44, :55 ; tableau-de-bord.md:68-89) :

- Forfait seul : blocs du haut (Aujourd'hui : ventes du jour, encaissé par mode, panier moyen, caisses), chiffre d'affaires de la semaine, du mois et de l'année, dernières ventes, factures à encaisser, avoirs non utilisés, stock à surveiller avec « Revente d'articles », retenues à encaisser avec « Chantiers », et l'« À faire » complet (factures, devis, achats, stock, caisses, preuves et visas, demandes de personnes, anonymisation).
- « Chiffres clés » : en plus, les quatre chiffres clés, le filtre de période (12 derniers mois, année civile, exercice) et les graphiques, tous lus dans les tables de totaux ; dans l'établissement d'un cabinet, montrés sans la fonction tant que la page de l'abonnement du cabinet n'existe pas (abonnements-formules.md:31), limités à factures, avoirs et paiements (cabinets.md:102).
- « TVA en temps réel » (avec « Chiffres clés ») : le chiffre clé et le graphique de la TVA, par TvaDeLaPeriode, au propriétaire et à l'administrateur de tous les établissements seulement ; période et report du crédit seulement quand la TVA compte toute la société (R02).
- « Votre comptable » : l'entrée « questions de votre comptable » (cabinet lié ou expert-comptable déclaré) et l'écran N15.5.
- « Paiement par lien » : les entrées de contestation, trop-perçu et remboursement à noter ou en échec, pour qui « Intégrations et paiement en ligne » les nomme ; le compte à reconnecter va à l'« À faire » du propriétaire, la règle laissant le panneau ou l'espace de la société (tableau-de-bord.md:58) : à trancher au point 19, option a dans l'espace de la société (R22).
- « Trésorerie », « Charges », « Comptabilité », « Stockage » : rien dans ce panneau.

Par rôle (tableau-de-bord.md:13-36, :85 ; comptes-et-equipe.md:33, :50-58 ; cabinets.md:99-102) :

- Propriétaire : tout, graphiques et TVA compris ; sans « Je vends moi-même ici », ni « Caisse » ni « Nouvelle facture » (R07).
- Administrateur : les blocs et entrées de ce qu'il voit dans l'établissement ; chiffres clés et graphiques seulement si le propriétaire lui coche « Tableau de bord : voir les graphiques » (comptes-et-equipe.md:56) et s'il voit tous les documents comptés (tableau-de-bord.md:84) ; la TVA seulement s'il est administrateur de tous les établissements (tableau-de-bord.md:85).
- Responsable de l'établissement : tous les blocs et entrées de l'établissement ; graphiques seulement si le propriétaire lui coche « Tableau de bord : voir les graphiques » (comptes-et-equipe.md:50, :56) ; jamais la TVA.
- Vendeur (case des graphiques refusée par la base, comptes-et-equipe.md:54) : « Mes ventes », ses dernières ventes, ses factures à encaisser (toutes avec « voir celles de toute l'équipe » ou s'il contre-passe), « Ma caisse », ses entrées ; jamais de graphique.
- Observateur : comme le vendeur pour ce qu'il voit ; factures à encaisser s'il encaisse ou contre-passe (R06) ; jamais de graphique.
- Cabinet, dans l'établissement où il facture : « Honoraires », factures, avoirs, paiements ; jamais de caisse, de devis, d'achat ni de stock ; ses graphiques montrés (R09).

## Tous les constats

### R01 · bloquant · 8. Lot

- Constat : parties.json donne à la partie les lots L29, L91 et L92 ; la section 8 ne planifie que L29 et traite L91 et L92 comme de simples dépendances. L92 (compteurs des listes) n'appartient à aucune autre partie : son code (composant de liste, tuiles, pied, total, compte par la base) n'a ni plan, ni paths, ni tests nulle part. L91 (contrat TableDeTotaux, RegistreDesTotaux, app:verifier-totaux) n'est pas décrit non plus ici, alors que cette partie le tient avec editeur/statistiques.
- Preuve : donnees/parties.json, etablissement/tableau-de-bord : "lots": ["L29","L91","L92"] (seule propriétaire de L92) ; sortie/etablissement/tableau-de-bord.md:179 (« Dépend de … L91 … L92 ») ; cahier/5-plan-de-construction.md:827-850 (L91) et :851-863 (L92).
- Correction : Section 8 : ajouter deux entrées complètes. « L91 : contrat TableDeTotaux, écriture INSERT … ON CONFLICT … DO UPDATE dans la transaction du geste, lecture d'une période qui additionne les jours, RegistreDesTotaux, app:verifier-totaux une portée à la fois sous verrou, reprise de la nuit avec le message de 30 jours et l'état « Contrôle échoué » (vitesse-et-tables-de-totaux.md:19, qui l'emporte sur cahier/5 « sans jamais corriger le total en silence ») ; tests de cahier/5 L91. » et « L92 : composant de liste (tuiles suivant la période, onglet actif, pied « de 1 à 25 sur N », total), compte par la base sur les index ; tests de cahier/5 L92 (25, 26, 50 lignes, isolation, aucun appel au serveur pour un geste d'affichage) ». Ajouter les paths de ce code (par ex. "app/Domain/TableauDeBord/**/Totaux/**", "app/Console/Commands/*VerifierTotaux*", "app/Filament/Concerns/*Compteur*", "tests/**/*{Totaux,Compteur}*") et leurs tests en section 7. Sinon, si le découpage doit les déplacer, l'écrire en Points ouverts avec l'option a (L92 à commun/coquille-des-ecrans, L91 gardé ici) — mais jamais les laisser sans plan.

### R02 · bloquant · 4. Données (TvaDeLaPeriode) ; 5. Droits ; 7. Tests

- Constat : Le chiffre clé et le graphique de la TVA ne se montrent qu'au propriétaire et à l'administrateur de tous les établissements (tableau-de-bord.md:85) ; mais même pour eux, dans le panneau d'un établissement, l'annexe lit dans TvaDeLaPeriode « TVA collectée moins déductible du mois, période, report du crédit » sans condition. La période, le report du crédit et, pour une période déclarée, le montant de la CA3 déposée sont des chiffres de toute la société : montrés dans le panneau d'une société à plusieurs établissements, ils mêlent au panneau les ventes et achats des autres établissements, contre la règle du panneau (CLAUDE.md, Produit) ; la règle ne donne la période et le report que « sur une TVA qui compte toute la société ».
- Preuve : sortie/etablissement/tableau-de-bord.donnees.md:24 et :45 ; règles tableau-de-bord.md:72 (« sur une TVA qui compte toute la société, elle donne aussi la période, le report du crédit… »), :85 (« une période déclarée au montant de sa CA3 déposée ») ; tva-exigible-et-regimes.md:15 ; CLAUDE.md, Produit (« Aucun écran … du panneau d'un établissement ne laisse deviner qu'il existe d'autres établissements »).
- Correction : donnees.md:24 : « TvaDeLaPeriode filtrée par l'établissement du panneau : TVA estimée de ses seuls documents ; période, report du crédit et montant d'une CA3 déposée seulement quand cet établissement est le seul de la société (TVA qui compte toute la société, tableau-de-bord.md:72) ». Ajouter en Points ouverts : « TVA d'une période déclarée dans le panneau d'une société à plusieurs établissements : la CA3 est de toute la société. Option a : le panneau montre toujours l'estimation de l'établissement, dite « estimation », jamais la CA3 ni le report ». Section 7, isolation : deux établissements, période déclarée : aucun montant de CA3 ni report du crédit dans le panneau ; société à un établissement : période et report montrés.

### R03 · bloquant · 4. Données (Entrées de l'« À faire ») ; 7. Tests

- Constat : Le tableau des entrées de l'« À faire » et de l'« À surveiller » omet des entrées dessinées sur presque chaque page et demandées par les règles : « N factures en retard de paiement » (Urgent ; aussi « Honoraires » d'un cabinet), « brouillon de devis » (règle explicite), « N produits en stock bas » (Pour information), « N avoirs non utilisés » (Pour information) et « N caisses encore ouvertes » (À surveiller, distincte de « Caisse à fermer »). Le code qui suit l'annexe ne les ferait pas, et les tests (« chaque entrée de l'annexe ») ne les verraient pas.
- Preuve : sortie/etablissement/tableau-de-bord.donnees.md:65-81 ; règle tableau-de-bord.md:20 (« un brouillon (facture, devis, …) y entre dès sa création »), :27, :33, :34 ; maquette images-module-11/E11.1-tableau-de-bord-du-proprietaire.html (À surveiller : « 1 facture en retard de paiement », « 1 produit en stock bas », « 3 avoirs non utilisés », « 2 caisses encore ouvertes ») ; images-module-19/E19.5-a-faire.html ; images-module-26/N26.1-panneau-etablissement-cabinet-ou-il-facture-ses.html (« 1 facture d'honoraires en retard de paiement »).
- Correction : Ajouter à donnees.md, tableau des entrées : « Factures en retard de paiement | etablissement/paiements (totaux_a_encaisser, retard calculé à la lecture) | unicité (etablissement_id, vendeur_id, jour_echeance, nature) | qui voit ces factures (tableau-de-bord.md:34-36) | N12a | L22 » ; « Brouillons de devis | etablissement/devis | partiel (etablissement_id) des brouillons, à demander | qui peut l'émettre | N12b | L25 » ; « Produits en stock bas | etablissement/produits | partiel stock ≤ seuil, à demander | qui voit les achats, avec « Revente d'articles » | N12d | L19 » ; « Avoirs non utilisés | etablissement/avoirs (totaux_avoirs_ouverts) | unicité | qui voit les avoirs | N12e | L23 » ; « Caisses encore ouvertes | etablissement/les-caisses | point ouvert 9 | qui voit les relevés de toute l'équipe (caisse-et-clotures.md:84) | N12f | L24 ». Section 7 : un test par entrée ajoutée, pour un compte qui la voit et un qui ne la voit pas.

### R04 · bloquant · 3. Écrans (geste N14) ; annexe écrans

- Constat : Le geste N14 (« jamais montrés ») range à tort deux « Voir » : sur N26.1 (établissement d'un cabinet), le « Voir » des entrées « facture d'honoraires en retard de paiement », « brouillon de facture » et « avoir non utilisé », que le cabinet garde ; sur E19.5 (Montreuil, établissement d'une société, pas d'un cabinet), le « Voir » non relié de E19.5-a-faire.html, qui vaut pour les douze entrées de la page, dont les trois seules dessinées là : « 1 fiche de comptage en brouillon », « 1 fiche de casse en brouillon », « Don n° CAS-MTR-2027-0003 … joignez l'attestation ». Le code qui suit N14 cacherait des entrées que la règle montre.
- Preuve : sortie/etablissement/tableau-de-bord.md:125 (N14) ; tableau-de-bord.ecrans.md:132 (E19.5 N14 (1) : Voir) et :448 (N26.1 N14 (3)) ; donnees/parties/etablissement/tableau-de-bord.ecrans.json, E19.5 : « Voir », sorte « hors », première page images-module-19/E19.5-a-faire.html ; règles cabinets.md:101 (le cabinet garde factures, avoirs, paiements), tableau-de-bord.md:21 (fiches de stock), :27 (« factures en retard de paiement » dans « Honoraires »).
- Correction : tableau-de-bord.md:125 : « N14 | « Les caisses », « Nouveau devis » (N26.1) | dans l'établissement d'un cabinet : jamais montrés (cabinets.md:99-100) ». ecrans.md:448 : « N14 (2) : Les caisses · Nouveau devis » et « N12a (1) : Voir » (factures d'honoraires en retard, brouillon ; avoir : N12e). ecrans.md:132 : retirer « N14 (1) : Voir » et écrire « N12d (1) : Voir (E19.5-a-faire.html, dessiné non relié : fiche de comptage, fiche de casse en brouillon, don sans attestation ; les autres entrées de la page sont déjà N12a, N12b, N12e, N12f) » ; ajouter à N12d « fiches de stock en brouillon et don sans attestation (liste des fiches de stock d'etablissement/produits, filtrée) ». Comptes du catalogue des gestes à reporter : N14 de 4 à 2, N12a de 19 à 20, N12d de 13 à 14 (552 boutons inchangés).

### R05 · important · Forme (annexes)

- Constat : Les deux annexes commencent directement par leur titre, sans l'en-tête paths : CONSIGNES dit qu'elles ont les mêmes paths que le fichier principal. Placées dans .claude/rules/, elles ne se chargeraient jamais (ou partout).
- Preuve : sortie/etablissement/tableau-de-bord.ecrans.md:1 et tableau-de-bord.donnees.md:1 (« # Tableau de bord… ») ; CONSIGNES.md, « Le fichier d'une partie » (« Elles ont les mêmes `paths` ») ; comparer sortie/etablissement/factures.ecrans.md:1-3 et sortie/societe/charges.ecrans.md:1-3, qui l'ont.
- Correction : En tête de chaque annexe, recopier exactement le bloc --- paths: … --- de tableau-de-bord.md:1-9.

### R06 · important · 3. Écrans (Rôle × bloc, observateur et vendeur) ; 7. Tests

- Constat : La ligne « Observateur » dit qu'il ne voit les factures à encaisser « que s'il est autorisé à contre-passer ». La règle les donne à tout compte qui peut encaisser, même sans contre-passer (les siennes, ou toutes avec « voir celles de toute l'équipe »), et de même à un vendeur ou un observateur autorisé à contre-passer. La ligne « Vendeur » oublie ce second cas.
- Preuve : sortie/etablissement/tableau-de-bord.md:87-88 ; règle tableau-de-bord.md:36.
- Correction : Ligne Observateur, colonne « Factures à encaisser » : « les siennes s'il peut encaisser ; toutes avec « voir celles de toute l'équipe » ; de même s'il est autorisé à contre-passer (tableau-de-bord.md:36) ». Ligne Vendeur : ajouter « ou s'il est autorisé à contre-passer ». Section 7 : observateur qui encaisse sans contre-passer, observateur qui contre-passe sans encaisser, observateur sans l'un ni l'autre.

### R07 · important · 3. Écrans (Rôle × bloc, propriétaire sans « Je vends moi-même ici ») ; 9. Points ouverts

- Constat : La ligne « Propriétaire sans cette case » ne retire que « Caisse ». Sans « Je vends moi-même ici », le propriétaire n'a pas les autorisations de vente, dont « créer et émettre un ticket ou une facture » : « Nouvelle facture » ne se montre pas non plus. La maquette N9.8 la dessine, contradiction que les Points ouverts ne notent pas.
- Preuve : sortie/etablissement/tableau-de-bord.md:83 ; règles comptes-et-equipe.md:33 (« Cochée, elle lui donne … créer et émettre un ticket ou une facture »), :92, tableau-de-bord.md:13 ; maquette images-module-09-exemples/N9.8-ecran-rr-rennes-renovation-mobile-express-rrn-me.html (raccourcis « Nouvelle facture Nouveau devis Facture d'achat »).
- Correction : Ligne : « sans « Caisse » ni « Nouvelle facture » (comptes-et-equipe.md:33) ; « Nouveau devis » et « Facture d'achat » selon la garde de leur geste ». Ajouter un point ouvert : « N9.8 montre « Nouvelle facture » à un propriétaire qui ne vend pas ; le code suit comptes-et-equipe.md:33 (option a) ». Section 7 : propriétaire sans la case, aucun raccourci de vente.

### R08 · important · 3. Écrans (Blocs, Rôle × bloc) ; 5. Droits ; 7. Tests

- Constat : Rien ne dit qu'un établissement sans « Revente d'articles » (dont celui d'un cabinet) n'a ni le raccourci « Facture d'achat », ni le bloc « Stock à surveiller », ni « Produits en stock bas » (N10), ni les entrées d'achats et de stock (N12c, N12d), ni le chiffre clé et le graphique des achats. La section 5 ne parle que des entrées des activités ; les tests ne couvrent que les achats et l'écart des prix.
- Preuve : sortie/etablissement/tableau-de-bord.md:51, :58, :149, :166 ; règles activites-et-limites.md:44, ecrans.md:101 (« sans onglet ni bouton de facture d'achat »), tableau-de-bord.md:71 ; maquette images-module-26/N26.1-…html (annotation : « pas de bouton de facture d'achat (ecrans.md l. 101) »).
- Correction : Tableau Blocs : colonne « Fonction » des raccourcis et du stock : « forfait, et « Revente d'articles » pour « Facture d'achat » et le stock ». Section 5 : « Sans « Revente d'articles » : ni « Facture d'achat », ni stock à surveiller, ni N10, N12c, N12d, ni chiffre clé ou graphique des achats (activites-et-limites.md:44, ecrans.md:101) ». Section 7 : un établissement sans « Revente d'articles » pour chacun de ces éléments.

### R09 · important · 3. Écrans (Fonction × bloc, Rôle × bloc) ; 7. Tests ; 9. Points ouverts 6

- Constat : Le point ouvert 6 et les tests ignorent la règle qui tranche déjà l'attente : tant que la page de l'abonnement d'un cabinet ne fixe pas ce qu'il prend, ni la garde, ni une règle « avec » ou « sans » une fonction ne cachent à un cabinet ce qui lui sert. Les graphiques de l'établissement d'un cabinet (ses factures, avoirs, paiements) se montrent donc sans « Chiffres clés ». Le test « chiffres clés et graphiques absents sans « Chiffres clés » » échouerait pour le cabinet. Le tableau Blocs dit aussi « jamais … cabinet » quand la ligne cabinet de Rôle × bloc les montre.
- Preuve : sortie/etablissement/tableau-de-bord.md:60, :89, :166, :190 ; règles abonnements-formules.md:31 (« tant que la page dédiée … ne fixe pas ce qu'il prend, ni cette garde, ni les menus, ni une règle qui dit « avec » ou « sans » une fonction ne refusent ni ne cachent à un cabinet ce qui lui sert »), abonnements-formules.md:27, cabinets.md:102.
- Correction : Point 6 : « Tranché en attendant par abonnements-formules.md:31 : dans l'établissement d'un cabinet, la garde ne cache ni les chiffres clés ni les graphiques, qui ne comptent que factures, avoirs, paiements (cabinets.md:102) ; reste à la page de l'abonnement du cabinet de dire ce qu'il prend ». Tableau Blocs, ligne chiffres clés : « jamais … un compte d'un cabinet lié chez son client » (et non « cabinet »). Section 7 : établissement d'un cabinet sans aucune fonction : graphiques montrés au propriétaire du cabinet ; sans ticket, panier ni stock.

### R10 · important · 4. Données (Tables d'autres parties : lecture permise)

- Constat : La colonne « Lecture permise » cite surtout des fichiers de thème (tableau-de-bord.md, catalogue.md, echanges-cabinet-client.md, territoires…, societe-et-etablissements.md), alors que CONSIGNES n'admet que isolation-et-lectures.md, isolation-cabinets.md, isolation-espace-de-la-societe.md et vitesse-et-tables-de-totaux.md. `questions_pieces`, table du lien, se lit dans le panneau par isolation-cabinets.md:82-83, non cité. `isolation-espace-de-la-societe.md:60` vaut pour l'espace de la société, pas pour le panneau, où la lecture est dans la portée.
- Preuve : sortie/etablissement/tableau-de-bord.donnees.md:17-35 ; CONSIGNES.md, section 4 « Tables d'autres parties » ; règles isolation-cabinets.md:82-83 (« Panneau d'un établissement d'une société liée … la question du comptable … lues dans les tables du lien … par (societe_id, lien_id) et (etablissement_id, x_id) »).
- Correction : Pour chaque table d'établissement ou de société lue dans le panneau, écrire « dans la portée (EtablissementScope ou SocieteScope), aucune lecture hors portée » ; pour la forme agrégée, citer vitesse-et-tables-de-totaux.md:94 ; pour `questions_pieces`, citer isolation-cabinets.md:82-83 ; retirer isolation-espace-de-la-societe.md:60 des lectures du panneau (le garder seulement comme règle de forme : « sans nom de client hors des meilleurs clients »).

### R11 · important · 4. Données (Index des entrées) ; 9. Points ouverts 10

- Constat : Plusieurs sources de l'« À faire » ne nomment pas leur index (« celui de sa partie », « ceux de leurs parties », « par établissement et état », « celui des relevés », « celui des modèles », « celui des dépôts ») alors que les règles et cahier/2 en donnent ; d'autres n'en ont dans aucune fiche, sans que le point 10 le dise. « Questions de votre comptable » cite « par établissement et pièce » : cet accès (isolation-cabinets.md:83, (etablissement_id, x_id)) sert la fiche d'une pièce ; la liste N15.5 et le compteur de l'entrée demandent l'index de vitesse-et-tables-de-totaux.md:45.
- Preuve : sortie/etablissement/tableau-de-bord.donnees.md:31-35, :70-81 ; vitesse-et-tables-de-totaux.md:45 (questions sur les pièces : (societe_id, lien_id, etablissement_id, statut)), :57-58, :78 ((societe_id, etablissement_id) des demandes), :87 (remboursements (etablissement_id, signale_le), contestations (etablissement_id, conteste_le), comptes partiel (societe_id)) ; cahier/2 demandes_personnes.md:84, remboursements_signales.md:58, fiches_stock.md:109, produits.md:77 ; aucun index dans cahier/2 questions_pieces.md, preuves_operation.md, transmissions_pdp.md, clotures_caisse_personnelles.md, factures.md, devis.md, lignes_achat.md.
- Correction : Écrire l'index exact de chaque entrée : questions (societe_id, lien_id, etablissement_id, statut) ; demandes (societe_id, etablissement_id) ; remboursements partiel (etablissement_id, signale_le) ; contestations partiel (etablissement_id, conteste_le) ; comptes Stripe partiel (societe_id) ; fiches de stock partiels brouillon et don ; inventaire produits (etablissement_id, dernier_comptage_le) et fiches (etablissement_id, complet, valide_le décroissant). Ajouter au point 10, avec l'option a « index partiel (etablissement_id, état, date) des seules lignes en attente, demandé à la partie propriétaire » : preuves_operation, bordereaux_detaxe/visas_detaxe, transmissions_pdp, clotures_caisse_personnelles, modèles répétés, retenues, attestations, taxe de séjour, contrats, dépôts.

### R12 · important · 3. Écrans (États) ; 4. Champs des écrans ; 7. Tests

- Constat : L'état « Contrôle échoué : ces totaux sont en cours de correction. Vos documents et vos écritures ne sont pas touchés. » manque ; la source du message de 30 jours ne nomme ni table ni partie propriétaire (seulement « journal de la vérification de chaque nuit (L91) »).
- Preuve : sortie/etablissement/tableau-de-bord.md:44, tableau-de-bord.donnees.md:101 ; règle vitesse-et-tables-de-totaux.md:19.
- Correction : États : ajouter « Contrôle échoué » (texte exact de la règle) tant que la reprise échoue. Champs des écrans : « message des totaux refaits et état « Contrôle échoué » : ligne du registre des reprises de L91 pour (etablissement_id, table, jour), lue par son index (etablissement_id, refait_le) ; partie propriétaire : celle qui tient L91 ». Section 7 : écart corrigé (message les jours 1 à 30, plus au 31e) ; reprise échouée (état « Contrôle échoué »).

### R13 · important · 4. Données (Tables d'autres parties lues)

- Constat : Des données lues ne sont reliées à aucune table : la date de fin de l'exercice en cours de la société (bornes des périodes « exercice »), l'établissement lui-même (territoire pour le calendrier et la TVA, activités cochées, nom), le régime de TVA (franchise, remboursement forfaitaire, exonération) et l'état de la société (lecture seule, suspendue), et les tables des entrées nommées seulement dans le tableau des entrées (devis, fiches_stock, transmissions_pdp, remboursements_signales, comptes_paiement_en_ligne, modèles répétés, retenues, attestations, taxe de séjour, contrats, dépôts), sans colonnes ni lecture permise.
- Preuve : sortie/etablissement/tableau-de-bord.donnees.md:11-35 ; règles tableau-de-bord.md:72, :75-76 (« la date de fin de l'exercice en cours que garde la société »), :37-41 ; societe-et-etablissements.md:60.
- Correction : Ajouter au tableau « Tables d'autres parties lues » : la table de la société qui garde la fin de l'exercice (partie propriétaire, colonne lue) ; `etablissements` (territoire, activités, nom ; dans la portée) ; `regimes_tva_societe` (régime au jour) ; l'état de la société ; puis une ligne par table source d'une entrée, avec sa partie, ses colonnes lues et « dans la portée ».

### R14 · important · 3. Écrans (Blocs) ; 4. Champs des écrans

- Constat : La carte « Retenues à encaisser » (« 4 870,00 € dont 1 940,00 € échues ; une retenue n'est jamais en retard avant son échéance », « Voir les retenues ») n'est pas dans le tableau des blocs : ni qui la voit, ni son activité (« Chantiers »), ni sa source.
- Preuve : donnees/parties/etablissement/tableau-de-bord.ecrans.json, E8.10 et N9.8, cartes « Retenues à encaisser » ; règles tableau-de-bord.md:34, :39 ; vitesse-et-tables-de-totaux.md:34.
- Correction : Tableau Blocs : « Retenues à encaisser | qui voit les factures ; établissement « Chantiers » | forfait | `totaux_a_encaisser`, nature retenue (etablissement/paiements), échue calculée à la lecture | tableau-de-bord.md:34, vitesse-et-tables-de-totaux.md:34 ». Champs des écrans : total, part échue → mêmes colonnes, unicité de la table.

### R15 · important · 4. Champs des écrans (Stock à surveiller)

- Constat : Le bloc « Stock à surveiller » de E5.11 et E19.5 affiche aussi « Valeur du stock 7 696,74 € au coût moyen, hors TVA », « En rupture 0 aucun stock négatif » et « Produits à surveiller 1 sous leur seuil d'alerte » ; « Champs des écrans » ne relie que la liste (partiel stock ≤ seuil).
- Preuve : maquette images-module-19/E19.5-a-faire.html et images-module-05/E5.11-tableau-de-bord-stock-a-surveiller.html ; sortie/etablissement/tableau-de-bord.donnees.md:95 ; vitesse-et-tables-de-totaux.md:30 (`totaux_stock_jour`).
- Correction : Champs des écrans : « Valeur du stock → `totaux_stock_jour` du dernier jour (etablissement/produits), unicité (etablissement_id, jour) » ; « Produits sous leur seuil → compte sur le partiel stock ≤ seuil » ; « En rupture (stock négatif) → compte sur un partiel (etablissement_id) où stock_quantite < 0, à demander (point 10) ».

### R16 · important · 5. Droits

- Constat : La section 5 n'a pas le tableau geste × rôle que demande CONSIGNES ; les droits sont en puces et dans la colonne « Droit » des gestes, sans dire, rôle par rôle, ce que voit celui qui n'a pas le droit.
- Preuve : sortie/etablissement/tableau-de-bord.md:144-150 ; CONSIGNES.md, section « 5. Droits » (« Tableau geste × rôle … ; ce que voit un rôle sans le droit »).
- Correction : Ajouter un tableau : lignes A1-A10, L1, W1, W2, W3, N1-N14 ; colonnes propriétaire (avec et sans « Je vends moi-même ici »), administrateur de tous les établissements, administrateur d'une sélection, responsable, vendeur, observateur, propriétaire et membre autorisé d'un cabinet ; chaque case : permis, refusé (bouton absent) ou selon la case cochée, avec la règle.

### R17 · important · 7. Tests

- Constat : Il manque des cas que les règles imposent : filtre de période (12 derniers mois par défaut, année civile en cours et précédente, exercice en cours et précédent bornés par la date de fin d'exercice, libellés « Année 2026 (exercice en cours) » quand l'exercice finit en décembre, préférence d'exercice relue comme l'année, légende « (exercice) ») ; « Contrôle échoué » ; établissement d'un cabinet sans fonction ; établissement sans « Revente d'articles » ; propriétaire sans « Je vends moi-même ici » sans « Nouvelle facture » ; observateur qui encaisse.
- Preuve : sortie/etablissement/tableau-de-bord.md:161-175 ; règles tableau-de-bord.md:75-76, vitesse-et-tables-de-totaux.md:19, abonnements-formules.md:31, activites-et-limites.md:44, comptes-et-equipe.md:33, tableau-de-bord.md:36.
- Correction : Ajouter ces cas à la section 7 : bornes de l'exercice en cours et précédent (exercice qui finit le 30/06 et le 31/12), libellés de décembre, préférence d'exercice relue ; et les cas des constats R06 à R09 et R12.

### R18 · important · En-tête (« À lire aussi »)

- Constat : « À lire aussi » ne nomme ni `commun/demandes-repetees.md` (le jeton de W2 naît sur la fenêtre N4.6 de cette partie), ni `commun/isolation-cabinets.md` (N15.5 lit les tables du lien ; établissement d'un cabinet), ni `commun/isolation-espace-de-la-societe.md`, que les annexes citent.
- Preuve : sortie/etablissement/tableau-de-bord.md:14 ; tableau-de-bord.md:109 (W2, `demandes-repetees.md:30`) ; donnees.md:17-20 ; isolation-cabinets.md:82-83.
- Correction : Ajouter `commun/demandes-repetees.md` et `commun/isolation-cabinets.md` à « À lire aussi » (et à "communs" de la partie au prochain découpage) ; retirer les renvois à isolation-espace-de-la-societe.md:60 du panneau (R10) ou l'ajouter aussi.

### R19 · mineur · 9. Points ouverts

- Constat : Plusieurs points ouverts n'ont pas d'option a appliquée en attendant : 4, 10, 11, 13, 14, 15, 16, 17, 18, 20 (constats sans recommandation, ou « le code suit la règle » sans option).
- Preuve : sortie/etablissement/tableau-de-bord.md:188-204 ; CONSIGNES.md, « 9. Points ouverts » (« avec la recommandation (option a) appliquée en attendant »).
- Correction : Donner à chacun « Option a (appliquée) : … » : par ex. 13 « lot du livre des preuves d'etablissement/factures (L39 ou celui qui crée preuves_operation) » ; 17 « restreindre les paths à app/Domain/TableauDeBord/**/*Etablissement* et aux fichiers du panneau App » ; 18 « ajouter les 373 gestes au relevé par outils/donnees_ecrans.py au prochain passage ».

### R20 · mineur · 3. Écrans (annexe)

- Constat : Les pages sont nommées sans leur dossier de module ni leur image (.webp), et « N9.8 » est ambigu : la page de la partie est dans images-module-09-exemples, alors que images-module-09 a d'autres N9.8 (e-reporting « à rattraper ») ; la cible N9.8 de « Voir les chiffres » (E23.9) n'est pas désignée.
- Preuve : sortie/etablissement/tableau-de-bord.ecrans.md:12, :502, :166 ; CONSIGNES.md, section 3 (« sa page et son image ») ; ls images-module-09/ (N9.8-a-rattraper*.html).
- Correction : Écrire chaque page avec son chemin (`en-cours/images-module-NN/<page>.html`) et son image (`<page>-clair-1280.webp`) ; préciser « N9.8 (images-module-09-exemples) » et la page exacte visée par « Voir les chiffres ».

### R21 · mineur · 3. Écrans (Fonction × bloc)

- Constat : La ligne « Votre comptable » ne parle que d'un cabinet lié ; la question d'un expert-comptable déclaré entre de même dans l'« À faire » du panneau.
- Preuve : sortie/etablissement/tableau-de-bord.md:72 ; règles isolation-cabinets.md:82 (« société liée à un cabinet ou qui a déclaré son expert-comptable »), echanges-cabinet-client.md:26.
- Correction : « entrée « Comptable · N questions de votre comptable » quand un cabinet lié ou l'expert-comptable déclaré pose une question sur une pièce que le compte voit ».

### R22 · mineur · 4. Données (Entrées) ; 9. Points ouverts 19

- Constat : Contradiction interne : le tableau des entrées (donnees.md:78) et l'annexe des écrans (E23.9, « Reconnecter », N13) mettent « compte à reconnecter » dans l'établissement, quand l'option du point 19 l'en retire. La règle laisse le choix (tableau-de-bord.md:58 : « dans l'établissement ou dans l'espace de la société », pour qui « Intégrations et paiement en ligne » la nomme ; integrations-et-paiement-en-ligne.md:27 : « l'À faire du propriétaire »). Le point 19 cite aussi :27 pour « le propriétaire seul reconnecte », qui est à :23.
- Preuve : sortie/etablissement/tableau-de-bord.donnees.md:78 ; tableau-de-bord.ecrans.md:180 (E23.9 « Reconnecter ×1 (N13) ») ; tableau-de-bord.md:203 ; règles tableau-de-bord.md:58, integrations-et-paiement-en-ligne.md:23, :27.
- Correction : Appliquer partout l'option a du point 19 en attendant : donnees.md:78 et le N13 de E23.9 renvoient au point 19 (« compte à reconnecter » à l'« À faire » de l'espace de la société, propriétaire seul) ; écrire le point 19 avec « Option a (appliquée) » et la règle tableau-de-bord.md:58 ; corriger sa citation : integrations-et-paiement-en-ligne.md:23 (et non :27).

### R23 · mineur · 3. Écrans (L1) ; 9. Points ouverts 20

- Constat : E22.9 montre « Ouvrir la fiche » (anonymisation) à un administrateur, que catalogue.md:33 n'autorise pas ; le point 20 ne note que la demande d'une personne. Sur C21b.1, la carte « À anonymiser » dit que la fiche « s'anonymisera une fois sa facture due réglée » : l'entrée se montre avant que l'anonymisation soit possible, alors que la règle ne la crée qu'« une fois la facture réglée » (tableau-de-bord.md:57) ; contradiction de la maquette avec la règle, que les Points ouverts ne notent pas.
- Preuve : annexe ecrans.md:151 (E22.9 L1) et :17 (C21b.1 L1) ; ecrans.json C21b.1, carte « À anonymiser · Fiche client à anonymiser · Mathieu Lambert : l'effacement est demandé ; la fiche s'anonymisera une fois sa facture due réglée » ; règles catalogue.md:33, tableau-de-bord.md:19, :57.
- Correction : Point 20 : ajouter « et « Ouvrir la fiche » (anonymisation) à l'administrateur ; le code suit catalogue.md:33 ». Ajouter un point ouvert : « C21b.1 montre la fiche à anonymiser avant le règlement de sa facture ; option a (appliquée) : le code suit tableau-de-bord.md:57, l'entrée naît une fois la facture réglée, le devis répondu ou le brouillon clos » ; section 7 : entrée absente tant que la facture est due, présente après son règlement.

### R24 · mineur · 3. Écrans (Blocs, « Honoraires »)

- Constat : Le bloc « Honoraires » de l'établissement d'un cabinet montre aussi « factures en retard de paiement » ; sa source n'est pas nommée (« mêmes tables »).
- Preuve : sortie/etablissement/tableau-de-bord.md:53 ; règle tableau-de-bord.md:27.
- Correction : « `totaux_ventes_jour` (facturé du jour), `totaux_encaissements_jour` (encaissé par mode), `totaux_a_encaisser` (factures en retard, retard calculé à la lecture) ».

### R25 · mineur · 2. Règles (regles.json)

- Constat : Les trois lignes de lois-a-relire.md sont rangées sous un sous-titre vide : la ligne 93 (« ### L29 · Tableau de bord de l'établissement ») devient seule un titre de niveau 3 au milieu de la section 2, sans dire que ce sont des lois à relire.
- Preuve : sortie/etablissement/tableau-de-bord.regles.json (groupe "sous_titre": "") ; outils/assembler.py (un sous-titre vide n'écrit aucun titre).
- Correction : Donner le sous-titre « Lois à relire avant le lot » au second groupe (l'assembleur l'accepte), les ids restant dans le même ordre.
