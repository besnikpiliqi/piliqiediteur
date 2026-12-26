# Charges · quatrième passe de corrections (tour 3 du vérificateur)

Avant tout changement, chaque fichier de la partie a été copié dans `plan-parties/travail/charges-correction-2/tour3/avant/` : 15 fichiers de `sortie/societe/charges*`, plus l'essai et sa sortie d'avant. `charges.donnees-2.apres-v26.md` y garde l'état intermédiaire de cette annexe, avant la phrase sur la lecture.

Sorties de l'assembleur, dans `tour3/` :
- `assembleur-avant.txt` : avant ;
- `assembleur-1.txt` et `assembleur-2.txt` : après les fiches ;
- `assembleur-apres.txt` : état final.

## Défauts du vérificateur

### V2-0 (bloquant) : corrigé

**Déclencheur de la société d'un cabinet.** `charges_d_une_societe_a_etablissements` reprend le nom du `cahier/2` sur `charges`, en BEFORE INSERT OR UPDATE.
- Il lit `societes.type_activite`, nom du `cahier/2` de `societe/identite`. Une société introuvable est refusée, comme dans le code existant.
- Il refuse :
  - `fournisseur_id` ;
  - un type de la société ;
  - une origine autre que `client` ou `trajet` (import, facture de PILIQI, dépôt d'un comptable) ;
  - hors correction, toute charge qui n'est ni une note de frais ni un trajet.
- Il admet ce qui corrige une ligne admise : extourne, charge nouvelle, avoir et extourne d'un avoir. Leur charge d'origine, de la même société par la clé composée, est déjà passée par la garde.
- Aucun rôle n'y échappe.

**Garde des types.** Un second déclencheur, `types_de_charge_d_une_societe_a_etablissements` (BEFORE INSERT OR UPDATE OF societe_id), refuse tout type dans la société d'un cabinet.

**Où c'est écrit** :
- `charges.donnees.md` :
  - fiche `charges` : déclencheurs, écarts, tests et requête de `app:verifier-isolation` ;
  - fiche `types_de_charge_de_la_societe` : déclencheur, tests et requête.
- `charges.ecrans.md:19` : la phrase dit maintenant « ce qu'un cabinet n'a jamais lui restant refusé ». Elle énumère la charge ordinaire, la fiche de fournisseur, « Importer en charge » et le type de la société, et nomme les deux gardes.
- `charges.ecrans-2.md:61` : le test « charge ordinaire, fiche de fournisseur (à l'ajout et après coup), import et type de la société refusés par la base, rien écrit ». La section « Code existant repris » nomme le sort de `charges_d_une_societe_a_magasins` (`GardesDesCharges.php`, `ReglesDIsolation.php`).
- `charges.donnees-4.md` : la ligne `societes` lit `type_activite`.

**Question 9 (périmètre).** `charges-et-tva.md:12` ouvre la page « Charges » à un cabinet « suivant sa page dédiée », et aucune règle ne dit si un cabinet a des types de la société. Le périmètre reste donc à trancher.
- Au §9 de `charges.md` : « Question : 9. charges de la société d'un cabinet ; option a : notes de frais et trajets seuls. »
- Le détail, avec les options a et b, est dans `charges.donnees-3.md`.

**Essai** : KC1 à KC8. Chaque refus exige le nom de sa garde dans le message.

### V2-6 : corrigé

- Contrainte `fichiers_en_controle_societe_fournisseur_sans_comptable` : `role <> 'document_fournisseur' OR (ajoute_par_cabinet_id IS NULL AND ajoute_lien_id IS NULL)`.
- Elle est écrite dans la fiche : colonne des auteurs, écarts, tests et requête de `app:verifier-isolation`.
- L'écart « auteur du cabinet permis » est limité aux pièces de charge, dans `charges.donnees-2.md` et en D5 de `charges.donnees-3.md`.
- Elle nomme `fichiers_en_controle_societe_auteur_permis` comme le nom qu'elle remplace.
- Côté lecture (`catalogue.md:102`, « ne se lisent et ne s'écrivent ») : la ligne « Sécurité au niveau des lignes » de la fiche dit qu'un envoi de document de fournisseur n'est jamais rendu à un compte du cabinet ni à l'expert-comptable déclaré (filtre de l'action de suivi). Le test correspondant est ajouté.
- Essais FC1 à FC3 :
  - l'expert-comptable déclaré est refusé ;
  - le cabinet lié est refusé ;
  - le propriétaire est permis.

### V2-1 : corrigé

Ligne « Écarts au `cahier/2` » de la fiche `pieces_de_charge`. L'unicité (charge_id, empreinte) devient `pieces_de_charge_meme_fichier_unique`, sur les seuls fichiers non retirés (`achats-et-stock.md:33` reste tenue). Le test « permise après le retrait du premier fichier » est ajouté.

### V2-2 : corrigé

Écarts de la fiche `charges` : `charges_un_seul_type` devient `charges_type_societe_avec_type` et `charges_type_et_origine` (`charges-et-tva.md:31`).

### V2-3 : corrigé

Mêmes écarts :
- `charges_mois_tva_lisible` devient `mois_tva` en `date`, avec `charges_mois_tva_premier_jour` ;
- `charges_fournisseur_et_sa_cle` devient les colonnes générées.

### V2-4 : corrigé

`TvaDeLaPeriode` prend le lot L35 dans `charges.noms.tsv` (L35 est un lot de `societe/tva` dans `donnees/parties.json`). Les autres lots vides sont laissés vides : leurs parties propriétaires ont plusieurs lots.

### V2-5 : corrigé

`charges.donnees-4.md` : « `trajets_lecture` (point D6) ».

### Balayage du `cahier/2` (au-delà du rapport)

Un script (`tour3/balayage.py`) cherche, pour chaque table de la partie qui a un fichier dans `cahier/2`, chaque nom de contrainte, de déclencheur et d'unicité de ce fichier, puis vérifie qu'il paraît dans les fiches.

Il en trouvait **14** qui n'y paraissaient pas. Chacun est maintenant annoncé comme écart, avec ce qui le remplace :

| Table | Noms |
|---|---|
| `charges` | `charges_vehicule_du_carburant`, `charges_correction_entiere`, `charges_nature_de_correction_connue`, `charges_correction_d_une_charge_validee`, `charges_comptes_de_la_societe_ou_de_son_cabinet`, ainsi que les quatre du rapport (`charges_un_seul_type`, `charges_mois_tva_lisible`, `charges_fournisseur_et_sa_cle`, `charges_d_une_societe_a_etablissements`) |
| `pieces_de_charge` | `pieces_de_charge_ordre_positif`, `pieces_de_charge_effacees_avec_leur_charge_seulement`, `pieces_de_charge_effacees_avant_la_validation` |
| `fichiers_en_controle_societe` | `fichiers_en_controle_societe_ordre_de_l_envoi`, `fichiers_en_controle_societe_auteur_permis` |

`lignes_de_charge` et `types_de_charge_de_la_societe` n'en avaient aucun. Leur unicité sans nom (charge, version, taux) était déjà annoncée.

## Étapes de la tâche

### 1. Taille : faite

Taille de chaque fichier assemblé (`len`) :

| Fichier | Avant | Après |
|---|---|---|
| `charges.md` | 35 896 | 35 957 |
| `charges.ecrans.md` | 22 836 | 23 155 |
| `charges.ecrans-2.md` | 23 717 | 24 288 |
| `charges.donnees.md` | 31 004 | 34 158 |
| `charges.donnees-2.md` | 31 620 | 33 632 |
| `charges.donnees-3.md` | 31 988 | 33 326 |
| `charges.donnees-4.md` | 30 834 | 30 981 |

Tous restent sous 36 000. Le trou 12 du principal a été resserré pour faire place à la question 9 ; son détail reste dans `charges.donnees-3.md`. Le principal nomme toujours les six annexes et ce que chacune porte.

### 2. Section 9 : faite

Il y a 9 lignes « Question : » (la 9 est nouvelle) et 12 lignes « Trou : ». Les trois écarts de la maquette restent à côté de leurs gestes, sans changement.

### 3. Tables proposées : faite

Aucune table nouvelle. Les 8 extraits de `charges.tables-proposees.json` sont relus : chacun se trouve mot pour mot sur sa ligne de `.claude/rules/` (8 sur 8). Les règles n'ont pas changé depuis le 22/12 (03:57).

### 4. Noms partagés : faite

17 lignes en §4. Le seul changement de `charges.noms.tsv` est le lot L35. Aucun nom nouveau : les deux gardes sont propres à la partie.

### 5. Essai SQL : fait

- **Script** : `plan-parties/travail/charges-correction-2/essai-charges-2.sql`, même nom, modifié par `tour3/modifier-essai.py`.
- **Ce qui change dans le script** :
  - squelette `societes.type` renommé `type_activite` ;
  - les deux déclencheurs et la contrainte ;
  - essais KC1 à KC8 et FC1 à FC3, placés avant le contrôle de l'isolation ;
  - trois requêtes de nuit ajoutées à ce contrôle.
- **Lanceur** : `tour3/lancer-essai.sh`.
  - Grappe `/dev/shm/charges-correction-4-pg`, port 55111.
  - `runuser -u postgres`, `initdb --locale=C.UTF-8 -E UTF8`.
  - Arrêt `-m immediate`, puis dossier effacé.
- **Résultat** : `initdb=0 demarrage=0 psql=0 arret=0 efface=0`. Le dossier est absent ensuite. Aucun autre dossier de `/dev/shm` n'a été touché.
- **Sortie** : `essai-charges-2.sortie.txt`.
  - 115 « NOTICE:  OK » (104 avant), 0 « ERROR ».
  - Contrôle de l'isolation : 0 ligne, les trois requêtes nouvelles comprises.
  - 0 nom de plus de 63 octets.
  - 9 tables en `ENABLE` et `FORCE`.
  - 35 fonctions de `piliqi_migrations` (33 avant, plus les deux gardes).
- **Comparaison avec la sortie d'avant** (uuid et temps ôtés) : elle n'a que des lignes ajoutées, plus le tableau des fonctions élargi.
- **Report dans les fiches** : « 115 essais réussis » dans `charges.donnees.md` et `charges.donnees-4.md`. Les essais KC et FC sont cités dans les fiches.

### 6. Relecture et corrections précédentes : faite

- **CH-R01 à CH-R13** : ils restent réglés comme le disent `charges.corrections.md` à `-3.md`.
- **CH-R07** : la conclusion de `charges.corrections-3.md` (« ne refuse rien à un cabinet ») est remplacée par V2-0. La garde des fonctions ne refuse ni ne cache les notes de frais et les trajets d'un cabinet. La base refuse ce qu'un cabinet n'a jamais (`abonnements-formules.md:31`, fin de la ligne). Le périmètre est rangé en section 9 (question 9), avec son détail.
- **CH-R01** : l'assembleur admet maintenant les annexes numérotées. Le point est clos.

### 7. Fiches : faite

Huit tables, une fiche chacune, avec sa ligne « Modèle ». L'assembleur ne signale aucun défaut de fiche.

### 8. Assembleur : fait

- Commande : `python3 -I outils/assembler.py societe/charges`, code 1.
- Sortie : « 1 partie(s) assemblée(s) ; 14 problème(s) ; 0 avis ».
- Les 14 problèmes sont tous des « nom absent de donnees/noms-partages.tsv ». `diff` les compare à `charges.noms.tsv` : ce sont exactement les mêmes 14 noms.
- Dernière ligne : « societe/charges	35957 ».

### Rien ne se perd

Un script compare `tour3/avant/` à `sortie/societe/` sur dix fichiers. Il compte :
- les noms entre accents graves ;
- les citations `fichier.md:N` ;
- les libellés entre guillemets ;
- les codes d'écran et de geste ;
- les lots.

Résultat : **0 élément manquant**, 41 nouveaux. Le contrôle des citations (`tour3/citations-apres.txt`, 126 citations) ne trouve aucune ligne absente ni hors de son fichier.

## À reporter hors de cette partie

- **`societe/identite`** : la colonne `societes.type_activite` (entreprise ou cabinet, fixe) est lue par les deux gardes. Elle doit rester lisible par le rôle de PILIQI pour la société du contexte.
- **`societe/fournisseurs`** : il refuse lui-même une fiche de fournisseur dans la société d'un cabinet (`cabinets.md:100`). L'essai glisse une telle fiche par le superutilisateur, seulement pour vérifier que la garde des charges la refuse aussi.
- **Éditeur** : la question 9, en plus des questions 1 à 8.
- **Registre** : les 14 noms de `charges.noms.tsv`, dont `TvaDeLaPeriode` (L35).
