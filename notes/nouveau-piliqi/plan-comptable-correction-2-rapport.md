# Seconde correction du plan des modules 7 à 13 : rapport

Copie : `copie/maquette-et-cahier`, branche `travail-modules-etapes`, départ `6dd2eb84`. Aucun commit, aucun push ; ni `CLAUDE.md` ni `.claude/` touchés ; `git stash@{0}` non touché.

Abréviations : « plan » = `PLAN-BASE-DANS-LE-NAVIGATEUR.md` ; `cahier/2` = `cahier/2-base-de-donnees/` ; les numéros de ligne sont ceux de la copie à la fin du travail. Tous les montants sont calculés en centimes entiers ; chaque cas chiffré cité ici est équilibré, et chaque compte de TVA revient au solde attendu.

## 1. Décisions de l'éditeur du 09/12/2026

### 1.1 CO5, réponse 1A : la tenue de chaque exercice est choisie par le propriétaire

**Base (`cahier/2`)**
- `exercices_comptables.md` :
  - `tenue` : `piliqi` (par défaut), `cabinet_lie`, `hors_piliqi` (l. 26) ;
  - `tenue_choisie_par` (l. 27), toujours le propriétaire : clé composée `(societe_id, tenue_choisie_par) → users (societe_id, id)` (l. 47) et déclencheur `exercices_comptables_compte_qui_tient_la_comptabilite` (l. 74) ;
  - `lien_id`, `reprise_le`, `reprise_motif` (`lien_termine`, `acces_retire`) (l. 30 à 32), avec leurs contraintes (l. 55 à 59) ;
  - `exercices_comptables_tenue_avant_la_premiere_saisie` (l. 71), codé par L55, ses branches qui lisent `documents_remis` par L67 ;
  - `exercices_comptables_cloture_dans_l_ordre` (l. 73) : un exercice en `cabinet_lie` dont le FEC est remis compte comme clos.
- Accès exigés : le refus est **en base et dans le geste**.
  - En base : `exercices_comptables_cabinet_lie_avec_les_acces_exiges`.
  - Dans le geste `exercice_comptable.tenue`, avant toute écriture, avec ce message : « La tenue par votre cabinet demande que votre lien lui ouvre tous vos établissements, présents et futurs, les factures, les paiements, les avoirs, les clôtures de caisse, les factures d'achat, les avoirs fournisseur et les charges, et votre banque en lecture seule. » (plan, l. 2213).
  - Une sélection de tous les établissements d'aujourd'hui ne suffit pas : il faut `liens_cabinet.tous_les_etablissements`.
- Retrait d'un accès exigé, trois déclencheurs nouveaux. Chacun refuse le retrait sans la reprise faite dans la même transaction :
  - `liens_cabinet_tous_les_etablissements_d_un_exercice_tenu_par_le_cabinet` (`liens_cabinet.md`, l. 65) ;
  - `autorisations_cabinet_case_d_un_exercice_tenu_par_le_cabinet` (`autorisations_cabinet.md`, l. 31) ;
  - `partages_dossier_banque_d_un_exercice_tenu_par_le_cabinet` (`partages_dossier.md`, l. 35).
  - La fin du lien, de l'un ou l'autre côté, n'est jamais refusée : l'exercice devient « à reprendre ».
- `documents_remis.md` :
  - nature `fec` (l. 25) ;
  - `periode` aux dates de l'exercice (l. 27) ;
  - unicité `documents_remis_un_fec_par_exercice` (l. 44).
- `ecritures_societe.md`, `ecritures_societe_de_la_tenue_piliqi` : aucune écriture de la société dans un exercice qui n'est pas en tenue `piliqi` ; un exercice repris l'est.

**Plan, module 11, seconde partie, « Qui tient la comptabilité, qui produit le FEC »** (l. 2210 à 2237)
- Les trois tenues ; le propriétaire seul les choisit, depuis l'espace de sa société (page « Tenue de la comptabilité »).
- Le dossier du cabinet bâtit ses écritures à partir des seules pièces que le lien lui ouvre : LP-39, LP-30 et LP-40 (l. 2214).
  - Il ne lit jamais `ecritures_societe` ni les écritures générées de la société.
  - Aucun geste du cabinet n'écrit dans une table de la comptabilité de la société.
  - Cela remplace D2 : la lecture « proposée au coordinateur, RP6 » est retirée, et `ecritures.reprendre_documents` (module 16, l. 2869) ne change plus la tenue de la société. Ce geste est refusé pour un exercice que le client ne confie pas : « Cet exercice n'est pas confié à votre cabinet. »
- Le cabinet apprend quels exercices le client lui confie (dates et tenue seulement) par LP-37, sans entrée nouvelle : la phrase de la règle est à compléter (4.3).
- Stock de clôture : tranché par l'éditeur (message du coordinateur).
  - Le dossier lit, sans case, le stock et les chiffres du client (LP-39 ; LP-25 pour l'expert-comptable déclaré) et en tire la variation des stocks.
  - Aucun état n'est à déposer par le propriétaire (l. 2218).
  - L'écran nouveau « Stock et chiffres » est décrit au module 14 (l. 2732) ; voir 4.4.
- FEC : celui du dossier.
  - Le cabinet le remet dans la transaction de la sixième étape de la clôture de son dossier, et il se copie dans la société (`documents_remis`, nature `fec`).
  - Le propriétaire ou l'expert-comptable déclaré le télécharge, et chaque téléchargement s'inscrit au journal d'audit.
  - La société n'en produit aucun pour cet exercice (l. 2216 et 2217 ; export, l. 2365).
- Changements de tenue (l. 2222 à 2226) :
  - de `piliqi` : avant toute écriture enregistrée validée autre que les à-nouveaux. Seule exception : l'exercice en cours copié au rattachement (LP-66), tant que rien n'y a été validé depuis ;
  - de `hors_piliqi` : tant que l'exercice est ouvert ;
  - de `cabinet_lie` : par la reprise seule ;
  - un exercice clos, ou dont le FEC est remis, ne change plus de tenue.
- Reprise (l. 2227 à 2236). Elle remplace les à-nouveaux de reprise et le second fichier de D6 :
  - quand : à la fin du lien avant la remise du FEC, ou au retrait confirmé d'un accès exigé, avec la confirmation « Cet exercice est tenu par votre cabinet : retirer cet accès vous fait reprendre tout l'exercice dans PILIQI, où vous saisirez vous-même ce que le cabinet y avait fait. » ;
  - qui : toujours un geste de la société. Si le cabinet met fin au lien, l'exercice devient « à reprendre » (état calculé), et le propriétaire fait `exercice_comptable.reprendre` ;
  - écritures générées : celles de tout l'exercice, calculées depuis les documents (D20). La reprise n'en écrit aucune ;
  - numéros et figement : ceux d'une société toujours tenue dans PILIQI. **Aucune exception propre à la reprise** dans `ecritures_societe_periode_non_figee` : celles des écritures d'inventaire, des à-nouveaux et des extournes du premier jour suffisent (l'extourne d'ouverture, 3.6) ;
  - à-nouveaux : générés après une clôture dans PILIQI ; validés depuis le FEC remis de l'exercice précédent ; saisis depuis la balance de l'expert-comptable après une tenue hors de PILIQI ;
  - déclarations de TVA déposées par le cabinet : le propriétaire les note, et leur liquidation se génère ;
  - ce que la société saisit elle-même : l'affectation bancaire, les opérations diverses, les immobilisations, l'inventaire et la clôture. Rien du dossier ne se copie dans la société ;
  - ce que garde le cabinet : son dossier de l'exercice, en lecture. Il ne remet plus de FEC pour un exercice repris.
- Tests, un par point (plan, l. 2403 à 2405) :
  - tenue ;
  - retrait d'un accès exigé, avec ou sans confirmation, et refus par chacun des trois déclencheurs ;
  - reprise : écritures générées identiques, document pour document et numéro pour numéro, à celles d'une société jumelle ; une opération diverse d'un mois figé ; à-nouveaux depuis le FEC remis ; CA3 notées ; lecture du cabinet après la fin du lien ; FEC refusé après la reprise.
- EF-M01-15 redéfinie (D7) : plan, l. 2237 ; `cahier/1`, l. 440. « Déjà dans Piliqi », c'est la copie au rattachement ; sinon, le dossier part des pièces.
- CO5 est retirée des questions et écrite comme décidée (plan, partie 5, l. 3785).

**Modules 13, 14, 16 et 17**
- 13 : `liens_cabinet.origine` `declaration` (l. 2569) ; copie dans les gestes du lien (l. 2629).
- 14 : stock et chiffres sans case, et leurs tests (l. 2732, 2753).
- 16 : `ecritures.reprendre_documents` (l. 2869) ; colonnes `piece_uuid`, `piece_rang`, `copie_source_uuid` et leurs unicités (l. 2843).
- 17 : FEC du dossier d'un client en « Tenue par mon cabinet » et sa remise (l. 2965, 2978) ; inventaire du dossier (l. 2981).

**`cahier/5`**
- L53 : `exercices_comptables`, la tenue, ses refus et les trois déclencheurs.
- L55 : `exercices_comptables_tenue_avant_la_premiere_saisie` et ses tests (D11).
- L64 : clôture et extournes.
- L65 : FEC selon la tenue.
- L67 : remise du FEC et branches des déclencheurs qui lisent `documents_remis`.

**`cahier/4`, CS1** : réécrit (l. 2282 à 2341) d'après les décisions, avec des renvois à `comptabilite.md`, jamais à « RP6 ».

### 1.2 La copie du travail de l'expert-comptable déclaré au rattachement (LP-66)

- **Quand** : dans la transaction du geste qui rattache, par l'un de ses trois chemins :
  - `rattachement.automatique` : planificateur, module 14 ;
  - `rattachement.repondre` : le propriétaire de la société accepte la demande, module 13 ;
  - `lien.accepter` : désignation par le propriétaire, module 13.
  - Si la copie échoue, le rattachement n'a pas lieu (plan, l. 2870 à 2880).
- **Ce qui est lu, par LP-66 seule, depuis le contexte de la société** :
  - la comptabilité générale de chaque exercice tenu dans PILIQI ;
  - les charges de « Toute la société » et des établissements de la déclaration ;
  - les déclarations de TVA.
  - Jamais un document, une fiche, un brouillard, les opérations bancaires, un établissement hors de la déclaration, ni rien d'une autre société.
- **Tables de destination** :
  - module 16 : `exercices_dossier`, `ecritures`, `lignes_ecriture`, `lettrages`, `lignes_lettrage`, `pieces_dossier` (origine `copie_expert_comptable`) ;
  - module 17 : `immobilisations`, `annuites_amortissement`, `clotures_exercice_dossier`, `fec_generes` (motif `archive`, même empreinte), `plaquettes`, `declarations_fiscales` et `valeurs_declaration`, statut `deposee_par_la_societe` (l. 2932, 2939).
  - Chaque ligne copiée garde `copie_source_uuid`, sans aucune clé vers la société.
  - L'unicité (dossier, `copie_source_uuid`) refuse une seconde copie.
  - Pour l'exercice en cours, seules les écritures générées des mois figés sont copiées, celles qui ont leurs numéros définitifs.
- **Journal d'audit** : une entrée dans chaque société, avec les nombres de lignes, jamais leur contenu.
- **Tenue** : la copie ne change la tenue d'aucun exercice.
- **Tests d'isolation** (l. 2901 ; module 17, l. 2979) :
  - rien d'une autre société n'est lu : une seconde société qui a déclaré le même cabinet reste intacte et absente du dossier ;
  - aucune ligne de la société ne change ;
  - une copie qui échoue annule le rattachement ;
  - concurrence : un rattachement automatique et une acceptation simultanés ne copient qu'une fois.
- **Lecture permise** :
  - ligne LP-66 dans la table 1.7 (plan, l. 418), module 16, complétée au module 17 ; décompte au § 6.5 (l. 3993) ;
  - `verifier.py` : `LECTURES_PERMISES_DE_LA_REGLE = 66` (l. 40) ;
  - `verifier.test.js` (l. 211 à 215) : messages attendus mis à jour (65/66). C10 passe.
- **Registre (`cahier/7`)** : la ligne était fausse, et je l'ai corrigée.
  - Elle nommait `module-13`, `module-14` et `module-16`, avec les lots L50 et L53. Or la copie se code avec le dossier (module 16 : L53, L55, L56, L58) et se complète au module 17 (L60, L61, L64, L65, L66, L67). L50 (expert-comptable déclaré) ne fait que rattacher, sans copier.
  - Les deux lignes, `cabinets.md` (l. 194) et `isolation-et-lectures.md` (l. 1037), nomment maintenant `module-16-production-comptable-1.md` et `module-17-production-comptable-2.md`, lots L53 ; L55 ; L56 ; L58 ; L60 ; L61 ; L64 ; L65 ; L66 ; L67.

### 1.3 CO6, réponse 2A : « Tenue hors de PILIQI » acceptée

- Les marques « proposition soumise à l'éditeur » sont retirées, ainsi que la question CO6 ; D23 est sans objet.
- Plan : l. 2221 (la tenue), l. 3787 (la décision) ; export des écritures de gestion sous l'autre nom (l. 2365).
- `cahier/5` : la tenue en L53, l'export en L37.
- Registre : la ligne de la puce « Tenue hors de PILIQI » nomme L37 ; L53.

### 1.4 RP6

- Le texte est réécrit en puces courtes de règle dans `modules-etapes/rp6.md` (12 488 caractères). Le point 4.1 dit où le coller.
- Plan, `cahier/5` et CS1 renvoient à `comptabilite.md` ; aucune mention « RP6 » ne reste dans la copie (vérifié par `grep`).

## 2. Défauts du second contrôle

### Bloquant

**D1, la liquidation de la CA3**
- Plan, l. 2298 : les montants sont lus de `TvaDeLaPeriode` de la CA3, jamais des soldes.
  - Débit : chaque `44571…` (retards compris), `44574`, **`4452` et `44573`**.
  - Crédit : `44562` et `44566` ; **`44567` du crédit reporté (ligne 22)** ; `44551`, ou `44567` débit du nouveau crédit.
  - L'écart va en `658` ou `758`, **borné** à 0,50 € par ligne arrondie plus l'excédent de la taxe portée à la base × le taux.
  - Au-delà de la borne : aucune écriture, une alerte, et la clôture bloquée.
- Cas recalculés (l. 2330 à 2333) :
  - **17** : `4457111` D 1 234,56 + `44574` D 1,00 + `658` D 0,11 = 1 235,67 ; `44566` C 345,67 + `44562` C 200,00 + `44551` C 690,00 = 1 235,67. L'écart de 0,11 est sous la borne de 2,00 (quatre lignes arrondies).
  - **17 bis**, autoliquidation : `4457111` D 1 000,00 + `4452` D 200,00 = `44566` C 300,00 + `44551` C 900,00. Aucun écart ; `4452` est soldé.
  - **17 ter**, crédit reporté : en M−1, `4457111` D 200,00 + `44567` D 300,00 = `44566` C 500,00. En M, `4457111` D 1 000,00 = `44566` C 400,00 + `44567` C 300,00 + `44551` C 300,00. `44567` est soldé.
  - **17 quater**, encaissement en retard : `4457111` est créditeur de 100,00 entre les CA3 de février et de mars, puis soldé par celle de mars (D 600,00 = C 600,00). Une CA3 notée de 900 € pour 1 000,00 € calculés ne donne aucune écriture.
- `cahier/5`, L60 (l. 2111 à 2123), tests :
  - chaque cas équilibré ;
  - après chaque CA3, chaque compte de TVA revient à zéro sur les écritures comptées, sauf `44585…`, `44567` et `44551` ;
  - le retard du cas 17 quater ;
  - la CA3 au-delà de la borne ;
  - l'écart de 0,11 accepté.
- `lignes_ecriture_societe.md`, l. 51 : le refus des comptes `4452` à `4458` dans une écriture saisie dit que la TVA naît des déclarations de TVA, dont l'écriture est générée.

### À corriger

**D3, la déduction d'un acompte de prestation**
- Plan, l. 2279 : la TVA de l'acompte est débitée au compte où la facture finale a mis la sienne : `44585…` pour une prestation, `44571…` pour des biens ou sous l'option pour les débits.
- **Cas 6 bis** (l. 2319) : facture d'acompte, `4458511` C 50,00 ; son encaissement le vire (50,00). Facture finale : `706` C 833,33, `4458511` C 166,67 ; déduction : `4191` D 250,00, `4458511` D 50,00, `411` C 300,00. Encaissement des 700,00 : 116,67 virés de `4458511` vers `4457111`.
- Soldes : `4457111` créditeur de 166,67 ; `4458511`, `4191` et `411` à zéro.

**D4, la détaxe et le reçu d'acompte**
- Plan :
  - l. 2278 : « Facture d'acompte ou reçu d'acompte (série « RAC ») » ;
  - l. 2281 : « Visa de détaxe noté », `44571…` D, `411` du client comptoir C ;
  - l. 2282 : « Remboursement de la TVA au voyageur », `411` D, compte du mode C.
- **Cas 29** : ticket de 1 200,00 € du 10/03 ; visa noté le 20/04, `4457111` D 200,00, `411` C 200,00 ; la CA3 d'avril déclare 500,00 − 200,00 = 300,00, et sa liquidation débite 300,00 : `4457111` revient à zéro. Le remboursement en espèces, `411` D 200,00, `530` C 200,00, solde `411`.
- **Cas 30** : reçu d'acompte de 120,00 € TTC, `411` D 120,00, `4191` C 100,00, `4458511` C 20,00 ; son encaissement vire 20,00 de `4458511` vers `4457111`.
- Le compte de contrepartie (`411` du client comptoir ou `4671`) est posé dans CS1 (`cahier/4`, l. 2334).

**D5, le régime simplifié agricole et la dernière CA12 ou CA12E**
- Plan :
  - l. 2300 : CA12A notée ;
  - l. 2301 : dernière CA12 ou CA12E, écriture générée depuis sa note, au journal `TV` de l'exercice de son dépôt, sans exception de déclencheur ;
  - l. 2304 : affectation d'un acompte en `44581`.
- **Cas 31** : quatre acomptes de 1 200,00 en `44581`. La CA12A : `4457111` D 10 000,00 = `44566` C 4 000,00 + `44581` C 4 800,00 + `44551` C 1 200,00. `44581` est soldé.
- **Cas 32** : dernière CA12 de 2026, déposée le 04/05/2027 : `4457111` D 6 000,00 = `44566` C 2 500,00 + `44581` C 2 000,00 + `44551` C 1 500,00, au journal `TV` de 2027.
- Le choix entre écriture générée et exception du déclencheur est posé dans CS1 (`cahier/4`, l. 2335). `cahier/5`, L57 (acompte) et L60 (déclarations).

**D8, la `ValidDate`** : question ajoutée à CS1 (`cahier/4`, l. 2329), avec le § 250 cité. PILIQI retient le jour de l'inscription.

**D9, l'ordre de numérotation** : `ecritures_societe.md`, l. 80, est aligné sur le plan : ordre de `EcritureDate`, puis `ValidDate`, puis l'id. La phrase dit pourquoi les deux ordres coïncident pour une écriture de la table.

**D10, la ligne de vente qui cède une immobilisation**
- `lignes_facture.md` :
  - colonne `cession_immobilisation` (l. 40) ;
  - contrôle `lignes_facture_cession_d_une_immobilisation` (l. 56) : régime normal, sans produit ni service, en quantité 1 ;
  - note (l. 60) : l'avoir de cette ligne débite `757`.
- `immobilisations_societe.md` :
  - `prix_cession` est le HT de la ligne (l. 38) ;
  - `cession_ligne_facture_id` (l. 39) ;
  - clé composée `(etablissement_id, cession_ligne_facture_id) → lignes_facture (etablissement_id, id)` (l. 54) ;
  - unicité `immobilisations_societe_une_sortie_par_ligne_de_cession` (l. 50) ;
  - contrôle `immobilisations_societe_cession_par_sa_ligne` (l. 66) ;
  - déclencheur `immobilisations_societe_cession_de_sa_ligne` (l. 78) : une ligne marquée, d'une facture émise du jour de la sortie, et son HT pour prix ;
  - requête de nuit (l. 94).
- **Écart avec la correction attendue, voulu** : le lien va de l'immobilisation (société) vers la ligne (établissement), par la clé `(etablissement_id, …)`.
  - La ligne de vente, donnée d'un établissement, ne porte ainsi ni `societe_id` ni de clé vers une table de la société.
  - Le contrôle de C2 exige qu'une clé vers une table d'établissement commence par `etablissement_id`.
  - L'`etablissement_id` d'un bien de la société se remplit à la cession par l'établissement qui la facture.
  - Aucune lecture permise nouvelle : le propriétaire lit ses propres établissements, et l'expert-comptable déclaré lit les pièces sous ses cases.
- Qui marque la ligne : QE14 (partie 5).
- La clôture est refusée tant qu'une ligne de cession émise n'a pas de sortie (plan, l. 2342 ; `cahier/5`, L64).
- **Cas 28** : le même ordinateur cédé 400,00 € HT, `411` D 480,00, `757` C 400,00, `4457111` C 80,00.
- La créance suivie en `411`, puis reclassée en `462` à la clôture, est posée dans CS1 (l. 2332).
- Tests (plan, l. 2411) : chaque refus (ligne non marquée, brouillon, autre jour, autre société ou autre établissement, seconde sortie, produit ou régime de la marge), `757` et l'avoir, la clôture. `cahier/5`, L37 et L61.

**D11, les dépendances de L53** : le déclencheur `exercices_comptables_tenue_avant_la_premiere_saisie` et ses tests passent à **L55**, qui crée `ecritures_societe` (`cahier/5`, L53 et L55 ; `exercices_comptables.md`, l. 71). L53 garde ses dépendances (L48, L49, L51) et ne lit plus `ecritures_societe`.

### Mineurs

- **D12** : le cas 3 (plan, l. 2315) dit « ou, à la place, trois encaissements… ». `4458511` est soldé dans l'une et l'autre suite.
- **D13** : le repas en mission va en `6256` « Missions », les réceptions en `6257`, dans la correspondance (l. 2268) comme au cas 16 (l. 2329).
- **D14** : un seul identifiant par auxiliaire.
  - `VP` : l'uuid court du rachat (un rachat, un vendeur, un paiement).
  - `DV` : l'uuid court de l'objet déposé, aucune table de contrat de dépôt n'existant (plan, l. 2257 et 2502 ; `cahier/5`, L42, l. 1723).
- **D15** : L57 dépend de L56 et L37 (`cahier/5`, l. 2081).
- **D16** : `lignes_facture_editeur.md`, déclencheur `lignes_facture_editeur_taux_du_territoire_du_siege` (l. 52 et 54).
  - 2000 pour un siège en métropole ou en Corse ; 850 en Guadeloupe, en Martinique ou à La Réunion ; aucun taux ailleurs.
  - Compté dans `0-controle-verifier-isolation.md` (4 déclencheurs).
- **D17** : `lignes_inventaire_ouverture.md`, l. 47 : `taux_tva_deduite` est NULL quand `NOT suivi_stock`.
- **D18** : question ajoutée à ST1 (`cahier/4`, l. 2066) : la démarque inconnue réservée à l'établissement qui vend au comptoir, ou déclarée par le propriétaire.
- **D19** : question ajoutée à CS1 (l. 2333) : `657` pour une mise au rebut.
- **D20** : question ajoutée à ST1 (l. 2067) : le bien fabriqué, avec BOI-TVA-DED-60-30, § 110 et § 120, lus le 09/12/2026.
- **D21** : l'affectation bancaire de l'état de la TGCA porte l'écart d'arrondi d'au plus 0,50 € en `658` ou `758` (plan, l. 2304).
  - **Cas 33** : `44572` D 11,54 + `658` D 0,46 = `512101` C 12,00 ; `44572` est soldé. `cahier/5`, L57.
- **D22** : ligne « Relevé de la marge globale » (plan, l. 2295) : `707` D, `44571…` C, écrite au module 12 avec L44.
  - **Cas 34** (module 12, l. 2506) : ventes de 1 200,00 € TTC en `707`, achats de 600,00 €, marge globale de 600,00 €, TVA 600,00 × 20 ÷ 120 = 100,00 : `707` D 100,00, `4457111` C 100,00.

### Défaut trouvé pendant cette correction

- **L'ordre du journal `IN` à la clôture.** Les extournes de la clôture de N s'écrivent au journal `IN` de N+1, datées du 01/01. Or rien n'empêchait de valider avant elles une écriture d'inventaire de N+1, datée du 31/12/N+1. Le déclencheur, qui refuse une date antérieure à la dernière validée du journal, aurait alors refusé les extournes, et la clôture de N serait restée bloquée.
- Correction :
  - `ecritures_societe_periode_non_figee` refuse la validation d'une écriture `IN` tant que l'exercice précédent, tenu dans PILIQI, n'est pas clos, hors les extournes de sa clôture (`ecritures_societe.md`, l. 76) ;
  - plan, l. 2351 (clôture) et l. 2406 (tests) ; `cahier/5`, L64, tests.
  - Aucun décompte ne change.

## 3. Écritures d'inventaire (ajout du coordinateur)

Constat confirmé avant correction : aucune table pour les provisions, les charges et produits constatés d'avance ni le stock de clôture ; les factures non parvenues et à établir ne figuraient que dans `travaux_inventaire.md` (dossier du cabinet).

### 3.1 La table

**`travaux_inventaire_societe.md`** (nouvelle, 136 lignes)
- Partie 11 de `cahier/2` ; niveau société, `BelongsToSociete`, portée `SOCIETE`.
- Index : `0-index.md`, l. 212 ; `partie-11-banque-de-la-societe.md`, l. 19.
- Un travail par ligne. Types : `fnp`, `fae`, `cca`, `pca`, `charge_a_payer`, `produit_a_recevoir`, `provision`, `depreciation_stock`, `depreciation_creance`, `reclassement_creance`, `stock`, `impot`.
- Colonnes : comptes de bilan et de résultat, tiers, pièce, montant et TVA, période et base du prorata, `suite_de_id` et `variation` pour les provisions et dépréciations, statut (`propose`, `valide`, `ecarte`, `annule`), écriture, auteurs aux noms figés.
- Clés composées :
  - `(societe_id, exercice_id)` → `exercices_comptables` ;
  - `(societe_id, etablissement_id)` → `etablissements` ;
  - `(societe_id, fournisseur_id)` → `fournisseurs` ;
  - client et facture par `(etablissement_id, …)` → `clients` et `factures` de l'établissement du travail ;
  - `(societe_id, charge_id)` → `charges` ;
  - `(societe_id, suite_de_id)` → elle-même ;
  - `(societe_id, ecriture_id)` → `ecritures_societe` ;
  - trois comptes `(societe_id, …)` → `users`.
- Unicités :
  - uuid ;
  - (societe_id, id) ;
  - une ligne de stock par établissement et par exercice, tant qu'elle est proposée ou validée ;
  - une seule suite par travail ;
  - une écriture par travail, hors stock.
- Contrôles :
  - type connu ;
  - **comptes de son type**, liste fermée du PCG (p. ex. `408`/`44586`, `418`/`44587`, `486`, `487`, `15…` avec `6815`, `6865` ou `6875`, `39…` et `491…` avec `6817`, `416` ou `462`, `37`/`6037`, `444`/`695`) ;
  - tiers de son type ; montants ; prorata entier ; variation égale à la différence avec la suite ; statut et écriture.
- Six déclencheurs :
  - `…_valide_ni_change_ni_efface` ;
  - `…_de_la_tenue_piliqi` : exercice en tenue `piliqi` et ouvert ; stock daté du dernier jour ; période qui déborde la clôture ;
  - `…_pieces_de_son_travail` : client, facture et charge du bon établissement et de la bonne société ;
  - `…_suite_de_l_exercice_precedent` ;
  - `…_ecriture_de_son_travail` : journal `IN`, même exercice, dernier jour ;
  - `…_compte_qui_tient_la_comptabilite` : proposition de QE15.
- Requêtes de nuit ; compte dans `0-controle-verifier-isolation.md`, l. 123 (6).

**`travaux_inventaire.md`** (dossier du cabinet, réécrite)
- Mêmes types, mêmes comptes, `suite_de_id`, `variation`, période et prorata, statuts `propose`, `a_decider`, `valide`, `ecarte`.
- Unicités `une_suite` et `un_stock_par_exercice` ; deux déclencheurs nouveaux.
- Le stock y vient de LP-39 (décision de l'éditeur).

**Décomptes**
- C2 : 230 tables (`verifier.py`, l. 34).
- Plan, § 6.1 (l. 3843 à 3873) : module 11, 12 tables, 33 unicités (dont `ecritures_societe_une_extourne_d_ouverture`, 3.6), 64 clés, 60 contrôles, 57 déclencheurs (36 nommés) ; total 230, 406, 773, 322, 470 (181) ; 1 971 règles.
- « Tables nouvelles » : 10 (plan, « Tables nouvelles » ; `cahier/5`, 3.2).

### 3.2 L'écriture de chaque type et sa reprise à la réouverture

Calcul par une seule fonction, `base/calculs/inventaire.js`, pour la société et pour le dossier (plan, l. 2343 à 2350 ; tableau d'inventaire, l. 2309). Chaque validation écrit et valide son écriture au journal `IN`, datée du dernier jour de l'exercice, dans la même transaction. Ce sont des écritures enregistrées dans `ecritures_societe`, pas des écritures générées.

| Travail | Écriture | À la réouverture | Cas |
| --- | --- | --- | --- |
| Facture non parvenue | charge D HT, `44586` D TVA, `408` C TTC (auxiliaire `F`, `FC` ou `FC-DIVERS`) | extournée au 1er jour, journal `IN` | 35 |
| Facture à établir | `418` D TTC (auxiliaire du client), produit C HT, `44587` C TVA | extournée | 36 |
| Charge constatée d'avance | `486` D, charge C | extournée | 20 |
| Produit constaté d'avance | produit D, `487` C | extournée | 37 |
| Charge à payer, produit à recevoir | charge D, `4282`… C ; `4287`… D, produit C | extournés | — |
| Reclassement d'une créance (douteuse ou de cession) | `416` ou `462` D, `411` C du reste dû TTC | extourné (les encaissements créditent toujours `411`) | 39 |
| Provision, dépréciation | `variation` > 0 : dotation `68…` D, bilan C ; < 0 : bilan D, reprise `78…` C ; nulle : rien | jamais extournée : sa suite à la clôture suivante | 38, 39, 40 |
| Stock | `6037` D et `37` C du solde de `37` avant elle ; `37` D et `6037` C de la somme des lignes de stock | jamais extourné : remplacé à la clôture suivante | 21, 40 |
| Impôt sur les bénéfices | `695` D, `444` C | jamais extourné | 41 |

- Les extournes se font d'elles-mêmes à la dernière étape de la clôture, après les à-nouveaux, au journal `IN` de l'exercice suivant, datées de son premier jour, même s'il est figé. C'est l'exception déjà nommée de `ecritures_societe_periode_non_figee`.
- Si l'exercice suivant est tenu par le cabinet ou hors de PILIQI, la société ne reçoit ni à-nouveaux ni extournes (`ecritures_societe_de_la_tenue_piliqi`) ; elle les reçoit au geste qui le fait entrer dans PILIQI (3.6).
- Annuler un travail avant la clôture l'extourne le même jour.
- Un exercice qui ne suit pas une clôture dans PILIQI s'ouvre par l'« extourne d'ouverture » (3.6).

Cas recalculés (plan, l. 2360), en centimes :
- **20** : la charge constatée d'avance de l'assurance (1 200,00 payés le 01/10 pour douze mois) fait 900,00 au prorata des mois, et 120 000 × 273 ÷ 365 = 89 753,4 → **897,53** au prorata des jours (QE16).
- **35** : facture non parvenue, `6061` D 250,00, `44586` D 50,00, `408` C 300,00 ; extournée au 01/01, puis la facture de janvier ; `44586` et `408` sont soldés.
- **36** : facture à établir, `418` D 1 200,00, `706` C 1 000,00, `44587` C 200,00 ; extournée ; `418` et `44587` sont soldés.
- **37** : produit constaté d'avance, 1 200,00 du 01/09/2026 au 31/08/2027 : 8 mois sur 12, **800,00** ; 243 jours sur 365, 120 000 × 243 ÷ 365 = 79 890,41 → **798,90**.
- **38** : provision de 5 000,00, puis sa suite à 3 000,00 (`1511` D 2 000,00, `7815` C 2 000,00), puis à 0 (reprise de 3 000,00) ; `1511` est soldé.
- **39** : créance douteuse de 2 980,00 TTC, reclassée en `416` et extournée.
  - Base HT : 2 980,00 × 2 483,33 ÷ 2 980,00 = 2 483,33.
  - Dépréciée de moitié : 248 333 ÷ 2 = 124 166,5 → **1 241,67** (`6817` D, `491` C).
  - Payée en 2027, puis reprise de 1 241,67 ; `416`, `491` et `411` sont soldés.
- **40** : `37` à 3 100,00 à l'ouverture ; A 1 800,00 + B 1 650,50 = 3 450,50.
  - `6037` D 3 100,00, `37` C 3 100,00, puis `37` D 3 450,50, `6037` C 3 450,50.
  - Dépréciation de B : `6817` D 200,00, `397` C 200,00.
- **41** : impôt de 1 500,00 avec 1 200,00 d'acomptes en `444` (affectation, L57) ; `444` créditeur de **300,00**.

### 3.3 Lots et place dans `cahier/5`

- **L62** (`cahier/5`, l. 2135 à 2146, « Part de la société ») : la table, ses déclencheurs et ses clés, les gestes et leurs jetons, ce que PILIQI propose, l'écriture de chaque type, les cas.
  - Gestes : `inventaire_societe.saisir`, `.valider`, `.valider_stock` (sous verrou de l'exercice), `.ecarter`, `.annuler`.
  - PILIQI propose : une ligne de stock par établissement à « Stock à une date », la suite des provisions et dépréciations, le reclassement en `462` des créances de cession.
  - Côté dossier : la réécriture de `travaux_inventaire`.
- **L64** (clôture) : les extournes à la dernière étape ; la clôture refusée tant qu'un travail est encore proposé ; le nouvel ordre du journal `IN` (§ 2, dernier défaut) ; l'ouverture de chaque exercice par chacun de ses chemins (3.6).
- **L37** : la correspondance des comptes.
- **L57** : les acomptes d'impôt en `444` par l'affectation bancaire.
- **L65** : le FEC, avec l'inventaire.
- Le module 17 du plan (l. 2981) rejoue les cas 35 à 41 dans un dossier, et le travail de stock d'un client en « Tenue par mon cabinet » lit LP-39.

### 3.4 Tests

- **Écrits dans le plan, module 11** (l. 2408 à 2410), repris par la « Part de la société » de L62 :
  - un test par type sur ses cas, son écriture équilibrée, son journal, sa date, « à extourner » ou non ;
  - chaque extourne faite une seule fois ;
  - limites : 897,53 et 798,90 ; 900,00 et 800,00 ; une période qui finit le dernier jour refusée et une qui finit le lendemain acceptée ; une part égale à sa base acceptée et d'un centime de plus refusée ; une provision reprise jusqu'à zéro ; une suite au même montant sans écriture ; une ligne de stock à zéro ;
  - chaque refus en base ;
  - isolation : clés composées ; client ou facture d'un autre établissement ; « Page introuvable » par l'uuid d'une autre société ; administrateur, comptable, vendeur, observateur et cabinet refusés ;
  - concurrence : deux validations du même travail donnent une écriture ; deux validations du stock, une seule variation ;
  - la même fonction rend les mêmes lignes pour la société et pour le dossier ;
  - en navigateur, chaque geste de l'écran « Inventaire », et le changement de type ou le prorata affiché sans appel.
- **`cahier/7`** : le fichier `module-11-tableaux-de-bord.md` n'est pas encore écrit. Selon `0-lire-ce-cahier.md`, il s'écrit « quand le module 11 est conçu », avec la maquette ; il prendra ces tests tels quels, en entrées.
  - Le registre est à jour : la ligne de `comptabilite.md` « PILIQI tient toute la comptabilité générale… » (`registre.md`, l. 508) nomme `module-11`, `module-16` et `module-17`, les lots L36, L37, L53, L55, L57 à L62, L64 à L67, et les sortes « base, action, calcul, concurrence ».
  - C16 le contrôle et passe.

### 3.5 Ce que la règle ne tranche pas

Trois questions, en partie 5 du plan et en partie 5 ci-dessous : QE15 (qui saisit les provisions et tout l'inventaire en tenue dans PILIQI), QE16 (prorata des jours ou des mois), QE14 (cession). En droit, trois questions sont ajoutées à CS1 (`cahier/4`, l. 2337 à 2339) :
- le reclassement annuel en `416` ;
- le stock de clôture à « Stock à une date » ;
- la TVA d'une facture à établir pour une livraison de biens.

### 3.6 L'ouverture d'un exercice qui ne suit pas une clôture dans PILIQI

Trouvé en relisant le point 2 du coordinateur (le contre-passement à la réouverture).
- Le défaut : les extournes n'étaient écrites qu'à la clôture d'un exercice tenu dans PILIQI. Plusieurs chemins ouvrent un exercice dans PILIQI sans une telle clôture juste avant :
  - l'exercice qui suit un exercice tenu par le cabinet, avec son FEC remis ;
  - la reprise ;
  - le passage de `hors_piliqi` à `piliqi` ;
  - le premier exercice d'une société qui tenait déjà une comptabilité.
- Sur ces chemins, les à-nouveaux portaient les soldes de rattachement (`408`, `44586`, `418`, `44587`, `486`, `487`, charges à payer, produits à recevoir, `416`, `462`), et rien ne les extournait.
  - Une écriture saisie au premier jour d'un mois figé était refusée.
  - Une provision venue de ces à-nouveaux ne pouvait jamais se reprendre : sans suite possible, sa `variation` faisait une seconde dotation.
- Correction : plan, module 11, « Ouverture d'un exercice (L64) », l. 2352 à 2357.
  - Après une clôture dans PILIQI : à-nouveaux générés et extournes, à la clôture, ou dans la transaction du geste qui fait entrer l'exercice dans PILIQI (`exercice_comptable.reprendre`, ou `exercice_comptable.tenue` de `hors_piliqi` vers `piliqi`) ; plan, l. 2224 et 2233.
  - À-nouveaux venus d'ailleurs : geste nouveau `a_nouveaux_societe.valider`, avec son jeton.
    - Il valide ensemble l'écriture `AN` et l'**extourne d'ouverture** : origine nouvelle `extourne_ouverture`, journal `IN`, datée du premier jour, une par exercice (unicité `ecritures_societe_une_extourne_d_ouverture`).
    - Depuis un FEC remis, PILIQI propose l'inverse de ses écritures du dernier jour qui touchent un compte de rattachement ; depuis une balance, le compte qui valide en saisit les lignes.
    - La validation est refusée tant qu'un compte de rattachement ne revient pas à zéro au centime (`ecritures_societe_equilibree_a_la_validation`).
  - Exception nommée de `ecritures_societe_periode_non_figee` : l'extourne d'ouverture datée du premier jour.
    - Le même déclencheur garde l'ordre : aucune autre écriture `IN` avant les extournes, et pas d'à-nouveaux après une écriture `IN` validée.
  - `lignes_ecriture_societe_compte_connu` : l'extourne d'ouverture ne prend que `44586` et `44587` parmi les comptes de TVA de `4452` à `4458`.
  - `exercices_comptables_tenue_avant_la_premiere_saisie` : les extournes ne comptent pas, comme les à-nouveaux. Sans cela, un exercice dont le précédent a été clos dans PILIQI ne pourrait plus passer au cabinet.
  - Provision ou dépréciation venue d'à-nouveaux extérieurs : colonne nouvelle `travaux_inventaire_societe.montant_ouverture`.
    - Le premier travail n'a pas de suite ; `variation` = `montant` − `montant_ouverture`.
    - La somme des soldes d'ouverture d'un compte ne dépasse pas son solde d'à-nouveaux (`…_suite_de_l_exercice_precedent`).
    - Contrainte `…_variation_des_provisions` complétée.
- **Cas 42** (plan, l. 2360) :
  - 2026 tenu par le cabinet ; le FEC remis porte au 31/12/2026 la facture non parvenue du cas 35, la charge constatée d'avance du cas 20 et la provision du cas 38.
  - Extourne d'ouverture du 01/01/2027 : `408` D 300,00, `6061` C 250,00, `44586` C 50,00, `616` D 900,00, `486` C 900,00. Débits 1 200,00 = crédits 1 200,00 ; `408`, `44586` et `486` à zéro.
  - Au 31/12/2027, la provision est ramenée à 3 000,00 depuis son solde d'ouverture de 5 000,00 : `1511` D 2 000,00, `7815` C 2 000,00 ; `1511` à 3 000,00, comme au cas 38.
- Tests (plan, l. 2407 ; `cahier/5`, L64), un par chemin :
  - chaque compte de rattachement à zéro au premier jour, même mois figé ;
  - une extourne qui laisse `408` à 0,01 € refusée ; une seconde extourne d'ouverture refusée ;
  - les deux refus d'ordre du journal `IN` ;
  - la provision du cas 42, et un solde d'ouverture de 5 000,01 € refusé ;
  - le passage de `piliqi` à `cabinet_lie` toujours permis avec les seuls à-nouveaux et leurs extournes.
- `rp6.md` porte la règle (« Inventaire et clôture »).
- Qui valide les à-nouveaux et l'extourne d'ouverture : les comptes de QE15.

## 4. Textes pour le coordinateur

### 4.1 RP6

`/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/rp6.md` :
- puces de règle à coller dans `comptabilite.md`, après ses trois décisions : tenue, écritures, comptes, TVA et banque, inventaire et clôture, FEC ;
- puis les phrases à n'écrire qu'après la réponse à QE14, QE15 et QE16.

### 4.2 RP1 à RP5

Inchangés depuis `correction.md`.

### 4.3 Phrases de règle à réécrire

- `isolation-et-lectures.md`, l. 86 (LP-37) : après « et les autorisations qu'il accorde au cabinet », ajouter « , dont les dates et la tenue de chaque exercice qu'il lui confie ». C10 reste à 66.
- Après le collage de `rp6.md` :
  - lancer `registre_cahier7.py completer`, qui ajoute une ligne par puce nouvelle ;
  - chacune prend `module-11-tableaux-de-bord.md` (avec `module-16` et `module-17` pour les puces que le dossier partage : périodes, numéros, FEC) ;
  - lots : tenue, L53, L55, L65, L67 ; écritures, L37, L55 ; comptes, L37 ; TVA, L60 ; banque, L57 ; inventaire, L62 ; clôture, L64 ; FEC, L37, L65 ;
  - sorte « action », « calcul » pour les comptes et la TVA, « concurrence » pour la numérotation et l'inventaire.
- Toujours non écrites dans les règles de la copie, proposées dans `correction.md`, partie 6 :
  - ST1 dans `achats-et-stock.md` ;
  - les unités dans `catalogue.md` ;
  - la TVA des factures de l'éditeur (AB1) dans `societe-et-etablissements.md`.

### 4.4 Écran nouveau « Stock et chiffres » (image à faire accepter)

Plan, module 14, l. 2732.
- Où : dans le dossier d'un client lié (LP-39) et dans « Ventes et achats » de l'expert-comptable déclaré (LP-25), en lecture seule.
- Contenu :
  - le stock de chaque établissement ouvert, article par article (désignation, référence, quantité, valeur au coût moyen pondéré), à la date choisie ;
  - les chiffres du client par mois et par année (ventes, achats, charges, TVA, stock), sur les seuls établissements ouverts.
- Aucun bouton de comptage, de casse ni d'ajustement.
- Gestes :
  - changer de mois, d'année ou d'établissement dans la période chargée : affichage, sans appel ;
  - choisir une autre date du stock : une lecture.
- Tests (l. 2753) :
  - lu sans case, même toutes les cases décochées ;
  - un établissement non ouvert n'a ni stock ni part dans les chiffres ;
  - la valeur égale « Stock à une date » de la société ;
  - tout geste de stock refusé à un compte du cabinet et à l'expert-comptable déclaré ;
  - lien terminé : « Page introuvable ».

## 5. Questions de produit pour l'éditeur

Plan, partie 5, l. 3776 à 3778.

**QE14 : qui marque une ligne de facture « Cession d'une immobilisation de la société »**
- A. Tout compte qui prépare la facture dans l'établissement la marque sur le brouillon. La sortie de l'immobilisation, qui la désigne, reste aux comptes de QE15. La clôture est refusée tant qu'une ligne marquée émise n'a pas de sortie.
- B. Le propriétaire seul, quand il vend dans cet établissement.
- C. Aucune marque : le prix va en `707`, puis se reclasse en `757` par une opération diverse.
- **Recommandation : A.** La facture se fait là où l'on vend, et la clôture rattrape un oubli de sortie. C laisse le chiffre d'affaires faux jusqu'à la correction.

**QE15 : qui tient la comptabilité générale de la société en « Tenue dans PILIQI »** : opérations diverses, immobilisations et leur sortie, travaux d'inventaire (provisions comprises), à-nouveaux, affectation bancaire, clôture.
- A. Le propriétaire et l'expert-comptable déclaré seuls, comme l'export du FEC (`comptabilite.md`).
- B. A, plus une autorisation « Comptabilité » que le propriétaire coche à un administrateur ou à un comptable de la société.
- C. Le propriétaire seul.
- **Recommandation : A** pour la mise en production : c'est la règle déjà écrite pour le FEC, et la base la garde par trois déclencheurs (`…_compte_qui_tient_la_comptabilite`). B peut venir plus tard sans rien défaire.

**QE16 : charge ou produit constaté d'avance, au prorata des jours ou des mois**
- A. Un choix de chaque travail : les mois sont proposés quand la période commence un premier jour et finit un dernier jour de mois, les jours sinon. Le dossier du cabinet garde son paramètre (EF-M10-02).
- B. Un réglage de la société.
- C. Toujours les jours.
- **Recommandation : A.** Les cas 20 et 37 montrent l'écart : 900,00 ou 897,53 ; 800,00 ou 798,90.

**Le stock de clôture en « Tenue par mon cabinet »** : ce n'est plus une question. Le coordinateur m'a transmis la décision de l'éditeur : le cabinet et l'expert-comptable déclaré lisent le stock et les chiffres sans case (LP-39, LP-25), sans dépôt par le propriétaire. C10 reste à 66.

## 6. Contrôles

Depuis `maquette-et-cahier/`, après la dernière modification :
- `generer_schema.py` : 253 tables lues, 237 hors partie 18, **230 générées** ; `schema.js` fait 528 300 octets.
- `verifier.py` : sortie 0, aucun échec (journal : `modules-etapes/verif-2.log`).
- `node --test 'maquette/tests/base/*.test.js'` : **2 844 tests, 2 844 passés**, 0 échec (`modules-etapes/node-2.log`).
- `build.py`, puis `build.py --publique` : sortie 0, C0 à C18 passés.
  - La première construction met à jour `maquette/piliqi-demo.html` et `piliqi-demo-publique.html`. Les deux embarquent `schema.js`, qui change légitimement : ils font partie de l'envoi.
  - Les deux constructions relancées ensuite laissent **`git status --short` identique** et les **empreintes SHA-256 des deux pages identiques** (`modules-etapes/status-avant-2.txt` / `status-apres-2.txt`, `sha-avant-2.txt` / `sha-apres-2.txt`).
- Fichiers changés : 26 (`git status --short`), dont les deux pages construites et un nouveau (`travaux_inventaire_societe.md`).

## 7. Ce qui reste à faire

- Les images des écrans nouveaux, à faire accepter avant le code : « Tenue de la comptabilité », « Inventaire », « Immobilisations », « Clôture de l'exercice », « Comptes annuels et liasse », « Journaux et écritures », « Stock et chiffres », le rapport du contrôle de l'export.
- `cahier/7` : écrire `module-11-tableaux-de-bord.md`, `module-16-…` et `module-17-…` quand ces modules sont conçus, en reprenant les tests du plan. Compléter le registre après le collage de `rp6.md` (4.3).
- `cahier/6` : les lignes des gestes nouveaux (`exercice_comptable.tenue`, `exercice_comptable.reprendre`, `inventaire_societe.*`, `immobilisation_societe.sortir` avec sa ligne de cession), à écrire avec le module 11, comme le veut `0-lire-ce-cahier.md`.
- Les réponses de l'éditeur à QE14, QE15 et QE16. Avec elles, les phrases de la fin de `rp6.md`, et la mise à jour du plan et de `cahier/2` si une autre option est retenue : déclencheurs `…_compte_qui_tient_la_comptabilite`, champ de prorata.
- Les réponses du professionnel à CS1 et à ST1 (questions nouvelles : D5, D8, D10, D18, D19, D20, inventaire).
- Les colonnes « Avant nettoyage » des modules restent historiques : seul le § 6.1 donne l'état actuel.
- Non fait, hors consigne : le dossier du cabinet (modules 16 et 17) n'a pas encore la même règle d'ordre du journal `IN` (§ 2, dernier défaut), ni l'extourne d'ouverture de ses à-nouveaux importés (`import.ecritures`) (3.6). À reporter quand ces modules seront repris.
