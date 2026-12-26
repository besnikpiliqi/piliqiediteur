# Vérification indépendante de la partie societe/charges (après la passe de corrections 2)

Fichiers vérifiés : `sortie/societe/charges*` (principal, `charges.ecrans.md`, `charges.ecrans-2.md`, `charges.donnees.md` à `-4.md`, `charges.regles.json`, `charges.noms.tsv`, `charges.tables-proposees.json`), comparés aux copies d'avant la passe (`travail/charges-correction-2/avant-origine/`). Je n'ai changé aucun de ces fichiers. J'ai écrit seulement dans `travail/charges-verif-1/`.

Résultat : 2 défauts bloquants (B1, B2) et 12 non bloquants (N1 à N12). ok = faux.

## 1. Assemblage

- `python3 -I outils/assembler.py societe/charges` : code de sortie 1, « 12 problème(s) ; 0 avis ». Les 12 problèmes sont tous « nom absent de donnees/noms-partages.tsv » et portent exactement sur les 12 noms de `charges.noms.tsv`. C'est attendu, puisque le registre n'est pas encore fusionné. Aucun autre problème.
- Tailles assemblées dans `parties/societe/` :

| Fichier | Caractères |
|---|---|
| charges.md | 35 941 |
| donnees | 30 265 |
| donnees-2 | 30 593 |
| donnees-3 | 30 197 |
| donnees-4 | 29 720 |
| ecrans | 22 739 |
| ecrans-2 | 23 202 |

  Toutes sont sous 36 000. Le principal n'a que 59 caractères de marge.
- `charges.regles.json` : 89 identifiants, dans le même ordre qu'avant. Ce sont exactement ceux de `regles-par-partie.tsv` pour la partie : aucun ne manque, aucun n'est en trop. Seul le premier sous-titre a été raccourci, en « Charges ».

## 2. Rien ne se perd

J'ai comparé les jetons d'avant et d'après par script (`jetons.py`, `lignes.py`, `lignes2.py`) : noms entre accents graves, citations, codes d'écran, lots, essais.

- 41 écrans avant, 41 après. 43 gestes avant, 43 après, avec les mêmes codes et les mêmes nombres de boutons par écran. Seule la note « non suivi, l. 31 » de F14.9 change : elle renvoie maintenant à l'écart O11.
- Le tableau des droits est recopié tel quel. Les 12 tests de serveur sont tous là. Le code existant repris est recopié tel quel.
- Disparus exprès : `commun/ecritures-comptables` comme auteur des écritures (devenu `societe/ecritures`), `outillage.md:53` (devenu `:60`), les anciens noms de fichiers d'essai, et « régler les types habituels » (devenu `ReglerLesTypesHabituelsAction`). La phrase « les charges, notes de frais et indemnités déjà faites restent lisibles » est reformulée en `charges.ecrans.md:19`.
- Faits perdus :
  - N1 : l'ancien point 13 notait que `cahier/5` range `fichiers_en_controle_societe` en L79. La section 8 la crée en L34 sans plus dire l'écart avec `cahier/5`, et « À reporter hors de cette partie » ne le reprend pas.
  - L'ancien point 11 disait « à dessiner et faire accepter avant le code » : voir le défaut bloquant B1.

## 3. Section 9

- Les 19 lignes (8 « Question : », 11 « Trou : ») commencent toutes par le bon mot.
- Les écarts O11, L3 et E10.1 sont à côté de leur bouton ou de leur écran, et chacun est tranché par une règle :
  - O11 : `charges-et-tva.md:31`.
  - L3 : `charges-et-tva.md:89`.
  - E10.1 : `charges-et-tva.md:35` et `:63`. J'ai cherché les deux textes dans les pages HTML de `en-cours/images-module-10` (recherche de texte seulement) :
    - « Véhicule utilitaire (100 » est présent dans les 15 pages ajouter-une-charge.
    - « Fournisseur établi hors de France » est présent dans F10.8, F10.9 et F10.13, et aussi dans `E10.1-ajouter-une-charge-service-hors-de-france`.
  - N2 : la liste de pages de l'écart E10.1 (`charges.ecrans-2.md:11`) oublie cette dernière page pour « Fournisseur établi hors de France ».
- **Bloquant B1** : H1 est un vrai trou, caché parmi les écarts. L'ancien point 11 disait : « Joindre la pièce d'une charge déjà enregistrée (reprise, refusée faute de place) n'a pas d'écran. Option a : zone « La pièce » dans « Écrire les chiffres », à dessiner et faire accepter avant le code. »
  - Il est devenu, au geste H1 de `charges.ecrans.md:92`, un « Écart de la maquette » avec « image à refaire accepter ».
  - Or aucune image n'existe : c'est un écran manquant, pas un écart (CONSIGNES.md:112, protocole point 8).
  - La place dans « Écrire les chiffres », qui était seulement l'option a, est maintenant écrite comme décidée.
  - Ce point n'est plus dans la section 9.

## 4. Tables proposées

Les 7 entrées sont bonnes :
- Chaque extrait se retrouve mot pour mot dans sa ligne de règle (script `verif_tables_proposees.py`).
- Chaque partie propriétaire existe dans `parties.json`.
- Aucune entrée n'est en double avec `tables-par-partie.tsv`. `users` est une colonne seule, à `societe/comptes`.

## 5. Noms partagés

- La section « ### Noms partagés » donne 15 noms. `charges.noms.tsv` en donne 12 : il laisse de côté `verrouiller_lien_du_cabinet`, `lien_actif_du_cabinet_pour_les_charges` et `compte_dans_la_place`, déjà au registre avec les bons propriétaires (observation).
- Chaque partie propriétaire existe.
- Les 3 noms fournis sont bien tenus par la partie :
  - `ImporterEnChargeAction` : geste H2.
  - `EnvoyerDesFichiersEnControleAction` : fiche `fichiers_en_controle_societe`.
  - `charges_a_valider_des_liens_du_cabinet` : fonction de `charges.donnees-2.md`.
- Non bloquants :
  - N3 : les fonctions communes `sans_casse_ni_accents` et `forme_compacte` sont employées par les fiches (`charges.donnees.md:12`, `charges.donnees-4.md:34`, `:58`) mais ne sont ni dans la liste ni au registre. `etablissement/factures` demande la première à `commun/tables-de-la-base`.
  - N4 : plusieurs noms demandés désignent la même fonction qu'une partie sœur demande sous un autre nom. La fusion par nom exact ne les rapprochera pas :

| Ici (charges) | Ailleurs |
|---|---|
| `FonctionPrise` | `GardeDesFonctions` (factures, tableau-de-bord) |
| `JetonDeDemande` | `EnregistrerJeton` |
| `EcrireAuJournalAudit` | `InscrireAuJournal` |
| `GenererLesEcritures` (`societe/ecritures`) | `GenererEcriture` (`cabinet/ecritures`) |

## 6. Essai SQL

- Premier lancement : psql = 3. Mon `initdb` avait pris la locale C, en SQL_ASCII, et `translate()` y travaille octet par octet (« ÉCHEC R1 »). La faute vient de mon environnement, pas de l'essai. Grappe arrêtée (0) et effacée (0).
- Second lancement, avec `--locale=C.UTF-8 --encoding=UTF8` comme le veut `outillage.md:40`, port 55121, `/dev/shm/charges-verif-1-pg` :
  - initdb 0, démarrage 0, psql 0.
  - 102 « NOTICE: OK ».
  - Sortie identique à `essai-charges-2.sortie.txt`, à une ligne d'horodatage près (`now()`).
  - Contrôle de l'isolation : 0 ligne. Aucun nom de plus de 63 octets. Place comptée : 2 848 octets.
- Plans (EXPLAIN) :

| Essai | Index lu |
|---|---|
| X1 | `charges_du_mois_idx` |
| X2 | deux parcours de `charges_etablissement_mois_idx`, pas sur l'index seul, comme le dit la fiche |
| X3 | `charges_etablissement_mois_idx` |
| X4, X5 | `charges_a_valider_idx` |
| X6 | `charges_deposant_idx`, à rebours |
| X7 | `charges_fournisseur_numero_idx` |
| X8 | `charges_fournisseur_mois_ttc_idx` |
| X9 | `LIKE` sur `societe_id` seul, comme le dit la fiche |
| X10 | `charges_fournisseur_cle_idx` en entier, 75 = 75 |
| X11 | `pieces_de_charge_charge_ordre_idx` |
| X12 | `trajets_cumul_idx`, sur l'index seul |
| X13 | `trajets_compte_idx` |
| X14 | `vehicules_personnels_compte_idx`, à rebours |

  X1 à X10 se lisent sans réglage forcé, sur les 80 000 charges fictives. X11 à X14 se lisent sous `enable_seqscan = off`, les tables n'ayant que les lignes des essais.
  Contrôle de la nuit de la place, en essai complémentaire (`essai-complement2.sql`, psql 0) : lecture sur l'index seul de `pieces_de_charge_place_idx` et de `fichiers_en_controle_societe_place_idx`. Ce plan est lui aussi forcé par `enable_seqscan = off`, sur des tables presque vides : il montre seulement que ces index répondent à la requête. `textlike` n'est pas leakproof, `text_ge` et `text_lt` le sont.
- Non bloquants :
  - N5 : `charges.donnees.md:3` dit « sur 80 000 charges fictives, essais X1 à X14 » sans préciser que X11 à X14 sont forcés par `enable_seqscan = off`, alors que le script le dit.
  - N6 : l'étiquette `\echo` de X2 dans `essai-charges-2.sql` nomme encore `charges_du_mois_idx`, alors que la fiche nomme `charges_etablissement_mois_idx`.
- Fin : grappe arrêtée (0), dossier effacé (0). Aucun autre dossier de `/dev/shm` touché.

## 7. Fiches

Ce que j'ai relu, et contre quoi :
- Contre `cahier/2` et les règles, colonne par colonne : `charges`, `types_de_charge_de_la_societe`, `lignes_de_charge` et `fichiers_en_controle_societe`.
- Contre les règles seules (`charges-et-tva.md:51`-`:54`), `cahier/2` n'ayant pas leur fichier : `vehicules_personnels`, `kilometres_hors_piliqi` et `trajets`.
- `pieces_de_charge` n'a été relue que sur sa ligne « Modèle » et sur le PDF d'une photo de facture papier, pas colonne par colonne.

Points relus : clés composées, unicités dans la portée, sécurité au niveau des lignes, index d'écran, ligne « Modèle ».

- Les changements de la passe sont tous annoncés.
- `charges` contre `cahier/2` : les écarts suivent tous une règle ou sont annoncés.
  - Aucune unicité fournisseur et numéro. C'est la règle `charges-et-tva.md:41` (un doublon d'une charge que la personne ne voit pas s'enregistre), annoncé « à refaire ».
  - `fournisseur_hors_france` et `vehicule_utilitaire` sont remplacés par `autoliquidation` et la nature de ligne (`:35`, `:63`).
  - `charge_corrigee_id` et `nature_correction` deviennent `charge_d_origine_id` et `nature`.
  - Le compteur de corrections retiré est annoncé.
  - `mois_tva` passe en `date`.
  - Les auteurs passent à deux auteurs (règles communes).
- **Bloquant B2** : les lignes « Modèle » contredisent `tables-de-la-base.md:214` (« La société, l'établissement, … et les montants enregistrés ne sont jamais remplissables »). Le défaut existait avant la passe, et la relecture ne l'a pas relevé.
  - `Charge::$fillable` contient `etablissement_id`, et le montant `ttc_annonce` (`charges.donnees.md:130`).
  - `LigneDeCharge::$fillable` contient `ht`, `tva`, `tva_deductible` et `taxe_de_la_piece` (`charges.donnees-2.md:113`).
  - Ni écart ni point ouvert ne le dit.
  - Preuve à l'appui : `charges-et-tva.md:36` interdit au client d'écrire `mois_tva` et la TVA déductible proposée ; le `$fillable` n'en garde pas trace.
  - `numero_piece` n'est pas en cause : c'est le numéro du fournisseur, pas un numéro de PILIQI.
- Non bloquants :
  - N7 : `types_de_charge_de_la_societe`, la colonne `nature` de `cahier/2` devient `type_piliqi`. Cela suit `charges-et-tva.md:31`, mais la fiche ne le range pas parmi ce qui est « à refaire » (`charges.donnees.md:40`).
  - N8 : `fichiers_en_controle_societe`, la ligne « Écarts au `cahier/2` » (`charges.donnees-2.md:74`) oublie deux écarts, tous deux tenus par une règle :
    - l'unicité `(envoi, ordre)` devient `(societe_id, envoi, ordre)` (protocole, point 2) ;
    - `accepte` n'implique plus « jointe », un fichier accepté pouvant ne rejoindre aucune pièce (`conservation-et-effacements.md:41`).
- Conforme : la suppression par E7 des envois liés à une charge non validée, avant 30 jours, suit `conservation-et-effacements.md:46`.

## 8. Relecture précédente

- Corrigés : CH-R01, CH-R02, CH-R03, CH-R04, CH-R05, CH-R06, CH-R08, CH-R09, CH-R10, CH-R12 et CH-R13.
- CH-R06 : `charges.donnees-2.md:27` dit aussi où va le PDF d'une photo de facture papier.
- CH-R11 : aucun nom de formule ne reste (vérifié par grep).
- CH-R07 est « écarté ». La raison tient : `abonnements-formules.md:31` dit, à la fin de la ligne, que tant que la page d'abonnement d'un cabinet n'existe pas, la garde ne lui refuse rien. Le test demandé existe (`charges.ecrans-2.md:61`).
- Tous les points sont donc corrigés ou rangés.

## Défauts non bloquants hérités, que la passe n'a pas introduits

- N9 : « Tables lues » attribue `dossiers_cabinet` et `equipes_dossier` à `societe/cabinet-comptable`. `tables-par-partie.tsv` les donne à `cabinet/dossiers` et `cabinet/membres-et-equipes`, si bien que D3 et le trou 9 envoient la demande des politiques à la mauvaise partie.
- N10 : `charges.donnees-4.md` lit le « prorata » dans `credits_de_tva`, qui n'en a pas. Cela contredit le trou 7 (`prorata_deduction` proposée) et laisse sans source `lignes_de_charge.prorata_applique`.
- N11 : la troisième fonction de la place, celle « des seuils », n'a pas de nom (D16 n'en nomme que deux).
- N12 : `immobilisations` est au niveau « Cabinet » dans `tables-par-partie.tsv`, alors que `CreerUneImmobilisationAction` l'écrit pour une société cliente. C'est à la partie propriétaire de le régler.

## Corrections attendues des bloquants

- B1 : remettre le point en section 9, en « Trou : » : la zone « La pièce » d'une charge déjà enregistrée (reprise, refusée faute de place) n'a pas d'écran.
  - Option a : la zone dans « Écrire les chiffres », à dessiner et faire accepter avant le code.
  - Dans la ligne H1 de `charges.ecrans.md:92`, remplacer « Écart de la maquette … image à refaire accepter » par « non dessinée (trou N de `charges.md`) ».
  - Le principal n'a que 59 caractères de marge sous 36 000 : raccourcir ailleurs, ou mettre le détail dans « Détail des points ouverts » de `charges.donnees-3.md` avec une ligne courte en section 9.
- B2 : retirer `etablissement_id` et `ttc_annonce` de `Charge::$fillable`, et `ht`, `tva`, `tva_deductible` et `taxe_de_la_piece` de `LigneDeCharge::$fillable`. L'action les écrit elle-même depuis `validated()`, après avoir relu l'établissement dans la liste d'écriture du contexte.
  - Si l'auteur tient que les montants tapés depuis la pièce ne sont pas des « montants enregistrés », il l'écrit en « Question : » citant `tables-de-la-base.md:214`, au lieu de le décider en silence.
