# W30 : relevé dans le cahier et le plan, cabinet gratuit et seulement avec ses clients sur PILIQI

Relevé seulement : rien n'est modifié. Source : `etude-w20/travail/W28-abonnement/decision-editeur-23-12-gratuit-et-commission.md` (dernières sections) ; options a de Claude Q8 à Q11 et P10 (`decisions-de-claude.md`).

**Pour le cabinet, ce relevé remplace les lignes « G » de `releve-cahier-plan-etude.md`** : elles suivaient la lecture « gratuit sous condition d'un client abonné », abandonnée (celles qui n'ont plus d'objet sont au § 7). Les lignes « C » (commission) et « F » (paiement par lien au forfait) restent. Pour les écrans de la maquette, voir `releve-ecrans-cabinet.md` et `.tsv`.

- Chemins du cahier : sous `maquette/maquette-et-cahier/cahier/` ; chemins du plan : sous `plan-parties/`. Le script qui a produit ce fichier a relu chaque ligne citée et y a trouvé son motif.
- « Lot » : lot du plan de construction ; au cahier 5, le titre qui précède la ligne ; au découpage, les lots de la partie ; ailleurs, indicatif.
- « W29 » : « OUI » = même ligne au relevé du lot W29 (propriétaire qui vend) ; « info » = ligne que W29 cite sans la changer.
- Compte : **248 mentions** à changer (couples fichier et ligne) : 189 dans le cahier (1, 2, 4, 5, 8, 9) et 59 dans les sources du plan (découpage, partie d'essai, source des écrans). Non comptés : données régénérées (§ 4.2), cahiers gelés (§ 3), lignes vues sans changement (§ 7).

## 1. Résumé

| Sujet | Effet |
|---|---|
| Tables retirées | **Aucune** du cahier ni du plan : `dossiers_cabinet`, `invitations_cabinet`, `invitations_cabinet_etablissements`, `liens_cabinet`, `foyers_fiscaux`, `membres_foyer`, `equipes_dossier`, `pieces_dossier`, les tables de comptabilité des dossiers et `declarations_fiscales` servent encore les clients liés. |
| États retirés | `dossiers_cabinet.etat` : `non_lie` (valeur par défaut) et `invitation_en_cours` ; restent `lie` et `lien_termine`. |
| Valeurs retirées | `pieces_dossier.origine` = `plateforme_agreee` ; `lignes_facture_editeur.objet` = `espace_cabinet`. |
| Colonnes retirées | `invitations_cabinet.dossier_id` ; `dossier_id` de `dsn_societe`, `reglages_missions_societe`, `totaux_paie_mois`, `associes`, `decisions_associes`, `distributions`, avec leurs clés, leurs contraintes et deux requêtes de nuit par table. |
| Colonnes rendues obligatoires | `etablissement_id` de `dsn_societe`, `totaux_paie_mois`, `lignes_paie_mois`, `pieces_paie` ; `dossier_entreprise_id` d'un foyer fiscal ; `lien_id` d'un dossier d'entreprise ; `client_societe_id` et `lien_id` d'un foyer fiscal. |
| Parties changées | `cabinet/nouveau-dossier` (la création disparaît, la « Mise en place » reste) ; `cabinet/inviter-le-client` (plus une étape, sans dossier). |
| Boutons retirés | « Nouveau dossier » ; « Inviter sur PILIQI » depuis un dossier (il reste depuis la liste) ; « Abonnement » et « Changer le moyen de paiement » du cabinet (points ouverts 6 et 7). |
| Écrans retirés du plan | 18 : R13.3 « Nouveau dossier » ; les écrans d'un dossier non lié ou non relié (Synthèse, Échanges, TVA, livrables, conseil et IS) ; la demande de lien refusée d'un dossier ; les deux signatures hors de PILIQI ; à l'abonnement du cabinet, le passage à l'année, la résiliation et le changement de formule. Les pages « Abonnement » et « Factures » du cabinet se réécrivent, sans retrait du plan. |
| Fiche client tapée | Aucune colonne de `clients` ne change ; garde à ajouter : dans l'établissement d'un cabinet, fiche client de client et nouvelle facture seulement avec un lien actif. |

## 2. Cahier

#### `1-cahier-des-charges.md`

| Ligne | Texte | Ce qui doit changer | Lot | W29 |
|---|---|---|---|---|
| 180 | Deux sortes de dossiers dans l'espace cabinet : | Une seule sorte : le dossier d'un client lié (puis « au lien terminé »). | L48 |  |
| 183 | - **Dossier autonome** : la société n'utilise pas Piliqi. Le … | Puce retirée : un client hors de PILIQI n'a ni dossier, ni fiche client, ni facture. | L48 |  |
| 189 | 3. Piliqi rattache le dossier du cabinet à l'espace société ; l'historique déjà … | Le dossier naît à l'acceptation (ou se relie au dossier « au lien terminé » du même SIREN) ; aucun historique saisi avant par le cabinet à rattacher. | L48 |  |
| 225 | - RG-LI-08 : dossier autonome devenu lié : les piè … | Règle retirée (aucune pièce ni écriture saisie avant le lien). | L48 |  |
| 280 | … a société, exercice, statut de liaison (lié ou autonome), utilisateur. | « lié ou au lien terminé ». | L53 |  |
| 336 | ¦ Nouveau client ¦ Assistant pour sept types de clients, … | « Assistant pour sept types de clients » : l'assistant de création disparaît, la mise en place reste (point ouvert 4). | L53 |  |
| 343 | ¦ Dr A. K. ¦ Médecin, BNC ¦ Dossier autonome qui se relie ; TVA exonérée ; déclaration 2035 ¦ | Jeu d'essai : Dr A. K. devient un dossier lié dès son origine (point ouvert 8). | L76 |  |
| 420 | - E-M01-03 Assistant de création : SIREN, modèle de dossier, exercices, … | Écran retiré : aucune création manuelle de dossier. | L53 |  |
| 426 | ¦ EF-M01-01 ¦ Créer un dossier depuis le SIREN : raison sociale, adresse, forme juridi … | EF-M01-01 réécrite : le dossier naît à l'acceptation du lien ; identité lue dans la société liée ; plus de « proposer la liaison ». | L48 |  |
| 439 | ¦ EF-M01-14 ¦ Assistant « Nouveau client » : type (société à l'IS, commerce avec … | EF-M01-14 : l'assistant de création disparaît ; type, origine et missions passent dans la « Mise en place » (point ouvert 4). | L53 |  |
| 440 | … el, prélèvement SEPA, net-entreprises), invitation dans Piliqi, banque. Le dossier reste « en mise en … | EF-M01-15 : l'étape « invitation dans Piliqi » sort de la mise en place ; lettre de mission signée dans « Mon cabinet » ; vigilance du premier contact faite hors de PILIQI puis déposée. | L53 |  |
| 1025 | ¦ EF-M17-05 ¦ Honoraires : forfait, abonnement mens … | Honoraires facturés aux seuls clients liés ; aucune nouvelle facture après la fin du lien (les émises restent corrigeables par avoir, payables, relançables). | L69 | info |
| 1076 | - RG-M18-04 : un dossier autonome n'affiche aucun m … | Règle retirée (aucun dossier autonome). | L48 |  |
| 1193 | … cabinet tient, à part de la société, le dossier du foyer fiscal du dirigeant : ses pièces, dont les bul … | Ajouter : rattaché au dossier d'un client lié, dont il suit le lien (Q10). | L74 |  |
| 1205 | ¦ EF-M22-01 ¦ Créer un dossier « foyer fiscal » pro … | Le dossier « foyer fiscal » se crée depuis le dossier d'un client lié (Q10). | L74 |  |
| 1476 | ¦ Dossier autonome ¦ Dossier d'une société qui n'utilise p … | Entrée du glossaire retirée. | L48 |  |

#### `2-base-de-donnees/dossiers_cabinet.md`

| Ligne | Texte | Ce qui doit changer | Lot | W29 |
|---|---|---|---|---|
| 8 | … e qui change : S71 (dossiers par SIREN, liés ou non) ; S126 (états du dossier) ; S74 (coord … | « dossiers par SIREN, liés ou non » : seulement les clients liés. | L48 |  |
| 16 | - Source : S71 (dossiers par SIREN, liés ou non) ; S126 (états du dossier) ; S74 (coord … | Même correction. | L48 |  |
| 25 | ¦ `siren` ¦ char(9) ¦ oui ¦ — ¦ vide pour un foyer fiscal ¦ | `siren` gardé (unicité dans le cabinet), tiré de la société liée, jamais saisi. | L48 |  |
| 34 | ¦ `email` ¦ varchar(150) ¦ oui ¦ — ¦ saisi par le cabinet, ce que les registres ne donnent pas (S … | `email` : la source « saisi par le cabinet » avant tout lien ne vaut plus (point ouvert 2). | L48 |  |
| 38 | ¦ `etat` ¦ varchar(20) ¦ non ¦ non_lie ¦ non_lie, invitation_en_cours, lie ou … | États `non_lie` et `invitation_en_cours` et valeur par défaut retirés ; restent `lie` et `lien_termine`. | L48 |  |
| 39 | … oui ¦ — ¦ lien avec la société cliente, une fois lié ¦ | `lien_id` toujours rempli pour un dossier d'entreprise (foyer : point ouvert 3). | L48 |  |
| 40 | … eprise_id` ¦ bigint ¦ oui ¦ — ¦ pour un foyer fiscal : le dossier de l'entreprise du dirigea … | `dossier_entreprise_id` obligatoire pour un foyer (Q10) : contrainte à ajouter. | L74 |  |
| 41 | ¦ `etablissement_facturation_id` ¦ bigint ¦ non ¦ — ¦ établissement du … | NOT NULL, choisi « à la création » : qui le désigne à l'acceptation (point ouvert 1). | L48 | info |
| 44 | ¦ `cree_par` ¦ bigint ¦ non ¦ — ¦ compte du cabinet … | NOT NULL « compte du cabinet qui l'a créé » : plus de geste de création (point ouvert 2). | L48 |  |
| 45 | ¦ `cree_par_nom` ¦ varchar(255) ¦ non ¦ — ¦ nom du comp … | Même sort que `cree_par`. | L48 |  |
| 62 | - `dossiers_cabinet_etat_connu` : `etat IN ('non_lie', 'invitation_en_ … | Contrainte : `etat IN ('lie', 'lien_termine')`. | L48 |  |
| 63 | - `dossiers_cabinet_lien_d_un_dossier_lie` : `(etat IN ('lie', 'lien_termine')) = … | Devient `nature = 'foyer_fiscal' OR lien_id IS NOT NULL` (ou `lien_id` obligatoire partout, point ouvert 3). | L48 |  |
| 70 | - Créer un dossier ne lit jamais les sociétés inscrites ; seul le geste … | Phrase retirée : aucun geste de création ; rien ne lit les sociétés inscrites avant « Inviter » (Q8). | L48 |  |
| 72 | … établissement de facturation se choisit à la création du dossier, proposé d'office quand le cabinet n'en … | « se choisit à la création du dossier » : le dossier naît à l'acceptation (point ouvert 1). | L48 |  |

#### `2-base-de-donnees/foyers_fiscaux.md`

| Ligne | Texte | Ce qui doit changer | Lot | W29 |
|---|---|---|---|---|
| 25 | ¦ `client_societe_id` ¦ bigint ¦ oui ¦ — ¦ pont vers la soci … | Devient obligatoire : le foyer est rattaché au dossier d'un client lié (Q10). | L74 |  |
| 26 | ¦ `lien_id` ¦ bigint ¦ oui ¦ — ¦  ¦ | Devient obligatoire et suit le lien du dossier d'entreprise (Q10, point ouvert 3). | L74 |  |
| 44 | - `foyers_fiscaux_pont_entier` : `dirigeant_id IS NULL OR (client_soc … | Contrainte à réécrire : société cliente et lien toujours présents ; `dirigeant_id` reste facultatif. | L74 |  |

#### `2-base-de-donnees/invitations_cabinet.md`

| Ligne | Texte | Ce qui doit changer | Lot | W29 |
|---|---|---|---|---|
| 8 | - Ce qui change : vise le dossier ; ses établissements choisis sont dans … | L'invitation ne vise plus de dossier : SIREN et adresse seulement (Q8). | L48 |  |
| 15 | - État : à changer : vise le dossier ; ses établissements choisis sont dans … | Même correction. | L48 |  |
| 24 | ¦ `dossier_id` ¦ bigint ¦ non ¦ — ¦ dossier du cabine … | Colonne `dossier_id` retirée ; à l'acceptation, le dossier « au lien terminé » du même SIREN se relie, sinon il naît. | L48 |  |
| 45 | - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id) | Clé composée (societe_id, dossier_id) retirée. | L48 |  |
| 68 | select t.id from invitations_cabinet t join dossiers_cabinet r on r.id = t.dossier_id where r.societ … | Requête du contrôle de la nuit retirée. | L48 |  |

#### `2-base-de-donnees/invitations_cabinet_etablissements.md`

| Ligne | Texte | Ce qui doit changer | Lot | W29 |
|---|---|---|---|---|
| 44 | … ignes en lecture seule à l'activation ; jamais le dossier du cabinet ni ses autres invitations. | Retirer « jamais le dossier du cabinet » (il n'existe pas à l'activation) ; table gardée (point ouvert 5). | L48 |  |

#### `2-base-de-donnees/equipes_dossier.md`

| Ligne | Texte | Ce qui doit changer | Lot | W29 |
|---|---|---|---|---|
| 8 | … du dossier : la ligne vise le dossier (lié ou non) et porte le rôle de la personne sur ce … | « lié ou au lien terminé ». | L47 |  |
| 15 | … du dossier : la ligne vise le dossier (lié ou non) et porte le rôle de la personne sur ce … | Même correction. | L47 |  |

#### `2-base-de-donnees/pieces_dossier.md`

| Ligne | Texte | Ce qui doit changer | Lot | W29 |
|---|---|---|---|---|
| 26 | … et, espace_societe, application, email, plateforme_agreee, ventes_et_achats, charge ¦ | Valeur `plateforme_agreee` de `origine` retirée (elle ne servait qu'au dossier non lié) ; table gardée. | L56 |  |
| 67 | … s d'autres plateformes agréées, pour un dossier non lié (S90), arrivent avec origine plateforme … | Phrase retirée. | L56 |  |

#### `2-base-de-donnees/lignes_facture_editeur.md`

| Ligne | Texte | Ce qui doit changer | Lot | W29 |
|---|---|---|---|---|
| 8 | … par établissement compté, ou la ligne « Espace du cabinet », avec ses jours comptés, son prix, so … | La ligne « Espace du cabinet » disparaît : un cabinet ne paie rien. | L83 |  |
| 25 | … archar(20) ¦ non ¦ — ¦ etablissement ou espace_cabinet ¦ | `objet` : valeur `espace_cabinet` retirée. | L83 |  |
| 26 | … blissement compté ; nul pour la ligne « Espace du cabinet » ¦ | « nul pour la ligne « Espace du cabinet » » retiré. | L83 |  |
| 36 | … du mois facturé ; celui du siège pour « Espace du cabinet » ¦ | « celui du siège pour « Espace du cabinet » » retiré. | L83 |  |
| 51 | … t_connu` : `objet IN ('etablissement', 'espace_cabinet') AND (objet = 'etablissement') = (etab … | Contrainte `lignes_facture_editeur_objet_connu` sans `espace_cabinet`. | L83 |  |
| 64 | … nsaction qui émet sa pièce, une ligne « Espace du cabinet » d'une société qui n'est pas un cabine … | Déclencheur : retirer le refus propre à « Espace du cabinet ». | L83 |  |

#### `2-base-de-donnees/formules_abonnement.md`

| Ligne | Texte | Ce qui doit changer | Lot | W29 |
|---|---|---|---|---|
| 25 | … e_de_societe` ¦ varchar(20) ¦ oui ¦ — ¦ entreprise ou cabinet quand la formule n'est ouverte qu'à l'u … | Table retirée par la carte (autre lot) ; si elle survit, la valeur « cabinet » n'a plus d'usage. | L83 |  |
| 26 | … é pour un mois entier, et de la ligne « Espace du cabinet » ¦ | Même table : le prix de « Espace du cabinet » disparaît. | L83 |  |

#### `2-base-de-donnees/abonnements.md`

| Ligne | Texte | Ce qui doit changer | Lot | W29 |
|---|---|---|---|---|
| 8 | … partie 24 : l'abonnement de la société, une seule ligne en cours, de sa validation à sa résiliation, à s … | Préciser le cabinet : ni formule, ni résiliation, ni ligne de facture (point ouvert 6). | L83 |  |

#### `2-base-de-donnees/honoraires_a_facturer.md`

| Ligne | Texte | Ce qui doit changer | Lot | W29 |
|---|---|---|---|---|
| 71 | … ux côtés (dans PILIQI, ou par le client hors de PILIQI), ou n'est pas du même dossier. | Déclencheur : retirer « ou par le client hors de PILIQI » ; aucun honoraire nouveau après la fin du lien (Q9). | L69 | info |

#### `2-base-de-donnees/dsn_societe.md`

| Ligne | Texte | Ce qui doit changer | Lot | W29 |
|---|---|---|---|---|
| 23 | … iente, ou la société du cabinet pour un dossier non lié ¦ | `societe_id` : la société cliente seulement. | L71 |  |
| 24 | ¦ `dossier_id` ¦ bigint ¦ oui ¦ — ¦ dossier non lié d … | Colonne `dossier_id` retirée. | L71 |  |
| 25 | … ement employeur de la société cliente ; vide pour un dossier non lié ¦ | `etablissement_id` obligatoire (toute ligne vise son établissement employeur). | L71 |  |
| 40 | … é cliente, ou membre du cabinet pour un dossier non lié ¦ | `saisi_par` : retirer « membre du cabinet pour un dossier non lié » (le cabinet lié écrit toujours par `membre_id`, `cabinet_id`, `lien_id`). | L71 |  |
| 53 | - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id) | Clé composée vers `dossiers_cabinet` retirée. | L71 |  |
| 63 | - `dsn_societe_dossier_non_lie` : `(dossier_id IS NULL) = (etablisseme … | Contrainte `..._dossier_non_lie` retirée. | L71 |  |
| 68 | - `dsn_societe_un_auteur` : `(saisi_par IS NULL OR membre_id IS … | Retirer le terme `dossier_id IS NULL OR lien_id IS NULL` (le lien reste exigé avec `membre_id`). | L71 |  |
| 69 | - `dsn_societe_qualite_connue` : `(auteur_nom IS NULL) = (auteur_qual … | Retirer le terme qui porte `dossier_id`. | L71 |  |
| 89 | select t.id from dsn_societe t join dossiers_cabinet r on r.id = t.dossier_id where r.societ … | Requête de nuit (dossier d'une autre société) retirée. | L71 |  |
| 91 | … cietes r on r.id = t.societe_id where t.dossier_id is not null and r.type_activite <> 'cabinet'; | Requête de nuit (dossier d'une société non cabinet) retirée. | L71 |  |

#### `2-base-de-donnees/reglages_missions_societe.md`

| Ligne | Texte | Ce qui doit changer | Lot | W29 |
|---|---|---|---|---|
| 23 | … iente, ou la société du cabinet pour un dossier non lié ¦ | `societe_id` : la société cliente seulement. | L71, L72 |  |
| 24 | ¦ `dossier_id` ¦ bigint ¦ oui ¦ — ¦ dossier non lié d … | Colonne `dossier_id` retirée. | L71, L72 |  |
| 34 | … é cliente, ou membre du cabinet pour un dossier non lié ¦ | `saisi_par` : retirer « membre du cabinet pour un dossier non lié » (le cabinet lié écrit toujours par `membre_id`, `cabinet_id`, `lien_id`). | L71, L72 |  |
| 45 | - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id) | Clé composée vers `dossiers_cabinet` retirée. | L71, L72 |  |
| 57 | - `reglages_missions_societe_un_auteur` : `(saisi_par IS NULL OR membre_id IS … | Retirer le terme `dossier_id IS NULL OR lien_id IS NULL` (le lien reste exigé avec `membre_id`). | L71, L72 |  |
| 58 | - `reglages_missions_societe_qualite_connue` : `(saisi_par IS NOT NULL OR membre_id … | Retirer le terme qui porte `dossier_id`. | L71, L72 |  |
| 76 | … d from reglages_missions_societe t join dossiers_cabinet r on r.id = t.dossier_id where r.societ … | Requête de nuit (dossier d'une autre société) retirée. | L71, L72 |  |
| 78 | … cietes r on r.id = t.societe_id where t.dossier_id is not null and r.type_activite <> 'cabinet'; | Requête de nuit (dossier d'une société non cabinet) retirée. | L71, L72 |  |

#### `2-base-de-donnees/totaux_paie_mois.md`

| Ligne | Texte | Ce qui doit changer | Lot | W29 |
|---|---|---|---|---|
| 23 | … iente, ou la société du cabinet pour un dossier non lié ¦ | `societe_id` : la société cliente seulement. | L71 |  |
| 24 | ¦ `dossier_id` ¦ bigint ¦ oui ¦ — ¦ dossier non lié d … | Colonne `dossier_id` retirée. | L71 |  |
| 25 | … ement employeur de la société cliente ; vide pour un dossier non lié ¦ | `etablissement_id` obligatoire (toute ligne vise son établissement employeur). | L71 |  |
| 38 | … é cliente, ou membre du cabinet pour un dossier non lié ¦ | `saisi_par` : retirer « membre du cabinet pour un dossier non lié » (le cabinet lié écrit toujours par `membre_id`, `cabinet_id`, `lien_id`). | L71 |  |
| 51 | - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id) | Clé composée vers `dossiers_cabinet` retirée. | L71 |  |
| 62 | - `totaux_paie_mois_dossier_non_lie` : `(dossier_id IS NULL) = (etablisseme … | Contrainte `..._dossier_non_lie` retirée. | L71 |  |
| 65 | - `totaux_paie_mois_un_auteur` : `(saisi_par IS NULL OR membre_id IS … | Retirer le terme `dossier_id IS NULL OR lien_id IS NULL` (le lien reste exigé avec `membre_id`). | L71 |  |
| 66 | - `totaux_paie_mois_qualite_connue` : `(saisi_par IS NOT NULL OR membre_id … | Retirer le terme qui porte `dossier_id`. | L71 |  |
| 88 | … elect t.id from totaux_paie_mois t join dossiers_cabinet r on r.id = t.dossier_id where r.societ … | Requête de nuit (dossier d'une autre société) retirée. | L71 |  |
| 90 | … cietes r on r.id = t.societe_id where t.dossier_id is not null and r.type_activite <> 'cabinet'; | Requête de nuit (dossier d'une société non cabinet) retirée. | L71 |  |

#### `2-base-de-donnees/associes.md`

| Ligne | Texte | Ce qui doit changer | Lot | W29 |
|---|---|---|---|---|
| 8 | … société cliente (ou au cabinet pour un dossier non lié), uuid, pourcentage du capital, domicil … | Retirer « (ou au cabinet pour un dossier non lié) ». | L72 |  |
| 23 | … iente, ou la société du cabinet pour un dossier non lié ¦ | `societe_id` : la société cliente seulement. | L72 |  |
| 24 | ¦ `dossier_id` ¦ bigint ¦ oui ¦ — ¦ dossier non lié d … | Colonne `dossier_id` retirée. | L72 |  |
| 38 | … é cliente, ou membre du cabinet pour un dossier non lié ¦ | `saisi_par` : retirer « membre du cabinet pour un dossier non lié » (le cabinet lié écrit toujours par `membre_id`, `cabinet_id`, `lien_id`). | L72 |  |
| 50 | - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id) | Clé composée vers `dossiers_cabinet` retirée. | L72 |  |
| 61 | - `associes_un_auteur` : `(saisi_par IS NULL OR membre_id IS … | Retirer le terme `dossier_id IS NULL OR lien_id IS NULL` (le lien reste exigé avec `membre_id`). | L72 |  |
| 62 | - `associes_qualite_connue` : `(saisi_par IS NOT NULL OR membre_id … | Retirer le terme qui porte `dossier_id`. | L72 |  |
| 79 | select t.id from associes t join dossiers_cabinet r on r.id = t.dossier_id where r.societ … | Requête de nuit (dossier d'une autre société) retirée. | L72 |  |
| 81 | … cietes r on r.id = t.societe_id where t.dossier_id is not null and r.type_activite <> 'cabinet'; | Requête de nuit (dossier d'une société non cabinet) retirée. | L72 |  |

#### `2-base-de-donnees/decisions_associes.md`

| Ligne | Texte | Ce qui doit changer | Lot | W29 |
|---|---|---|---|---|
| 23 | … iente, ou la société du cabinet pour un dossier non lié ¦ | `societe_id` : la société cliente seulement. | L72 |  |
| 24 | ¦ `dossier_id` ¦ bigint ¦ oui ¦ — ¦ dossier non lié d … | Colonne `dossier_id` retirée. | L72 |  |
| 36 | … é cliente, ou membre du cabinet pour un dossier non lié ¦ | `saisi_par` : retirer « membre du cabinet pour un dossier non lié » (le cabinet lié écrit toujours par `membre_id`, `cabinet_id`, `lien_id`). | L72 |  |
| 47 | - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id) | Clé composée vers `dossiers_cabinet` retirée. | L72 |  |
| 58 | - `decisions_associes_un_auteur` : `(saisi_par IS NULL OR membre_id IS … | Retirer le terme `dossier_id IS NULL OR lien_id IS NULL` (le lien reste exigé avec `membre_id`). | L72 |  |
| 59 | - `decisions_associes_qualite_connue` : `(saisi_par IS NOT NULL OR membre_id … | Retirer le terme qui porte `dossier_id`. | L72 |  |
| 78 | … ect t.id from decisions_associes t join dossiers_cabinet r on r.id = t.dossier_id where r.societ … | Requête de nuit (dossier d'une autre société) retirée. | L72 |  |
| 80 | … cietes r on r.id = t.societe_id where t.dossier_id is not null and r.type_activite <> 'cabinet'; | Requête de nuit (dossier d'une société non cabinet) retirée. | L72 |  |

#### `2-base-de-donnees/distributions.md`

| Ligne | Texte | Ce qui doit changer | Lot | W29 |
|---|---|---|---|---|
| 23 | … iente, ou la société du cabinet pour un dossier non lié ¦ | `societe_id` : la société cliente seulement. | L72 |  |
| 24 | ¦ `dossier_id` ¦ bigint ¦ oui ¦ — ¦ dossier non lié d … | Colonne `dossier_id` retirée. | L72 |  |
| 35 | … é cliente, ou membre du cabinet pour un dossier non lié ¦ | `saisi_par` : retirer « membre du cabinet pour un dossier non lié » (le cabinet lié écrit toujours par `membre_id`, `cabinet_id`, `lien_id`). | L72 |  |
| 47 | - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id) | Clé composée vers `dossiers_cabinet` retirée. | L72 |  |
| 59 | - `distributions_un_auteur` : `(saisi_par IS NULL OR membre_id IS … | Retirer le terme `dossier_id IS NULL OR lien_id IS NULL` (le lien reste exigé avec `membre_id`). | L72 |  |
| 60 | - `distributions_qualite_connue` : `(saisi_par IS NOT NULL OR membre_id … | Retirer le terme qui porte `dossier_id`. | L72 |  |
| 78 | select t.id from distributions t join dossiers_cabinet r on r.id = t.dossier_id where r.societ … | Requête de nuit (dossier d'une autre société) retirée. | L72 |  |
| 80 | … cietes r on r.id = t.societe_id where t.dossier_id is not null and r.type_activite <> 'cabinet'; | Requête de nuit (dossier d'une société non cabinet) retirée. | L72 |  |

#### `2-base-de-donnees/lignes_paie_mois.md`

| Ligne | Texte | Ce qui doit changer | Lot | W29 |
|---|---|---|---|---|
| 25 | … — ¦ établissement employeur du dépôt ; vide pour un dossier non lié ¦ | `etablissement_id` obligatoire (toute ligne vise son établissement employeur). | L71 |  |

#### `2-base-de-donnees/pieces_paie.md`

| Ligne | Texte | Ce qui doit changer | Lot | W29 |
|---|---|---|---|---|
| 25 | … — ¦ établissement employeur du dépôt ; vide pour un dossier non lié ¦ | `etablissement_id` obligatoire (toute ligne vise son établissement employeur). | L71 |  |

#### `2-base-de-donnees/partie-03-cabinet-et-dossiers.md`

| Ligne | Texte | Ce qui doit changer | Lot | W29 |
|---|---|---|---|---|
| 3 | … utres. Il tient ses dossiers par SIREN, liés ou non (S71) ; un dossier lié vise une ligne d … | Dossiers des seuls clients liés. | L48 |  |
| 9 | … du dossier : la ligne vise le dossier (lié ou non) et porte le rôle de la personne sur ce … | « lié ou au lien terminé ». | L47 |  |
| 32 | … gée ¦ elle devient l'équipe du dossier, lié ou non : un rôle par personne (signataire, che … | Même correction. | L47 |  |

#### `2-base-de-donnees/partie-09-facture-electronique.md`

| Ligne | Texte | Ce qui doit changer | Lot | W29 |
|---|---|---|---|---|
| 3 | … DP ; le cabinet peut recevoir, pour ses dossiers non liés, les factures d'autres plateformes agré … | Retirer les factures d'autres plateformes pour les dossiers non liés. | L56 |  |

#### `2-base-de-donnees/partie-13-production-comptable-du-cabinet.md`

| Ligne | Texte | Ce qui doit changer | Lot | W29 |
|---|---|---|---|---|
| 5 | … tiennent la comptabilité des dossiers (client non lié, exercice « Tenue par mon cabinet » d'u … | Retirer « client non lié, » (restent « Tenue par mon cabinet » et les liens terminés). | L54 |  |

#### `2-base-de-donnees/partie-15-autres-missions-du-cabinet.md`

| Ligne | Texte | Ce qui doit changer | Lot | W29 |
|---|---|---|---|---|
| 3 | … t son établissement employeur ; pour un dossier non lié, ce sont des lignes de la société du ca … | Retirer « pour un dossier non lié, ce sont des lignes de la société du cabinet, avec le dossier ». | L71 |  |
| 18 | … Un associé de la société cliente, ou du dossier non lié. ¦ | Retirer « ou du dossier non lié ». | L72 |  |

#### `2-base-de-donnees/partie-01-socle.md`

| Ligne | Texte | Ce qui doit changer | Lot | W29 |
|---|---|---|---|---|
| 31 | … Une ligne par établissement compté ou « Espace du cabinet », au taux de son territoire. ¦ | Retirer « ou « Espace du cabinet » ». | L83 |  |

#### `2-base-de-donnees/0-index.md`

| Ligne | Texte | Ce qui doit changer | Lot | W29 |
|---|---|---|---|---|
| 93 | … une ligne par établissement compté ou « Espace du cabinet », ses jours, son prix, son territoire … | Retirer « ou « Espace du cabinet » ». | L83 |  |
| 128 | … ) ¦ nouvelle ¦ S71 (dossiers par SIREN, liés ou non) ; S126 (états du dossier) ; S74 (coord … | Retirer « liés ou non ». | L48 |  |
| 129 | … du dossier : la ligne vise le dossier (lié ou non) et porte le rôle de la personne sur ce … | « lié ou au lien terminé ». | L47 |  |
| 327 | … société cliente (ou au cabinet pour un dossier non lié), uuid, pourcentage du capital, domicil … | Retirer « ou au cabinet pour un dossier non lié ». | L72 |  |

#### `4-a-faire-verifier-par-un-professionnel.md`

| Ligne | Texte | Ce qui doit changer | Lot | W29 |
|---|---|---|---|---|
| 207 | … il, projets d'actes) et les dossiers de foyer fiscal qu'il tient (R280, R287, R288). » | Ajouter : un dossier de foyer suit le lien de son client (lecture seule à la fin, Q9 et Q10). | L74 |  |
| 1928 | … qualité tapés (R263). Une lettre signée hors de PILIQI se dépose en PDF, avec la date de la si … | Retirer « Une lettre signée hors de PILIQI se dépose en PDF… ». | L69 |  |
| 6994 | … a comptabilité d'un dossier du cabinet (client non lié, ou exercice « Tenue par mon cabinet » … | Retirer « client non lié, ou ». | L54 |  |
| 8159 | … ommandée de Q17.5). Un client qui n'est pas sur PILIQI signe hors de PILIQI : le signataire dé … | Retirer la signature hors de PILIQI d'un client qui n'est pas sur PILIQI. | L69 |  |
| 8173 | … re du client et la date de sa signature hors de PILIQI. | Retirer le mode et la date de la signature hors de PILIQI des données lues. | L69 |  |
| 8509 | - Le dossier d'un foyer fiscal, que le cabinet tient à part de ses dos … | Ajouter le rattachement au dossier d'un client lié (Q10). | L74 |  |
| 8540 | … copie par une tâche de PILIQI ; pour un dossier non lié, la paie et la vie sociale sont des don … | Retirer « pour un dossier non lié, la paie et la vie sociale sont des données du cabinet… ». | L71 |  |
| 10369 | … ssement n'est ouvert reçoit une ligne « Espace du cabinet »). | Retirer la ligne « Espace du cabinet » reçue par un cabinet sans établissement ouvert. | L83 |  |
| 10399 | … li dans un territoire tiers. La ligne « Espace du cabinet » prend le territoire du siège. | Retirer la phrase sur le territoire de cette ligne. | L83 |  |
| 10552 | … lissement n'est ouvert paie une ligne « Espace du cabinet » tant qu'il a un lien actif (Q24.11 a) … | Retirer « un cabinet … paie une ligne » : un cabinet ne paie rien. | L83 |  |
| 11275 | … t compris, sans limite, le même pour un établissement d'un cabinet (l'étude propose 49 € HT, à titre d'ima … | Q24.1, tranchée depuis : plus de prix par établissement d'un cabinet. | L83 |  |
| 11806 | … avec la double authentification, client hors de PILIQI en PDF ; sans elle, ni télétransmission … | R263 : retirer « client hors de PILIQI en PDF ». | L69 |  |
| 11865 | … 8,5 % ou aucune TVA avec sa mention ; « Espace du cabinet » au territoire du siège ; pas d'option … | R401 : retirer « « Espace du cabinet » au territoire du siège ». | L83 |  |
| 11869 | … compté au calendrier du territoire ; « Espace du cabinet » ; chaque société paie le sien ; résil … | R405 : retirer « « Espace du cabinet » » ; le cabinet ne paie rien. | L83 |  |

#### `5-plan-de-construction.md`

| Ligne | Texte | Ce qui doit changer | Lot | W29 |
|---|---|---|---|---|
| 671 | - l'espace du cabinet, dans chaque formule ; le lien avec un … | « dans chaque formule » : un cabinet n'a pas de formule, son espace est gratuit. | L90 |  |
| 1902 | … on et ses factures reçues SUPER PDP » ; S90. | Retirer S90 des règles appliquées (autres plateformes pour les dossiers non liés). | L38 |  |
| 1908 | … cran.md`). « À revoir après une étude : S90 ». | Retirer S90 de la marque « À revoir ». | L38 |  |
| 2174 | … le cabinet tient un dossier par SIREN, lié ou non à une société PILIQI ; il invite, deman … | But : un dossier par client lié (et au lien terminé). | L48 |  |
| 2176 | … s_cabinet`), validée, d'après `en-cours/CLIENT-PAS-SUR-PILIQI.md`. | Entrée « client pas sur PILIQI » remplacée par la décision du 23/12. | L48 |  |
| 2186 | … ar `claire`, `paul`, `ines`, `marc` : « Nouveau dossier » et « Inviter sur PILIQI », ce dernier … | Écran 213 : retirer « Nouveau dossier » ; « Inviter sur PILIQI » part de la liste, non d'une fiche (C13.6 à revoir). | L48 |  |
| 2192 | - **Tables** : `dossiers_cabinet` (portée société du cabinet, unique (`s … | `lien_id` « facultatif » devient obligatoire pour une entreprise. | L48 |  |
| 2196 | - `en-cours/CLIENT-PAS-SUR-PILIQI.md` (décisions de l'éditeur du 7 décemb … | Puce des décisions du 7/12 retirée. | L48 |  |
| 2197 | - S42, S43, S44, S71, S72, S74, S75, S126, S127, S128, S129, … | S71, S75 et S126 sans objet ; S74 à réécrire. | L48 |  |
| 2199 | - dossier non lié : il ne contient que ce que le cabinet … | Test retiré ; test ajouté : aucun dossier avant l'acceptation ; SIREN unique dans le cabinet seulement. | L48 |  |
| 2200 | - créer un dossier ne révèle jamais qu'un SIREN est inscri … | Test retiré (plus de création) ; garder : seule l'invitation apprend qu'un SIREN est inscrit. | L48 |  |
| 2218 | - « À revoir après une étude : client pas sur PILIQI (en cours) ; S71, S72, S74, S75 ; corre … | Marque « À revoir » close. | L48 |  |
| 2419 | … `AccesDesCabinets` seulement (L49) ; un dossier non lié ne lit rien d'une société inscrite (S71 … | Retirer « un dossier non lié ne lit rien (S71) ». | 3.9 (commun) |  |
| 2430 | … s dossiers, la fiche en sept onglets, l'assistant de création, les exercices. | But de L53 : retirer l'assistant de création. | L53 |  |
| 2436 | … 01 à EF-M01-18, RG-M01-01 à RG-M01-06 ; E-M01-01 à E-M01-03. | E-M01-03 retiré ; EF-M01-01, 14 et 15 réécrites. | L53 |  |
| 2439 | … est levée le 19/12/2026 : la fenêtre « Nouveau dossier » (`images-module-13/` R13.3) remplace … | Retirer la fenêtre « Nouveau dossier » (R13.3) et la marque « client pas sur PILIQI ». | L53 |  |
| 2469 | … qu'aux ventes faites hors de PILIQI) ; S90 (le cabinet peut recevoir, pour ses dos … | Retirer S90 (autres plateformes pour les dossiers non liés). | L56 |  |
| 2471 | … , S116) ». « À revoir après une étude : S90, S113, S114 ». | Retirer S90 de la marque « À revoir ». | L56 |  |
| 2528 | … immobilisations du dossier du cabinet (client non lié, « Tenue par mon cabinet ») et aperçu d … | Retirer « client non lié, ». | L61 |  |
| 2612 | - **Règles** : `cabinets.md` ; l'abonnement d'un cabinet et celui de ses clients, chacun payant … | « chacun payant le sien » : le cabinet ne paie rien. | L69 | info |
| 2613 | … ssion avec l'identité du client lié, ou tapées pour un client qui n'est pas sur PILIQI ; côté client, … | Retirer « tapées pour un client qui n'est pas sur PILIQI » ; fiche client créée depuis la lettre de mission du client lié ; aucune nouvelle facture après la fin du lien (Q9). | L69 | info |
| 2670 | … 8, C18.8). « À revoir après une étude : client pas sur PILIQI (en cours), qui dit ce que la fiche du … | Marque « À revoir » close. | L72 |  |
| 2685 | - **But** : le dossier « foyer fiscal » du dirigeant, à part de la société, q … | But de L74 : foyer rattaché au dossier d'un client lié, dont il suit le lien (Q10). | L74 |  |
| 2830 | … ier ouvert ; un dossier d'un client qui n'est pas sur PILIQI ; l'isolation entre deux cabinets, entr … | Retirer « un dossier d'un client qui n'est pas sur PILIQI » ; ajouter un dossier au lien terminé. | CT3 |  |
| 2831 | … ude : équipe et rôles du cabinet (Q2) ; client pas sur PILIQI (en cours) ». | Retirer « client pas sur PILIQI (en cours) ». | CT3 |  |
| 2883 | … es proche, baisse à venir, cabinet et « Espace du cabinet », carte qui expire, compte sans accès, … | N24.1 : retirer les états « cabinet » et « Espace du cabinet ». | L83 |  |
| 2885 | … s n'a été dans une période d'activité ; chaque membre d'un cabinet compte, suspendu ou non, jusqu'à son retrait) … | Retirer le décompte des membres d'un cabinet. | L83 |  |
| 2894 | … nt (L84) ; la partie « Abonnement » des conditions générales, acceptée avant la validation et avant … | Partie « Abonnement » des conditions générales : ajouter que l'accès d'un cabinet est gratuit (Q12). | L83 |  |
| 2895 | … 9, §51 à §55, §57 ; `cabinets.md` : « L'abonnement d'un cabinet suit sa formule » (§54) ; `conservation-et-effacements. … | Retirer la référence à la règle (§54), remplacée par la gratuité. | L83 |  |
| 2909 | … ciété ; un cabinet et son client paient chacun le leur ; | Test d'isolation : aucune facture d'abonnement de PILIQI n'est émise à un cabinet. | L83 |  |
| 3182 | … d'expertise comptable choisit l'une des quatre formules ¦ L90 ¦ L46, L83 ¦ — ¦ | Ligne de couverture retirée. | L90 |  |
| 3463 | ¦ 54 ¦ L'abonnement d'un cabinet suit sa formule ¦ L83 ¦ — ¦ L90 ¦ | Ligne de couverture retirée. | L83 |  |
| 4118 | ¦ 20 ¦ Créer un dossier ne lit jamais les sociétés inscrites ¦ L48 ¦ — ¦ — ¦ | Ligne de couverture retirée avec la règle. | L48 |  |
| 4119 | ¦ 21 ¦ Un dossier est non lié ¦ L48 ¦ — ¦ — ¦ | Ligne de couverture remplacée (« lié » et « au lien terminé »). | L48 |  |
| 5514 | ¦ S71 ¦ Des dossiers pour des clients qui ne … | Ligne S71 retirée (tranchée). | L48 |  |
| 5518 | ¦ S75 ¦ Un cabinet pas encore vérifié et ses … | Ligne S75 retirée. | L48 |  |
| 5533 | ¦ S90 ¦ SUPER PDP et les autres plateformes ¦ … | S90 retirée ou réduite à SUPER PDP des sociétés. | L38, L56 |  |
| 5575 | ¦ S126 ¦ Un SIREN déjà inscrit ne se révèle pa … | Ligne S126 retirée. | L48 |  |
| 5614 | ### 5.7 Le client qui n'est pas sur PILIQI (`en-cours/CLIENT-PAS-SUR-PILIQI.md`) | Section 5.7 remplacée par la décision du 23/12. | L48 |  |
| 5616 | - **Décisions de l'éditeur (7 décembre 2026)** : le cabinet travaille pour un clien … | Décisions du 7/12 remplacées. | L48 |  |
| 5617 | - **En cours** : leur report dans la maquette, le ca … | Retirer. | L48 |  |
| 5618 | - **Lots marqués** : L48, L53, L72, CT3. | Retirer les marques de L48, L53, L72 et CT3. | L48 |  |

#### `8-reprise-du-code-existant/app-domain-cabinets.md`

| Ligne | Texte | Ce qui doit changer | Lot | W29 |
|---|---|---|---|---|
| 50 | … ossier.php` : la ligne vise le dossier, lié ou non, et porte le rôle de la personne sur ce … | Retirer « , lié ou non, ». | L47 |  |

#### `8-reprise-du-code-existant/app-filament.md`

| Ligne | Texte | Ce qui doit changer | Lot | W29 |
|---|---|---|---|---|
| 105 | … lients liés devient celle des dossiers, liés ou non (213 « Clients », 111 à 196 par dossier … | Retirer « liés ou non ». | L48 |  |

#### `8-reprise-du-code-existant/database.md`

| Ligne | Texte | Ce qui doit changer | Lot | W29 |
|---|---|---|---|---|
| 66 | … du dossier : la ligne vise le dossier (lié ou non) et porte le rôle de la personne sur ce … | Retirer « (lié ou non) ». | L47 |  |

#### `9-site-public/idees-des-pages.md`

| Ligne | Texte | Ce qui doit changer | Lot | W29 |
|---|---|---|---|---|
| 426 | … un panneau à lui ») et (« ses dossiers, liés ou non, avec leur production ») et (« Son insc … | Source citée à réécrire avec la règle nouvelle. | L110 |  |
| 539 | - a. (recommandée) Le cabinet paie ses propres établissements comme toute société, et chaque client p … | Option a sur l'abonnement d'un cabinet : périmée. | L110 |  |
| 540 | - b. Le cabinet paie l'abonnement des clients qu'il invite (la feuille de route parle … | Option b périmée. | L110 |  |
| 1107 | **408. Contenu.** Cabinets : vous choisissez votre formule comme toute société, et chacune a toutes vos fonctions de c … | Contenu 408 à réécrire : PILIQI est gratuit au cabinet, avec ses clients sur PILIQI. | L110 |  |
| 1108 | … ules/regles-proposees.md` (« Un cabinet choisit sa formule comme toute société ») et (« la formule d'une société ne ch … | Source de 408 à remplacer. | L110 |  |

#### `9-site-public/idees-des-pages.json`

| Ligne | Texte | Ce qui doit changer | Lot | W29 |
|---|---|---|---|---|
| 1122 | … un panneau à lui ») et (« ses dossiers, liés ou non, avec leur production ») et (« Son insc … | Même source que la l. 426 du .md. | L110 |  |
| 1489 | "texte": "Le cabinet paie ses propres établissements comme toute société, et chaque client p … | Option a périmée. | L110 |  |
| 1494 | "texte": "Le cabinet paie l'abonnement des clients qu'il invite (la feuille de route parle … | Option b périmée. | L110 |  |
| 2606 | "texte": "Cabinets : vous choisissez votre formule comme toute société, et chacune a toutes vos fonctions de c … | Contenu 408 à réécrire. | L110 |  |
| 2607 | … ules/regles-proposees.md` (« Un cabinet choisit sa formule comme toute société ») et (« la formule d'une société ne ch … | Source de 408 à remplacer. | L110 |  |

## 3. Cahiers 6 et 7, gelés (relevés à part, sans proposition)

`6-correspondance-base-maquette.md` : aucune mention trouvée. `7-tests-de-piliqi/` : trois lignes du registre ; les autres occurrences du registre et de `tests-generaux.md` portent sur d'autres sujets.

| Fichier | Ligne | Texte |
|---|---|---|
| `7-tests-de-piliqi/registre.md` | 206 | … ur › Cabinets d'expertise comptable ¦ L'abonnement d'un cabinet, qui compte ses établissements comme ¦ … |
| `7-tests-de-piliqi/registre.md` | 239 | … › Dossiers du cabinet ¦ Un dossier est non lié, en invitation, lié ¦ `module-13-cabine … |
| `7-tests-de-piliqi/registre.md` | 1508 | … éditeur › Société et établissements ¦ L'abonnement (étape 12) compte les établissements de … |

Aucune de ces lignes ne figure au relevé W29 (sa partie 6 cite d'autres lignes du registre).

## 4. Plan (`plan-parties/`)

### 4.1 Sources à corriger

Un écran se retire par sa colonne « partie proposée » dans `historique/parties/ecrans-par-partie.tsv` (sous le scratchpad, lu par `outils/appliquer_decoupage.py`), et non en ôtant son entrée du découpage : sans entrée, l'écran retombe sur son ancienne partie ; avec une entrée, elle l'emporte sur le retrait. Les dix-huit écrans retirés ci-dessous suivent `releve-ecrans-cabinet.tsv`.

#### `decoupage/cabinet.json`

| Ligne | Texte | Ce qui doit changer | Lot | W29 |
|---|---|---|---|---|
| 12 | … c « Votre société » et les entrées de l’abonnement, des données personnelles et de l’édite … | Partie `cabinet/accueil`, note d'accès : retirer l'entrée de l'abonnement (point ouvert 6). | L46, L48, L63, L69, L71 |  |
| 77 | … dossiers du cabinet et de leurs états (non lié, en invitation, lié, lien terminé), avec ses filtres « … | Partie `cabinet/dossiers` : états « lié, lien terminé » ; filtres « Liés » et « Non liés » retirés. | L48, L53, L69, L70 |  |
| 379 | "id": "cabinet/nouveau-dossier", | Partie `cabinet/nouveau-dossier` : la création disparaît ; la partie devient « Mise en place ». | L48, L53 |  |
| 380 | "titre": "Nouveau dossier", | Titre : « Mise en place ». | L48, L53 |  |
| 384 | "libelle": "Nouveau dossier", | Bouton « Nouveau dossier » retiré. | L48, L53 |  |
| 397 | "description": "Création d'un dossier par son SIREN (la société, la mission, l'équipe, ce q … | Description : retirer la création par SIREN. | L48, L53 |  |
| 399 | "app/Filament/Cabinet/Pages/NouveauDossier*", | Chemin `NouveauDossier*` retiré. | L48, L53 |  |
| 401 | "app/Domain/Cabinets/**/CreerUnDossier*", | Chemin `CreerUnDossier*` : le dossier naît dans l'action d'acceptation. | L48, L53 |  |
| 403 | "tests/Feature/Cabinets/NouveauDossier*", | Chemin de test retiré. | L48, L53 |  |
| 404 | "tests/Browser/Cabinet/NouveauDossier*", | Chemin de test en navigateur retiré. | L48, L53 |  |
| 444 | … vigilance anti-blanchiment du dossier, avant d'accepter la mission.", | Vigilance du premier contact faite hors de PILIQI, puis déposée dans le dossier (Q8). | L47, L53, L69 |  |
| 494 | … tient la comptabilité dans le dossier (client non lié, exercice « Tenue par mon cabinet », pr … | Partie `cabinet/bilan-d-ouverture` : retirer « client non lié, ». | L53 |  |
| 531 | "libelle": "Inviter le client", | Partie `cabinet/inviter-le-client` : plus une étape ; bouton depuis « Dossiers ». | L48 |  |
| 536 | "libelle": "Inviter sur PILIQI", | Bouton depuis la liste, sans dossier. | L48 |  |
| 538 | … Propriétaire du cabinet seul, depuis le dossier d’un client non lié" | Note d'accès : retirer « depuis le dossier d'un client non lié ». | L48 |  |
| 544 | "description": "Étape 5 de la mise en place : invitation du client sur PILIQI par s … | Description : l'invitation précède le dossier. | L48 |  |
| 1066 | "description": "Dossier du foyer fiscal d'un dirigeant, tenu à part des dossier … | Partie `cabinet/foyer-fiscal` : ajouter le rattachement au dossier d'un client lié (Q10). | L74 |  |
| 1126 | … res reçues d'autres plateformes pour un dossier non lié ; même page pour l'expert-comptable déc … | Partie `cabinet/pieces` : retirer les factures d'autres plateformes d'un dossier non lié. | L49, L56 |  |
| 1282 | … on, dépôt noté et livrables d'un client non lié.", | Partie `cabinet/declaration` : retirer « les livrables d'un client non lié ». | L66, L76 |  |
| 1753 | … ssion et ses versions, signature, dépôt hors de PILIQI, missions qui ouvrent les onglets, temp … | Partie `cabinet/mission` : retirer « dépôt hors de PILIQI ». | L47, L69, L75 |  |
| 1807 | … s du cabinet y sont réaffectés, dossier non lié compris (CA3 notée). L'onglet « TVA » … | Réaffectation de la TVA : retirer « dossier non lié compris (CA3 notée) ». | L35, L22, L23, L60 |  |
| 1825 | "bouton": "Abonnement (menu de l’espace du cabinet)", | Bouton « Abonnement (menu de l'espace du cabinet) » : retiré, ou page « gratuit » (point ouvert 6). | L83, L11, L90 |  |
| 1827 | "raison": "L'abonnement d'un cabinet suit sa formule comme celui de toute société (cabinets. … | Raison « L'abonnement d'un cabinet suit sa formule » périmée. | L83, L11, L90 |  |
| 1850 | "bouton": "Changer le moyen de paiement (« À faire » de l'accueil du cabinet)", | Bouton « Changer le moyen de paiement » du cabinet retiré (point ouvert 7). | L83, L11, L90 |  |
| 1852 | … moyen-paiement-cabinet-exemple écrit le moyen de paiement de l'abonnement de la société du cabine … | Sa raison est retirée avec lui. | L83, L11, L90 |  |
| 1971 | … ses comptes, limite de 50 invitations, abonnement d'un cabinet. Lu par chaque partie du groupe cabinet … | Sujet de `commun/cabinets-et-liens` : « abonnement d'un cabinet » devient la gratuité. | commun |  |
| 2050 | … aire, réception par le cabinet pour ses dossiers non liés, attribution d'une facture reçue, émiss … | Fichier commun facture électronique : retirer la réception pour les dossiers non liés. | commun |  |
| 2188 | … emin": "en-cours/images-module-13/N13.1-dossier-dr-k-apres-refus-sa-demande-lien.html", | Retirer cette entrée : elle l'emporterait sur le retrait de l'écran (ci-dessous). | L53, L63, L84, L70 |  |
| 2380 | … emin": "en-cours/images-module-13/R13.3-nouveau-dossier.html", | Écran R13.3 « Nouveau dossier » retiré : ôter cette entrée, qui l'emporterait sur le retrait (ci-dessous). | L48, L53 |  |
| 3264 | … emin": "en-cours/images-module-17/N17.1-tva-dossier-non-lie-apres-note-depot-ca3-etat-de.html", | Écran N17.1 retiré : ôter cette entrée, qui l'emporterait sur le retrait (ci-dessous). | L35, L22, L23, L60 |  |
| 3352 | … emin": "en-cours/images-module-17/N17.3-livrables-client-non-lie.html", | Écran N17.3 retiré : ôter cette entrée, qui l'emporterait sur le retrait (ci-dessous). | L66, L76 |  |
| 3412 | … dule-17/N17.6-lettre-de-mission-deposer-hors-de-piliqi.html", | Écran N17.6 (lettre déposée hors de PILIQI) retiré : ôter cette entrée, qui l'emporterait sur le retrait (ci-dessous). | L47, L69, L75 |  |
| 3448 | … emin": "en-cours/images-module-17/R17.1-tva-dossier-non-lie.html", | Écran R17.1 retiré : ôter cette entrée, qui l'emporterait sur le retrait (ci-dessous). | L35, L22, L23, L60 |  |
| 3552 | … emin": "en-cours/images-module-17/R17.4-mission-signee-hors-de-piliqi.html", | Écran R17.4 retiré : ôter cette entrée, qui l'emporterait sur le retrait (ci-dessous). | L47, L69, L75 |  |
| 3648 | … emin": "en-cours/images-module-18/R18.1-conseil-et-is-dossier-non-lie.html", | Écran R18.1 retiré : ôter cette entrée, qui l'emporterait sur le retrait (ci-dessous). | L66, L67, L68, L73, L75, L77 |  |
| 3764 | … /images-module-24/N24.2-fenetre-changer-moyen-paiement-cabinet-exemple.html", | Écran N24.2 (moyen de paiement du cabinet) : entrée à retirer selon le point ouvert 7 (`releve-ecrans-cabinet.tsv` propose de réécrire l'écran). | L83, L11, L90 |  |
| 5887 | … ; « Dossiers » et « Portefeuille » ; « Nouveau dossier » et la page « Mise en place » ; « Fich … | Remarque : « « Nouveau dossier » et la page « Mise en place » » ne vaut plus. | L48 |  |
| 5894 | … « Inviter sur PILIQI » du dossier d'un client non lié) et ses tables (invitations_cabinet, in … | Remarque à réécrire (plus d'étape « Inviter le client », plus de dossier non lié). | L48 |  |

#### `sortie/etablissement/factures.md`

| Ligne | Texte | Ce qui doit changer | Lot | W29 |
|---|---|---|---|---|
| 172 | … saction pour tous (clients d'un cabinet hors de PILIQI compris), commissions montrées dans l'e … | Point 21 : « clients d'un cabinet hors de PILIQI compris » ne vaut plus (aucune facture pour eux). | L21 |  |

#### `decoupage/societe.json`

| Ligne | Texte | Ce qui doit changer | Lot | W29 |
|---|---|---|---|---|
| 2292 | "libelle": "Abonnement (menu de l’espace du cabinet)", | Partie `societe/abonnement` : bouton du menu de l'espace du cabinet retiré, ou page « gratuit » (point ouvert 6). | L83, L11, L90 |  |
| 2297 | "libelle": "Changer le moyen de paiement (carte de l’« À faire » de l’accueil du … | Partie `societe/abonnement` : bouton du cabinet retiré (point ouvert 7). | L83, L11, L90 |  |

#### `historique/parties/ecrans-par-partie.tsv`

| Ligne | Texte | Ce qui doit changer | Lot | W29 |
|---|---|---|---|---|
| 308 | en-cours/images-module-17/N17.1-tva-dossier-non-lie-apres-note-depot-ca3-etat-de.html N17.1 … | Écran retiré : « partie proposée » devient « aucune (retirée) ». | L66 |  |
| 334 | en-cours/images-module-17/R17.1-tva-dossier-non-lie.html R17.1 cabinet/charges-et-tva TVA · … | Écran retiré : « partie proposée » devient « aucune (retirée) ». | L66 |  |
| 375 | en-cours/images-module-17/N17.3-livrables-client-non-lie.html N17.3 cabinet/conseil-et-is Livrab … | Écran retiré : « partie proposée » devient « aucune (retirée) ». | L68 |  |
| 388 | en-cours/images-module-18/R18.1-conseil-et-is-dossier-non-lie.html R18.1 cabinet/conseil-et-is Consei … | Écran retiré : « partie proposée » devient « aucune (retirée) ». | L73 |  |
| 446 | en-cours/images-module-13/N13.1-dossier-dr-k-apres-refus-sa-demande-lien.html N13.1 cabinet/doss … | Écran retiré : « partie proposée » devient « aucune (retirée) ». | L48 |  |
| 479 | en-cours/images-module-13/R13.3-nouveau-dossier.html R13.3 cabinet/dossiers Nouveau dos … | Écran retiré : « partie proposée » devient « aucune (retirée) ». | L48 |  |
| 489 | en-cours/images-module-26b/F16.10-echanges-dossier-non-relie.html F16.10 cabinet/echanges Échanges d … | Écran retiré : « partie proposée » devient « aucune (retirée) ». | L52 |  |
| 503 | en-cours/images-module-15/R15.1-echanges-dossier-non-relie.html R15.1 cabinet/echanges Échanges du … | Écran retiré : « partie proposée » devient « aucune (retirée) ». | L52 |  |
| 704 | … mages-module-17/N17.6-lettre-de-mission-deposer-hors-de-piliqi.html N17.6 cabinet/mission Lettre de mi … | Écran retiré : « partie proposée » devient « aucune (retirée) ». | L69 |  |
| 712 | en-cours/images-module-17/R17.4-mission-signee-hors-de-piliqi.html R17.4 cabinet/mission Mission · si … | Écran retiré : « partie proposée » devient « aucune (retirée) ». | L69 |  |
| 752 | en-cours/images-module-17/F17.20-R16.1-synthese-client-non-lie.html F17.20 cabinet/synthese Synthèse · … | Écran retiré : « partie proposée » devient « aucune (retirée) ». | L53 |  |
| 754 | en-cours/images-module-16/N16.1-demande-lien-dr-k-refusee.html N16.1 cabinet/synthese Demande de … | Écran retiré : « partie proposée » devient « aucune (retirée) ». | L48 |  |
| 2294 | en-cours/images-module-24/N24.1-fenetre-passer-annee-cabinet-exemple-apres.html N24.1 societe/abonne … | Écran retiré : « partie proposée » devient « aucune (retirée) ». | L83 |  |
| 2295 | en-cours/images-module-24/N24.1-fenetre-passer-annee-cabinet-exemple.html N24.1 societe/abonnement P … | Écran retiré : « partie proposée » devient « aucune (retirée) ». | L83 |  |
| 2296 | en-cours/images-module-24/N24.1-fenetre-resilier-abonnement-cabinet-exemple-apres.html N24.1 societe/abonne … | Écran retiré (ou réécrit si le cabinet garde un geste pour quitter PILIQI : point ouvert 6). | L83 |  |
| 2297 | en-cours/images-module-24/N24.1-fenetre-resilier-abonnement-cabinet-exemple.html N24.1 societe/abonnement R … | Écran retiré (ou réécrit si le cabinet garde un geste pour quitter PILIQI : point ouvert 6). | L83 |  |
| 2895 | … N24.1-fenetre-changer-votre-formule-vos-options-cabine-apres.html N24.1 societe/formules-et-fo … | Écran retiré : « partie proposée » devient « aucune (retirée) ». | L83 |  |
| 2896 | … N24.1-fenetre-changer-votre-formule-vos-options-cabine.html N24.1 societe/formules-et-fonction … | Écran retiré : « partie proposée » devient « aucune (retirée) ». | L83 |  |

### 4.2 Données dérivées (non comptées)

Elles se régénèrent par `outils/appliquer_decoupage.py` après correction du découpage et des règles.

| Fichier | Lignes | Ce qu'elles portent |
|---|---|---|
| `donnees/parties.json` | 2602, 2668, 2986, 2991, 3155, 3157, 10270 | Accueil, Dossiers, Nouveau dossier, Inviter le client, remarques (l. 2602 : l'entrée « Espace du cabinet » du menu du compte reste) |
| `donnees/parties.json` | 3785, 3953, 4452 | Descriptions de Pièces, Déclaration, Mission |
| `donnees/tables-par-partie.tsv` | 2, 79, 114, 125, 126, 162, 250 | Aucune table à retirer (`revenus_foyer` l'est déjà) ; lignes citées pour contrôle |
| `donnees/ecrans-par-partie.tsv` | toutes les lignes des écrans cités en 4.1 | Se régénère : les écrans retirés passent à « retirée » ; l'accueil du cabinet (R24.2) reste |
| `donnees/groupes-des-tables.json` | aucune | Aucune ligne à changer (les tables du foyer restent) |
| `donnees/tables-citees-sans-fichier.tsv` | aucune | Aucune ligne à changer |

## 5. Tables W28 n° 7 et n° 14, abonnement et place du cabinet

- **W28 n° 7, `periodes_offre_cabinet`** et **n° 14, `clients_comptes_cabinet_jour`** (`W28-abonnement/proposition-regles-tables-tests.md`, l. 103 et l. 131) : abandonnées toutes les deux, faute de condition, de période, de seuil et de client à compter. Ni le cahier ni le plan ne les nomment (recherche sans résultat) : rien à retirer. L'étude W28 garde aussi l'« Offre cabinet » (colonnes `offre` et `place_comprise_octets`, origine et objet `offre_cabinet`) : le lot de l'abonnement ne la reprend pas. Son « Offre de bienvenue » (client invité) relève de la question d'argent P12, en attente.
- **Abonnement du cabinet** : `lignes_facture_editeur.md`, `formules_abonnement.md`, `abonnements.md`, `partie-01-socle.md`, `0-index.md`, cahiers 4 et 5 (§ 2) ; boutons de `societe/abonnement` et écrans (§ 4.1).
- **Membres et place** : gratuits et sans limite. Le cahier ne porte aucune table de place. Le plan n'en parle que par `commun/fichiers-recus-et-place` (`decoupage/autres.json` l. 1939) et les copies des règles (`lignes-regles.tsv`, `regles-par-partie.tsv`), qui recopient `place-des-documents.md` (l. 14 et 25) : ces règles changent (autre relevé), puis le plan se régénère. La précision du 24/12 (les dépôts du cabinet chez un client remplissent la place du client, sans jamais être refusés) relève de ces mêmes règles.

## 6. Lignes communes avec W29

| Fichier | Ligne | Nature |
|---|---|---|
| `1-cahier-des-charges.md` | 1025 | citée par W29 pour information (son § 7), non changée par lui |
| `2-base-de-donnees/dossiers_cabinet.md` | 41 | citée par W29 pour information (son § 7), non changée par lui |
| `5-plan-de-construction.md` | 2613 | citée par W29 pour information (son § 7), non changée par lui |
| `5-plan-de-construction.md` | 2612 | dans la plage l. 2604-2615 que W29 cite pour information (son § 7) |
| `2-base-de-donnees/honoraires_a_facturer.md` | 71 | fichier que W29 cite pour information, sans numéro de ligne (son § 7) |

Les lignes ajoutées à la dernière passe ont été recroisées avec le relevé W29 : aucune n'y figure.

Voisinage sans ligne commune : `5-plan-de-construction.md` L48, L53 et L83 (W29 y retire « Je vends moi-même ici » des premières étapes et de la couverture) ; la facturation dans l'établissement du cabinet, que W29 ouvre d'office au propriétaire et que W30 limite aux clients liés. Ordre proposé : W29 d'abord, puis W30 avec des numéros de ligne relus.

## 7. Vues, sans changement

- Cahier 1 : l. 101 (accès au foyer), l. 447 (SIREN unique dans le cabinet), l. 1052 (inviter par SIREN et adresse), l. 1433 (R25).
- Cahier 2 : `liens_cabinet.md` ; `dossiers_cabinet.md` l. 42, 69 et 73 ; `declarations_fiscales.md` ; les tables de la partie 13.
- Cahier 4 : l. 8202 (prélèvement des honoraires hors de PILIQI).
- Cahier 5 : l. 723 (la société invitée choisit sa formule), l. 4120, 4121, 4385 et 5515, l. 2266 et 2278 (expert-comptable déclaré).
- « hors de PILIQI » de la paie, des formalités et des dépôts : sans rapport.
- `3-realisation.md` : aucune mention.
- Lignes « G » du relevé remplacé qui n'ont plus d'objet (il n'y a plus de condition à gagner ni à perdre) : cahier 5, l. 2120, 2190, 2219, 2879, 2888, 2905, 2910 et 3058 ; `formules_abonnement.md` l. 8, `moyens_paiement_abonnement.md` l. 17, `0-index.md` l. 88, `partie-01-socle.md` l. 26 ; cahier 4, l. 10514 et 11868 ; parties `editeur/societes`, `commun/a-faire` et `commun/lecture-seule-et-fermeture`.
- Plan : `decoupage/autres.json` (`editeur/abonnements` et la liste des tables, l. 7094 : la table reste), `societe.json` l. 270 et 5339, `cabinet.json` l. 5891.
- `sortie/societe/charges.*` et `sortie/etablissement/tableau-de-bord.donnees.md` : inchangés.

## 8. Points ouverts

Q8 à Q11 et P10 ne sont pas rouverts. L'option a de chaque point est recommandée.

1. **Établissement de facturation d'un dossier né à l'acceptation** (NOT NULL, « choisi par le propriétaire à la création »). a : le propriétaire le choisit dans la fenêtre d'invitation (d'office s'il n'y en a qu'un), gardé sur l'invitation ; pour un lien né d'une demande, le choix à l'acceptation côté cabinet, le siège en attendant.
2. **Auteur et adresse du dossier** (`cree_par`, `cree_par_nom`, `email`). a : le compte du cabinet qui a invité ou demandé le rattachement, sinon le propriétaire du cabinet ; l'adresse de l'invitation, sinon celle que le lien fait lire.
3. **État et lien d'un foyer fiscal.** a : il reprend `etat` et `lien_id` du dossier d'entreprise auquel il est rattaché, écrits dans la même transaction ; `dossier_entreprise_id` obligatoire.
4. **Choix de l'assistant « Nouveau client »** (type, origine, missions). a : en tête de la « Mise en place » du dossier né du lien.
5. **Établissements choisis par le cabinet à l'invitation d'un SIREN libre** (`invitations_cabinet_etablissements`) face à « SIREN et adresse seulement » (Q8). a : garder ; la lecture du répertoire public ne lit rien de PILIQI.
6. **Ligne et page « Abonnement » d'un cabinet.** a : aucune ligne `abonnements` pour un cabinet ; la page dit « PILIQI est gratuit pour votre cabinet » et « [x] utilisés ». Et un cabinet garde-t-il un geste pour quitter PILIQI ? a : non, les deux écrans « Résilier » du cabinet sont retirés ; sinon ils se réécrivent en « Quitter PILIQI ».
7. **Moyen de paiement du cabinet**, lié à la question d'argent P1 (façon de prendre la commission). a : commission retenue par Stripe, aucun moyen de paiement ni N24.2 pour un cabinet.
8. **Dr A. K., dossier « autonome » du jeu d'essai** (recette R36). a : un dossier lié dès son origine, avec les mêmes chiffres.
