# Éléments à décider · partie 09-exemples

1878 éléments à décider en 62 gestes distincts (clé = `zone|libellé|data-a`, ou `menu|compte|libellé`).
Une décision de règle (`regles`) par clé règle tous les éléments de la clé ; une décision d'élément (`elements`) règle un seul élément.

## `contenu|✓|chcase` · 855 élément(s) · 9 page(s)
- motif : résultat à nommer
- premier : `X9.1-charge-loyer` #32 « ✓ 3 »
  - suggestion : `X9.1-facture-recue-loyer` (0.25) · Facture reçue · loyer du local commercial

## `contenu|·|chadd` · 757 élément(s) · 9 page(s)
- motif : résultat à nommer
- premier : `X9.1-charge-loyer` #43 « · »
  - suggestion : `X9.1-facture-recue-loyer` (0.33) · Facture reçue · loyer du local commercial
  - suggestion : `X9.10-charge-cadeaux` (0.17) · Charge à valider · cadeaux, un bénéficiaire par ligne
  - suggestion : `X9.2-charge-electricite` (0.17) · Charge à valider · électricité

## `contenu|reçues|` · 26 élément(s) · 13 page(s)
- motif : résultat à nommer
- premier : `X9.1-facture-recue-loyer` #31 « Reçues »
  - suggestion : `X9.0-factures-recues-exemples` (1.0) · Factures d’achat · onglet « Reçues », les exemples de factures de frais

## `fenetre|fermer|` · 19 élément(s) · 10 page(s)
- motif : fermer la fenêtre : aucun fond identique unique, voir les pages proches
- premier : `X9.1-charge-loyer` #225 « Fermer »
  - suggestion : `N9.1-mission-honoraires-societe-vu-proprietaire` (0.122) · Mission et honoraires · PILIQI
  - suggestion : `N9.1-cabinet-comptable-societe-vu-proprietaire` (0.106) · Cabinet comptable · PILIQI
  - suggestion : `X9.1-facture-recue-loyer` (0.03) · Facture reçue · loyer du local commercial

## `contenu|factures d’achat|` · 13 élément(s) · 13 page(s)
- motif : résultat à nommer
- premier : `X9.1-facture-recue-loyer` #30 « Factures d’achat »
  - suggestion : `X9.0-factures-recues-exemples` (1.0) · Factures d’achat · onglet « Reçues », les exemples de factures de frais
  - suggestion : `X9.9-achat-rattache-transport` (0.5) · Facture d’achat · frais d’approche rattachés
  - suggestion : `X9.9-facture-recue-transport` (0.5) · Facture reçue · transport des marchandises d’un achat

## `contenu|télécharger|` · 13 élément(s) · 13 page(s)
- motif : résultat à nommer
- premier : `X9.1-facture-recue-loyer` #36 « Télécharger »

## `contenu|refuser|` · 12 élément(s) · 12 page(s)
- motif : résultat à nommer
- premier : `X9.1-facture-recue-loyer` #34 « Refuser »
  - suggestion : `X9.7-refuser-doublon` (1.0) · Facture reçue · fenêtre « Refuser » avec le motif DOUBLON

## `contenu|contester|` · 11 élément(s) · 11 page(s)
- motif : résultat à nommer
- premier : `X9.1-facture-recue-loyer` #35 « Contester »

## `contenu|·|` · 11 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.8-charge-sous-traitance` #212 « · »
  - suggestion : `X9.8-facture-recue-sous-traitance` (0.5) · Facture reçue · sous-traitance de travaux, « Autoliquidation »
  - suggestion : `N9.1-mission-honoraires-societe-vu-proprietaire` (0.17) · Mission et honoraires · PILIQI
  - suggestion : `X9.1-charge-loyer` (0.17) · Charge à valider · loyer

## `menu|SH S. Haddad Propriétaire · SAS Mobile Express|comptabilité` · 11 élément(s) · 11 page(s)
- motif : menu : aucune page de ce compte pour cette entrée, mais ce compte a des pages d'un autre espace (société, cabinet…) qui portent ce mot : l'entrée change peut-être d'espace
- premier : `X9.1-charge-loyer` #20 « Comptabilité »
  - suggestion : `X9.4-facture-recue-honoraires` · Facture reçue · honoraires de l’expert-comptable

## `menu|SH S. Haddad Propriétaire · SAS Mobile Express|tableau de bord` · 11 élément(s) · 11 page(s)
- motif : menu : aucune page de ce compte pour cette entrée, mais ce compte a des pages d'un autre espace (société, cabinet…) qui portent ce mot : l'entrée change peut-être d'espace
- premier : `X9.1-charge-loyer` #5 « Tableau de bord »
  - suggestion : `N9.8-ecran-rr-rennes-renovation-mobile-express-rrn-me` · Rennes · Rénovation · tableau de bord · PILIQI

## `contenu|importer en charge|` · 10 élément(s) · 10 page(s)
- motif : résultat à nommer
- premier : `X9.1-facture-recue-loyer` #33 « Importer en charge »
  - suggestion : `X9.1-charge-loyer` (0.5) · Charge à valider · loyer
  - suggestion : `X9.10-charge-cadeaux` (0.5) · Charge à valider · cadeaux, un bénéficiaire par ligne
  - suggestion : `X9.2-charge-electricite` (0.5) · Charge à valider · électricité

## `contenu|!|` · 9 élément(s) · 9 page(s)
- motif : résultat à nommer
- premier : `X9.1-charge-loyer` #42 « ! »
  - suggestion : `X9.0-factures-recues-exemples` (0.33) · Factures d’achat · onglet « Reçues », les exemples de factures de frais
  - suggestion : `X9.1-facture-recue-loyer` (0.33) · Facture reçue · loyer du local commercial
  - suggestion : `X9.10-charge-cadeaux` (0.33) · Charge à valider · cadeaux, un bénéficiaire par ligne

## `contenu|ajouter un type|chtyadd` · 9 élément(s) · 9 page(s)
- motif : résultat à nommer
- premier : `X9.1-charge-loyer` #30 « Ajouter un type »

## `contenu|ajouter une charge|chadd` · 9 élément(s) · 9 page(s)
- motif : résultat à nommer
- premier : `X9.1-charge-loyer` #28 « Ajouter une charge »
  - suggestion : `X9.1-facture-recue-loyer` (0.5) · Facture reçue · loyer du local commercial
  - suggestion : `X9.10-charge-cadeaux` (0.5) · Charge à valider · cadeaux, un bénéficiaire par ligne
  - suggestion : `X9.2-charge-electricite` (0.5) · Charge à valider · électricité

## `contenu|supprimer un type|chtydel` · 9 élément(s) · 9 page(s)
- motif : résultat à nommer
- premier : `X9.1-charge-loyer` #31 « Supprimer un type »

## `contenu|types de charge|chtypes` · 9 élément(s) · 9 page(s)
- motif : résultat à nommer
- premier : `X9.1-charge-loyer` #29 « Types de charge »
  - suggestion : `X9.1-facture-recue-loyer` (0.5) · Facture reçue · loyer du local commercial
  - suggestion : `X9.10-charge-cadeaux` (0.5) · Charge à valider · cadeaux, un bénéficiaire par ligne
  - suggestion : `X9.2-charge-electricite` (0.5) · Charge à valider · électricité

## `contenu|télécharger|chetat` · 9 élément(s) · 9 page(s)
- motif : résultat à nommer
- premier : `X9.1-charge-loyer` #27 « Télécharger »

## `contenu|voir la facture reçue|` · 9 élément(s) · 9 page(s)
- motif : résultat à nommer
- premier : `X9.1-charge-loyer` #224 « Voir la facture reçue »
  - suggestion : `X9.1-facture-recue-loyer` (1.0) · Facture reçue · loyer du local commercial
  - suggestion : `X9.10-facture-recue-cadeaux` (1.0) · Facture reçue · dix coffrets cadeaux pour dix clients
  - suggestion : `X9.2-facture-recue-electricite` (1.0) · Facture reçue · électricité

## `fenetre|facture reçue d’origine|` · 9 élément(s) · 9 page(s)
- motif : résultat à nommer
- premier : `X9.1-charge-loyer` #226 « Facture reçue d’origine »
  - suggestion : `X9.1-facture-recue-loyer` (0.67) · Facture reçue · loyer du local commercial
  - suggestion : `X9.10-facture-recue-cadeaux` (0.67) · Facture reçue · dix coffrets cadeaux pour dix clients
  - suggestion : `X9.2-facture-recue-electricite` (0.67) · Facture reçue · électricité

## `contenu|voir|go` · 7 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N9.8-ecran-rr-rennes-renovation-mobile-express-rrn-me` #44 « Voir »
  - ailleurs : 06:F6.10-fiche-ticket-sans-bouton-avoir, 23:E23.6-menu-etablissement-paiement-en-ligne, 04:E4.10-creer-facture-adresse-et-reference

## `contenu|tk-rrn--|go` · 6 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N9.8-ecran-rr-rennes-renovation-mobile-express-rrn-me` #54 « TK-RRN-2027-008192 »
  - ailleurs : 06:F6.10-fiche-ticket-sans-bouton-avoir, 23:E23.6-menu-etablissement-paiement-en-ligne, 04:E4.10-creer-facture-adresse-et-reference

## `contenu|retourner ce produit|avfnew` · 3 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.9-achat-rattache-transport` #33 « Retourner ce produit »

## `contenu|voir el---|` · 2 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.0-factures-recues-exemples` #45 « Voir EL-2027-11-47983 »

## `contenu|voir ir--|` · 2 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.0-factures-recues-exemples` #49 « Voir IR-2027-04418 »

## `contenu|carte microsd go|go` · 1 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N9.8-ecran-rr-rennes-renovation-mobile-express-rrn-me` #64 « Carte microSD 128 Go »
  - ailleurs : 26:N26.20-produits-panneau-etablissement-vue-s-haddad-prop, 03:E3.6-taux-a-une-date, 03:E3.6-taux-corse

## `contenu|ce qui en est né ↕|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.0-factures-recues-exemples` #40 « Ce qui en est né ↕ »

## `contenu|charge à valider · fournitures · imprimerie rapide · ir--|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.7-facture-recue-fournitures` #36 « Charge à valider · Fournitures · Imprimerie Rapide · IR-2027-04418 »
  - suggestion : `X9.7-charge-fournitures` (0.6) · Charge à valider · fournitures de bureau
  - suggestion : `X9.1-charge-loyer` (0.4) · Charge à valider · loyer
  - suggestion : `X9.10-charge-cadeaux` (0.4) · Charge à valider · cadeaux, un bénéficiaire par ligne

## `contenu|créer un avoir fournisseur|avfnew` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.9-achat-rattache-transport` #32 « Créer un avoir fournisseur »

## `contenu|déclarer un autre expert-comptable|cabdecl` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N9.1-cabinet-comptable-societe-vu-proprietaire` #29 « Déclarer un autre expert-comptable »
  - suggestion : `X9.4-facture-recue-honoraires` (0.5) · Facture reçue · honoraires de l’expert-comptable

## `contenu|déconnexion|umout` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N9.8-ecran-rr-rennes-renovation-mobile-express-rrn-me` #35 « Déconnexion »

## `contenu|enregistrer|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N9.1-cabinet-comptable-societe-vu-proprietaire` #27 « Enregistrer »

## `contenu|fac-rrn--|go` · 1 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N9.8-ecran-rr-rennes-renovation-mobile-express-rrn-me` #61 « FAC-RRN-2027-000391 »
  - ailleurs : 06:F6.10-fiche-ticket-sans-bouton-avoir, 23:E23.6-menu-etablissement-paiement-en-ligne, 04:E4.10-creer-facture-adresse-et-reference

## `contenu|facture d’achat|go` · 1 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N9.8-ecran-rr-rennes-renovation-mobile-express-rrn-me` #34 « Facture d’achat »
  - suggestion : `X9.0-factures-recues-exemples` · Factures d’achat · onglet « Reçues », les exemples de factures de frais
  - suggestion : `X9.1-facture-recue-loyer` · Facture reçue · loyer du local commercial
  - suggestion : `X9.2-facture-recue-electricite` · Facture reçue · électricité
  - ailleurs : 09:N9.4-facture-recue-a-traiter, 09:N9.4-facture-recue-achat-valide, 09:N9.4-facture-recue-charge

## `contenu|factures d’achat|go` · 1 élément(s) · 1 page(s)
- motif : route d'écran : plusieurs pages de la partie
- premier : `X9.9-achat-rattache-transport` #31 « Factures d’achat »
  - suggestion : `X9.0-factures-recues-exemples` · Factures d’achat · onglet « Reçues », les exemples de factures de frais
  - suggestion : `X9.1-facture-recue-loyer` · Facture reçue · loyer du local commercial
  - suggestion : `X9.2-facture-recue-electricite` · Facture reçue · électricité

## `contenu|fournisseur ↕|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.0-factures-recues-exemples` #38 « Fournisseur ↕ »

## `contenu|importées en charge ou rattachées à un achat|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.0-factures-recues-exemples` #34 « Importées 1 en charge ou rattachées à un achat »
  - suggestion : `X9.1-charge-loyer` (0.25) · Charge à valider · loyer
  - suggestion : `X9.1-facture-recue-loyer` (0.25) · Facture reçue · loyer du local commercial
  - suggestion : `X9.10-charge-cadeaux` (0.25) · Charge à valider · cadeaux, un bénéficiaire par ligne

## `contenu|l’inviter à créer son espace|cabinv` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N9.1-cabinet-comptable-societe-vu-proprietaire` #30 « L’inviter à créer son espace »

## `contenu|mettre fin au lien|cabfin` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N9.1-cabinet-comptable-societe-vu-proprietaire` #28 « Mettre fin au lien »

## `contenu|net à payer ↕|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.0-factures-recues-exemples` #41 « Net à payer ↕ »
  - suggestion : `X9.6-facture-recue-hotel` (1.0) · Facture reçue · hôtel du dirigeant en déplacement

## `contenu|nouveau devis|go` · 1 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N9.8-ecran-rr-rennes-renovation-mobile-express-rrn-me` #33 « Nouveau devis »
  - ailleurs : 26:N26.20-devis-panneau-etablissement-vue-s-haddad-proprie, 07:E7.1-devis-colonne-envoi, 07:E7.1-devis-etat-retracte

## `contenu|nouvelle facture d’achat n|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.0-factures-recues-exemples` #30 « Nouvelle facture d’achat N »
  - suggestion : `X9.9-achat-rattache-transport` (0.67) · Facture d’achat · frais d’approche rattachés
  - suggestion : `X9.9-facture-recue-transport` (0.67) · Facture reçue · transport des marchandises d’un achat
  - suggestion : `X9.1-charge-loyer` (0.33) · Charge à valider · loyer

## `contenu|nouvelle facture|go` · 1 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N9.8-ecran-rr-rennes-renovation-mobile-express-rrn-me` #32 « Nouvelle facture »
  - ailleurs : 06:F6.10-fiche-ticket-sans-bouton-avoir, 23:E23.6-menu-etablissement-paiement-en-ligne, 04:E4.10-creer-facture-adresse-et-reference

## `contenu|numéro ↕|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.0-factures-recues-exemples` #37 « Numéro ↕ »

## `contenu|produits en stock bas|go` · 1 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N9.8-ecran-rr-rennes-renovation-mobile-express-rrn-me` #63 « Produits en stock bas »
  - ailleurs : 26:N26.20-produits-panneau-etablissement-vue-s-haddad-prop, 03:E3.6-taux-a-une-date, 03:E3.6-taux-corse

## `contenu|rattacher à une facture d’achat|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.9-facture-recue-transport` #33 « Rattacher à une facture d’achat »
  - suggestion : `X9.9-achat-rattache-transport` (0.67) · Facture d’achat · frais d’approche rattachés
  - suggestion : `X9.0-factures-recues-exemples` (0.33) · Factures d’achat · onglet « Reçues », les exemples de factures de frais
  - suggestion : `X9.1-charge-loyer` (0.33) · Charge à valider · loyer

## `contenu|refusées ou en litige le fournisseur doit répondre|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.0-factures-recues-exemples` #35 « Refusées ou en litige 2 le fournisseur doit répondre »
  - suggestion : `X9.2-facture-recue-electricite-en-litige` (0.2) · Facture reçue · électricité contestée (en litige)

## `contenu|reçue le ↕|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.0-factures-recues-exemples` #42 « Reçue le ↕ »
  - suggestion : `X9.1-charge-loyer` (1.0) · Charge à valider · loyer
  - suggestion : `X9.1-facture-recue-loyer` (1.0) · Facture reçue · loyer du local commercial
  - suggestion : `X9.10-facture-recue-cadeaux` (1.0) · Facture reçue · dix coffrets cadeaux pour dix clients

## `contenu|statut ↕|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.0-factures-recues-exemples` #39 « Statut ↕ »

## `contenu|voir fac-cab--|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.0-factures-recues-exemples` #50 « Voir FAC-CAB-2027-000294 »

## `contenu|voir fc--|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.0-factures-recues-exemples` #43 « Voir FC-2027-1342 »

## `contenu|voir hpe--|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.0-factures-recues-exemples` #48 « Voir HPE-2027-6218 »

## `contenu|voir les factures à encaisser|go` · 1 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N9.8-ecran-rr-rennes-renovation-mobile-express-rrn-me` #62 « Voir les factures à encaisser »
  - ailleurs : 06:F6.10-fiche-ticket-sans-bouton-avoir, 23:E23.6-menu-etablissement-paiement-en-ligne, 04:E4.10-creer-facture-adresse-et-reference

## `contenu|voir les retenues|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N9.8-ecran-rr-rennes-renovation-mobile-express-rrn-me` #60 « Voir les retenues »

## `contenu|voir loy---|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.0-factures-recues-exemples` #46 « Voir LOY-2027-12-0418 »

## `contenu|voir sc--|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.0-factures-recues-exemples` #44 « Voir SC-2027-0092417 »

## `contenu|voir tp---|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.0-factures-recues-exemples` #53 « Voir TP-2027-11-308841 »

## `contenu|voir trv---|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.0-factures-recues-exemples` #47 « Voir TRV-2027-11-0771 »

## `contenu|voir|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N9.8-ecran-rr-rennes-renovation-mobile-express-rrn-me` #43 « Voir »

## `contenu|à traiter à importer, refuser ou contester|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.0-factures-recues-exemples` #33 « À traiter 8 à importer, refuser ou contester »
  - suggestion : `X9.1-facture-recue-loyer` (0.75) · Facture reçue · loyer du local commercial
  - suggestion : `X9.7-refuser-doublon` (0.25) · Facture reçue · fenêtre « Refuser » avec le motif DOUBLON

## `fenetre|annuler|` · 1 élément(s) · 1 page(s)
- motif : fermer la fenêtre : aucun fond identique unique, voir les pages proches
- premier : `X9.7-refuser-doublon` #38 « Annuler »
  - suggestion : `X9.7-facture-recue-fournitures-doublon` (0.881) · Facture reçue · la copie en doublon, refusée
  - suggestion : `X9.7-facture-recue-fournitures` (0.872) · Facture reçue · fournitures de bureau (la première réception)
  - suggestion : `X9.5-facture-recue-gazole` (0.439) · Facture reçue · gazole de la voiture de tourisme du dirigeant

## `fenetre|refuser la facture|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X9.7-refuser-doublon` #39 « Refuser la facture »
  - suggestion : `X9.1-facture-recue-loyer` (1.0) · Facture reçue · loyer du local commercial
  - suggestion : `X9.1-charge-loyer` (0.5) · Charge à valider · loyer
  - suggestion : `X9.10-facture-recue-cadeaux` (0.5) · Facture reçue · dix coffrets cadeaux pour dix clients
