---
paths:
  - "app/Domain/Facturation/**/*{Facture,ModeleRepete,BonDeLivraison,Preuve,Detaxe,Bordereau,Regularisation,NatureOperation,CategorieOperation,TransportPar,SequenceDocument,IdentiteDeLaSociete,Transmission}*"
  - "app/Filament/App/**/*{Facture,ModeleRepete,BonDeLivraison,Preuve,Detaxe,Bordereau,Regularisation,NatureOperation,CategorieOperation,TransportPar,SequenceDocument,IdentiteDeLaSociete,Transmission}*"
  - "app/Policies/*{Facture,ModeleRepete,BonDeLivraison,Preuve,Detaxe,Bordereau,Regularisation,NatureOperation,CategorieOperation,TransportPar,SequenceDocument,IdentiteDeLaSociete,Transmission}*"
  - "tests/**/*{Facture,ModeleRepete,BonDeLivraison,Preuve,Detaxe,Bordereau,Regularisation,NatureOperation,CategorieOperation,TransportPar,SequenceDocument,IdentiteDeLaSociete,Transmission}*"
  - "resources/views/**/*facture*"
  - "database/migrations/*_create_annulations_bordereau_detaxe_table.php"
  - "database/migrations/*_create_annulations_preuve_operation_table.php"
  - "database/migrations/*_create_bordereaux_detaxe_table.php"
  - "database/migrations/*_create_factures_table.php"
  - "database/migrations/*_create_lignes_facture_table.php"
  - "database/migrations/*_create_preuves_operation_table.php"
  - "database/migrations/*_create_sequences_documents_table.php"
  - "database/migrations/*_create_visas_detaxe_table.php"
  - "database/migrations/*_create_totaux_ventes_jour_table.php"
  - "database/migrations/*_create_totaux_ventes_taux_jour_table.php"
  - "database/migrations/*_create_totaux_produits_jour_table.php"
  - "database/migrations/*_create_totaux_clients_jour_table.php"
---

# Factures · etablissement · écrans et boutons

Annexe de `factures.md` (section 3). Elle décrit les 47 écrans de la partie, leurs 159 pages (chemins sous `maquette-et-cahier/`, de la forme `<dossier>/<code>-<état>.html`, images `-clair-1280`, `-clair-390`, `-sombre-1280`, `-sombre-390` en `.webp`), qui les voit, leurs états et chacun de leurs boutons.

Compte des boutons : 607, soit les 571 du relevé de la maquette (`donnees/parties/etablissement/factures.ecrans.json`) et 36 trouvés en relisant chaque page (marqués d'un astérisque : boutons des fenêtres d'envoi, « Réimprimer », « Créer le modèle », « Rembourser », « Noter une preuve »…). Parmi eux, 53 viennent de pages d'autres parties montrées dans un écran d'ici (E12.6, N23.3, N7.3) : chacun est nommé dans son écran et décrit dans sa partie. Les 554 autres renvoient chacun à une famille ci-dessous, qui dit ce qu'il fait, le droit qu'il demande, ce qu'il écrit (table et partie dont l'action écrit), son jeton de demande répétée (`demandes-repetees.md`:14–18 et :33) et sa ligne au journal d'audit de la société (`emails-audit-fichiers.md`:38 et :48 ; `demandes-repetees.md`:15, :31, :33) ; pour les tables de la partie, les colonnes écrites (`cahier/2-base-de-donnees/`). « ×n » : le même bouton relevé n fois dans l'écran, dans des états différents. « (fenêtre) » : dans une fenêtre.

Droits (référentiel `cahier/2-base-de-donnees/referentiel_autorisations_etablissement.md`, `comptes-et-equipe.md`:32–38 et :53–55) : « voir » `facture.view` (un vendeur ne voit que ses factures sans `facture.view_toutes`, `tableau-de-bord.md`:14) ; « vente » `facture.create` et `facture.emettre`, autorisations de vente, du propriétaire seulement là où « Je vends moi-même ici » est cochée, d'un administrateur ou d'un observateur seulement si elles lui sont cochées ; « envoyer » `facture.envoyer` ; « justifier » `facture.justifier`. Un geste qui ne change que l'affichage n'appelle jamais le serveur ; tout geste qui écrit relit sa cible par son uuid dans l'établissement actif, la refuse comme absente hors de lui, et rend toute erreur métier en alerte claire.

## Familles de boutons

| Code | Bouton | Ce qu’il fait | Droit | Enregistrement | Jeton | Audit | Nombre |
|---|---|---|---|---|---|---|---|
| G1 | Factures (fil d'Ariane) | Mène à la liste E6.2 (E9.3 quand la société émet par la plateforme : colonne « Transmission »). | voir | aucun | — | — | 37 |
| G2 | Nouvelle facture | Mène au formulaire « Créer Facture » (E6.9, E4.10, E9.5 : un seul formulaire). Absent en lecture seule et sans les autorisations de vente. | vente | aucun | — | — | 4 |
| G3 | Voir <n°>, ligne de la liste, n° du document d'origine | Mène à la fiche (E6.3 ticket, E9.3 facture), lue par son uuid ; une ligne d'un autre établissement rend la page 404 commune. La cible « Aperçu de l'e-mail » de N7.5 est une erreur de la maquette : le code ouvre la fiche. | voir | aucun | — | — | 7 |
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
| C6 | Ajouter une nuitée | Ouvre la fenêtre « Séjour » N8.2 de etablissement/hebergement ; ses lignes s'ajoutent au formulaire. | vente | aucun avant « Créer » | — | — | 1 |
| W1 | Créer (formulaire « Créer Facture ») | Enregistre le brouillon, sans numéro (documents-de-vente.md:25, :121 ; `CreerFactureAction`) : ni total, ni compte des factures. L'émission se fait sur le brouillon (fichier principal, section 3 ; boutons non dessinés : section 9). | `facture.create` | `factures` (client_id, type_client, nature_operation, livraison_*, date_operation_debut, date_operation_fin, conditions_paiement, notes, cree_par, cree_par_nom, statut « brouillon », numero nul) et `lignes_facture` (produit_id ou service_id, nature, description, quantite, prix_unitaire_ht, prix_unitaire_ttc, taux_tva, remise_pourcentage, ordre) | — | — | 17 |
| W2 | Créer & Ajouter un autre | Comme W1, puis rouvre un formulaire vide. | `facture.create` | comme W1 | — | — | 16 |
| T1 | Transformer en facture | Sur la fiche du ticket, ouvre N6.1 ; dans N6.1, émet dans une transaction l'avoir d'annulation total (action de etablissement/avoirs) et la facture payée par son crédit (documents-de-vente.md:123–127). | `avoir.creer` et vente | `avoirs` (etablissement/avoirs), puis comme l'émission | transformation | oui | 3 |
| M1 | Nouveau modèle, Créer le modèle | Ouvre N6.14 vide ; « Créer le modèle » écrit le modèle et ses lignes ; prix fixé ou remise refusé sans `vente.remises_et_prix` ; « Modifier » (sans image : section 9, point 4), même formulaire. | vente | tables du modèle répété (sans nom : section 9) | oui | oui (demandes-repetees.md:33) | 3 |
| M2 | Suspendre, Reprendre, Arrêter | Change l'état du modèle relu ; « Arrêter » demande confirmation ; jamais supprimé. | vente | état du modèle | oui | oui (demandes-repetees.md:33) | 3 |
| M3 | Émettre la sélection | Émet chaque brouillon coché (émission du fichier principal), chacun avec son jeton ; un prix fixé sans `vente.remises_et_prix` est refusé et la liste le dit. | vente | comme l'émission, par brouillon | émission, un par brouillon | oui | 1 |
| P1 | Noter une preuve, Noter | Note une preuve (type de la liste fermée, référence, date au plus tard le jour, « Établie par », pièce facultative) ; date future et preuve déjà notée refusées ; change l'état de preuve dans la même transaction. | `facture.justifier` | `preuves_operation` (facture_id, type, reference, date_document, emetteur, note_par, note_par_nom) et l'état de preuve (section 9) | oui | — | 3 |
| P2 | Annuler la preuve | Annulation tracée, motif obligatoire, en ajout seul. | `facture.justifier` | `annulations_preuve_operation` (preuve_operation_id, motif, annulee_par, annulee_par_nom) | oui | — | 1 |
| P3 | Télécharger le modèle de déclaration, Télécharger (PDF) | Télécharge le modèle de déclaration de l'acquéreur (français, anglais) ou la facture avec les pièces de ses preuves. | voir | aucun | — | — | 2 |
| X1 | Noter le bordereau | Note le n° (unique dans l'établissement) et les autres tickets payés des trois jours ; TTC total figé ; 100 € ou moins avertit. | `facture.justifier` | `bordereaux_detaxe` (facture_id, numero, note_par, note_par_nom ; tickets couverts et TTC figé : section 9) | oui | — | 1 |
| X2 | Noter le visa | Note la date du visa, une fois par bordereau, dans ses bornes ; la régularisation de TVA suit. | `facture.justifier` | `visas_detaxe` (bordereau_detaxe_id, date_visa, note_par, note_par_nom) | oui | oui (demandes-repetees.md:15) | 1 |
| X3 | Noter l'annulation, Noter (annulation du bordereau) | Note l'annulation (date, auteur, n° du nouveau bordereau), en ajout seul. | `facture.justifier` | `annulations_bordereau_detaxe` (bordereau_detaxe_id, date_annulation, numero_nouveau_bordereau, note_par, note_par_nom) | oui | — | 3 |
| X4 | Rembourser la détaxe, Rembourser | Rend au voyageur la TVA du bordereau, dans un mode, par qui encaisse dans la caisse. | `paiement.creer` | remboursement par l'action de etablissement/paiements (section 9) | oui | oui (demandes-repetees.md:15) | 2 |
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
| H1 | Signaler un départ sans paiement | Prépare l'avis au maire (etablissement/hebergement) ; unique par séjour. | vente | par etablissement/hebergement | unicité | — | 1 |
| H2 | Encaisser la retenue | Mène à N8.6 de etablissement/retenues-a-encaisser. | `paiement.creer` | par sa partie | paiement | oui | 1 |
| E1 | Relancer la transmission | Relance une transmission « Non transmise : incident technique ». | propriétaire, administrateur « suivre la plateforme agréée » | par societe/facture-electronique | unicité de sa référence de dépôt (`demandes-repetees.md:18`) | — | 1 |
| E2 | Redéposer, Redéposer sous le même numéro | Après « Refusée par la conversion » : corrige le code de routage seul, double authentification ; code vide refusé. | comme E1 | `transmissions_pdp` (societe/facture-electronique) | section 9 | section 9 | 4 |
| E3 | Retransmettre | Après un refus ROUTAGE_ERR, la même facture repart sans changement. | comme E1 | `transmissions_pdp` | oui | oui (emails-audit-fichiers.md:48) | 3 |
| E4 | Annuler et refaire | Après 213 ou 210 : avoir interne jamais transmis (etablissement/avoirs), puis nouvelle facture reprise de l'ancienne, émise, non comptée (abonnements-formules.md:39). | vente et `avoir.creer` | `avoirs`, puis comme l'émission | avoir, puis émission | oui | 3 |

## Écrans

Établissement d'un cabinet (`cabinets.md:100`) : N6.13, N6.14, N26.5, T1, X1 à X4, E8.3, N7.12, N7.13 et le filtre Vendeur absents, routes en 404 ; « À émettre » (N6.15) y garde les brouillons saisis à la main (`documents-de-vente.md:121`).

### C8.2 · Créer Facture : taux réduit des travaux sans certification (moins de 1 000 € TTC, travaux d’urgence)

- Vu par : vente. Pages (2) : facture-moins-de-1000-euros, facture-travaux-d-urgence.
- Boutons (10) : D1 ; C4 : Ajouter un produit, Ajouter un service ; C1 : Chercher un client ; W1 : Créer ; W2 : Créer & Ajouter un autre ; C3 : nom d’un client proposé ×2 ; D4 : Annuler ; G1 : Factures.

### C9.1 · Fiche d’une facture rejetée (213) ou refusée (210) : « Annuler et refaire », fenêtre avec code de double authentification

- Vu par : voir. Pages (3) : annuler-et-refaire-fenetre, facture-refusee-annuler-et-refaire, facture-rejetee-annuler-et-refaire.
- Boutons (14) : D1 ; E4 : Annuler et refaire, Annuler et refaire (fenêtre) ; R1 : Encaisser ×2 ; R3 : Envoyer par e-mail ×2 ; D8 : Télécharger le PDF ×2 ; R5 : Avoir ; R2 : Contre-passer ; G1 : Factures ; D5 : Annuler (fenêtre), Fermer (fenêtre).

### E12.6 · Facture d’un établissement « Objets d’occasion » : avertissement à 10 000 €, mode « Reprise », reprise déjà utilisée

- Vu par : vente. Pages (3) : facture-dix-mille, facture-reprise-deja-utilisee, facture-reprise.
- Boutons (45) : W1 : Créer ×2 ; R1 : Encaisser ×2 ; D3 : Sélectionnez une option ; D4 : Annuler ; R5 : Avoir ; W2 : Créer & Ajouter un autre ; R3 : Envoyer par e-mail ; G1 : Factures ; D8 : Télécharger le PDF* ; D5 : Fermer* (fenêtre) ; pages d’une autre partie (33) : (sans libellé), Ajouter un mode de paiement, Ajouter un produit, Ajouter un service, Chercher un client, Client comptoir, Déplacer, En savoir plus : TVA %, Encaisser, Proposer la détaxe, Retour d’un ticket, Supprimer, Abandonner la vente, Nouveau client, Ajouter le lot, Ajouter le lot, En savoir plus : le lot d’occasion, Factures d’achat, Annuler, Créer, ACH-MTR-2027-000095, Fixer le prix de vente, Produits, Voir la ligne du livre MTR-086, En attente7, En savoir plus : aujourd’hui, En savoir plus : le chiffre d’affaires, Pour information3, Tout11, Urgent1, Voir les chiffres, Déconnexion, Voir, décrits dans etablissement/caisse, etablissement/factures-d-achat, etablissement/produits, commun/a-faire.

### E21.4 · Créer Facture : soins sans fiche nominative

- Vu par : vente. Pages (1) : creer-facture-soins-sans-fiche-nominative.
- Boutons (8) : D1 ; C4 : Ajouter un produit, Ajouter un service ; W2 : Créer & Ajouter un autre ; C5 : Vente sans fiche nominative ; D4 : Annuler ; W1 : Créer ; G1 : Factures.

### E23.1 · Fiche d’une facture et son paiement en ligne : lien créé, nouveau lien, refus (compte non branché, facture soldée), paiement en attente, reçu, contesté, trop-perçu, remboursement à noter, messages envoyés

- Vu par : voir. Pages (13) : fiche-facture-trop-percu, message-envoye-payer-en-ligne, message-envoye-recu-de-paiement, message-envoye-recu-paiement-en-ligne, fiche-facture-contestation, fiche-facture-fenetre-lien-cree, fiche-facture-fenetre-nouveau-lien, fiche-facture-lien-devis-signe-hors-etablissement, fiche-facture-paiement-en-attente, fiche-facture-paiement-en-ligne-recu, fiche-facture-remboursement-a-noter, lien-de-paiement-refus-compte-non-branche, lien-de-paiement-refus-rien-a-payer.
- Boutons (23) : D1 ; R1 : Encaisser ×2 ; R3 : Envoyer par e-mail ×2, Envoyer par e-mail (fenêtre) ; K1 : Lien de paiement ; K2 : Nouveau lien, Créer un nouveau lien (fenêtre), Créer le lien (fenêtre) ; D8 : Télécharger le PDF ×2 ; R4 : Voir le message envoyé ×2 ; R5 : Avoir ; R2 : Contre-passer ; G1 : Factures ; R6 : Noter le remboursement, Rembourser* ; K3 : Retirer le lien ; D5 : Annuler (fenêtre), Fermer (fenêtre) ; K4 : Copier le lien (fenêtre).

### E23.2 · E-mail d’une facture avec « Payer en ligne », vu par le client

- Vu par : client. Pages (1) : modele-envoi-payer-en-ligne.
- Boutons (9) : D1 ; R5 : Avoir ; R2 : Contre-passer ; R1 : Encaisser ; R3 : Envoyer par e-mail ; G1 : Factures ; D8 : Télécharger le PDF ; D5 : Fermer (fenêtre) ; K5 : Payer … en ligne (fenêtre).

### E23.3 · Fenêtres « Envoyer par e-mail » et « Relancer » avec « Joindre le lien de paiement en ligne »

- Vu par : envoyer. Pages (2) : facture-envoyer-par-e-mail-lien, facture-relancer-lien.
- Boutons (14) : D1 ; R3 : Envoyer par e-mail ×2, Relancer ×2, Envoyer* (fenêtre) ; R5 : Avoir ; R2 : Contre-passer ; R1 : Encaisser ; G1 : Factures ; D8 : Télécharger le PDF ; D5 : Fermer* (fenêtre), Annuler* (fenêtre) ; D10 : Aperçu* (fenêtre).

### E26.5 · Liste des factures au téléphone, en cartes

- Vu par : voir. Pages (1) : liste-factures-telephone.
- Boutons (22) : D1 ; L5 : 1, Suivant ; L3 : Client ↕, Créée par ↕, Numéro ↕, Reste dû ↕, Statut ↕, TTC ↕, Échéance ↕ ; L4 : Colonnes ; L1 : En retard, Ventes, À encaisser, À émettre ; L2 : Factures, Tickets, Tout ; G5 : Modèles répétés ; G2 : Nouvelle facture ; G3 : Voir <n°> ; G4 : Voir le brouillon.

### E4.10 · Créer Facture : adresse, livraison, référence, entité publique, VIES indisponible ou non valide, adresse manquante (refus)

- Vu par : vente. Pages (5) : creer-facture-adresse-et-reference, creer-facture-adresse-manquante, creer-facture-entite-publique, creer-facture-vies-indisponible, creer-facture-vies-non-valide.
- Boutons (11) : D1 ; C4 : Ajouter un produit, Ajouter un service ; C1 : Chercher un client ; C3 : nom d’un client proposé ×2 ; W1 : Créer ×2 ; W2 : Créer & Ajouter un autre ; D4 : Annuler ; G1 : Factures.

### E4.4 · Créer Facture : fenêtre de création rapide d’un client

- Vu par : vente. Pages (1) : creation-rapide-d-un-client.
- Boutons (14) : D1 ; C4 : Ajouter un produit, Ajouter un service ; C1 : Chercher un client ; W1 : Créer ×2 ; W2 : Créer & Ajouter un autre ; D3 : Sélectionnez une option ; D4 : Annuler ; G1 : Factures ; D5 : Annuler (fenêtre), Fermer (fenêtre) ; C2 : Créer (fenêtre) ; D2 : i (fenêtre).

### E6.15 · Créer Facture : ligne de débours, ligne exonérée et son motif

- Vu par : vente. Pages (2) : creer-facture-debours, creer-facture-ligne-exoneree.
- Boutons (11) : D1 ; C5 : Ajouter un débours ; C4 : Ajouter un produit, Ajouter un service ; C1 : Chercher un client ; C3 : nom d’un client proposé ×2 ; D4 : Annuler ; G1 : Factures ; W1 : Créer* ; W2 : Créer & Ajouter un autre*.

### E6.2 · Liste des factures : lecture seule (établissement fermé, sans « Nouvelle facture »), vide, nature et recherche par numéro, puces « Transformé » et « Chèque impayé »

- Vu par : voir. Pages (4) : factures-lecture-seule, factures-liste-vide, factures-nature-et-recherche, factures-puces-transforme-et-cheque-impaye.
- Boutons (23) : D1 ; L5 : 1, Suivant ; L3 : Client↕, Créée par↕, Numéro↕, Reste dû↕, Statut↕, TTC↕, Échéance↕ ; L4 : Colonnes ; L1 : En retard ×2, Ventes, À encaisser ×2, À émettre ; L2 : Factures, Tickets, Tout ; G2 : Nouvelle facture ; G3 : Voir <n°> ; G4 : Voir le brouillon*.

### E6.3 · Fiches : encaisser (refus des espèces, titres-restaurant et date), acomptes déduits, garantie légale, ticket à transformer et réimprimer

- Vu par : voir. Pages (5) : encaisser-refus-especes, encaisser-titres-restaurant-et-date, fiche-facture-acomptes-deduits, fiche-garantie-legale, fiche-ticket-transformer-et-reimprimer.
- Boutons (16) : D1 ; R1 : Encaisser, Encaisser (fenêtre) ×2 ; R3 : Envoyer par e-mail ×2, Relancer ; T1 : Transformer en facture ; D8 : Télécharger le PDF ×2 ; G1 : Factures ; D5 : Annuler (fenêtre), Fermer (fenêtre) ; R5 : Avoir* ; R2 : Contre-passer* ; D9 : Réimprimer*.

### E6.9 · Créer Facture : acomptes à déduire, référence et adresses, remise sur le total

- Vu par : vente. Pages (3) : facture-acomptes-a-deduire, facture-reference-et-adresses, facture-remise-sur-le-total.
- Boutons (9) : D1 ; C4 : Ajouter un produit, Ajouter un service ; C1 : Chercher un client ; W1 : Créer ; W2 : Créer & Ajouter un autre ; D3 : Sélectionnez une option ; D4 : Annuler ; G1 : Factures.

### E7.6 · Fiche d’une facture : encaisser (intervention urgente, refus sept jours), envoyer (premier envoi, client qui préfère le papier), devis signé hors de l’établissement, envois

- Vu par : voir. Pages (6) : facture-encaisser-intervention-urgente, facture-encaisser-refuse-sept-jours, facture-envoyer-par-e-mail-premier-envoi, facture-envoyer-prefere-le-papier, fiche-facture-devis-signe-hors-etablissement, fiche-facture-envois.
- Boutons (18) : D1 ; R1 : Encaisser ×3 ; R3 : Envoyer par e-mail ×3, Envoyer* (fenêtre) ; D6 : Imprimer un bon de livraison ; D8 : Télécharger le PDF ×2 ; R4 : Voir le message envoyé ; R5 : Avoir ; R2 : Contre-passer ; G1 : Factures ; D5 : Fermer* (fenêtre), Annuler* (fenêtre) ; D10 : Aperçu* (fenêtre).

### E7.8 · Créer Facture : livraison intracommunautaire enlevée par le client

- Vu par : vente. Pages (1) : creer-facture-livraison-enlevee-par-le-client.
- Boutons (9) : D1 ; C4 : Ajouter un produit, Ajouter un service ; C3 : nom d’un client proposé ; C1 : Chercher un client ; W2 : Créer & Ajouter un autre ; D4 : Annuler ; C2 : Créer ; G1 : Factures.

### E8.3 · Créer Facture selon l’activité : certification manquante (refus), situation de chantier, meublé, réservation non honorée, restauration, sans attestation (refus), séjour

- Vu par : vente. Pages (7) : facture-certification-manquante, facture-chantier-situation, facture-meuble, facture-reservation-non-honoree, facture-restauration, facture-sans-attestation, facture-sejour.
- Boutons (14) : D1 ; C4 : Ajouter un produit, Ajouter un service ; C1 : Chercher un client ; W1 : Créer ×2 ; W2 : Créer & Ajouter un autre ×2 ; C3 : nom d’un client proposé ×3 ; C6 : Ajouter une nuitée ; D4 : Annuler ; G1 : Factures.

### E8.4 · Fiches selon l’activité : chantier, retenue échue, séjour, séjour signalé, ticket de séjour

- Vu par : voir. Pages (5) : fiche-facture-chantier, fiche-facture-retenue-echue, fiche-facture-sejour-signale, fiche-facture-sejour, fiche-ticket-sejour.
- Boutons (9) : D1 ; R1 : Encaisser ; R3 : Envoyer par e-mail ; H1 : Signaler un départ sans paiement ; D8 : Télécharger le PDF ; R5 : Avoir ; R2 : Contre-passer ; H2 : Encaisser la retenue ; G1 : Factures.

### E9.3 · Liste avec « Transmission » et fiches : déposée, non transmise (incident), refusée par la conversion, refusée par le client, erreur de routage, rejetée

- Vu par : voir. Pages (7) : fiche-facture-deposee, fiche-facture-non-transmise-incident, fiche-facture-refusee-erreur-de-routage, fiche-facture-refusee-par-la-conversion, fiche-facture-refusee-par-le-client, fiche-facture-rejetee, liste-des-factures-transmission.
- Boutons (31) : D1 ; E4 : Annuler et refaire ; L3 : Client↕, Créée par↕, Numéro↕, Reste dû↕, Statut↕, TTC↕, Transmission↕, Échéance↕ ; L4 : Colonnes ; L1 : En retard, Ventes, À encaisser, À émettre ; R1 : Encaisser ; R3 : Envoyer par e-mail, Relancer ; G1 : Factures ; L2 : Factures, Tickets, Tout ; E2 : Redéposer ; E1 : Relancer la transmission ; E3 : Retransmettre ; D8 : Télécharger le PDF ; G3 : Voir <n°> ; R5 : Avoir ; R2 : Contre-passer ; G2 : Nouvelle facture ; G4 : Voir le brouillon.

### E9.5 · Créer Facture : circuit lu du client (plateforme agréée, e-reporting, entité publique, société non connectée)

- Vu par : vente. Pages (5) : creer-facture-e-reporting, creer-facture-entite-publique-par-la-plateforme, creer-facture-entite-publique, creer-facture-plateforme-agreee, creer-facture-societe-non-connectee.
- Boutons (11) : D1 ; C4 : Ajouter un produit, Ajouter un service ; C3 : nom d’un client proposé ×3 ; C1 : Chercher un client ; W1 : Créer ; W2 : Créer & Ajouter un autre ; D4 : Annuler ; G1 : Factures.

### F12.9 · Aperçu du PDF d’une facture

- Vu par : voir. Pages (1) : facture-pdf.
- Boutons (15) : D1 ; C4 : Ajouter un produit, Ajouter un service ; C1 : Chercher un client ; C5 : Déplacer, Supprimer ; D2 : En savoir plus : TVA % ; D3 : Sélectionnez une option ; D4 : Annuler ; W1 : Créer ×2 ; W2 : Créer & Ajouter un autre ; G1 : Factures ; D5 : Fermer (fenêtre) ; D8 : Télécharger le PDF (fenêtre).

### F6.10 · Fiche d’un ticket sans « Avoir » (sans l’autorisation)

- Vu par : voir. Pages (1) : fiche-ticket-sans-bouton-avoir.
- Boutons (5) : D1 ; D8 : Télécharger le PDF ; G1 : Factures* ; R3 : Envoyer par e-mail* ; R2 : Contre-passer*.

### F6.12 · Liste des factures sans encadré « Proposé »

- Vu par : voir. Pages (1) : factures-sans-encadre-propose.
- Boutons (22) : D1 ; L5 : 1, Suivant ; L3 : Client↕, Créée par↕, Numéro↕, Reste dû↕, Statut↕, TTC↕, Échéance↕ ; L4 : Colonnes ; L1 : En retard, Ventes, À encaisser, À émettre ; L2 : Factures, Tickets, Tout ; G2 : Nouvelle facture ; G3 : Voir <n°> ; G5 : Modèles répétés* ; G4 : Voir le brouillon*.

### F6.16 · Fiche d’une facture : numéro du reçu de paiement

- Vu par : voir. Pages (1) : fiche-facture-numero-du-recu.
- Boutons (7) : D1 ; R1 : Encaisser ; R3 : Envoyer par e-mail ; D8 : Télécharger le PDF ; R5 : Avoir ; G1 : Factures ; R2 : Contre-passer*.

### F6.7 · Créer Facture : phrase sur l’acompte

- Vu par : vente. Pages (1) : facture-phrase-sur-l-acompte.
- La phrase « Un acompte reçu avant la facture ne s’enregistre pas encore dans PILIQI. », sur cette page et presque chaque page de « Créer Facture » (E4.4, E4.10, E6.9, E8.3, E9.5…), ne se code sur aucune : tout acompte reçu avant la facture s'enregistre (`documents-de-vente.md:109`) ; l'image est à corriger.
- Boutons (9) : D1 ; C4 : Ajouter un produit, Ajouter un service ; C1 : Chercher un client ; D3 : Sélectionnez une option ; D4 : Annuler ; G1 : Factures ; W1 : Créer* ; W2 : Créer & Ajouter un autre*.

### F7.1 · Créer Facture : natures et mentions

- Vu par : vente. Pages (1) : creer-facture-natures-et-mentions.
- Boutons (9) : D1 ; C4 : Ajouter un produit, Ajouter un service ; C3 : nom d’un client proposé ; C1 : Chercher un client ; W2 : Créer & Ajouter un autre ; D4 : Annuler ; C2 : Créer ; G1 : Factures.

### F7.2 · Créer Facture : pays ou territoire

- Vu par : vente. Pages (1) : creer-facture-pays-ou-territoire.
- Boutons (9) : D1 ; C4 : Ajouter un produit, Ajouter un service ; C3 : nom d’un client proposé ; C1 : Chercher un client ; W2 : Créer & Ajouter un autre ; D4 : Annuler ; C2 : Créer ; G1 : Factures.

### F7.7 · Fiche d’une facture : nature de l’opération

- Vu par : voir. Pages (1) : fiche-facture-nature-de-l-operation.
- Boutons (4) : R3 : Envoyer par e-mail ; D8 : Télécharger le PDF ; R5 : Avoir ; G1 : Factures.

### F9.1 · Fiche d’une facture : circuit réglementaire

- Vu par : voir. Pages (1) : circuit-reglementaire-de-la-facture.
- Boutons (6) : D1 ; R1 : Encaisser ; R3 : Envoyer par e-mail ; D8 : Télécharger le PDF ; R5 : Avoir ; G1 : Factures.

### N23.1 (galerie E23.1) · Fiche d’une facture : lien de paiement retiré

- Vu par : voir. Pages (1) : fiche-facture-avec-lien-retire-section-paiement.
- Boutons (10) : D1 ; R1 : Encaisser ; R3 : Envoyer par e-mail ; K1 : Lien de paiement ; K2 : Nouveau lien ; D8 : Télécharger le PDF ; R4 : Voir le message envoyé ; R5 : Avoir ; R2 : Contre-passer ; G1 : Factures.

### N23.13 · Contre-passer un paiement en ligne d’un compte Stripe débranché : fiche, fenêtre, après

- Vu par : voir. Pages (3) : contre-passer-un-paiement-en-ligne-fenetre, contre-passer-un-paiement-en-ligne, fiche-facture-fac-mtr-2027-000394-apres-contre-p.
- Boutons (14) : D1 ; R2 : Contre-passer ×2, Contre-passer (fenêtre) ; R3 : Envoyer par e-mail ×2 ; D8 : Télécharger le PDF ×2 ; R4 : Voir le message envoyé ×2 ; R5 : Avoir ; G1 : Factures ; D5 : Annuler (fenêtre), Fermer (fenêtre).

### N23.3 (galerie E23.3) · Fiche d’une facture après la relance

- Vu par : voir. Pages (1) : fiche-facture-fac-mtr-2027-000391-apres-relance.
- Boutons (20) : D1 ; R1 : Encaisser ; R3 : Envoyer par e-mail, Relancer ; D8 : Télécharger le PDF ; R5 : Avoir ; G1 : Factures ; R4 : Voir le message envoyé ; pages d’une autre partie (12) : Accepter, En savoir plus sur ces traceurs, Payer 177,06 € sur la page de Stripe, Politique de confidentialité de Stripe, Refuser, Retour à la page de paiement, Réglages des témoins de Stripe, Aide, Conditions générales d’utilisation, Mentions légales, Payer 177,06 €, Politique de confidentialité, décrits dans etablissement/lien-de-paiement (page publique, notice des traceurs, pages du site).

### N26.20 · Liste des factures vue par un administrateur

- Vu par : voir. Pages (1) : factures-panneau-etablissement-vue-fontaine-admi.
- Boutons (20) : D1 ; L5 : 1, Suivant ; L3 : Client↕, Créée par↕, Numéro↕, Reste dû↕, Statut↕, TTC↕, Échéance↕ ; L4 : Colonnes ; L1 : En retard, Ventes, À encaisser, À émettre ; L2 : Factures, Tickets, Tout ; G3 : Voir <n°> ; G4 : Voir le brouillon.

### N26.5 (galerie E26.5) · Modèles de factures répétées au téléphone

- Vu par : vente. Pages (1) : modeles-factures-repetees.
- Boutons (5) : D1 ; L2 : Actifs, Arrêtés, Suspendus, Tous.

### N6.1 · Transformer en facture : nominal, client professionnel, et les refus (adresse manquante, déjà transformée, détaxe, repris par un avoir, ticket dû)

- Vu par : vente et avoir. Pages (7) : transformer-en-facture-adresse-manquante, transformer-en-facture-client-professionnel, transformer-en-facture-deja-transformee, transformer-en-facture-detaxe, transformer-en-facture-repris-par-un-avoir, transformer-en-facture-ticket-du, transformer-en-facture.
- Boutons (11) : D1 ; G1 : Factures ; D8 : Télécharger le PDF ; D5 : Annuler (fenêtre), Fermer (fenêtre) ; T1 : Transformer en facture (fenêtre) ×2 ; C2 : Nouveau client (fenêtre) ; R3 : Envoyer par e-mail* ; R5 : Avoir* ; R2 : Contre-passer*.

### N6.13 · Liste des modèles répétés : vendeur, vide, remplie

- Vu par : vente. Pages (3) : modeles-repetes-vendeur, modeles-repetes-vide, modeles-repetes.
- Boutons (4) : D1 ; M1 : Nouveau modèle ×2 ; G6 : À émettre (1).

### N6.14 · Modèle répété : nouveau, refus du prix, suspendu, arrêter et après

- Vu par : vente. Pages (6) : modele-repete-arreter-apres, modele-repete-arreter, modele-repete-nouveau, modele-repete-refus-prix, modele-repete-suspendu, modele-repete.
- Boutons (9) : D1 ; M2 : Arrêter, Reprendre, Suspendre ; G5 : Modèles répétés ×2 ; D5 : Annuler (fenêtre), Fermer (fenêtre) ; M1 : Créer le modèle*.

### N6.15 · « À émettre » : remplie, vide, refus du prix fixé

- Vu par : voir. Pages (3) : a-emettre-refus-prix-fixe, a-emettre-vide, a-emettre.
- Boutons (3) : D1 ; M3 : Émettre la sélection ; G5 : Modèles répétés*.

### N7.12 · Imprimer un bon de livraison : rempli, sans bien, refus de quantité

- Vu par : voir. Pages (3) : imprimer-un-bon-de-livraison-refus-quantite, imprimer-un-bon-de-livraison-sans-bien, imprimer-un-bon-de-livraison.
- Boutons (5) : D1 ; D7 : Imprimer ×2 ; G3 : <n°> ; G1 : Factures.

### N7.13 · Bon de livraison imprimé (aucun bouton)

- Vu par : voir. Pages (1) : bon-de-livraison-imprime.
- Boutons (0) : .

### N7.14 · Vente à distance dans l’Union : refusée (seuil dépassé sans guichet unique), au taux du pays, fiche

- Vu par : vente. Pages (3) : creer-facture-vente-a-distance-refusee, creer-facture-vente-a-distance-taux-du-pays, fiche-facture-vente-a-distance-taux-du-pays.
- Boutons (13) : D1 ; C4 : Ajouter un produit, Ajouter un service ; C1 : Chercher un client ; W1 : Créer ; W2 : Créer & Ajouter un autre ; R3 : Envoyer par e-mail ; C3 : nom d’un client proposé ; D8 : Télécharger le PDF ; D4 : Annuler ; R5 : Avoir ; C2 : Créer ; G1 : Factures.

### N7.3 · Aperçu de l’e-mail d’une facture

- Vu par : envoyer. Pages (1) : modele-envoi-d-une-facture.
- Boutons (14) : R5 : Avoir ; R2 : Contre-passer ; G1 : Factures ; D5 : Fermer (fenêtre) ; R1 : Encaisser* ; R3 : Envoyer par e-mail* ; pages d’une autre partie (8) : (sans libellé), Accepter, Devis, Refuser, Retirer le lien de réponse, Télécharger le PDF, Fermer, Lire le devis et répondre, décrits dans etablissement/devis (e-mail d’un devis).

### N7.4 · Preuves d’exonération : noter, refus (date future, déjà notée), export, établie par le client, à fournir, en retard, prouvée, intracommunautaire incomplète ou prouvée, lecture seule, annuler, modèle de déclaration

- Vu par : justifier. Pages (17) : annuler-la-preuve-sans-motif, annuler-la-preuve, modele-de-declaration-de-l-acquereur, noter-une-preuve-date-future, noter-une-preuve-deja-notee, noter-une-preuve-export, noter-une-preuve, preuves-etablie-par-le-client, preuves-export-a-fournir, preuves-export-en-retard, preuves-export-prouve, preuves-intracommunautaire-incomplete, preuves-intracommunautaire-prouvee, preuves-lecture-seule, preuves-preuve-annulee, preuves-saint-martin, preuves-sans-autorisation.
- Boutons (13) : D5 : Annuler, Annuler (fenêtre), Fermer (fenêtre) ; R3 : Envoyer par e-mail ; P1 : Noter une preuve, Noter (fenêtre) ; D8 : Télécharger le PDF ×2 ; P3 : Télécharger le modèle de déclaration, Télécharger (PDF) (fenêtre) ; R5 : Avoir ; G1 : Factures ; P2 : Annuler la preuve (fenêtre).

### N7.5 (galerie F7.5) · Liste des factures vue par un observateur (sans « Nouvelle facture »)

- Vu par : voir. Pages (1) : factures-vu-observateur-etablissement-c-morel-le.
- Boutons (20) : D1 ; L5 : 1, Suivant ; L3 : Client↕, Créée par↕, Numéro↕, Reste dû↕, Statut↕, TTC↕, Échéance↕ ; L4 : Colonnes ; L1 : En retard, Ventes, À encaisser, À émettre ; L2 : Tout, Factures*, Tickets* ; G3 : Voir <n°> ; G4 : Voir le brouillon*.

### N7.6 · Détaxe d’un ticket : aucun bordereau, avoir émis, bordereau noté, déjà noté, sous le seuil, annulation, visa, remboursement, sans visa dans le délai, société suspendue, visa hors délai, visa noté

- Vu par : justifier. Pages (14) : detaxe-aucun-bordereau, detaxe-avoir-emis, detaxe-bordereau-deja-note, detaxe-bordereau-note, detaxe-bordereau-sous-le-seuil, detaxe-noter-l-annulation, detaxe-noter-le-bordereau, detaxe-noter-le-visa, detaxe-rembourser-la-detaxe, detaxe-sans-visa-dans-le-delai, detaxe-societe-suspendue, detaxe-visa-hors-delai, detaxe-visa-note, fiche-ticket-annulation-bordereau-notee.
- Boutons (14) : X1 : Noter le bordereau ; X2 : Noter le visa ; X3 : Noter l’annulation, Noter (fenêtre), Noter l’annulation (fenêtre) ; X4 : Rembourser la détaxe, Rembourser (fenêtre) ; D8 : Télécharger le PDF ×2 ; R5 : Avoir ; G1 : Factures ; D5 : Annuler (fenêtre), Fermer (fenêtre) ; D2 : i (fenêtre).

### N7.7 · Régulariser une vente sans preuve de sortie : nominal, TVA en plus, preuve notée entre-temps, déjà régularisée

- Vu par : vente et avoir. Pages (4) : regulariser-la-vente-preuve-notee, regulariser-la-vente-tva-en-plus, regulariser-la-vente, vente-deja-regularisee.
- Boutons (10) : R3 : Envoyer par e-mail ; Y1 : Régulariser la vente ; D8 : Télécharger le PDF ×2 ; R5 : Avoir ; G1 : Factures ; D5 : Annuler (fenêtre), Fermer (fenêtre) ; Y2 : Émettre l’avoir et la facture (fenêtre) ; P1 : Noter une preuve*.

### N9.7 · Redéposer (code de routage, code vide refusé) et Retransmettre

- Vu par : voir. Pages (3) : redeposer-code-de-routage-vide, redeposer-la-facture-rejetee, retransmettre-la-facture-refusee.
- Boutons (15) : D1 ; E2 : Redéposer, Redéposer sous le même numéro (fenêtre) ×2 ; E3 : Retransmettre, Retransmettre (fenêtre) ; R5 : Avoir ; R2 : Contre-passer ; R1 : Encaisser ; R3 : Envoyer par e-mail, Relancer ; G1 : Factures ; D8 : Télécharger le PDF ; D5 : Annuler (fenêtre), Fermer (fenêtre).
