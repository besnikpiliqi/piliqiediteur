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
  - "database/migrations/*_create_tickets_bordereau_detaxe_table.php"
  - "database/migrations/*_create_etats_preuve_facture_table.php"
  - "database/migrations/*_create_preparations_modele_repete_table.php"
  - "database/migrations/*_create_lignes_modele_repete_table.php"
  - "database/migrations/*_create_modeles_repetes_table.php"
  - "database/migrations/*_create_pieces_bordereau_detaxe_table.php"
  - "database/migrations/*_create_pieces_preuve_operation_table.php"
  - "database/migrations/*_create_regularisations_detaxe_table.php"
---

# Factures · etablissement

La page « Factures » du panneau d'un établissement (route `factures`) : les factures, leur création et leur émission, les factures répétées, le ticket transformé, le bon de livraison, la réservation non honorée, les preuves, la détaxe, la régularisation, et la fiche d'où partent les gestes d'autres parties (encaisser, avoir, envoyer, lien de paiement, transmission). La partie possède la numérotation de tous les documents de l'établissement (`sequences_documents`) et les quatre tables de totaux des ventes. Elle n'écrit jamais dans la table d'une autre partie : elle appelle l'action de la partie qui la possède, dans sa propre transaction quand la règle le veut.

À lire aussi : `commun/isolation.md`, `commun/developpement-et-securite.md`, `commun/ecrans-et-gestes.md`, `commun/vitesse-et-tables-de-totaux.md`, `commun/emails-audit-et-fichiers.md`, `commun/conservation.md`, `commun/outillage.md`, `commun/organisation.md`, `commun/documents-de-vente.md`, `commun/calcul-des-ventes.md`, `commun/tva-sur-la-marge.md`, `commun/ventes-hors-de-france.md`, `commun/versions-des-regles-fiscales.md`, `commun/demandes-repetees.md`, `commun/encaissements.md`, `commun/journee-de-caisse.md`, `commun/hebergement.md`, `commun/chantiers.md`, `commun/stock.md`, `commun/lien-de-paiement.md`, `commun/a-faire.md`, `commun/lecture-seule-et-fermeture.md`, `commun/facture-electronique.md`, `commun/tables-de-la-base.md`, `commun/fichiers-recus-et-place.md` (pièce d'une preuve ou d'un bordereau), `commun/fonctions-de-la-societe.md` (garde de « Paiement par lien »), `commun/ce-que-voit-un-cabinet.md` (lectures du cabinet lié, jamais la page).

Annexes : `factures.ecrans.md` (écrans en bref, fonctions et forfait, droits, 59 familles de boutons : effet, droit, écriture, jeton, journal d'audit), `factures.ecrans-2.md` (les 47 écrans et leurs boutons, écarts de la maquette, tests en navigateur), `factures.donnees.md` (règles communes des tables, fiches `sequences_documents` et `factures`), `factures.donnees-2.md` (fiches `lignes_facture`, preuves, détaxe, tables de totaux), `factures.donnees-3.md` (compte des factures, fonctions de lecture hors portée, lectures fournies, tables d'autres parties, champs des écrans), `factures.donnees-4.md` (écarts avec cahier/2, essai du SQL, tests des actions, de la base, de l'isolation et de la concurrence, détail du code repris). Tables à créer hors du découpage : `factures.tables-proposees.json` ; noms partagés à inscrire : `factures.noms.tsv`.

## 1. Boutons qui ouvrent la partie

- « Factures », entrée du menu du panneau de l'établissement, dans le menu de chaque rôle, aussi dans l'établissement d'un cabinet. Elle se montre à qui a `facture.view` dans cet établissement.
- Accès aux gestes de vente, propriétaire avec « Je vends moi-même ici » (« Je facture moi-même ici » dans un cabinet), vendeur limité à ses factures sans « voir celles de toute l'équipe » : section 5 et `factures.ecrans.md`, « Droits » (`comptes-et-equipe.md`:33, :38, :54 ; `tableau-de-bord.md`:13, :14).
- Un compte d'un cabinet n'ouvre jamais la page d'un établissement de son client, ni l'expert-comptable déclaré (`cabinets.md`, « Ce que voit un cabinet ») : il lit les pièces émises par les fonctions de `factures.donnees-3.md`.
- Elle s'ouvre aussi depuis etablissement/sejours-en-cours (« facturer le séjour ») ; la facture d'une réservation non honorée se fait ici (E8.3) ; chacune de ses fiches revient à la liste par le fil d'Ariane « Factures ».

## 2. Règles

### Brouillon d'une facture

  - Une facture brouillon n'a pas de numéro : elle est numérotée à son émission. Un brouillon se modifie, et se supprime en entier d'un seul geste.
    - Un brouillon n'est pas une vente : il ne compte ni dans les tuiles « Ventes », ni dans un total, ni dans un graphique ; il ne se compte que dans « À émettre » et, comme tout brouillon, dans les lignes d'attente du tableau de bord (`tableau-de-bord.md`, « un brouillon (facture, devis, facture d'achat ») (décision de Claude, option recommandée).

### Facture à un professionnel et à une entité publique

  - Facture à un professionnel :
    - Elle exige l'identité légale complète de la société : raison sociale, forme juridique, SIREN, immatriculation (RCS, RM ou mention de dispense), adresse du siège ou, pour un entrepreneur individuel, de l'entreprise, n° de TVA hors franchise et hors de Saint-Martin, de Saint-Barthélemy et de Saint-Pierre-et-Miquelon, et capital social pour toute société commerciale (SARL, EURL, SAS, SASU, SA, SCA, SE, SNC, SCS et leurs variantes), ainsi que le SIRET et l'adresse de l'établissement. Les tickets restent possibles.
    - Elle porte les mentions réglables : pénalités de 3 fois le taux d'intérêt légal, indemnité forfaitaire de 40 €, pas d'escompte.
    - Facture à une entité publique (statut de la fiche du client) (décision de Claude) :
      - Elle porte le SIRET de l'entité et, quand l'entité les a communiqués, le « N° d'engagement, de bon de commande ou référence du contrat » et le code du service chargé du paiement, repris de la fiche et modifiables jusqu'à l'émission ; vides, l'émission avertit sans bloquer : « L'acheteur public vous a-t-il donné un n° d'engagement ou un code service ? Sa plateforme peut refuser une facture qui ne les porte pas. » (code de la commande publique, D. 2192-2, 4° et 5°) (décision de Claude).
      - Elle imprime toujours la date de la livraison ou de la prestation, même quand c'est le jour de l'émission (D. 2192-2, 6°) (décision de Claude).
      - PILIQI propose pour délai 30 jours (R. 2192-10), 50 jours pour un établissement public de santé et 60 jours pour une entreprise publique (R. 2192-11) (décision de Claude).
      - Sa relance ne parle ni de pénalités ni de l'indemnité forfaitaire (décision de Claude).

### Factures répétées et « À émettre »

  - Factures répétées : un modèle répété prépare, à chaque date prévue, le brouillon d'une facture qui revient (abonnement, entretien, forfait), que l'établissement relit puis émet ; aucune facture ne s'émet d'elle-même ; une période échue finit la veille de sa date prévue et se facture dès sa fin, sans être une facture périodique (CGI, art. 289, I, 3, relu avec le CIBS au lot qui le code ; BOI-TVA-DECLA-30-20-10-40, § 10 et 70) (décision de Claude, option recommandée).
    - Le modèle est une donnée de l'établissement (`BelongsToEtablissement`), désignée par son uuid et contrôlée par `app:verifier-isolation` : un client identifié de l'établissement, jamais le client comptoir, visé par (etablissement_id, client_id) ; ses lignes, chaque produit, article fabriqué ou service visé par sa clé composée (etablissement_id, …) ; son rythme (mois, trimestre, semestre, année), son jour (du 1 au 28, ou le dernier du mois), sa première date et sa fin (aucune, une date ou un nombre de factures) ; la période de la prestation qu'il propose, à échoir, qui commence à la date prévue, ou échue, qui finit la veille, imprimée « du … au … » (décision de Claude, option recommandée).
    - Le crée et le modifie qui peut émettre une facture dans l'établissement ; un prix de ligne différent de sa fiche, ou une remise, ne s'y fixe qu'avec l'autorisation « accorder des remises et fixer le prix d'un service » et garde son auteur ; sans prix fixé, chaque ligne prend le prix de sa fiche le jour du brouillon ; il se suspend, reprend ou s'arrête, et ne se supprime jamais ; un vendeur ne voit que ses modèles, sauf avec « voir celles de toute l'équipe » (décision de Claude, option recommandée).
    - Une tâche planifiée, toutes les heures comme les tâches du calendrier des établissements (voir « Outillage », « Planificateur »), depuis le contexte de chaque établissement et filtrée par lui, lit les modèles actifs sur un index partiel (etablissement_id, prochaine_date) et prépare le brouillon de chaque date prévue venue au calendrier de son territoire, jours manqués compris ; chaque préparation se garde, en ajout seul, unique par (etablissement_id, modele_repete_id, date prévue), et un brouillon supprimé ne se prépare plus ; elle relit le client et chaque fiche avant d'écrire, et ne prépare rien dans une société non validée ou en lecture seule, ni dans un établissement fermé (décision de Claude, option recommandée).
    - Un modèle dont le client est archivé, anonymisé ou en « Utilisation limitée », dont une fiche est archivée ou retirée de la vente, ou dont l'auteur ne peut plus émettre de facture dans l'établissement, ne prépare rien : l'« À faire » de l'établissement dit « Modèle répété à revoir », et qui le modifie en devient l'auteur (voir « Vendeurs et tableau de bord ») (décision de Claude, option recommandée).
    - Le brouillon, au nom de l'auteur du modèle, se relit, se modifie, se supprime et s'émet comme tout brouillon, calculé une seule fois à son émission ; la liste « À émettre » de l'établissement réunit tout brouillon de facture de l'établissement que le compte lit, préparé par un modèle, par un contrat de location ou saisi à la main, et en émet d'un geste un ou plusieurs choisis, chacun avec son jeton, comme les loyers d'un contrat (voir « Hébergement, chantiers et location », « Contrat de location ») ; un brouillon qui porte un prix fixé sur le modèle ne s'émet que par un compte qui a l'autorisation des remises, ce que la liste dit aux autres ; l'envoi au client se fait comme pour toute facture, jamais de lui-même (décision de Claude, option recommandée).

### Transformer un ticket en facture

  - Transformer un ticket en facture (décision de Claude) :
    - Un ticket entièrement payé, retrouvé par son numéro, se transforme en facture d'un seul geste, où l'on ne saisit que le client, sans rien changer à ses lignes : dans la même transaction signée, PILIQI émet un avoir d'annulation total du ticket, jamais remis au client, puis une facture aux mêmes lignes, prix, taux et totaux, payée en entier par le crédit de cet avoir (« Payée par l'avoir n° … (annulation du ticket n° …) ») ; le ticket reste tel qu'il a été signé.
    - La facture est émise le jour du geste et porte la date du ticket comme date de la livraison ou de la prestation.
    - L'avoir d'annulation et la facture comptent pour la TVA dans la même période, où ils s'annulent : leurs biens à la date du ticket, leur part de services le jour du geste, par la répartition des encaissements ; la transformation ne change la TVA d'aucune période et ne donne aucun message de retard.
    - Dans l'e-reporting, l'avoir d'annulation entre dans les données du jour du geste, et la facture suit le circuit de son client, comme toute facture : une même vente n'y compte jamais deux fois.
    - Le geste est refusé pour un ticket qui reste dû, déjà transformé, repris en tout ou en partie par un avoir, ou qui porte un bordereau de détaxe ; il exige les autorisations de créer un avoir et d'émettre une facture, et porte son jeton.
    - Pour un client professionnel, à qui la société doit une facture, la facture suit le circuit de tout client professionnel (voir « Facture électronique (SUPER PDP) »).

### Bon de livraison

  - Bon de livraison : depuis une facture émise ou un devis accepté qui porte des biens, « Imprimer un bon de livraison » imprime par le navigateur, sans appel au serveur, l'établissement, le client et son adresse de livraison, à défaut son adresse, le numéro et la date du document d'origine, ses lignes de produits et d'articles fabriqués avec leurs quantités, sans prix, chaque quantité modifiable à l'écran jusqu'à celle du document, jamais au-delà, et la place de la date de réception, du nom et de la signature du client ; il n'a ni numéro ni valeur de facture, rien ne s'en garde et l'exemplaire signé reste sur papier ; l'aide, qui cite ses articles comme toute aide (voir plus haut), rappelle que la facture d'une livraison s'émet dès qu'elle est faite (CGI, art. 289, I, 3) et que le stock sort à l'émission de la facture (décision de Claude, option recommandée).

### Réservation non honorée

- Réservation non honorée (établissement « Hébergement » ou « Restauration », décision de Claude) : la somme que garde l'établissement quand le client ne vient pas ou annule hors du délai de sa réservation est le prix de la prestation réservée, jamais une indemnité (BOI-TVA-BASE-10-10-50, § 260).
  - « Facturer la réservation non honorée », depuis un devis, un acompte ou sans eux, émet une facture de nature « Réservation non honorée » : une ligne par prestation réservée, au prix que garde l'établissement, au plus celui de la réservation, au taux de l'hébergement ou de la restauration « Sur place » du territoire ; elle imprime « Réservation du … au … non honorée ».
  - Ses acomptes s'y déduisent comme sur toute facture finale ; un acompte en trop donne un avoir d'acompte (voir « Prix et TVA des ventes », « Acomptes »).
  - Elle ne porte aucune ligne « Taxe de séjour », et aucun séjour n'entre à l'état.
  - PILIQI ne reçoit pas d'arrhes (voir « Documents de vente », « Acomptes ») : l'aide des acomptes le dit.

### Lois à relire avant le lot

### L21 · Factures et clôture du jour
- **S030** · Code de la commande publique, D. 2192-2, R. 2192-10 et R. 2192-11 : mentions d'une facture à une entité publique, délais de paiement de 30, 50 et 60 jours. Règle : `documents-de-vente.md`, « Facture à une entité publique (statut ». Aussi L39.

## 3. Écrans

Les 47 écrans, leurs 159 pages, qui les voit, leurs états et chacun de leurs 607 boutons (571 relevés dans la maquette, 36 trouvés en relisant les pages ; 53 viennent de pages d'autres parties) : `factures.ecrans.md` et `factures.ecrans-2.md`.

### Écrans en bref

Ce que montre chaque écran (liste, « Créer Facture », fiche, modèles, preuves, détaxe, transmission, tâche des modèles), ses codes, tuiles et index : `factures.ecrans.md`, « Écrans de la partie en bref ». « Créer » n'enregistre qu'un brouillon (`CreerFactureAction`), sans numéro, ni montant de ligne, ni total, ni compte, calculé une seule fois à son émission (`documents-de-vente.md`:25, :121) par « Émettre » ou « Émettre et encaisser » (`ViewFacture`), que la maquette ne dessine pas : écart à E4.10 de `factures.ecrans-2.md`.

### Émission (« Émettre » et « Émettre et encaisser » d'un brouillon, M3, et la facture de T1, Y2, E4)

Dans une seule transaction, dans cet ordre :

1. Le jeton d'émission, lié au contenu de la demande, s'inscrit dans `actions_traitees` par `EnregistrerJeton` (commun/demandes-repetees) ; un jeton déjà traité rend la même réponse sans rien écrire.
2. Gardes : société validée et régime de TVA choisi, établissement ouvert et société hors lecture seule, compte autorisé à vendre ici (propriétaire : « Je vends moi-même ici »), jamais un compte d'un cabinet chez un client ; activité de l'établissement pour la nature (biens seulement s'il vend des articles, `territoires-et-ventes-hors-de-france.md`:46 ; réservation non honorée seulement en « Hébergement » ou « Restauration », `hebergement-chantiers-location.md`:60).
3. Relecture : le brouillon, le client dans l'établissement actif (adresse exigée), chaque produit, service et article fabriqué ; la facture à un professionnel exige l'identité légale complète (`documents-de-vente.md`:45).
4. `PrendreUnNumero` : verrou de la série « FAC » de l'établissement dans `sequences_documents` (`SELECT … FOR UPDATE`), numéro suivant, sans trou.
5. `CalculerVente` : calcul unique, ligne par ligne, en centimes entiers (commun/calcul-des-ventes), qui écrit les montants des lignes, vides jusque-là, jamais refait ensuite ; client, émetteur et nature figés. Une ligne non calculée ne s'émet pas (refus de la base, essayé).
6. Écriture de `factures` (`numero`, `statut` « émise », `total_ht`, `total_tva`, `total_ttc`, date d'émission au calendrier du territoire, échéance : 30, 50 ou 60 jours pour une entité publique, `documents-de-vente.md`:50) et de `lignes_facture`.
7. `totaux_ventes_jour`, `totaux_ventes_taux_jour`, `totaux_produits_jour`, `totaux_clients_jour` (colonnes : leurs fiches, `factures.donnees-2.md`), par `AjouterAuxTotauxDesVentes` (`TableDeTotaux::ajouter` de L91, inscrite au `RegistreDesTotaux`), `INSERT … ON CONFLICT … DO UPDATE`, au jour du calendrier de l'établissement (`vitesse-et-tables-de-totaux.md`:22–27) ; un avoir et un paiement l'appellent aussi ; jamais recalculées, contrôlées chaque nuit (`app:verifier-totaux`, L91).
8. Par l'action de leur partie : `CompterFacture` (societe/fonctions-et-options), `RegistreAEncaisser` (etablissement/paiements), `SortirDuStock` (etablissement/produits), `GenererEcriture` (`comptabilite.md`:26), `CompterPiece` (etablissement/factures-d-achat), `Transmettre` ou l'e-reporting (societe/facture-electronique).
9. Ligne au journal d'audit de la société par `InscrireAuJournal` (`emails-audit-fichiers.md`:38).
10. Après la validation de la transaction seulement : l'événement `FactureEmise`, le PDF, l'envoi à la plateforme.

Refus, chacun en alerte claire, rien d'écrit : identité légale incomplète, client sans adresse, travaux au taux réduit sans certification ni cas permis (1 000,00 € TTC ou plus sans certification : taux normal, `hebergement-chantiers-location.md`:88), travaux sans attestation décennale en vigueur, vente à distance sans inscription au guichet unique (message de `guichet-unique-oss.md`:87, sans montant), quantité sans stock sans l'autorisation, prix de réservation dépassé (`hebergement-chantiers-location.md`:61), document d'un autre établissement (refusé comme absent). Avertissements sans blocage : `factures.ecrans.md`, « Créer Facture ».

### Factures du mois et fonctions : ce que voit l'établissement

- Le compte des factures (`abonnements-formules.md`:39, :40) s'écrit par `CompterFacture` dans la transaction d'émission, sous le verrou de la série ; ce qui compte et ce qui ne compte pas : `factures.donnees-3.md`. L'établissement ne lit jamais ce compte et ne montre ni nombre, ni prix, ni alerte (`abonnements-formules.md`:19, :33, :34, :41 ; `tableau-de-bord.md`:59) ; rien ne s'arrête au-delà (`abonnements-formules.md`:35 ; `abonnements.md`:74).
- « Paiement par lien » (`abonnements-formules.md`:26) garde « Lien de paiement » (K1) et ses gestes par `GardeDesFonctions` de societe/fonctions-et-options (`:31`, `:55`) ; messages, cabinet, « Devis en ligne » et forfait : `factures.ecrans.md`, « Fonctions et forfait » ; décision de l'éditeur à écrire dans les règles : section 9, point 21.
- Une pièce jointe à une preuve ou à un bordereau compte dans la place des documents : `compte_dans_la_place` (societe/abonnement) ne rend que oui ou non, et le refus suit `place-des-documents.md`:18, sans chiffre.

## 4. Données

Les 13 tables de la partie, une fiche chacune : `factures.donnees.md` (`sequences_documents`, `factures`) et `factures.donnees-2.md` (les onze autres : lignes, preuves, détaxe, totaux). Tables d'autres parties : `factures.donnees-3.md`. Tables qui manquent : section 9 et `factures.tables-proposees.json`. Lectures fournies à etablissement/tableau-de-bord et leurs index : `factures.donnees-3.md`.

### Noms partagés

- `EmettreFactureAction` · action · fourni
- `CreerFactureAction` · action · fourni
- `PrendreUnNumero` · action · fourni
- `CalculerVente` · action · fourni
- `ReporterReglement` · action · fourni
- `NoterTransmission` · action · fourni
- `AjouterAuxTotauxDesVentes` · action · fourni
- `LireLesTotauxDesVentes` · lecture · fourni
- `totaux_ventes_jour` · table de totaux · fourni
- `totaux_ventes_taux_jour` · table de totaux · fourni
- `totaux_produits_jour` · table de totaux · fourni
- `totaux_clients_jour` · table de totaux · fourni
- `DernieresVentes` · lecture · fourni
- `FacturesAEncaisser` · lecture · fourni
- `PreuvesEtVisasASuivre` · lecture · fourni
- `FactureEmise` · événement · fourni
- `factures_chercher_par_nom` · fonction de la base · fourni
- `factures_ventes_et_achats_du_cabinet` · fonction de la base · fourni
- `factures_tenue_par_mon_cabinet` · fonction de la base · fourni
- `lignes_facture_ventes_et_achats_du_cabinet` · fonction de la base · fourni
- `factures_honoraires_de_la_mission` · fonction de la base · fourni
- `statistiques_documents_par_jour` · fonction de la base · fourni
- `CompterFacture` · action · pris à societe/fonctions-et-options
- `GardeDesFonctions` · garde · pris à societe/fonctions-et-options
- `TvaDeLaPeriode` · lecture · pris à societe/tva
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
- `fuseau_du_territoire` · fonction de la base · pris à commun/tables-de-la-base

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

Fichiers gardés et adaptés, un à un, et ce qui s'écrit neuf : `factures.donnees-4.md`, « Code existant repris ».

## 7. Tests

Chaque cas a son test ciblé ; la CI les passe tous. Les cas, un à un : `factures.donnees-4.md` (actions, isolation, cabinet, concurrence), chaque fiche de table et `factures.ecrans-2.md`, « Tests en navigateur ». Fichiers de chaque sorte : ces deux annexes. Le SQL des fiches est essayé sur une base PostgreSQL 18 jetable (`factures.donnees-4.md`, « Essai du SQL »).

## 8. Lot

- L21 · Factures et clôture du jour (dépend de L13, L15, L16, L17, L20 ; suit L91 pour le contrat des tables de totaux) : liste, Créer Facture, fiche, émission, numérotation, quatre tables de totaux, compte des factures du jour, preuves, détaxe, régularisation, ticket transformé, facture à un professionnel et à une entité publique. Lois à relire avant : S026, S027, S030 (`lois-a-relire.md`:66–70).
- L98 · Factures répétées et bon de livraison (après L21, L25, L27, L13). L99 · Réservation non honorée (après L21, L22, L25, L30, L31).
- Lots qui ajoutent à ces écrans les gestes de leur partie : `factures.ecrans.md`, « Gestes ajoutés par d'autres lots ».
- cahier/5 L83 (« quatre formules ») ne s'applique plus : `factures.ecrans.md`, « Fonctions et forfait ».

## 9. Points ouverts

1. Trou : tables des factures répétées (`documents-de-vente.md`:117, :119), hors du découpage. Proposition : `modeles_repetes`, `lignes_modele_repete`, `preparations_modele_repete` (unique (etablissement_id, modele_repete_id, date_prevue)), visée par `factures.preparation_modele_repete_id`, à cette partie, au lot L98.
2. Trou : état de preuve « dans une ligne à part » (`territoires-et-ventes-hors-de-france.md`:97), « Régularisée » comprise. Proposition : `etats_preuve_facture` (`a_fournir`, `incomplete`, `prouvee`, `regularisee` ; `echeance`), une ligne par facture exonérée, unique (etablissement_id, facture_id), à cette partie, écrite par `AjouterPreuveOperationAction` et l'annulation d'une preuve, lue par `PreuvesEtVisasASuivre` ; déjà proposée par etablissement/tableau-de-bord (`tableau-de-bord.tables-proposees.json`), reprise telle quelle.
3. Trou : pièce facultative d'une preuve ou d'un bordereau (`territoires-et-ventes-hors-de-france.md`:96). Proposition : `pieces_preuve_operation` et `pieces_bordereau_detaxe`, à cette partie, comptées par `compte_dans_la_place`.
4. Trou : régularisation de la TVA au visa (`territoires-et-ventes-hors-de-france.md`:106). Proposition : `regularisations_detaxe`, à cette partie, écrite dans la transaction du visa, lue par `TvaDeLaPeriode`.
5. Trou : remboursement de la détaxe au voyageur, opération de caisse à part (`paiements-et-avoirs.md`:66 ; jeton : `territoires-et-ventes-hors-de-france.md`:107). Proposition : `remboursements_detaxe` à etablissement/paiements, par `RembourserLaDetaxe`, visant le bordereau par (etablissement_id, bordereau_detaxe_id).
6. Trou : chantiers et situations (`hebergement-chantiers-location.md`:66, :67). Proposition : `chantiers` à etablissement/chantiers ; colonnes `factures.chantier_id`, `factures.numero_situation`, `lignes_facture.avancement_cumule` (L32).
7. Trou : hébergements et séjours (`hebergement-chantiers-location.md`:38, :54). Proposition : `hebergements` à etablissement/taxe-de-sejour, `sejours` à etablissement/sejours-en-cours (L31).
8. Trou : attestations d'assurance de la société et établissements couverts (`hebergement-chantiers-location.md`:92, `isolation-et-lectures.md`:39). Proposition : `attestations_assurance`, `attestations_assurance_etablissements` (niveau société) à societe/identite, qui les dépose ; etablissement/attestations-d-assurance les lit.
9. Trou : trace d'une reprise des totaux de la nuit, pour le message de 30 jours (`vitesse-et-tables-de-totaux.md`:19). Proposition : `reprises_totaux` à etablissement/tableau-de-bord (L91), déjà proposée par elle (`tableau-de-bord.tables-proposees.json`).
10. Trou : « Redéposer » n'est pas dans la liste des jetons (`demandes-repetees.md`:18 ne nomme que la retransmission) et les droits de E2 et E3 ne sont pas dits. Proposition, appliquée à E2 : un jeton, une ligne au journal d'audit, les droits de la relance (`facture-electronique.md`:111).
11. Trou : les `paths` de la partie attrapent les fichiers `FactureAchat*` de etablissement/factures-d-achat et les listeners d'avoir de etablissement/avoirs. Proposition : un motif plus étroit au découpage.
12. Question : un avoir total sur une facture à retenue de garantie (12 000,00 €, retenue 600,00 €, net 11 400,00 €) donnerait un restant dû de −600,00 €, faux trop-perçu. (a), appliquée en attendant et essayée : la part de l'avoir qui couvre la retenue l'éteint dans `retenue_creditee`, écrite par `ReporterReglement`, sous `factures_retenue_bornee` ; (b) : l'avoir ne porte que sur le net, la retenue restant due.
13. Question : recherche « contient » : `tables-de-la-base.md`:106 (index par trigrammes lu par une fonction) et :141 (politique du rôle des migrations limitée aux lignes de sa règle) ne tiennent pas ensemble. (a), appliquée et essayée : `factures_recherche_par_nom` `USING (true)`, la fonction filtrant elle-même l'établissement du contexte ; (b) : un quatrième rôle propriétaire de la seule recherche, contraire aux trois rôles de `tables-de-la-base.md`:160.
14. Question : preuves d'opération hors de l'établissement : ni « Ventes et achats » de l'espace de la société (`isolation-espace-de-la-societe.md`:41) ni celle d'un cabinet (`isolation-cabinets.md`:23) ne les nomment. (a), appliquée en attendant : aucune lecture hors de l'établissement ; (b) : les ajouter aux pièces de ces deux lectures (le cabinet par une fonction de la base).
15. Trou : valeurs de `totaux_ventes_taux_jour.nature` (biens, services, marge, oss, exonere, autoliquide, hors_champ), qu'aucune règle ne fixe. Proposition, appliquée : ces sept valeurs, à confirmer par declaration-de-tva et facture-electronique, qui les lisent.
16. Trou : noms des rôles (`piliqi_migrations`, `piliqi_app`, `piliqi_controle`), des réglages de la base et des fonctions communes (`garde_ajout_seul`, `garde_auteur_de_l_etablissement`, `jour_de_l_etablissement`, `sans_casse_ni_accents`). Proposition : commun/tables-de-la-base les fixe ; demandés dans `factures.noms.tsv`.
17. Trou : noms supposés des tables du cabinet que lisent les fonctions hors portée (case `factures` de `autorisations_cabinet`, état `actif` de `liens_cabinet`, `dossiers_cabinet.client_id`, rôles de `equipes_dossier`) et page de « Ventes et achats ». Proposition : leurs parties les nomment, avec leurs politiques du rôle des migrations.
18. Trou : ordre de création : `lettres_mission` (cabinet/mission, rang 56 de `donnees/tables-ordre.txt`) doit précéder `factures` (rang 26), dont `factures_lettre_mission_fk` la vise. Proposition : refaire `tables-ordre.txt` avec cette clé (ses dépendances le permettent).
19. Trou : valeur `soins_therapeutiques` du motif d'exonération (E21.4), à nommer par sa partie. « Je vends moi-même ici » est `etablissements.proprietaire_vend` (societe/etablissements, cahier/2), non une colonne d'`affectations`.
20. Trou : `CompterPiece` est au registre avec la signature « compte une pièce reçue (place des documents) » ; cette partie l'appelle pour une pièce du jour de `totaux_pieces_jour` (`vitesse-et-tables-de-totaux.md`:37). Proposition : etablissement/factures-d-achat corrige la signature, la place des documents restant à `compte_dans_la_place`.
21. Trou : décision de l'éditeur, pas encore dans les règles : le paiement par un lien Stripe sort des fonctions payantes et entre dans le forfait, à 0,20 € HT par transaction pour tous (clients d'un cabinet hors de PILIQI compris), commissions montrées dans l'espace de l'éditeur ; `abonnements-formules.md`:26 et :31 font encore de « Paiement par lien » une fonction. Proposition : le plan suit les règles en vigueur jusqu'à leur changement ; alors K1 perd la garde `GardeDesFonctions` et son message, sans montant de commission dans l'établissement, comptée par etablissement/lien-de-paiement ou etablissement/paiement-en-ligne.
22. Question : onglets Tous, Actifs, Suspendus, Arrêtés des modèles répétés : N26.5 (390 pixels) les montre, N6.13 (1280 pixels) non, et aucune règle ne les fixe (`ecrans.md`:36 ne dit que les cartes au téléphone). (a), appliquée en attendant : ces quatre onglets aux deux largeurs, la liste lue par `(etablissement_id, etat, prochaine_date, id)` ; (b) : aucun onglet. Écarts N26.5 et N6.13 de `factures.ecrans-2.md`.
23. Trou : le client comptoir est une fiche (`catalogue.md`:61–64), mais aucune règle ne dit s'il entre dans `totaux_clients_jour` (`vitesse-et-tables-de-totaux.md`:27), qui sert au cumul d'un client identifié (`catalogue.md`:83). Proposition, appliquée dans l'essai, à tester en Pest sur `AjouterAuxTotauxDesVentes` : il n'y entre jamais (cette action saute sa fiche, `app:verifier-totaux` aussi), ses ventes comptant dans les autres totaux.
24. Trou : la requête datée de l'auteur (`factures.donnees.md`) demande à etablissement/equipe-de-l-etablissement d'écrire l'affectation d'un changement de rôle avec `created_at` non nul (nul dans cahier/2, il cacherait un défaut), `clock_timestamp()` pris après le verrou `FOR UPDATE` du compte : avec `now()`, une écriture faite pendant le changement est signalée à tort (essayé). Proposition : ainsi.
