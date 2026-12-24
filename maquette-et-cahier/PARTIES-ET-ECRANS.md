# Parties et écrans

Chaque écran de la maquette unique rangé dans une seule des 26 parties, avec son état de style (`.claude/rules/nouveau-piliqi.md`, `ecrans.md`). Le plan par partie (151 parties, une par entrée de menu et par onglet) dit, pour chaque écran, ses boutons, ses tables et son lot.

## Les 26 parties

1. Socle : moteur, session, sociétés, établissements, comptes, autorisations
2. Inscription, vérification, connexion et double authentification
3. Paramètres fiscaux, régime de TVA, taux par territoire, versions des règles
4. Catalogue : clients, fournisseurs de la société, services, VIES
5. Produits, achats et stock
6. Ventes, paiements, avoirs, caisse sécurisée et clôtures
7. Devis, envois, preuves d'opération, ventes hors de France
8. Activités des établissements : restauration, hébergement, chantiers, location
9. Facture électronique et e-reporting (SUPER PDP)
10. Charges, TVA de la société, crédit de TVA, banque de la société
11. Tableaux de bord, graphiques, téléchargements par période, comptabilité de la société
12. Livre de police et objets d'occasion
13. Cabinets, équipe du cabinet et lien avec le client
14. Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré
15. Échanges entre le cabinet et le client lié (M18) et « Mon cabinet »
16. Production comptable du cabinet, première partie (M01 à M07)
17. Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires)
18. Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine
19. Stock avancé : comptage, casse, catégories, unités, import, cession d'un établissement
20. Pièces jointes, contacts et coordonnées bancaires des fournisseurs
21. Données personnelles, conservation et effacements
22. Sans objet : PILIQI n'a pas d'API
23. Intégrations externes et paiement en ligne
24. Abonnements et facturation des sociétés par l'éditeur
25. Administration de l'éditeur
26. Écrans communs et finition

## États de style

- **(a)** redessiné et accepté.
- **(b)** couvert par une image acceptée.
- **(c)** de la maquette unique, gardé tel quel : il ne change que pour y ajouter une fonctionnalité qui manque, dans son aspect (décision de l'éditeur).
- **(d)** de l'espace du cabinet, à moderniser au style des écrans nouveaux, chaque image passant à l'éditeur (décision de l'éditeur).

## Les 229 écrans

### Espace établissement (panneau `app`) · 74 écrans

| N° | Titre affiché | Route | Accès | Partie | État |
| --- | --- | --- | --- | --- | --- |
| 001 | Tableau de bord · établissement MTR | `{"v":"m","g":"MTR","t":"dash"}` | hperrin | 11 · Tableaux de bord, graphiques, téléchargements par période, comptabilité de la société | (c) maquette unique, gardé tel quel |
| 002 | Charges de l'établissement · établissement MTR | `{"v":"m","g":"MTR","t":"charges"}` | hperrin | 10 · Charges, TVA de la société, crédit de TVA, banque de la société | (c) maquette unique, gardé tel quel |
| 003 | La société · établissement MTR | `{"v":"m","g":"MTR","t":"societe"}` | hperrin | 1 · Socle : moteur, session, sociétés, établissements, comptes, autorisations | (c) maquette unique, gardé tel quel |
| 004 | Caisse · établissement MTR | `{"v":"m","g":"MTR","t":"caisse"}` | hperrin | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures | (c) maquette unique, gardé tel quel |
| 005 | Clients · établissement MTR | `{"v":"m","g":"MTR","t":"clients"}` | hperrin | 4 · Catalogue : clients, fournisseurs de la société, services, VIES | (c) maquette unique, gardé tel quel |
| 006 | Devis · établissement MTR | `{"v":"m","g":"MTR","t":"devis"}` | hperrin | 7 · Devis, envois, preuves d'opération, ventes hors de France | (c) maquette unique, gardé tel quel |
| 007 | Factures · établissement MTR | `{"v":"m","g":"MTR","t":"factures"}` | hperrin | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures | (c) maquette unique, gardé tel quel |
| 008 | Avoirs · établissement MTR | `{"v":"m","g":"MTR","t":"avoirs"}` | hperrin | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures | (c) maquette unique, gardé tel quel |
| 009 | Paiements · établissement MTR | `{"v":"m","g":"MTR","t":"paiements"}` | hperrin | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures | (c) maquette unique, gardé tel quel |
| 010 | Les caisses · établissement MTR | `{"v":"m","g":"MTR","t":"releves"}` | hperrin | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures | (c) maquette unique, gardé tel quel |
| 011 | Clôtures de caisse · établissement MTR | `{"v":"m","g":"MTR","t":"clotures"}` | hperrin | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures | (c) maquette unique, gardé tel quel |
| 012 | E-reporting · établissement MTR | `{"v":"m","g":"MTR","t":"ereporting"}` | hperrin | 9 · Facture électronique et e-reporting (SUPER PDP) | (c) maquette unique, gardé tel quel |
| 013 | Caisse sécurisée · établissement MTR | `{"v":"m","g":"MTR","t":"registre"}` | hperrin | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures | (c) maquette unique, gardé tel quel |
| 014 | Télécharger les documents · établissement MTR | `{"v":"m","g":"MTR","t":"dl"}` | hperrin | 11 · Tableaux de bord, graphiques, téléchargements par période, comptabilité de la société | (c) maquette unique, gardé tel quel |
| 015 | Produits · établissement MTR | `{"v":"m","g":"MTR","t":"produits"}` | hperrin | 5 · Produits, achats et stock | (c) maquette unique, gardé tel quel |
| 016 | Services · établissement MTR | `{"v":"m","g":"MTR","t":"services"}` | hperrin | 4 · Catalogue : clients, fournisseurs de la société, services, VIES | (c) maquette unique, gardé tel quel |
| 017 | Fournisseurs · établissement MTR | `{"v":"m","g":"MTR","t":"fournisseurs"}` | hperrin | 4 · Catalogue : clients, fournisseurs de la société, services, VIES | (c) maquette unique, gardé tel quel |
| 018 | Factures d’achat · établissement MTR | `{"v":"m","g":"MTR","t":"achats"}` | hperrin | 5 · Produits, achats et stock | (c) maquette unique, gardé tel quel |
| 019 | Avoirs fournisseur · établissement MTR | `{"v":"m","g":"MTR","t":"avf"}` | hperrin | 5 · Produits, achats et stock | (c) maquette unique, gardé tel quel |
| 020 | Inventaire d’ouverture · établissement MTR | `{"v":"m","g":"MTR","t":"inventaire"}` | hperrin | 5 · Produits, achats et stock | (c) maquette unique, gardé tel quel |
| 021 | Livre de police · établissement MTR | `{"v":"m","g":"MTR","t":"police"}` | hperrin | 12 · Livre de police et objets d'occasion | (c) maquette unique, gardé tel quel |
| 022 | Coordonnées · établissement MTR | `{"v":"m","g":"MTR","t":"coord"}` | hperrin | 1 · Socle : moteur, session, sociétés, établissements, comptes, autorisations | (c) maquette unique, gardé tel quel |
| 023 | Équipe de l'établissement · établissement MTR | `{"v":"m","g":"MTR","t":"equipe"}` | hperrin | 1 · Socle : moteur, session, sociétés, établissements, comptes, autorisations | (a) redessiné au module 1, accepté : `B-equipe` (fenêtres `B-autorisations-*`, `B-cocher-je-vends`, refus `C1`, `C2`) |
| 024 | Postes reconnus · établissement MTR | `{"v":"m","g":"MTR","t":"postes"}` | hperrin | 2 · Inscription, vérification, connexion et double authentification | (c) maquette unique, gardé tel quel |
| 025 | Factures et devis · établissement MTR | `{"v":"m","g":"MTR","t":"pfact"}` | hperrin | 7 · Devis, envois, preuves d'opération, ventes hors de France | (c) maquette unique, gardé tel quel |
| 026 | Prix de vente · établissement MTR | `{"v":"m","g":"MTR","t":"pprix"}` | hperrin | 5 · Produits, achats et stock | (c) maquette unique, gardé tel quel |
| 027 | Relances · établissement MTR | `{"v":"m","g":"MTR","t":"prel"}` | hperrin | 7 · Devis, envois, preuves d'opération, ventes hors de France | (c) maquette unique, gardé tel quel |
| 028 | Tableau de bord · établissement VIN | `{"v":"m","g":"VIN","t":"dash"}` | tgirard | 11 · Tableaux de bord, graphiques, téléchargements par période, comptabilité de la société | (c) maquette unique, gardé tel quel |
| 029 | La société · établissement VIN | `{"v":"m","g":"VIN","t":"societe"}` | tgirard | 1 · Socle : moteur, session, sociétés, établissements, comptes, autorisations | (c) maquette unique, gardé tel quel |
| 030 | Caisse · établissement VIN | `{"v":"m","g":"VIN","t":"caisse"}` | tgirard | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures | (c) maquette unique, gardé tel quel |
| 031 | Clients · établissement VIN | `{"v":"m","g":"VIN","t":"clients"}` | tgirard | 4 · Catalogue : clients, fournisseurs de la société, services, VIES | (c) maquette unique, gardé tel quel |
| 032 | Devis · établissement VIN | `{"v":"m","g":"VIN","t":"devis"}` | tgirard | 7 · Devis, envois, preuves d'opération, ventes hors de France | (c) maquette unique, gardé tel quel |
| 033 | Factures · établissement VIN | `{"v":"m","g":"VIN","t":"factures"}` | tgirard | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures | (c) maquette unique, gardé tel quel |
| 034 | Avoirs · établissement VIN | `{"v":"m","g":"VIN","t":"avoirs"}` | tgirard | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures | (c) maquette unique, gardé tel quel |
| 035 | Paiements · établissement VIN | `{"v":"m","g":"VIN","t":"paiements"}` | tgirard | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures | (c) maquette unique, gardé tel quel |
| 036 | Ma caisse · établissement VIN | `{"v":"m","g":"VIN","t":"releves"}` | tgirard | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures | (c) maquette unique, gardé tel quel |
| 037 | Produits · établissement VIN | `{"v":"m","g":"VIN","t":"produits"}` | tgirard | 5 · Produits, achats et stock | (c) maquette unique, gardé tel quel |
| 038 | Services · établissement VIN | `{"v":"m","g":"VIN","t":"services"}` | tgirard | 4 · Catalogue : clients, fournisseurs de la société, services, VIES | (c) maquette unique, gardé tel quel |
| 039 | Livre de police · établissement VIN | `{"v":"m","g":"VIN","t":"police"}` | tgirard | 12 · Livre de police et objets d'occasion | (c) maquette unique, gardé tel quel |
| 040 | Tableau de bord · établissement LYO | `{"v":"m","g":"LYO","t":"dash"}` | mjoseph | 11 · Tableaux de bord, graphiques, téléchargements par période, comptabilité de la société | (c) maquette unique, gardé tel quel |
| 041 | Charges de l'établissement · établissement LYO | `{"v":"m","g":"LYO","t":"charges"}` | mjoseph | 10 · Charges, TVA de la société, crédit de TVA, banque de la société | (c) maquette unique, gardé tel quel |
| 042 | La société · établissement LYO | `{"v":"m","g":"LYO","t":"societe"}` | mjoseph | 1 · Socle : moteur, session, sociétés, établissements, comptes, autorisations | (c) maquette unique, gardé tel quel |
| 043 | Caisse · établissement LYO | `{"v":"m","g":"LYO","t":"caisse"}` | mjoseph | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures | (c) maquette unique, gardé tel quel |
| 044 | Clients · établissement LYO | `{"v":"m","g":"LYO","t":"clients"}` | mjoseph | 4 · Catalogue : clients, fournisseurs de la société, services, VIES | (c) maquette unique, gardé tel quel |
| 045 | Devis · établissement LYO | `{"v":"m","g":"LYO","t":"devis"}` | mjoseph | 7 · Devis, envois, preuves d'opération, ventes hors de France | (c) maquette unique, gardé tel quel |
| 046 | Factures · établissement LYO | `{"v":"m","g":"LYO","t":"factures"}` | mjoseph | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures | (c) maquette unique, gardé tel quel |
| 047 | Avoirs · établissement LYO | `{"v":"m","g":"LYO","t":"avoirs"}` | mjoseph | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures | (c) maquette unique, gardé tel quel |
| 048 | Paiements · établissement LYO | `{"v":"m","g":"LYO","t":"paiements"}` | mjoseph | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures | (c) maquette unique, gardé tel quel |
| 049 | Les caisses · établissement LYO | `{"v":"m","g":"LYO","t":"releves"}` | mjoseph | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures | (c) maquette unique, gardé tel quel |
| 050 | Clôtures de caisse · établissement LYO | `{"v":"m","g":"LYO","t":"clotures"}` | mjoseph | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures | (c) maquette unique, gardé tel quel |
| 051 | E-reporting · établissement LYO | `{"v":"m","g":"LYO","t":"ereporting"}` | mjoseph | 9 · Facture électronique et e-reporting (SUPER PDP) | (c) maquette unique, gardé tel quel |
| 052 | Caisse sécurisée · établissement LYO | `{"v":"m","g":"LYO","t":"registre"}` | mjoseph | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures | (c) maquette unique, gardé tel quel |
| 053 | Télécharger les documents · établissement LYO | `{"v":"m","g":"LYO","t":"dl"}` | mjoseph | 11 · Tableaux de bord, graphiques, téléchargements par période, comptabilité de la société | (c) maquette unique, gardé tel quel |
| 054 | Produits · établissement LYO | `{"v":"m","g":"LYO","t":"produits"}` | mjoseph | 5 · Produits, achats et stock | (c) maquette unique, gardé tel quel |
| 055 | Services · établissement LYO | `{"v":"m","g":"LYO","t":"services"}` | mjoseph | 4 · Catalogue : clients, fournisseurs de la société, services, VIES | (c) maquette unique, gardé tel quel |
| 056 | Fournisseurs · établissement LYO | `{"v":"m","g":"LYO","t":"fournisseurs"}` | mjoseph | 4 · Catalogue : clients, fournisseurs de la société, services, VIES | (c) maquette unique, gardé tel quel |
| 057 | Factures d’achat · établissement LYO | `{"v":"m","g":"LYO","t":"achats"}` | mjoseph | 5 · Produits, achats et stock | (c) maquette unique, gardé tel quel |
| 058 | Avoirs fournisseur · établissement LYO | `{"v":"m","g":"LYO","t":"avf"}` | mjoseph | 5 · Produits, achats et stock | (c) maquette unique, gardé tel quel |
| 059 | Inventaire d’ouverture · établissement LYO | `{"v":"m","g":"LYO","t":"inventaire"}` | mjoseph | 5 · Produits, achats et stock | (c) maquette unique, gardé tel quel |
| 060 | Coordonnées · établissement LYO | `{"v":"m","g":"LYO","t":"coord"}` | mjoseph | 1 · Socle : moteur, session, sociétés, établissements, comptes, autorisations | (c) maquette unique, gardé tel quel |
| 061 | Équipe de l'établissement · établissement LYO | `{"v":"m","g":"LYO","t":"equipe"}` | mjoseph | 1 · Socle : moteur, session, sociétés, établissements, comptes, autorisations | (a) redessiné au module 1, accepté : `B-equipe` (fenêtres `B-autorisations-*`, `B-cocher-je-vends`, refus `C1`, `C2`) |
| 062 | Postes reconnus · établissement LYO | `{"v":"m","g":"LYO","t":"postes"}` | mjoseph | 2 · Inscription, vérification, connexion et double authentification | (c) maquette unique, gardé tel quel |
| 063 | Factures et devis · établissement LYO | `{"v":"m","g":"LYO","t":"pfact"}` | mjoseph | 7 · Devis, envois, preuves d'opération, ventes hors de France | (c) maquette unique, gardé tel quel |
| 064 | Prix de vente · établissement LYO | `{"v":"m","g":"LYO","t":"pprix"}` | mjoseph | 5 · Produits, achats et stock | (c) maquette unique, gardé tel quel |
| 065 | Relances · établissement LYO | `{"v":"m","g":"LYO","t":"prel"}` | mjoseph | 7 · Devis, envois, preuves d'opération, ventes hors de France | (c) maquette unique, gardé tel quel |
| 066 | Créer Devis · établissement MTR | `{"v":"m","g":"MTR","t":"devis","x":"new"}` | hperrin | 7 · Devis, envois, preuves d'opération, ventes hors de France | (c) maquette unique, gardé tel quel |
| 067 | Créer Facture · établissement MTR | `{"v":"m","g":"MTR","t":"factures","x":"new"}` | hperrin | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures | (c) maquette unique, gardé tel quel |
| 068 | Nouvel avoir · établissement MTR | `{"v":"m","g":"MTR","t":"avoirs","x":"new"}` | hperrin | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures | (c) maquette unique, gardé tel quel |
| 069 | Nouveau paiement · établissement MTR | `{"v":"m","g":"MTR","t":"paiements","x":"new"}` | hperrin | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures | (c) maquette unique, gardé tel quel |
| 070 | Nouveau produit · établissement MTR | `{"v":"m","g":"MTR","t":"produits","x":"new"}` | hperrin | 5 · Produits, achats et stock | (c) maquette unique, gardé tel quel |
| 071 | Nouveau service · établissement MTR | `{"v":"m","g":"MTR","t":"services","x":"new"}` | hperrin | 4 · Catalogue : clients, fournisseurs de la société, services, VIES | (c) maquette unique, gardé tel quel |
| 072 | Nouveau fournisseur · établissement MTR | `{"v":"m","g":"MTR","t":"fournisseurs","x":"new"}` | hperrin | 4 · Catalogue : clients, fournisseurs de la société, services, VIES | (c) maquette unique, gardé tel quel |
| 073 | Nouvelle facture d’achat · établissement MTR | `{"v":"m","g":"MTR","t":"achats","x":"new"}` | hperrin | 5 · Produits, achats et stock | (c) maquette unique, gardé tel quel |
| 074 | Créer Client · établissement MTR | `{"v":"m","g":"MTR","t":"clients","x":"new"}` | hperrin | 4 · Catalogue : clients, fournisseurs de la société, services, VIES | (c) maquette unique, gardé tel quel |

### Espace société (panneau `societe`) · 35 écrans

| N° | Titre affiché | Route | Accès | Partie | État |
| --- | --- | --- | --- | --- | --- |
| 075 | Bonjour J. Morel | `{"v":"acc"}` | jmorel, srenaud, drak, nlebrun, shaddad, lfontaine, hperrin, tgirard, jmasson, cferrand, lferrand, mjoseph | 11 · Tableaux de bord, graphiques, téléchargements par période, comptabilité de la société | (c) maquette unique, gardé tel quel |
| 076 | Stock et occasions · Registre des objets | `{"v":"fin","t":"stock","x":"reg"}` | jmorel, srenaud, drak, nlebrun, shaddad, lfontaine, hperrin, tgirard, jmasson, cferrand, lferrand, mjoseph | 12 · Livre de police et objets d'occasion | (c) maquette unique, gardé tel quel |
| 077 | Stock et occasions · Livre de police | `{"v":"fin","t":"stock","x":"lp"}` | jmorel, srenaud, drak, nlebrun, shaddad, lfontaine, hperrin, tgirard, jmasson, cferrand, lferrand, mjoseph | 12 · Livre de police et objets d'occasion | (c) maquette unique, gardé tel quel |
| 078 | Stock et occasions · Dépôt-vente | `{"v":"fin","t":"stock","x":"dep"}` | jmorel, srenaud, drak, nlebrun, shaddad, lfontaine, hperrin, tgirard, jmasson, cferrand, lferrand, mjoseph | 12 · Livre de police et objets d'occasion | (c) maquette unique, gardé tel quel |
| 079 | Stock et occasions · TVA sur marge | `{"v":"fin","t":"stock","x":"marge"}` | jmorel, srenaud, drak, nlebrun, shaddad, lfontaine, hperrin, tgirard, jmasson, cferrand, lferrand, mjoseph | 12 · Livre de police et objets d'occasion | (c) maquette unique, gardé tel quel |
| 080 | Charges | `{"v":"fin","t":"charges"}` | jmorel, srenaud, nlebrun, shaddad, lfontaine, jmasson, cferrand, lferrand | 10 · Charges, TVA de la société, crédit de TVA, banque de la société | (c) maquette unique, gardé tel quel |
| 081 | TVA | `{"v":"fin","t":"tva"}` | jmorel, srenaud, nlebrun, shaddad, lfontaine, jmasson, cferrand | 10 · Charges, TVA de la société, crédit de TVA, banque de la société | (c) maquette unique, gardé tel quel |
| 082 | Trésorerie | `{"v":"fin","t":"treso"}` | jmorel, srenaud, drak, nlebrun, shaddad, lfontaine, jmasson, cferrand | 10 · Charges, TVA de la société, crédit de TVA, banque de la société | (c) maquette unique, gardé tel quel |
| 083 | Impôts et taxes | `{"v":"fin","t":"impots"}` | jmorel, srenaud, drak | 10 · Charges, TVA de la société, crédit de TVA, banque de la société | (c) maquette unique, gardé tel quel |
| 084 | Rémunérations | `{"v":"fin","t":"remu"}` | jmorel, srenaud | 18 · Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine | (c) maquette unique, gardé tel quel |
| 085 | Associés et dividendes | `{"v":"fin","t":"assoc"}` | jmorel, srenaud | 18 · Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine | (c) maquette unique, gardé tel quel |
| 086 | Ventes | `{"v":"ventes"}` | jmorel, srenaud, drak | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures | (c) maquette unique, gardé tel quel |
| 087 | Achats et dépenses | `{"v":"achats"}` | jmorel, srenaud, drak | 10 · Charges, TVA de la société, crédit de TVA, banque de la société | (c) maquette unique, gardé tel quel |
| 088 | Vue d’ensemble | `{"v":"mc","t":"over"}` | jmorel, srenaud, drak, nlebrun, shaddad, lfontaine, jmasson, cferrand | 15 · Échanges entre le cabinet et le client lié (M18) et « Mon cabinet » | (c) maquette unique, gardé tel quel |
| 089 | À faire | `{"v":"mc","t":"todo"}` | jmorel, srenaud, nlebrun, shaddad, lfontaine, jmasson, cferrand | 15 · Échanges entre le cabinet et le client lié (M18) et « Mon cabinet » | (c) maquette unique, gardé tel quel |
| 090 | Messages | `{"v":"mc","t":"msg"}` | jmorel, srenaud, nlebrun, shaddad, lfontaine, jmasson, cferrand | 15 · Échanges entre le cabinet et le client lié (M18) et « Mon cabinet » | (c) maquette unique, gardé tel quel |
| 091 | Documents | `{"v":"mc","t":"docs"}` | jmorel, srenaud, nlebrun, shaddad, lfontaine, jmasson, cferrand | 15 · Échanges entre le cabinet et le client lié (M18) et « Mon cabinet » | (c) maquette unique, gardé tel quel |
| 092 | Banque | `{"v":"mc","t":"banque"}` | jmorel, srenaud, nlebrun, shaddad, lfontaine, jmasson, cferrand | 10 · Charges, TVA de la société, crédit de TVA, banque de la société | (c) maquette unique, gardé tel quel |
| 093 | Comptabilité | `{"v":"mc","t":"compta"}` | jmorel, srenaud, nlebrun, shaddad, lfontaine, jmasson, cferrand | 16 · Production comptable du cabinet, première partie (M01 à M07) | (c) maquette unique, gardé tel quel |
| 094 | Déclarations | `{"v":"mc","t":"decl"}` | jmorel, srenaud, nlebrun, shaddad, lfontaine, jmasson, cferrand | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | (c) maquette unique, gardé tel quel |
| 095 | Paie | `{"v":"mc","t":"paie"}` | jmorel | 18 · Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine | (c) maquette unique, gardé tel quel |
| 096 | Juridique | `{"v":"mc","t":"jur"}` | jmorel, srenaud, nlebrun, shaddad, lfontaine, jmasson, cferrand | 18 · Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine | (c) maquette unique, gardé tel quel |
| 097 | Mission et honoraires | `{"v":"mc","t":"mission"}` | jmorel, srenaud, nlebrun, shaddad, lfontaine, jmasson, cferrand | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | (c) maquette unique, gardé tel quel |
| 098 | SAS Atelier Morel | `{"v":"mir"}` | jmorel, srenaud, nlebrun, shaddad, lfontaine, jmasson, cferrand | 15 · Échanges entre le cabinet et le client lié (M18) et « Mon cabinet » | (c) maquette unique, gardé tel quel |
| 099 | Liaison et partage | `{"v":"mc","t":"liaison"}` | jmorel, srenaud, drak, nlebrun, shaddad, lfontaine, jmasson, cferrand | 13 · Cabinets, équipe du cabinet et lien avec le client | (c) maquette unique, gardé tel quel |
| 100 | Identité et paramètres fiscaux | `{"v":"soc","t":"id"}` | jmorel, srenaud, drak, nlebrun, shaddad, lfontaine, jmasson, cferrand | 1 · Socle : moteur, session, sociétés, établissements, comptes, autorisations | (c) maquette unique, gardé tel quel |
| 101 | Comptes et rôles | `{"v":"soc","t":"roles"}` | jmorel, srenaud, drak, nlebrun, shaddad, lfontaine, jmasson, cferrand, lferrand | 1 · Socle : moteur, session, sociétés, établissements, comptes, autorisations | (c) maquette unique, gardé tel quel |
| 102 | Journal d’audit | `{"v":"soc","t":"audit"}` | jmorel, srenaud, drak, nlebrun, shaddad, jmasson, cferrand | 1 · Socle : moteur, session, sociétés, établissements, comptes, autorisations | (c) maquette unique, gardé tel quel |
| 103 | Cabinet comptable | `{"v":"s","t":"cab"}` | nlebrun, shaddad, jmasson, cferrand | 13 · Cabinets, équipe du cabinet et lien avec le client | (c) maquette unique, gardé tel quel |
| 104 | Vérification de la société | `{"v":"s","t":"verif"}` | nlebrun, shaddad, lfontaine, jmasson, cferrand, lferrand | 2 · Inscription, vérification, connexion et double authentification | (b) couvert par `V2-verification-attente` du module 2 (états `V3` à `V8`) |
| 105 | Établissements | `{"v":"soc","t":"etabs"}` | nlebrun, shaddad, lfontaine, jmasson, cferrand, lferrand | 1 · Socle : moteur, session, sociétés, établissements, comptes, autorisations | (a) redessiné au module 1, accepté : `A-etablissements` (création `A-creation*`, fiche `A-modification*`, refus `C3` à `C5`) |
| 106 | Paramètres fiscaux de la société | `{"v":"s","t":"fisc"}` | nlebrun, shaddad, lfontaine, jmasson, cferrand | 3 · Paramètres fiscaux, régime de TVA, taux par territoire, versions des règles | (c) maquette unique, gardé tel quel |
| 107 | Les caisses | `{"v":"s","t":"caisses"}` | nlebrun, shaddad, lfontaine, jmasson, cferrand, lferrand | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures | (c) maquette unique, gardé tel quel |
| 108 | Télécharger les documents | `{"v":"s","t":"dl"}` | nlebrun, shaddad, lfontaine, jmasson, cferrand, lferrand | 11 · Tableaux de bord, graphiques, téléchargements par période, comptabilité de la société | (c) maquette unique, gardé tel quel |
| 109 | Stock et occasions | `{"v":"fin","t":"stock"}` | nlebrun, shaddad, lfontaine, jmasson | 12 · Livre de police et objets d'occasion | (c) maquette unique, gardé tel quel |

### Espace cabinet (panneau `cabinet`) · 120 écrans

| N° | Titre affiché | Route | Accès | Partie | État |
| --- | --- | --- | --- | --- | --- |
| 110 | Bonjour Claire | `{"v":"home"}` | claire, paul, ines, sarah, marc | 13 · Cabinets, équipe du cabinet et lien avec le client | (d) à moderniser |
| 111 | Atelier Morel · Synthèse | `{"v":"dos","d":"0427","t":"syn"}` | claire, paul, ines, sarah, marc | 16 · Production comptable du cabinet, première partie (M01 à M07) | (d) à moderniser |
| 112 | Atelier Morel · Fiche | `{"v":"dos","d":"0427","t":"fiche"}` | claire, paul, ines, sarah, marc | 16 · Production comptable du cabinet, première partie (M01 à M07) | (d) à moderniser |
| 113 | Atelier Morel · Pièces | `{"v":"dos","d":"0427","t":"pieces"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | (d) à moderniser |
| 114 | Atelier Morel · Charges | `{"v":"dos","d":"0427","t":"charges"}` | claire, paul, ines, sarah | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | (d) à moderniser |
| 115 | Atelier Morel · Banque | `{"v":"dos","d":"0427","t":"banque"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | (d) à moderniser |
| 116 | Atelier Morel · Écritures | `{"v":"dos","d":"0427","t":"ecr"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | (d) à moderniser |
| 117 | Atelier Morel · Comptes | `{"v":"dos","d":"0427","t":"comptes"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | (d) à moderniser |
| 118 | Atelier Morel · TVA | `{"v":"dos","d":"0427","t":"tva"}` | claire, paul, ines, sarah | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | (d) à moderniser |
| 119 | Atelier Morel · Contrôles | `{"v":"dos","d":"0427","t":"ctrl"}` | claire, paul, ines, sarah | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | (d) à moderniser |
| 120 | Atelier Morel · Conseil et IS | `{"v":"dos","d":"0427","t":"conseil"}` | claire, paul, ines, sarah | 18 · Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine | (d) à moderniser |
| 121 | Atelier Morel · Mission | `{"v":"dos","d":"0427","t":"mission"}` | claire, paul, ines, sarah, marc | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | (d) à moderniser |
| 122 | Atelier Morel · Échanges | `{"v":"dos","d":"0427","t":"echanges"}` | claire, paul, ines, sarah, marc | 15 · Échanges entre le cabinet et le client lié (M18) et « Mon cabinet » | (d) à moderniser |
| 123 | Hôtel des Tilleuls · Synthèse | `{"v":"dos","d":"0512","t":"syn"}` | claire, paul, ines, sarah, marc | 16 · Production comptable du cabinet, première partie (M01 à M07) | (d) à moderniser |
| 124 | Hôtel des Tilleuls · Fiche | `{"v":"dos","d":"0512","t":"fiche"}` | claire, paul, ines, sarah, marc | 16 · Production comptable du cabinet, première partie (M01 à M07) | (d) à moderniser |
| 125 | Hôtel des Tilleuls · Pièces | `{"v":"dos","d":"0512","t":"pieces"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | (d) à moderniser |
| 126 | Hôtel des Tilleuls · Charges | `{"v":"dos","d":"0512","t":"charges"}` | claire, paul, ines, sarah | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | (d) à moderniser |
| 127 | Hôtel des Tilleuls · Banque | `{"v":"dos","d":"0512","t":"banque"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | (d) à moderniser |
| 128 | Hôtel des Tilleuls · Écritures | `{"v":"dos","d":"0512","t":"ecr"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | (d) à moderniser |
| 129 | Hôtel des Tilleuls · Comptes | `{"v":"dos","d":"0512","t":"comptes"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | (d) à moderniser |
| 130 | Hôtel des Tilleuls · TVA | `{"v":"dos","d":"0512","t":"tva"}` | claire, paul, ines, sarah | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | (d) à moderniser |
| 131 | Hôtel des Tilleuls · Contrôles | `{"v":"dos","d":"0512","t":"ctrl"}` | claire, paul, ines, sarah | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | (d) à moderniser |
| 132 | Hôtel des Tilleuls · Conseil et IS | `{"v":"dos","d":"0512","t":"conseil"}` | claire, paul, ines, sarah | 18 · Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine | (d) à moderniser |
| 133 | Hôtel des Tilleuls · Mission | `{"v":"dos","d":"0512","t":"mission"}` | claire, paul, ines, sarah, marc | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | (d) à moderniser |
| 134 | Hôtel des Tilleuls · Échanges | `{"v":"dos","d":"0512","t":"echanges"}` | claire, paul, ines, sarah, marc | 15 · Échanges entre le cabinet et le client lié (M18) et « Mon cabinet » | (d) à moderniser |
| 135 | Dr A. K. · Synthèse | `{"v":"dos","d":"0388","t":"syn"}` | claire, paul, ines, sarah, marc | 16 · Production comptable du cabinet, première partie (M01 à M07) | (d) à moderniser |
| 136 | Dr A. K. · Fiche | `{"v":"dos","d":"0388","t":"fiche"}` | claire, paul, ines, sarah, marc | 16 · Production comptable du cabinet, première partie (M01 à M07) | (d) à moderniser |
| 137 | Dr A. K. · Recettes et dépenses | `{"v":"dos","d":"0388","t":"banque"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | (d) à moderniser |
| 138 | Dr A. K. · Déclaration 2035 | `{"v":"dos","d":"0388","t":"bnc"}` | claire, paul, ines, sarah | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | (d) à moderniser |
| 139 | Dr A. K. · Contrôles | `{"v":"dos","d":"0388","t":"ctrl"}` | claire, paul, ines, sarah | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | (d) à moderniser |
| 140 | Dr A. K. · Mission | `{"v":"dos","d":"0388","t":"mission"}` | claire, paul, ines, sarah, marc | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | (d) à moderniser |
| 141 | Dr A. K. · Échanges | `{"v":"dos","d":"0388","t":"echanges"}` | claire, paul, ines, sarah, marc | 15 · Échanges entre le cabinet et le client lié (M18) et « Mon cabinet » | (d) à moderniser |
| 142 | Lebrun Mobile · Synthèse | `{"v":"dos","d":"0633","t":"syn"}` | claire, paul, ines, sarah, marc | 16 · Production comptable du cabinet, première partie (M01 à M07) | (d) à moderniser |
| 143 | Lebrun Mobile · Fiche | `{"v":"dos","d":"0633","t":"fiche"}` | claire, paul, ines, sarah, marc | 16 · Production comptable du cabinet, première partie (M01 à M07) | (d) à moderniser |
| 144 | Lebrun Mobile · Pièces | `{"v":"dos","d":"0633","t":"pieces"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | (d) à moderniser |
| 145 | Lebrun Mobile · Ventes et achats | `{"v":"dos","d":"0633","t":"vach"}` | claire, paul, ines, sarah | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | (d) à moderniser |
| 146 | Lebrun Mobile · Charges | `{"v":"dos","d":"0633","t":"charges"}` | claire, paul, ines, sarah | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | (d) à moderniser |
| 147 | Lebrun Mobile · Banque | `{"v":"dos","d":"0633","t":"banque"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | (d) à moderniser |
| 148 | Lebrun Mobile · Écritures | `{"v":"dos","d":"0633","t":"ecr"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | (d) à moderniser |
| 149 | Lebrun Mobile · Comptes | `{"v":"dos","d":"0633","t":"comptes"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | (d) à moderniser |
| 150 | Lebrun Mobile · TVA | `{"v":"dos","d":"0633","t":"tva"}` | claire, paul, ines, sarah | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | (d) à moderniser |
| 151 | Lebrun Mobile · Stock et occasions | `{"v":"dos","d":"0633","t":"stock"}` | claire, paul, ines, sarah | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | (d) ne se redessine ni ne se code |
| 152 | Lebrun Mobile · Contrôles | `{"v":"dos","d":"0633","t":"ctrl"}` | claire, paul, ines, sarah | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | (d) à moderniser |
| 153 | Lebrun Mobile · Conseil et IS | `{"v":"dos","d":"0633","t":"conseil"}` | claire, paul, ines, sarah | 18 · Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine | (d) à moderniser |
| 154 | Lebrun Mobile · Mission | `{"v":"dos","d":"0633","t":"mission"}` | claire, paul, ines, sarah, marc | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | (d) à moderniser |
| 155 | Lebrun Mobile · Échanges | `{"v":"dos","d":"0633","t":"echanges"}` | claire, paul, ines, sarah, marc | 15 · Échanges entre le cabinet et le client lié (M18) et « Mon cabinet » | (d) à moderniser |
| 156 | Mobile Express · Synthèse | `{"v":"dos","d":"0641","t":"syn"}` | claire, paul, ines, sarah, marc | 16 · Production comptable du cabinet, première partie (M01 à M07) | (d) à moderniser |
| 157 | Mobile Express · Fiche | `{"v":"dos","d":"0641","t":"fiche"}` | claire, paul, ines, sarah, marc | 16 · Production comptable du cabinet, première partie (M01 à M07) | (d) à moderniser |
| 158 | Mobile Express · Pièces | `{"v":"dos","d":"0641","t":"pieces"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | (d) à moderniser |
| 159 | Mobile Express · Ventes et achats | `{"v":"dos","d":"0641","t":"vach"}` | claire, paul, ines, sarah | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | (d) à moderniser |
| 160 | Mobile Express · Charges | `{"v":"dos","d":"0641","t":"charges"}` | claire, paul, ines, sarah | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | (d) à moderniser |
| 161 | Mobile Express · Banque | `{"v":"dos","d":"0641","t":"banque"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | (d) à moderniser |
| 162 | Mobile Express · Écritures | `{"v":"dos","d":"0641","t":"ecr"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | (d) à moderniser |
| 163 | Mobile Express · Comptes | `{"v":"dos","d":"0641","t":"comptes"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | (d) à moderniser |
| 164 | Mobile Express · TVA | `{"v":"dos","d":"0641","t":"tva"}` | claire, paul, ines, sarah | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | (d) à moderniser |
| 165 | Mobile Express · Stock et occasions | `{"v":"dos","d":"0641","t":"stock"}` | claire, paul, ines, sarah | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | (d) ne se redessine ni ne se code |
| 166 | Mobile Express · Contrôles | `{"v":"dos","d":"0641","t":"ctrl"}` | claire, paul, ines, sarah | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | (d) à moderniser |
| 167 | Mobile Express · Conseil et IS | `{"v":"dos","d":"0641","t":"conseil"}` | claire, paul, ines, sarah | 18 · Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine | (d) à moderniser |
| 168 | Mobile Express · Mission | `{"v":"dos","d":"0641","t":"mission"}` | claire, paul, ines, sarah, marc | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | (d) à moderniser |
| 169 | Mobile Express · Échanges | `{"v":"dos","d":"0641","t":"echanges"}` | claire, paul, ines, sarah, marc | 15 · Échanges entre le cabinet et le client lié (M18) et « Mon cabinet » | (d) à moderniser |
| 170 | Troc Multimédia · Synthèse | `{"v":"dos","d":"0655","t":"syn"}` | claire, paul, ines, sarah, marc | 16 · Production comptable du cabinet, première partie (M01 à M07) | (d) à moderniser |
| 171 | Troc Multimédia · Fiche | `{"v":"dos","d":"0655","t":"fiche"}` | claire, paul, ines, sarah, marc | 16 · Production comptable du cabinet, première partie (M01 à M07) | (d) à moderniser |
| 172 | Troc Multimédia · Pièces | `{"v":"dos","d":"0655","t":"pieces"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | (d) à moderniser |
| 173 | Troc Multimédia · Ventes et achats | `{"v":"dos","d":"0655","t":"vach"}` | claire, paul, ines, sarah | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | (d) à moderniser |
| 174 | Troc Multimédia · Charges | `{"v":"dos","d":"0655","t":"charges"}` | claire, paul, ines, sarah | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | (d) à moderniser |
| 175 | Troc Multimédia · Banque | `{"v":"dos","d":"0655","t":"banque"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | (d) à moderniser |
| 176 | Troc Multimédia · Écritures | `{"v":"dos","d":"0655","t":"ecr"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | (d) à moderniser |
| 177 | Troc Multimédia · Comptes | `{"v":"dos","d":"0655","t":"comptes"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | (d) à moderniser |
| 178 | Troc Multimédia · TVA | `{"v":"dos","d":"0655","t":"tva"}` | claire, paul, ines, sarah | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | (d) à moderniser |
| 179 | Troc Multimédia · Stock et occasions | `{"v":"dos","d":"0655","t":"stock"}` | claire, paul, ines, sarah | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | (d) ne se redessine ni ne se code |
| 180 | Troc Multimédia · Contrôles | `{"v":"dos","d":"0655","t":"ctrl"}` | claire, paul, ines, sarah | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | (d) à moderniser |
| 181 | Troc Multimédia · Conseil et IS | `{"v":"dos","d":"0655","t":"conseil"}` | claire, paul, ines, sarah | 18 · Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine | (d) à moderniser |
| 182 | Troc Multimédia · Mission | `{"v":"dos","d":"0655","t":"mission"}` | claire, paul, ines, sarah, marc | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | (d) à moderniser |
| 183 | Troc Multimédia · Échanges | `{"v":"dos","d":"0655","t":"echanges"}` | claire, paul, ines, sarah, marc | 15 · Échanges entre le cabinet et le client lié (M18) et « Mon cabinet » | (d) à moderniser |
| 184 | Maison Ferrand · Synthèse | `{"v":"dos","d":"0702","t":"syn"}` | claire, paul, ines, sarah, marc | 16 · Production comptable du cabinet, première partie (M01 à M07) | (d) à moderniser |
| 185 | Maison Ferrand · Fiche | `{"v":"dos","d":"0702","t":"fiche"}` | claire, paul, ines, sarah, marc | 16 · Production comptable du cabinet, première partie (M01 à M07) | (d) à moderniser |
| 186 | Maison Ferrand · Pièces | `{"v":"dos","d":"0702","t":"pieces"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | (d) à moderniser |
| 187 | Maison Ferrand · Ventes et achats | `{"v":"dos","d":"0702","t":"vach"}` | claire, paul, ines, sarah | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | (d) à moderniser |
| 188 | Maison Ferrand · Charges | `{"v":"dos","d":"0702","t":"charges"}` | claire, paul, ines, sarah | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | (d) à moderniser |
| 189 | Maison Ferrand · Banque | `{"v":"dos","d":"0702","t":"banque"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | (d) à moderniser |
| 190 | Maison Ferrand · Écritures | `{"v":"dos","d":"0702","t":"ecr"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | (d) à moderniser |
| 191 | Maison Ferrand · Comptes | `{"v":"dos","d":"0702","t":"comptes"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | (d) à moderniser |
| 192 | Maison Ferrand · TVA | `{"v":"dos","d":"0702","t":"tva"}` | claire, paul, ines, sarah | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | (d) à moderniser |
| 193 | Maison Ferrand · Contrôles | `{"v":"dos","d":"0702","t":"ctrl"}` | claire, paul, ines, sarah | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | (d) à moderniser |
| 194 | Maison Ferrand · Conseil et IS | `{"v":"dos","d":"0702","t":"conseil"}` | claire, paul, ines, sarah | 18 · Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine | (d) à moderniser |
| 195 | Maison Ferrand · Mission | `{"v":"dos","d":"0702","t":"mission"}` | claire, paul, ines, sarah, marc | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | (d) à moderniser |
| 196 | Maison Ferrand · Échanges | `{"v":"dos","d":"0702","t":"echanges"}` | claire, paul, ines, sarah, marc | 15 · Échanges entre le cabinet et le client lié (M18) et « Mon cabinet » | (d) à moderniser |
| 197 | Mobile Express · Stock et occasions · Registre des objets | `{"v":"dos","d":"0641","t":"stock","x":"reg"}` | claire, paul, ines, sarah, marc | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | (d) ne se redessine ni ne se code |
| 198 | Mobile Express · Stock et occasions · Livre de police | `{"v":"dos","d":"0641","t":"stock","x":"lp"}` | claire, paul, ines, sarah, marc | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | (d) ne se redessine ni ne se code |
| 199 | Mobile Express · Stock et occasions · Dépôt-vente | `{"v":"dos","d":"0641","t":"stock","x":"dep"}` | claire, paul, ines, sarah, marc | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | (d) ne se redessine ni ne se code |
| 200 | Mobile Express · Stock et occasions · TVA sur marge | `{"v":"dos","d":"0641","t":"stock","x":"marge"}` | claire, paul, ines, sarah, marc | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | (d) ne se redessine ni ne se code |
| 201 | Troc Multimédia · Stock et occasions · Registre des objets | `{"v":"dos","d":"0655","t":"stock","x":"reg"}` | claire, paul, ines, sarah, marc | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | (d) ne se redessine ni ne se code |
| 202 | Troc Multimédia · Stock et occasions · Livre de police | `{"v":"dos","d":"0655","t":"stock","x":"lp"}` | claire, paul, ines, sarah, marc | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | (d) ne se redessine ni ne se code |
| 203 | Troc Multimédia · Stock et occasions · Dépôt-vente | `{"v":"dos","d":"0655","t":"stock","x":"dep"}` | claire, paul, ines, sarah, marc | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | (d) ne se redessine ni ne se code |
| 204 | Troc Multimédia · Stock et occasions · TVA sur marge | `{"v":"dos","d":"0655","t":"stock","x":"marge"}` | claire, paul, ines, sarah, marc | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | (d) ne se redessine ni ne se code |
| 205 | Lebrun Mobile · Stock et occasions · Registre des objets | `{"v":"dos","d":"0633","t":"stock","x":"reg"}` | claire, paul, ines, sarah, marc | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | (d) ne se redessine ni ne se code |
| 206 | Lebrun Mobile · Stock et occasions · Livre de police | `{"v":"dos","d":"0633","t":"stock","x":"lp"}` | claire, paul, ines, sarah, marc | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | (d) ne se redessine ni ne se code |
| 207 | Lebrun Mobile · Stock et occasions · Dépôt-vente | `{"v":"dos","d":"0633","t":"stock","x":"dep"}` | claire, paul, ines, sarah, marc | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | (d) ne se redessine ni ne se code |
| 208 | Lebrun Mobile · Stock et occasions · TVA sur marge | `{"v":"dos","d":"0633","t":"stock","x":"marge"}` | claire, paul, ines, sarah, marc | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | (d) ne se redessine ni ne se code |
| 209 | Cabinet Exemple | `{"v":"c","t":"dash"}` | claire, paul, ines, sarah, marc | 13 · Cabinets, équipe du cabinet et lien avec le client | (d) à moderniser |
| 210 | Collaborateurs | `{"v":"c","t":"collab"}` | claire | 13 · Cabinets, équipe du cabinet et lien avec le client | (d) à moderniser |
| 211 | Vérification du cabinet | `{"v":"c","t":"verif"}` | claire, paul, ines, sarah, marc | 2 · Inscription, vérification, connexion et double authentification | (d) modernisé, `images-module-2d` |
| 212 | Identité du cabinet | `{"v":"c","t":"id"}` | claire | 13 · Cabinets, équipe du cabinet et lien avec le client | (d) à moderniser |
| 213 | Clients | `{"v":"c","t":"clients"}` | claire, paul, ines, sarah, marc | 13 · Cabinets, équipe du cabinet et lien avec le client | (d) à moderniser |
| 214 | Télécharger les documents | `{"v":"c","t":"dl"}` | claire, paul, ines, marc | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | (d) à moderniser |
| 215 | Journal d’audit | `{"v":"c","t":"audit"}` | claire | 13 · Cabinets, équipe du cabinet et lien avec le client | (d) à moderniser |
| 216 | À traiter | `{"v":"queue"}` | claire, paul, ines | 15 · Échanges entre le cabinet et le client lié (M18) et « Mon cabinet » | (d) à moderniser |
| 217 | Échéancier | `{"v":"ech"}` | claire, paul, ines, sarah, marc | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | (d) à moderniser |
| 218 | Messagerie | `{"v":"msgs"}` | claire, paul, ines, sarah, marc | 15 · Échanges entre le cabinet et le client lié (M18) et « Mon cabinet » | (d) à moderniser |
| 219 | Équipe et droits | `{"v":"team"}` | claire, paul, ines, sarah, marc | 13 · Cabinets, équipe du cabinet et lien avec le client | (d) à moderniser |
| 220 | Veille et mises à jour | `{"v":"params"}` | claire, paul, ines, sarah, marc | 3 · Paramètres fiscaux, régime de TVA, taux par territoire, versions des règles | (d) à moderniser |
| 221 | Journal d’audit | `{"v":"audit"}` | claire, paul, ines | 16 · Production comptable du cabinet, première partie (M01 à M07) | (d) à moderniser |
| 222 | Atelier Morel · Paie et DSN | `{"v":"dos","d":"0427","t":"paie"}` | paul, ines, sarah, marc | 18 · Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine | (d) à moderniser |
| 223 | Atelier Morel · Juridique | `{"v":"dos","d":"0427","t":"juridique"}` | paul, ines, marc | 18 · Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine | (d) à moderniser |
| 224 | Hôtel des Tilleuls · Juridique | `{"v":"dos","d":"0512","t":"juridique"}` | paul, ines, marc | 18 · Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine | (d) à moderniser |
| 225 | Lebrun Mobile · Juridique | `{"v":"dos","d":"0633","t":"juridique"}` | paul, ines, marc | 18 · Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine | (d) à moderniser |
| 226 | Mobile Express · Juridique | `{"v":"dos","d":"0641","t":"juridique"}` | paul, ines, marc | 18 · Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine | (d) à moderniser |
| 227 | Troc Multimédia · Juridique | `{"v":"dos","d":"0655","t":"juridique"}` | paul, ines | 18 · Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine | (d) à moderniser |
| 228 | Maison Ferrand · Juridique | `{"v":"dos","d":"0702","t":"juridique"}` | paul, ines, marc | 18 · Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine | (d) à moderniser |
| 229 | Juridique | `{"v":"jur"}` | marc | 18 · Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine | (d) à moderniser |
