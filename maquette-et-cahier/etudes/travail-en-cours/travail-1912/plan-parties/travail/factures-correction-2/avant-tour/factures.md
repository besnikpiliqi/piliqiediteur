# Factures · etablissement

La page « Factures » du panneau d'un établissement (route `factures`) : les factures, leur création et leur émission, les factures répétées, le ticket transformé, le bon de livraison, la réservation non honorée, les preuves, la détaxe, la régularisation, et la fiche d'où partent les gestes d'autres parties (encaisser, avoir, envoyer, lien de paiement, transmission). La partie possède la numérotation de tous les documents de l'établissement (`sequences_documents`) et les quatre tables de totaux des ventes. Elle n'écrit jamais dans la table d'une autre partie : elle appelle l'action de la partie qui la possède, dans sa propre transaction quand la règle le veut.

À lire aussi : `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/documents-de-vente`, `commun/calcul-des-ventes`, `commun/tva-sur-la-marge`, `commun/ventes-hors-de-france`, `commun/versions-des-regles-fiscales`, `commun/demandes-repetees`, `commun/encaissements`, `commun/journee-de-caisse`, `commun/hebergement`, `commun/chantiers`, `commun/stock`, `commun/lien-de-paiement`, `commun/a-faire`, `commun/lecture-seule-et-fermeture`, `commun/facture-electronique`, `commun/tables-de-la-base`, `commun/fichiers-recus-et-place` (pièce d'une preuve ou d'un bordereau), `commun/fonctions-de-la-societe` (garde de « Paiement par lien »), `commun/ce-que-voit-un-cabinet` (lectures du cabinet lié, jamais la page).

Annexes : `factures.ecrans.md` (droits, 59 familles de boutons), `factures.ecrans-2.md` (les 47 écrans et leurs boutons, écarts de la maquette, tests en navigateur), `factures.donnees.md` (règles communes des tables, fiches `sequences_documents` et `factures`), `factures.donnees-2.md` (fiches `lignes_facture`, preuves, détaxe, tables de totaux), `factures.donnees-3.md` (compte des factures, fonctions de lecture hors portée, tables d'autres parties, champs des écrans), `factures.donnees-4.md` (essai du SQL, tests des actions, de la base, de l'isolation et de la concurrence, détail du code repris). Tables à créer hors du découpage : `factures.tables-proposees.json` ; noms partagés à inscrire : `factures.noms.tsv`.

## 1. Boutons qui ouvrent la partie

- « Factures », entrée du menu du panneau de l'établissement, dans le menu de chaque rôle, aussi dans l'établissement d'un cabinet. Elle se montre à qui a `facture.view` dans cet établissement.
- Accès aux gestes de vente : le responsable, le vendeur, le propriétaire seulement là où il a coché « Je vends moi-même ici » (« Je facture moi-même ici » dans un cabinet), l'administrateur ou l'observateur seulement avec les autorisations de vente cochées (`comptes-et-equipe.md`:33, :38, :54 ; `tableau-de-bord.md`:13). Un vendeur ne voit que ses factures, sauf avec « voir celles de toute l'équipe » (`tableau-de-bord.md`:14).
- Un compte d'un cabinet n'ouvre jamais la page d'un établissement de son client, ni l'expert-comptable déclaré (`cabinets.md`, « Ce que voit un cabinet ») : il lit les pièces émises par les fonctions de `factures.donnees-3.md`.
- Elle s'ouvre aussi depuis etablissement/hebergement (réservation non honorée, séjour), et chacune de ses fiches revient à la liste par le fil d'Ariane « Factures ».

## 2. Règles

<!-- RÈGLES -->

## 3. Écrans

Les 47 écrans, leurs 159 pages, qui les voit, leurs états et chacun de leurs 607 boutons (571 relevés dans la maquette, 36 trouvés en relisant les pages ; 53 viennent de pages d'autres parties) : `factures.ecrans.md` (droits, 59 familles : effet, droit, écriture, jeton, journal d'audit) et `factures.ecrans-2.md` (écrans, chaque écart de la maquette à côté de son écran).

### Liste des factures (E6.2, E9.3, F6.12, N26.20, N7.5 ; E26.5 au téléphone)

- Factures et tickets de l'établissement, par pages de 10, 25, 50 ou 100, chaque tri, filtre (Statut, Période, Vendeur, Nature) et la recherche par numéro servis par un index, ceux d'un vendeur limité à ses factures aussi (sept index `factures_vendeur_tri_*`, `factures.donnees.md`) ; un numéro d'un autre établissement donne « Aucun document ne porte ce numéro. » (`isolation-et-lectures.md`). Une ligne se désigne par son uuid.
- Tuiles : « Ventes » (mois en cours, net des avoirs, sans brouillon) lue dans `totaux_ventes_jour` ; « À émettre » sur l'index partiel des brouillons (`factures_brouillons_idx`) ; « À encaisser » et « En retard » lues dans `totaux_a_encaisser` de etablissement/paiements (`vitesse-et-tables-de-totaux.md`:34), le retard calculé à la lecture. Pour un vendeur sans « voir celles de toute l'équipe », ses seuls chiffres.
- Établissement fermé, société en lecture seule ou compte sans la vente : la liste se lit, sans « Nouvelle facture » (E6.2, N7.5). Puces « Transformé », « Chèque impayé », colonne « Transmission » quand la société émet par la plateforme.

### Créer Facture (E4.4 et ses variantes de l'annexe)

- Un seul formulaire, qui varie avec l'activité, le client et le territoire : client cherché ou créé (fenêtre rapide E4.4), adresses de livraison et de facturation, référence du client, champs d'une entité publique, natures d'opération et mentions, pays ou territoire, lignes de produits, de services, de débours (sans TVA ni remise) et exonérées (motif), remise sur le total, acomptes à déduire, nuitées (fenêtre « Séjour » de etablissement/hebergement), situation de chantier, « Sur place » ou « À emporter », vente sans fiche nominative. Les lignes changent à l'écran sans appel au serveur ; rien ne s'écrit avant « Créer ».
- Le circuit que prendra la facture se lit du client choisi (E9.5) ; une société obligée mais non connectée à la plateforme émet après l'alerte de la règle.
- « Créer » enregistre le brouillon (`CreerFactureAction`) : ni numéro, ni montant de ligne, ni total, ni compte ; ses lignes ne gardent que la saisie, et les totaux montrés pendant la saisie sont un aperçu de l'écran, jamais enregistré. Le brouillon n'est calculé qu'une fois, à son émission (`documents-de-vente.md`:25, :121), par « Émettre » ou « Émettre et encaisser » (`ViewFacture`), boutons que la maquette ne dessine pas : écart à E4.10 de `factures.ecrans-2.md`.

### Émission (« Émettre » et « Émettre et encaisser » d'un brouillon, M3, et la facture de T1, Y2, E4)

Dans une seule transaction, dans cet ordre :

1. Le jeton d'émission, lié au contenu de la demande, s'inscrit dans `actions_traitees` par `EnregistrerJeton` (commun/demandes-repetees) ; un jeton déjà traité rend la même réponse sans rien écrire.
2. Gardes : société validée et régime de TVA choisi, établissement ouvert et société hors lecture seule, compte autorisé à vendre ici (propriétaire : « Je vends moi-même ici »), jamais un compte d'un cabinet chez un client ; activité de l'établissement pour la nature (biens seulement s'il vend des articles, `territoires-et-ventes-hors-de-france.md`:46 ; réservation non honorée seulement en « Hébergement » ou « Restauration », `hebergement-chantiers-location.md`:60).
3. Relecture : le brouillon, le client dans l'établissement actif (adresse exigée), chaque produit, service et article fabriqué ; la facture à un professionnel exige l'identité légale complète (`documents-de-vente.md`:45).
4. `PrendreUnNumero` : verrou de la série « FAC » de l'établissement dans `sequences_documents` (`SELECT … FOR UPDATE`), numéro suivant, sans trou.
5. `CalculerVente` : calcul unique, ligne par ligne, en centimes entiers (commun/calcul-des-ventes), qui écrit les montants des lignes, vides jusque-là, jamais refait ensuite ; client, émetteur et nature figés. Une ligne non calculée ne s'émet pas (refus de la base, essayé).
6. Écriture de `factures` (`numero`, `statut` « émise », `total_ht`, `total_tva`, `total_ttc`, date d'émission au calendrier du territoire, échéance : 30, 50 ou 60 jours pour une entité publique, `documents-de-vente.md`:50) et de `lignes_facture`.
7. Tables de totaux de la partie, par `AjouterAuxTotauxDesVentes` (contrat `TableDeTotaux` de L91, inscrite au `RegistreDesTotaux`), `INSERT … ON CONFLICT … DO UPDATE`, jour du calendrier de l'établissement : `totaux_ventes_jour` (établissement, jour, vendeur ; HT et TTC, nombre de factures, particuliers ou professionnels, articles ou services, coût de sortie, sans débours, taxe de séjour ni dépôts), `totaux_ventes_taux_jour` (territoire, taux, nature, dont `oss` et `marge`), `totaux_produits_jour`, `totaux_clients_jour` (`vitesse-et-tables-de-totaux.md`:22–27).
8. Par l'action de leur partie : `CompterFacture` (societe/fonctions-et-options), `RegistreAEncaisser` (etablissement/paiements), `SortirDuStock` (etablissement/produits), `GenererEcriture` (`comptabilite.md`:26), `CompterPiece` (etablissement/factures-d-achat), `Transmettre` ou l'e-reporting (societe/facture-electronique).
9. Ligne au journal d'audit de la société par `InscrireAuJournal` (`emails-audit-fichiers.md`:38).
10. Après la validation de la transaction seulement : l'événement `FactureEmise`, le PDF, l'envoi à la plateforme.

Refus, chacun en alerte claire, rien d'écrit : identité légale incomplète, client sans adresse, travaux au taux réduit sans certification ni cas permis (1 000,00 € TTC ou plus sans certification : taux normal, `hebergement-chantiers-location.md`:88), travaux sans attestation décennale en vigueur, vente à distance sans inscription au guichet unique (message de `guichet-unique-oss.md`:87, sans montant), quantité sans stock sans l'autorisation, prix de réservation dépassé (`hebergement-chantiers-location.md`:61), document d'un autre établissement (refusé comme absent). L'entité publique sans n° d'engagement ni code service avertit sans bloquer (`documents-de-vente.md`:48) ; une vente de 10 000 € ou plus en « Objets d'occasion » avertit sans bloquer (`activites-et-limites.md`:61, E12.6) ; la vente à distance avertit à 8 000 € (`territoires-et-ventes-hors-de-france.md`:73, `isolation-espace-de-la-societe.md`:29).

### Factures du mois et fonctions : ce que voit l'établissement

- Le compte des factures (`abonnements-formules.md`:39, :40) s'écrit par `CompterFacture` dans la transaction d'émission, sous le verrou de la série ; ce qui compte et ce qui ne compte pas : `factures.donnees-3.md`. L'établissement ne lit jamais ce compte et ne montre ni nombre, ni prix, ni alerte (`abonnements-formules.md`:19, :33, :34, :41 ; `tableau-de-bord.md`:59) ; rien ne s'arrête au-delà (`abonnements-formules.md`:35 ; `abonnements.md`:74).
- « Paiement par lien » (`abonnements-formules.md`:26) : « Lien de paiement » (K1) et ses gestes appellent `GardeDesFonctions` de societe/fonctions-et-options, qui rend oui ou non pour ce jour dans la transaction du geste, seule lecture des fonctions depuis un établissement (`abonnements-formules.md`:31, :55). Sans elle : « « Paiement par lien » n'est pas dans votre abonnement. » et « Ajoutez-la dans l'espace de la société, page « Abonnement ». », sans bouton ni montant, le geste refusé du même message. Dans l'établissement d'un cabinet, rien ne se cache ni ne se refuse tant que sa page dédiée n'est pas faite (`abonnements-formules.md`:27). Aucun autre bouton de la partie ne dépend d'une fonction.
- Une pièce jointe à une preuve ou à un bordereau compte dans la place des documents : `compte_dans_la_place` (societe/abonnement) ne rend que oui ou non, et le refus suit `place-des-documents.md`:18, sans chiffre.

### Autres écrans

- Fiche (E6.3 et ses variantes de l'annexe) : en-tête, lignes, paiements, envois, circuit et état de transmission, acomptes déduits, garantie légale ; chaque geste montré selon le droit (sans `avoir.creer`, pas d'« Avoir », F6.10).
- Transformer en facture (N6.1) : seul le client se saisit ; refus du ticket dû, déjà transformé, repris par un avoir, avec bordereau, client sans adresse.
- Modèles répétés (N6.13, N6.14, N26.5) et « À émettre » (N6.15) ; bon de livraison (N7.12, N7.13) imprimé sans appel au serveur ; preuves (N7.4), détaxe (N7.6), régularisation (N7.7) ; transmission (E9.3, C9.1, N9.7).
- La tâche de préparation des modèles (toutes les heures, `documents-de-vente.md`:119) écrit chaque brouillon par `CreerFactureAction`, dans le contexte de chaque établissement, filtrée par lui.
- Tables de totaux : écrites seulement dans la transaction du geste, par `AjouterAuxTotauxDesVentes` (un avoir et un paiement l'appellent), jamais recalculées ; contrôle de chaque nuit (`app:verifier-totaux`, L91) : `factures.donnees-2.md`.

## 4. Données

Les 13 tables de la partie, une fiche chacune : `factures.donnees.md` (`sequences_documents`, `factures`) et `factures.donnees-2.md` (`lignes_facture`, `preuves_operation`, `annulations_preuve_operation`, `bordereaux_detaxe`, `tickets_bordereau_detaxe`, `annulations_bordereau_detaxe`, `visas_detaxe`, `totaux_ventes_jour`, `totaux_ventes_taux_jour`, `totaux_produits_jour`, `totaux_clients_jour`). Tables d'autres parties : `factures.donnees-3.md`. Tables qui manquent : section 9 et `factures.tables-proposees.json`.

### Noms partagés

- `EmettreFactureAction` · action · fourni
- `CreerFactureAction` · action · fourni
- `PrendreUnNumero` · action · fourni
- `CalculerVente` · action · fourni
- `ReporterReglement` · action · fourni
- `NoterTransmission` · action · fourni
- `AjouterAuxTotauxDesVentes` · action · fourni
- `LireLesTotauxDesVentes` · lecteur · fourni
- `FactureEmise` · événement · fourni
- `factures_chercher_par_nom` · fonction de la base · fourni
- `factures_ventes_et_achats_du_cabinet` · fonction de la base · fourni
- `factures_tenue_par_mon_cabinet` · fonction de la base · fourni
- `lignes_facture_ventes_et_achats_du_cabinet` · fonction de la base · fourni
- `factures_honoraires_de_la_mission` · fonction de la base · fourni
- `statistiques_documents_par_jour` · fonction de la base · fourni
- `CompterFacture` · action · pris à societe/fonctions-et-options
- `GardeDesFonctions` · garde · pris à societe/fonctions-et-options
- `RegistreAEncaisser` · action · pris à etablissement/paiements
- `EnregistrerPaiementAction` · action · pris à etablissement/paiements
- `EncaisserEnPlusieursModesAction` · action · pris à etablissement/paiements
- `ContrePasserPaiementAction` · action · pris à etablissement/paiements
- `RembourserLaDetaxe` · action · pris à etablissement/paiements
- `CompterPiece` · action · pris à etablissement/factures-d-achat
- `RegistreDesTotaux` · registre · pris à etablissement/tableau-de-bord
- `TableDeTotaux` · contrat · pris à etablissement/tableau-de-bord
- `EmettreAvoirAction` · action · pris à etablissement/avoirs
- `ImputerAvoirSurSesFacturesAction` · action · pris à etablissement/avoirs
- `EnvoyerDocumentAction` · action · pris à etablissement/relances
- `Relancer` · action · pris à etablissement/relances
- `CreerLien` · action · pris à etablissement/lien-de-paiement
- `RetirerLien` · action · pris à etablissement/lien-de-paiement
- `Transmettre` · action · pris à societe/facture-electronique
- `Redeposer` · action · pris à societe/facture-electronique
- `RelancerLaTransmissionAction` · action · pris à societe/facture-electronique
- `InscrireEvenement` · action · pris à etablissement/caisse-securisee
- `SortirDuStock` · action · pris à etablissement/produits
- `GenererEcriture` · action · pris à cabinet/ecritures
- `EnregistrerJeton` · action · pris à commun/demandes-repetees
- `InscrireAuJournal` · action · pris à commun/emails-audit-et-fichiers
- `verrouiller_lien_du_cabinet` · fonction de la base · pris à societe/cabinet-comptable
- `compte_dans_la_place` · fonction de la base · pris à societe/abonnement
- `garde_ajout_seul` · fonction de la base · pris à commun/tables-de-la-base
- `garde_auteur_de_l_etablissement` · fonction de la base · pris à commun/tables-de-la-base
- `jour_de_l_etablissement` · fonction de la base · pris à commun/tables-de-la-base
- `sans_casse_ni_accents` · fonction de la base · pris à commun/tables-de-la-base

### Champs des écrans

Chaque champ de chaque écran, sa colonne et l'index qui le lit : `factures.donnees-3.md`, « Champs des écrans ».

## 5. Droits

Clés du référentiel des autorisations d'établissement ; « vente » = `facture.create` et `facture.emettre`. P : propriétaire ; A : administrateur de la portée ; R : responsable ; V : vendeur ; O : observateur.

| Geste | P | A | R | V | O |
|---|---|---|---|---|---|
| Voir la liste, une fiche, le PDF, imprimer un bon de livraison | oui | oui | oui | les siennes, ou toutes avec `facture.view_toutes` | si coché (précoché) |
| Créer, émettre, « Émettre la sélection », modèles répétés et leur modification, suppression d'un brouillon | avec « Je vends moi-même ici » | si les autorisations de vente sont cochées (jamais précochées) | oui | oui (précoché) | si cochées |
| Prix fixé ou remise d'un modèle, émission d'un brouillon à prix fixé | avec la case vente | `vente.remises_et_prix` (précochée) et la vente cochée (`prix-et-tva.md`:70) | oui | si coché | si coché |
| Transformer un ticket en facture, régulariser, « Annuler et refaire » | avec la case vente | vente et `avoir.creer` | oui | vente et `avoir.creer` | vente et `avoir.creer` |
| Noter ou annuler une preuve, un bordereau, un visa | oui | si `facture.justifier` | oui | oui (précoché) | si coché |
| Rembourser la détaxe, encaisser | avec la case vente | si `paiement.creer` | oui | les siennes (précoché) | si coché |
| Envoyer, relancer | oui | si `facture.envoyer` | oui | oui (précoché) | si coché |
| Relancer, redéposer, retransmettre une transmission | oui | case « suivre la plateforme agréée » | non | non | non |

Dans l'établissement de son cabinet, facturent le propriétaire avec « Je facture moi-même ici » et le membre à qui il coche « Facturer » (`cabinets.md`:25) ; ni ticket, modèle répété, transformation, vendeur, détaxe, bon de livraison ni réservation non honorée (`cabinets.md`:100) : leurs routes rendent 404. « À émettre » y réunit les brouillons saisis à la main (`documents-de-vente.md`:121).

## 6. Code existant repris

D'après `cahier/8-reprise-du-code-existant/` (`app-domain-facturation.md`, `app-filament.md`, `database.md`, `tests-*.md`) : 99 fichiers suivent les `paths` de la partie, 89 à adapter et 10 à garder, aucun à remplacer ni à retirer (lots : 72 en L01, 17 en L21, 5 en L17, 4 en L23, 1 en L29).

Fichiers gardés et adaptés, un à un : `factures.donnees-4.md`, « Code existant repris ». Rien n'existe pour les modèles répétés, le bon de livraison, la réservation non honorée, le compte des factures, `tickets_bordereau_detaxe` ni les quatre tables de totaux : tout s'écrit neuf.

## 7. Tests

Chaque cas a son test ciblé ; la CI les passe tous. Les cas, un à un : `factures.donnees-4.md` (actions, isolation, cabinet, concurrence), chaque fiche de table et `factures.ecrans-2.md`, « Tests en navigateur ». Fichiers : `tests/Feature/Facturation`, `tests/Feature/Base`, `tests/Feature/Filament`, `tests/Unit`, `tests/Browser`, groupe `concurrence`. Le SQL des fiches est essayé sur une base PostgreSQL 18 jetable (`factures.donnees-4.md`, « Essai du SQL »).

## 8. Lot

- L21 · Factures et clôture du jour (dépend de L13, L15, L16, L17, L20 ; suit L91 pour le contrat des tables de totaux) : liste, Créer Facture, fiche, émission, numérotation, quatre tables de totaux, compte des factures du jour, preuves, détaxe, régularisation, ticket transformé, facture à un professionnel et à une entité publique. Lois à relire avant : S026, S027, S030 (`lois-a-relire.md`:66–70).
- L98 · Factures répétées et bon de livraison (après L21, L25, L27, L13). L99 · Réservation non honorée (après L21, L22, L25, L30, L31).
- Lots qui ajoutent à ces écrans les gestes de leur partie : L22 paiements, L24 caisse, L27 envois et relances, L30 restauration, L31 hébergement, L32 chantiers, L39 factures électroniques émises, L43 objets d'occasion, L45 guichet unique, L82 lien de paiement, L95 garantie légale, L97 devis signé hors de l'établissement.
- cahier/5 L83 (« quatre formules ») ne s'applique plus : le forfait et les fonctions de `abonnements-formules.md`:19 le remplacent ; aucune page de la partie ne nomme de formule (la « formule à prix unique » de E8.3 est une offre d'hébergement).

## 9. Points ouverts

1. Trou : tables des factures répétées (`documents-de-vente.md`:117, :119), hors du découpage. Proposition : `modeles_repetes`, `lignes_modele_repete`, `preparations_modele_repete` (unique (etablissement_id, modele_repete_id, date_prevue)), à cette partie, au lot L98.
2. Trou : état de preuve « dans une ligne à part » (`territoires-et-ventes-hors-de-france.md`:97), « Régularisée » comprise. Proposition : `etats_preuve_facture`, une ligne par facture exonérée, écrite par `NoterUnePreuve` de cette partie.
3. Trou : pièce facultative d'une preuve ou d'un bordereau (`territoires-et-ventes-hors-de-france.md`:96). Proposition : `pieces_preuve_operation` et `pieces_bordereau_detaxe`, à cette partie, comptées par `compte_dans_la_place`.
4. Trou : régularisation de la TVA au visa (`territoires-et-ventes-hors-de-france.md`:106). Proposition : `regularisations_detaxe`, à cette partie, écrite dans la transaction du visa, lue par `TvaDeLaPeriode`.
5. Trou : remboursement de la détaxe au voyageur, opération de caisse à part (`paiements-et-avoirs.md`:66 ; jeton : `territoires-et-ventes-hors-de-france.md`:107). Proposition : `remboursements_detaxe` à etablissement/paiements, par `RembourserLaDetaxe`, visant le bordereau par (etablissement_id, bordereau_detaxe_id).
6. Trou : chantiers et situations (`hebergement-chantiers-location.md`:66, :67). Proposition : `chantiers` à etablissement/chantiers ; colonnes `factures.chantier_id`, `factures.numero_situation`, `lignes_facture.avancement_cumule` (L32).
7. Trou : hébergements et séjours (`hebergement-chantiers-location.md`:38, :54). Proposition : `hebergements` à etablissement/taxe-de-sejour, `sejours` à etablissement/sejours-en-cours (L31).
8. Trou : attestations d'assurance de la société et établissements couverts (`hebergement-chantiers-location.md`:92, `isolation-et-lectures.md`:39). Proposition : `attestations_assurance`, `attestations_assurance_etablissements` (niveau société) à etablissement/attestations-d-assurance.
9. Trou : trace d'une reprise des totaux de la nuit, pour le message de 30 jours (`vitesse-et-tables-de-totaux.md`:19). Proposition : `reprises_totaux` à etablissement/tableau-de-bord (L91), comme son point 24.
10. Trou : « Redéposer » n'est pas dans la liste des jetons (`demandes-repetees.md`:18 ne nomme que la retransmission) et les droits de E2 et E3 ne sont pas dits. Proposition, appliquée à E2 : un jeton, une ligne au journal d'audit, les droits de la relance (`facture-electronique.md`:119).
11. Trou : les `paths` de la partie attrapent les fichiers `FactureAchat*` de etablissement/factures-d-achat et les listeners d'avoir de etablissement/avoirs. Proposition : un motif plus étroit au découpage.
12. Question : un avoir total sur une facture à retenue de garantie (12 000,00 €, retenue 600,00 €, net 11 400,00 €) donnerait un restant dû de −600,00 €, faux trop-perçu. (a), appliquée en attendant et essayée : la part de l'avoir qui couvre la retenue l'éteint dans `retenue_creditee`, écrite par `ReporterReglement`, sous `factures_retenue_bornee` ; (b) : l'avoir ne porte que sur le net, la retenue restant due.
13. Question : recherche « contient » : `tables-de-la-base.md`:106 (index par trigrammes lu par une fonction) et :141 (politique du rôle des migrations limitée aux lignes de sa règle) ne tiennent pas ensemble. (a), appliquée et essayée : `factures_recherche_par_nom` `USING (true)`, la fonction filtrant elle-même l'établissement du contexte ; (b) : un quatrième rôle propriétaire de la seule recherche, contraire aux trois rôles de `tables-de-la-base.md`:160.
14. Question : preuves d'opération hors de l'établissement : ni « Ventes et achats » de l'espace de la société (`isolation-espace-de-la-societe.md`:41) ni celle d'un cabinet (`isolation-cabinets.md`:23) ne les nomment. (a), appliquée en attendant : aucune lecture hors de l'établissement ; (b) : les ajouter aux pièces de ces deux lectures (le cabinet par une fonction de la base).
15. Trou : valeurs de `totaux_ventes_taux_jour.nature` (biens, services, marge, oss, exonere, autoliquide, hors_champ), qu'aucune règle ne fixe. Proposition, appliquée : ces sept valeurs, à confirmer par declaration-de-tva et facture-electronique, qui les lisent.
16. Trou : noms des rôles (`piliqi_migrations`, `piliqi_app`, `piliqi_controle`), des réglages de la base et des fonctions communes (`garde_ajout_seul`, `garde_auteur_de_l_etablissement`, `jour_de_l_etablissement`, `sans_casse_ni_accents`). Proposition : commun/tables-de-la-base les fixe ; demandés dans `factures.noms.tsv`.
17. Trou : noms supposés des tables du cabinet que lisent les fonctions hors portée (case `factures` de `autorisations_cabinet`, état `actif` de `liens_cabinet`, `dossiers_cabinet.client_id`, rôles de `equipes_dossier`) et page de « Ventes et achats ». Proposition : leurs parties les nomment, avec leurs politiques du rôle des migrations.
18. Trou : ordre de création : `lettres_mission` (cabinet/mission, rang 56 de `donnees/tables-ordre.txt`) doit précéder `factures` (rang 26), dont `factures_lettre_mission_fk` la vise. Proposition : refaire `tables-ordre.txt` avec cette clé (ses dépendances le permettent).
19. Trou : valeur `soins_therapeutiques` du motif d'exonération (E21.4) et colonne de la case « Je vends moi-même ici » d'`affectations` (etablissement/equipe-de-l-etablissement), à nommer par leurs parties ; l'essai pose la case sur un squelette.
20. Trou : `CompterPiece` est au registre avec la signature « compte une pièce reçue (place des documents) » ; cette partie l'appelle pour une pièce du jour de `totaux_pieces_jour` (`vitesse-et-tables-de-totaux.md`:37). Proposition : etablissement/factures-d-achat corrige la signature, la place des documents restant à `compte_dans_la_place`.
