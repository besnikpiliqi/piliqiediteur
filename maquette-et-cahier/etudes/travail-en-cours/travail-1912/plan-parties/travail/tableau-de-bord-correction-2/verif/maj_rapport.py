# Met à jour le rapport de la deuxième passe avec la reprise (remplacements exacts, puis section « Reprise » ajoutée).
B = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/sortie/etablissement/tableau-de-bord.corrections-2.md'
t = open(B).read()
R = [
 ("| `tableau-de-bord.md` | 32 861 (assemblé 39 660) | 28 863 | 35 551 |",
  "| `tableau-de-bord.md` | 32 861 (assemblé 39 660) | 29 045 | 35 733 |"),
 ("| `tableau-de-bord.donnees.md` | 26 610 | 22 636 | 22 855 |",
  "| `tableau-de-bord.donnees.md` | 26 610 | 22 865 | 23 084 |"),
 ("| `tableau-de-bord.donnees-2.md` | — | 19 921 | 20 140 |",
  "| `tableau-de-bord.donnees-2.md` | — | 24 029 | 24 248 |"),
 ("« 1 partie(s) assemblée(s) ; 25 problème(s) ; 0 avis », taille 35 551, code de sortie 1.",
  "« 1 partie(s) assemblée(s) ; 25 problème(s) ; 0 avis », taille 35 551, code de sortie 1 ; après la reprise : mêmes 25 problèmes, 0 avis, taille 35 733."),
 ("3. Tables proposées : fait, 8 entrées dans `tableau-de-bord.tables-proposees.json`.",
  "3. Tables proposées : fait, 8 entrées dans `tableau-de-bord.tables-proposees.json`, 18 après la reprise (voir « Reprise »)."),
 ("le classement des dix premiers prend 0,65 à 1,3 s (G05b, G05c).",
  "le classement des dix premiers prend 0,65 à 1,3 s (G05b, G05c ; 0,65 et 0,84 s au dernier passage)."),
 ("- Le disque reste presque plein (1,7 Go libres) ; seuls de petits fichiers ont été écrits.",
  "- Le disque reste presque plein (11 Go libres à la reprise) ; seuls de petits fichiers ont été écrits."),
]
for a, b in R:
    assert t.count(a) == 1, a[:80]
    t = t.replace(a, b)
t = t.rstrip('\n') + '\n' + '''
## Reprise

La passe a repris après une pause. Le travail du premier correcteur a été vérifié contre `travail/tableau-de-bord-correction-2/avant-origine/`, puis complété. Copies des fichiers d'avant la reprise : `travail/tableau-de-bord-correction-2/verif/avant-reprise/`. Scripts de vérification et d'écriture : `travail/tableau-de-bord-correction-2/verif/`.

### Vérifications contre `avant-origine/`

- `avant/` est identique à `avant-origine/`. `tableau-de-bord.regles.json`, `.relecture.md`, `.relecture.json` et `.corrections.md` sont identiques à leur copie : aucune règle réécrite, aucune ligne réaffectée.
- Lignes (`verif/perte.py`, `verif/perte.txt`) : 138 lignes d'origine ne se retrouvent pas telles quelles, dont 41 à moins de 0,7 de ressemblance ; chacune a été retrouvée, déplacée ou complétée.
- Jetons (`verif/jetons.py`) : de l'origine, chaque `code`, chaque « citation », chaque `fichier.md:N` et chaque nombre a été cherché dans les fichiers actuels. Il en manque onze tels quels, tous retrouvés sous une autre forme :
  - `abonnements-formules.md:31` est devenu `:27` (R09) ;
  - « la fiche s'anonymisera une fois sa facture due réglée » et « une fois la facture réglée » sont reformulés dans l'écart de la carte « À anonymiser » (`ecrans.md`) ;
  - les définitions d'index d'origine (`devis_a_suivre_idx`, `factures_statut_idx`, `factures_vendeur_idx`, `lignes_achat`) sont reprises par leur nom exact et leur essai dans `donnees*.md`. `factures_statut_idx` n'est plus lu (« jamais `factures_statut_idx` », F02, F03) ;
  - « en rupture » est dans le bloc et dans l'index du stock à surveiller (B16, B17).
- Citations (`verif/citations.py`) : les 193 renvois `fichier.md:N` des cinq fichiers visent 93 lignes des règles d'aujourd'hui, aucune vide ni hors du fichier. Les citations de la TVA cachée (`abonnements-formules.md:44`), des graphiques (`:24`), de l'abonnement du cabinet (`:27`), des fonctions (`:55`) et des entrées du paiement par lien (`tableau-de-bord.md:58`) ont été relues sur leur ligne.
- Les index d'etablissement/factures que lit la partie (`factures_liste_idx`, `factures_vendeur_idx`, `factures_brouillons_idx`, `factures_brouillons_vendeur_idx`, `factures_a_encaisser_idx`, `factures_tri_transmission_idx`, `factures_tri_restant_du_idx`, `factures_client_idx`, `bordereaux_detaxe_a_viser_idx`) sont toujours dans `factures*.md`.
- Écarts : 11, tous sous la forme demandée. Section 9 : 7 « Question : », chacune avec « Option a, appliquée », et 10 « Trou : », chacun avec « Proposition » (vérifié par script).

### Essai SQL refait

L'essai a été relancé sur une grappe PostgreSQL 18 jetable : `/dev/shm/pg-tableau-de-bord-55113`, port 55113, sous `postgres` par `runuser`. Codes de sortie dans `essai.codes.txt` : psql 0, arrêt 0, espace 0, effacement 0. Le dossier de `/dev/shm` est effacé, et aucun autre dossier de `/dev/shm` n'a été touché. Le premier passage est gardé dans `verif/premier/`.

Résultat : 76 lectures, aucun parcours complet (Seq Scan), 17 refus attendus (17 lignes `ERROR`, chacune annoncée). Hors F10, F15 et les lectures nouvelles, les plans sont ceux du premier passage, aux temps près.

- F10 ne mesurait rien : les bordereaux s'arrêtaient avant la fenêtre lue, et la lecture des annulations n'était jamais exécutée. Le jeu de données porte maintenant 36 000 bordereaux, dont 1 800 annulés, et des visas.
  - Lus par `NOT EXISTS`, la base relit les 5 253 visas et les 279 annulations de l'établissement (F10, à éviter).
  - Cherchés pour chaque bordereau de la fenêtre (F10b, `LATERAL … LIMIT 1`), la lecture passe : 124 bordereaux, 502 tampons, 0,31 ms. Reporté dans `donnees.md` et `donnees-2.md`.
- F15 écartait 420 lignes de `devis_a_suivre_idx`. Le jeu porte maintenant 26 fiches à l'anonymisation refusée, avec 1 680 factures soldées et des devis.
  - Sans index par client (F15c), la base relit 1 725 factures et écarte 65 devis : 1 781 tampons.
  - Avec les index proposés `factures_client_ouvertes_idx` et `devis_client_en_cours_idx`, lus par une jointure (F15b), elle rend les 1 307 factures ouvertes de l'établissement.
  - Cherchés pour chaque fiche (F15d), la lecture passe : 123 tampons.
  - Les deux index sont demandés à etablissement/factures et etablissement/devis (`donnees-2.md`). La ligne de `devis_a_suivre_idx` garde F04 et dit ce qu'il écarte pour l'anonymisation.
- Sources sans table (point ouvert 14), essayées sur les squelettes des tables proposées, avec leur sécurité au niveau des lignes (partie 4 ter de l'essai) :
  - T1, taxe de séjour : 2 lignes, 2 tampons ;
  - T2, attestation d'assurance : 8 désignations, puis l'attestation par sa clé, 27 tampons ;
  - T3, dépôts de garantie lus par les dépôts ouverts joints aux contrats : 19 499 contrats relus, à éviter. T3b, par la date de clôture copiée et `depots_garantie_a_rendre_idx` : 19 dépôts, 77 tampons ;
  - T4, modèles répétés à revoir : 50 lignes sur 72 000, 51 tampons ;
  - T5, dépôts-vente échus : 50 lignes sur 20 000, 43 tampons ;
  - huit refus de plus dans la partie 5 : clés composées vers un autre établissement ou une autre société, montants, solde, raison, somme due.
- Temps du dernier passage, reportés à côté des premiers (« selon le passage ») :
  - G05 : 137 ms ;
  - G05b, G05c : 0,65 et 0,84 s (contre 0,65 à 1,3 s au premier passage) ;
  - G09b : 25 ms ;
  - G09c : 1,5 ms.

### Tables proposées : 18 entrées

Le point ouvert 14 n'avait pas d'entrée dans le JSON. Dix entrées ont été ajoutées par `verif/ajout_tables.py`, qui garde les huit anciennes et vérifie, pour chacune des 18, que l'extrait est dans sa ligne d'aujourd'hui et que la partie existe dans `donnees/parties.json`. Aucune fiche n'a été écrite.

| Entrée | Partie | Niveau | Règle |
|---|---|---|---|
| `periodes_taxe_sejour` | etablissement/taxe-de-sejour | Établissement | `hebergement-chantiers-location.md:44` |
| `reversements_taxe_sejour` | etablissement/taxe-de-sejour | Établissement | `:47` |
| `attestations_assurance` | etablissement/attestations-d-assurance | Société | `:92` |
| `attestations_assurance_etablissements` | etablissement/attestations-d-assurance | Établissement | `:92` |
| `contrats_location` | etablissement/contrats-de-location | Établissement | `:113` |
| `depots_garantie`, avec `contrat_clos_le` | etablissement/contrats-de-location | Établissement | `:102` |
| `preparations_modele_repete` (déjà proposée par etablissement/factures : les colonnes et l'index lus ici) | etablissement/factures | Établissement | `tableau-de-bord.md:22` |
| `contrats_depot` | etablissement/livre-de-police | Établissement | `livre-de-police-et-occasion.md:82` |
| `rachats.nature`, colonne seule | etablissement/livre-de-police | Établissement | `livre-de-police-et-occasion.md:82` |
| `oppositions_retenue`, non lue ici (le geste tient `totaux_a_encaisser`) | etablissement/chantiers | Établissement | `hebergement-chantiers-location.md:99` |

Le principal (section 4 et point 14) et `donnees-2.md` (« Entrées », « Index à demander et essai », tests des lectures) les nomment avec leurs index : `periodes_taxe_sejour_a_suivre_idx`, `depots_garantie_a_rendre_idx`, `preparations_modele_repete_a_revoir_idx`, `contrats_depot_a_echeance_idx`.

### Décisions de l'éditeur pas encore dans les règles (W29, W30)

Les règles sur le disque disent encore « Je vends moi-même ici » (`comptes-et-equipe.md:33`). Elles disent aussi que « Paiement par lien » est une fonction payante et que le cabinet a son abonnement à part (`abonnements-formules.md:26`, `:27`). Cette passe n'applique donc ni W29 (le propriétaire vend par défaut) ni W30 (cabinet gratuit, commission de 0,20 € HT par paiement par Stripe, paiement par lien au forfait). Une fois ces règles écrites, il faudra reprendre :

- W29 :
  - section 3, E11.1 et ses états ;
  - section 6, chaque rôle « avec et sans » la case ;
  - section 7, propriétaire sans la case ;
  - `ecrans.md` : légende P+ et P− de « Geste × rôle », états et écart d'E11.1 ;
  - `ecrans-2.md` : écart de N9.8 ;
  - `donnees.md` : raccourcis, « Rôle × bloc » (deux lignes du propriétaire, ligne de l'établissement d'un cabinet, « Je facture moi-même ici ») et la ligne `affectations` ;
  - les tests liés.
- W30 :
  - `donnees.md`, « Fonction × bloc », ligne « Paiement par lien » : les entrées ne dépendraient plus d'une fonction prise ;
  - question 2 : l'abonnement du cabinet ;
  - « Rôle × bloc » : l'établissement d'un cabinet ;
  - `ecrans.md` : écran des entrées du paiement par lien (garde de la fonction) ;
  - les tests de la garde des fonctions.
  - La commission de 0,20 € HT, affichée dans l'espace de l'éditeur, ne touche pas ce tableau de bord.
'''
open(B, 'w').write(t)
print(len(t))
