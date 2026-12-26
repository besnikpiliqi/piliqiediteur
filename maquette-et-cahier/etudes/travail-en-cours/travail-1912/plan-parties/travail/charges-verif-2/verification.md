# Vérification indépendante, deuxième passe : `societe/charges`

Fichiers relus : `sortie/societe/charges.md`, `.ecrans.md`, `.ecrans-2.md`, `.donnees.md`, `.donnees-2.md`, `.donnees-3.md`, `.donnees-4.md`, `.regles.json`, `.noms.tsv`, `.tables-proposees.json`, `.relecture.md`, `.relecture.json`, `.corrections-3.md`. Comparaison avec les copies de `travail/charges-correction-2/avant-origine/`. Je n'ai écrit que dans ce dossier. Seul `outils/assembler.py`, lancé comme la consigne le veut, a écrit de lui-même l'assemblage de la partie dans `parties/societe/`.

Résultat : un défaut bloquant (V2-0) et six défauts non bloquants (V2-1 à V2-6), listés à la fin, plus trois observations. Le défaut bloquant existait déjà dans `avant-origine/` ; ni la relecture ni la vérification 1 ne l'avaient relevé.

## 1. Assembleur

Commande : `python3 -I outils/assembler.py societe/charges`. Code de sortie 1, « 1 partie(s) assemblée(s) ; 14 problème(s) ; 0 avis ».

Les 14 problèmes sont tous « nom absent de donnees/noms-partages.tsv ». Ils portent exactement sur les 14 noms de `charges.noms.tsv` :

- ImporterEnChargeAction, EnvoyerDesFichiersEnControleAction ;
- charges_a_valider_des_liens_du_cabinet, retirer_de_la_place ;
- GardeDesFonctions, ReglerLesTypesHabituelsAction, TvaDeLaPeriode, GenererLesEcritures ;
- CreerUneImmobilisationAction, EnregistrerJeton, InscrireAuJournal, AvertirParLaCloche ;
- sans_casse_ni_accents, forme_compacte.

Aucun autre problème.

Tailles assemblées (`len`), toutes sous 36 000 :

| Fichier | Taille |
|---|---|
| `charges.md` | 35 896 |
| `charges.ecrans.md` | 22 836 |
| `charges.ecrans-2.md` | 23 717 |
| `charges.donnees.md` | 31 004 |
| `charges.donnees-2.md` | 31 620 |
| `charges.donnees-3.md` | 31 988 |
| `charges.donnees-4.md` | 30 834 |

`charges.regles.json` porte les mêmes 89 règles, dans le même ordre, que `avant-origine/`. C'est aussi exactement la liste de `donnees/regles-par-partie.tsv` pour la partie. Seul le premier sous-titre a été raccourci, en « Charges ».

## 2. Rien de perdu (`avant-origine/` comparé aux fichiers d'après)

J'ai comparé trois choses :

- les jetons (textes entre accents graves, entre guillemets, citations `fichier.md:ligne`, codes d'écran, lots, nombres) ;
- les clauses, une à une ;
- les écrans, les gestes, la table des droits et les éléments de tests.

Résultats :

- Écrans : 41 avant, 41 après, aucun manquant. Les boutons et les pages sont inchangés. N10.9 gagne une précision : « Remplacer » de la carte du véhicule est rattaché à E12.
- Gestes : 43 avant, 43 après, aucun manquant. Les mots retirés ne sont que des renvois de points ouverts renumérotés (A2, L5, H1), l'ancien auteur `commun/ecritures-comptables` (E2, E4, devenu `societe/ecritures`) et les phrases « trou de la maquette » (O11, L3). Ces deux trous sont maintenant tranchés par leur règle.
- Droits : 9 lignes avant, 9 après, identiques.
- Tests : sur 118 éléments, 116 sont recopiés mot pour mot. Les deux autres sont présents sous une forme complétée :
  - « verrou du lien … dans les deux ordres » porte maintenant « paires P1 à P3 » ;
  - « Tests du serveur » est renvoyé à sa sous-section.

Jetons disparus, chacun voulu ou reformulé :

- les deux anciennes listes `$fillable` (correction B2) ;
- `commun/ecritures-comptables` comme auteur des écritures (devenu `societe/ecritures`) ;
- `outillage.md:53` (devenu `:60`, la bonne ligne) ;
- les anciens noms de fichiers d'essai ;
- « régler les types habituels » (devenu `ReglerLesTypesHabituelsAction`) ;
- la citation « les charges, notes de frais et indemnités déjà faites restent lisibles », reformulée dans `charges.ecrans.md:19`.

Les 14 points ouverts d'origine sont tous retrouvés :

| Point d'origine | Où il se trouve maintenant |
|---|---|
| 1 | Q1 |
| 2 | trou O11, au geste |
| 3 | D14, D15 |
| 4, 5, 9 | « Réglés dans les fiches » |
| 6 | « Détail des sections 1 et 8 » |
| 7 | Q2 |
| 8 | D16 |
| 10 | trou 11 |
| 11 | trou 12 |
| 12 | D4 et trou 4 |
| 13 | §8 et détail |
| 14 | liste D |

Les points D1 à D17 sont tous présents. D7 est retiré et le dit. D3, D14 et D16 sont complétés.

Aucun fait perdu.

## 3. Section 9

Les 20 lignes (8 « Question : », 12 « Trou : ») commencent toutes par « Question : » ou « Trou : ». Le renvoi « Détail et citations : `charges.donnees-3.md`, « Détail des points ouverts » » mène aux points D.

Chaque trou de la maquette déplacé est à côté de son geste ou de son écran, et chacun est tranché par une règle que j'ai relue :

| Trou | Où il est | Règle |
|---|---|---|
| O11 | au geste, boutons de type désactivés pour le comptable sur F14.9 | `charges-et-tva.md:31` |
| L3 | au geste, « Télécharger » | `charges-et-tva.md:89` |
| E10.1 | à l'écran, cases « Véhicule utilitaire » et « Fournisseur établi hors de France » | `charges-et-tva.md:35` et `:63` |

Pour E10.1, j'ai aussi vérifié la maquette (lecture seule) : les deux cases y figurent bien sur les variantes E10.1, F10.8, F10.9, F10.13 et E4.12.

H1 (zone « La pièce » d'une charge déjà enregistrée, sans écran) est le trou 12. Son option a est à dessiner et à faire accepter avant le code (correction B1).

Aucune décision n'est cachée parmi les trous. Les décisions à soumettre (D6, D9, D10, D12, D13, la note de frais de « Toute la société ») sont des « Question : ».

## 4. `charges.tables-proposees.json`

Il y a 8 entrées :

- baremes_kilometriques, types_de_charge_piliqi, tva_collectee_des_cadeaux ;
- factures_recues, ecritures_de_la_societe, prorata_deduction ;
- users (colonne seule), immobilisations_de_la_societe.

Contrôles :

- Chaque extrait se trouve mot pour mot dans sa ligne de règle.
- Chaque partie propriétaire existe dans `donnees/parties.json`.
- Aucun doublon avec `donnees/tables-par-partie.tsv`. Seule `users` y figure, et l'entrée ne propose qu'une colonne, à sa propriétaire `societe/comptes`.

## 5. Noms

« ### Noms partagés » a 17 lignes, 3 fournis et 14 pris. `charges.noms.tsv` en a 14 : les 3 fournis, plus 11 demandés.

Les 3 noms pris qui manquent au TSV sont déjà dans le registre, avec la bonne propriétaire :

- `verrouiller_lien_du_cabinet` et `lien_actif_du_cabinet_pour_les_charges` : `societe/cabinet-comptable` ;
- `compte_dans_la_place` : `societe/abonnement`.

Les deux listes sont donc cohérentes.

Les noms fournis sont tenus par la partie :

- `ImporterEnChargeAction` : geste H2 ;
- `EnvoyerDesFichiersEnControleAction` : D5 et la fiche ;
- `charges_a_valider_des_liens_du_cabinet` : fonction de `charges.donnees-2.md`.

Chaque nom pris a une propriétaire qui existe.

Aucun nom n'est inventé sans besoin. Les noms communs sont alignés sur `etablissement/factures.noms.tsv` et `societe/tableau-de-bord.noms.tsv` : GardeDesFonctions, EnregistrerJeton, InscrireAuJournal, sans_casse_ni_accents. Deux écarts mineurs restent : le lot de `TvaDeLaPeriode` (V2-4) et les noms voisins `GenererLesEcritures` / `GenererEcriture` (observation).

## 6. Essai SQL

J'ai relancé le script du correcteur sur ma propre grappe :

- fichier : `travail/charges-correction-2/essai-charges-2.sql`, md5 e53afea4f844eca6501ca64dad60705d ;
- grappe en mémoire `/dev/shm/charges-verif-2-pg`, port 55121 ;
- initdb en `C.UTF-8`, UTF8 ;
- `complement.sql` lancé ensuite.

Codes de sortie : `initdb=0 demarrage=0 psql=0 complement=0 arret=0 efface=0`. Le dossier est effacé et absent de `/dev/shm`.

Résultats :

- 104 « NOTICE:  OK », 0 ERROR, 0 ÉCHEC.
- Une fois les uuid et les dates ramenés à une forme fixe, la sortie est identique à `essai-charges-2.sortie.txt`, ses trois lignes d'état finales mises à part.
- R30 : envoi accepté sans être joint, permis. R31 : même envoi et même ordre refusés par `fichiers_en_controle_societe_envoi_ordre_unique`.
- Contrôle d'isolation : 0 ligne. Aucun nom de plus de 63 octets.
- 9 tables ont la RLS activée et forcée (t/t), propriétaire `piliqi_migrations`.
- Clés étrangères : les 53 clés des tables de la partie sont toutes en `ON DELETE RESTRICT`, et composées par `societe_id` ou par le cabinet de l'auteur.
- Même fichier : `pieces_de_charge_empreinte_idx (societe_id, empreinte)` existe dans la fiche (`charges.donnees-2.md:43`), dans l'essai (ligne 755) et dans le catalogue de la grappe. Il sert la recherche « pièce déjà déposée » entre charges que demande `vitesse-et-tables-de-totaux.md:66`. L'unicité `(societe_id, charge_id, empreinte)` ne sert qu'à l'intérieur d'une charge.

Index lus dans les plans EXPLAIN, tous conformes aux fiches :

| Essai | Index lu |
|---|---|
| X1 | `charges_du_mois_idx` |
| X2 | `charges_etablissement_mois_idx`, deux parcours sous un BitmapOr |
| X3 | `charges_etablissement_mois_idx` |
| X4 | `charges_a_valider_idx` |
| X5 | `charges_a_valider_idx` (BitmapOr) |
| X6 | `charges_deposant_idx` (Backward) |
| X7 | `charges_fournisseur_numero_idx` |
| X8 | `charges_fournisseur_mois_ttc_idx` |
| X9 | `charges_fournisseur_cle_idx`, sur `societe_id` seul (LIKE), comme la fiche le dit |
| X10 | `charges_fournisseur_cle_idx`, plage entière, 75 = 75 |
| X11 | `pieces_de_charge_charge_ordre_idx` |
| X12 | `trajets_cumul_idx` (Index Only) |
| X13 | `trajets_compte_idx` |
| X14 | `vehicules_personnels_compte_idx` (Backward) |

X11 à X14 sont lancés sous `enable_seqscan = off`, comme annoncé.

Mon complément :

- C1, la requête de chaque nuit « en contrôle depuis plus d'une heure » : `fichiers_en_controle_societe_attente_idx` ;
- C2, la place : `pieces_de_charge_place_idx` (Index Only) ;
- C3 : les définitions des index sont celles des fiches.

Toutes les colonnes des 8 tables de l'essai sont présentes dans les fiches.

## 7. Fiches des tables

J'ai relu sept fiches colonne par colonne :

- `charges`, `lignes_de_charge`, `pieces_de_charge` et `fichiers_en_controle_societe`, contre `cahier/2` et les règles ;
- `vehicules_personnels`, `kilometres_hors_piliqi` et `trajets`, contre `charges-et-tva.md:50` à `:54`.

Pour chacune, j'ai vérifié les clés composées, l'unicité dans la portée, la RLS, les index des écrans et la ligne « Modèle ».

- B2 est corrigé. Les colonnes suivantes ne sont plus remplissables, comme le veut `tables-de-la-base.md:214` :
  - `Charge` : `etablissement_id`, `ttc_annonce`, `mois_tva` ;
  - `LigneDeCharge` : `ht`, `taxe_de_la_piece`, `tva`, `tva_deductible`.
- `numero_piece` reste remplissable. C'est le numéro du fournisseur, saisi, et l'explication est donnée.
- Les écarts de `fichiers_en_controle_societe` au `cahier/2` sont annoncés (point N8 de la vérification 1) : `taille` en bigint, `chemin_zone` non nul, `role`, pas de jeton, auteur du cabinet, unicité (societe_id, envoi, ordre), « accepte » sans « joint ».
- Véhicules, kilomètres hors de PILIQI et trajets :
  - clés `(societe_id, user_id)` vers `users` ;
  - immatriculation unique parmi les véhicules actifs du compte ;
  - kilomètres hors de PILIQI figés ;
  - lignes « Modèle » sans colonne protégée.

Contraintes du `cahier/2` absentes, chacune mise en face de ce qui la remplace :

| Contrainte du `cahier/2` | Ce qui la remplace | Annoncé ? |
|---|---|---|
| `charges_un_seul_type` : `(type IS NULL) <> (type_de_la_societe_id IS NULL)` | `charges_type_societe_avec_type` : `type_de_la_societe_id IS NULL OR type IS NOT NULL`, et `charges_type_sauf_piece_sans_chiffres`. Le type de PILIQI reste toujours, le type de la société le précise, comme le veut `charges-et-tva.md:31` (« sous un type de PILIQI qu'il précise et dont il reprend […] le compte ») | non (V2-2) |
| `charges_vehicule_du_carburant` : `(type IS NOT DISTINCT FROM 'carburant') = (vehicule_utilitaire IS NOT NULL)` | colonne `vehicule_utilitaire` retirée ; nature de ligne `vehicule_utilitaire` et natures `carburant_*` (`lignes_de_charge_nature_connue`, `charges-et-tva.md:63`) | oui, D8 |
| `charges_correction_entiere` et `charges_nature_de_correction_connue` | `charge_d_origine_id`, `nature` et `charges_origine_selon_nature` (charge, extourne, extourne_avoir, avoir) | oui, D8 (`nature_correction`) |
| `charges_comptes_de_la_societe_ou_de_son_cabinet` (déclencheur sur `validee_par_compte`, `renvoyee_par`) | clés composées `(societe_id, validee_par_id)` et `(validee_cabinet_id, validee_par_cabinet_id)` vers `users (societe_id, id)`, de même pour le renvoi ; `charges_validation_selon_auteur`, `charges_auteurs_lien_actif` | oui, D8 (`validee_par_compte`) et deux colonnes d'auteur (`tables-de-la-base.md:50`) |
| `charges_mois_tva_lisible` : `mois_tva ~ '^[0-9]{4}-(0[1-9]|1[0-2])$'` sur `char(7)` | `mois_tva` en `date` avec `charges_mois_tva_premier_jour` : `extract(day FROM mois_tva) = 1` | non (V2-3) ; même refus |
| `charges_correction_d_une_charge_validee` (déclencheur) | `charges_type_et_origine` : extourne, charge nouvelle et avoir ne visent qu'une charge validée de nature `charge` (essai R11) | oui |
| `charges_fournisseur_et_sa_cle` : `(fournisseur IS NULL) = (fournisseur_cle IS NULL) AND (numero_piece IS NULL) = (numero_piece_cle IS NULL)` | `fournisseur_cle` et `numero_piece_cle` deviennent des colonnes calculées (`GENERATED ALWAYS … STORED`) ; l'égalité tient d'elle-même | même refus |
| `pieces_de_charge_ordre_positif`, `fichiers_en_controle_societe_ordre_de_l_envoi` | `pieces_de_charge_ordre_borne`, `fichiers_en_controle_societe_ordre_borne` (`ordre BETWEEN 1 AND 10`) | même refus, plus strict |
| `pieces_de_charge_effacees_avec_leur_charge_seulement` | `pieces_de_charge_jamais_supprimees` et la fonction `supprimer_charge_non_validee` | oui |
| `fichiers_en_controle_societe_auteur_permis` | pour une charge : clés composées des deux auteurs et `charges_garde_lien_actif` dans `fichiers_en_controle_societe_ajout`. Pour un document d'une fiche de fournisseur, le refus d'un compte du cabinet et de l'expert-comptable déclaré n'est plus tenu par la base : la politique `fichiers_en_controle_societe_ajout` laisse passer une ligne sans charge dès que `piliqi.etablissement_id` est vide, ce que pose l'action du cabinet | « auteur du cabinet permis (point ouvert D5) », sans réserve pour le fournisseur (V2-6) |
| `charges_d_une_societe_a_etablissements` (déclencheur) | rien. Le `cahier/2` le nomme sans le décrire ; le code existant le définit sous son ancien nom `charges_d_une_societe_a_magasins` (`app/Domain/Charges/Support/GardesDesCharges.php:47`, `:96`-`:99`) : « une charge n'existe que dans une société qui a des magasins, jamais dans un cabinet d'expertise comptable », refus posé par la base | non : **V2-0, bloquant** |

Unicité du même fichier dans une charge : `(charge_id, empreinte)` au `cahier/2`, devenue `pieces_de_charge_meme_fichier_unique (societe_id, charge_id, empreinte) WHERE retiree_le IS NULL`. La règle (`achats-et-stock.md:33`) est tenue : un fichier retiré ou remplacé ne fait plus partie de la pièce, puisque `charges_coherente_pieces` ne compte que les fichiers non retirés et que le `cahier/2` lui-même garde le fichier retiré pour mémoire. Le changement n'est pas annoncé (V2-1).

J'ai fait ce relevé mécaniquement : chaque nom de contrainte ou de déclencheur entre accents graves dans les fichiers du `cahier/2` des cinq tables (`noms_cahier2.py`), comparé au texte des fichiers de la partie. Tous les noms absents sont dans le tableau ci-dessus. `lignes_de_charge` et `types_de_charge_de_la_societe` n'en ont aucun.

Toutes ces différences existaient déjà dans `avant-origine/`, et cette passe n'en a introduit aucune. Une seule enlève un refus qu'une règle exige encore (V2-0). Les autres suivent une règle ou gardent le même refus, mais quatre ne sont pas annoncées (V2-1, V2-2, V2-3, V2-6).

## 8. Relecture précédente (CH-R01 à CH-R13) et vérification 1 (B1, B2, N1 à N12)

Chaque point de la relecture est corrigé ou rangé dans les fichiers actuels :

| Point | État | Ce que j'ai constaté |
|---|---|---|
| CH-R01 | corrigé | annexes assemblées, porte sans autre problème que les noms |
| CH-R02 | corrigé | E6 et E10 suivent les fiches : extourne et charge nouvelle avec `charge_d_origine_id`, note née `piece_sans_chiffres` avec `ttc_annonce` |
| CH-R03 | corrigé et rangé | aucun établissement où écrire hors de la transaction du geste (`tables-de-la-base.md:127`, `:133`) ; Question 7 et D13 |
| CH-R04 | corrigé | `verrouiller_lien_du_cabinet` avant chaque geste ; paires P1 à P3 en concurrence |
| CH-R05 | corrigé | fiches des véhicules, des kilomètres hors de PILIQI et des trajets |
| CH-R06 | corrigé | `compte_dans_la_place` et `retirer_de_la_place` nommés ; PDF des photos d'une facture papier dans « Ne comptent jamais » |
| CH-R07 | écarté à bon droit | `abonnements-formules.md:31` dit maintenant que, tant que la page de l'abonnement d'un cabinet ne le fixe pas, la garde ne refuse rien à un cabinet ; la citation est faite |
| CH-R08 | corrigé | `charges.donnees-2.md:53` |
| CH-R09 | corrigé | `societes`, `users`, `etablissements` et `pieces_jointes_fournisseurs` : portée de la société active (`isolation-et-lectures.md:30`), comme le demandait la correction ; `fournisseurs` : `isolation-espace-de-la-societe.md:66` ; `TvaDeLaPeriode` : fonction de `societe/tva` (`tva-exigible-et-regimes.md:15`), et `:27` cité pour « Toute la société » seulement, exactement la forme que proposait la correction |
| CH-R10 | corrigé | §2 ne garde que la marque |
| CH-R11 | corrigé | aucun nom de formule dans les fichiers |
| CH-R12 | corrigé | anciens points 3 et 5 réécrits et rangés |
| CH-R13 | corrigé | §9 renvoie au détail des points ouverts ; les points D à trancher sont des « Question : » |

Points de la vérification 1 :

| Point | État | Où et comment |
|---|---|---|
| B1 | corrigé | trou 12 et ligne H1 |
| B2 | corrigé | listes `$fillable` |
| N1 | corrigé | §8 dit « (L79 dans `cahier/5`) » |
| N2 | corrigé | écart E10.1 réécrit |
| N3 | corrigé | noms ajoutés |
| N4 | corrigé pour trois noms | le conflit `GenererLesEcritures` / `GenererEcriture` est signalé à part |
| N5 | corrigé | `charges.donnees.md:3` |
| N6 | corrigé | étiquette de X2 |
| N7 | corrigé | « `nature` devenue `type_piliqi` » |
| N8 | corrigé | écarts annoncés, essais R30 et R31 |
| N9 | corrigé | propriétaires dans `charges.donnees-4.md` et D3 |
| N10 | corrigé | `prorata_deduction` proposée ; `credits_de_tva` sans prorata |
| N11 | corrigé | D16 |
| N12 | signalé | trou 5, `immobilisations_de_la_societe` |

Aucun point n'est laissé sans suite. J'ai relu en entier le champ « correction » de chaque point du JSON et `charges.relecture.md`. Ce fichier n'a pas d'autre point que CH-R01 à CH-R13 : ses autres sections sont « Contrôles faits sans constat » et « Sorties d'essai ». La correction de CH-R07 demandait aussi un test ; il est dans `charges.ecrans-2.md:61` (« société d'un cabinet : notes de frais et trajets permis sans « Charges », sans prix »).

## Défauts

Un défaut bloquant :

**V2-0. La base ne refuse plus les charges d'une société « Cabinet d'expertise comptable » hors des notes de frais et des indemnités.**
- Constat :
  - `cabinets.md:99` (décision de l'éditeur, précisée par Claude) : pour toute fonction qui ne sert pas à un cabinet, « son geste est refusé sans rien écrire, et la base refuse ses données dans une société de ce type ».
  - `cabinets.md:100` et `:101` : un cabinet n'a ni fiche de fournisseur ni « Achats et dépenses ». De ce que couvre cette partie, il ne garde que les « notes de frais et indemnités kilométriques selon son abonnement » et « Factures d'achat » réduite aux factures reçues.
  - `abonnements-formules.md:31` : tant que la page de l'abonnement du cabinet n'existe pas, rien ne lui refuse « ce qui lui sert », mais « ce qu'un cabinet n'a jamais lui restant refusé ».
  - Le `cahier/2` garde `charges_d_une_societe_a_etablissements`. Le code existant (`charges_d_une_societe_a_magasins`, `app/Domain/Charges/Support/GardesDesCharges.php:96`-`:99`) le fait refuser toute charge dans une société de ce type.
  - Les fiches de la partie n'en reprennent rien et ne le nomment pas : aucun déclencheur, aucune contrainte, aucun point ouvert, aucun test. L'essai crée bien `societes.type`, mais seules les fonctions du lien le lisent.
  - `charges.ecrans.md:19` dit seulement que « la garde ne lui refuse rien », sans la seconde moitié de `abonnements-formules.md:31`.
  - Résultat : une société de type cabinet pourrait enregistrer une charge ordinaire, avec fournisseur, importée d'une facture reçue, ou un type de la société, sans que la base ni le plan ne la refusent.
- Fichiers : `charges.donnees.md` (fiche `charges`, et au besoin `types_de_charge_de_la_societe`) ; `charges.ecrans.md:19` ; `charges.ecrans-2.md:61` (tests).
- Correction attendue :
  - Un déclencheur de la base, qui reprend le nom du `cahier/2` ou annonce son remplacement. Dans une société de type `cabinet`, il refuse toute charge qui n'est ni une note de frais (`note_de_frais`) ni une indemnité (`origine = 'trajet'`), ou leur correction ou extourne, ainsi que `fournisseur_id`, `origine = 'plateforme'` et, si les règles le veulent, les types de la société.
  - Son essai SQL, et le test « société d'un cabinet : charge ordinaire, charge avec fournisseur et import refusés, rien écrit ».
  - La phrase de `charges.ecrans.md:19` complétée par « ce qu'un cabinet n'a jamais lui restant refusé ».
  - Si l'auteur juge le périmètre incertain (types de la société, facture reçue d'un cabinet), une « Question : » au §9 avec cette option a. La marge du fichier principal est de 104 caractères : la question doit tenir en une ligne courte, son détail allant en annexe.

Les six défauts non bloquants :

**V2-1. Unicité du même fichier, écart non annoncé.**
- Constat : l'unicité `(charge_id, empreinte)` du `cahier/2` devient `pieces_de_charge_meme_fichier_unique (societe_id, charge_id, empreinte) WHERE retiree_le IS NULL`. Un fichier retiré peut donc être joint de nouveau à la même charge. La règle (`achats-et-stock.md:33`) reste tenue, puisqu'un fichier retiré ne fait plus partie de la pièce. Mais la fiche `pieces_de_charge` n'a pas de ligne « Écarts au `cahier/2` » qui le dise.
- Fichier : `charges.donnees-2.md`, fiche `pieces_de_charge`.
- Correction attendue : une ligne « Écarts au `cahier/2` (sans changer de décision) » : l'unicité porte sur les seuls fichiers non retirés, un fichier retiré pouvant revenir.

**V2-2. Contrainte de type, écart non annoncé.**
- Constat : `charges_un_seul_type` du `cahier/2` (`(type IS NULL) <> (type_de_la_societe_id IS NULL)`) devient `charges_type_societe_avec_type` (`type_de_la_societe_id IS NULL OR type IS NOT NULL`). C'est `charges-et-tva.md:31` qui le veut, puisque le type de la société précise un type de PILIQI et en reprend le compte, et la règle prime sur le `cahier/2`. Mais la liste « à refaire » de la fiche ne le nomme pas.
- Fichier : `charges.donnees.md`, fiche `charges`.
- Correction attendue : l'ajouter aux écarts annoncés, avec `charges-et-tva.md:31`.

**V2-3. Contraintes du `cahier/2` remplacées sans être nommées.**
- Constat : `charges_mois_tva_lisible` est remplacée par le type `date` et `charges_mois_tva_premier_jour` ; `charges_fournisseur_et_sa_cle` est remplacée par les colonnes calculées. Le refus est le même, mais aucune ligne d'écarts ne le dit.
- Fichier : `charges.donnees.md`, fiche `charges`.
- Correction attendue : l'ajouter à la liste « à refaire » ou aux écarts annoncés.

**V2-4. Lot de `TvaDeLaPeriode` vide.**
- Constat : `charges.noms.tsv` a un lot vide pour `TvaDeLaPeriode`, alors que `societe/tableau-de-bord.noms.tsv` donne L35. `donnees/parties.json` met L35 à `societe/tva`, à qui appartient la fonction.
- Fichier : `charges.noms.tsv`.
- Correction attendue : L35.

**V2-5. Trajets lus à l'échelle de la société.**
- Constat : la politique `trajets_lecture` (`charges.donnees-4.md:93`) lit sur le seul `societe_id` du contexte, même dans le panneau d'un établissement. Le point est couvert par D6 (« de même pour les véhicules et les trajets »), lui-même renvoyé à la question 3. Il manque seulement un renvoi à D6 sur la ligne de la politique.
- Fichier : `charges.donnees-4.md`, ligne 93.
- Correction attendue : ajouter « (point D6) » après `trajets_lecture`.

**V2-6. Documents d'une fiche de fournisseur : la base laisse passer un comptable.**
- Constat : `catalogue.md:102` dit que les documents de la fiche d'un fournisseur ne s'écrivent « jamais dans un établissement ni par un comptable ». Le `cahier/2` le faisait refuser par la base (`fichiers_en_controle_societe_auteur_permis`, comme `pieces_jointes_fournisseurs_jamais_ecrites_par_un_comptable`). La fiche annonce « auteur du cabinet permis (point ouvert D5) » sans réserve pour le rôle `document_fournisseur`. Dans l'essai, ni `fichiers_en_controle_societe_ajout` (déclencheur et politique) ni aucune contrainte ne refuse une ligne `document_fournisseur` d'un compte du cabinet ou de l'expert-comptable déclaré. La règle reste tenue par l'action de `societe/fournisseurs`, donc ce n'est pas bloquant, mais le refus de la base est perdu sans être annoncé.
- Fichier : `charges.donnees-2.md`, fiche `fichiers_en_controle_societe` (écarts, contraintes).
- Correction attendue : une contrainte, par exemple `role <> 'document_fournisseur' OR (ajoute_par_cabinet_id IS NULL AND ajoute_lien_id IS NULL)`, avec son essai ; ou, à défaut, réserver l'écart de D5 aux pièces de charge.

## Observations

Ce ne sont pas des défauts.

- **Marge de taille.** `charges.md` assemblé fait 35 896 caractères, soit 104 de marge sous 36 000. Toute addition au §8 ou au §9 fera passer la cible : il faudra alors déplacer un détail en annexe.
- **Listes de noms.** `charges.noms.tsv` (14 noms) diffère de « ### Noms partagés » (17 noms) de trois noms déjà au registre avec leur propriétaire : `verrouiller_lien_du_cabinet`, `lien_actif_du_cabinet_pour_les_charges` et `compte_dans_la_place`.
- **Noms voisins.** `GenererLesEcritures` (`societe/ecritures`) et `GenererEcriture` (`cabinet/ecritures`) sont deux noms proches, de deux parties différentes. Le correcteur l'a signalé « à reporter » ; c'est à trancher au registre des noms partagés, hors de cette partie.
