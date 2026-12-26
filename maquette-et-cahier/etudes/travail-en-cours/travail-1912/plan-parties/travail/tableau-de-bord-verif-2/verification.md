# Vérification indépendante : etablissement/tableau-de-bord, passe de correction 3

J'ai lu les fichiers sur le disque et je les ai comparés à `travail/tableau-de-bord-correction-2/avant-origine/`. Le compte rendu du correcteur (`tableau-de-bord.corrections-3.md`) ne m'a servi qu'à repérer ce qu'il affirme.

**Verdict : oui.** Il ne reste aucun défaut bloquant. Trois défauts mineurs restent, décrits plus bas : deux en 6 (a et b), un en 7 (c).

## 1. Assembleur

- J'ai lancé `python3 -I outils/assembler.py etablissement/tableau-de-bord`. Il répond « 1 partie(s) assemblée(s) ; 26 problème(s) ; 0 avis » avec le code de sortie 1 (sortie complète : `assembleur.sortie.txt`).
- Les 26 problèmes sont tous « nom absent de donnees/noms-partages.tsv », et chacun de ces noms figure dans `tableau-de-bord.noms.tsv`. C'est le seul problème permis.
- Tailles une fois assemblés, toutes inférieures ou égales à 36 000 caractères :

| Fichier | Caractères |
|---|---|
| fichier principal | 35 693 |
| `ecrans` | 25 807 |
| `ecrans-2` | 19 485 |
| `donnees` | 24 095 |
| `donnees-2` | 27 445 |

- **Point accepté.**

## 2. Rien de perdu

J'ai comparé l'origine aux fichiers d'après (`perte-lignes.txt`, `scripts/perte.py`, `scripts/ecrans_sections.py`).

- **Écrans et boutons** : les 25 sections d'écran sont toutes présentes dans `ecrans.md` et `ecrans-2.md`. On compte 593 boutons avant comme après. Seuls ont changé les renvois et les « point ouvert N », remplacés par des lignes « Écart de la maquette ».
- **Tableaux** : le catalogue des gestes est identique, hors les renvois. Les tableaux « Rôle × bloc », « Geste × rôle » et le paragraphe « sans Revente d'articles » sont déplacés mot pour mot.
- **Tests et données** : les tests sont tous présents, déplacés ou complétés. Les lignes de données sont toutes présentes, parfois complétées.
- **Points ouverts** : les 28 points d'origine sont tous replacés. Quatorze deviennent les points 1 à 14 de la section 9. Dix deviennent des écarts posés à côté de leur écran ou de leur bouton. Trois passent en section 8. Le dernier, celui des 373 gestes, devient une note de l'en-tête de `ecrans.md`.
- **Deux changements de lecture**, tous deux annoncés :
  - l'entrée « Facture rejetée, refusée ou non transmise » lit `factures.etat_transmission` par `factures_tri_transmission_idx` (fiche `factures`), et non plus `transmissions_pdp` ;
  - le point 9 dit maintenant « quel qu'en soit le jour ».
- **Aucun fait n'a disparu.**

## 3. Section 9

- Elle compte 17 points, vérifiés par script.
- Les 6 questions (1, 3, 4, 5, 6, 7) commencent toutes par « Question : » et ont chacune leur « Option a » appliquée.
- Les 11 trous (2, 8 à 17) commencent tous par « Trou : » et ont chacun leur « Proposition ».
- Les 11 lignes « Écart de la maquette » (9 dans `ecrans.md`, 2 dans `ecrans-2.md`) sont posées à côté de leur bouton ou de leur écran : catalogue N1, N8/N9/N12e/A4, N12o, en-tête « Cette année », C21b.1, E11.1, E12.6, E22.9, N26.1, N9.8.
- Chaque écart suit une règle que j'ai relue sur le disque : `tableau-de-bord.md:19`, `:27`, `:29`, `:33`, `:55`, `:57`, `:87`, `api-et-webhooks.md:16`, `cabinets.md:99-102`, `livre-de-police-et-occasion.md:87`, `comptes-et-equipe.md:33`, `catalogue.md:33`, `ecrans.md:73`, `:79`.
- Aucun vrai point de décision ne se cache parmi ces écarts.
- Le point 2 est maintenant un trou, « tranché en attendant par `abonnements-formules.md:31` ». C'est conforme à la règle : j'ai vérifié que la ligne 31 se termine bien par cette phrase.
- **Point accepté.**

## 4. tables-proposees.json

J'ai contrôlé les 19 entrées (`scripts/tables_proposees.py`) :

- chaque extrait se trouve mot pour mot dans sa ligne de règle, sur le disque et dans `lignes-regles.tsv` ;
- chaque partie propriétaire existe dans `parties.json` ;
- aucune table entière n'est déjà dans `tables-par-partie.tsv` ;
- les entrées qui n'ajoutent que des colonnes visent une table connue, avec le bon niveau et le bon propriétaire ; `questions_pieces` est bien au niveau « Lien (société cliente) » ;
- aucune colonne n'est en `varchar` ;
- les doublons avec la partie `factures` sont déclarés.

Contrôle contre `cahier/2` : les colonnes demandées en sont bien absentes, comme le disent les entrées (`questions_pieces.etablissement_id`, `clients.anonymisation_refusee_le`, `devis.uuid`, échec de `remboursements_signales`, `rachats.nature`).

**Point accepté.**

## 5. Noms

- La section « ### Noms partagés » et `noms.tsv` portent la même liste : 27 noms, dans le même ordre, avec la même sorte et le même propriétaire.
- Chaque propriétaire existe.
- Les noms de `factures` concordent avec `factures.noms.tsv`.
- Les cinq noms fournis appartiennent bien aux lots L91, L92 et L29 de la partie : TableDeTotaux, RegistreDesTotaux, EtatDesTotaux, CompteursDesListes et SourceDeLAFaire. SourceDeLAFaire est maintenant dit « fourni » partout.
- Aucun nom n'est inventé.
- **Point accepté.**

## 6. Essai SQL (grappe jetable, port 55123)

**Lancement.** Le script est une copie de `tableau-de-bord-correction-2/tour2/essai.sql`, identique d'après `cmp`. Il a tourné dans `/dev/shm/pg-tableau-de-bord-verif2-55123`, sous `postgres`, par `runuser`, en 33 secondes environ.

**Codes de sortie** : `psql=0 arret=0 espace=0 efface=0 ; reste=0`. Le dossier est effacé de `/dev/shm`, et je n'ai touché à aucun autre dossier de `/dev/shm`.

**Sortie** (`essai.comparaison.txt`) : les mêmes chiffres que chez le correcteur.

| Mesure | Nombre |
|---|---|
| blocs | 81 |
| « QUERY PLAN » | 82 |
| Seq Scan | 0 |
| ERROR (refus voulus) | 30 |
| « INSERT 0 1 » | 11 |

**Différences de plan.** Il n'y en a que trois, toutes trois annoncées comme dépendant du planificateur :

- G05 et G05c lisent chez moi `totaux_produits_jour_cle_unique` au lieu de `_produit_idx` ;
- F15c lit chez moi `factures_client_idx` en 1 781 tampons, au lieu d'un BitmapOr en 1 389.

**Index dits « lus ».** Chacun figure dans le plan du bloc cité (`index-par-lecture.txt`).

### Défauts non bloquants

**(a)** Les blocs B02 et B07 lisent `totaux_ventes_jour_vendeur_idx`, et G02 lit `totaux_ventes_taux_jour_nature_idx`. Ce sont deux index de la fiche `factures`.

- Le titre du bloc B07 nomme bien `totaux_ventes_jour_vendeur_idx`.
- Mais `donnees-2.md:63` range B01 à B07 et G01 à G07 sous « unicités des tables de totaux ».
- Et `donnees.md:58` et `:59` ne donnent que la clé unique.

**(b)** `donnees-2.md` annonce « 81 lectures, dont 80 avec leur plan ». En réalité, 79 blocs ont un plan : B21 ne montre que ses lignes, et F07 est marqué « non essayé ».

## 7. Fiches de tables

La partie n'a aucune table dans le découpage (`parties.json`, `tables: []`). Il n'y a donc ni fiche ni ligne « Modèle » à contrôler. J'ai contrôlé colonne par colonne trois tables proposées. Chacune a été confrontée au JSON, au DDL de l'essai et aux règles.

### `reprises_totaux`

- La clé composée (`societe_id`, `etablissement_id`) vise `etablissements` (`societe_id`, `id`).
- `table_totaux` est de type `text` et doit respecter la forme `^totaux_` (63 caractères au plus).
- `jour` est obligatoire seulement pour les tables en `_jour`, et peut rester vide pour `totaux_avoirs_ouverts`.
- Les deux valeurs de `issue` sont `refaite` et `echec`.
- `unite` vaut `centimes` ou `nombre`.
- L'écart est non nul pour une reprise refaite, et vide pour un échec.
- L'index est (`etablissement_id`, `table_totaux`, `created_at DESC`).
- Un déclencheur interdit toute modification : la table n'accepte que des ajouts.
- La sécurité au niveau des lignes (RLS) suit l'établissement.
- **Conforme** à `vitesse-et-tables-de-totaux.md:18-19` : message de 30 jours, « Contrôle échoué ».

### `reprises_totaux_societe`

- Liste fermée de tables, la même que `vitesse-et-tables-de-totaux.md:18` : `totaux_temps_jour`, `lignes_a_lettrer`, `place_documents` et `totaux_factures_jour`.
- Chaque table a son unité : octets, minutes, nombre, et centimes ou nombre.
- Le dossier n'est possible que pour `lignes_a_lettrer`, avec une clé composée (`societe_id`, `dossier_id`), comme le veut `:72`.
- La RLS suit la société, et la table n'accepte que des ajouts.
- **Conforme, sauf la cible de la clé du dossier.**

**Défaut non bloquant (c).** Le JSON (`tables-proposees.json`, entrée `reprises_totaux_societe`) écrit la clé composée « vers dossiers (societe_id, id) ». Or aucune table `dossiers` n'existe :

- `tables-par-partie.tsv` ne connaît que `dossiers_cabinet` (cabinet/dossiers) ;
- `cahier/2` n'a que `dossiers_cabinet.md`, avec l'unicité (`societe_id`, `id`) où `societe_id` est la société du cabinet ;
- les autres tables de `cahier/2` visent `dossiers_cabinet` (`societe_id`, `id`) : `annuites_amortissement`, `associes`, `attestations`.

L'essai passe quand même, parce que `essai.sql` (lignes 205-206) crée lui-même un squelette `dossiers`. Correction attendue : viser `dossiers_cabinet (societe_id, id)`, dans le JSON comme dans l'essai. Aucun autre fichier de la partie ne porte ce nom.

### `fins_exercice`

- La fin d'exercice doit tomber le dernier jour d'un mois.
- Le début doit précéder la fin.
- L'origine prend l'une de trois valeurs : `saisie`, `proposee_confirmee` ou `changement_legal`.
- Un déclencheur, `raccourci_seulement`, ne laisse un second exercice que pour un changement légal, et seulement s'il est plus court.
- La table n'accepte que des ajouts.
- L'index est (`societe_id`, `debut_exercice DESC`, `created_at DESC`) et la RLS suit la société.
- **Conforme** à `caisse-et-clotures.md:93-95` et `tableau-de-bord.md:75-76`.

### Bilan

- Aucune décision n'est changée en silence. La cible de la clé du dossier (défaut c) est une erreur de nom, pas une décision changée.
- Les défauts non bloquants que relevait la vérification 1 sont tous corrigés : `jour NOT NULL`, `varchar(63)`, `^totaux_` sur la table de la société, unité en octets, lecture « les deux dernières lignes » (devenue B21b, DISTINCT ON).

## 8. Relecture précédente (R01 à R25)

J'ai relu chaque point dans les fichiers finaux, par un script qui cherche le texte demandé et en affiche la ligne. Je n'ai pas repris les numéros de ligne de la vérification 1, qui datent d'avant cette passe.

| Point | Où je l'ai trouvé |
|---|---|
| R01 | section 8 : entrées complètes L91, L92 et L29 ; tests L91 et L92 dans `donnees-2.md:100-101` |
| R02 | `TvaDeLaPeriode` filtrée par l'établissement (`donnees.md:101`) ; tests d'une société à un et à deux établissements (`tableau-de-bord.md:127`) |
| R03 | « Factures en retard de paiement » et « Brouillon de devis » (`donnees-2.md:11` et `:13`) |
| R04 | N14 réduit à « Les caisses » et « Nouveau devis » de N26.1 ; le « Voir » de N26.1 passe en N12a, celui d'E19.5 en N12d (`ecrans.md:46`, `:207`) |
| R05, R25 | l'assembleur ne donne aucun avis ; `regles.json` est identique à l'origine, sous-titre « Lois à relire avant le lot » compris |
| R06 | lignes Vendeur et Observateur (`donnees.md:33-34`) |
| R07, R08 | propriétaire sans la case, et « Revente d'articles », avec leurs tests (`tableau-de-bord.md:125`) |
| R10 | « dans la portée » (`tableau-de-bord.md:66`, `donnees.md:3`) |
| R11 | les index demandés par la relecture sont nommés : questions, demandes, remboursements, contestations, fiches de stock, inventaire. Deux entrées gardent « celui de sa partie » sans être vagues : le régime de TVA, dont la forme est essayée (B19, F16), et les factures reçues, « à demander avec L40 : partiel des reçues à traiter, non essayé », que couvre le point 10 |
| R12 | « Contrôle échoué » (`tableau-de-bord.md:47`, `:138`) |
| R13 | `fins_exercice`, `etablissements` et `regimes_tva_societe` (`donnees.md:81-84`) |
| R14 | « Retenues à encaisser » (`donnees.md:17`, `donnees-2.md:79`) |
| R15 | « Valeur du stock » et « En rupture » (`donnees-2.md:80-81`) |
| R16 | tableau « Geste × rôle » (`ecrans.md`) |
| R17 | exercice au 30/06 et au 31/12, libellés de décembre, préférence (`donnees-2.md:96`) |
| R18 | `demandes-repetees.md` et `isolation-cabinets.md` dans « À lire aussi » (`tableau-de-bord.md:15`) |
| R19 | une option a ou une proposition à chacun des 17 points |
| R20 | chemins et images (`tableau-de-bord.md:40`, `ecrans.md:3`) ; `images-module-09-exemples` pour N9.8 |
| R21 | « un cabinet lié ou l'expert-comptable déclaré » (`donnees.md:47`) |
| R22 | point 4 et « compte à reconnecter » à l'espace de la société (`ecrans.md:241`) |
| R23 | « jamais un administrateur (écart de la maquette, E22.9) » (`ecrans.md:28`) ; C21b.1 |
| R24 | les trois totaux de « Honoraires » (`donnees.md:12`) |

- **R09 est maintenant corrigé.** `abonnements-formules.md:31` est cité au point 2 de la section 9 (« Trou : … tranché en attendant par… ») et dans les trois lignes de `donnees.md`. L'option (b) est retirée.
- Les autres défauts relevés par la vérification 1 sont aussi corrigés :
  - la contradiction sur `transmissions_pdp` ;
  - les nombres de F15c, qui concordent avec mon essai ;
  - la raison de `clients` (F15d) ;
  - le renvoi « point 2 » de `factures` ;
  - le niveau de `questions_pieces` ;
  - SourceDeLAFaire « fourni » ;
  - `factures_a_encaisser_vendeur_idx`, maintenant « tenu par etablissement/factures » ;
  - « quel qu'en soit le jour » au point 9.
- **Aucun point ne reste non corrigé ou non rangé.**

## Hors défauts

- Les décisions W29 (le propriétaire vend par défaut) et W30 ne sont pas encore écrites dans les règles du disque. W30 couvre : le cabinet gratuit, la commission de 0,20 € HT par paiement Stripe et le paiement par lien au forfait. Elles ne sont donc pas comptées ici. Il faudra reprendre la partie une fois ces règles écrites. Le point 2 et la ligne « cabinet » seront touchés par W30.
- Sans argument, l'assembleur prendrait aussi `corrections-2.md` et `corrections-3.md` pour des parties. C'est hors de cette partie.
