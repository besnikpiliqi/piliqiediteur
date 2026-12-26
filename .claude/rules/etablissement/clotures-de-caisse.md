---
paths:
  - "app/Domain/Facturation/**/*{Clotur,TicketZ,JourneesDeCaisse}*"
  - "app/Domain/CaisseSecurisee/**/*{Clotur,TicketZ,JourneesDeCaisse}*"
  - "app/Filament/App/**/*{Clotur,TicketZ,JourneesDeCaisse}*"
  - "app/Policies/*{Clotur,TicketZ,JourneesDeCaisse}*"
  - "tests/**/*{Clotur,TicketZ,JourneesDeCaisse}*"
  - "app/Console/Commands/*Caisse*"
  - "app/Console/Commands/*Cloture*"
  - "resources/views/clotures/**"
  - "database/migrations/*_create_clotures_caisse_table.php"
  - "database/migrations/*_create_clotures_periodes_table.php"
  - "database/migrations/*_create_lignes_cloture_table.php"
---

# Clôtures de caisse

Clôtures du jour (ticket Z), du mois et de l’exercice (route `clotures`) : « Clôturer la journée », clôture automatique, fiche d’une clôture, grands totaux perpétuels, PDF du ticket Z et des clôtures CLM et CLE, fin d’exercice, clôtures finales à la fermeture. La journée de caisse et la clôture du jour sont dans `commun/journee-de-caisse` ; la date de fin d’exercice se lit dans la table de `societe/parametres-fiscaux`.

## Boutons qui l’ouvrent

- « Clôtures de caisse » (entrée de menu) : Menus de la maquette : propriétaire, administrateur, responsable, observateur, propriétaire d’un cabinet (établissement du cabinet). Accès : selon les autorisations d’établissement cochées (« Comptes et équipe ») ; « Clôturer la journée » selon les autorisations (« Caisse et clôtures », « Clôture du jour »).

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Clôturer la journée | E26.5, E6.7, E8.9, F6.1, F6.12, F6.15, N26.20, N6.10 | Confirmé, produit le ticket Z, ferme les caisses restées ouvertes, abandonne les paniers et les tables en attente et refuse toute vente jusqu’à minuit. | `clotures_caisse`, `lignes_cloture`, `sequences_documents`, `clotures_caisse_personnelles`, `paniers_caisse`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `totaux_pieces_jour`, `factures`, `avoirs`, `paiements` | CAC27, CAC34, CAC38, CAC45, CAC87, CPT26 |
| Vérifier la signature | N6.5 | Recalcule l’empreinte et la signature de la clôture et n’écrit que l’alerte d’une rupture. | `alertes_editeur` | CAC64 |

### Sans effet

- Télécharger le PDF

## Tâches

- `clotures_periodes` : clôture d’un mois ou d’un exercice, produite au lendemain de sa dernière clôture du jour (`CAC64`).

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E26.5 | `images-module-1d/images-module-26-E26.5-liste-clotures-telephone` | Clôtures de caisse |
| E6.7 | `images-module-1d/images-module-06-E6.7-clotures-onglets-et-archives`, `images-module-1d/images-module-06-E6.7-fiche-cloture-contenu`, `images-module-1d/images-module-06-E6.7-fiche-cloture-dimanche-a-zero`, `images-module-1d/images-module-06-E6.7-fiche-cloture-documents-et-ereporting` | Clôtures de caisse ; Clôture Z-MTR-2027-000258 ; Clôture ; Ventes et avoirs ; Encaissements ; Grands totaux ; Clôture Z-MTR-2027-000254 |
| E8.9 | `images-module-1d/images-module-08-E8.9-clotures-hebergement`, `images-module-1d/images-module-08-E8.9-clotures-location`, `images-module-1d/images-module-08-E8.9-clotures-restauration` | Clôtures de caisse |
| E9.4 | `images-module-1d/images-module-09-E9.4-fiche-d-une-cloture` | Clôture Z-MTR-2027-000258 ; Clôture ; Ventes et avoirs ; Encaissements ; Ventes aux particuliers, par catégorie ; Encaissements des prestations de services, par taux ; Grands totaux |
| F23.1 | `images-module-23/F23.1-cloture-du-jour-paiement-en-ligne` | Clôture Z-MTR-2027-000258 ; Clôture ; Ventes et avoirs ; Encaissements ; Paiements en ligne de la journée ; Grands totaux |
| F6.1 | `images-module-06/F6.1-clotures-chaque-jour`, `images-module-06/F6.1-clotures-liste-vide` | Clôtures de caisse |
| F6.12 | `images-module-06/F6.12-clotures-sans-encadre-propose` | Clôtures de caisse |
| F6.15 | `images-module-06/F6.15-cloturer-la-journee-confirmation` | Clôtures de caisse |
| F6.16 | `images-module-06/F6.16-fiche-cloture-numero-sur-six-chiffres` | Clôture Z-MTR-2027-000258 ; Clôture ; Ventes et avoirs ; Encaissements ; Grands totaux |
| F6.9 | `images-module-06/F6.9-fiche-cloture-pour-information` | Clôture Z-MTR-2027-000258 ; Clôture ; Ventes et avoirs ; Encaissements ; Grands totaux |
| N26.20 | `images-module-26/N26.20-clotures-caisse-panneau-etablissement-vue-fontai`, `images-module-26/N26.20-clotures-caisse-panneau-etablissement-vue-s-hadd` | Clôtures de caisse |
| N6.10 | `images-module-06/N6.10-clotures-caisse-etablissement-montreuil-vu-s-had` | Clôtures de caisse |
| N6.5 | `images-module-06/N6.5-clotures-de-l-exercice`, `images-module-06/N6.5-clotures-du-mois`, `images-module-06/N6.5-fiche-d-un-exercice`, `images-module-06/N6.5-fiche-d-un-mois`, `images-module-06/N6.5-fiche-d-un-mois-rupture-trouvee`, `images-module-06/N6.5-fiche-d-un-mois-signature-intacte`, `images-module-06/N6.5-fin-anticipee`, `images-module-06/N6.5-mois-en-cours`, `images-module-06/N6.5-pdf-cloture-mois-ou-exercice-clm-cle` | Clôtures de caisse ; CLE-MTR-2027-000001 ; Clôture ; Totaux de la période ; Grands totaux à la fin de la période ; 10 clôtures du mois comptées ; Empreinte et signature ; CLM-MTR-2027-000009 |
| N6.7 | `images-module-06/N6.7-pdf-ticket-z-journee` | Clôture Z-MTR-2027-000258 ; Clôture ; Ventes et avoirs ; Encaissements ; Grands totaux |

## Boutons qui ouvrent

- « Clôtures 6 Dernière : 02/12/2027 » (E26.5)
- « Ce mois-ci 5 635,63 € 2 journées clôturées » (E26.5)
- « Clôtures automatiques 3 Faites à minuit, sans personne » (E26.5)
- « Colonnes » (E26.5)
- « Numéro ↕ » (E26.5)
- « Journée ↓ » (E26.5)
- « Ventes ↕ » (E26.5)
- « Avoirs ↕ » (E26.5)
- « Total TTC ↕ » (E26.5)
- « Encaissé ↕ » (E26.5)
- « Clôturée par ↕ » (E26.5)
- « Voir Z-MTR-2027-000258 » (E26.5) : E6.7 · Clôture
- « 1 » (E26.5)
- « Clôtures de caisse » (E6.7) : E6.7 · Clôtures de caisse
- « Afficher les 17 autres » (E6.7)
- « Voir Z-VGO-2027-000258 » (E8.9) : E6.7 · Clôture
- « Voir Z-LOR-2027-000258 » (E8.9) : E6.7 · Clôture
- « Voir Z-LYP-2027-000258 » (E8.9) : E6.7 · Clôture
- « Archives » (N26.20) : E6.7 · Clôtures de caisse
- « Clôtures 54 Dernière : 02/12/2027 » (N26.20)
- « Clôtures automatiques 11 Faites à minuit, sans personne » (N26.20)
- « Voir Z-MTR-2027-000258 » (N26.20)
- « Suivant » (N26.20)
- « CLM-MTR-2027-000009 » (N6.5) : N6.5 · Clôture du mois
- « Afficher les 5 autres » (N6.5)

## Mène à

- `etablissement/caisse-securisee` : « Archives »
- `etablissement/e-reporting` : « ER-MTR-2027-000051 »
- `etablissement/factures` : « Télécharger le PDF »

## Tables

- `clotures_caisse` : la clôture d'une journée, le ticket Z, avec ses totaux calculés une seule fois ; leur détail par rubrique, par taux et par mode est dans `lignes_cloture`.
- `clotures_periodes` : la clôture d'un mois ou d'un exercice de l'établissement, somme de ses clôtures du jour ; son détail par rubrique, par taux et par mode est dans `lignes_cloture`.
- `lignes_cloture` : un montant d'une clôture du jour, du mois ou de l'exercice, par rubrique et par taux ou par mode, avec son grand total perpétuel.

## Lot

- L21, L26, L02, L31, L33, L82

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/demandes-repetees`, `commun/documents-de-vente`, `commun/journee-de-caisse`, `commun/ventes-hors-de-france`, `commun/tva-sur-la-marge`, `commun/lien-de-paiement`, `commun/calcul-des-ventes`, `commun/lecture-seule-et-fermeture`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

### Caisse et clôtures

- Caisse et clôtures (CAC16) :
  - [CAC49] Contenu d'une clôture :
    - [CAC50] Toutes les ventes et leurs règlements entrent dans les clôtures et les grands totaux.
    - [CAC51] Chaque clôture du jour garde, calculés une seule fois depuis les montants enregistrés et jamais recalculés :
      - [CAC52] ses ventes aux particuliers et leurs avoirs, chacun avec son nombre et ses montants par taux (à Saint-Martin, par taux de TGCA), puis leur net, que l'e-reporting de la journée recoupe, moins les lignes qu'il ne reçoit pas (lignes exonérées par un motif hors de la facture électronique et de l'e-reporting, ventes d'un établissement hors des territoires de la TVA), qui restent dans la clôture ;
      - [CAC53] les lignes sur la marge de ses ventes et de leurs avoirs, qui n'entrent dans aucun montant par taux des lignes au régime général ni dans leur net : à part, par taux, avec le HT et la TVA de leur marge et leur part hors marge ;
      - [CAC54] les acomptes reçus, avec leur TVA par taux, et, au jour de la facture finale, la régularisation de cette TVA, à part ; un même montant ne compte qu'une fois dans les ventes et les grands totaux, pour tout client : l'acompte au jour de son encaissement, sa vente finale pour ce qui reste après ses acomptes, la part de biens de l'acompte d'un particulier entrant ainsi dans le net de son jour ;
      - [CAC55] les factures aux professionnels et leurs avoirs, à titre d'information ;
      - [CAC56] à part, hors des montants par taux et de leur net, les débours, la taxe de séjour collectée (au réel, ou de 5 % à Saint-Barthélemy et à Saint-Pierre-et-Miquelon), les dépôts de garantie reçus, rendus et gardés, et les indemnités ;
      - [CAC57] à part, hors chiffre d'affaires et hors des montants par taux, le nombre des séjours en cours et leur total provisoire (voir « Hébergement, chantiers et location », « Séjour en cours ») (décision de Claude, option recommandée) ;
      - [CAC58] les encaissements par mode de paiement, contre-passations déduites, modes « Dépôt de garantie » et « Paiement en ligne » compris, chaque paiement comptant dans une seule clôture : celle du jour où il est enregistré, ou la suivante s'il l'est après la clôture de ce jour, sa date de réception ne fixant que le mois de sa TVA (voir « Paiements et avoirs, demandes répétées ») ;
      - [CAC59] le crédit d'avoir utilisé, les remboursements aux clients par mode (voir « Paiements et avoirs, demandes répétées », « Retours et remboursements ») et les remboursements de détaxe, chacun à part des encaissements ;
      - [CAC60] les grands totaux perpétuels de l'établissement (voir ci-dessous) après le dernier document qu'elle compte.
    - [CAC61] Ventes et encaissements diffèrent quand un client garde un crédit d'avoir, verse un acompte ou paie plus tard.
    - [CAC62] L'avoir d'annulation et la facture d'un ticket transformé en facture entrent dans la clôture du jour du geste, le ticket restant dans celle de sa journée ; l'imputation de l'avoir sur la facture compte en crédit d'avoir utilisé, jamais en encaissement (décision de Claude).
  - [CAC63] Clôtures du mois et de l'exercice :
    - [CAC64] Chaque mois et chaque exercice de l'établissement ont une clôture signée, écrite une seule fois, numérotée, qui ne se modifie ni ne se supprime, produite au lendemain de leur dernière clôture du jour (et à leur fin anticipée, voir « Fermeture, réouverture, résiliation »). « Vérifier la signature », sur la fiche d'une clôture, pour qui la lit, recalcule son empreinte, vérifie sa signature et son chaînage à la clôture précédente, sans rien écrire d'autre que l'alerte d'une rupture, et dit « Signature vérifiée le JJ/MM/AAAA à HH:MM : intacte. » ou « Signature vérifiée le JJ/MM/AAAA à HH:MM : rupture trouvée. [Ce qui ne correspond pas.] PILIQI en recherche la cause : rien n'est à faire de votre côté. », l'éditeur l'apprenant par ses alertes, jamais par l'écran (voir « Écrans », « Une alerte d'intégrité ») (décision de Claude, option recommandée ; message : décision de l'éditeur).
      - [CAC65] Leurs séries sont « CLM » pour le mois et « CLE » pour l'exercice, par établissement, l'année de leur numéro étant celle de la fin de la période (voir « Documents de vente », « Numérotation ») (décision de Claude) ; le ticket Z a la série « Z », par établissement, l'année de son numéro étant celle de la journée clôturée (« Z-MTR-2027-000123 ») (décision de Claude, option recommandée).
    - [CAC66] Elle additionne les montants de leurs clôtures du jour, sans rien recalculer, et garde les grands totaux à sa fin ; l'exercice clos donne une archive signée, conservée dix ans.
    - [CAC67] Les données archivées de la caisse se restituent dans le format des normes de l'administration (art. 286, I, 3° bis du CGI, rédaction issue de la loi n° 2026-534 du 25/06/2026 ; art. L. 216-40 du CIBS), appliqué dès leur publication (décision de Claude).
  - [CAC68] Grands totaux perpétuels de l'établissement, en centimes, depuis sa première vente, jamais remis à zéro, chacun à part :
    - [CAC69] ventes TTC, avoirs en moins ; ventes en valeur absolue, avoirs comptés en plus ;
    - [CAC70] TTC et TVA par taux (à Saint-Martin, par taux de TGCA) ; TTC et TVA de la marge, par taux ;
    - [CAC71] acomptes ; débours ; taxe de séjour ;
    - [CAC72] dépôts de garantie reçus, rendus et gardés ; indemnités ;
    - [CAC73] encaissements par mode, contre-passations déduites ;
    - [CAC74] crédits d'avoir utilisés ; remboursements aux clients, par mode ; remboursements de détaxe.
  - [CAC75] Ticket Z :
    - [CAC76] Un ticket Z s'écrit en une seule fois, numéroté, et ne se modifie ni ne se supprime.
    - [CAC77] Tout son contenu, séquences comprises, est signé au journal des événements ; la dernière journée close, la clôture précédente et ce que compte une clôture se lisent au registre signé.
    - [CAC78] Un ticket Z qui n'a pas été produit par la clôture de sa journée arrête la clôture de l'établissement et prévient l'éditeur ; il est retiré sur pièces par la procédure de l'éditeur, inscrite au journal d'audit et au journal des événements de l'établissement, puis le vrai ticket Z de la journée est produit.
      - [CAC79] Le retrait se fait par deux opérateurs et garde au journal des événements (JET 270) le numéro, la journée, chaque total, le grand total et l'empreinte du ticket Z retiré, rien n'en disparaissant (voir « Administration de l'éditeur ») (décision de Claude).
  - [CAC80] Fiche d'une clôture :
    - [CAC81] Elle ouvre chaque ticket et chaque avoir qu'elle compte pour qui peut voir ce document ; une personne qui ne voit que ses ventes y voit les totaux de l'établissement et le détail de ses seuls documents.
    - [CAC82] Elle montre aussi, en français, l'aperçu de ce que l'e-reporting déclarera pour la journée (totaux par catégorie et par taux, opérations non soumises à la TVA en France comprises) : une vente en franchise en base, comme une vente en France à 0 % hors franchise, s'y range en livraison de biens ou en prestation de services selon la nature de la ligne, au taux 0 % ; un export vers un territoire tiers ou une livraison vers un autre territoire français à un particulier s'y range parmi les opérations non soumises à la TVA en France, au taux 0 % ; une ligne sur la marge, dans la catégorie « TVA sur la marge », par taux, avec le HT et la TVA de sa marge ; une ligne d'article fabriqué ou préparé par l'entreprise, en livraison de biens, sauf la restauration sur place et les repas d'un hébergement, en prestation de services, déclarés aussi dans les données de paiement du jour de leur encaissement ; ni les lignes exonérées par un motif hors de la facture électronique et de l'e-reporting, ni les ventes d'un établissement hors des territoires de la TVA, ni les débours, la taxe de séjour et les dépôts de garantie n'y entrent ; la clôture d'un établissement de Guyane, de Mayotte, de Saint-Martin, de Saint-Barthélemy ou de Saint-Pierre-et-Miquelon n'a pas d'aperçu de l'e-reporting.
  - [CAC90] Exercice :
    - [CAC91] Le mois de fin d'exercice, réglage de la société (décembre par défaut ; au régime micro et à la déclaration contrôlée, décembre, sans choix : voir « Régime micro et régime réel », « Régime micro, exercice »), est verrouillé dès la première vente de l'un de ses établissements (micro : décision de Claude, option recommandée).
    - [CAC92] La date de fin d'exercice est un même jour civil pour tous ses établissements, que chacun clôt à son minuit local ; une opération appartient à la journée, au mois et à l'exercice de son établissement.
    - [CAC93] Seul un changement légal de la date de clôture, sur procès-verbal, modifie ensuite le mois de fin d'exercice, par la procédure de l'éditeur, journalisée dans chaque établissement, avec la date de fin de l'exercice en cours fixée par le procès-verbal, l'organe qui l'a décidée, la date de la décision et sa pièce (le nom d'un expert-comptable consulté étant facultatif), sans jamais toucher un exercice clos ni une archive, ni repousser une clôture obligatoire.
    - [CAC94] La procédure n'accepte qu'un exercice raccourci, terminé le dernier jour d'un mois.
    - [CAC95] PILIQI garde aussi la date de fin de l'exercice en cours, datée, en ajout seul, le dernier jour du mois de fin d'exercice (décision de Claude) : pour le premier exercice, saisie avant la première vente, avec un avertissement sans refus au-delà du 31 décembre de l'année qui suit la création (« Un premier exercice dépasse rarement cette date : vérifiez vos statuts. ») ; pour l'exercice ouvert en 2026, proposée d'après le mois de fin d'exercice et confirmée d'un geste par le propriétaire ou l'administrateur autorisé, l'« À faire » la demandant jusqu'au 30/11/2027. Les clôtures de l'exercice de la caisse et de la comptabilité lisent cette date, jamais le seul mois.
    - [CAC96] Une clôture d'exercice dont la date est déjà passée est rattrapée.
  - [CAC107] Fermeture, réouverture, résiliation :
    - [CAC108] À la fermeture d'un établissement, ses journées en attente sont clôturées et plus aucun ticket Z n'est produit tant qu'il est fermé ; à sa réouverture, sa caisse reprend au premier jour non clôturé, avec le même registre, les mêmes séries et les mêmes grands totaux.
    - [CAC109] À la fermeture définitive d'un établissement (cessation, cession) : clôtures mensuelle et de l'exercice et archive signées finales. Une fermeture temporaire ne clôture que ses journées ; une réouverture après une cessation garde les clôtures finales déjà faites.
    - [CAC110] À la résiliation de la société : clôtures journalière, mensuelle et de l'exercice et archive signées finales, automatiques.
