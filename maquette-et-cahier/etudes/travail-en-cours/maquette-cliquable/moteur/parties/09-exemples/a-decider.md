# Éléments à décider · partie 09-exemples

1867 éléments à décider en 62 gestes distincts (clé = `zone|libellé|data-a`, ou `menu|compte|libellé`).
Une décision de règle (`regles`) par clé règle tous les éléments de la clé ; une décision d'élément (`elements`) règle un seul élément.

## `contenu|✓|chcase` · 855 élément(s) · 9 page(s)
- motif : résultat à nommer
- premier : `X9.1-charge-loyer` #24 « ✓ 3 »
  - suggestion : `X9.1-facture-recue-loyer` (0.25) · Facture reçue · loyer du local commercial

## `contenu|·|chadd` · 757 élément(s) · 9 page(s)
- motif : résultat à nommer
- premier : `X9.1-charge-loyer` #35 « · »
  - suggestion : `X9.1-facture-recue-loyer` (0.33) · Facture reçue · loyer du local commercial
  - suggestion : `X9.10-charge-cadeaux` (0.17) · Charge à valider · cadeaux, un bénéficiaire par ligne
  - suggestion : `X9.2-charge-electricite` (0.17) · Charge à valider · électricité

## `contenu|reçues|` · 26 élément(s) · 13 page(s)
- motif : résultat à nommer
- premier : `X9.1-facture-recue-loyer` #32 « Reçues »
  - suggestion : `X9.0-factures-recues-exemples` (1.0) · Factures d’achat · onglet « Reçues », les exemples de factures de frais

## `fenetre|fermer|` · 19 élément(s) · 10 page(s)
- motif : fermer la fenêtre : aucun fond identique unique, voir les pages proches
- premier : `X9.1-charge-loyer` #217 « Fermer »
  - suggestion : `N9.1-cabinet-comptable-societe-vu-proprietaire` (0.063) · Mon expert-comptable · vu par le propriétaire
  - suggestion : `X9.1-facture-recue-loyer` (0.031) · Facture reçue · loyer du local commercial
  - suggestion : `X9.0-factures-recues-exemples` (0.024) · Factures d’achat · onglet « Reçues », les exemples de factures de frais

## `contenu|factures d’achat|` · 13 élément(s) · 13 page(s)
- motif : résultat à nommer
- premier : `X9.1-facture-recue-loyer` #31 « Factures d’achat »
  - suggestion : `X9.0-factures-recues-exemples` (1.0) · Factures d’achat · onglet « Reçues », les exemples de factures de frais
  - suggestion : `X9.9-achat-rattache-transport` (0.5) · Facture d’achat · frais d’approche rattachés
  - suggestion : `X9.9-facture-recue-transport` (0.5) · Facture reçue · transport des marchandises d’un achat

## `contenu|télécharger|` · 13 élément(s) · 13 page(s)
- motif : résultat à nommer
- premier : `X9.1-facture-recue-loyer` #37 « Télécharger »

## `contenu|refuser|` · 12 élément(s) · 12 page(s)
- motif : résultat à nommer
- premier : `X9.1-facture-recue-loyer` #35 « Refuser »
  - suggestion : `X9.7-refuser-doublon` (1.0) · Facture reçue · fenêtre « Refuser » avec le motif DOUBLON

## `contenu|contester|` · 11 élément(s) · 11 page(s)
- motif : résultat à nommer
- premier : `X9.1-facture-recue-loyer` #36 « Contester »

## `contenu|·|` · 11 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.8-charge-sous-traitance` #204 « · »
  - suggestion : `X9.8-facture-recue-sous-traitance` (0.5) · Facture reçue · sous-traitance de travaux, « Autoliquidation »
  - suggestion : `X9.2-facture-recue-electricite-en-litige` (0.17) · Facture reçue · électricité contestée (en litige)

## `contenu|importer en charge|` · 10 élément(s) · 10 page(s)
- motif : résultat à nommer
- premier : `X9.1-facture-recue-loyer` #34 « Importer en charge »
  - suggestion : `X9.1-charge-loyer` (0.5) · Charge à valider · loyer
  - suggestion : `X9.10-charge-cadeaux` (0.5) · Charge à valider · cadeaux, un bénéficiaire par ligne
  - suggestion : `X9.2-charge-electricite` (0.5) · Charge à valider · électricité

## `menu|SH S. Haddad Propriétaire · SAS Mobile Express|tableau de bord` · 10 élément(s) · 10 page(s)
- motif : menu : aucune page de ce compte pour cette entrée, mais ce compte a des pages d'un autre espace (société, cabinet…) qui portent ce mot : l'entrée change peut-être d'espace
- premier : `X9.1-charge-loyer` #5 « Tableau de bord »
  - suggestion : `N9.8-ecran-rr-rennes-renovation-mobile-express-rrn-me` · Rennes · Rénovation · tableau de bord · PILIQI

## `contenu|!|` · 9 élément(s) · 9 page(s)
- motif : résultat à nommer
- premier : `X9.1-charge-loyer` #34 « ! »
  - suggestion : `X9.0-factures-recues-exemples` (0.33) · Factures d’achat · onglet « Reçues », les exemples de factures de frais
  - suggestion : `X9.1-facture-recue-loyer` (0.33) · Facture reçue · loyer du local commercial
  - suggestion : `X9.10-charge-cadeaux` (0.33) · Charge à valider · cadeaux, un bénéficiaire par ligne

## `contenu|ajouter un type|chtyadd` · 9 élément(s) · 9 page(s)
- motif : résultat à nommer
- premier : `X9.1-charge-loyer` #22 « Ajouter un type »

## `contenu|ajouter une charge|chadd` · 9 élément(s) · 9 page(s)
- motif : résultat à nommer
- premier : `X9.1-charge-loyer` #20 « Ajouter une charge »
  - suggestion : `X9.1-facture-recue-loyer` (0.5) · Facture reçue · loyer du local commercial
  - suggestion : `X9.10-charge-cadeaux` (0.5) · Charge à valider · cadeaux, un bénéficiaire par ligne
  - suggestion : `X9.2-charge-electricite` (0.5) · Charge à valider · électricité

## `contenu|supprimer un type|chtydel` · 9 élément(s) · 9 page(s)
- motif : résultat à nommer
- premier : `X9.1-charge-loyer` #23 « Supprimer un type »

## `contenu|types de charge|chtypes` · 9 élément(s) · 9 page(s)
- motif : résultat à nommer
- premier : `X9.1-charge-loyer` #21 « Types de charge »
  - suggestion : `X9.1-facture-recue-loyer` (0.5) · Facture reçue · loyer du local commercial
  - suggestion : `X9.10-charge-cadeaux` (0.5) · Charge à valider · cadeaux, un bénéficiaire par ligne
  - suggestion : `X9.2-charge-electricite` (0.5) · Charge à valider · électricité

## `contenu|télécharger|chetat` · 9 élément(s) · 9 page(s)
- motif : résultat à nommer
- premier : `X9.1-charge-loyer` #19 « Télécharger »

## `contenu|voir la facture reçue|` · 9 élément(s) · 9 page(s)
- motif : résultat à nommer
- premier : `X9.1-charge-loyer` #216 « Voir la facture reçue »
  - suggestion : `X9.1-facture-recue-loyer` (1.0) · Facture reçue · loyer du local commercial
  - suggestion : `X9.10-facture-recue-cadeaux` (1.0) · Facture reçue · dix coffrets cadeaux pour dix clients
  - suggestion : `X9.2-facture-recue-electricite` (1.0) · Facture reçue · électricité

## `fenetre|facture reçue d’origine|` · 9 élément(s) · 9 page(s)
- motif : résultat à nommer
- premier : `X9.1-charge-loyer` #218 « Facture reçue d’origine »
  - suggestion : `X9.1-facture-recue-loyer` (0.67) · Facture reçue · loyer du local commercial
  - suggestion : `X9.10-facture-recue-cadeaux` (0.67) · Facture reçue · dix coffrets cadeaux pour dix clients
  - suggestion : `X9.2-facture-recue-electricite` (0.67) · Facture reçue · électricité

## `contenu|voir|go` · 7 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N9.8-ecran-rr-rennes-renovation-mobile-express-rrn-me` #46 « Voir »
  - ailleurs : 23:E23.6-menu-etablissement-paiement-en-ligne, 04:E4.10-creer-facture-adresse-et-reference, 04:E4.10-creer-facture-adresse-manquante

## `contenu|tk-rrn--|go` · 6 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N9.8-ecran-rr-rennes-renovation-mobile-express-rrn-me` #56 « TK-RRN-2027-008192 »
  - ailleurs : 23:E23.6-menu-etablissement-paiement-en-ligne, 04:E4.10-creer-facture-adresse-et-reference, 04:E4.10-creer-facture-adresse-manquante

## `contenu|retourner ce produit|avfnew` · 3 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.9-achat-rattache-transport` #34 « Retourner ce produit »

## `contenu|voir el---|` · 2 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.0-factures-recues-exemples` #46 « Voir EL-2027-11-47983 »

## `contenu|voir ir--|` · 2 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.0-factures-recues-exemples` #50 « Voir IR-2027-04418 »

## `contenu|caisse|go` · 1 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N9.8-ecran-rr-rennes-renovation-mobile-express-rrn-me` #33 « Caisse »
  - ailleurs : 05:E5.10-caisse-contributions-et-avertissements, 06:E6.1-caisse-bon-d-avoir, 06:E6.1-caisse-client-non-resident

## `contenu|carte microsd go|go` · 1 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N9.8-ecran-rr-rennes-renovation-mobile-express-rrn-me` #66 « Carte microSD 128 Go »
  - ailleurs : 26:N26.20-produits-panneau-etablissement-vue-s-haddad-prop, 03:E3.6-taux-a-une-date, 03:E3.6-taux-corse

## `contenu|ce qui en est né ↕|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.0-factures-recues-exemples` #41 « Ce qui en est né ↕ »

## `contenu|charge à valider · fournitures · imprimerie rapide · ir--|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.7-facture-recue-fournitures` #37 « Charge à valider · Fournitures · Imprimerie Rapide · IR-2027-04418 »
  - suggestion : `X9.7-charge-fournitures` (0.6) · Charge à valider · fournitures de bureau
  - suggestion : `X9.1-charge-loyer` (0.4) · Charge à valider · loyer
  - suggestion : `X9.10-charge-cadeaux` (0.4) · Charge à valider · cadeaux, un bénéficiaire par ligne

## `contenu|créer un avoir fournisseur|avfnew` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.9-achat-rattache-transport` #33 « Créer un avoir fournisseur »

## `contenu|déclarer un autre expert-comptable|cabdecl` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N9.1-cabinet-comptable-societe-vu-proprietaire` #21 « Déclarer un autre expert-comptable »

## `contenu|déconnexion|umout` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N9.8-ecran-rr-rennes-renovation-mobile-express-rrn-me` #37 « Déconnexion »

## `contenu|enregistrer|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N9.1-cabinet-comptable-societe-vu-proprietaire` #19 « Enregistrer »

## `contenu|fac-rrn--|go` · 1 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N9.8-ecran-rr-rennes-renovation-mobile-express-rrn-me` #63 « FAC-RRN-2027-000391 »
  - ailleurs : 23:E23.6-menu-etablissement-paiement-en-ligne, 04:E4.10-creer-facture-adresse-et-reference, 04:E4.10-creer-facture-adresse-manquante

## `contenu|facture d’achat|go` · 1 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N9.8-ecran-rr-rennes-renovation-mobile-express-rrn-me` #36 « Facture d’achat »
  - suggestion : `X9.0-factures-recues-exemples` · Factures d’achat · onglet « Reçues », les exemples de factures de frais
  - suggestion : `X9.1-facture-recue-loyer` · Facture reçue · loyer du local commercial
  - suggestion : `X9.2-facture-recue-electricite` · Facture reçue · électricité
  - ailleurs : 09:N9.4-facture-recue-a-traiter, 09:N9.4-facture-recue-achat-valide, 09:N9.4-facture-recue-charge

## `contenu|factures d’achat|go` · 1 élément(s) · 1 page(s)
- motif : route d'écran : plusieurs pages de la partie
- premier : `X9.9-achat-rattache-transport` #32 « Factures d’achat »
  - suggestion : `X9.0-factures-recues-exemples` · Factures d’achat · onglet « Reçues », les exemples de factures de frais
  - suggestion : `X9.1-facture-recue-loyer` · Facture reçue · loyer du local commercial
  - suggestion : `X9.2-facture-recue-electricite` · Facture reçue · électricité

## `contenu|fournisseur ↕|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.0-factures-recues-exemples` #39 « Fournisseur ↕ »

## `contenu|importées en charge ou rattachées à un achat|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.0-factures-recues-exemples` #35 « Importées 1 en charge ou rattachées à un achat »
  - suggestion : `X9.1-charge-loyer` (0.25) · Charge à valider · loyer
  - suggestion : `X9.1-facture-recue-loyer` (0.25) · Facture reçue · loyer du local commercial
  - suggestion : `X9.10-charge-cadeaux` (0.25) · Charge à valider · cadeaux, un bénéficiaire par ligne

## `contenu|l’inviter à créer son espace|cabinv` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N9.1-cabinet-comptable-societe-vu-proprietaire` #22 « L’inviter à créer son espace »

## `contenu|mettre fin au lien|cabfin` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N9.1-cabinet-comptable-societe-vu-proprietaire` #20 « Mettre fin au lien »

## `contenu|net à payer ↕|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.0-factures-recues-exemples` #42 « Net à payer ↕ »
  - suggestion : `X9.6-facture-recue-hotel` (1.0) · Facture reçue · hôtel du dirigeant en déplacement

## `contenu|nouveau devis|go` · 1 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N9.8-ecran-rr-rennes-renovation-mobile-express-rrn-me` #35 « Nouveau devis »
  - ailleurs : 26:N26.20-devis-panneau-etablissement-vue-s-haddad-proprie, 07:E7.1-devis-colonne-envoi, 07:E7.1-devis-etat-retracte

## `contenu|nouvelle facture d’achat n|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.0-factures-recues-exemples` #31 « Nouvelle facture d’achat N »
  - suggestion : `X9.9-achat-rattache-transport` (0.67) · Facture d’achat · frais d’approche rattachés
  - suggestion : `X9.9-facture-recue-transport` (0.67) · Facture reçue · transport des marchandises d’un achat
  - suggestion : `X9.1-facture-recue-loyer` (0.33) · Facture reçue · loyer du local commercial

## `contenu|nouvelle facture|go` · 1 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N9.8-ecran-rr-rennes-renovation-mobile-express-rrn-me` #34 « Nouvelle facture »
  - ailleurs : 23:E23.6-menu-etablissement-paiement-en-ligne, 04:E4.10-creer-facture-adresse-et-reference, 04:E4.10-creer-facture-adresse-manquante

## `contenu|numéro ↕|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.0-factures-recues-exemples` #38 « Numéro ↕ »

## `contenu|produits en stock bas|go` · 1 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N9.8-ecran-rr-rennes-renovation-mobile-express-rrn-me` #65 « Produits en stock bas »
  - ailleurs : 26:N26.20-produits-panneau-etablissement-vue-s-haddad-prop, 03:E3.6-taux-a-une-date, 03:E3.6-taux-corse

## `contenu|rattacher à une facture d’achat|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.9-facture-recue-transport` #34 « Rattacher à une facture d’achat »
  - suggestion : `X9.9-achat-rattache-transport` (0.67) · Facture d’achat · frais d’approche rattachés
  - suggestion : `X9.0-factures-recues-exemples` (0.33) · Factures d’achat · onglet « Reçues », les exemples de factures de frais
  - suggestion : `X9.1-facture-recue-loyer` (0.33) · Facture reçue · loyer du local commercial

## `contenu|refusées ou en litige le fournisseur doit répondre|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.0-factures-recues-exemples` #36 « Refusées ou en litige 2 le fournisseur doit répondre »
  - suggestion : `X9.2-facture-recue-electricite-en-litige` (0.2) · Facture reçue · électricité contestée (en litige)

## `contenu|reçue le ↕|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.0-factures-recues-exemples` #43 « Reçue le ↕ »
  - suggestion : `X9.1-facture-recue-loyer` (1.0) · Facture reçue · loyer du local commercial
  - suggestion : `X9.10-facture-recue-cadeaux` (1.0) · Facture reçue · dix coffrets cadeaux pour dix clients
  - suggestion : `X9.2-facture-recue-electricite` (1.0) · Facture reçue · électricité

## `contenu|statut ↕|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.0-factures-recues-exemples` #40 « Statut ↕ »

## `contenu|voir fac-cab--|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.0-factures-recues-exemples` #51 « Voir FAC-CAB-2027-000294 »

## `contenu|voir fc--|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.0-factures-recues-exemples` #44 « Voir FC-2027-1342 »

## `contenu|voir hpe--|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.0-factures-recues-exemples` #49 « Voir HPE-2027-6218 »

## `contenu|voir les factures à encaisser|go` · 1 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N9.8-ecran-rr-rennes-renovation-mobile-express-rrn-me` #64 « Voir les factures à encaisser »
  - ailleurs : 23:E23.6-menu-etablissement-paiement-en-ligne, 04:E4.10-creer-facture-adresse-et-reference, 04:E4.10-creer-facture-adresse-manquante

## `contenu|voir les retenues|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N9.8-ecran-rr-rennes-renovation-mobile-express-rrn-me` #62 « Voir les retenues »

## `contenu|voir loy---|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.0-factures-recues-exemples` #47 « Voir LOY-2027-12-0418 »

## `contenu|voir sc--|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.0-factures-recues-exemples` #45 « Voir SC-2027-0092417 »

## `contenu|voir tp---|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.0-factures-recues-exemples` #54 « Voir TP-2027-11-308841 »

## `contenu|voir trv---|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.0-factures-recues-exemples` #48 « Voir TRV-2027-11-0771 »

## `contenu|voir|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N9.8-ecran-rr-rennes-renovation-mobile-express-rrn-me` #45 « Voir »

## `contenu|à traiter à importer, refuser ou contester|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.0-factures-recues-exemples` #34 « À traiter 8 à importer, refuser ou contester »
  - suggestion : `X9.1-facture-recue-loyer` (0.75) · Facture reçue · loyer du local commercial
  - suggestion : `X9.7-refuser-doublon` (0.25) · Facture reçue · fenêtre « Refuser » avec le motif DOUBLON

## `fenetre|annuler|` · 1 élément(s) · 1 page(s)
- motif : fermer la fenêtre : aucun fond identique unique, voir les pages proches
- premier : `X9.7-refuser-doublon` #39 « Annuler »
  - suggestion : `X9.7-facture-recue-fournitures-doublon` (0.881) · Facture reçue · la copie en doublon, refusée
  - suggestion : `X9.7-facture-recue-fournitures` (0.872) · Facture reçue · fournitures de bureau (la première réception)
  - suggestion : `X9.5-facture-recue-gazole` (0.44) · Facture reçue · gazole de la voiture de tourisme du dirigeant

## `fenetre|refuser la facture|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.7-refuser-doublon` #40 « Refuser la facture »
  - suggestion : `X9.1-facture-recue-loyer` (1.0) · Facture reçue · loyer du local commercial
  - suggestion : `X9.10-facture-recue-cadeaux` (0.5) · Facture reçue · dix coffrets cadeaux pour dix clients
  - suggestion : `X9.2-facture-recue-electricite` (0.5) · Facture reçue · électricité
