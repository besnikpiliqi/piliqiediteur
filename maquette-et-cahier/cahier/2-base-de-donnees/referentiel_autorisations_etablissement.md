# `referentiel_autorisations_etablissement`

- Partie : [1 · Socle : sociétés, établissements, comptes](partie-01-socle.md)
- Niveau : Site (globale)
- Nom dans le code existant : `referentiel_autorisations_magasin`
- Migration existante : `database/migrations/2026_10_02_095000_create_referentiel_autorisations_magasin_table.php`
- État : à changer
- Ce qui change : trois clés s'ajoutent : « Livre de police : inscrire un rachat » (S83), « Charges : déposer mes notes de frais » (S82) et « Articles fabriqués : créer et modifier » ; « Achats : saisir la TVA à la main » s'y ajoute (prix-et-tva-des-achats.md) ; charges.valider, fournisseur.create et service.create en sortent (« … : modifier » permet de créer, catalogue.md, 10/12/2026) ; produit.ajuster_stock prend le libellé « Produits : ajuster le stock (comptage, casse) et recevoir les alertes de stock » (10/12/2026) ; libellé, famille et modèles du vendeur et de l'observateur en base
- Voir aussi : [Revue des tables qui ouvraient les établissements au cabinet et à l'expert-comptable](partie-03-cabinet-et-dossiers.md)

## Description

- Ancien nom : `referentiel_autorisations_magasin`
- Niveau : Site (globale) · portée `GLOBALE`
- Modèle et scope : aucun : référentiel
- État : à changer : trois clés s'ajoutent : « Livre de police : inscrire un rachat » (S83), « Charges : déposer mes notes de frais » (S82) et « Articles fabriqués : créer et modifier » ; « Achats : saisir la TVA à la main » s'y ajoute (prix-et-tva-des-achats.md) ; charges.valider, fournisseur.create et service.create en sortent (« … : modifier » permet de créer, catalogue.md, 10/12/2026) ; produit.ajuster_stock prend le libellé « Produits : ajuster le stock (comptage, casse) et recevoir les alertes de stock » (10/12/2026) ; libellé, famille et modèles du vendeur et de l'observateur en base

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `cle` | varchar(60) | non | — | clé primaire |
| `libelle` | varchar(200) | non | — | libellé de la case dans la grille des autorisations |
| `famille` | varchar(20) | non | — | articles (seulement dans un établissement qui coche « Revente d'articles ») ou commune |
| `modele_vendeur` | boolean | non | false | précochée par le modèle du vendeur |
| `modele_observateur` | boolean | non | false | précochée par le modèle de l'observateur |

- Unicités :
  - clé primaire (cle)
- Clés étrangères : aucune
- Contraintes :
  - `referentiel_autorisations_etablissement_famille_connue` : `famille IN ('articles', 'commune')`
- Déclencheurs : aucun
- Lignes :

| `cle` | `libelle` | `famille` | `modele_vendeur` | `modele_observateur` |
| --- | --- | --- | --- | --- |
| `client.view` | Clients : voir | commune | true | true |
| `client.create` | Clients : créer | commune | true | false |
| `client.update` | Clients : modifier | commune | true | false |
| `client.archiver` | Clients : archiver et restaurer | commune | false | false |
| `fournisseur.view` | Fournisseurs : voir | articles | false | true |
| `fournisseur.update` | Fournisseurs : modifier | articles | false | false |
| `produit.view` | Produits : voir | articles | true | true |
| `produit.create` | Produits : créer | articles | false | false |
| `produit.update` | Produits : modifier | articles | false | false |
| `produit.archiver` | Produits : archiver et restaurer | articles | false | false |
| `produit.ajuster_stock` | Produits : ajuster le stock (comptage, casse) et recevoir les alertes de stock | articles | false | false |
| `produit.voir_valeur_stock` | Produits : voir la valeur totale du stock | articles | false | false |
| `facture_achat.tva_a_la_main` | Achats : saisir la TVA à la main | articles | false | false |
| `prix_vente.regler` | Prix de vente : régler le barème automatique | articles | false | false |
| `service.view` | Services : voir | commune | true | true |
| `service.update` | Services : modifier | commune | false | false |
| `stock.vendre_sans_stock` | Stock : vendre sans stock, après un avertissement | articles | false | false |
| `vente.remises_et_prix` | Ventes : accorder des remises et fixer le prix d’un service | commune | false | false |
| `devis.view` | Devis : voir | commune | true | true |
| `devis.create` | Devis : créer | commune | true | false |
| `devis.update` | Devis : modifier, et supprimer un brouillon jamais envoyé | commune | true | false |
| `devis.envoyer` | Devis : envoyer (numéroter, envoyer par e-mail) | commune | true | false |
| `facture.view` | Factures : voir (les siennes) | commune | true | true |
| `facture.view_toutes` | Factures : voir celles de toute l’équipe | commune | false | false |
| `facture.create` | Factures : créer | commune | true | false |
| `facture.emettre` | Factures : émettre | commune | true | false |
| `facture.envoyer` | Factures : envoyer par e-mail et relancer | commune | true | false |
| `facture.justifier` | Factures : noter les preuves d’exonération et les bordereaux de détaxe | commune | true | false |
| `relances.regler` | Relances : régler les relances automatiques | commune | false | false |
| `parametres.gerer` | Paramètres de l’établissement : coordonnées, références d’acheteur, échéance et mentions des factures | commune | false | false |
| `paiement.view` | Paiements : voir | commune | true | false |
| `paiement.creer` | Paiements : enregistrer | commune | true | false |
| `paiement.contre_passer` | Paiements : contre-passer une saisie erronée | commune | false | false |
| `avoir.view` | Avoirs : voir | commune | false | false |
| `avoir.creer` | Avoirs : créer | commune | false | false |
| `avoir.envoyer` | Avoirs : envoyer par e-mail | commune | false | false |
| `cloture_caisse.view` | Clôture de caisse : voir (les siennes) | commune | false | false |
| `cloture_caisse.view_toutes` | Clôture de caisse : voir celles de toute l’équipe | commune | false | false |
| `cloture_caisse.gerer` | Clôture de caisse : clôturer manuellement | commune | false | false |
| `facture_achat.view` | Factures d’achat : voir | articles | false | true |
| `facture_achat.creer` | Factures d’achat : créer | articles | false | false |
| `facture_achat.valider` | Factures d’achat : valider | articles | false | false |
| `avoir_fournisseur.view` | Avoirs fournisseur : voir | articles | false | true |
| `avoir_fournisseur.creer` | Avoirs fournisseur : créer | articles | false | false |
| `caisse_securisee.consulter` | Caisse sécurisée : consulter le registre et exporter le journal des événements | commune | false | false |
| `documents.telecharger` | Documents : télécharger les documents par période (ZIP ou CSV) | commune | false | false |
| `tableau_de_bord.graphiques` | Tableau de bord : voir les graphiques | commune | false | false |
| `charges.ajouter` | Charges : ajouter (déposer leurs pièces et écrire leurs chiffres, sans les valider) | commune | false | false |
| `livre_police.inscrire` | Livre de police : inscrire un rachat | articles | false | false |
| `charges.notes_de_frais` | Charges : déposer mes notes de frais | commune | true | false |
| `articles_fabriques.gerer` | Articles fabriqués : créer et modifier | commune | false | false |

- Ses lignes sont celles-ci, écrites par sa migration de création ; PILIQI et la maquette (`base/referentiels.js`, contrôle C14) n'en connaissent pas d'autres.
- Autorisations de vente : facture.create, facture.emettre, paiement.creer et stock.vendre_sans_stock ; le propriétaire les exerce seulement où il a coché « Je vends moi-même ici », et elles ne sont jamais précochées pour un administrateur.
- Cochées par le propriétaire seul, seules cases possibles d'un responsable, qui a toutes les autres sans case : documents.telecharger, tableau_de_bord.graphiques et charges.ajouter.
- Jamais à un vendeur ni à un observateur : tableau_de_bord.graphiques et charges.ajouter ; jamais à un observateur : charges.notes_de_frais.
- Modèle de l'administrateur : toutes les clés, sauf parametres.gerer, les autorisations de vente et celles que le propriétaire coche seul ; l'ancien propriétaire devenu administrateur reçoit toutes les autorisations d'établissement sauf celles de vente.
- Un modèle ne précoche, dans un établissement qui ne coche pas « Revente d'articles », que ses clés de la famille commune ; livre_police.inscrire et articles_fabriques.gerer ne sont jamais précochées.
- facture.justifier est de la famille commune : tout établissement vend hors de France, des biens dès qu'il vend des articles, achetés ou fabriqués (`societe-et-etablissements.md`, « Activités de l'établissement »).
- charges.valider (« Charges : voir, ajouter, saisir et valider ») n'est pas une autorisation d'établissement : seuls le cabinet lié et l'expert-comptable déclaré la reçoivent, par referentiel_autorisations_cabinet. Un établissement n'archive ni ne restaure une fiche de fournisseur : l'autorisation de société societe.fournisseurs.gerer le fait.
