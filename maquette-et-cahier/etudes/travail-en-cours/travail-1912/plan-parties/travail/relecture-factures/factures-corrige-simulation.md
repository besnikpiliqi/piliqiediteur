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

# Factures · etablissement

La page « Factures » du panneau d'un établissement (route `factures`) : les factures, leur création et leur émission, les factures répétées, le ticket transformé, le bon de livraison, la réservation non honorée, les preuves, la détaxe, la régularisation, et la fiche d'où partent les gestes d'autres parties (encaisser, avoir, envoyer, lien de paiement, transmission). La partie possède la numérotation de tous les documents de l'établissement (`sequences_documents`) et les quatre tables de totaux des ventes. Elle n'écrit jamais dans la table d'une autre partie : elle appelle l'action de la partie qui la possède, dans sa propre transaction quand la règle le veut.

À lire aussi : `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/documents-de-vente`, `commun/calcul-des-ventes`, `commun/tva-sur-la-marge`, `commun/ventes-hors-de-france`, `commun/versions-des-regles-fiscales`, `commun/demandes-repetees`, `commun/encaissements`, `commun/journee-de-caisse`, `commun/hebergement`, `commun/chantiers`, `commun/stock`, `commun/lien-de-paiement`, `commun/a-faire`, `commun/lecture-seule-et-fermeture`, `commun/facture-electronique`, `commun/tables-de-la-base`.

## 1. Boutons qui ouvrent la partie

- « Factures », entrée du menu du panneau de l'établissement, dans le menu de chaque rôle, aussi dans l'établissement d'un cabinet. Elle se montre à qui a `facture.view` dans cet établissement.
- Accès aux gestes de vente : le responsable, le vendeur, le propriétaire seulement là où il a coché « Je vends moi-même ici » (« Je facture moi-même ici » dans un cabinet), l'administrateur ou l'observateur seulement avec les autorisations de vente cochées (`comptes-et-equipe.md`:33, :38, :54 ; `tableau-de-bord.md`:13). Un vendeur ne voit que ses factures, sauf avec « voir celles de toute l'équipe » (`tableau-de-bord.md`:14).
- Un compte d'un cabinet n'ouvre jamais la page d'un établissement de son client, ni l'expert-comptable déclaré (`cabinets.md`, « Ce que voit un cabinet »).
- Elle s'ouvre aussi depuis etablissement/hebergement (réservation non honorée, séjour), et chacune de ses fiches revient à la liste par le fil d'Ariane « Factures ».

## 2. Règles

<!-- RÈGLES -->

## 3. Écrans

Les 47 écrans, leurs 159 pages, qui les voit, leurs états et chacun de leurs 607 boutons (571 relevés dans la maquette, 36 trouvés en relisant les pages ; 53 viennent de pages d'autres parties) sont dans l'annexe `factures.ecrans.md`, rangés en 59 familles (effet, droit, écriture, jeton, journal d'audit).

### Liste des factures (E6.2, E9.3, F6.12, N26.20, N7.5 ; E26.5 au téléphone)

- Factures et tickets de l'établissement, par pages de 10, 25, 50 ou 100, chaque tri, filtre (Statut, Période, Vendeur, Nature) et la recherche par numéro servis par un index ; un numéro d'un autre établissement donne « Aucun document ne porte ce numéro. » (`isolation-et-lectures.md`). Une ligne se désigne par son uuid.
- Tuiles : « Ventes » (mois en cours, net des avoirs, sans brouillon) lue dans `totaux_ventes_jour` ; « À émettre » sur l'index partiel des brouillons ; « À encaisser » et « En retard » lues dans `totaux_a_encaisser` de etablissement/paiements (`vitesse-et-tables-de-totaux.md`:34), le retard calculé à la lecture. Pour un vendeur sans « voir celles de toute l'équipe », ses seuls chiffres.
- Établissement fermé, société en lecture seule ou compte sans la vente : la liste se lit, sans « Nouvelle facture » (E6.2, N7.5). Puces « Transformé », « Chèque impayé », colonne « Transmission » quand la société émet par la plateforme.

### Créer Facture (E4.4 et ses variantes de l'annexe)

- Un seul formulaire, qui varie avec l'activité, le client et le territoire : client cherché ou créé (fenêtre rapide E4.4), adresses de livraison et de facturation, référence du client, champs d'une entité publique, natures d'opération et mentions, pays ou territoire, lignes de produits, de services, de débours (sans TVA ni remise) et exonérées (motif), remise sur le total, acomptes à déduire, nuitées (fenêtre « Séjour » de etablissement/hebergement), situation de chantier, « Sur place » ou « À emporter », vente sans fiche nominative. Les lignes changent à l'écran sans appel au serveur ; rien ne s'écrit avant « Créer ».
- Le circuit que prendra la facture se lit du client choisi (E9.5) ; une société obligée mais non connectée à la plateforme émet après l'alerte de la règle.
- « Créer » enregistre le brouillon, sans numéro, ni total, ni compte (`documents-de-vente.md`:25, :121 ; `CreerFactureAction`) ; « Émettre » et « Émettre et encaisser » du brouillon (`ViewFacture`) l'émettent. Ces boutons ne sont pas dessinés : section 9, point 4.

### Émission (« Émettre » et « Émettre et encaisser » d'un brouillon, M3, et la facture de T1, Y2, E4)

Dans une seule transaction, dans cet ordre :

1. Le jeton d'émission, lié au contenu de la demande, s'inscrit dans `actions_traitees` par l'action de commun/demandes-repetees ; un jeton déjà traité rend la même réponse sans rien écrire.
2. Gardes : société validée et régime de TVA choisi, établissement ouvert et société hors lecture seule, compte autorisé à vendre ici (propriétaire : « Je vends moi-même ici »), jamais un compte d'un cabinet chez un client ; activité de l'établissement pour la nature (biens seulement s'il vend des articles, `territoires-et-ventes-hors-de-france.md`:46 ; réservation non honorée seulement en « Hébergement » ou « Restauration », `hebergement-chantiers-location.md`:60).
3. Relecture : le brouillon, le client dans l'établissement actif (adresse exigée), chaque produit, service et article fabriqué ; la facture à un professionnel exige l'identité légale complète (`documents-de-vente.md`:45).
4. Verrou de la série « FAC » de l'établissement dans `sequences_documents` (`SELECT … FOR UPDATE`), numéro suivant, sans trou.
5. Calcul unique, ligne par ligne, en centimes entiers (commun/calcul-des-ventes), jamais refait ensuite ; client, émetteur et nature figés.
6. Écriture de `factures` (`numero`, `statut` « émise », `total_ht`, `total_tva`, `total_ttc`, date d'émission au calendrier du territoire, échéance : 30, 50 ou 60 jours pour une entité publique, `documents-de-vente.md`:50) et de `lignes_facture`.
7. Tables de totaux de la partie, par `RegistreDesTotaux` (`INSERT … ON CONFLICT … DO UPDATE`), jour du calendrier de l'établissement : `totaux_ventes_jour` (établissement, jour, vendeur ; HT et TTC, nombre de factures, particuliers ou professionnels, articles ou services, coût de sortie, sans débours, taxe de séjour ni dépôts), `totaux_ventes_taux_jour` (territoire, taux, nature, dont `oss` et `marge`), `totaux_produits_jour`, `totaux_clients_jour` (`vitesse-et-tables-de-totaux.md`:22–27).
8. Par l'action de leur partie : le compte des factures du jour (societe/fonctions-et-options, ci-dessous), `totaux_a_encaisser` (etablissement/paiements), `mouvements_stock` (etablissement/produits), l'écriture générée (`comptabilite.md`:26), `totaux_pieces_jour` (etablissement/factures-d-achat), la transmission ou l'e-reporting (societe/facture-electronique).
9. Ligne au journal d'audit de la société (`emails-audit-fichiers.md`:38).
10. Après la validation de la transaction seulement : l'événement `FactureEmise`, le PDF, l'envoi à la plateforme.

Refus, chacun en alerte claire, rien d'écrit : identité légale incomplète, client sans adresse, travaux au taux réduit sans certification ni cas permis, travaux sans attestation décennale en vigueur, vente à distance sans inscription au guichet unique (message de `guichet-unique-oss.md`:87, sans montant), quantité sans stock sans l'autorisation, prix de réservation dépassé (`hebergement-chantiers-location.md`:61), document d'un autre établissement (refusé comme absent). L'entité publique sans n° d'engagement ni code service avertit sans bloquer (`documents-de-vente.md`:48) ; une vente de 10 000 € ou plus en « Objets d'occasion » avertit sans bloquer (`activites-et-limites.md`:61, E12.6) ; la vente à distance avertit à 8 000 € (`territoires-et-ventes-hors-de-france.md`:73, `isolation-espace-de-la-societe.md`:29).

### Factures du mois et fonctions : ce que voit l'établissement

- Le compte des factures (`abonnements-formules.md`:39) s'écrit dans la transaction d'émission, sous le verrou de la série, dans une table de totaux par jour de l'établissement (`abonnements-formules.md`:40 ; `vitesse-et-tables-de-totaux.md`:18), par l'action de societe/fonctions-et-options, qui possède ces règles. Compte : une facture de la série « FAC », une facture faite d'un ticket payé (T1). Ne comptent pas : la facture d'acompte, l'avoir (dont celui de T1 et de E4), la facture qui remplace une facture annulée par un avoir (E4 « Annuler et refaire », Y2 « Régulariser la vente »), le ticket, le devis, le reçu, ni une facture émise un jour où la société est suspendue ou résiliée ou un jour non compté ; le compte ne baisse jamais.
- L'établissement ne lit jamais ce compte et ne montre ni nombre, ni prix, ni alerte : les 20 factures comprises (`abonnements-formules.md`:19), les factures en plus par dizaines et chaque facture au-delà (:33), le devis au-delà de 500 par mois (:34) et les alertes à 80 %, au nombre et au-delà (:41) ne se lisent que dans l'espace de la société (`tableau-de-bord.md`:59). Rien ne s'arrête au-delà du nombre (`abonnements-formules.md`:35 ; `abonnements.md`:74). Seule la tâche du mois lit le compte par jour (`abonnements.md`:92).
- Fonction « Paiement par lien » (`abonnements-formules.md`:26) : « Lien de paiement » (K1) et ses gestes appellent la garde commune de societe/fonctions-et-options, qui lit les fonctions de la société prises ce jour-là dans la transaction du geste (`abonnements-formules.md`:31, :55) ; cette lecture depuis un établissement n'est pas citée parmi les lectures permises (section 9, point 12). Sans elle : « « Paiement par lien » n'est pas dans votre abonnement. » et « Ajoutez-la dans l'espace de la société, page « Abonnement ». », sans bouton ni montant ; le geste est refusé avec le même message. Dans l'établissement d'un cabinet, la garde ne refuse ni ne cache rien tant que sa page dédiée n'est pas faite (`abonnements-formules.md`:27, :31). Aucun autre bouton de la partie ne dépend d'une fonction ; la caisse et les factures sont dans le forfait.
- Une pièce jointe à une preuve ou à un bordereau compte dans la place des documents : le contrôle de societe/abonnement ne rend que oui ou non, et le refus suit `place-des-documents.md`:18, sans chiffre.

### Autres écrans

- Fiche (E6.3 et ses variantes de l'annexe) : en-tête, lignes, paiements, envois, circuit et état de transmission, acomptes déduits, garantie légale ; chaque geste montré selon le droit (sans `avoir.creer`, pas d'« Avoir », F6.10).
- Transformer en facture (N6.1) : seul le client se saisit ; refus du ticket dû, déjà transformé, repris par un avoir, avec bordereau, client sans adresse.
- Modèles répétés (N6.13, N6.14, N26.5) et « À émettre » (N6.15) ; bon de livraison (N7.12, N7.13) imprimé sans appel au serveur ; preuves (N7.4), détaxe (N7.6), régularisation (N7.7) ; transmission (E9.3, C9.1, N9.7).
- La tâche de préparation des modèles (toutes les heures, `documents-de-vente.md`:119) écrit chaque brouillon par l'action de création du brouillon de cette partie, dans le contexte de chaque établissement, filtrée par lui.

### Tenue et contrôle des tables de totaux

- Écrites seulement dans la transaction du geste (émission ici ; avoir par etablissement/avoirs, qui appelle `RegistreDesTotaux` de cette partie), jamais recalculées ; une annulation de la transaction n'en laisse rien.
- `app:verifier-totaux` (L91), chaque nuit, hors de 2 h à 3 h heure de Paris, un établissement à la fois : compare chaque jour à ses documents, refait sous verrou un total en écart sans recalculer la TVA, le vérifie de nouveau ; la page qui le montre dit pendant 30 jours le message de `vitesse-et-tables-de-totaux.md`:19 ; un échec va aux journaux du système de l'éditeur.

## 4. Données

Voir les annexes `factures.donnees.md`, `factures.donnees-2.md` et `factures.donnees-3.md` (tables de la partie, d'autres parties, champs des écrans). Tables encore sans nom : section 9, points 1 à 3.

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

Dans l'établissement de son cabinet, facturent le propriétaire avec « Je facture moi-même ici » et le membre à qui il coche « Facturer » (`cabinets.md`:25) ; ni ticket, modèle répété, « À émettre », transformation, vendeur, détaxe, bon de livraison ni réservation non honorée (`cabinets.md`:100) : leurs routes rendent 404.

## 6. Code existant repris

D'après `cahier/8-reprise-du-code-existant/` (`app-domain-facturation.md`, `app-filament.md`, `database.md`, `tests-*.md`) : 99 fichiers suivent les `paths` de la partie, 89 à adapter et 10 à garder, aucun à remplacer ni à retirer (lots : 72 en L01, 17 en L21, 5 en L17, 4 en L23, 1 en L29).

- Gardés en L21 : `Enums/CategorieOperation.php`, `Enums/StatutFacture.php`, `Events/FactureEmise.php`, `Exceptions/NatureOperationRefuseeException.php`, `Listeners/DecrementerStockApresEmissionFacture.php`, `tests/Unit/StatutFactureTest.php` ; hors des `paths`, `FigeLeClient`, `VentileLaTvaParTaux`, `MiseEnPageA4`, `TableauDesLignes`, `CopieClient`, `GardesDesDocumentsEmis`.
- Adaptés en L21 : `Actions/EmettreFactureAction.php` (refus de l'émission du propriétaire sans « Je vends moi-même ici »), `Facture`, `LigneFacture`, `FactureResource` et ses quatre pages, `FicheDUnDocument`, `SelecteurDeClients`, `SelecteurDeProduits`, `Emetteur`, les migrations de `factures` et `lignes_facture`.
- Adaptés en L01 (« magasin » devient « établissement ») : les autres fichiers de la liste, dont les actions, les modèles `BordereauDetaxe`, `PreuveOperation`, `SequenceDocument`, `VisaDetaxe`, `FacturePolicy.php`, les migrations et les tests de `tests/Feature/Facturation`, `tests/Feature/Filament` et `tests/Browser/Parcours`.
- Rien n'existe pour les modèles répétés, le bon de livraison, la réservation non honorée, le compte des factures ni les quatre tables de totaux : tout s'écrit neuf.

## 7. Tests

Chaque cas a son test ciblé ; la CI les passe tous. Fichiers sous `tests/Feature/Facturation`, `tests/Feature/Filament`, `tests/Browser` et le groupe `concurrence`.

- Émission : facture à un particulier, à un professionnel, à une entité publique ; chaque élément de l'identité légale manquant refusé un à un, capital exigé pour chaque forme commerciale, n° de TVA absent accepté en franchise et à Saint-Martin, Saint-Barthélemy, Saint-Pierre-et-Miquelon ; entité publique sans n° d'engagement : avertie et émise ; échéance 30, 50, 60 jours ; date de la livraison imprimée même le jour de l'émission ; refus de chaque garde de l'étape 2 (société non validée, sans régime, établissement fermé, lecture seule, propriétaire sans la case puis avec, administrateur sans puis avec les autorisations, compte d'un cabinet) ; montants en centimes, arrondi à la ligne ; PDF A4 « Page x sur y », « Duplicata » réimprimé, « Copie » envoyé par e-mail à Saint-Martin seulement (`documents-de-vente.md`:101).
- Formulaire : débours sans TVA ni remise, hors des ventes ; ligne exonérée et son motif imprimé ; remise sur le total répartie au prorata, jamais sur un débours (`prix-et-tva.md`:77) ; acomptes déduits ; réparation à 999,99 € TTC au taux réduit, à 1 000,01 € sans certification au taux normal (1 000,00 € : section 9), travaux d'urgence à 10 %, attestation du client (`prix-et-tva.md`:64) ; ligne décennale sans attestation en vigueur refusée, avec acceptée ; circuit lu du client (E9.5) ; vente en « Objets d'occasion » de 9 999,99 € sans avertissement, de 10 000,00 € avertie ; vente à distance à 7 999,99 € sans avertissement, à 8 000,00 € avertie, cumul porté à 10 000,00 € accepté, à 10 000,01 € refusé, puis accepté une fois l'inscription au guichet unique notée (N7.14).
- Numérotation : premier numéro d'une série, numéros consécutifs sans trou, série propre à chaque établissement ; un refus après le verrou ne consomme pas de numéro.
- Jour : émission à 23:59 et à 00:00 au calendrier de Paris, des Antilles et de La Réunion, instant gardé en UTC, jour du total et du compte des factures celui du territoire.
- Brouillon : ni dans « Ventes », ni dans un total, ni dans le compte des factures ; compté dans « À émettre » ; supprimé d'un geste ; avec `facture.create` sans `facture.emettre`, enregistré, émission refusée.
- Factures répétées : jour 1 et 28 acceptés, 0 et 29 refusés ; « dernier du mois » en février (28 et 29 jours), en avril et en mai ; fin par date (la veille, le jour, le lendemain) et par nombre (n-ième préparée, n+1-ième non) ; période à échoir et échue (brouillon du 03/12 pour le 03/12 au 02/01) ; tâche lancée deux fois le même jour : un brouillon ; trois jours manqués : trois brouillons ; brouillon supprimé jamais refait ; rien dans une société non validée, en lecture seule ou un établissement fermé ; client archivé, anonymisé, « Utilisation limitée », fiche archivée, auteur sans droit : rien et « Modèle répété à revoir » ; client comptoir refusé ; prix fixé par un vendeur sans `vente.remises_et_prix` refusé ; « Émettre la sélection » de trois brouillons dont un à prix fixé : deux émis, un refusé avec sa raison ; jamais supprimé.
- Ticket transformé : payé en entier, refusé avec 0,01 € dû, déjà transformé, avoir partiel, bordereau ; mêmes lignes, prix, taux et totaux ; avoir d'annulation jamais remis ; TVA d'aucune période changée ; e-reporting : la vente comptée une fois ; facture comptée dans les factures du mois.
- Bon de livraison : quantité égale à celle du document acceptée, plus une refusée à l'écran, zéro et négative refusées ; sans bien, pas de bouton ; aucun appel au serveur ; rien de gardé.
- Réservation non honorée : permise en « Hébergement » et « Restauration », refusée ailleurs ; prix égal à celui de la réservation accepté, un centime de plus refusé ; 120,00 € TTC à 10 % donne 10,91 € de TVA ; acompte de 50,00 € : reste dû 70,00 € ; acompte de 150,00 € : avoir d'acompte de 30,00 € ; aucune ligne « Taxe de séjour ».
- Preuves : date du jour acceptée, du lendemain refusée ; « Établie par » exigé ; preuve déjà notée refusée ; annulation sans motif refusée ; export : orange le 30e jour, rouge le 31e ; régularisation proposée le 150e jour, pas le 149e ; preuve notée pendant que la fenêtre de régularisation est ouverte : rien d'émis ; TVA en plus acceptée par le client ; avoir et facture de régularisation non comptés.
- Détaxe : 100,00 € avertit, 100,01 € non ; tickets du 3e jour calendaire acceptés, du 4e refusés ; ticket dû refusé ; numéro de bordereau en double refusé ; visa le dernier jour du 3e mois accepté, le lendemain refusé avec la phrase de la règle ; visa avant le dernier ticket refusé ; un seul visa par bordereau ; visa dans une société suspendue accepté ; remboursement au voyageur et visa inscrits au journal d'audit.
- Transmission : « Annuler et refaire » après 213 et 210 (avoir interne jamais transmis, nouvelle facture non comptée) ; redépôt avec code de routage vide refusé ; « Retransmettre » seulement après ROUTAGE_ERR ; relance par le propriétaire et l'administrateur coché, refusée au responsable.
- Factures comptées : facture +1, ticket transformé +1, acompte 0, avoir 0, « Annuler et refaire » 0, régularisation 0, ticket 0 ; jour de suspension 0, jour non compté 0 ; un avoir ne fait jamais baisser le compte ; aucune page ni aucun message d'un établissement ne montre ce compte, un prix ou une alerte ; à la 21e facture d'une société au forfait, l'émission passe.
- Fonction « Paiement par lien » : prise, « Lien de paiement » se montre et crée ; non prise, page et geste refusés avec le message, sans montant, rien d'écrit ; ajoutée, utilisable le jour même ; retirée, ouverte jusqu'au 1er du mois suivant ou la fin de l'année payée, un lien déjà envoyé restant payable ; jamais refusée dans l'établissement d'un cabinet.
- Tables de totaux : chaque émission met à jour les quatre tables, débours et taxe de séjour exclus ; transaction annulée : aucun total ; contrôle de la nuit : écart créé à la main, refait, message montré le 30e jour et plus le 31e ; contrôle échoué signalé.
- Isolation : deux sociétés, deux établissements d'une société : liste, fiche, PDF, modèle, brouillon, preuve, bordereau d'un autre rendent la même page 404 ; recherche d'un numéro d'un autre : « Aucun document ne porte ce numéro. » ; client, produit, ticket d'un bordereau ou modèle d'un autre refusés comme absents ; un vendeur ne voit ni les factures, ni les tuiles, ni les modèles, ni les brouillons des autres sans `facture.view_toutes` ; requête directe sur une autre ligne sous RLS : aucune ligne ; clé composée vers un autre établissement refusée par la base ; `app:verifier-isolation` couvre chaque table de la partie.
- Cabinet : propriétaire sans « Je facture moi-même ici » refusé ; membre sans puis avec « Facturer » ; chaque route de `cabinets.md`:100 en 404 ; provision sur la lettre de mission en vigueur acceptée, sur une remplacée refusée ; cabinet lié : lien terminé ou autre cabinet, aucune ligne ; recherche : 2 caractères, début du nom ; 3, « contient ».
- Concurrence (groupe `concurrence`) : même jeton deux fois, une facture ; deux émissions en même temps, deux numéros consécutifs et compte +2 ; émission pendant la clôture du jour ; deux transformations du même ticket, une seule ; deux visas, un seul ; deux « Émettre la sélection », chaque brouillon émis une fois ; deux tâches de préparation, un brouillon ; suspension du modèle pendant la préparation ; preuve notée pendant la régularisation.
- Navigateur (`tests/Browser`) : chaque geste de chaque écran de l'annexe, à 1280 et à 390 pixels, clair et sombre : tuiles, onglets, tris, colonnes, bulles et lignes du formulaire sans requête au serveur ; « Créer », « Créer & Ajouter un autre » ; chaque fenêtre fermée sans rien écrire ; impression du bon de livraison sans requête ; chaque refus en alerte claire.

## 8. Lot

- L21 · Factures et clôture du jour (dépend de L13, L15, L16, L17, L20 ; suit L91 pour le contrat des tables de totaux) : liste, Créer Facture, fiche, émission, numérotation, quatre tables de totaux, compte des factures du jour, preuves, détaxe, régularisation, ticket transformé, facture à un professionnel et à une entité publique. Lois à relire avant : S026, S027, S030 (`lois-a-relire.md`:66–70).
- L98 · Factures répétées et bon de livraison (après L21, L25, L27, L13). L99 · Réservation non honorée (après L21, L22, L25, L30, L31).
- Lots qui ajoutent à ces écrans les gestes de leur partie : L22 paiements, L24 caisse, L27 envois et relances, L30 restauration, L31 hébergement, L32 chantiers, L39 factures électroniques émises, L43 objets d'occasion, L45 guichet unique, L82 lien de paiement, L95 garantie légale, L97 devis signé hors de l'établissement.

## 9. Points ouverts

1. Compte des factures du jour : la table n'a ni nom ni partie (`abonnements-formules.md`:40, `vitesse-et-tables-de-totaux.md`:18, cahier/5 L21 et L91). Recommandation (a) : `totaux_factures_jour` (établissement, jour) et sa ligne de société pour une facture reçue « À attribuer », à societe/fonctions-et-options, écrite par son action dans la transaction d'émission. (b) : à cette partie.
2. Tables du modèle répété : absentes de cahier/2 et de `tables-par-partie.tsv` (cahier/5 L98). Recommandation (a) : `modeles_repetes`, `lignes_modele_repete`, `preparations_modele_repete` (unique (etablissement_id, modele_repete_id, date_prevue)), à cette partie, `BelongsToEtablissement`, clés composées, dans `app:verifier-isolation`.
3. État de preuve « dans une ligne à part » (`territoires-et-ventes-hors-de-france.md`:97) : sans table. Recommandation (a) : une table de cette partie, une ligne par facture exonérée, unique (etablissement_id, facture_id).
4. Brouillon : `documents-de-vente.md`:25 et :121 veulent un brouillon saisi à la main, que « Créer » enregistre sans l'émettre, mais aucune image ne montre « Émettre », « Émettre et encaisser », « Modifier » ni « Supprimer le brouillon » sur un brouillon, et les notes de E8.3 et E4.10 font de « Créer » l'émission. De même pour « Modifier » un modèle (N6.14), « dernier du mois » et la période à échoir ou échue (`documents-de-vente.md`:117, :118). Recommandation (a) : dessiner ces boutons et faire accepter l'image avant de les coder.
5. Remboursement de la détaxe (X4) : jeton et journal d'audit dits (`territoires-et-ventes-hors-de-france.md`:107), table et partie non dites ; `bordereaux_detaxe` n'a que `facture_id`, sans les tickets couverts ni leur TTC figé, et `preuves_operation` n'a pas la pièce. Recommandation (a) : remboursement écrit par etablissement/paiements, visant le bordereau par (etablissement_id, bordereau_id) ; une table des tickets du bordereau et la pièce, à cette partie.
6. « Redéposer » n'est pas dans la liste des jetons (`demandes-repetees.md`:18 ne nomme que la retransmission) ; les droits de E2 et E3 ne sont pas dits. Recommandation (a) : un jeton et une ligne au journal d'audit, les droits de la relance (`facture-electronique.md`:111).
7. N26.5 (téléphone, onglets Tous, Actifs, Suspendus, Arrêtés) et N6.13 (sans onglets) montrent la même liste. Recommandation (a) : un seul écran avec ces onglets, N26.5 étant sa largeur de 390.
8. Cibles fausses de la maquette : « Voir <n°> » de N7.5 vers l'aperçu d'un e-mail, « Encaisser » de E12.6 vers l'écran de l'occasion. Recommandation (a) : le code ouvre la fiche et la fenêtre « Encaisser ».
9. Formules : aucune page de la partie n'en nomme (la « formule à prix unique » de E8.3 est une offre d'hébergement) ; cahier/5 L83 (« quatre formules ») n'est pas suivi.
10. cahier/2 `factures` n'a pas de colonnes pour l'émetteur figé, la référence du client, le n° d'engagement et le code service, le modèle répété d'origine, la nature « Réservation non honorée », la facture remplacée (E4, Y2) (pour le compte des factures ; seule `facture_rectifiee_id` existe) ni l'état « Régularisée ». Recommandation (a) : les ajouter (annexe `factures.donnees.md`).
11. Les `paths` de la partie attrapent les fichiers `FactureAchat*` de etablissement/factures-d-achat et les listeners d'avoir de etablissement/avoirs. Recommandation (a) : les exclure par un motif plus étroit.
12. Fonctions prises et jour compté lus depuis un établissement : ni `isolation-et-lectures.md`:42 ni `abonnements.md`:87–98 ne citent cette lecture. Recommandation (a) : l'ajouter aux lectures permises, par la seule garde commune, qui rend oui ou non ; cabinet : sa page dédiée (`abonnements-formules.md`:27).
13. Réparation à 1 000,00 € TTC tout juste : `prix-et-tva.md`:64 dit « moins de 1 000,00 € » pour le cas permis et « au-delà » pour le taux normal. Recommandation (a) : taux normal à 1 000,00 € ; taux à trancher par l'éditeur.
14. Points ouverts de `factures.donnees-3.md` (fin du fichier) : 2, 4, 5, 7 à 13.
