---
paths:
  - "app/Filament/App/**/*{Facture,ModeleRepete,BonDeLivraison,Preuve,Detaxe,Bordereau,Regularisation,NatureOperation,CategorieOperation,TransportPar,SequenceDocument,IdentiteDeLaSociete,Transmission}*"
  - "tests/Browser/**/*{Facture,ModeleRepete,BonDeLivraison,Preuve,Detaxe,Bordereau,Regularisation,NatureOperation,CategorieOperation,TransportPar,SequenceDocument,IdentiteDeLaSociete,Transmission}*"
  - "resources/views/**/*facture*"
---

# Factures · etablissement · écrans et boutons

Annexe de `factures.md` (section 3). Avec `factures.ecrans-2.md`, elle décrit les 47 écrans de la partie, leurs 159 pages (chemins sous `maquette-et-cahier/`, de la forme `<dossier>/<code>-<état>.html`, images `-clair-1280`, `-clair-390`, `-sombre-1280`, `-sombre-390` en `.webp`), qui les voit, leurs états et chacun de leurs boutons : ici les écrans en bref (venus du fichier principal), les droits et les familles de boutons, dans `factures.ecrans-2.md` chaque écran, ses boutons, ses écarts de la maquette et les tests en navigateur.

Compte des boutons : 607, soit les 571 du relevé de la maquette (`donnees/parties/etablissement/factures.ecrans.json`) et 36 trouvés en relisant chaque page (marqués d'un astérisque : boutons des fenêtres d'envoi, « Réimprimer », « Créer le modèle », « Rembourser », « Noter une preuve »…). Parmi eux, 53 viennent de pages d'autres parties montrées dans un écran d'ici (E12.6, N23.3, N7.3) : chacun est nommé dans son écran et décrit dans sa partie. Les 554 autres renvoient chacun à une famille ci-dessous, qui dit ce qu'il fait, le droit qu'il demande, ce qu'il écrit (table et partie dont l'action écrit), son jeton de demande répétée (`demandes-repetees.md`:14–18 et :33) et sa ligne au journal d'audit de la société (`emails-audit-fichiers.md`:38 et :48 ; `demandes-repetees.md`:15, :31, :33) ; pour les tables de la partie, les colonnes écrites (`cahier/2-base-de-donnees/`). « ×n » : le même bouton relevé n fois dans l'écran, dans des états différents. « (fenêtre) » : dans une fenêtre.

Droits (référentiel `cahier/2-base-de-donnees/referentiel_autorisations_etablissement.md`, `comptes-et-equipe.md`:32–38 et :53–55) : « voir » `facture.view` (un vendeur ne voit que ses factures sans `facture.view_toutes`, `tableau-de-bord.md`:14) ; « vente » `facture.create` et `facture.emettre`, autorisations de vente, du propriétaire seulement là où « Je vends moi-même ici » est cochée, d'un administrateur ou d'un observateur seulement si elles lui sont cochées ; « envoyer » `facture.envoyer` ; « justifier » `facture.justifier`. Un geste qui ne change que l'affichage n'appelle jamais le serveur ; tout geste qui écrit relit sa cible par son uuid dans l'établissement actif, la refuse comme absente hors de lui, et rend toute erreur métier en alerte claire.

## Écrans de la partie en bref

### Liste des factures (E6.2, E9.3, F6.12, N26.20, N7.5 ; E26.5 au téléphone)

- Factures et tickets de l'établissement, par pages de 10, 25, 50 ou 100, chaque tri, filtre (Statut, Période, Vendeur, Nature) et la recherche par numéro servis par un index, ceux d'un vendeur limité à ses factures aussi (sept index `factures_vendeur_tri_*`, `factures.donnees.md`) ; un numéro d'un autre établissement donne « Aucun document ne porte ce numéro. » (`isolation-et-lectures.md`). Une ligne se désigne par son uuid.
- Tuiles : « Ventes » (mois en cours, net des avoirs, sans brouillon) lue dans `totaux_ventes_jour` ; « À émettre » sur l'index partiel des brouillons (`factures_brouillons_idx`) ; « À encaisser » et « En retard » lues dans `totaux_a_encaisser` de etablissement/paiements (`vitesse-et-tables-de-totaux.md`:34), le retard calculé à la lecture. Pour un vendeur sans « voir celles de toute l'équipe », ses seuls chiffres.
- Établissement fermé, société en lecture seule ou compte sans la vente : la liste se lit, sans « Nouvelle facture » (E6.2, N7.5). Puces « Transformé », « Chèque impayé », colonne « Transmission » quand la société émet par la plateforme.

### Créer Facture (E4.4 et ses variantes de `factures.ecrans-2.md`)

- Un seul formulaire, qui varie avec l'activité, le client et le territoire : client cherché ou créé (fenêtre rapide E4.4), adresses de livraison et de facturation, référence du client, champs d'une entité publique, natures d'opération et mentions, pays ou territoire, lignes de produits, de services, de débours (sans TVA ni remise) et exonérées (motif), remise sur le total, acomptes à déduire, nuitées (fenêtre « Séjour » de etablissement/hebergement), situation de chantier, « Sur place » ou « À emporter », vente sans fiche nominative. Les lignes changent à l'écran sans appel au serveur ; rien ne s'écrit avant « Créer ».
- Le circuit que prendra la facture se lit du client choisi (E9.5) ; une société obligée mais non connectée à la plateforme émet après l'alerte de la règle.
- « Créer » enregistre le brouillon (`CreerFactureAction`) : ni numéro, ni montant de ligne, ni total, ni compte ; ses lignes ne gardent que la saisie, et les totaux montrés pendant la saisie sont un aperçu de l'écran, jamais enregistré. Le brouillon n'est calculé qu'une fois, à son émission (`documents-de-vente.md`:25, :121), par « Émettre » ou « Émettre et encaisser » (`ViewFacture`), boutons que la maquette ne dessine pas : écart à E4.10 de `factures.ecrans-2.md`.

### Autres écrans et tâche des modèles

- Fiche (E6.3 et ses variantes de `factures.ecrans-2.md`) : en-tête, lignes, paiements, envois, circuit et état de transmission, acomptes déduits, garantie légale ; chaque geste montré selon le droit (sans `avoir.creer`, pas d'« Avoir », F6.10).
- Transformer en facture (N6.1) : seul le client se saisit ; refus du ticket dû, déjà transformé, repris par un avoir, avec bordereau, client sans adresse.
- Modèles répétés (N6.13, N6.14, N26.5) et « À émettre » (N6.15) ; bon de livraison (N7.12, N7.13) imprimé sans appel au serveur ; preuves (N7.4), détaxe (N7.6), régularisation (N7.7) ; transmission (E9.3, C9.1, N9.7).
- La tâche de préparation des modèles (toutes les heures, `documents-de-vente.md`:119) écrit chaque brouillon par `CreerFactureAction`, dans le contexte de chaque établissement, filtrée par lui.

## Familles de boutons

| Code | Bouton | Ce qu’il fait | Droit | Enregistrement | Jeton | Audit | Nombre |
|---|---|---|---|---|---|---|---|
| G1 | Factures (fil d'Ariane) | Mène à la liste E6.2 (E9.3 quand la société émet par la plateforme : colonne « Transmission »). | voir | aucun | — | — | 37 |
| G2 | Nouvelle facture | Mène au formulaire « Créer Facture » (E6.9, E4.10, E9.5 : un seul formulaire). Absent en lecture seule et sans les autorisations de vente. | vente | aucun | — | — | 4 |
| G3 | Voir <n°>, ligne de la liste, n° du document d'origine | Mène à la fiche (E6.3 ticket, E9.3 facture), lue par son uuid ; une ligne d'un autre établissement rend la page 404 commune. La cible « Aperçu de l'e-mail » de N7.5 est un écart de la maquette (`factures.ecrans-2.md`, N7.5) : le code ouvre la fiche (`ecrans.md:35`). | voir | aucun | — | — | 7 |
| G4 | Voir le brouillon | Rouvre le brouillon dans « Créer Facture » ; sans « vente », il se lit sans se modifier. | voir | aucun | — | — | 6 |
| G5 | Modèles répétés | Mène à N6.13 (N26.5 au téléphone). | vente | aucun | — | — | 5 |
| G6 | À émettre (1) | Mène à N6.15 « À émettre ». | voir | aucun | — | — | 1 |
| L1 | Tuiles Ventes, À émettre, À encaisser, En retard | Filtrent la liste. Chiffres : Ventes depuis `totaux_ventes_jour` (vitesse-et-tables-de-totaux.md:22), À émettre sur l'index partiel des brouillons, À encaisser et En retard depuis `totaux_a_encaisser` de etablissement/paiements (lecture permise : vitesse-et-tables-de-totaux.md:34) ; un vendeur sans `facture.view_toutes` ne compte que les siennes ; un brouillon n'est jamais une vente (documents-de-vente.md:26). | voir | aucun | — | — | 26 |
| L2 | Onglets Tout, Factures, Tickets | Filtrent par nature, sur un index. | voir | aucun | — | — | 22 |
| L3 | En-têtes triables (Numéro, Client, Statut, TTC, Reste dû, Échéance, Créée par, Transmission) | Trient la liste sur un index (etablissement_id, colonne). | voir | aucun | — | — | 43 |
| L4 | Colonnes | Montre ou cache des colonnes, sans appel au serveur. | voir | aucun | — | — | 6 |
| L5 | Pages (1, 2, 35, Suivant) | Page suivante sur l'index, 10, 25, 50 ou 100 lignes. | voir | aucun | — | — | 10 |
| D1 | (sans libellé) | Voile (`div.scrim`) qui ferme le menu au téléphone, de l'enveloppe commune (commun/ecrans-et-gestes) : geste d'affichage, sans appel au serveur, relevé une fois par écran. | — | aucun | — | — | 40 |
| D2 | i, En savoir plus : … | Ouvre la bulle d'aide sur place, sans appel au serveur. | — | aucun | — | — | 3 |
| D3 | Sélectionnez une option | Liste du formulaire (nature, taux, motif, mode), sur place. | — | aucun | — | — | 5 |
| D4 | Annuler (formulaire) | Revient à la liste sans rien écrire ; un brouillon reste tel quel. | — | aucun | — | — | 15 |
| D5 | Annuler, Fermer (fenêtre) | Ferme la fenêtre sans rien écrire, sans appel au serveur. | — | aucun | — | — | 31 |
| D6 | Imprimer un bon de livraison | Ouvre N7.12 ; absent sans bien (documents-de-vente.md:130). | voir | aucun | — | — | 1 |
| D7 | Imprimer (bon de livraison) | Imprime par le navigateur, sans appel au serveur ; quantité au-delà de celle du document refusée à l'écran ; rien ne se garde. | voir | aucun | — | — | 2 |
| D8 | Télécharger le PDF | Aperçu F12.9 puis PDF A4 « Page x sur y » ; « Duplicata » à la réimpression ; à Saint-Martin, « Copie » sur le PDF envoyé par e-mail (documents-de-vente.md:101). | voir | lecture du fichier du stockage objet | — | — | 31 |
| D9 | Réimprimer (ticket) | Réimprime le ticket avec « Duplicata » (caisse-et-clotures.md:102) ; la trace se garde par l'action de etablissement/caisse-securisee (`traces_evenements`). | voir | `traces_evenements` (etablissement/caisse-securisee) | — | — | 1 |
| D10 | Aperçu (fenêtre d'envoi) | Montre l'e-mail tel qu'il partira (N7.3), sans rien écrire. | envoyer | aucun | — | — | 2 |
| C1 | Chercher un client | Ouvre le sélecteur de etablissement/clients (clients identifiés de l'établissement, sur leur index) ; rien ne s'écrit. | vente | aucun | — | — | 13 |
| C2 | Créer, Nouveau client (dans le sélecteur) | Mène à la création d'un client (E4.2) ou à la fenêtre rapide E4.4 : `clients` écrit par l'action de etablissement/clients, puis retour au formulaire. | `client.create` | `clients` (etablissement/clients) | — | — | 6 |
| C3 | Nom d'un client proposé | Choisit ce client ; relu par son uuid dans l'établissement à l'émission. | vente | aucun | — | — | 16 |
| C4 | Ajouter un produit, Ajouter un service | Ouvre le sélecteur de etablissement/produits ou services et ajoute la ligne à l'écran. | vente | aucun avant « Créer » | — | — | 28 |
| C5 | Ajouter un débours, Déplacer, Supprimer (ligne), Vente sans fiche nominative | Changent les lignes ou le client à l'écran, sans appel au serveur. | vente | aucun avant « Créer » | — | — | 4 |
| C6 | Ajouter une nuitée | Ouvre la fenêtre « Séjour » N8.2 de etablissement/caisse ; ses lignes s'ajoutent au formulaire. | vente | aucun avant « Créer » | — | — | 1 |
| W1 | Créer (formulaire « Créer Facture ») | Enregistre le brouillon, sans numéro, ni montant de ligne, ni total, ni compte des factures (documents-de-vente.md:25, :121 ; `CreerFactureAction`) : il n'est calculé qu'à son émission (fichier principal, section 3 ; « Émettre » non dessiné : écart à E4.10 de `factures.ecrans-2.md`). | `facture.create` | `factures` (client_id, type_client, nature_operation, livraison_*, date_operation_debut, date_operation_fin, conditions_paiement, notes, cree_par, cree_par_nom, statut « brouillon », numero nul) et `lignes_facture`, saisie seule (produit_id ou service_id, nature, quantite, prix_unitaire_ttc, taux_tva, remise_pourcentage, motif_exoneration, reference_piece_debours, ordre ; montant_ht, montant_tva, montant_ttc et chiffre_affaires_ht vides jusqu'à l'émission, `lignes_facture_montants_ensemble`) | — | — | 17 |
| W2 | Créer & Ajouter un autre | Comme W1, puis rouvre un formulaire vide. | `facture.create` | comme W1 | — | — | 16 |
| T1 | Transformer en facture | Sur la fiche du ticket, ouvre N6.1 ; dans N6.1, émet dans une transaction l'avoir d'annulation total (action de etablissement/avoirs) et la facture payée par son crédit (documents-de-vente.md:123–127). | `avoir.creer` et vente | `avoirs` (etablissement/avoirs), puis comme l'émission | transformation | oui | 3 |
| M1 | Nouveau modèle, Créer le modèle | Ouvre N6.14 vide ; « Créer le modèle » écrit le modèle et ses lignes ; prix fixé ou remise refusé sans `vente.remises_et_prix` ; « Modifier » (sans image : écart à N6.14 de `factures.ecrans-2.md`), même formulaire. | vente | `modeles_repetes`, `lignes_modele_repete` (proposées : section 9, point 1) | oui | oui (demandes-repetees.md:33) | 3 |
| M2 | Suspendre, Reprendre, Arrêter | Change l'état du modèle relu ; « Arrêter » demande confirmation ; jamais supprimé. | vente | état du modèle | oui | oui (demandes-repetees.md:33) | 3 |
| M3 | Émettre la sélection | Émet chaque brouillon coché (émission du fichier principal), chacun avec son jeton ; un prix fixé sans `vente.remises_et_prix` est refusé et la liste le dit. | vente | comme l'émission, par brouillon | émission, un par brouillon | oui | 1 |
| P1 | Noter une preuve, Noter | Note une preuve (type de la liste fermée, référence, date au plus tard le jour, « Établie par », pièce facultative) ; date future et preuve déjà notée refusées ; change l'état de preuve dans la même transaction. | `facture.justifier` | `preuves_operation` (facture_id, type, reference, date_document, emetteur, note_par, note_par_nom) et `etats_preuve_facture` (proposée : section 9, point 2) ; pièce : `pieces_preuve_operation` (proposée : point 3) | oui | — | 3 |
| P2 | Annuler la preuve | Annulation tracée, motif obligatoire, en ajout seul. | `facture.justifier` | `annulations_preuve_operation` (preuve_operation_id, motif, annulee_par, annulee_par_nom) | oui | — | 1 |
| P3 | Télécharger le modèle de déclaration, Télécharger (PDF) | Télécharge le modèle de déclaration de l'acquéreur (français, anglais) ou la facture avec les pièces de ses preuves. | voir | aucun | — | — | 2 |
| X1 | Noter le bordereau | Note le n° (unique dans l'établissement) et les autres tickets payés des trois jours ; TTC total figé ; 100 € ou moins avertit. | `facture.justifier` | `bordereaux_detaxe` (numero, total_ttc, premier_ticket_le, dernier_ticket_le, visa_au_plus_tard_le, note_par, note_par_nom) et `tickets_bordereau_detaxe` (bordereau_detaxe_id, facture_id), une ligne par ticket ; pièce : `pieces_bordereau_detaxe` (proposée : section 9, point 3) | oui | — | 1 |
| X2 | Noter le visa | Note la date du visa, une fois par bordereau, dans ses bornes ; la régularisation de TVA suit dans la même transaction (`regularisations_detaxe`, proposée : section 9, point 4). | `facture.justifier` | `visas_detaxe` (bordereau_detaxe_id, date_visa, note_par, note_par_nom) | oui | oui (demandes-repetees.md:15) | 1 |
| X3 | Noter l'annulation, Noter (annulation du bordereau) | Note l'annulation (date, auteur, n° du nouveau bordereau), en ajout seul. | `facture.justifier` | `annulations_bordereau_detaxe` (bordereau_detaxe_id, date_annulation, numero_nouveau_bordereau, annulee_par, annulee_par_nom) | oui | — | 3 |
| X4 | Rembourser la détaxe, Rembourser | Rend au voyageur la TVA du bordereau, dans un mode, par qui encaisse dans la caisse. | `paiement.creer` | `remboursements_detaxe` (proposée à etablissement/paiements : section 9, point 5), par `RembourserLaDetaxe` | oui | oui (demandes-repetees.md:15) | 2 |
| Y1 | Régulariser la vente | Ouvre N7.7 au 150e jour sans preuve de sortie. | vente et `avoir.creer` | aucun | — | — | 1 |
| Y2 | Émettre l'avoir et la facture | Émet l'avoir sans retour en stock (etablissement/avoirs) et la facture à la TVA française au même TTC, ou TVA en plus ; une preuve notée entre-temps : rien n'est émis. | vente et `avoir.creer` | `avoirs` (etablissement/avoirs), puis comme l'émission | un par émission | oui | 1 |
| R1 | Encaisser | Ouvre la fenêtre « Encaisser » de etablissement/paiements (plafond des espèces, titres-restaurant, date reçue ; refus sept jours après un devis signé hors de l'établissement). | `paiement.creer` | `paiements` (etablissement/paiements) | paiement | oui | 22 |
| R2 | Contre-passer | Ouvre la contre-passation de etablissement/paiements ; d'un paiement en ligne d'un compte débranché, celle de etablissement/paiement-en-ligne (N23.13, motif unique). | `paiement.contre_passer` | par leur partie | contre-passation | oui | 17 |
| R3 | Envoyer par e-mail, Envoyer, Relancer | Ouvre la fenêtre d'envoi ou de relance de etablissement/relances (case « Joindre le lien de paiement en ligne ») ; refusé pour un client qui préfère le papier. | `facture.envoyer` | `envois_documents` (etablissement/relances) | envoi | — | 38 |
| R4 | Voir le message envoyé | Montre ce que garde l'envoi (N7.3, E23.2). | voir | aucun | — | — | 7 |
| R5 | Avoir | Mène à « Nouvel avoir » E6.10 de etablissement/avoirs ; caché sans l'autorisation (F6.10). | `avoir.creer` | par etablissement/avoirs | avoir | oui | 22 |
| R6 | Noter le remboursement, Rembourser (trop-perçu) | Mène au remboursement E23.8 de etablissement/avoirs. | `avoir.creer` | par etablissement/avoirs | remboursement | oui | 2 |
| K1 | Lien de paiement | Ouvre la fenêtre du lien de etablissement/lien-de-paiement ; montré seulement avec la fonction « Paiement par lien » (garde commune). | `paiement.creer` | aucun | — | — | 2 |
| K2 | Créer le lien, Nouveau lien, Créer un nouveau lien | Crée le lien ; refus si le compte Stripe n'est pas branché ou la facture soldée. | `paiement.creer` | `liens_paiement` (etablissement/lien-de-paiement) | oui | oui (demandes-repetees.md:31) | 4 |
| K3 | Retirer le lien | Retire le lien (N23.1). | `paiement.creer` | `liens_paiement` | oui | oui (demandes-repetees.md:31) | 1 |
| K4 | Copier le lien | Copie l'adresse dans le presse-papiers, sans appel au serveur. | `paiement.creer` | aucun | — | — | 1 |
| K5 | Payer … en ligne (e-mail) | Dans l'e-mail du client : mène à la page publique N23.3 de etablissement/lien-de-paiement. | le client, par le lien secret | aucun ici | — | — | 1 |
| H1 | Signaler un départ sans paiement | Prépare l'avis au maire (etablissement/taxe-de-sejour, `hebergement-chantiers-location.md`:49) ; unique par séjour. | vente | par etablissement/taxe-de-sejour | unicité | — | 1 |
| H2 | Encaisser la retenue | Mène à N8.6 de etablissement/retenues-a-encaisser. | `paiement.creer` | par sa partie | paiement | oui | 1 |
| E1 | Relancer la transmission | Relance une transmission « Non transmise : incident technique ». | propriétaire, administrateur « suivre la plateforme agréée » | par societe/facture-electronique | unicité de sa référence de dépôt (`demandes-repetees.md:18`) | — | 1 |
| E2 | Redéposer, Redéposer sous le même numéro | Après « Refusée par la conversion » : corrige le code de routage seul, double authentification ; code vide refusé. | comme E1 (proposition de la section 9, point 10) | `transmissions_pdp` (societe/facture-electronique), par `Redeposer` | oui (proposition, point 10) | oui (proposition, point 10) | 4 |
| E3 | Retransmettre | Après un refus ROUTAGE_ERR, la même facture repart sans changement. | comme E1 | `transmissions_pdp` | oui | oui (emails-audit-fichiers.md:48) | 3 |
| E4 | Annuler et refaire | Après 213 ou 210 : avoir interne jamais transmis (etablissement/avoirs), puis nouvelle facture reprise de l'ancienne, émise, non comptée (abonnements-formules.md:39). | vente et `avoir.creer` | `avoirs`, puis comme l'émission | avoir, puis émission | oui | 3 |

Chaque écran, ses boutons et ses écarts de la maquette : `factures.ecrans-2.md`.
