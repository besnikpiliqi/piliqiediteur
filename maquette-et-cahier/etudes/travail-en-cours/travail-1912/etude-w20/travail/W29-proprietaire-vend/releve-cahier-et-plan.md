# W29 · Le propriétaire vend par défaut : relevé dans le cahier et le plan

Décision relevée : la case « Je vends moi-même ici » / « Je facture moi-même ici » disparaît pour toutes les sociétés ; le propriétaire vend (facture, encaisse) d'office dans chaque établissement de sa société ; c'est lui qui coche les autorisations des autres membres ; un cabinet facture ses honoraires comme le font les experts-comptables. Rien n'est modifié ailleurs que dans ce fichier.

Chemins : cahier = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/` ; plan = `/tmp/claude-0/s/776445562285/scratchpad/plan-parties/`.

## 0. Comptes

Une mention = une ligne d'un fichier.

| Ensemble | Mentions à traiter |
|---|---|
| Cahier actif (1, 2, 3, 4, 5, 8, 9) | 70 |
| Plan : découpage et fichiers des parties d'essai (`sortie/`) | 39 |
| Plan : données dérivées (à régénérer, pas à éditer) | 111 |
| **Total** | **220** |

Dans le cahier actif, une ligne est à garder telle quelle (`referentiel_autorisations_etablissement.md:92`, point P1) : elle reste comptée.

À part, sans changement proposé : cahiers 6 et 7 gelés, 115 lignes (partie 7) ; comptes rendus de relecture de `sortie/`, 21 lignes ; `8-reprise-du-code-existant/0-liste-de-reference.txt` lignes 1609 et 1610 (liste des fichiers existants). Le code existant (partie 3) n'est pas compté.

Aucune mention dans `1-cahier-des-charges.md` ni dans `CONSIGNES.md`.

## 1. Ce qui change partout

- **Colonne retirée** : `etablissements.proprietaire_vend` (jamais créée : le code existant ne l'a pas), sa contrainte et l'exception « décocher » de `etablissements_ferme_en_lecture_seule`.
- **Geste retiré** : case, saisie du mot de passe, décochage caisse fermée, route `equipe/je-vends-moi-meme-ici` et messages `confirmation.etablissement.proprietaire_vend.*` (noms fixés par le cahier 7), entrées des journaux, étape « Votre vente » (page du lien, création et fiche d'un établissement), carte et fenêtre de « Équipe de l'établissement », carte « À faire » après la transmission.
- **Refus retiré** : le propriétaire n'est plus refusé nulle part (droits, actions, gardes `garde_vente_*`, registre signé, vérification de l'isolation). Les gardes restent pour l'expert-comptable déclaré, le compte d'un cabinet chez un client et le membre non autorisé.
- **Autorisations** : aucune n'est retirée. `facture.create`, `facture.emettre`, `paiement.creer`, `stock.vendre_sans_stock` restent à cocher pour les autres membres ; le propriétaire les a d'office. Pas de cinquième clé à créer ni à supprimer.
- **Caisse** : hors cabinet, le propriétaire a d'office sa caisse personnelle, ouverte dans un seul établissement à la fois. La transmission attend toujours la fermeture de ses caisses ; seul le décochage disparaît.
- **Cabinet** : le propriétaire facture d'office (« Facturer »), sans ticket, bon d'avoir, vente sans stock ni caisse ; les membres avec « Facturer » coché.
- **Lot (proposition)** : lever les refus dans un seul lot, L04 (droits), avec la garde en base et ses tests : le code existant refuse le propriétaire à la fois dans les droits et en base ; lever l'un sans l'autre laisse l'application et la base contraires, et la CI rouge. Aujourd'hui le cahier les répartit entre L04, L12, L21, L22 et L24 (colonne « Lot » ci-dessous : lot écrit dans le cahier, au titre du lot pour le cahier 5 et dans la ligne pour le cahier 8 ; pour les autres chapitres, lot qui code la table ou la page, donné en repère).

## 2. Cahier actif (70)

### `3-realisation.md` (1)

| Ligne | Texte | Ce qui doit changer | Lot |
|---|---|---|---|
| 178 | \| Ventes et encaissements \| une vente au nom du propriétaire, d'un compte du cabinet ou d'un compte non autorisé à  … | Retirer « du propriétaire » de la liste des refus ; restent : compte d'un cabinet chez un client, compte non autorisé à vendre. | L21 |

### `4-a-faire-verifier-par-un-professionnel.md` (2)

| Ligne | Texte | Ce qui doit changer | Lot |
|---|---|---|---|
| 9810 | …  vendre dans l'établissement au moment de l'appel ; le propriétaire seulement là où il a coché « Je vends moi-même ici ». | Retirer « le propriétaire seulement là où il a coché … » : le propriétaire est autorisé d'office (l'API reste refusée). | — |
| 10257 | … t compte autorisé à encaisser dans l'établissement, le propriétaire seulement là où il a coché « Je vends moi-même ici » (Q23.5 de `etudes/part … | Lien de paiement : retirer la condition sur le propriétaire ; « tout compte autorisé à encaisser, le propriétaire compris ». | L82 |

### `5-plan-de-construction.md` (27)

| Ligne | Texte | Ce qui doit changer | Lot |
|---|---|---|---|
| 28 | … ui-même dans les établissements où il coche « Je vends moi-même ici » ; les articles fabriqués ou préparés par l'entrepris … | Remplacer « le propriétaire vend lui-même dans les établissements où il coche … » par « le propriétaire vend par défaut dans chaque établissement ; il coche les autorisations des autres membres » (décision de l'éditeur du 22/12). | 1.2 |
| 345 | … tes` (deux types) et `etablissements` (six activités, `proprietaire_vend`, `code_activite`, `nomenclature`) : L03, L09, L11, L1 … | Retirer `proprietaire_vend` des ajouts à `etablissements` (L12 ne le code plus). | L03, L09, L11, L12 |
| 461 | - aucune vente ni aucun encaissement n'est au nom du propriétaire hors d'un établissement où sa case « Je vends moi-même … | Vérification de l'isolation : retirer le contrôle « aucune vente au nom du propriétaire hors d'un établissement coché » ; garder « ni au nom d'un compte d'un cabinet ou d'un expert-comptable chez un client ». | L03 |
| 476 | … abinet », et `etablissements` avec ses six activités, `proprietaire_vend`, `code_activite` et `nomenclature`, avec leurs contra … | Retirer `proprietaire_vend` et sa contrainte de la migration d'`etablissements`. | L03 |
| 615 | … se jamais sur un poste reconnu d'un établissement : le propriétaire qui vend s'y connecte à chaque fois (TA, partie 6.4). Entrée :  … | « le propriétaire qui vend s'y connecte à chaque fois » : le propriétaire vend toujours ; écrire « le propriétaire s'y connecte à chaque fois » (la règle « Se souvenir de moi » ne change pas). | L07 |
| 722 | … oire à cocher, code et activités de chacun, « Je vends moi-même ici »), code du courrier, société suspendue ou close (S139 … | Dans la liste des écrans de la page du lien, retirer « « Je vends moi-même ici » » (étape « Votre vente » à retirer de l'écran : L2). | L09 |
| 820 | - **Types d'activité (TA)** : la case « Je vends moi-même ici » de « Équipe de l'établissement », cochée par le prop … | Supprimer toute la puce : case, mot de passe redemandé, décochage caisse fermée, journaux, ses tests (case cochée par un administrateur, sans mot de passe, caisse ouverte). La remplacer par : le propriétaire vend d'office dans chaque établissement, neuf compris ; sa liste d'étapes reste celle déjà prévue. Tests : voir partie 4. | L12 |
| 823 | … ; « Attend l'écran de la maquette : la case « Je vends moi-même ici » dans 023 et 061 », dessinée (`en-cours/images-remise … | Marque levée « la case … dans 023 et 061 » : la retirer ; l'écran `B-cocher-je-vends` disparaît, 023 et 061 perdent la carte. | L12 |
| 1145 | - la garde en base qui refuse toute inscription au nom du propriétaire hors d'un établissement où sa case « Je vends moi-même … | Registre signé et journal : retirer le refus de l'inscription au nom du propriétaire ; garder cabinet et expert-comptable chez un client. | L20 |
| 1179 | … ») et « Clôturer la journée » ; la policy refuse toute vente au propriétaire hors des établissements où il a coché « Je vends moi-m … | Policy : retirer le refus du propriétaire hors des établissements cochés ; garder le refus d'un compte d'un cabinet chez un client et de l'expert-comptable ; les quatre autorisations de vente restent pour les autres membres. | L21 (proposé : L04) |
| 1180 | - **Gardes en base** : aucune vente au nom du propriétaire dans un établissement où « Je vends moi-même ici » n'é … | Gardes en base : retirer « aucune vente au nom du propriétaire … pas cochée » ; garder les autres gardes de la puce. | L21 |
| 1201 | - vente refusée : au propriétaire sans « Je vends moi-même ici » (permise avec), à un compte de ca … | Test « refusée au propriétaire sans la case (permise avec) » : devient « permise au propriétaire, dans chaque établissement, sans aucune autorisation ». | L21 |
| 1206 | … ation de l'isolation** : le contrôle « aucune vente au nom du propriétaire sans sa case cochée, ni d'un compte d'un cabinet chez  … | Vérification de l'isolation : le contrôle ne porte plus que sur les comptes d'un cabinet et de l'expert-comptable chez un client. | L21 |
| 1213 | - le propriétaire vend où sa case est cochée, et ses ventes sont à son nom ; le cabinet  … | Test : « le propriétaire vend dans chaque établissement, ses ventes à son nom ; le cabinet facture dans son propre établissement ». | L21 |
| 1251 | - aucun encaissement au nom du propriétaire sans sa case « Je vends moi-même ici », ni d'un compte … | Garde d'encaissement : retirer « au nom du propriétaire sans sa case » ; garder le compte d'un cabinet chez un client. | L22 |
| 1330 | - **Types d'activité (TA)** : le propriétaire qui a coché « Je vends moi-même ici » a sa caisse personnelle, ouv … | Le propriétaire a d'office sa caisse personnelle (entreprise), ouverte dans un seul établissement à la fois ; retirer « qui a coché ». Test : il encaisse dans chaque établissement sans rien cocher ; `achats-et-stock.md` : il vend sans stock partout. | L24 |
| 1563 | - le propriétaire n'a les ventes qu'à surveiller ; le vendeur voit « Mes ventes » ; | Test du tableau de bord : « le propriétaire n'a les ventes qu'à surveiller » devient « le propriétaire a les siennes à faire et celles de l'équipe à surveiller ». | L29 |
| 1568 | - **Types d'activité (TA)** : les ventes du propriétaire qui vend comptent au tableau « Vendeurs » (TA, partie 6.4). Ent … | « les ventes du propriétaire qui vend » : « les ventes du propriétaire » comptent au tableau « Vendeurs ». | L29 |
| 1715 | - des sociétés fictives : par société un propriétaire qui vend dans un établissement où il a coché « Je vends moi-mêm … | Société fictive : retirer « dans un établissement où il a coché … et pas dans un autre » ; le propriétaire vend dans tous ; garder un administrateur sans vente et un autorisé. | CT1 |
| 3088 | … **Types d'activité (TA)** : la démonstration montre le propriétaire qui vend, l'article fabriqué, `jmorel`, `srenaud` et `drak` ave … | Démonstration : « le propriétaire qui vend » : tout propriétaire vend ; aucun écran de la case ; `demonstration.md` à réécrire sans elle. | L88 |
| 3123 | \| 20 \| Le propriétaire ne vend que dans les établissements où … \| L04 \| L12, L21, L24 … | Tableau de couverture de `CLAUDE.md` § 20 : reprendre le titre de la nouvelle règle. | L04 |
| 3472 | \| 3 \| Le propriétaire qui a coché « Je vends moi-même … \| L24 \| — \| L12 \| | Couverture de `caisse-et-clotures.md` § 3 : reprendre le nouveau titre (« Le propriétaire a une caisse personnelle … »). | L24 |
| 5342 | … çu en ligne, quand la base refuse tout encaissement au nom du propriétaire hors des établissements où il a coché « Je vends moi-m … | Question close : retirer la subordonnée « quand la base refuse tout encaissement au nom du propriétaire hors … » (ce refus n'existe plus). | L82 |
| 5353 | … gimes et motifs (L10), activités et territoires (L11), propriétaire qui vend (L07, L12, L20, L21, L22, L24, L29), article fabriqué  … | « propriétaire qui vend (L07, L12, L20, L21, L22, L24, L29) » : noter que la case est retirée ; L12 n'a plus de case à coder. | — |
| 5415 | ### 5.1 Types d'activité de toutes les entreprises et propriétaire qui vend (Q1) : étude acceptée | Titre de l'étude close « … et propriétaire qui vend (Q1) » : garder le titre, ajouter que le choix B est remplacé par la décision du 22/12. | — |
| 5420 | - le propriétaire qui vend, choix B : il coche « Je vends moi-même ici » dans les … | « choix B : il coche … » : remplacer par la décision (le propriétaire vend par défaut ; il coche les autorisations des autres). | — |
| 5433 | \| Propriétaire qui vend, choix B (partie 6.4) \| L03, L07, L12, L20, L21, L22,  … | Ligne « Propriétaire qui vend, choix B » : retitrer ; retirer L12 pour la case (il garde l'équipe). | — |

### `2-base-de-donnees/0-controle-verifier-isolation.md` (1)

| Ligne | Texte | Ce qui doit changer | Lot |
|---|---|---|---|
| 362 | … claré. À revoir après l'étude des types d'activité (le propriétaire qui vend). | « jamais le propriétaire, un compte d'un cabinet ni un expert-comptable » : le propriétaire passe dans les comptes permis (d'office, tout établissement de sa société) ; les deux autres restent refusés ; retirer « À revoir après l'étude … (le propriétaire qui vend) ». | L21 |

### `2-base-de-donnees/0-index.md` (2)

| Ligne | Texte | Ce qui doit changer | Lot |
|---|---|---|---|
| 5 | … activités cochées par chaque établissement, « Je vends moi-même ici », territoires, équipe du cabinet, établissement du ca … | Retirer « « Je vends moi-même ici », » de la liste des décisions du 8 décembre. | — |
| 71 | … nage en centimes ; six activités cochées et « Je vends moi-même ici » ; code d'activité et sa nomenclature ; liste des ter … | Ligne `etablissements` : retirer « et « Je vends moi-même ici » » (même texte que `etablissements.md`). | L03 |

### `2-base-de-donnees/autorisations_jetons_api.md` (1)

| Ligne | Texte | Ce qui doit changer | Lot |
|---|---|---|---|
| 47 | …  jeton soit autorisé à vendre dans l'établissement, le propriétaire seulement là où il a coché « Je vends moi-même ici » (`comptes-et-equipe.md … | Retirer « le propriétaire seulement là où il a coché … » (table retirée par le plan, API refusée : la ligne suit quand même la décision). | — |

### `2-base-de-donnees/etablissements.md` (5)

| Ligne | Texte | Ce qui doit changer | Lot |
|---|---|---|---|
| 8 | … nage en centimes ; six activités cochées et « Je vends moi-même ici » ; code d'activité et sa nomenclature ; liste des ter … | « Ce qui change » : retirer « et « Je vends moi-même ici » ». | L03 |
| 15 | … nage en centimes ; six activités cochées et « Je vends moi-même ici » ; code d'activité et sa nomenclature ; liste des ter … | « État » : même retrait. | L03 |
| 42 | \| `proprietaire_vend` \| boolean \| non \| false \| « Je vends moi-même ici »,  … | **Colonne `proprietaire_vend` retirée** (ligne du tableau supprimée). | L03 |
| 111 | …  à cession, poser siret_libere_le, décocher « Je vends moi-même ici » (proprietaire_vend, de vrai à faux) et écrire update … | Garde `etablissements_ferme_en_lecture_seule` : retirer l'exception « décocher « Je vends moi-même ici » » (restent `motif_fermeture` à cession, `siret_libere_le`, `updated_at`). | L03 |
| 121 | - proprietaire_vend : la base refuse toute vente et tout encaissement du p … | Supprimer la puce entière (refus en base, décochage caisse fermée, décochage à la transmission). | L03 |

### `2-base-de-donnees/factures.md` (1)

| Ligne | Texte | Ce qui doit changer | Lot |
|---|---|---|---|
| 90 | - garde_vente_factures refuse une vente au nom du propriétaire, d'un compte d'un cabinet ou d'un expert-comptable déc … | `garde_vente_factures` refuse le compte d'un cabinet chez un client et l'expert-comptable déclaré seulement ; supprimer « le propriétaire … à revoir ». Dans l'établissement d'un cabinet, son propriétaire et les membres à qui il coche « Facturer » passent. | L21 |

### `2-base-de-donnees/liens_paiement.md` (1)

| Ligne | Texte | Ce qui doit changer | Lot |
|---|---|---|---|
| 67 | … é à encaisser dans cet établissement à cet instant (le propriétaire seulement là où il a coché « Je vends moi-même ici »), ou qui est un membre … | Retirer la parenthèse « le propriétaire seulement là où il a coché … ». | L82 |

### `2-base-de-donnees/partie-01-socle.md` (1)

| Ligne | Texte | Ce qui doit changer | Lot |
|---|---|---|---|
| 9 | … nage en centimes ; six activités cochées et « Je vends moi-même ici » ; code d'activité et sa nomenclature ; liste des ter … | Ligne `etablissements` : retirer « et « Je vends moi-même ici » ». | L03 |

### `2-base-de-donnees/referentiel_autorisations_etablissement.md` (2)

| Ligne | Texte | Ce qui doit changer | Lot |
|---|---|---|---|
| 89 | … mettre, paiement.creer et stock.vendre_sans_stock ; le propriétaire les exerce seulement où il a coché « Je vends moi-même ici », et elles ne sont jama … | « le propriétaire les exerce seulement où il a coché … » devient « le propriétaire les a d'office dans chaque établissement » ; « jamais précochées pour un administrateur » reste. Dans un cabinet : `facture.create`, `facture.emettre`, `paiement.creer` (« Facturer »), sans `stock.vendre_sans_stock`. | L04 |
| 92 | - Modèle de l'administrateur : toutes les clés, sauf parametres.gerer, les autorisations de vente et celles que le propriétaire co … | Ancien propriétaire devenu administrateur « sauf celles de vente » : à garder (les autres membres n'ont la vente que cochée) ; voir point P1. | L04, L12 |

### `8-reprise-du-code-existant/app-domain-autres.md` (1)

| Ligne | Texte | Ce qui doit changer | Lot |
|---|---|---|---|
| 46 | … iétaire la vente hors des établissements où « Je vends moi-même ici » est cochée, et tout geste d'un compte d'un cabinet o … | `ControleDesDroits` : L04 retire le refus au propriétaire ; garde le refus des comptes d'un cabinet et de l'expert-comptable dans un établissement d'un client. | L04 |

### `8-reprise-du-code-existant/app-domain-caisse-charges-tableau.md` (1)

| Ligne | Texte | Ce qui doit changer | Lot |
|---|---|---|---|
| 13 | …  activités d'un établissement et de la case « Je vends moi-même ici » (TA) \| | `CodeEvenement` : retirer « et de la case « Je vends moi-même ici » » (aucun code d'événement pour elle). | L20 |

### `8-reprise-du-code-existant/app-domain-facturation.md` (3)

| Ligne | Texte | Ce qui doit changer | Lot |
|---|---|---|---|
| 19 | … entaires (34 occurrences) · L21 : refuse l'émission au nom du propriétaire hors des établissements où « Je vends moi-même ici » é … | `EmettreFactureAction` : retirer « refuse l'émission au nom du propriétaire … » (L21 : « rien d'autre »). | L21 |
| 23 | … ires (29 occurrences) · L22 : refuse l'encaissement au nom du propriétaire hors des établissements où « Je vends moi-même ici » é … | `EnregistrerPaiementAction` : retirer « refuse l'encaissement au nom du propriétaire … ». | L22 |
| 24 | …  du propriétaire hors des établissements où « Je vends moi-même ici » était cochée, d'un compte d'un cabinet et de l'exper … | `EnregistrerVenteCaisseAction` : retirer le refus du propriétaire ; garder cabinet et expert-comptable. | L24 |

### `8-reprise-du-code-existant/app-domain-tenancy.md` (4)

| Ligne | Texte | Ce qui doit changer | Lot |
|---|---|---|---|
| 24 | … ivités cochées, proposées d'après le code d'activité, `proprietaire_vend`, `code_activite` et `nomenclature` (TA, partie 7.3 ;  … | `CreerEtablissementAction` : retirer `proprietaire_vend` de ce que L11 ajoute. | L11 |
| 96 | …  du propriétaire hors des établissements où « Je vends moi-même ici » était cochée (dès L21) \| | `VerificationDeLIsolation` : retirer « contrôle des ventes et encaissements du propriétaire … » ; si contrôle gardé, seulement cabinet et expert-comptable chez un client. | L03, L21 |
| 122 | … du_devis_de_depannage` en centimes ; six activités et `proprietaire_vend` (L11, L12), `code_activite` et `nomenclature` (L09) ; … | Modèle `Etablissement` : retirer `proprietaire_vend` (L11, L12). | L11, L12 |
| 200 | … `cahier/2`, écart 1) ; gardes des six activités et de `proprietaire_vend` sur `etablissements` (L11) \| | `GardesDesTypesDActivite` : retirer « et de `proprietaire_vend` » des gardes de L11. | L11 |

### `8-reprise-du-code-existant/app-filament.md` (8)

| Ligne | Texte | Ce qui doit changer | Lot |
|---|---|---|---|
| 18 | … écimal ; le propriétaire n'y vend que là où « Je vends moi-même ici » est cochée (TA, partie 6.4) \| | Page « Caisse » : retirer « le propriétaire n'y vend que là où … est cochée » ; il y vend d'office. | L24 |
| 61 | … « Équipe de l'établissement », avec la case « Je vends moi-même ici » (TA, partie 7.1) (`ECRANS.md`, `REPRODUIRE.md`), cha … | `EquipeDeLEtablissementResource` : retirer « avec la case « Je vends moi-même ici » (TA, partie 7.1) » ; l'écran 023/061 se code sans la carte. | L12 |
| 62 | … « Équipe de l'établissement », avec la case « Je vends moi-même ici » (TA, partie 7.1) (`ECRANS.md`, `REPRODUIRE.md`), cha … | `EditMembreDeLEtablissement` : retirer « avec la case « Je vends moi-même ici » (TA, partie 7.1) » ; l'écran 023/061 se code sans la carte. | L12 |
| 63 | … « Équipe de l'établissement », avec la case « Je vends moi-même ici » (TA, partie 7.1) (`ECRANS.md`, `REPRODUIRE.md`), cha … | `ListEquipeDeLEtablissement` : retirer « avec la case « Je vends moi-même ici » (TA, partie 7.1) » ; l'écran 023/061 se code sans la carte. | L12 |
| 170 | … Établissements », avec les six activités et « Je vends moi-même ici » (TA, partie 7.1) (`ECRANS.md`, `REPRODUIRE.md`), cha … | `EtablissementResource` : retirer « et « Je vends moi-même ici » » (étape « Votre vente » retirée). | L11 |
| 171 | … Établissements », avec les six activités et « Je vends moi-même ici » (TA, partie 7.1) (`ECRANS.md`, `REPRODUIRE.md`), cha … | `CreerEtablissement` : retirer « et « Je vends moi-même ici » » (étape « Votre vente » retirée). | L11 |
| 172 | … Établissements », avec les six activités et « Je vends moi-même ici » (TA, partie 7.1) (`ECRANS.md`, `REPRODUIRE.md`), cha … | `ListEtablissements` : retirer « et « Je vends moi-même ici » » (étape « Votre vente » retirée). | L11 |
| 173 | … Établissements », avec les six activités et « Je vends moi-même ici » (TA, partie 7.1) (`ECRANS.md`, `REPRODUIRE.md`), cha … | `ModifierEtablissement` : retirer « et « Je vends moi-même ici » » (étape « Votre vente » retirée). | L11 |

### `8-reprise-du-code-existant/database.md` (1)

| Ligne | Texte | Ce qui doit changer | Lot |
|---|---|---|---|
| 37 | … nnage en centimes, six activités cochées et « Je vends moi-même ici », code d'activité et sa nomenclature, liste des terri … | Migration d'`etablissements` : retirer « et « Je vends moi-même ici » » (colonne jamais créée). | L03 |

### `8-reprise-du-code-existant/tests-feature-1.md` (3)

| Ligne | Texte | Ce qui doit changer | Lot |
|---|---|---|---|
| 42 | … s même le propriétaire, qui a pourtant tous les droits sauf celui de vendre : un document émis, un paiement, une clôture ou un rel … | `GestesToujoursRefusesTest` : la description « tous les droits sauf celui de vendre » et le commentaire du test changent ; L04 n'est plus « rien d'autre ». | L01, L04 |
| 51 | \| `tests/Feature/Authorization/ProprietaireSansVenteConcurrenceTest.php` \| adapter \| L12 \| vérifie : Un adm … | `ProprietaireSansVenteConcurrenceTest` : ne suit plus « même changement » ; voir partie 4 (courses réécrites sur l'ancien propriétaire ; fichier renommé, p. ex. `VenteEtTransmissionConcurrenceTest`). | L12 (proposé : L04) |
| 52 | \| `tests/Feature/Authorization/ProprietaireSansVenteTest.php` \| adapter \| L12 \| vérifie : Le propriétaire s … | `ProprietaireSansVenteTest` : remplacer « ses refus deviennent ceux d'un établissement non coché » par le tri méthode par méthode de la partie 4 (fichier renommé, p. ex. `VenteDuProprietaireTest`). | L12 (proposé : L04) |

### `8-reprise-du-code-existant/tests-feature-2.md` (1)

| Ligne | Texte | Ce qui doit changer | Lot |
|---|---|---|---|
| 225 | … n vendeur ou un administrateur à qui on l'a cochée, le propriétaire, qui ne vend jamais, ne l'y a pas), elle ne … · L01 : « magasin » → … | `VenteSansStockTest` : « le propriétaire, qui ne vend jamais, ne l'y a pas » s'inverse (il l'a d'office) ; la ligne n'est plus « rien d'autre ». | L21 |

### `9-site-public/idees-des-pages.md` (2)

| Ligne | Texte | Ce qui doit changer | Lot |
|---|---|---|---|
| 216 | … s chiffres, ce qui y reste à faire, leurs caisses ; le propriétaire ne vend que là où il coche « Je vends moi-même ici ». » | Retirer « ; le propriétaire ne vend que là où il coche … » (contenu 42 du site public). | L110 |
| 217 | … t-equipe.md` (« ne vend que dans les établissements où il a coché »). | Retirer la citation source de `comptes-et-equipe.md` « ne vend que dans les établissements où il a coché ». | L110 |

### `9-site-public/idees-des-pages.json` (2)

| Ligne | Texte | Ce qui doit changer | Lot |
|---|---|---|---|
| 521 | … s chiffres, ce qui y reste à faire, leurs caisses ; le propriétaire ne vend que là où il coche « Je vends moi-même ici ».", | Même retrait dans « texte ». | L110 |
| 522 | … t-equipe.md` (« ne vend que dans les établissements où il a coché »).", | Même retrait dans « source » (régénérer le .json ou le .md, selon celui qui fait foi). | L110 |

## 3. Code existant : ce que le cahier 8 ne dit pas encore

Relevé en lecture seule dans `/home/user/piliqiediteur/`. Le code existant refuse **toujours** la vente au propriétaire (la case n'y existe pas) : plusieurs lignes de `cahier/8` notées « rien d'autre : il suit déjà la maquette et les règles » deviennent fausses. Elles ne contiennent aucune des formules cherchées ; elles sont donc en plus des comptes de la partie 0. Recherche par motifs : la CI dira s'il reste un test qui suppose le refus sans l'écrire.

### 3.1 Code à changer

| Fichier | Ce qui change | Ligne du cahier 8 |
|---|---|---|
| `app/Domain/Authorization/PermissionRegistry.php` (l. 21-22, 399, 407, 522) | `duProprietaire()` retire `deVente()` : le propriétaire reçoit tout ce que son type ouvre ; `deVente()` reste (cases des membres). Attention : voir point P1 | `app-domain-autres.md:49` (L04, « ajoute » seulement) |
| `app/Models/User.php` (l. 52, 835, 956, 985) | droits du propriétaire et tenue d'une caisse | `app-http-console-et-autres.md:149` (L04) |
| `app/Domain/Facturation/Support/GardesDeLaVente.php` (l. 13-14, 51, et `auteurQuiNeVendPas`) | retirer le rôle propriétaire de la garde ; récrire `MESSAGE` ; dans un cabinet, son propriétaire et ses membres avec « Facturer » doivent passer (la garde refuse aujourd'hui par le seul rôle) ; l'exception du brouillon d'un administrateur devenu propriétaire perd son objet | `app-domain-facturation.md:165` (L21, « rien d'autre ») |
| `app/Domain/Tenancy/Actions/AccepterLaTransmissionDeLaProprieteAction.php` (l. 63, 165) | écrit les cases de l'ancien propriétaire avec `duProprietaire()` : écrire explicitement « tout sauf `deVente()` », sinon il garde la vente sans que personne la coche | `app-domain-tenancy.md:7` (L12, « rien d'autre ») |
| `app/Filament/Societe/Pages/AccepterLaTransmission.php:72` | retirer « sauf celui de vendre » du texte affiché | `app-filament.md:153` (L12) |
| `app/Policies/ClotureCaissePersonnellePolicy.php:19` | le propriétaire a une caisse (hors cabinet) | `app-http-console-et-autres.md:155` (L24, « rien d'autre ») |
| Commentaires seuls : `ControleDesDroits.php:36`, `RoleSociete.php:12-13`, `EmettreLaFactureRectificativeAction.php:31-33`, `RegulariserUneExonerationNonProuveeAction.php:41`, `ClotureCaissePersonnelle.php:21`, `CocheLesAutorisationsDeMagasin.php:24`, `FicheDuMembre.php:264`, migrations `factures` (l. 12) et `paiements` (l. 22) | réécrire le commentaire là où il dit que le propriétaire ne vend pas (le relire : certains ne font que nommer `deVente()`) | lignes de chaque fichier dans `cahier/8` |

### 3.2 Tests existants à changer (hors les deux fichiers de la partie 4)

**Refus du propriétaire à inverser ou à retirer (assertions).**

| Test | Ligne du cahier 8 | Lot |
|---|---|---|
| `tests/Feature/Authorization/AutorisationsDesRolesTest.php` | `tests-feature-1.md:26` | L04 « rien d'autre » |
| `tests/Feature/Authorization/AutorisationsSelonLeTypeTest.php` | `tests-feature-1.md:27` | L09 |
| `tests/Feature/CaisseSecurisee/FonctionsDeGardeTest.php` | `tests-feature-1.md:83` | L03 « rien d'autre » |
| `tests/Feature/Facturation/ExonerationNonProuveeTest.php` | `tests-feature-2.md:46` | L21 « rien d'autre » |
| `tests/Feature/Facturation/RegularisationDUneFactureTest.php` | `tests-feature-2.md:68` | L21 « rien d'autre » |
| `tests/Feature/Facturation/FermerSaCaisseActionTest.php` | `tests-feature-2.md:53` | L24 « rien d'autre » |
| `tests/Feature/Societe/TransfererProprieteTest.php` | `tests-feature-2.md:212` | L12 « rien d'autre » |
| `tests/Feature/Societe/CreerEtablissementActionTest.php` | `tests-feature-2.md:182` | L11 « rien d'autre » |
| `tests/Feature/Stock/VenteSansStockTest.php` | `tests-feature-2.md:225` | L21 « rien d'autre » |
| `tests/Browser/Parcours/RegularisationEtRelancesTest.php` | `tests-browser.md:60` | L27 « rien d'autre » |
| `tests/Browser/inventaire-des-actions.php` | `tests-browser.md:93` | L86 « rien d'autre » |
| `tests/Unit/matrice-des-decisions.php` | `tests-unit-et-appuis.md:109` | L50 |

**Montage ou commentaire « le propriétaire ne vend pas » : à relire (l'assertion peut rester, un écran du propriétaire montre désormais les gestes de vente).**

| Test | Ligne du cahier 8 | Lot |
|---|---|---|
| `tests/Feature/Authorization/ActionsHorsEcranTest.php` | `tests-feature-1.md:24` | L04 « rien d'autre » |
| `tests/Feature/Authorization/ControleDesDroitsTest.php` | `tests-feature-1.md:32` | L04 « rien d'autre » |
| `tests/Feature/Authorization/DevisPolicyTest.php` | `tests-feature-1.md:33` | L04 « rien d'autre » |
| `tests/Feature/Authorization/GestesToujoursRefusesTest.php` | `tests-feature-1.md:42` | L04 « rien d'autre » |
| `tests/Feature/Facturation/BordereauDetaxeTest.php` | `tests-feature-2.md:14` | L21 « rien d'autre » |
| `tests/Feature/Facturation/EmettreEtEncaisserTest.php` | `tests-feature-2.md:36` | L22 « rien d'autre » |
| `tests/Feature/Facturation/FacturePolicyTest.php` | `tests-feature-2.md:51` | L21 « rien d'autre » |
| `tests/Feature/Facturation/PreuvesOperationTest.php` | `tests-feature-2.md:64` | L21 « rien d'autre » |
| `tests/Feature/Facturation/RemisesEtPrixTest.php` | `tests-feature-2.md:71` | L16 « rien d'autre » |
| `tests/Feature/Filament/AFaireDuMagasinTest.php` | `tests-feature-2.md:90` | L29 « rien d'autre » |
| `tests/Feature/Filament/ActionsForgeesTest.php` | `tests-feature-2.md:91` | L06 « rien d'autre » |
| `tests/Feature/Filament/EReportingResourceTest.php` | `tests-feature-2.md:104` | L01 |
| `tests/Feature/Filament/EnregistrementFiscalResourceTest.php` | `tests-feature-2.md:107` | L01 |
| `tests/Feature/Filament/FacturesAEncaisserTest.php` | `tests-feature-2.md:113` | L29 « rien d'autre » |
| `tests/Feature/Filament/FacturesApercuWidgetTest.php` | `tests-feature-2.md:114` | L29 « rien d'autre » |
| `tests/Feature/Filament/FicheDUneFactureTest.php` | `tests-feature-2.md:117` | L21 « rien d'autre » |
| `tests/Feature/Societe/FacturesAEncaisserDeLaSocieteTest.php` | `tests-feature-2.md:186` | L36 « rien d'autre » |
| `tests/Feature/Societe/FermerEtRouvrirMagasinConcurrenceTest.php` | `tests-feature-2.md:187` | L11 « rien d'autre » |
| `tests/Feature/Societe/MagasinResourceTest.php` | `tests-feature-2.md:200` | L11 « rien d'autre » |
| `tests/Feature/Societe/PorteDeValidationTest.php` | `tests-feature-2.md:205` | L09 « rien d'autre » |
| `tests/Feature/Tenancy/IsolationDesSocietesTest.php` | `tests-feature-2.md:242` | L03 « rien d'autre » |
| `tests/Feature/Tenancy/MagasinEnLectureSeuleTest.php` | `tests-feature-2.md:245` | L11 « rien d'autre » |
| `tests/Feature/Tenancy/TracabiliteDesVentesTest.php` | `tests-feature-2.md:259` | L21 « rien d'autre » |
| `tests/Browser/Parcours/ExonerationNonProuveeTest.php` | `tests-browser.md:38` | L21 « rien d'autre » |

**À garder (la règle ne change pas pour ces comptes) ; vérifier seulement l'appel à `duProprietaire()` ou le message de la garde.**

| Test | Ligne du cahier 8 | Lot |
|---|---|---|
| `tests/Feature/Cabinets/AccesDeLExpertComptableTest.php` | `tests-feature-1.md:56` | L50 |
| `tests/Feature/Cabinets/AccesDuCollaborateurChezLeClientTest.php` | `tests-feature-1.md:57` | L49 « rien d'autre » |
| `tests/Feature/Cabinets/AutorisationsDuCabinetTest.php` | `tests-feature-1.md:58` | L49 « rien d'autre » |
| `tests/Feature/Charges/DroitsSurLesChargesTest.php` | `tests-feature-1.md:114` | L50 |
| `tests/Feature/Societe/AdministrateursTest.php` | `tests-feature-2.md:171` | L12 « rien d'autre » |
| `tests/Feature/Societe/AutorisationsDesMembresTest.php` | `tests-feature-2.md:175` | L12 « rien d'autre » |
| `tests/Feature/Societe/ChangementDeRoleTest.php` | `tests-feature-2.md:178` | L12 « rien d'autre » |
| `tests/Feature/Tenancy/TracabiliteDesVentesConcurrenceTest.php` | `tests-feature-2.md:258` | L21 « rien d'autre » |
| `tests/Browser/TestCaseDuNavigateur.php` | `tests-browser.md:91` | L01 |
| `tests/Browser/Parcours/EmettreEtEncaisserTest.php` | `tests-browser.md:36` | L22 « rien d'autre » |
| `tests/Browser/Parcours/AntillesUnSeulTerritoireTest.php` | `tests-browser.md:23` | L02 « rien d'autre » |

La liste du deuxième et du troisième groupe vient des commentaires et des appels : chaque fichier se relit au lot, sans présumer de ses assertions.

## 4. `ProprietaireSansVente*` : tri méthode par méthode (code existant)

Ces changements viennent de la décision de l'éditeur, pas d'un test qui échoue : la règle 4 du protocole les permet parce que la règle métier change.

| Méthode de `tests/Feature/Authorization/ProprietaireSansVenteTest.php` | Sort |
|---|---|
| `test_le_proprietaire_n_a_aucune_autorisation_de_vente_dans_aucun_de_ses_magasins` | Inverser : il les a toutes dans chacun (le refus d'un établissement non vérifié reste celui de l'établissement) |
| `…_n_ouvre_pas_la_caisse_et_n_a_pas_de_caisse_personnelle` | Inverser : il ouvre la caisse et a la sienne ; cas cabinet : ni l'une ni l'autre |
| `…_ne_voit_aucun_bouton_de_vente_a_l_ecran` | Inverser, et le geste en navigateur |
| `…_ne_vend_pas_par_livewire` | Inverser |
| `…_ne_vend_pas_par_l_action_appelee_directement` | Inverser |
| `test_une_demande_fabriquee_au_nom_du_proprietaire_est_refusee` | Remplacer par la même demande forgée jouée par un compte sans la vente (administrateur non coché), toujours refusée |
| `…_garde_la_consultation_la_cloture_du_jour_la_fermeture_d_une_caisse_la_contre_passation_et_l_envoi` | Garder |
| `…_contre_passe_un_paiement_mais_n_enregistre_pas_le_bon_paiement` | Inverser : il enregistre le bon paiement |
| `…_n_utilise_pas_un_bon_d_avoir_sur_un_ticket_impaye` | Inverser : il l'utilise |
| `…_fait_les_avoirs_et_les_devis` | Garder |
| `…_note_une_preuve_d_exoneration_et_un_bordereau_de_detaxe` | Garder |
| `…_coche_les_autorisations_de_vente_d_un_vendeur_et_d_un_administrateur` | Garder (c'est la seconde moitié de la décision) |
| `test_la_base_refuse_une_vente_ou_un_encaissement_signe_au_nom_du_proprietaire` | Inverser : la base accepte ; le même refus se teste au nom de l'expert-comptable et d'un compte d'un cabinet chez un client |
| `test_la_base_refuse_une_facture_ou_un_paiement_au_nom_du_proprietaire_mais_pas_sa_contre_passation_ni_son_avoir` | Inverser, même report des refus |
| `test_chaque_autorisation_du_registre_est_classee_vente_ou_hors_vente` | Garder le classement ; la dernière égalité devient « toutes sauf `charges.valider` » |

| Méthode de `ProprietaireSansVenteConcurrenceTest.php` | Sort |
|---|---|
| `test_une_vente_et_la_transmission_de_la_propriete_au_vendeur_simultanees_ne_signent_jamais_une_vente_du_proprietaire` | La prémisse tombe (le nouveau propriétaire vend). Réécrire la course sur l'**ancien** propriétaire, qui perd la vente à la transmission : sa vente passe avant, ou est refusée après, jamais pendant |
| `test_une_vente_ecrite_en_base_pendant_la_transmission_a_son_auteur_l_attend_puis_est_refusee` | La base ne refuse plus le propriétaire et ne garde pas un administrateur non coché : la transmission n'est plus un cas de refus en base. Le verrou FOR SHARE de la garde reste à tester avec un rôle qu'elle refuse ; à concevoir au lot |

Ajouter aussi, à chaque lot concerné (protocole, point 3) : propriétaire vend dans un établissement neuf sans rien cocher ; isolation (jamais dans une autre société) ; une seule caisse ouverte à la fois pour lui ; après transmission, le nouveau vend, l'ancien non tant qu'il n'est pas coché ; cabinet : propriétaire facture, membre sans puis avec « Facturer », jamais chez un client ; en navigateur.

## 5. Plan `plan-parties/`

### 5.1 Découpage et fichiers des parties d'essai (39)

#### `decoupage/etablissement.json` (6)

| Ligne | Texte | Ce qui doit changer |
|---|---|---|
| 109 | … ut vendre dans l'établissement : responsable, vendeur, propriétaire seulement là où il a coché « Je vends moi-même ici », administrateur ou obs … | Note d'accès : remplacer « propriétaire seulement là où il a coché « Je vends moi-même ici » » par « propriétaire (d'office) » ; le reste inchangé. |
| 406 | … ut vendre dans l'établissement : responsable, vendeur, propriétaire seulement là où il a coché « Je vends moi-même ici », administrateur ou obs … | Note d'accès : remplacer « propriétaire seulement là où il a coché « Je vends moi-même ici » » par « propriétaire (d'office) » ; le reste inchangé. |
| 526 | … ut vendre dans l'établissement : responsable, vendeur, propriétaire seulement là où il a coché « Je vends moi-même ici », administrateur ou obs … | Note d'accès : remplacer « propriétaire seulement là où il a coché « Je vends moi-même ici » » par « propriétaire (d'office) » ; le reste inchangé. |
| 624 | … ut vendre dans l'établissement : responsable, vendeur, propriétaire seulement là où il a coché « Je vends moi-même ici », administrateur ou obs … | Note d'accès : remplacer « propriétaire seulement là où il a coché « Je vends moi-même ici » » par « propriétaire (d'office) » ; le reste inchangé. |
| 1095 | … ut vendre dans l'établissement : responsable, vendeur, propriétaire seulement là où il a coché « Je vends moi-même ici », administrateur ou obs … | Note d'accès : remplacer « propriétaire seulement là où il a coché « Je vends moi-même ici » » par « propriétaire (d'office) » ; le reste inchangé. |
| 3576 | "chemin": "en-cours/images-module-1/B-cocher-je-vends.html", | Retirer l'écran `B-cocher-je-vends.html` de la partie « Équipe de l'établissement ». |

#### `sortie/etablissement/factures.md` (9)

| Ligne | Texte | Ce qui doit changer |
|---|---|---|
| 31 | … s aux gestes de vente : le responsable, le vendeur, le propriétaire seulement là où il a coché « Je vends moi-même ici » (« Je facture moi-même … | Accès : « le propriétaire (d'office) » ; retirer les deux noms de la case ; dans un cabinet : propriétaire d'office, membre avec « Facturer ». |
| 60 | … ompte autorisé à vendre ici (propriétaire : « Je vends moi-même ici »), jamais un compte d'un cabinet chez un client ; act … | Retirer « (propriétaire : « Je vends moi-même ici ») » des gardes. |
| 101 | … fication, suppression d'un brouillon \| avec « Je vends moi-même ici » \| si les autorisations de vente sont cochées (jamais … | Colonne P : « oui ». |
| 102 | … ise d'un modèle, émission d'un brouillon à prix fixé \| avec la case vente \| `vente.remises_et_prix` (précochée) et la vente coch … | Colonne P : « avec la case vente » devient « oui ». |
| 103 | … cket en facture, régulariser, « Annuler et refaire » \| avec la case vente \| vente et `avoir.creer` \| oui \| vente et `avoir.creer … | Colonne P : « oui ». |
| 105 | \| Rembourser la détaxe, encaisser \| avec la case vente \| si `paiement.creer` \| oui \| les siennes (précoché) \| … | Colonne P : « oui ». |
| 109 | … n cabinet, facturent le propriétaire avec « Je facture moi-même ici » et le membre à qui il coche « Facturer » (`cabinets. … | « facturent le propriétaire (d'office) et le membre à qui il coche « Facturer » ». |
| 116 | … ions/EmettreFactureAction.php` (refus de l'émission du propriétaire sans « Je vends moi-même ici »), `Facture`, `LigneFacture`, `Fac … | `EmettreFactureAction` : retirer « refus de l'émission du propriétaire sans … » des adaptations de L21 (au contraire, lever le refus existant). |
| 140 | - Cabinet : propriétaire sans « Je facture moi-même ici » refusé ; membre sans puis avec  … | Test cabinet : « propriétaire sans la case refusé » devient « propriétaire permis d'office » ; « membre sans puis avec « Facturer » » reste. |

#### `sortie/etablissement/factures.donnees.md` (3)

| Ligne | Texte | Ce qui doit changer |
|---|---|---|
| 38 | … (colonne)` (refuse un auteur `expert_comptable`, et un propriétaire sans « Je vends moi-même ici » quand le geste vend), `jour_de_l_ … | `garde_auteur_de_l_etablissement` : ne refuse plus que l'expert-comptable déclaré (et le compte d'un cabinet chez un client) ; retirer le propriétaire sans la case. |
| 124 | … umero) : refuse un auteur expert-comptable déclaré, un propriétaire sans « Je vends moi-même ici » dans cet établissement (case de s … | `factures_garde_emission` : retirer le refus du propriétaire et la parenthèse sur la colonne (elle la place dans `affectations`, `cahier/2` dans `etablissements` : les deux disparaissent). |
| 144 | … particulier avec sa fiche refusés ; net à payer faux ; propriétaire sans « Je vends moi-même ici » ; expert-comptable déclaré qui ve … | Test SQL : retirer « propriétaire sans « Je vends moi-même ici » » des cas refusés ; l'ajouter aux cas permis. |

#### `sortie/etablissement/factures.donnees-3.md` (2)

| Ligne | Texte | Ce qui doit changer |
|---|---|---|
| 34 | … etablissement \| comptes de l'établissement, « Je vends moi-même ici », autorisations (vendre, remises, noter les preuves e … | Colonnes lues d'`affectations` : retirer « « Je vends moi-même ici » ». |
| 187 | … ues` du motif (E21.4) et colonne de la case « Je vends moi-même ici » d'`affectations` : à nommer par leurs parties. | Point ouvert : retirer « colonne de la case … d'`affectations` : à nommer » (le reste du point demeure). |

#### `sortie/etablissement/factures.ecrans.md` (1)

| Ligne | Texte | Ce qui doit changer |
|---|---|---|
| 28 | … s de vente, du propriétaire seulement là où « Je vends moi-même ici » est cochée, d'un administrateur ou d'un observateur  … | Clé « vente » : « du propriétaire seulement là où … est cochée » devient « du propriétaire d'office ». |

#### `sortie/etablissement/tableau-de-bord.md` (11)

| Ligne | Texte | Ce qui doit changer |
|---|---|---|
| 40 | - tableau de bord : E11.1 (responsable ; propriétaire sans « Je vends moi-même ici »), E11.2 (vendeur), N6.15 (respons … | Écrans E11.1 et N9.8 : retirer « propriétaire sans la case » et « propriétaire qui ne vend pas » (N9.8 devient le cas d'un propriétaire qui vend). |
| 77 | \| Propriétaire avec « Je vends moi-même ici » \| selon ses gestes, « Caisse » et « Nouvelle facture … | Ligne « Propriétaire » seule (retirer « avec « Je vends moi-même ici » »). |
| 78 | \| Propriétaire sans cette case \| ni « Caisse » ni « Nouvelle facture » (`comptes-et-equipe.md:33`) ; « Nouveau devis », « Facture  … | Supprimer la ligne « Propriétaire sans cette case ». |
| 84 | … établissement \| « Nouvelle facture » avec « Je facture moi-même ici » ou « Facturer » ; jamais « Caisse », « Nouveau devis … | Cabinet : « Nouvelle facture » pour le propriétaire (d'office) ou le membre avec « Facturer ». |
| 90 | P+ et P− : propriétaire avec et sans « Je vends moi-même  … | Légende : « P : propriétaire » (P+ et P− disparaissent). |
| 92 | \| Gestes \| P+ \| P− \| AT \| AS \| R \| V \| O \| C \| | En-tête : une seule colonne P ; retirer la colonne P− des lignes 93 à 108. |
| 98 | \| N2 « Caisse » \| oui \| non \| case de vente \| case de vente \| oui \| oui \| case de vente \| non \| | N2 « Caisse » : P = oui. |
| 99 | \| N3 « Nouvelle facture » \| oui \| non (`comptes-et-equipe.md:33`) \| case de vente \| case de vente \| oui \| oui \| case de vente \| «  … | N3 « Nouvelle facture » : P = oui. |
| 107 | \| N13 \| garde du geste visé \| vente refusée (point ouvert 21) \| garde \| garde \| garde \| garde \| garde \| garde \| | N13 : P = garde du geste visé (plus de « vente refusée (point ouvert 21) »). |
| 128 | … nt le choix du régime, et sans « TVA en temps réel » ; propriétaire sans « Je vends moi-même ici » : ni « Caisse », ni « Nouvelle fa … | Tests : retirer « propriétaire sans la case : ni « Caisse »… » ; ajouter : le propriétaire a ces raccourcis et ces « À faire » sans rien cocher. |
| 176 | 21. Propriétaire sans « Je vends moi-même ici » : N9.8 (`images-module-09-exemple … | **Point ouvert 21 clos** par la décision : N9.8 et E11.1 sont justes (« Nouvelle facture », « Émettre », « Facturer » au propriétaire). |

#### `sortie/etablissement/tableau-de-bord.donnees.md` (2)

| Ligne | Texte | Ce qui doit changer |
|---|---|---|
| 20 | … e son geste ; ni « Caisse » ni « Nouvelle facture » au propriétaire sans « Je vends moi-même ici » ; « Facture d'achat » avec « Reve … | Retirer « ni « Caisse » ni « Nouvelle facture » au propriétaire sans la case ». |
| 81 | … lissement/equipe-de-l-etablissement \| rôle, « Je vends moi-même ici », cases \| « Bonjour », chaque garde \| `tableau-de-bor … | Colonnes lues : retirer « « Je vends moi-même ici » ». |

#### `sortie/etablissement/tableau-de-bord.ecrans.md` (3)

| Ligne | Texte | Ce qui doit changer |
|---|---|---|
| 85 | … arte d'un graphique. États : complet ; sans « Je vends moi-même ici » ; carte d'un graphique. | États d'E11.1 : retirer « sans « Je vends moi-même ici » ». |
| 87 | - Écart de la maquette : la page du propriétaire sans « Je vends moi-même ici » lui donne « Émettre » et « Factur … | Supprimer l'écart : la page du propriétaire avec « Émettre » et « Facturer » est juste (point ouvert 21 clos). |
| 126 | - Qui le voit : propriétaire qui ne vend pas, établissement « Objets d'occasion ». États : dépô … | « Qui le voit : propriétaire qui ne vend pas » : « propriétaire » (l'image reste juste si elle ne montre aucune case). |

#### `sortie/etablissement/tableau-de-bord.ecrans-2.md` (2)

| Ligne | Texte | Ce qui doit changer |
|---|---|---|
| 328 | - Qui le voit : propriétaire qui ne vend pas (Rennes, Chantiers). États : propriétaire qui ne v … | N9.8 : « Qui le voit : propriétaire » ; « Caisse » lui est ouverte : image à revoir (dessinée « sans Caisse »). |
| 329 | … a maquette : « Nouvelle facture » est dessinée pour ce propriétaire sans « Je vends moi-même ici » ; le code suit `comptes-et-equipe … | « Nouvelle facture » est juste : retirer la justification par la case ; l'écart ne porte plus que sur « Caisse » à ajouter (point ouvert 21 clos). |

`parties/` est l'assemblage de `sortie/` (`outils/assembler.py` y recopie les règles) : ne rien y éditer, réassembler après correction. `donnees/tables-par-partie.tsv`, `decoupage/autres.json`, `societe.json`, `cabinet.json` et `sortie/societe/charges*` : aucune mention. `factures.ecrans.md:35` et les écrans « avec les autorisations de vente » restent justes. Aucun `*.regles.json` de `sortie/` ne cite une ligne de la case.

Rappel : les fichiers de `sortie/` changent vite (passe de corrections en cours) : reprendre les numéros par la recherche avant d'éditer (dernier passage : 22/12, après le partage de `tableau-de-bord.ecrans.md` en deux fichiers).

### 5.2 Données dérivées (111) : corriger la source, puis régénérer

| Fichier dérivé | Source à corriger | Outil |
|---|---|---|
| `donnees/lignes-regles.tsv`, `regles-par-partie.tsv` | `.claude/rules/` | `outils/lignes.py`, `outils/appliquer_decoupage.py` |
| `donnees/parties.json`, `ecrans-par-partie.tsv` | `decoupage/etablissement.json` | `outils/appliquer_decoupage.py` |
| `donnees/tables.json` | `cahier/2-base-de-donnees/etablissements.md` | `outils/tables.py` |
| `donnees/donnees-par-ecran.jsonl`, `donnees/parties/*.ecrans.json` | pages de la maquette | `outils/donnees_ecrans.py`, `outils/fiche_ecrans.py` |

Attention : `appliquer_decoupage.py` range chaque ligne par son numéro (`fichier.md:ligne`) : retirer une ligne de règle décale les suivantes, donc les `ids` des découpages et des `*.regles.json`.

Lignes des règles copiées (identiques dans `lignes-regles.tsv` et `regles-par-partie.tsv`, 19 lignes chacun) :

| Ligne du .tsv | Règle copiée |
|---|---|
| 206 | `achats-et-stock.md:68` |
| 481 | `cabinets.md:25` |
| 573 | `caisse-et-clotures.md:18` |
| 1033 | `comptes-et-equipe.md:32` |
| 1034 | `comptes-et-equipe.md:33` |
| 1035 | `comptes-et-equipe.md:34` |
| 1036 | `comptes-et-equipe.md:35` |
| 1055 | `comptes-et-equipe.md:54` |
| 1093 | `comptes-et-equipe.md:92` |
| 1104 | `comptes-et-equipe.md:103` |
| 1364 | `demonstration.md:26` |
| 1855 | `emails-audit-fichiers.md:38` |
| 2438 | `integrations-et-paiement-en-ligne.md:34` |
| 3313 | `paiements-et-avoirs.md:31` |
| 3484 | `prix-et-tva.md:69` |
| 3734 | `societe-et-etablissements.md:21` |
| 3814 | `societe-et-etablissements.md:103` |
| 3830 | `tableau-de-bord.md:13` |
| 3850 | `tableau-de-bord.md:33` |

Non comptées, car la règle ne change pas : ligne 1039 (`comptes-et-equipe.md:38`, l'administrateur ne vend que si on le lui coche) et la ligne de `comptes-et-equipe.md:107` (ancien propriétaire, point P1).

- `donnees/parties.json` : lignes 4951, 5268, 5396, 5498, 6005 (notes d'accès).
- `donnees/ecrans-par-partie.tsv` : ligne 1496 (écran `B-cocher-je-vends`, à retirer).
- `donnees/tables.json` : lignes 15696 (« ce_qui_change »), 15861 et 15865 (colonne `proprietaire_vend`, à retirer).

`donnees/donnees-par-ecran.jsonl` (32 lignes, une par page de la maquette) :

| Ligne | Page |
|---|---|
| 83 | `images-module-2/L2-lien-vente-mot-de-passe` |
| 84 | `images-module-2/L2-lien-vente` |
| 1492 | `images-module-1/B-autorisations-observateur` |
| 1493 | `images-module-1/B-autorisations-vendeur-occasion` |
| 1494 | `images-module-1/B-autorisations-vendeur` |
| 1495 | `images-module-1/B-cocher-je-vends` |
| 1496 | `images-module-1/B-equipe` |
| 1497 | `images-module-1/C1-refus-caisse-ouverte` |
| 1498 | `images-module-1/C2-refus-mot-de-passe` |
| 1499 | `images-module-1/N1-creer-compte-dans-etablissement-role-identifiant-apres` |
| 1500 | `images-module-1/N1-creer-compte-dans-etablissement-role-identifiant` |
| 1501 | `images-module-1/N1-nommer-responsable-vendeur-ou-observateur-confir-apres` |
| 1502 | `images-module-1/N1-nommer-responsable-vendeur-ou-observateur-confir` |
| 1503 | `images-module-1/N1-reactiver-compte-suspendu-confirmation-apres` |
| 1504 | `images-module-1/N1-reactiver-compte-suspendu-confirmation` |
| 1505 | `images-module-1/N1-retirer-compte-societe-confirmation-apres` |
| 1506 | `images-module-1/N1-retirer-compte-societe-confirmation` |
| 1507 | `images-module-1/N1-suspendre-compte-etablissement-confirmation-apres` |
| 1508 | `images-module-1/N1-suspendre-compte-etablissement-confirmation` |
| 1509 | `images-module-1b/N1.3-equipe-etablissement-apres-redonner-acces-vidal` |
| 1510 | `images-module-1b/N1.3-equipe-redonner-l-acces` |
| 2746 | `images-module-1/A-creation-etape-3` |
| 2747 | `images-module-1/A-creation-etape-4` |
| 2751 | `images-module-1/A-modification-decocher-occasion` |
| 2752 | `images-module-1/A-modification-decocher-revente` |
| 2753 | `images-module-1/A-modification` |
| 2755 | `images-module-1/C3-refus-activite-utilisee` |
| 2765 | `images-module-24/E24.5-creation-derniere-etape-apres-la-validation` |
| 2766 | `images-module-24/E24.5-creation-derniere-etape-avant-la-validation` |
| 2798 | `images-module-09/N9.12-fiche-gestion-etablissement-bouton-gerer-apres` |
| 2799 | `images-module-09/N9.12-fiche-gestion-etablissement-bouton-gerer` |
| 3462 | `images-module-2/T3-transmission-acceptee` |

`donnees/parties/*.ecrans.json` (32 lignes) :

| Fichier | Lignes | Écrans |
|---|---|---|
| `donnees/parties/acces/inscription.ecrans.json` | 1106, 1133 | L2 (page du lien) |
| `donnees/parties/etablissement/equipe-de-l-etablissement.ecrans.json` | 24, 25, 37, 53, 57, 501, 503, 529, 785, 802, 816, 983, 997, 1005, 1007, 1243, 1260, 1266, 1648, 1662 | B, C1, C2, N1, N1.3 |
| `donnees/parties/societe/comptes.ecrans.json` | 2461 | T3 (transmission acceptée : carte « Cochez … ») |
| `donnees/parties/societe/etablissements.ecrans.json` | 66, 156, 159, 165, 692, 738, 1717, 4664, 4714 | A (création, fiche), C3, E24.5, N9.12 |

Écrans de la maquette à retirer (ils n'existent que pour la case, vérifié dans les pages) : `B-cocher-je-vends`, `C1-refus-caisse-ouverte`, `C2-refus-mot-de-passe` (`images-module-1/`). Les autres pages de la liste restent, sans la carte ou l'étape. Le dessin de la maquette est hors de ce relevé.

Copies de travail et étude précédente, non comptées : `donnees/parties-etude/`, `decoupage/avant-critique/`, `decoupage/societe-travail/`, `outils-autres/essai/`, `travail*/` (dont les essais SQL `essai-factures.sql`, qui posent `etablissements.proprietaire_vend` : à ne pas reprendre dans la phase des tables).

### 5.3 Comptes rendus de relecture (sans changement, 21)

| Fichier | Lignes |
|---|---|
| `sortie/etablissement/factures.relecture.json` | 54, 56 |
| `sortie/etablissement/factures.relecture.md` | 57, 101, 103, 157 |
| `sortie/etablissement/factures.corrections.md` | 24 |
| `sortie/etablissement/tableau-de-bord.relecture.json` | 53, 54, 56, 128, 134 |
| `sortie/etablissement/tableau-de-bord.relecture.md` | 32, 52, 97, 99, 101, 155, 159 |
| `sortie/etablissement/tableau-de-bord.corrections.md` | 23, 32 |

Deux d'entre eux ont fixé le texte actuel des parties (R07 du tableau de bord, F07 des factures) : la passe de corrections en cours ne doit pas le remettre.

## 6. Cahiers 6 et 7, gelés (115 lignes, relevées sans proposition de changement)

| Fichier | Nombre | Lignes |
|---|---|---|
| `6-correspondance-base-maquette.md` | 2 | 127, 305 |
| `7-tests-de-piliqi/module-01-socle.md` | 65 | 18, 1538, 1542, 7111, 7115, 7483, 7486, 8195, 8241, 8547, 8667, 8679, 8862, 8863, 8917, 9535, 9540, 9542, 9547, 9549, 9551, 9558, 10190, 10192, 10196, 10197, 10200, 10202, 10218, 10219, 10220, 10221, 10228, 10232, 10252, 10266, 10286, 10287, 10288, 10289, 10290, 10291, 10292, 10293, 10294, 10295, 10296, 10895, 10896, 11315, 14415, 14512, 14661, 15150, 15322, 15327, 15489, 15494, 15597, 15606, 15611, 15616, 15622, 15624, 16392 |
| `7-tests-de-piliqi/registre.md` | 2 | 566, 1782 |
| `7-tests-de-piliqi/tests-existants/0-index.md` | 1 | 34 |
| `7-tests-de-piliqi/tests-existants/Browser/IsolationTest.md` | 1 | 46 |
| `7-tests-de-piliqi/tests-existants/Browser/Parcours/AFaireTest.md` | 1 | 591 |
| `7-tests-de-piliqi/tests-existants/Browser/Parcours/EmettreEtEncaisserTest.md` | 1 | 213 |
| `7-tests-de-piliqi/tests-existants/Browser/Parcours/PuHtAfficheTest.md` | 1 | 61 |
| `7-tests-de-piliqi/tests-existants/Browser/Parcours/RegularisationEtRelancesTest.md` | 1 | 67 |
| `7-tests-de-piliqi/tests-existants/Browser/Parcours/TransmissionALaPlateformeTest.md` | 1 | 8 |
| `7-tests-de-piliqi/tests-existants/Feature/Authorization/AutorisationsDesRolesTest.md` | 1 | 41 |
| `7-tests-de-piliqi/tests-existants/Feature/Authorization/ControleDesDroitsTest.md` | 2 | 35, 147 |
| `7-tests-de-piliqi/tests-existants/Feature/Authorization/GestesToujoursRefusesTest.md` | 1 | 18 |
| `7-tests-de-piliqi/tests-existants/Feature/Authorization/ProprietaireSansVenteConcurrenceTest.md` | 6 | 1, 18, 22, 30, 52, 56 |
| `7-tests-de-piliqi/tests-existants/Feature/Authorization/ProprietaireSansVenteTest.md` | 16 | 1, 19, 42, 69, 99, 123, 147, 173, 202, 230, 253, 277, 301, 324, 346, 372 |
| `7-tests-de-piliqi/tests-existants/Feature/Facturation/ExonerationNonProuveeTest.md` | 1 | 136 |
| `7-tests-de-piliqi/tests-existants/Feature/Societe/CreerEtablissementActionTest.md` | 1 | 279 |
| `7-tests-de-piliqi/tests-existants/Feature/Societe/MagasinResourceTest.md` | 1 | 709 |
| `7-tests-de-piliqi/tests-existants/Feature/Societe/PorteDeValidationTest.md` | 1 | 116 |
| `7-tests-de-piliqi/tests-existants/Feature/Societe/TransfererProprieteTest.md` | 7 | 19, 25, 38, 55, 67, 549, 577 |
| `7-tests-de-piliqi/tests-existants/Feature/Tenancy/VerificationDeLIsolationTest.md` | 1 | 288 |
| `7-tests-de-piliqi/tests-generaux.md` | 1 | 45 |

## 7. Facturation du cabinet : où le cahier et le plan la décrivent (information, non comptée)

Ces textes ne nomment pas la case ; ils servent à l'étude « comme les experts-comptables ». Les lignes des parties d'essai qui la nomment pour le cabinet sont comptées en 5.1.

- `1-cahier-des-charges.md:1015` et `:1025` (E-M17-03, EF-M17-05) : forfait, abonnement mensuel, temps passé, proposés depuis la lettre de mission signée dans « Honoraires à facturer » ; facture ordinaire de l'établissement de facturation.
- `5-plan-de-construction.md:2604-2615` (L69), `:2613`, `:349`, `:4571` ; `:2135` (L46).
- `2-base-de-donnees/` : `honoraires_a_facturer.md`, `honoraires_dossier.md:41`, `lettres_mission.md`, `temps_passes.md`, `dossiers_cabinet.md:41`, `etablissements.md:122`, `0-index.md:363`.

## 8. Points à soumettre ou à surveiller

- **P1. Ancien propriétaire après une transmission.** Aujourd'hui : administrateur avec tout sauf la vente (`referentiel_autorisations_etablissement.md:92`, `comptes-et-equipe.md:38` et `:107`). La décision n'en dit rien ; la lecture cohérente est de le garder : il est alors un « autre membre », et le nouveau propriétaire coche. Piège dans le code : l'action de transmission écrit ses cases avec `duProprietaire()`, qui contiendrait désormais la vente.
- **P2. Qui coche.** La décision dit « lui coche les autorisations pour les autres membres » : lue comme confirmant le rôle du propriétaire, sans retirer les délégations existantes (responsable ou administrateur autorisé qui cochent, jamais au-delà des leurs). Rien n'a été relevé à changer là.
- **P3. Cabinet et garde en base.** La garde existante refuse le rôle propriétaire et le rôle de membre du cabinet : elle doit les laisser facturer dans l'établissement de **leur** cabinet, jamais chez un client (L46, L47, L69). Ni `factures.md:90` ni les fichiers d'essai ne disent encore la seconde condition pour un membre.
- **P4. Caisse d'office.** Tout propriétaire d'entreprise a désormais une caisse personnelle dès qu'il encaisse : les rappels « une caisse à la fois », clôture du jour et transmission s'appliquent à lui.
- **P5. Point ouvert 21 du tableau de bord** : clos par la décision (N9.8, E11.1 justes pour « Nouvelle facture »).
- **P6. Tableaux de couverture du cahier 5** (§ 4.1) : les rangs « § » des sections de `comptes-et-equipe.md`, `caisse-et-clotures.md` et `CLAUDE.md` bougent quand les règles changent ; à relever de nouveau.

## 9. Lignes trouvées par la recherche et écartées (faux positifs)

- « autorisations de vente » ou « hors vente » sans lien avec la case : `4-…:1090`, `:1215`, `:2123` ; `5-…:4550` ; `users.md:23`, `:31` ; `notifications.md:49` ; `paiements.md:50`, `:54` ; `enregistrements_fiscaux.md:51` et `factures.md:89` (noms de gardes, qui restent) ; `9-…/idees-des-pages.md:614`, `.json:1728`.
- « propriétaire » proche de « vendre » ou de « facture » sans la règle : `0-index.md:54` (nom d'une étude close) ; `4-…:10451` ; `5-…:539`, `:817`, `:2135`, `:2753` ; `app-domain-tenancy.md:82` ; `tests-feature-1.md:25` ; `tests-feature-2.md:109`, `:250` ; `9-…/pages-legales.md:306`.
- Listes de comptes (« propriétaire, administrateur, responsable, vendeur… ») : `decoupage/autres.json` ; `decoupage/etablissement.json:12`, `:65`, `:354`, `:689`, `:1190`, `:1260`, `:1528` ; `societe.json:612` ; `CONSIGNES.md:77` ; `sortie/societe/charges*` ; `sortie/etablissement/tableau-de-bord.md:21`, `:83` ; `factures.donnees.md:113` ; `sortie/etablissement/factures.md:96` (légende du tableau) ; `tableau-de-bord.relecture.md:57` ; `tableau-de-bord.donnees.md:123` ; `tableau-de-bord.ecrans-2.md:266`.
- Code existant : « ne vend pas » d'un établissement ou d'une société (`MessagesDuCreditDeTva`, `ContexteDeVente`, `RouvrirMagasinAction`, `Magasin`, migration `magasins`, `EReportingDesParticuliersTest`, `EcransSelonLeTypeTest`, `UnProduitUneLigneTest`, `TerritoireDuMagasinTest`, `FermerEtRouvrirMagasinTest`), `FactureNeSePasSupprimeTest` (nom de test), semis retiré par L01.
