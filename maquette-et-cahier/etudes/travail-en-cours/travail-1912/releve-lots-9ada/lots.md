<!-- LOT L89 -->
#### L89 · Passage sous faketime aux changements d'heure et d'année

- **But** : faire passer toute la suite, sur PostgreSQL, sous faketime au changement d'année, aux changements d'heure (ceux de Paris et les deux de Saint-Pierre-et-Miquelon) et la nuit, quand le jour de Paris ou d'un territoire d'outre-mer n'est pas celui de l'UTC (`outillage.md`, « Tests sans hasard ni heure réelle », seconde sous-puce).
- **Dépend de** : L01 (CI), L02 (calendrier des territoires, temps figé des tests).
- **Entrée** : les instants de chaque passage, écrits avec leur fuseau d'après les sources de `outillage.md` (« Heure répétée ») et la relecture de S288 (`lois-a-relire.md`, « L02 ») : passage à l'heure d'été et à l'heure d'hiver de Paris (dernier dimanche de mars et d'octobre, à 1 heure UTC) ; de Saint-Pierre-et-Miquelon (deuxième dimanche de mars, premier dimanche de novembre).
- **Code existant** : aucune ligne de `cahier/8-reprise-du-code-existant/` ne cite ce lot ; il part du fichier de la CI et du README que L01 reprend.
- **Écrans** : aucun.
- **Ce que le lot écrit** :
  - une tâche de la CI par instant, lancée à chaque envoi (`push`) comme les autres, qui pose l'horloge du système sous `libfaketime` pour PHP et pour PostgreSQL et passe toute la suite : le 31/12 à 23:30 et le 01/01 à 00:30, heure de Paris ; 02:30 le jour du passage à l'heure d'été à Paris (heure qui n'existe pas) et 02:30 le jour du passage à l'heure d'hiver (heure répétée, deux fois) ; 02:30 le deuxième dimanche de mars et 01:30 le premier dimanche de novembre à Saint-Pierre-et-Miquelon ; 23:30 UTC un jour où Paris est déjà le lendemain ; 02:00 UTC, quand la Guadeloupe, la Martinique, la Guyane et Saint-Pierre-et-Miquelon sont encore la veille, et 21:00 UTC, quand La Réunion et Mayotte sont déjà le lendemain ;
  - les instants se calculent pour l'année de l'envoi depuis la règle des dates (directive 2000/84/CE, décret n° 2017-292), jamais écrits en dur pour une seule année ; le README dit chaque tâche et comment la relancer à la main ;
  - un test qui vérifie, dans chaque tâche, que PHP et PostgreSQL lisent le même instant (écart nul) ;
  - aucun test ne se saute sous faketime : un test qui y échoue révèle une dépendance à l'heure réelle, corrigée à sa source (protocole, point 4).
- **Règles appliquées** : {{REGLES}}
- **Calculs** : dates de passage de l'année N : le dernier dimanche de mars et d'octobre à 01:00 UTC (Paris) ; à Saint-Pierre-et-Miquelon, le deuxième dimanche de mars à 02:00 et le premier dimanche de novembre à 02:00, heure locale ; en 2027 : 28/03 et 31/10 (Paris), 14/03 et 07/11 (Saint-Pierre-et-Miquelon).
- **Tests** : toute la suite sous chaque instant ; en plus : l'instant de chaque tâche est celui que donne la règle des dates pour l'année de l'envoi ; ticket Z, clôture du jour et caisses personnelles au passage de l'année ; une heure répétée inscrite « (heure d'été) » puis « (heure d'hiver) » au journal des événements et au journal d'audit ; aucune tâche quotidienne entre 2 h et 3 h, heure de Paris.
- **Vérification de l'isolation** : aucune table ; `app:verifier-isolation` passe aussi dans chaque tâche sous faketime.
- **Fait** : CI verte, chaque tâche sous faketime comprise.
<!-- FIN -->

<!-- LOT L90 -->
#### L90 · Formule de la société et garde des fonctions

- **But** : le référentiel daté des quatre formules (Simple, Essentielle, Étendue, Complète), de leurs fonctions, de leurs comptes et factures compris et des prix de leurs options ; la formule de chaque société, datée ; la garde qui fait lire à chaque route, à chaque action et à chaque tâche d'une fonction la formule en vigueur ce jour-là, dans la transaction de son écriture ; les menus et la palette filtrés par la formule. Ni facture, ni encaissement, ni changement de formule par le propriétaire : L83. Le choix aux premières étapes : L09, qui appelle ce lot.
- **Dépend de** : L03 (sociétés, établissements), L04 (comptes et autorisations), L06 (coquille, menus, palette, pages de refus), L08 (jetons).
- **Entrée** :
  - `abonnements-formules.md` (formules acceptées par l'éditeur le 19/12/2026 ; Q24.1 close) ; la liste fermée des fonctions que ce fichier range dans une formule, chacune avec le lot qui la code ;
  - `formules_abonnement` (partie 16 de `cahier/2`), décrite pour une formule unique avant les quatre formules du 19/12/2026 : le lot écrit ses colonnes d'après `abonnements-formules.md`, qui prime (`nouveau-piliqi.md`) ; la formule datée de la société, que `cahier/2` ne décrit pas (`abonnements.formule_code` n'en garde qu'une, sans date) : `formules_societe`, donnée de la société ; `abonnements` et les autres tables de la partie 24 restent à L83, qui lit `formules_societe` au lieu de `formule_code`.
- **Code existant** : aucune ligne de `cahier/8-reprise-du-code-existant/` ne cite ce lot ; le lot écrit tout ce qu'il décrit.
- **Écrans** : la page de refus « Cette fonction est dans la formule [nom]. », au modèle des pages de refus (`ecrans.md`), à laquelle L83 ajoute, pour le propriétaire, « Changer votre formule et vos options » ; les menus de chaque sorte de compte selon la formule (pages de référence des menus, `nouveau-piliqi.md`, « Menus des images de la maquette ») ; la fonction de la formule proposée, que montrent N24.10 et N24.11 (`images-module-24/`).
- **Ce que le lot écrit** :
  - `formules_abonnement`, table du site, datée, en ajout seul (`outillage.md`, « Référentiels du site ») : nom, rang, prix mensuel HT, établissement compris, comptes compris en plus du propriétaire, factures comprises par mois, prix des options (établissement en plus, compte en plus, facture en plus dans le nombre choisi, facture au-delà), fonctions, dates d'effet ; une nouvelle formule datée pour tout nouveau prix, toute option, toute fonction et tout compte ou toute facture compris en moins, jamais une ligne modifiée ; les quatre formules du 19/12/2026 entrent par une migration de données depuis un fichier daté du dépôt, jamais par un semis (protocole, point 6) ; une formule propre à une société (devis de 500 factures ou plus) en est une ligne liée à cette société, écrite par L83 et L84 ;
  - l'énumération fermée `FonctionDeFormule` : chaque fonction rangée dans l'Essentielle, l'Étendue ou la Complète y a son code ; chaque lot qui code une de ces fonctions y branche sa garde, ce qui vaut dans chaque lot ; une fonction qu'aucune ligne ne range est dans chaque formule et n'a pas de garde ;
  - `formules_societe`, la formule de la société, datée (formule, paiement, nombre de factures choisi, options), une seule en vigueur chaque jour, au calendrier du siège, que la base garantit (contrainte d'exclusion sur la période) ; écrite par L09 à l'inscription (la Simple, « Chaque mois » et 20 factures d'office ; la Complète pour une société invitée par son cabinet), changée ensuite par L83 seul ;
  - la lecture `FormuleEnVigueur` (société, jour), une requête par demande ; la garde des routes, la vérification de chaque action dans sa transaction, avant toute écriture, et celle de chaque tâche en file, qui s'arrête sans rien envoyer hors formule ; le refus sans rien écrire, avec le même message que la page ;
  - les menus et la palette d'un établissement et de l'espace de la société filtrés par la formule, comme ils le sont par les activités et les autorisations ; après une baisse, l'entrée qui a encore quelque chose à lire reste, en lecture seule, chaque lot disant ce que son entrée a à lire ;
  - la fonction `FormuleProposee` de l'écran de choix : la moins chère, parmi celle choisie et celles du dessus, qui a tout ce qui est coché ; à prix égal, la plus haute ;
  - l'espace du cabinet, dans chaque formule ; le lien avec un cabinet et l'expert-comptable déclaré, dans la Complète seule (gardes que L48 et L50 appellent).
- **Règles appliquées** : {{REGLES}}
- **Calculs** : formule proposée : « Ce qu'il vous faut » coche « TVA en temps réel » avec l'Essentielle choisie : l'Étendue (45 €) ; coche aussi « Comptabilité générale » : la Complète (79 €) ; rien de coché avec la Simple choisie : la Simple.
- **Tests** :
  - chaque fonction de chaque formule : permise dans la formule qui l'a et dans celles du dessus, refusée en dessous, pour la route, l'action et la tâche ; la page et le geste refusés disent le même message ;
  - limites : la formule qui change un jour donné, à 00:00 au calendrier du siège, la veille et le jour même ; une tâche mise en file avant une baisse, qui s'arrête après ; une entrée de menu gardée en lecture seule après une baisse, puis retirée quand elle n'a plus rien à lire ;
  - `formules_abonnement` en ajout seul : une ligne qui a servi refuse toute modification ;
  - isolation : la formule de la société A n'est jamais lue pour la société B ; un établissement de A lit la formule de A seule ;
  - concurrence (groupe `concurrence`) : une action et un changement de formule en même temps : l'action voit l'une ou l'autre formule, jamais une moitié ;
  - navigateur : les menus et la palette de chaque formule pour chaque sorte de compte ; la page de refus et son bouton.
- **Vérification de l'isolation** : `formules_abonnement`, table du site sans `societe_id` ni `etablissement_id`, reconnue comme telle, une formule propre à une société n'étant lue que pour elle, par un filtre explicite ; `formules_societe`, `BelongsToSociete`, ses clés composées ; `app:verifier-isolation` mis à jour.
- **Marques** : « Attend la réponse de l'éditeur : garde des formules avant l'accord sur Q24.4 et Q24.5 (écart 1 de 4.3) ». `abonnements.md` (décision de l'éditeur du 19/12/2026 citée avec S104) et la feuille de route (étape 12, S096, S253) font attendre le code de l'abonnement jusqu'à cet accord ; tant que l'éditeur n'a pas dit que la formule et sa garde n'en font pas partie, ce lot attend avec L83, chaque lot code sa fonction sans garde, et ce lot, quand il se code, pose la garde de chaque fonction déjà faite.
- **Fait** : CI verte.
<!-- FIN -->

<!-- LOT L91 -->
#### L91 · Tables de totaux et vérification de chaque nuit

- **But** : installer ce que toute table de totaux partage : sa forme, son écriture dans la transaction du geste, sa lecture par période, et la vérification d'intégrité de chaque nuit qui compare chaque total à ses documents et prévient l'éditeur d'un écart. Chaque table naît ensuite dans le lot de son premier écrivain, comme le dit la feuille de route (étape 6) : `totaux_achats_jour` et `totaux_stock_jour` (L17) ; `totaux_ventes_jour`, `totaux_ventes_taux_jour`, `totaux_produits_jour`, `totaux_clients_jour` et le compte des factures par jour (L21) ; `totaux_encaissements_jour`, `totaux_a_encaisser` et `totaux_avoirs_ouverts` (L22, L23) ; `totaux_a_payer` (L17) ; `totaux_ajustements_stock_jour` (L78) ; `totaux_depots_jour` (L44) ; `soldes_comptes_jour` et `lignes_a_lettrer` (L102) ; celles du cabinet (L48, L53) ; chacune s'inscrit au registre de ce lot.
- **Dépend de** : L02 (jour du calendrier de l'établissement), L03 (isolation), L05 (journal du système), L08 (alertes).
- **Entrée** : `vitesse-et-tables-de-totaux.md` ; feuille de route, étape 6 (tables et lots).
- **Code existant** : aucune ligne de `cahier/8-reprise-du-code-existant/` ne cite ce lot ; les graphiques existants, qui lisent les documents, se refont en L29 et L36 sur ces tables.
- **Écrans** : aucun ; l'écart d'une nuit s'écrit dans les journaux du système que lit l'espace de l'éditeur (L84).
- **Ce que le lot écrit** :
  - le contrat `TableDeTotaux` (table d'établissement, `BelongsToEtablissement`, clés composées, une ligne par jour et par clé de ce que la table sépare ; ou table de la société pour les exceptions que nomme la règle) et son écriture par la base dans la transaction du geste (`INSERT … ON CONFLICT … DO UPDATE` qui ajoute), depuis les montants enregistrés, en centimes, sans jamais recalculer une TVA ; aucune ligne écrite par un écran ;
  - la lecture d'une période qui additionne les jours (semaine, mois, année, exercice) ; une période déclarée reprend sa CA3 ;
  - le registre `RegistreDesTotaux`, où chaque table dit ses documents sources et la requête qui la recompte ;
  - la commande `app:verifier-totaux`, planifiée chaque nuit hors de 2 h à 3 h, heure de Paris, qui travaille un établissement à la fois, filtrée par établissement (et par société pour les tables de la société), recompte chaque total des jours changés depuis la nuit d'avant et le compare ; un écart s'écrit au journal du système et prévient l'éditeur, sans jamais corriger le total en silence ;
  - `app:verifier-isolation` reconnaît chaque table du registre.
- **Règles appliquées** : {{REGLES}}
- **Tests** :
  - une table d'essai du dossier des tests, inscrite au registre : l'écriture dans la transaction du geste, l'annulation de la transaction qui n'écrit rien, deux gestes du même jour qui s'additionnent ;
  - la vérification : aucun écart, puis un total changé à la main (hors de PILIQI) trouvé et signalé, l'établissement voisin non signalé ;
  - limites : un geste à 23:59 et à 00:00 au calendrier de l'établissement (deux jours) ; un établissement des Antilles le soir, compté à son jour ;
  - isolation : la vérification d'un établissement ne lit aucune ligne d'un autre, ni d'une autre société ;
  - concurrence (groupe `concurrence`) : deux gestes du même jour et de la même clé en même temps : le total est la somme des deux.
- **Vérification de l'isolation** : le contrat des tables de totaux, leurs clés composées ; la commande de chaque nuit, filtrée par établissement et par société ; `app:verifier-isolation` mis à jour.
- **Fait** : CI verte.
<!-- FIN -->

<!-- LOT L92 -->
#### L92 · Compteurs des listes

- **But** : les compteurs de chaque liste : les tuiles au-dessus d'une liste, qui suivent sa période et jamais sa recherche ni ses filtres ; l'onglet actif, le pied (« de 1 à 25 sur N ») et le total de la liste, qui comptent toutes ses lignes filtrées de la période, comptés par la base sur ses index (`ecrans.md`, « Compteurs d'une liste »).
- **Dépend de** : L06 (listes de la coquille), L91.
- **Entrée** : la décision de Claude, option recommandée, du 19/12/2026 (`ecrans.md`) ; S92 (« Des compteurs dans les listes », partie 5), qui marquait L13 et vient ici.
- **Code existant** : aucune ligne de `cahier/8-reprise-du-code-existant/` ne cite ce lot.
- **Écrans** : les tuiles et le pied des listes de la maquette (listes de l'établissement, de l'espace de la société et du cabinet) ; il les code sur les listes qui existent à cette étape (comptes, établissements, journal d'audit 102) ; chaque lot suivant met le même composant à chacune de ses listes, ce qui vaut dans chaque lot.
- **Ce que le lot écrit** :
  - le composant de liste qui porte les tuiles, l'onglet actif, le pied et le total ; une tuile n'est marquée choisie que si rien d'autre ne filtre la liste ;
  - le compte par la base, une requête par compteur sur les index de la liste, jamais en chargeant ses lignes ; le changement de page, de tri, de filtre ou de recherche, qui redemande la page au serveur sans rien enregistrer ;
  - la règle de revue de chaque lot suivant : « chaque liste a ses compteurs, ses index et leur test ».
- **Règles appliquées** : {{REGLES}}
- **Tests** : la tuile ne change pas quand on cherche ou filtre ; l'onglet et le pied changent ; une période vide (zéro partout) ; 25, 26 et 50 lignes (une, deux pages ; 50 au plus par page) ; une ligne d'un autre établissement ou d'une autre société jamais comptée ; navigateur : chaque geste des listes de L04, L11 et L12 et du journal d'audit, aucun appel au serveur pour un geste qui ne change que l'affichage.
- **Vérification de l'isolation** : les requêtes des compteurs passent par les scopes de la liste ; aucune ne les contourne.
- **Fait** : CI verte.
<!-- FIN -->

<!-- LOT L93 -->
#### L93 · Commandes aux fournisseurs

- **But** : la commande au fournisseur d'un établissement « Revente d'articles » (QL4) : brouillon, envoi numéroté, PDF, e-mail, états selon les quantités que reprennent les achats validés, « Reprendre une commande » dans une facture d'achat et, dans les formules qui l'ont, « Proposer depuis le stock bas ».
- **Dépend de** : L14 (fournisseurs de la société), L17 (achats, produits, stock), L19, L21 (`totaux_produits_jour`), L27 (envoi par e-mail), L90 (formule).
- **Entrée** : `achats-et-stock.md`, « Commande au fournisseur » ; ses tables, que `cahier/2` ne décrit pas : `commandes_fournisseur` et `lignes_commande_fournisseur`, données de l'établissement, le fournisseur visé par (societe_id, fournisseur_id), chaque produit par (etablissement_id, produit_id), chaque ligne d'achat qui la reprend par (etablissement_id, ligne_commande_id) ; la série « BC » de l'établissement et de l'année.
- **Code existant** : aucune ligne de `cahier/8-reprise-du-code-existant/` ne cite ce lot ; le champ du n° du bon de commande d'un achat vient de L79.
- **Écrans** : N5.11 « Commandes », onglet de « Factures d'achat » ; N5.12 « Nouvelle commande » ; N5.13 « Proposer depuis le stock bas » ; N5.14 « Commande » (fiche, envoi, PDF) ; N5.15 « Reprendre une commande » (étude des logiciels comparables, QL4, `images-module-05/`).
- **Ce que le lot écrit** :
  - la commande, préparée par qui peut créer une facture d'achat : fournisseur de la société, lignes de produits ou libres, quantités entières, PU HT indicatif ; brouillon, envoyée, reçue en partie, reçue, annulée ; ni stock, ni TVA, ni écriture, ni total ;
  - l'envoi, refusé pour un fournisseur archivé, qui donne le numéro de la série « BC » sous le verrou de la série, garde le PDF dix ans et part par e-mail (plafonds de L08), sous son jeton ;
  - « Reprendre une commande » : une nouvelle facture d'achat remplie de ses lignes non reçues, le numéro recopié dans le champ du bon de commande ; l'état suit les quantités des achats validés, jamais celles d'un brouillon ;
  - « Proposer depuis le stock bas » (Étendue et Complète) : pour chaque produit suivi, ni archivé ni d'occasion, dont ce fournisseur est celui du dernier achat validé, ventes des 28 jours qui finissent la veille lues dans `totaux_produits_jour`, plus le seuil, moins le stock et les quantités commandées non reçues, si c'est positif.
- **Règles appliquées** : {{REGLES}}
- **Calculs** : ventes des 28 jours 26, seuil 3, stock 1, commandé non reçu 0 : 26 + 3 − 1 − 0 = 28 proposés ; commandé non reçu 30 : rien proposé.
- **Tests** : permis et refusés selon l'autorisation et l'activité « Revente d'articles » ; fournisseur archivé refusé à l'envoi ; numéro continu, sans trou, d'une année à la suivante (« BC » de l'année) ; reprise partielle puis complète (états) ; un brouillon d'achat qui ne change pas l'état ; la proposition à 27, 28 et 29 jours de ventes ; hors Étendue et Complète, « Proposer depuis le stock bas » refusé ; isolation : une commande d'un autre établissement ou d'une autre société introuvable par son uuid, un fournisseur d'une autre société refusé ; concurrence (groupe `concurrence`) : deux envois en même temps (un seul numéro par commande, deux commandes deux numéros) ; navigateur : chaque geste de N5.11 à N5.15.
- **Vérification de l'isolation** : `commandes_fournisseur`, `lignes_commande_fournisseur`, leurs clés composées vers l'établissement et vers le fournisseur de la société ; `app:verifier-isolation` mis à jour.
- **Fait** : CI verte.
<!-- FIN -->

<!-- LOT L94 -->
#### L94 · Éco-contribution et copie privée

- **But** : les montants « Éco-contribution DEEE (TTC, comprise dans le prix) » et « Copie privée (TTC, comprise dans le prix) » de la fiche d'un produit et d'un article fabriqué, recopiés par chaque ligne de vente et imprimés comme le disent les règles.
- **Dépend de** : L16 (calcul des ventes), L17 (fiches de produit), L21 (documents de vente), L24 (caisse).
- **Entrée** : `catalogue.md`, « La fiche d'un produit et d'un article fabriqué porte « Éco-contribution DEEE » » ; ce que `prix-et-tva.md` et `documents-de-vente.md` disent de ces montants ; les colonnes de la fiche et des lignes, que `cahier/2` ne décrit pas.
- **Code existant** : aucune ligne de `cahier/8-reprise-du-code-existant/` ne cite ce lot.
- **Écrans** : la fiche du produit (E5.2) et les lignes des documents de vente qui portent ces montants, dans les études des parties 5 et 6.
- **Ce que le lot écrit** : les deux montants unitaires de la fiche, vides par défaut, modifiables par qui modifie la fiche, chaque changement au journal d'audit ; aucune éco-contribution sur un objet d'occasion ; leur copie figée par chaque ligne de vente à l'émission ; leur mention sur le ticket, la facture, l'avoir et le devis ; aucun champ pour l'éco-contribution de l'ameublement.
- **Règles appliquées** : {{REGLES}}
- **Calculs** : les montants sont compris dans le prix TTC, jamais ajoutés : une ligne de 3 téléphones à 199,00 € TTC avec 0,30 € d'éco-contribution imprime « dont éco-contribution 0,90 € » (3 × 0,30), le TTC restant 597,00 € ; la TVA se calcule sur le prix, une seule fois, ligne par ligne.
- **Tests** : montant vide, nul, positif ; objet d'occasion sans le champ ; un changement de la fiche après une vente qui ne change pas la ligne émise ; un retour partiel qui reprend la part de la ligne ; isolation : la fiche d'un autre établissement introuvable ; navigateur : chaque geste ajouté à la fiche et à la caisse.
- **Vérification de l'isolation** : les colonnes ajoutées, dans des tables déjà contrôlées ; `app:verifier-isolation` inchangé sauf ses colonnes.
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.
<!-- FIN -->

<!-- LOT L95 -->
#### L95 · Garantie légale de conformité sur le ticket

- **But** : la case « Garantie légale de conformité à mentionner » de la fiche d'un produit et d'un article fabriqué, objet d'occasion compris, recopiée par chaque ligne de vente, figée à l'émission, et son effet sur le ticket et la facture (code de la consommation, D. 211-6).
- **Dépend de** : L17, L20 (contenu signé du ticket), L21, L24.
- **Entrée** : `catalogue.md`, « La fiche d'un produit et d'un article fabriqué, objet d'occasion compris, porte la case « Garantie légale de conformité à mentionner » » ; ce qu'en disent `documents-de-vente.md` et `caisse-et-clotures.md`.
- **Code existant** : aucune ligne de `cahier/8-reprise-du-code-existant/` ne cite ce lot.
- **Écrans** : E6.1 « Caisse », garantie légale (`E6.1-caisse-garantie-legale`) ; E6.3 fiche de la facture (`E6.3-fiche-garantie-legale`) (`images-module-06/`).
- **Ce que le lot écrit** : la case, décochée par défaut, et sa bulle qui nomme les biens de la liste de la loi ; sa copie figée par chaque ligne ; la mention imprimée sur le ticket et la facture qui portent au moins une telle ligne, dans le contenu signé du ticket.
- **Règles appliquées** : {{REGLES}}
- **Tests** : case cochée, décochée ; une ligne cochée parmi d'autres ; la case changée après l'émission sans effet sur le document émis ; duplicata identique ; isolation ; navigateur : chaque geste ajouté.
- **Vérification de l'isolation** : colonnes ajoutées dans des tables déjà contrôlées.
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.
<!-- FIN -->

<!-- LOT L96 -->
#### L96 · Déclinaisons par modèle et remise de fidélité

- **But** : les déclinaisons d'un modèle (taille et couleur, QL2) et la remise de fidélité (QL8).
- **Dépend de** : L17, L19 (inventaire d'ouverture), L21 (`totaux_clients_jour`), L24 (caisse), L90 (formule).
- **Entrée** : `catalogue.md`, « Déclinaisons » et « Remise de fidélité » ; les tables `modeles_produits` (donnée de l'établissement, nom unique dans l'établissement sans tenir compte de la casse ni des accents) et le réglage daté de la remise de fidélité, en ajout seul, que `cahier/2` ne décrit pas.
- **Code existant** : aucune ligne de `cahier/8-reprise-du-code-existant/` ne cite ce lot.
- **Écrans** : N19.11 « Produits » groupés par modèle, N19.12 « Modèle », N19.13 saisie en grille dans « Nouvelle facture d'achat », N19.14 choix de la déclinaison à la caisse (QL2, `images-module-19/`) ; N6.16 « Remise de fidélité proposée » à la caisse (QL8, `images-module-06/`) ; les pages existantes à changer de la liste QL (`logiciels-comparables/regles/ecrans.md`, partie B).
- **Ce que le lot écrit** :
  - le modèle, qui regroupe les fiches qui ne diffèrent que par leur taille et leur couleur, une fiche par taille et couleur ; chaque déclinaison reste une fiche entière ; le modèle, sans prix, ni stock, ni TVA, archivé et jamais supprimé ; la liste groupée, la recherche, la grille (taille × couleur) d'une facture d'achat, d'un inventaire d'ouverture et d'une fiche de comptage (L78 l'y ajoute), les étiquettes, le choix à la caisse ; une déclinaison suivie ne naît que d'un achat validé, d'un inventaire d'ouverture ou du livre de police ;
  - la remise de fidélité (Étendue et Complète) : seuil HT et pourcentage, réglage daté de l'établissement ; cumul HT net des avoirs du client identifié, lu dans `totaux_clients_jour` depuis le lendemain de sa dernière vente remisée, à défaut depuis la date d'effet ; la proposition à la caisse et à la nouvelle facture, appliquée d'un geste par qui a l'autorisation des remises ; la marque « Fidélité » ; l'avertissement du seuil de revente à perte et le rappel du prix du livre ; rien sur la fiche du client.
- **Règles appliquées** : {{REGLES}}
- **Calculs** : seuil 500,00 € HT, 5 % ; cumul 512,50 € HT depuis le 01/11 : la remise est proposée ; sur un total de 84,00 € TTC, la remise de 5 % se répartit sur les lignes et se calcule une seule fois, ligne par ligne (`prix-et-tva.md`) ; cumul 499,99 € : rien proposé.
- **Tests** : nom de modèle en double, à la casse et aux accents près, refusé ; deux fiches de même taille et couleur dans un modèle refusées ; modèle archivé ; grille partiellement remplie ; seuil atteint exactement, à un centime près de part et d'autre ; un avoir qui fait redescendre le cumul ; un compte sans l'autorisation des remises qui ne voit pas le bouton ; hors Étendue et Complète, la remise refusée ; isolation : un modèle ou un réglage d'un autre établissement introuvable ; concurrence (groupe `concurrence`) : deux ventes du même client en même temps, une seule remise proposée sur la base du cumul lu ; navigateur : chaque geste de N19.11 à N19.14 et de N6.16.
- **Vérification de l'isolation** : `modeles_produits` et le réglage de la remise, leurs clés composées ; `app:verifier-isolation` mis à jour.
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.
<!-- FIN -->

<!-- LOT L97 -->
#### L97 · Devis signé hors de l'établissement et rétractation

- **But** : le devis signé hors de l'établissement à un particulier (code de la consommation, L. 221-1 et suivants) : son formulaire de rétractation, la rétractation reçue en ligne ou notée, le délai de sept jours avant tout paiement et l'intervention urgente ; la rétractation d'un devis accepté et ses suites sur la facture et l'avoir.
- **Dépend de** : L22 (paiements), L23 (avoirs), L25 (devis), L27 (envois).
- **Entrée** : `devis.md`, « Devis signé hors de l'établissement » ; `activites-et-limites.md` (signature électronique qualifiée, autres exceptions aux sept jours : limites connues, non codées) ; ce que `paiements-et-avoirs.md` dit du paiement avant sept jours.
- **Code existant** : ce que L25 a repris du devis existant ; aucune autre ligne de `cahier/8-reprise-du-code-existant/` ne cite ce lot.
- **Écrans** : E7.1 (`E7.1-devis-etat-retracte`, `E7.1-devis-filtres-retracte-et-hors-etablissement`), E7.2 (`E7.2-devis-noter-une-retractation`, `E7.2-devis-retractation-en-ligne-recue`, `E7.2-fiche-devis-accepte-retractation`, `E7.2-fiche-devis-retracte`), E7.3 (`E7.3-creer-devis-signe-hors-de-l-etablissement`, `E7.3-creer-devis-intervention-urgente`, `E7.3-creer-devis-pas-de-droit-de-retractation`), E7.6 (`E7.6-facture-encaisser-refuse-sept-jours`, `E7.6-facture-encaisser-intervention-urgente`, `E7.6-fiche-facture-devis-signe-hors-etablissement`), E7.7 (`E7.7-fiche-avoir-retractation`) (`images-module-07/`).
- **Ce que le lot écrit** : la case « Signé hors de l'établissement » d'un devis à un particulier, figée à l'émission, et ses mentions ; le formulaire de rétractation joint ; la rétractation reçue par le lien du devis ou notée par l'établissement, datée, au journal d'audit ; l'état « Rétracté » ; le refus de tout encaissement avant le huitième jour, sauf la case « Intervention urgente demandée par le client », avec le message de la règle ; la suite d'une rétractation sur une facture déjà émise (avoir, remboursement noté) ; L82 reprend la même règle pour le lien de paiement.
- **Règles appliquées** : {{REGLES}}
- **Calculs** : devis signé le 03/12 : aucun paiement jusqu'à la fin du septième jour qui suit la signature, le 10/12, au calendrier de l'établissement ; permis le 11/12 ; délai de rétractation : quatorze jours après l'acceptation ou, pour un bien, après la date de livraison de la facture née du devis, reporté au jour ouvrable suivant du territoire (L. 221-18 et L. 221-19).
- **Tests** : à un professionnel, aucune de ces règles ; le septième jour refusé, le huitième permis, à 23:59 et à 00:00 ; intervention urgente permise dès l'émission ; rétractation le dernier jour du délai acceptée, le lendemain refusée, et un dernier jour qui tombe un dimanche ou un jour férié du territoire reporté ; rétractation d'un devis déjà transformé ; isolation : le lien d'un devis d'un autre établissement rend la même page introuvable ; concurrence (groupe `concurrence`) : rétractation en ligne et encaissement en même temps ; navigateur : chaque geste des écrans cités.
- **Vérification de l'isolation** : colonnes et lignes ajoutées aux tables du devis ; `app:verifier-isolation` mis à jour.
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.
<!-- FIN -->

<!-- LOT L98 -->
#### L98 · Factures répétées et bon de livraison

- **But** : le modèle répété qui prépare, à chaque date prévue, le brouillon d'une facture qui revient, que l'établissement relit puis émet (QL1) ; le bon de livraison imprimé depuis une facture émise ou un devis accepté (QL7).
- **Dépend de** : L21 (factures), L25 (devis), L27 (envois), L13 (clients).
- **Entrée** : `documents-de-vente.md`, « Factures répétées » et « Bon de livraison » ; les tables du modèle répété et de ses lignes, données de l'établissement, que `cahier/2` ne décrit pas.
- **Code existant** : aucune ligne de `cahier/8-reprise-du-code-existant/` ne cite ce lot.
- **Écrans** : N6.13 « Modèles répétés », onglet de « Factures » ; N6.14 « Modèle répété » ; N6.15 « À émettre » (QL1, `images-module-06/`) ; N7.12 « Imprimer un bon de livraison » ; N7.13 « Bon de livraison » imprimé (QL7, `images-module-07/`) ; SP15 « Aide · Émettre les factures répétées » (L108).
- **Ce que le lot écrit** :
  - le modèle répété (client identifié, jamais le client comptoir ; lignes ; rythme ; prochaine date), la tâche du calendrier de l'établissement qui prépare le brouillon à sa date, au nom de l'auteur du modèle, calculé une seule fois à son émission ; la liste « À émettre » ; aucune facture émise d'elle-même ; la période échue qui finit la veille de sa date prévue ;
  - le bon de livraison imprimé par le navigateur, sans appel au serveur : établissement, client et adresse, numéro et date du document d'origine, lignes de biens et quantités sans prix, chaque quantité modifiable jusqu'à celle du document ; ni numéro, ni valeur de facture, rien de gardé.
- **Règles appliquées** : {{REGLES}}
- **Calculs** : modèle mensuel au 03 : brouillon le 03/12 pour la période du 03/12 au 02/01 ; le brouillon se calcule à son émission, aux taux en vigueur ce jour-là.
- **Tests** : rythme mensuel le 31 (mois de 30 et de 28 jours) ; brouillon jamais émis seul ; client archivé ; modèle d'un autre établissement introuvable ; bon de livraison depuis une facture sans bien (bouton absent), quantité au-delà refusée à l'écran ; aucun appel au serveur à l'impression ; concurrence (groupe `concurrence`) : la tâche lancée deux fois le même jour ne prépare qu'un brouillon ; navigateur : chaque geste de N6.13 à N6.15, N7.12 et N7.13.
- **Vérification de l'isolation** : les tables du modèle répété, leurs clés composées (client de l'établissement) ; la tâche filtrée par établissement ; `app:verifier-isolation` mis à jour.
- **Fait** : CI verte.
<!-- FIN -->

<!-- LOT L99 -->
#### L99 · Réservation non honorée

- **But** : « Facturer la réservation non honorée » dans un établissement « Hébergement » ou « Restauration » : la somme gardée quand le client ne vient pas ou annule hors délai est le prix de la prestation réservée, jamais une indemnité (BOI-TVA-BASE-10-10-50, § 260).
- **Dépend de** : L21, L22 (acomptes), L25 (devis), L30 (Restauration), L31 (Hébergement).
- **Entrée** : `hebergement-chantiers-location.md`, « Réservation non honorée » et ses points.
- **Code existant** : aucune ligne de `cahier/8-reprise-du-code-existant/` ne cite ce lot.
- **Écrans** : E8.3 « Facture », réservation non honorée (`E8.3-facture-reservation-non-honoree`, `images-module-08/`).
- **Ce que le lot écrit** : le geste depuis un devis, un acompte ou sans eux, qui émet une facture de la prestation réservée ; les acomptes qui s'y déduisent comme sur toute facture finale, l'acompte en trop qui donne un avoir d'acompte ; aucune ligne « Taxe de séjour », aucun séjour à l'état ; aucune arrhes.
- **Règles appliquées** : {{REGLES}}
- **Calculs** : nuitée réservée 120,00 € TTC à 10 %, acompte de 50,00 € : facture de 120,00 € TTC (TVA 10,91 €), reste dû 70,00 € ; acompte de 150,00 € : avoir d'acompte de 30,00 €.
- **Tests** : permis dans « Hébergement » et « Restauration », refusé ailleurs ; avec et sans devis et acompte ; aucune taxe de séjour ; isolation ; concurrence (groupe `concurrence`) : deux clics « Facturer » en même temps, une seule facture ; navigateur : chaque geste.
- **Vérification de l'isolation** : aucune table nouvelle ; les documents émis, dans leurs tables contrôlées.
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.
<!-- FIN -->

<!-- LOT L100 -->
#### L100 · Barème kilométrique et notes de frais

- **But** : les notes de frais que dépose un compte de la société (« Mes notes de frais ») et les indemnités kilométriques d'un véhicule personnel (QL6), au barème kilométrique daté.
- **Dépend de** : L04 (autorisation « Charges : déposer mes notes de frais »), L08 (fichiers reçus : carte grise), L34 (charges et leur circuit), L90 (formule).
- **Entrée** : `charges-et-tva.md`, « Indemnités kilométriques » et « Circuit d'une charge » ; le barème kilométrique, table du site par date de publication et par année de revenus (`outillage.md`, « Référentiels du site ») ; les tables des véhicules et des trajets, que `cahier/2` ne décrit pas ; S82 (partie 5), qui marquait L34 et vient ici.
- **Code existant** : aucune ligne de `cahier/8-reprise-du-code-existant/` ne cite ce lot.
- **Écrans** : N10.4 « Mes notes de frais » (étude de la partie 10) ; N10.8 « Ajouter un trajet », N10.9 « Mes véhicules », N10.10 « État annuel des trajets », N10.11 « Trajet » dans « Charges » (QL6, `images-module-10/`).
- **Ce que le lot écrit** : « Mes notes de frais » du compte, dans l'établissement et dans l'espace de la société ; le dépôt d'une note de frais comme une charge « À valider » ; les véhicules du compte (carte grise reçue comme tout fichier reçu) ; le trajet, sa charge « Indemnités kilométriques », sans TVA, au barème de l'année ; l'état annuel des trajets ; le barème, table du site, entré par une migration de données depuis un fichier daté du dépôt.
- **Règles appliquées** : {{REGLES}}
- **Calculs** : montant d'un trajet, calculé une seule fois, à sa validation : B(cumul après le trajet) − B(cumul avant), au dernier barème publié à la date du trajet, chaque B arrondi au centime le plus proche ; le cumul compte les kilomètres de l'année civile du compte pour cette immatriculation, ceux saisis hors de PILIQI compris ; B majoré de 20 % avant l'arrondi pour un véhicule 100 % électrique ; 5 CV thermique, 4 800 km déjà indemnisés, trajet de 320 km : 3 222,84 € − 3 052,80 € = 170,04 €.
- **Tests** : passage d'une tranche à la suivante au kilomètre près ; véhicule électrique ; changement de barème au 1er janvier et barème publié en cours d'année ; carte grise refusée (fichier non conforme) ; compte sans l'autorisation ; hors Étendue et Complète, refusé ; isolation : le trajet d'un compte jamais lu par un autre compte qui n'a pas « Charges » ; concurrence (groupe `concurrence`) : deux trajets du même compte en même temps, somme juste ; navigateur : chaque geste de N10.4 et N10.8 à N10.11.
- **Vérification de l'isolation** : véhicules et trajets, données de la société liées au compte ; le barème, table du site ; `app:verifier-isolation` mis à jour.
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.
<!-- FIN -->

<!-- LOT L101 -->
#### L101 · Rapports exportables

- **But** : « Voir les chiffres » de chaque graphique, exporté en CSV et en XLSX, avec les mêmes colonnes, la même période et les mêmes établissements, pour qui voit le graphique, par le serveur, avec l'outil des exports (L05), qui relit les mêmes tables de totaux et inscrit l'export au journal d'audit dans la même requête ; aucun autre rapport (`tableau-de-bord.md`, « Rapports exportables »).
- **Dépend de** : L05 (outil des exports), L29 et L36 (graphiques), L91.
- **Entrée** : S260 (question posée à l'éditeur : fichier fait par le serveur) ; S112 (« Des exports XLSX », partie 5), qui marquait L36 et L59 et vient ici pour la société.
- **Code existant** : aucune ligne de `cahier/8-reprise-du-code-existant/` ne cite ce lot.
- **Écrans** : « Voir les chiffres » des graphiques de E11.1 (tableau de bord de l'établissement) et de 075 (accueil de la société).
- **Ce que le lot écrit** : l'export de chaque graphique, ses colonnes, son nom de fichier, la neutralisation des formules (apostrophe), l'inscription au journal d'audit de la société dont il sort les données ; aucun rapport construit à la demande.
- **Règles appliquées** : {{REGLES}}
- **Tests** : chaque graphique, CSV et XLSX ; les chiffres exportés égaux à ceux de l'écran ; une cellule qui commence par « = » neutralisée ; qui ne voit pas le graphique ne l'exporte pas ; isolation : l'export d'un administrateur d'une sélection n'additionne que ses établissements ; navigateur : chaque bouton d'export.
- **Vérification de l'isolation** : aucune table nouvelle ; les lectures des tables de totaux, filtrées comme l'écran.
- **Fait** : CI verte.
<!-- FIN -->

<!-- LOT L102 -->
#### L102 · Comptabilité générale de la société

- **But** : la comptabilité générale de chaque société dans la Complète (étape 5) : la tenue de chaque exercice (« Tenue dans PILIQI », « Tenue par mon cabinet », « Tenue hors de PILIQI ») et qui la tient, les écritures saisies, les mois figés, le grand livre, la balance, le lettrage, la documentation, sur les écritures générées de L37.
- **Dépend de** : L37 (écritures générées, plan de comptes, FEC), L48 et L49 (cabinet lié, ce qu'il voit), L50 (expert-comptable déclaré), L90 (Complète), L91 (`soldes_comptes_jour`, `lignes_a_lettrer`).
- **Entrée** : `comptabilite.md` ; l'étude de la partie 11 et les propositions qu'elle relit (`nouveau-piliqi.md`) ; les tables que `cahier/2` ne décrit pas encore : écritures saisies, lignes, mois figés, `soldes_comptes_jour`, `lignes_a_lettrer` (table de la société), lettrages en ajout seul.
- **Code existant** : aucune ligne de `cahier/8-reprise-du-code-existant/` ne cite ce lot.
- **Écrans** : N11.1 « Tenue de l'exercice », N11.2 « Écritures », N11.3 « Saisir une écriture », N11.4 « Grand livre », N11.5 « Balance », N11.6 « Lettrage » (étude de la partie 11, `images-module-11/`) ; E11.6 (comptabilité tenue dans ou hors de PILIQI) ; C11.1 (grand livre de l'expert-comptable déclaré).
- **Ce que le lot écrit** : le choix de la tenue par le propriétaire et qui tient la comptabilité ; la saisie d'une écriture équilibrée, ses pièces, sa validation ; le figement d'un mois pour toujours ; le grand livre et la balance lus de `soldes_comptes_jour` ; le lettrage en ajout seul, son annulation par une ligne opposée ; la documentation de la comptabilité ; la même fonction que la comptabilité d'un dossier du cabinet (L53, L55), un seul code.
- **Règles appliquées** : {{REGLES}}
- **Calculs** : une écriture se refuse déséquilibrée au centime ; la balance égale la somme des soldes du grand livre ; un lettrage n'équilibre que des lignes de même compte dont la somme est nulle.
- **Tests** : chaque tenue et chaque passage de l'une à l'autre ; qui tient la comptabilité permis, les autres refusés ; mois figé : toute écriture de ce mois refusée ; lettrage partiel, total, annulé ; hors Complète, refusé ; isolation : aucune écriture d'une autre société ; un administrateur d'une sélection ; concurrence (groupe `concurrence`) : deux saisies et un figement en même temps ; navigateur : chaque geste de N11.1 à N11.6.
- **Vérification de l'isolation** : chaque nouvelle table, `BelongsToSociete` (ou de l'établissement pour les écritures d'un établissement), ses clés composées ; `app:verifier-isolation` mis à jour.
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.
<!-- FIN -->

<!-- LOT L103 -->
#### L103 · Banque de la société et rapprochement des achats et de la banque

- **But** : la banque de la société par l'import de ses relevés seulement (CAMT.053, OFX, CFONB 120, CSV), sans agrégateur ; l'affectation de chaque opération, proposée contre une facture, une charge, une CA3, une facture d'achat et son restant à payer (QL3) et un versement de Stripe (L82) ; le compte d'attente `4711`, l'état de rapprochement ; le solde de la banque et l'onglet « Semaines à venir » de la « Trésorerie ».
- **Dépend de** : L17 (factures d'achat, échéance et paiement, `totaux_a_payer`), L22, L34, L35, L36 (« Trésorerie »), L102.
- **Entrée** : `comptabilite-cloture-banque-et-tresorerie.md`, « Banque » et « Trésorerie, impôts et taxes » ; la partie 11 de `cahier/2` (`comptes_bancaires_societe`, `operations_bancaires`) ; `connexions_bancaires` ne se crée pas : la banque entre par l'import, sans aucun service extérieur ni clé de banque, et l'agrégateur bancaire, service encore ouvert (Q23.6), reste hors de PILIQI tant que l'éditeur ne l'a pas accepté (`outillage.md`).
- **Code existant** : aucune ligne de `cahier/8-reprise-du-code-existant/` ne cite ce lot.
- **Écrans** : N10.5 « Banque de la société » ; N11.7 « Affecter une opération » ; N10.7 « Trésorerie », onglet « Semaines à venir » ; N5.10 « Noter le paiement » d'un achat (QL3) ; E23.7 et R23.2 (versement du prestataire, avec L82).
- **Ce que le lot écrit** : les comptes bancaires de la société ; l'import d'un relevé, contrôlé comme tout fichier reçu, sans doublon d'opération ; les propositions d'affectation et l'affectation en plusieurs parts dont la somme égale l'opération ; `4711` et son « À faire » ; l'état de rapprochement ; le solde lu des relevés et les treize semaines à venir, lues dans `totaux_a_encaisser` et `totaux_a_payer`.
- **Règles appliquées** : {{REGLES}}
- **Calculs** : une opération de 1 200,00 € affectée à deux factures (800,00 € et 400,00 €) ; un écart non affecté reste en `4711` ; le solde de la semaine = solde de départ + entrées − sorties.
- **Tests** : chaque format de relevé ; un relevé importé deux fois sans doublon ; une opération en plusieurs parts, au centime ; une proposition refusée puis une autre ; sans relevé, aucune courbe ; isolation : un relevé d'une autre société jamais lu ; une opération ne s'affecte qu'à un document des établissements de la portée ; concurrence (groupe `concurrence`) : deux affectations de la même opération en même temps ; navigateur : chaque geste de N10.5, N11.7, N10.7 et N5.10.
- **Vérification de l'isolation** : `comptes_bancaires_societe`, `operations_bancaires`, leurs clés composées ; `app:verifier-isolation` mis à jour.
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.
<!-- FIN -->

<!-- LOT L104 -->
#### L104 · Clôture, inventaire et comptes annuels de la société

- **But** : la fin de l'exercice de la société dans la Complète : travaux d'inventaire, immobilisations et amortissements, contrôles, clôture et à-nouveaux, comptes annuels et liasse fiscale, bilan d'ouverture, FEC d'un exercice clos et son contrôle.
- **Dépend de** : L17 (valeur du stock au grand livre du stock), L26 (clôture de l'exercice de la caisse), L37, L102, L103.
- **Entrée** : `comptabilite-cloture-banque-et-tresorerie.md` ; « Comptes annuels » de `comptabilite.md` ; S089 (`lois-a-relire.md`, seuils de la catégorie) ; le même code que les contrôles, la clôture et le FEC d'un dossier du cabinet (L63 à L65), qui viennent après : le lot écrit ce code commun, que ces lots reprennent.
- **Code existant** : aucune ligne de `cahier/8-reprise-du-code-existant/` ne cite ce lot.
- **Écrans** : N11.8 « Immobilisations », N11.9 « Travaux d'inventaire », N11.10 « Clôture de l'exercice », N11.11 « Comptes annuels et liasse », N11.12 « Fichier des écritures comptables », N11.14 « Bilan d'ouverture » (`images-module-11/`) ; N17.9 « Contrôles » (même page que celle du cabinet) ; C11.1 (FEC de l'expert-comptable déclaré).
- **Ce que le lot écrit** : les immobilisations et leur plan d'amortissement ; les travaux d'inventaire (charges et produits constatés d'avance, provisions, stock de clôture lu au grand livre du stock, auquel l'inventaire de comptage de L78 s'ajoutera plus tard) ; la page « Contrôles » ; la clôture d'un exercice, les à-nouveaux et la réouverture ; la catégorie proposée et les comptes annuels ; la liasse ; le bilan d'ouverture du premier exercice ; le FEC de l'exercice clos et son contrôle ; PILIQI ne dépose rien.
- **Règles appliquées** : {{REGLES}}
- **Calculs** : amortissement linéaire au prorata temporis en jours ; un bien de 3 600,00 € mis en service le 01/04 sur 3 ans : 900,00 € la première année d'un exercice civil (3 600 ÷ 3 × 270 ÷ 360, base 360 jours) ; les à-nouveaux reprennent les soldes des comptes de bilan, le résultat en `12`.
- **Tests** : clôture refusée avec un mois non figé ou un contrôle bloquant ; à-nouveaux égaux aux soldes ; réouverture ; FEC d'un exercice clos égal à la balance ; hors Complète, refusé ; isolation ; concurrence (groupe `concurrence`) : clôture et saisie en même temps ; navigateur : chaque geste de N11.8 à N11.12 et N11.14.
- **Vérification de l'isolation** : chaque nouvelle table et ses clés composées ; `app:verifier-isolation` mis à jour.
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.
<!-- FIN -->

<!-- LOT L105 -->
#### L105 · Régime micro et passage au réel

- **But** : la comptabilité d'une entreprise individuelle au régime micro (S067) : le livre des recettes et, s'il le doit, le registre des achats, dans chaque formule ; les cumuls du plafond et leurs alertes ; le passage au régime réel, sa date d'effet, le bilan d'ouverture du premier exercice ; le retour au micro.
- **Dépend de** : L10 (régime daté de la société), L21 et L22 (cumuls écrits dans la transaction du document ou de l'encaissement), L28 (livres téléchargés), L102, L104 (bilan d'ouverture).
- **Entrée** : `comptabilite.md`, « Régime micro et régime réel d'une entreprise individuelle » et ses points, presque tous « question posée à l'éditeur » (S067) ; S067 (`lois-a-relire.md`) ; la liste datée des seuils (`developpement.md`, « Seuils datés »).
- **Code existant** : aucune ligne de `cahier/8-reprise-du-code-existant/` ne cite ce lot.
- **Écrans** : N11.13 « Livre des recettes et registre des achats », C11.6 (micro-entrepreneur, livres seulement), N11.14 « Bilan d'ouverture » (`images-module-11/`) ; à dessiner : la sortie du micro (lot W7 de l'étude, en cours).
- **Ce que le lot écrit** : le livre des recettes et le registre des achats ; la lecture des cumuls que L21 et L22 écrivent depuis leur lot (table de totaux par établissement et par jour) ; le jugement de l'année (cumul de N-1 et de N-2 contre le plafond de N ; année de début ramenée à l'année) ; les alertes de l'« À faire », sans montant, sans rien bloquer ; l'enregistrement du régime réel daté, même passé ; « À venir » ; le bilan d'ouverture en brouillon ; hors Complète, le message de la règle ; le livre-journal des recettes et des dépenses (déclaration contrôlée) ; le retour au micro.
- **Règles appliquées** : {{REGLES}}
- **Calculs** : plafonds 2026 à 2028 : 203 100 €, 83 600 € (services), 15 000 € (meublés non classés), micro-BNC 83 600 € ; une année dépasse quand un cumul excède son plafond, égal restant dessous ; année de début : cumul × 365 > plafond × jours d'activité, en entiers ; 120 jours d'activité et 70 000 € de services : 70 000 × 365 = 25 550 000 > 83 600 × 120 = 10 032 000 : dépasse.
- **Tests** : cumul égal au plafond, un centime au-dessus ; deux années de suite ; année de début ; année bissextile comptée sur 365 ; alerte qui s'arrête à l'enregistrement du réel ou au motif écrit ; régime réel passé ; livres déjà téléchargés pour des jours au réel ; retour au micro ; isolation ; concurrence (groupe `concurrence`) : deux ventes en même temps, cumul juste ; navigateur : chaque geste de N11.13, N11.14 et de la sortie du micro.
- **Vérification de l'isolation** : la table des cumuls (née en L21), les réglages datés ; `app:verifier-isolation` mis à jour.
- **Marques** : « Attend l'écran de la maquette : sortie du micro (lot W7, en cours d'étude) ».
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.
<!-- FIN -->

<!-- LOT L106 -->
#### L106 · Registre des métaux précieux et fiche individuelle de police

- **But** : ce que les règles disent de ces deux registres, tenus hors de PILIQI (`activites-et-limites.md`, « Limites connues ») : leur mention à la case de l'activité et dans l'aide ; aucun registre ne se tient dans PILIQI.
- **Dépend de** : L11 (activités), L31 (Hébergement), L42 (livre de police), L44.
- **Entrée** : `activites-et-limites.md`, la fiche individuelle de police des clients étrangers d'un établissement « Hébergement » et le registre de qui détient de l'or, de l'argent ou du platine dans un établissement « Objets d'occasion » ; si l'éditeur décide de les tenir dans PILIQI, une règle s'écrit d'abord, puis ce lot s'étend (incohérence 15 du compte rendu).
- **Code existant** : aucune ligne de `cahier/8-reprise-du-code-existant/` ne cite ce lot.
- **Écrans** : E8.8 (`E8.8-creation-limites-connues`) ; la case « Objets d'occasion » et l'aide du livre de police.
- **Ce que le lot écrit** : la mention à la case « Hébergement » et à la case « Objets d'occasion », et la page d'aide qui dit ce que la loi demande et que PILIQI ne le tient pas (L108 la publie).
- **Règles appliquées** : {{REGLES}}
- **Tests** : la mention montrée à la création et sur la case cochée, jamais ailleurs ; navigateur : la bulle et le lien d'aide.
- **Vérification de l'isolation** : aucune table.
- **Fait** : CI verte.
<!-- FIN -->

<!-- LOT L107 -->
#### L107 · Procédures à l'écran de l'éditeur

- **But** : les écrans des procédures exceptionnelles de l'éditeur, qui reprennent ses commandes `editeur:*` (sortis de L84) : clôture d'une inscription (refus ou type d'activité choisi par erreur), pièces, nouveaux courriers et traitement à la main d'un courrier non reçu, révocation d'une société qui a pris le SIREN d'un autre, libération d'un SIRET, vérification et refus de l'inscription d'un cabinet à l'Ordre, constat de sa radiation, examen et correction exceptionnelle d'un SIREN, changement légal de fin d'exercice, retrait d'un ticket Z non signé, registre des violations de l'éditeur, transmission d'une demande d'une personne, pièces d'une récupération ou d'un transfert forcé ; l'annulation d'une cession après la réponse à Q25.10.
- **Dépend de** : L84 (espace, opérateurs, gestes à deux, journal de l'éditeur) ; et de la réponse de l'éditeur sur Q25.7 comme L84 ; l'annulation d'une cession attend Q25.10, ouverte.
- **Entrée** : `administration-de-l-editeur.md`, « Procédures à l'écran » ; les seize commandes `editeur:*` et leurs actions, qui restent la source des règles de chaque procédure.
- **Code existant** : les commandes `editeur:*` (`app/Console/Commands/`), `ProcedureDeLEditeur`, `InterventionDeLEditeur` : l'écran appelle l'action, jamais une copie de ses contrôles ; les commandes restent pour le secours, derrière les mêmes comptes d'opérateurs.
- **Écrans** : N25.1 à N25.20 de l'étude de la partie 25 qui portent une procédure (`images-module-25/`, dont N25.10, N25.16, N25.17), E25.1 à E25.9 de leurs suites côté société.
- **Ce que le lot écrit** : un écran par procédure, chacun dans le contexte de la seule société et du seul établissement qu'il désigne par uuid ; le geste à deux là où la règle le demande ; chaque acte au journal de l'éditeur et au journal d'audit de la société, auteur « L'éditeur » ; une procédure qui touche deux sociétés donne à chacune son seul résultat.
- **Règles appliquées** : {{REGLES}}
- **Tests** : chaque procédure permise et refusée ; un geste à deux préparé et approuvé par le même opérateur, refusé ; isolation : une procédure sur A ne lit ni n'écrit rien de B ; concurrence (groupe `concurrence`) : la même procédure lancée deux fois ; navigateur : chaque geste de chaque écran de procédure.
- **Vérification de l'isolation** : les lectures de `administration-de-l-editeur.md` (« Lectures permises hors portée ») qu'il emploie, chacune filtrée et testée.
- **Marques** : « Attend l'accord de l'éditeur : outils extérieurs de l'espace de l'éditeur (Q25.7) ; annulation d'une cession (Q25.10) ».
- **Fait** : CI verte ; relecture par le relecteur sécurité de l'isolation.
<!-- FIN -->

<!-- LOT L108 -->
#### L108 · Pages d'aide et « Écrire à l'éditeur »

- **But** : l'aide de PILIQI, une page publique par geste, rangée comme les menus, servie par PILIQI, sans traceur, avec une recherche faite dans le navigateur ; la page « Aide et contact » ; « Écrire à l'éditeur » dans le menu du compte des trois espaces, qui ouvre la messagerie de l'appareil vers l'adresse de la page « Aide et contact ».
- **Dépend de** : L86 (tous les écrans finis : chaque geste a sa page), L06 (menu du compte).
- **Entrée** : `ecrans.md`, « Aide et contact » et « Écrire à l'éditeur » ; QL9 et QL10 de l'étude des logiciels comparables.
- **Code existant** : aucune ligne de `cahier/8-reprise-du-code-existant/` ne cite ce lot.
- **Écrans** : SP10 « Aide et contact », SP14 « Aide » (sommaire, recherche sans réponse, page introuvable), SP15 « Aide · Émettre les factures répétées » (`site-public/`) ; E25.5 « Aide et contact » (demande, formulaire) ; E26.1 et E26.2 (menu du compte).
- **Ce que le lot écrit** : les pages d'aide, une par geste, chacune « Texte à jour au … » ; leur sommaire et leur recherche dans le navigateur, sans appel au serveur ; « Aide et contact » ; « Écrire à l'éditeur » (lien `mailto:` dont le sujet ne porte que le nom de la société) ; un test qui vérifie que chaque geste de chaque écran a sa page d'aide.
- **Règles appliquées** : {{REGLES}}
- **Tests** : chaque page d'aide existe pour chaque geste de la liste des gestes ; recherche sans réponse ; aucune requête au serveur pour chercher ; aucun témoin posé ; « Écrire à l'éditeur » sans aucune donnée autre que le nom de la société ; navigateur : chaque geste de SP10, SP14, SP15 et du menu du compte.
- **Vérification de l'isolation** : aucune table ; les pages publiques ne lisent aucune donnée d'une société.
- **Fait** : CI verte.
<!-- FIN -->

<!-- LOT L109 -->
#### L109 · État du service, hébergement chez Scaleway et test de restauration trimestriel

- **But** : l'hébergement de production en France, chez Scaleway, région de Paris (fr-par) seule, sauvegardes chiffrées dans une autre zone de disponibilité ; une heure de données perdues au plus (RPO) et une reprise en quatre heures au plus (RTO) ; le test de restauration chaque trimestre ; la page publique de l'état du service, servie par une petite instance Scaleway à part, dans une autre zone, sans site tiers.
- **Dépend de** : L87 (configuration de production), L84 (incidents écrits depuis l'espace de l'éditeur, journal de l'éditeur).
- **Entrée** : `outillage.md`, « Avant la mise en production : hébergement en France, chez Scaleway » et « Reprise après une panne et état du service » ; S264 (question posée à l'éditeur) ; l'accord de l'éditeur sur le service payant (Scaleway, décision du 12/12/2026).
- **Code existant** : aucune ligne de `cahier/8-reprise-du-code-existant/` ne cite ce lot.
- **Écrans** : SP12 « État du service » (`site-public/`) ; l'écriture d'un incident dans l'espace de l'éditeur (à dessiner avec l'étude de la partie 25, si elle ne l'a pas).
- **Ce que le lot écrit** : la description de l'infrastructure dans le dépôt, sans secret ; les sauvegardes, leur chiffrement et leur rétention ; la procédure de restauration, écrite et jouée une fois avant la mise en production, puis chaque trimestre, chaque essai daté au journal de l'éditeur ; la page statique de l'état du service, son contrôle de chaque minute de l'adresse de santé de PILIQI, la disponibilité du jour, les incidents écrits par un opérateur ; aucune donnée d'une société sur la page.
- **Règles appliquées** : {{REGLES}}
- **Tests** : l'adresse de santé, qui ne dit rien d'une société ; la page de l'état du service lisible quand PILIQI ne répond plus (essai : PILIQI arrêté) ; un incident écrit et inscrit au journal de l'éditeur ; la restauration d'une sauvegarde de l'essai, dans les quatre heures, avec au plus une heure de données perdues.
- **Vérification de l'isolation** : la page de l'état du service ne lit aucune table d'une société.
- **Fait** : CI verte ; premier test de restauration réussi et noté.
<!-- FIN -->

<!-- LOT L110 -->
#### L110 · Site public et pages légales

- **But** : le site public de PILIQI (accueil, ce que fait PILIQI et pour qui, abonnements, sécurité et conformité, aide, Mentions légales, Politique de confidentialité, Conditions générales, Cookies et traceurs), rédigé depuis `cahier/9-site-public/`, chaque idée acceptée une à une et l'image de chaque page acceptée par l'éditeur (étape 15) ; les pages légales que l'étape 9 rédige (L80 en écrit le texte).
- **Dépend de** : L80 (textes de la Politique de confidentialité et des droits), L83 (formules publiques, partie « Abonnement » des conditions générales), L108 (aide), L109 (état du service).
- **Entrée** : `nouveau-piliqi.md`, « Site public » et ses points ; `cahier/9-site-public/` (`pages-legales.md`, `pages-de-presentation.md`, idées) ; le oui de l'éditeur à chaque idée et à chaque image ; les conditions générales, dont la clause de Stripe Connect que Claude écrit et que l'éditeur valide (`integrations-et-paiement-en-ligne.md`).
- **Code existant** : aucun ; l'ancien site de démonstration est retiré par L01.
- **Écrans** : SP1 « Accueil », SP2 « Ce que fait PILIQI », SP3 « Facture électronique », SP4 « Caisse sécurisée », SP5 « Pour votre activité », SP6 « Cabinets », SP7 « Sécurité et données », SP8 « Abonnements », SP9 « Commencer », SP11 « Démonstration », SP13 « Avec votre comptable » (`site-public/`) ; E26.1 et E26.2 (« Informations légales ») ; les pages légales, dont l'image passe à l'éditeur avant le code.
- **Ce que le lot écrit** : chaque page, au français seul, sans traceur ni site tiers ; la phrase de la loi en haut de l'accueil et au pied de chaque page ; la page publique des abonnements, qui ne lit que les formules publiques en vigueur et à venir ; les pages légales et « Cookies et traceurs » ; le pied des pages publiques (L07) qui y mène.
- **Règles appliquées** : {{REGLES}}
- **Tests** : chaque page s'ouvre sans compte, sans témoin, sans appel à un autre site ; la page des abonnements ne lit aucune formule propre à une société ; chaque lien du pied ; navigateur : chaque geste de chaque page.
- **Vérification de l'isolation** : la page des abonnements lit `formules_abonnement` sans aucune formule propre à une société ; aucune autre lecture.
- **Marques** : « Attend l'écran de la maquette : pages légales ».
- **Fait** : CI verte ; chaque page acceptée par l'éditeur.
<!-- FIN -->

<!-- LOT L81 -->
#### L81 · API v1 et webhooks (étape 10) — retiré (API refusée le 15/12/2026)

- **Retiré** : l'éditeur ne retient ni l'API publique, ni ses webhooks, ni OAuth 2.0 (décision de l'éditeur du 15/12/2026, `api-et-webhooks.md`) ; l'étape 10 de la feuille de route est cochée « sans objet » (décision de Claude, option recommandée, 19/12/2026, S250). Le numéro L81 ne se reprend jamais.
- **Ce qui en reste** : L01 écrit le test du dépôt qui vérifie qu'aucune route `/api` n'existe ; aucune table de l'API (`jetons_api`, `autorisations_jetons_api`, `adresses_webhooks`, `envois_webhooks`, `appels_api`) ne se crée ; les écrans N22.1 à N22.10, E22.1 à E22.9 et R22.1 ne se codent pas ; aucun écran ne l'annonce ; « L'API n'est dans aucune formule » (`abonnements-formules.md`). Le retour de l'OAuth de Stripe et l'adresse des notifications de Stripe ne sont ni une API ni un webhook de PILIQI (L82).
- **Dépend de** : sans objet.
- **Fait** : sans objet (étape 10 cochée « sans objet »).
<!-- FIN -->

<!-- LOT L82 -->
#### L82 · Paiement d'une facture par un lien Stripe, sur le compte Stripe de la société (étape 11)

- **But** : le paiement d'une facture émise par un lien envoyé par e-mail, sur le compte Stripe de la société, Stripe seul (décision de l'éditeur du 15/12/2026) : chaque société a son compte Stripe Standard, à son nom et sous son contrat, que le propriétaire connecte à PILIQI par Stripe Connect (OAuth des comptes Standard, décision de l'éditeur du 19/12/2026, S257) ; PILIQI ne touche jamais l'argent ; dans la Complète seule. Rien d'autre : ni connecteur d'outil comptable, ni API, ni lecture automatique des pièces (refusés le 15/12/2026).
- **Dépend de** : L90 (Complète seule) ; L07 et L08 (double authentification, alertes, jetons, e-mails) ; L21, L22 et L23 (factures, paiements, contre-passation, avoirs, remboursements notés) ; L24 et L26 (caisse sécurisée, mode « Paiement en ligne », clôtures) ; L27 (envois et relances) ; L97 (devis signé hors de l'établissement : sept jours) ; L103 (banque : versements proposés à l'affectation) ; L80 (conservation, effacements, violations) ; et de la réponse écrite de Stripe ci-dessous, sans laquelle le lot ne commence pas. Il ne dépend plus de L81, retiré.
- **Entrée** :
  - la réponse écrite de Stripe, demandée par l'éditeur avant d'accepter les conditions de Stripe Connect et gardée par lui, que sa page de paiement hébergée suffit à la clause « France » 9.1 (stripe.js) de ces conditions ; si Stripe répond non, la question revient à l'éditeur (`integrations-et-paiement-en-ligne.md`, S257-Q2, question posée à l'éditeur) : tant qu'elle manque, le lot attend et l'étape 11 reste ouverte ;
  - la plateforme Stripe Connect de l'éditeur : son identifiant OAuth (`client_id`), ses clés et le secret de signature des notifications, dans la configuration de production, jamais en base, dans le dépôt ni dans un journal (`administration-de-l-editeur.md`) ;
  - les tables du paiement en ligne, que `cahier/2` décrit (étude de la partie 23) pour un compte branché par des clés saisies : le lot les écrit d'après les règles, qui priment (`comptes_paiement_en_ligne` avec l'identifiant `acct_…`, son état, le nom lu, la confirmation et leurs dates, jamais une clé ni un jeton de la société ; les connexions en cours, uuid public du `state` et empreinte de son secret ; `liens_paiement`, `paiements_en_ligne`, `remboursements_signales`, `versements_prestataire` ; les notifications, uniques par compte et par événement ; la valeur `paiement_en_ligne` de `echanges_interfaces`) ; `connexions_integrations` et `connexions_bancaires` ne se créent pas.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L82) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : N23.1 « Paiement en ligne » d'un établissement, qui ne lit que l'état du compte (non branché, en attente de vérification, branché, à reconnecter, en erreur, coupé, coupé d'office, vue du responsable) ; N23.3 (page publique du lien et page du prestataire) ; N23.4 (retour) ; N23.5 « Intégrations » de l'espace de la société, où le compte se connecte, se coupe et se reconnecte ; N23.7 ; N23.8 (compte de la société et ses fenêtres) ; N23.9 ; N23.10 ; E23.1 à E23.11 ; EM23.1 à EM23.3 ; F23.1 ; R23.1 ; R23.2 (`images-module-23/`). Les écrans du module 23 sont en reprise par les lots W7 et W8 de l'étude, en cours le 19/12/2026 : N23.2 « Notifications », les fenêtres de N23.6 et trois pages de N23.1 (poste reconnu, société suspendue, versements) se retirent, remplacés par des pages de N23.8 (double authentification, poste reconnu) et par N23.11 et N23.12 ; cette liste se relit quand ces lots sont acceptés. À dessiner : la connexion du compte Stripe par Stripe Connect (bouton « Connecter votre compte Stripe », passage par la page d'autorisation de Stripe, retour, « Ce compte Stripe est au nom de [nom lu chez Stripe]. » et la case « Ce compte Stripe est celui de [dénomination], SIREN [SIREN] »), qui remplace les fenêtres « Brancher le compte » et « Changer le secret », dessinées pour des clés saisies.
- **Ce que le lot écrit** :
  - l'interface `PlateformeStripe` (adresse d'autorisation, échange du code, lecture du compte, session de paiement `card` seule et Link caché, expiration d'une session, lecture d'un paiement, d'un remboursement, d'une contestation et d'un versement, vérification d'une notification), son pilote `faux` pour la CI, qui n'appelle jamais Stripe, et son pilote réel, choisis dans `FournisseursExternesServiceProvider` ;
  - la connexion : « Connecter votre compte Stripe », propriétaire seul, double authentification redemandée, jamais depuis un poste reconnu, société validée et régime de TVA choisi ; le `state` lié à la session et à la société, son secret gardé par son empreinte ; au retour, l'échange du code, dont la réponse (jetons dépréciés, clé publiable) ne s'écrit nulle part ; le nom lu et la case de confirmation, l'état « à confirmer » puis l'abandon ; le refus « Le compte Stripe » quand l'identifiant sert déjà à un compte encore connecté, sans rien dire de l'autre ligne ;
  - les états lus chez Stripe (à confirmer, à compléter chez Stripe, connecté, à reconnecter, en erreur, coupé, débranché, abandonné), leur tâche quotidienne ; « Couper le compte » ; la fermeture et la cession d'un établissement qui ferment ses liens et coupent son compte propre ; le débranchement chez Stripe au terme des quinze mois ;
  - le lien de paiement : `/payer/<uuid public>.<secret>`, secret de 32 octets, empreinte SHA-256 comparée en temps constant, sans unicité dans tout le logiciel ; un lien ouvert par facture, un an ; « Payé », « Réglée autrement », « Expiré », « Retiré », « Fermé » ; sa page publique sans témoin ; sa création avec l'envoi de la facture ou de sa relance (case « Joindre le lien de paiement en ligne ») ; pas avant le huitième jour d'un devis signé hors de l'établissement, sauf « Intervention urgente demandée par le client » ;
  - le passage : facture relue dans son établissement, montant fixé au restant dû, session d'une heure, reprise d'un passage ouvert, expiration des passages à un paiement au comptoir, à un avoir ou au retrait du lien ;
  - les notifications à `/stripe/notifications` : signature vérifiée sur le corps brut avant toute lecture, `livemode` comparé, compte cherché sur l'unicité de son identifiant, événement unique pour son compte, chaque écriture unique dans l'établissement par l'objet de Stripe et le type de l'événement ; travail en file depuis le contexte de l'établissement ; les douze événements de la règle ;
  - le paiement confirmé enregistré par l'action de paiement de L22, sans vendeur, en mode « Paiement en ligne », sous le jeton de l'événement, dans la caisse sécurisée ; « en attente » n'enregistre rien ; le trop-perçu imputé puis laissé en crédit ; la contestation par la contre-passation de PILIQI, motif « Paiement en ligne contesté », et le litige gagné ; la contre-passation à la main d'un compte débranché ; le remboursement signalé qui prépare la note sans rien enregistrer, et `refund.failed` ; le versement gardé avec ce qu'il porte et proposé à l'affectation d'une opération de banque de même montant (L103) ;
  - la société suspendue, résiliée ou révoquée, l'établissement fermé ; le cabinet lié et l'expert-comptable déclaré, qui lisent le paiement comme une pièce, jamais le compte ni le lien ;
  - les entrées du journal d'audit, les alertes de sécurité de la connexion, de la coupure et du débranchement, les e-mails aux comptes de la société, jamais aux clients, les entrées de l'« À faire » ; la clause des conditions générales sur ce que PILIQI fait sur le compte connecté, que Claude écrit et que l'éditeur valide (publiée par L110) ;
  - les lectures permises de la règle (« Lectures permises hors portée »), et aucune autre ; l'avis aux sociétés d'une violation qui touche une clé de la plateforme, dans la procédure de l'éditeur (L84, L107).
- **Règles appliquées** : {{REGLES}}
- **Calculs** : montant du passage = restant dû de la facture à ce moment, en centimes ; un paiement de 120,00 € sur un restant dû de 100,00 € solde la facture et impute 20,00 € sur la plus ancienne facture impayée du client dans l'établissement, puis le reste au crédit ; versement net de 975,30 € (paiements 1 000,00 €, remboursement 15,00 €, frais 9,70 €) : `512` débit 975,30, `5118` crédit 1 000,00 et débit 15,00, frais 9,70 vers la charge du prestataire saisie par la société, sinon en `4711`.
- **Tests** :
  - connexion acceptée, refusée chez Stripe, abandonnée ; `state` faux, expiré ou d'une autre société ; compte déjà connecté ailleurs, même refus et rien d'autre ; nom lu qui ne contient pas la dénomination ; poste reconnu, administrateur, responsable, société non validée, régime de TVA non choisi : refusés ; chaque état et chaque passage d'un état à l'autre ;
  - notification à la signature fausse ou trop ancienne refusée sans rien lire ; `livemode` contraire ignoré ; rejouée sans doublon ; deux événements pour un même objet sans doublon ; compte inconnu ignoré ; objet d'un autre établissement ou d'une autre société ignoré ;
  - lien inconnu, faux, retiré ou d'une autre société : la même page « Lien introuvable » ; un devis jamais payable ; sept jours : le septième refusé, le huitième permis, l'intervention urgente permise dès l'émission ; « en attente », refus, abandon ; paiement au comptoir qui expire le passage ; trop-perçu ; contestation puis litige gagné ; remboursement signalé, `refund.failed` avant et après la note ; société suspendue puis levée ; établissement fermé ;
  - hors Complète : tout refusé avec « Cette fonction est dans la formule Complète. » ;
  - concurrence (groupe `concurrence`) : deux notifications du même paiement en même temps ; un paiement en ligne et un paiement au comptoir de la même facture en même temps ;
  - navigateur : chaque geste de N23.1, N23.5, N23.8, de N23.11 et N23.12 une fois acceptés, de la connexion par Stripe Connect, de E23.1 à E23.11 et de la page publique.
- **Vérification de l'isolation** : chaque nouvelle table, ses clés composées (établissement, ou société pour le compte de la société) et ses déclencheurs ; l'unicité de l'identifiant d'un compte Stripe encore connecté, voulue dans tout le logiciel (`isolation-et-lectures.md`, S257-Q4), qu'aucun écran ni message ne révèle ; les lectures permises de la règle, chacune testée, et aucune autre ; `app:verifier-isolation` mis à jour.
- **Marques** : « Attend la réponse écrite de Stripe : clause « France » 9.1 (S257-Q2) ». « Attend l'écran de la maquette : connexion du compte Stripe par Stripe Connect (à dessiner) ». « Relevé des lots : Q23.1 est close (Stripe) ; Q23.8 et Q23.12 sont sans objet (lecture automatique des pièces et connecteurs refusés le 15/12/2026) ; Q23.6, Q23.7 et Q23.9 à Q23.11 visent des services encore ouverts, hors de ce lot (`outillage.md`) ».
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse et par le relecteur sécurité de l'isolation ; étape 11 cochée.
<!-- FIN -->

<!-- LOT L83 -->
#### L83 · Abonnements : quatre formules, options, factures comptées, paiement à l'année (étape 12)

- **But** : l'abonnement de chaque société d'après les quatre formules acceptées le 19/12/2026 (Simple 13 €, Essentielle 25 €, Étendue 45 €, Complète 79 € HT par mois, chacune avec un établissement et 20 factures par mois compris, et 1, 2, 3 et 3 comptes compris en plus de celui du propriétaire) : options (établissement en plus 20 €, compte en plus 5 €, factures en plus par dix de 30 à 490 à 0,20 € chacune, au-delà du nombre choisi 0,30 €, devis à partir de 500), forfait, établissements et comptes du forfait, factures comptées et leurs alertes, changement de formule et ses gardes, ce que cache une baisse, prix gardés, paiement chaque mois ou à l'année (15 % de moins, douze mois d'avance, jamais remboursés) ; les factures et avoirs de l'éditeur, leur TVA, leur transmission et leur conservation ; leur encaissement ; l'impayé, la suspension, la résiliation et la réactivation. La formule en vigueur et la garde des fonctions : L90.
- **Dépend de** : L90 ; L04 et L12 (comptes et leurs états datés) ; L09 (validation, choix aux premières étapes) ; L11 (périodes d'activité, fermeture, réouverture, cession) ; L21 et L40 (compte des factures émises et reçues) ; L38 à L41 (« À attribuer », import en charge, réception) ; L34 et L35 (lecture seule d'une société suspendue) ; L48 et L50 (fin du lien ou de la déclaration par une baisse) ; L80 (départ, export complet) ; CT3 ; et de l'accord écrit de l'éditeur sur son prestataire d'encaissement, avec son nom (Q24.4), et sur la plateforme agréée de ses factures (Q24.5), toutes deux ouvertes, sans lequel le lot ne commence pas (`abonnements.md`, « Accord de l'éditeur »). Il ne dépend plus de L82 : l'encaissement de l'éditeur n'est pas le paiement par Stripe des factures des sociétés.
- **Entrée** : l'accord de l'éditeur sur Q24.4 et Q24.5 : tant qu'il manque, le lot attend et l'étape 12 reste ouverte ; Q24.1 est close (formules du 19/12/2026) ; les tables de l'étude de la partie 24 dans `cahier/2` (`abonnements`, sans `formule_code`, remplacé par `formules_societe` de L90, `suspensions_societe`, `moyens_paiement_abonnement`, `series_factures_editeur`, `factures_editeur`, `lignes_facture_editeur`, `paiements_factures_editeur`, `relances_factures_editeur`, les valeurs `encaissement_editeur` et `pdp_editeur` de `echanges_interfaces`, les index de `periodes_activite`), complétées d'après `abonnements-formules.md`, qui prime : options, nombre de factures choisi, années payées, comptes et établissements en plus payés pour l'année ; `formules_abonnement` et la formule datée de la société viennent de L90 ; le compte des factures par jour, de L21 et L40.
- **Code existant** : `periodes_activite` et ses événements (`SocieteValidee`, et ceux de l'ouverture, de la fermeture et de la réouverture d'un établissement, au vocabulaire des établissements), `RevoquerSocieteAction`, dont la révocation arrête l'abonnement, et le type de charge « Abonnements et logiciels » (étude de la partie 24, M24.43) ; `cahier/8-reprise-du-code-existant/` n'a aucune autre ligne pour L83 ; le lot écrit tout le reste.
- **Écrans** : N24.1 « Abonnement » et ses états (actif, à l'année, année qui se renouvelle, au-delà du nombre, nombre de factures proche, baisse à venir, cabinet et « Espace du cabinet », carte qui expire, compte sans accès, en retard, mandat révoqué, paiement échoué, poste reconnu, prix annoncé, résiliation à venir, résiliée, suspendue par l'éditeur ou pour impayé, suspension annoncée, vue de l'administrateur) ; N24.2 « Factures de PILIQI » ; N24.3 (régler maintenant : carte, prélèvement SEPA, virement) ; N24.4 « Résilier l'abonnement » ; N24.5 « Réactiver l'abonnement » ; N24.6 (factures et avoir de PILIQI, facture de l'année, factures au-delà, hausse en cours d'année, deux territoires) ; N24.8 ; N24.9 ; N24.10 « Changer votre formule » et « Prendre plus de factures » ; N24.12 « À faire : nombre de factures » ; N24.13 « Passer à l'année », « Revenir au mois » ; E24.1 à E24.11 ; EM24.1 à EM24.16 ; F24.1 ; R24.1 ; R24.2 (`images-module-24/`) ; N24.11 (premières étapes) est en L09.
- **Ce que le lot écrit** :
  - le forfait de chaque jour : la formule ; les établissements du forfait (ouverts ce jour-là, l'établissement compris fixé chaque jour : le siège, sinon le plus ancien ouvert et non suspendu par l'éditeur) ; les comptes du forfait (hors celui du propriétaire, chaque compte actif à un moment du jour ; un compte suspendu tout le jour ou dont tous les établissements sont fermés ou cédés ne compte pas ; chaque membre actif d'un cabinet compte) ; le nombre de factures choisi ; les jours comptés au calendrier du siège (formule, comptes, factures) ou de l'établissement (sa ligne) ; aucun jour de suspension, quel qu'en soit le motif, ni après la révocation ;
  - les factures comptées, lues dans la table que L21 et L40 écrivent dans la transaction de l'émission ou de la réception ; les alertes à 80 %, au nombre choisi et à la première facture au-delà (« À faire », bandeau, un e-mail par seuil et par mois), jamais un arrêt d'une facture, d'une réception ni d'une vente ; les factures au-delà à 0,30 € HT ; « Demander un devis » de 500 factures ou plus, lien `mailto:` vers l'adresse de « Aide et contact », sujet « Devis pour 500 factures ou plus », écrit ici comme une fonction que « Écrire à l'éditeur » (L108) reprend, et la formule propre à une société, écrite par deux opérateurs (L84) ; le bouton « Changer votre formule et vos options » de la page de refus de L90, pour le propriétaire seul ;
  - « Changer votre formule et vos options » (formule, options, nombre de factures, paiement, annuler une baisse à venir) : propriétaire seul, double authentification redemandée même sur un appareil de confiance, jamais depuis un poste reconnu ; jeton, journal d'audit avant et après, e-mail ; chaque changement à sa date d'effet ; la fin du lien ou de la déclaration par une baisse, à 00:00 au calendrier du siège, avec tous ses effets (L48, L50) ; ce qu'une baisse cache sans rien effacer ; revenir à la Complète sans rien faire revivre ;
  - les prix gardés douze mois après la validation, puis l'année payée ; le changement de prix annoncé ;
  - le paiement à l'année : passer à l'année le 1er du mois suivant, revenir au mois à la fin de l'année payée ; le renouvellement annoncé un mois avant ; la hausse en cours d'année facturée le jour même ; le plus grand nombre de comptes et d'établissements en plus payé pour l'année ; rien de remboursé, sauf l'arrêt venu de l'éditeur sans faute de la société (avoir des jours entiers non servis) ;
  - la tâche du 1er du mois, à 7 h, heure de Paris, une société à la fois : la facture du mois écoulé, une ligne par prix (formule, établissements en plus au calendrier de chacun, comptes en plus, factures en plus, factures au-delà), au taux de son territoire ou avec sa mention, numérotée dans la série de la société, son PDF, son empreinte, son dépôt sur la plateforme agréée de l'éditeur (après Q24.5) ou son PDF seul, son e-mail ; la facture de l'année ; les avoirs de l'éditeur ;
  - l'interface `EncaissementEditeur`, son pilote `faux`, puis son pilote réel après Q24.4 ; l'interface de la plateforme de l'éditeur, son pilote `faux`, puis son pilote réel après Q24.5, choisis dans `FournisseursExternesServiceProvider` ; les notifications signées, enregistrées une seule fois ;
  - l'impayé : relances, mise en demeure, suspension pour impayé et sa levée, résolution ; une société suspendue n'a plus rien d'ouvert hors la lecture seule et ce que la règle garde ;
  - la résiliation, la réception après la résiliation, la réactivation ; les gestes de l'éditeur sur l'abonnement (L84) ; la partie « Abonnement » des conditions générales, acceptée avant la validation et avant tout paiement (publiée par L110).
- **Règles appliquées** : {{REGLES}}
- **Calculs** :
  - mois incomplet : prix × jours comptés ÷ jours du mois, arrondi une fois au centime ; un établissement en plus ouvert le 11 avril : 20,00 × 20 ÷ 30 = 13,33 € ;
  - factures : 60 choisies : (60 − 20) × 0,20 = 8,00 € pour le mois entier dès qu'un jour compte, au plus haut nombre choisi du mois ; 75 émises : 15 au-delà × 0,30 = 4,50 € ; 20 choisies et 16 émises : alerte des 80 % ;
  - à l'année : chaque ligne × 12 × 0,85, arrondi une fois : l'Étendue, 45,00 × 12 × 0,85 = 459,00 € ; hausse en cours d'année : prix d'un an de ce qui est ajouté, moins 15 %, × jours qui restent, le jour de la hausse compris, ÷ jours de l'année payée, arrondi une fois : un compte en plus, 100 jours restants d'une année de 365 jours : 5,00 × 12 × 0,85 × 100 ÷ 365 = 13,97 € ;
  - TVA de chaque ligne au taux de son territoire, arrondie une fois ; totaux par taux ; reste dû écrit dans la transaction de chaque mouvement, jamais recompté.
- **Tests** :
  - chaque formule et chaque option ; jours comptés au premier et au dernier jour du mois, au calendrier du siège et de l'établissement ; un compte actif une minute, suspendu tout le jour, dont les établissements sont tous fermés ; l'établissement compris qui change le jour où le siège ferme ;
  - factures comptées : 15, 16, 20 et 21 sur 20 choisies ; un avoir jamais compté ; une facture reçue « À attribuer » comptée pour la société ; rien de bloqué au-delà ;
  - changement de formule : propriétaire seul, double authentification, poste reconnu refusé ; monter le jour même ; baisse à venir annulée ; baisse sous la Complète qui finit le lien à 00:00 ; revenir à la Complète ;
  - à l'année : passer à l'année, renouveler, hausse en cours d'année, plus grand nombre payé, aucun remboursement hors faute de l'éditeur ;
  - facturation, numéros continus, avoir, prélèvement rejeté, carte refusée, notification rejouée sans doublon, signature fausse refusée sans rien lire ; impayé jusqu'à la suspension et sa levée ; résiliation, réactivation ;
  - isolation : aucune facture ne parle d'une autre société ; un cabinet et son client paient chacun le leur ;
  - concurrence (groupe `concurrence`) : deux changements de formule en même temps ; un changement de formule pendant la tâche du 1er du mois ; une notification et « Régler maintenant » en même temps ;
  - navigateur : chaque geste de N24.1 à N24.13, de E24.1 à E24.11.
- **Vérification de l'isolation** : chaque nouvelle table, ses clés composées et ses déclencheurs, et les nouvelles valeurs de `echanges_interfaces` ; les lectures de `abonnements.md` (« Lectures permises hors portée »), et aucune autre ; `app:verifier-isolation` mis à jour.
- **Marques** : « Attend l'accord de l'éditeur : prestataire d'encaissement (Q24.4) ; plateforme agréée des factures de l'éditeur (Q24.5) ». « Relevé des lots : Q24.1 est close ; la formule et la garde des fonctions sont en L90 ; la piste de l'éditeur du 19/12/2026 (compter, à l'année, les factures sur l'année payée) reste une question ouverte que ce lot ne tranche pas : il compte par mois civil, comme la règle l'écrit ».
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse ; étape 12 cochée.
<!-- FIN -->
