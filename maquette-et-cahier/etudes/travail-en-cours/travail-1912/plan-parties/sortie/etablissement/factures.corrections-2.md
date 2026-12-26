# Factures · etablissement · deuxième passe de corrections

Chaque point de la tâche, fait ou non, comment, et sa preuve. Copies d'avant chaque changement : `travail/factures-correction-2/avant-origine/` (fichiers d'origine ; `avant/` en est une copie, avec en plus le premier jet de `factures.noms.tsv`), `avant-tour/` (fichiers installés avant la dernière passe, essai d'avant compris). Scripts : `restructurer.py` (découpe en annexes), `finir.py`, `finir-2.py`, `finir-3.py` (passes sur les fichiers installés), `noms-2.py`, `tables_proposees.py`, `ajouts_sql.py`, `lancer.sh`.

## 1. Taille

Fait. Mesures de l'assembleur (`python3 -I outils/assembler.py etablissement/factures`, fichiers assemblés de `parties/etablissement/`) :

| Fichier | Avant | Après |
|---|---|---|
| `factures.md` assemblé | 40 034 (au-delà de la limite) | 35 963 |
| `factures.ecrans.md` | 38 568 | 19 840 |
| `factures.ecrans-2.md` | — | 29 748 |
| `factures.donnees.md` | 37 293 | 32 714 |
| `factures.donnees-2.md` | 30 781 | 32 953 |
| `factures.donnees-3.md` | 26 870 | 31 825 |
| `factures.donnees-4.md` | — | 14 001 |

Comment : écrans et boutons partagés entre `factures.ecrans.md` (écrans en bref, droits, 59 familles) et `factures.ecrans-2.md` (chaque écran, ses écarts, tests en navigateur) ; le détail des écrans du principal (liste, « Créer Facture », autres écrans, tâche des modèles) déplacé dans « Écrans de la partie en bref » de `factures.ecrans.md`, le principal n'en gardant que le résumé, la règle du brouillon et le renvoi à l'écart ; les colonnes des tables de totaux ôtées de l'étape 7 de l'émission (elles sont dans leurs fiches) ; tests et essai du SQL dans `factures.donnees-4.md`. Aucune ligne de règle touchée : `factures.regles.json` est le même. Le principal nomme chaque annexe et ce qu'elle porte (ligne « Annexes »).

## 2. Points ouverts (section 9)

Fait. Section 9 : 18 « Trou : » (1 à 11, 15 à 21) et 3 « Question : » (12 à 14), chacune avec son option a appliquée en attendant. Douze écarts de la maquette sont à côté de leur écran dans `factures.ecrans-2.md`, sous la forme demandée : E4.10, E8.3, E9.5 (brouillon), N6.14 (« Modifier », dernier du mois, période), N26.5 et N6.13 (onglets), N7.5 (« Voir <n°> »), E12.6 (« Encaisser », `paiements-et-avoirs.md:28` et `:31`), F7.7, N7.4, N7.7 (échéance « — »), la phrase de l'acompte.

Ancienne section 9 du principal (14 points) :

| Ancien | Où |
|---|---|
| 1 compte des factures | résolu : `CompterFacture` de societe/fonctions-et-options, au registre ; `factures.donnees-3.md`, « Compte des factures » |
| 2 tables du modèle répété | section 9, point 1 ; `factures.tables-proposees.json` |
| 3 état de preuve | section 9, point 2 (`etats_preuve_facture`, déjà proposée par etablissement/tableau-de-bord) |
| 4 brouillon | écarts E4.10, E8.3, E9.5 |
| 5 remboursement de la détaxe | section 9, point 5 ; `remboursements_detaxe` proposée ; les tickets couverts sont dans `tickets_bordereau_detaxe` (découpage) |
| 6 « Redéposer » | section 9, point 10 (citation corrigée : `facture-electronique.md`:111) |
| 7 onglets N26.5 et N6.13 | écart N26.5 et N6.13 |
| 8 cibles fausses | écarts N7.5 et E12.6 |
| 9 formules | section 8 (L83) |
| 10 colonnes manquantes à cahier/2 | corrigé dans la fiche `factures` (`factures.donnees.md`) : `emetteur_*` (émetteur figé), `votre_reference`, `numero_engagement`, `code_service`, valeur `reservation_non_honoree` de `nature_operation`, `facture_remplacee_id` ; le modèle répété d'origine : colonne proposée `preparation_modele_repete_id` (section 9, point 1, `factures.tables-proposees.json`) |
| 11 `paths` | section 9, point 11 |
| 12 fonctions lues depuis un établissement | résolu par `abonnements-formules.md`:31, :55 (garde commune) ; `factures.donnees-3.md`, « Ce que voit l'établissement… » |
| 13 réparation à 1 000,00 € | résolu par `hebergement-chantiers-location.md`:88 (« à 1 000,00 € TTC ou plus sans certification, le taux normal revient ») ; section 3, refus de l'émission |
| 14 renvoi à donnees-3 | sans objet : la section 9 est la seule liste |

Anciens points de `factures.donnees-3.md` (17) : 1 résolu (comme l'ancien 1) ; 2 résolu par le découpage (`tickets_bordereau_detaxe` à cette partie ; `facture_id` du bordereau cède la place, fiche `bordereaux_detaxe`) ; 3 → point 2 ; 4 → point 3 ; 5 → points 1, 6, 7, 8 ; 6 résolu (`abonnements-formules.md`:31, :55) ; 7 → point 9 ; 8 → point 16 ; 9 → point 15 ; 10 → écart F7.7, N7.4, N7.7 ; 11 → point 12 (Question) ; 12 → puce « Écarts avec cahier/2 » de `factures.donnees.md` (des faits, pas un point ouvert) ; 13 → point 13 (Question) ; 14 → point 18 ; 15 → point 14 (Question) ; 16 corrigé (sept index `factures_vendeur_tri_*`, plans sans tri) ; 17 → point 17.

Nouveaux : point 4 (`regularisations_detaxe`), 19, 20 (signature de `CompterPiece`), 21 (décision de l'éditeur relayée dans la demande de ce tour : paiement par lien Stripe au forfait à 0,20 € HT par transaction, cabinet gratuit ; `abonnements-formules.md`:26 et :31 font encore du « Paiement par lien » une fonction ; le plan suit les règles jusqu'à leur changement ; renvoi depuis la garde de K1, section 3). La case « Je vends moi-même ici » reste, les règles la portant encore.

## 3. Tables proposées

Fait : `factures.tables-proposees.json`, 12 tables et 4 colonnes seules, vérifié par `tables_proposees.py` comme le fera `outils/fusionner_propositions.py` : chaque extrait trouvé mot pour mot dans sa ligne de règle, aucune table nouvelle déjà dans `tables-par-partie.tsv`, chaque table d'une colonne seule présente, chaque partie propriétaire dans `parties.json` (« problèmes : aucun »).

- À cette partie : `modeles_repetes`, `lignes_modele_repete`, `preparations_modele_repete` (`documents-de-vente.md:117`, `:119`) ; `pieces_preuve_operation`, `pieces_bordereau_detaxe` (`territoires-et-ventes-hors-de-france.md:96`) ; `regularisations_detaxe` (`:106`).
- À d'autres parties, aucune fiche ici : `remboursements_detaxe` (etablissement/paiements, `paiements-et-avoirs.md:66`) ; `chantiers` (etablissement/chantiers, `hebergement-chantiers-location.md:66`) ; `hebergements` (etablissement/taxe-de-sejour, `:38`) ; `sejours` (etablissement/sejours-en-cours, `:54`) ; `attestations_assurance`, `attestations_assurance_etablissements` (societe/identite, `:92`).
- Colonnes seules : `factures.preparation_modele_repete_id` (`documents-de-vente.md:119`), `factures.chantier_id` (`hebergement-chantiers-location.md:66`), `factures.numero_situation`, `lignes_facture.avancement_cumule` (`:67`) ; chacune notée dans sa fiche comme colonne proposée.
- Doubles avec `tableau-de-bord.tables-proposees.json`, récrit pendant ce tour (la fusion dira « proposée deux fois ») : `preparations_modele_repete`, même propriétaire (cette partie) ; ses colonnes de « Modèle répété à revoir » (`tableau-de-bord.md:22` : `issue`, `raison`, `revue_le`, index partiel) sont reprises dans la proposition d'ici, l'unique de `documents-de-vente.md:119` ne valant que pour les préparations faites ; `attestations_assurance` et `attestations_assurance_etablissements`, que tableau-de-bord donne à etablissement/attestations-d-assurance, et ici à societe/identite, dont le bouton « Identité · Attestations d'assurance (espace de la société) » les dépose (`parties.json`) : à trancher à la fusion.
- Non reproposées, pour ne pas faire de double : `etats_preuve_facture` et `reprises_totaux`, déjà dans `tableau-de-bord.tables-proposees.json` (section 9, points 2 et 9 y renvoient).

## 4. Noms partagés

Fait : « ### Noms partagés » dans la section 4, avant « ### Champs des écrans », 52 noms (22 fournis, 30 pris). `factures.noms.tsv` : 46 lignes, une par nom absent du registre et une pour `factures_chercher_par_nom`, au registre en « demandé », ici « fixé » avec sa signature `(p_texte text) RETURNS SETOF bigint`. Ajoutés comme fournis, avec leur signature fixée, les noms qu'etablissement/tableau-de-bord prend ici : les quatre tables de totaux, `DernieresVentes`, `FacturesAEncaisser`, `PreuvesEtVisasASuivre` (lot L21, L22, L21 ; tableau-de-bord avait mis L29 au dernier, qui n'est pas un lot de cette partie). `LireLesTotauxDesVentes` passe de « lecteur » à « lecture » ; lui et `AjouterAuxTotauxDesVentes` suivent la signature fixée de `TableDeTotaux` (`ajouter(cle, montants)`, `lirePeriode(portee, debut, fin)`). `donnees/noms-partages.tsv` n'est pas touché.

## 5. Essai SQL

Fait, sur une grappe neuve en mémoire : `travail/factures-correction-2/lancer.sh` (initdb dans `/dev/shm/pg-factures-55112`, port 55112, sous l'utilisateur postgres par runuser, `/dev/null` privé, arrêt et effacement par piège). Sortie du lanceur : « psql=0 ; arrêt de la grappe=0 ; code de l'essai=0 ; effacement du dossier=0 ; dossier encore présent=non ». `essai-factures.sortie.txt` : « === Essais : tous passés === », 81 refus attendus, 104 vérifications réussies (95 avant), 17 plans sans tri (12 avant), aucune ligne `ERROR`.

Ajouts de ce tour, reportés dans les fiches : index `factures_a_encaisser_vendeur_idx (etablissement_id, cree_par, date_echeance, id) WHERE restant_du > 0 AND numero IS NOT NULL` (fiche `factures`) ; sur 3 000 factures émises d'un vendeur et 2 000 bordereaux, plans de `DernieresVentes` (`factures_liste_idx`, `factures_vendeur_idx`, brouillons sautés), `FacturesAEncaisser` (`factures_a_encaisser_idx`, `factures_a_encaisser_vendeur_idx`, 300 dues), `PreuvesEtVisasASuivre` (`bordereaux_detaxe_a_viser_idx`, visa et annulation écartés), rien d'un autre établissement (`factures.donnees-2.md`, `factures.donnees-3.md` « Lectures fournies à d'autres parties », `factures.donnees-4.md` « Essai du SQL »).

## 6. Relecture précédente (F01 à F18)

| Point | État | Où |
|---|---|---|
| F01 | résolu | l'assembleur accepte les suites `-N` ; aucune annexe ne dépasse 36 000 |
| F02 | corrigé ; part sur les preuves en question | `factures.donnees.md` (lectures hors portée), `factures.donnees-3.md` (fonctions `SECURITY DEFINER`) ; preuves hors de l'établissement : section 9, point 14 |
| F03 | corrigé | `facture_remplacee_id` et ses contraintes, fiche `factures` ; compte des factures, `factures.donnees-3.md` |
| F04 | corrigé | `CompterFacture` de societe/fonctions-et-options, appelé dans la transaction de l'émission |
| F05 | corrigé ; conflit de règles en question | `factures_chercher_par_nom` (`factures.donnees-3.md`, essayée) ; section 9, point 13 |
| F06 | corrigé ; ordre en trou | `lettre_mission_id` et ses contraintes, fiche `factures` ; section 9, point 18 |
| F07 | corrigé ; une part écartée avec sa raison | section 5 (« Je facture moi-même ici », membre avec « Facturer ») ; « À émettre » gardé au cabinet (`cabinets.md:25`, `:100` n'ôtent que la facture répétée) |
| F08 | corrigé | la section 9 est la seule liste ; aucune autre liste de points ouverts dans les annexes |
| F09 | corrigé | `totaux_a_encaisser` et `totaux_pieces_jour` dans « Tables écrites », `factures.donnees-3.md` ; signature de `CompterPiece` : section 9, point 20 |
| F10 | corrigé ; `uuid` écarté avec sa raison | fiches de `totaux_produits_jour`, `totaux_clients_jour` ; sans `uuid`, aucune de leurs lignes n'étant désignée (`tables-de-la-base.md:60`) |
| F11 | écart | N6.14 dans `factures.ecrans-2.md` ; famille M1 |
| F12 | corrigé | `factures_brouillons_idx`, `factures_brouillons_vendeur_idx` (fiche, essai) |
| F13 | corrigé | jeton de E1, `factures.ecrans.md` (`demandes-repetees.md:18`) |
| F14 | écart | phrase de l'acompte, `factures.ecrans-2.md` |
| F15 | corrigé | aucun prix recopié ; renvois à `abonnements-formules.md` |
| F16 | corrigé | section 5 (suppression d'un brouillon, modification d'un modèle) ; K1, H1 dans `factures.ecrans.md` |
| F17 | corrigé | règles communes des modèles, `factures.donnees.md` (`getRouteKeyName()`, `$hidden`) |
| F18 | corrigé | sept index `factures_vendeur_tri_*`, plans sans tri dans l'essai |

Autres corrections de ce tour : partie inexistante `etablissement/hebergement` remplacée (section 1 : etablissement/sejours-en-cours ; C6 : fenêtre N8.2 de etablissement/caisse ; H1 : etablissement/taxe-de-sejour, `hebergement-chantiers-location.md:49`) ; point 8 : attestations à societe/identite ; point 9 : renvoi à `tableau-de-bord.tables-proposees.json` ; renvoi de `factures_chercher_par_nom` vers `factures.donnees-3.md` ; ligne « - » vide ôtée de la fiche `tickets_bordereau_detaxe` (rien de perdu).

## 7. Fiches de tables

Fait : les 13 tables de la partie ont chacune une fiche « ### <table> » et une ligne « - Modèle : » ; l'assembleur ne relève aucun problème de fiche.

## 8. Assembleur

Dernière sortie à l'écran (`travail/factures-correction-2/assemblage-8.txt`) ; l'écran étant coupé à 4 000 caractères, la porte partagée `donnees/porte-assemblage.txt` a été copiée aussitôt après chaque passage (`porte-assemblage-8.txt`), son en-tête et sa partie étant ceux de l'écran : « 1 partie(s) assemblée(s) ; 45 problème(s) ; 1 avis », code 1. Les 45 problèmes sont tous « nom absent de donnees/noms-partages.tsv », chacun pour un nom de `factures.noms.tsv` (vérifié par script : les 45 noms de la porte sont exactement les noms de la section absents du registre, tous dans le fichier des noms). L'avis : « paths du fichier remplacés par ceux du découpage ».

Pour l'orchestrateur : lancé sans argument, l'assembleur prendrait `factures.corrections-2.md` pour une partie (son filtre n'écarte que `.relecture.md` et `.corrections.md`).

## 9. Changements de fond de cette passe, non relevés plus haut

Relevés par le vérificateur ; chacun reste en place, rien n'est défait.

- `retenue_creditee` et la contrainte `factures_retenue_bornee` (fiche `factures`, `factures.donnees.md`) : la part d'un avoir qui couvre la retenue de garantie l'éteint sans faux trop-perçu (section 9, point 12, option a, essayée).
- Montants d'une ligne vides dans un brouillon et calculés une seule fois à l'émission par `CalculerVente` (`documents-de-vente.md:121`) : `lignes_facture_montants_ensemble` et le refus de `factures_garde_emission` pour une ligne non calculée (fiche `lignes_facture`, `factures.donnees-2.md` ; essai).
- Recommandation de l'ancien point 15 de `factures.donnees-3.md` (preuves d'opération hors de l'établissement) inversée : il recommandait de les ajouter aux pièces des deux lectures ; le point 14 de la section 9 en fait l'option (b) et applique en attendant l'option (a), aucune lecture hors de l'établissement, aucune règle ne la nommant (`isolation-espace-de-la-societe.md:41`, `isolation-cabinets.md:23`).
- Liste des colonnes écrites par W1 « Créer » (`factures.ecrans.md`) réécrite pour le brouillon sans montants ; `description` et le prix unitaire HT en étaient tombés : rétablis à la passe suivante (`factures.corrections-3.md`, défaut N8).
