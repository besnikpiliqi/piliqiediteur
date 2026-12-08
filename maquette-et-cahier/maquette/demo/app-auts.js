'use strict';
/* ==================================================================
   LES LIBELLÉS DES AUTORISATIONS D'ÉTABLISSEMENT et les modèles des rôles que lisent encore les écrans des modules
   suivants (MEMBRES0, AUTS_VENDEUR, AUTS_OBSERVATEUR). L'écran « Rôle et autorisations » du module 1 lit ses cases
   dans la base (referentiel_autorisations_etablissement), pas ici ; ce fichier disparaît avec les derniers écrans qui
   lisent MEMBRES0.
   ================================================================== */
const AUT = {
  'client.view': 'Clients : voir', 'client.create': 'Clients : créer', 'client.update': 'Clients : modifier', 'client.archiver': 'Clients : archiver et restaurer',
  'fournisseur.view': 'Fournisseurs : voir', 'fournisseur.create': 'Fournisseurs : créer', 'fournisseur.update': 'Fournisseurs : modifier', 'fournisseur.archiver': 'Fournisseurs : archiver et restaurer',
  'produit.view': 'Produits : voir', 'produit.create': 'Produits : créer', 'produit.update': 'Produits : modifier', 'produit.archiver': 'Produits : archiver et restaurer',
  'produit.ajuster_stock': 'Produits : gérer le stock (alertes de stock bas ou négatif)', 'produit.voir_valeur_stock': 'Produits : voir la valeur totale du stock',
  'prix_vente.regler': 'Prix de vente : régler le barème automatique',
  'service.view': 'Services : voir', 'service.create': 'Services : créer', 'service.update': 'Services : modifier',
  'stock.vendre_sans_stock': 'Stock : vendre sans stock, après un avertissement', 'vente.remises_et_prix': 'Ventes : accorder des remises et fixer le prix d’un service',
  'devis.view': 'Devis : voir', 'devis.create': 'Devis : créer', 'devis.update': 'Devis : modifier, et supprimer un brouillon jamais envoyé', 'devis.envoyer': 'Devis : envoyer (numéroter, envoyer par e-mail)',
  'facture.view': 'Factures : voir (les siennes)', 'facture.view_toutes': 'Factures : voir celles de toute l’équipe', 'facture.create': 'Factures : créer', 'facture.emettre': 'Factures : émettre',
  'facture.envoyer': 'Factures : envoyer par e-mail et relancer', 'facture.justifier': 'Factures : noter les preuves d’exonération et les bordereaux de détaxe',
  'relances.regler': 'Relances : régler les relances automatiques', 'parametres.gerer': 'Paramètres de l’établissement : coordonnées, références d’acheteur, échéance et mentions des factures',
  'paiement.view': 'Paiements : voir', 'paiement.creer': 'Paiements : enregistrer', 'paiement.contre_passer': 'Paiements : contre-passer une saisie erronée',
  'avoir.view': 'Avoirs : voir', 'avoir.creer': 'Avoirs : créer', 'avoir.envoyer': 'Avoirs : envoyer par e-mail',
  'cloture_caisse.view': 'Clôture de caisse : voir (les siennes)', 'cloture_caisse.view_toutes': 'Clôture de caisse : voir celles de toute l’équipe', 'cloture_caisse.gerer': 'Clôture de caisse : clôturer manuellement',
  'facture_achat.view': 'Factures d’achat : voir', 'facture_achat.creer': 'Factures d’achat : créer', 'facture_achat.valider': 'Factures d’achat : valider',
  'avoir_fournisseur.view': 'Avoirs fournisseur : voir', 'avoir_fournisseur.creer': 'Avoirs fournisseur : créer',
  'caisse_securisee.consulter': 'Caisse sécurisée : consulter le registre et exporter le journal des événements',
  'documents.telecharger': 'Documents : télécharger les documents par période (ZIP ou CSV)', 'tableau_de_bord.graphiques': 'Tableau de bord : voir les graphiques',
  'charges.ajouter': 'Charges : ajouter (déposer leurs pièces et écrire leurs chiffres, sans les valider)',
  'livre_police.inscrire': 'Livre de police : inscrire un rachat',
};
const MODELE_AUT = {
  vend: ['client.view', 'client.create', 'client.update', 'produit.view', 'service.view', 'devis.view', 'devis.create', 'devis.update', 'devis.envoyer', 'facture.view', 'facture.create', 'facture.emettre', 'facture.envoyer', 'facture.justifier', 'paiement.view', 'paiement.creer'],
  obs: ['client.view', 'fournisseur.view', 'produit.view', 'service.view', 'devis.view', 'facture.view', 'facture_achat.view', 'avoir_fournisseur.view'],
};
