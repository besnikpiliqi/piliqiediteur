# Parties et écrans

Chaque écran de la maquette rangé dans une seule des 26 parties (les modules du plan), avec son état de style. Écrit le 09/12/2026 pour la décision de l'éditeur du même jour : la maquette se complète avant le code, partie par partie (`.claude/rules/nouveau-piliqi.md`, `ecrans.md`).

## Les 26 parties

Elles font foi pour la complétion de la maquette (décision de Claude du 09/12/2026) : ce sont les modules du plan à 26 modules de la branche mise de côté `claude/sauvegarde-modules-etapes` (commit `4b7c5f4d`), recopiés ici pour ne plus dépendre d'elle. Le plan à 19 modules de la copie de travail et `etudes/partie-02.md` portent les mêmes numéros de 1 à 18 ; leur module 19 « Écrans communs et finition » est la partie 26.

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
22. API v1 et webhooks
23. Intégrations externes et paiement en ligne
24. Abonnements et facturation des sociétés par l'éditeur
25. Administration de l'éditeur
26. Écrans communs et finition

## Ce qui a été lu

- **Écrans lus : 229. Écrans rangés : 229.** Chacun une fois et une seule, vérifié par le script qui écrit ce fichier.
  - Les 229 sont ceux de la maquette unique, acceptés (`ecrans.md` : « les 229 écrans de la maquette du nouveau PILIQI … (`ECRANS.md` ; dernière version publiée …) »).
  - Leur liste est l'`ECRANS.md` du commit `fc0b2811` de la branche `claude/sauvegarde-maquette-cahier`. Leurs images sont dans `modeles/ecrans/` : 74 de l'établissement, 35 de la société, 120 du cabinet, du même numéro.
- **`ECRANS.md` de la copie de travail (commit `20c14182`) : 86 écrans lus, 86 rangés.**
  - Le générateur `maquette/outils/ecrans.js` l'a réécrit le 09/12/2026 (correction 2 du module 1). Il ne suit que les menus de la base de la démonstration et fond les établissements en un seul.
  - Il ne garde donc ni les formulaires (« Créer Facture »…), ni les onglets (« Registre des objets »…), ni les onglets d'un dossier du cabinet autres que « Synthèse ».
  - La colonne « Accès » de la partie 1 est celle des 229 (commit `fc0b2811`, version 31 : elle donne encore à H. Perrin, T. Girard et M. Joseph les écrans 075 à 079) ; celle de la partie 2 est celle de la liste actuelle.
  - Chacun des 86 correspond à un ou plusieurs des 229, par sa route (établissement mis à part). Tous ses correspondants sont dans la même partie et le même état (vérifié). La colonne « N° actuel » des tableaux le dit.
  - 105 des 229 n'ont pas d'écran dans la liste actuelle (partie 7).
- **Parties** : les 26 modules du plan de la branche `claude/sauvegarde-modules-etapes` (commit `4b7c5f4d`), que cite `nouveau-piliqi.md`.
  - Le `PLAN-BASE-DANS-LE-NAVIGATEUR.md` de la copie de travail n'en a que 19, comme `etudes/partie-02.md`.
  - Les modules 1 à 18 portent le même numéro dans les deux. Le module 11 y gagne « comptabilité de la société ».
  - Le module 19 « Écrans communs et finition » des 19 est le module 26 des 26. Les modules 19 à 25 sont nouveaux.
- **Images acceptées** : `en-cours/images-module-1/` (20 écrans, `LISEZMOI.md`) et `en-cours/images-module-2/` (97 écrans et `index.html`, `LISEZMOI.md`).

### Règle de rangement

1. Un écran va au module dont la liste « Écrans à rebrancher » (ou « Écrans ») nomme sa fonction dans la maquette (`app-*.js`).
2. Si plusieurs modules la nomment, si aucun ne la nomme, ou si son contenu est clairement d'un autre module, il va au module dont l'« Objet » couvre son contenu principal. Il est alors dans « Écrans dont la partie est discutable » (partie 5), avec la raison.
3. Un même écran vu par plusieurs comptes (un établissement, un dossier) reste dans la même partie.

### États de style

- **(a) redessiné au module 1, accepté** : « Établissements » et « Équipe de l'établissement ».
  - La fiche d'un établissement (`A-modification`) et « Rôle et autorisations » (`B-autorisations-*`) sont aussi redessinées et acceptées (`ecrans.md`, 08 et 09/12/2026).
  - Elles n'ont pas de ligne dans `ECRANS.md` : la fiche s'ouvre depuis « Établissements » (`soc/etabs` avec `x`), et « Rôle et autorisations » est une fenêtre sur « Équipe ». Les images du module 1 n'ont pas d'autre route active que ces deux-là.
  - « Comptes », la fiche d'un compte et « Journal d'audit » ont été repris dans le style « fi » de la maquette à la correction 2 du module 1 (`en-cours/MODULE-1.md`). Aucune image nouvelle n'est acceptée pour eux : ils sont en (c).
- **(b) couvert par une image acceptée du module 2** : « Vérification de la société » seul, que remplacent `V2-verification-attente` et ses états `V3` à `V8`.
  - Le contrôle est mécanique : titre, titre de page et route active de chacune des 97 pages, comparés aux 229 titres et routes.
- **(c) de la maquette unique, gardé tel quel** : tous les autres, hors l'espace du cabinet. Ils ne se redessinent pas ; ils changent seulement pour y ajouter une fonctionnalité qui manque, dans leur aspect (décision de l'éditeur du 09/12/2026).
- **(d) de l'espace du cabinet, à moderniser** : ses 120 écrans se redessinent au style des écrans nouveaux, avec toutes leurs fonctionnalités et ce qui leur manque, chaque image passant à l'éditeur (décision de l'éditeur du 10/12/2026, `nouveau-piliqi.md`). Ceux de la vérification du cabinet sont faits (`en-cours/images-module-2d/`, partie 2) ; les autres se modernisent avec leur partie, de 13 à 18.

## 1. Les 229 écrans, rangés

« N° actuel » : le numéro de l'écran dans l'`ECRANS.md` de la copie de travail (86 écrans) ; « – » s'il n'y est pas.

### Espace établissement (panneau `app`) · 74 écrans

| N° | Titre affiché | Route | Accès | Partie | Pourquoi | État | N° actuel |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 001 | Tableau de bord · établissement MTR | `{"v":"m","g":"MTR","t":"dash"}` | hperrin | 11 · Tableaux de bord, graphiques, téléchargements par période, comptabilité de la société | tableau de bord et ses graphiques (`pgEtabDash`, module 11) | (c) maquette unique, gardé tel quel | 001 |
| 002 | Charges de l'établissement · établissement MTR | `{"v":"m","g":"MTR","t":"charges"}` | hperrin | 10 · Charges, TVA de la société, crédit de TVA, banque de la société |  | (c) maquette unique, gardé tel quel | 026 |
| 003 | La société · établissement MTR | `{"v":"m","g":"MTR","t":"societe"}` | hperrin | 1 · Socle : moteur, session, sociétés, établissements, comptes, autorisations | page « La société » d'un établissement (`pgLaSociete`, module 1) | (c) maquette unique, gardé tel quel | 002 |
| 004 | Caisse · établissement MTR | `{"v":"m","g":"MTR","t":"caisse"}` | hperrin | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures |  | (c) maquette unique, gardé tel quel | 027 |
| 005 | Clients · établissement MTR | `{"v":"m","g":"MTR","t":"clients"}` | hperrin | 4 · Catalogue : clients, fournisseurs de la société, services, VIES |  | (c) maquette unique, gardé tel quel | 003 |
| 006 | Devis · établissement MTR | `{"v":"m","g":"MTR","t":"devis"}` | hperrin | 7 · Devis, envois, preuves d'opération, ventes hors de France |  | (c) maquette unique, gardé tel quel | 004 |
| 007 | Factures · établissement MTR | `{"v":"m","g":"MTR","t":"factures"}` | hperrin | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures |  | (c) maquette unique, gardé tel quel | 005 |
| 008 | Avoirs · établissement MTR | `{"v":"m","g":"MTR","t":"avoirs"}` | hperrin | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures |  | (c) maquette unique, gardé tel quel | 006 |
| 009 | Paiements · établissement MTR | `{"v":"m","g":"MTR","t":"paiements"}` | hperrin | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures |  | (c) maquette unique, gardé tel quel | 007 |
| 010 | Les caisses · établissement MTR | `{"v":"m","g":"MTR","t":"releves"}` | hperrin | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures | caisses du jour et leurs relevés (`pgReleves`, module 6) | (c) maquette unique, gardé tel quel | 008 |
| 011 | Clôtures de caisse · établissement MTR | `{"v":"m","g":"MTR","t":"clotures"}` | hperrin | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures |  | (c) maquette unique, gardé tel quel | 009 |
| 012 | E-reporting · établissement MTR | `{"v":"m","g":"MTR","t":"ereporting"}` | hperrin | 9 · Facture électronique et e-reporting (SUPER PDP) |  | (c) maquette unique, gardé tel quel | 010 |
| 013 | Caisse sécurisée · établissement MTR | `{"v":"m","g":"MTR","t":"registre"}` | hperrin | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures | registre de la caisse sécurisée (`pgRegistre`, module 6) | (c) maquette unique, gardé tel quel | 011 |
| 014 | Télécharger les documents · établissement MTR | `{"v":"m","g":"MTR","t":"dl"}` | hperrin | 11 · Tableaux de bord, graphiques, téléchargements par période, comptabilité de la société | téléchargements par période (`pgTelecharger`, module 11) | (c) maquette unique, gardé tel quel | 012 |
| 015 | Produits · établissement MTR | `{"v":"m","g":"MTR","t":"produits"}` | hperrin | 5 · Produits, achats et stock |  | (c) maquette unique, gardé tel quel | 013 |
| 016 | Services · établissement MTR | `{"v":"m","g":"MTR","t":"services"}` | hperrin | 4 · Catalogue : clients, fournisseurs de la société, services, VIES |  | (c) maquette unique, gardé tel quel | 014 |
| 017 | Fournisseurs · établissement MTR | `{"v":"m","g":"MTR","t":"fournisseurs"}` | hperrin | 4 · Catalogue : clients, fournisseurs de la société, services, VIES | fournisseurs de la société, lus par l'établissement (module 4) | (c) maquette unique, gardé tel quel | 015 |
| 018 | Factures d’achat · établissement MTR | `{"v":"m","g":"MTR","t":"achats"}` | hperrin | 5 · Produits, achats et stock |  | (c) maquette unique, gardé tel quel | 016 |
| 019 | Avoirs fournisseur · établissement MTR | `{"v":"m","g":"MTR","t":"avf"}` | hperrin | 5 · Produits, achats et stock |  | (c) maquette unique, gardé tel quel | 017 |
| 020 | Inventaire d’ouverture · établissement MTR | `{"v":"m","g":"MTR","t":"inventaire"}` | hperrin | 5 · Produits, achats et stock | discutable, voir D1 | (c) maquette unique, gardé tel quel | 018 |
| 021 | Livre de police · établissement MTR | `{"v":"m","g":"MTR","t":"police"}` | hperrin | 12 · Livre de police et objets d'occasion |  | (c) maquette unique, gardé tel quel | 019 |
| 022 | Coordonnées · établissement MTR | `{"v":"m","g":"MTR","t":"coord"}` | hperrin | 1 · Socle : moteur, session, sociétés, établissements, comptes, autorisations | discutable, voir D2 | (c) maquette unique, gardé tel quel | 020 |
| 023 | Équipe de l'établissement · établissement MTR | `{"v":"m","g":"MTR","t":"equipe"}` | hperrin | 1 · Socle : moteur, session, sociétés, établissements, comptes, autorisations |  | (a) redessiné au module 1, accepté : `B-equipe` (fenêtres `B-autorisations-*`, `B-cocher-je-vends`, refus `C1`, `C2`) | 021 |
| 024 | Postes reconnus · établissement MTR | `{"v":"m","g":"MTR","t":"postes"}` | hperrin | 2 · Inscription, vérification, connexion et double authentification | discutable, voir D3 | (c) maquette unique, gardé tel quel | 022 |
| 025 | Factures et devis · établissement MTR | `{"v":"m","g":"MTR","t":"pfact"}` | hperrin | 7 · Devis, envois, preuves d'opération, ventes hors de France | discutable, voir D4 | (c) maquette unique, gardé tel quel | 023 |
| 026 | Prix de vente · établissement MTR | `{"v":"m","g":"MTR","t":"pprix"}` | hperrin | 5 · Produits, achats et stock | discutable, voir D5 | (c) maquette unique, gardé tel quel | 024 |
| 027 | Relances · établissement MTR | `{"v":"m","g":"MTR","t":"prel"}` | hperrin | 7 · Devis, envois, preuves d'opération, ventes hors de France | discutable, voir D6 | (c) maquette unique, gardé tel quel | 025 |
| 028 | Tableau de bord · établissement VIN | `{"v":"m","g":"VIN","t":"dash"}` | tgirard | 11 · Tableaux de bord, graphiques, téléchargements par période, comptabilité de la société | tableau de bord et ses graphiques (`pgEtabDash`, module 11) | (c) maquette unique, gardé tel quel | 001 |
| 029 | La société · établissement VIN | `{"v":"m","g":"VIN","t":"societe"}` | tgirard | 1 · Socle : moteur, session, sociétés, établissements, comptes, autorisations | page « La société » d'un établissement (`pgLaSociete`, module 1) | (c) maquette unique, gardé tel quel | 002 |
| 030 | Caisse · établissement VIN | `{"v":"m","g":"VIN","t":"caisse"}` | tgirard | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures |  | (c) maquette unique, gardé tel quel | 027 |
| 031 | Clients · établissement VIN | `{"v":"m","g":"VIN","t":"clients"}` | tgirard | 4 · Catalogue : clients, fournisseurs de la société, services, VIES |  | (c) maquette unique, gardé tel quel | 003 |
| 032 | Devis · établissement VIN | `{"v":"m","g":"VIN","t":"devis"}` | tgirard | 7 · Devis, envois, preuves d'opération, ventes hors de France |  | (c) maquette unique, gardé tel quel | 004 |
| 033 | Factures · établissement VIN | `{"v":"m","g":"VIN","t":"factures"}` | tgirard | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures |  | (c) maquette unique, gardé tel quel | 005 |
| 034 | Avoirs · établissement VIN | `{"v":"m","g":"VIN","t":"avoirs"}` | tgirard | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures |  | (c) maquette unique, gardé tel quel | 006 |
| 035 | Paiements · établissement VIN | `{"v":"m","g":"VIN","t":"paiements"}` | tgirard | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures |  | (c) maquette unique, gardé tel quel | 007 |
| 036 | Ma caisse · établissement VIN | `{"v":"m","g":"VIN","t":"releves"}` | tgirard | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures | caisses du jour et leurs relevés (`pgReleves`, module 6) | (c) maquette unique, gardé tel quel | 008 |
| 037 | Produits · établissement VIN | `{"v":"m","g":"VIN","t":"produits"}` | tgirard | 5 · Produits, achats et stock |  | (c) maquette unique, gardé tel quel | 013 |
| 038 | Services · établissement VIN | `{"v":"m","g":"VIN","t":"services"}` | tgirard | 4 · Catalogue : clients, fournisseurs de la société, services, VIES |  | (c) maquette unique, gardé tel quel | 014 |
| 039 | Livre de police · établissement VIN | `{"v":"m","g":"VIN","t":"police"}` | tgirard | 12 · Livre de police et objets d'occasion |  | (c) maquette unique, gardé tel quel | 019 |
| 040 | Tableau de bord · établissement LYO | `{"v":"m","g":"LYO","t":"dash"}` | mjoseph | 11 · Tableaux de bord, graphiques, téléchargements par période, comptabilité de la société | tableau de bord et ses graphiques (`pgEtabDash`, module 11) | (c) maquette unique, gardé tel quel | 001 |
| 041 | Charges de l'établissement · établissement LYO | `{"v":"m","g":"LYO","t":"charges"}` | mjoseph | 10 · Charges, TVA de la société, crédit de TVA, banque de la société |  | (c) maquette unique, gardé tel quel | 026 |
| 042 | La société · établissement LYO | `{"v":"m","g":"LYO","t":"societe"}` | mjoseph | 1 · Socle : moteur, session, sociétés, établissements, comptes, autorisations | page « La société » d'un établissement (`pgLaSociete`, module 1) | (c) maquette unique, gardé tel quel | 002 |
| 043 | Caisse · établissement LYO | `{"v":"m","g":"LYO","t":"caisse"}` | mjoseph | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures |  | (c) maquette unique, gardé tel quel | 027 |
| 044 | Clients · établissement LYO | `{"v":"m","g":"LYO","t":"clients"}` | mjoseph | 4 · Catalogue : clients, fournisseurs de la société, services, VIES |  | (c) maquette unique, gardé tel quel | 003 |
| 045 | Devis · établissement LYO | `{"v":"m","g":"LYO","t":"devis"}` | mjoseph | 7 · Devis, envois, preuves d'opération, ventes hors de France |  | (c) maquette unique, gardé tel quel | 004 |
| 046 | Factures · établissement LYO | `{"v":"m","g":"LYO","t":"factures"}` | mjoseph | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures |  | (c) maquette unique, gardé tel quel | 005 |
| 047 | Avoirs · établissement LYO | `{"v":"m","g":"LYO","t":"avoirs"}` | mjoseph | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures |  | (c) maquette unique, gardé tel quel | 006 |
| 048 | Paiements · établissement LYO | `{"v":"m","g":"LYO","t":"paiements"}` | mjoseph | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures |  | (c) maquette unique, gardé tel quel | 007 |
| 049 | Les caisses · établissement LYO | `{"v":"m","g":"LYO","t":"releves"}` | mjoseph | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures | caisses du jour et leurs relevés (`pgReleves`, module 6) | (c) maquette unique, gardé tel quel | 008 |
| 050 | Clôtures de caisse · établissement LYO | `{"v":"m","g":"LYO","t":"clotures"}` | mjoseph | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures |  | (c) maquette unique, gardé tel quel | 009 |
| 051 | E-reporting · établissement LYO | `{"v":"m","g":"LYO","t":"ereporting"}` | mjoseph | 9 · Facture électronique et e-reporting (SUPER PDP) |  | (c) maquette unique, gardé tel quel | 010 |
| 052 | Caisse sécurisée · établissement LYO | `{"v":"m","g":"LYO","t":"registre"}` | mjoseph | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures | registre de la caisse sécurisée (`pgRegistre`, module 6) | (c) maquette unique, gardé tel quel | 011 |
| 053 | Télécharger les documents · établissement LYO | `{"v":"m","g":"LYO","t":"dl"}` | mjoseph | 11 · Tableaux de bord, graphiques, téléchargements par période, comptabilité de la société | téléchargements par période (`pgTelecharger`, module 11) | (c) maquette unique, gardé tel quel | 012 |
| 054 | Produits · établissement LYO | `{"v":"m","g":"LYO","t":"produits"}` | mjoseph | 5 · Produits, achats et stock |  | (c) maquette unique, gardé tel quel | 013 |
| 055 | Services · établissement LYO | `{"v":"m","g":"LYO","t":"services"}` | mjoseph | 4 · Catalogue : clients, fournisseurs de la société, services, VIES |  | (c) maquette unique, gardé tel quel | 014 |
| 056 | Fournisseurs · établissement LYO | `{"v":"m","g":"LYO","t":"fournisseurs"}` | mjoseph | 4 · Catalogue : clients, fournisseurs de la société, services, VIES | fournisseurs de la société, lus par l'établissement (module 4) | (c) maquette unique, gardé tel quel | 015 |
| 057 | Factures d’achat · établissement LYO | `{"v":"m","g":"LYO","t":"achats"}` | mjoseph | 5 · Produits, achats et stock |  | (c) maquette unique, gardé tel quel | 016 |
| 058 | Avoirs fournisseur · établissement LYO | `{"v":"m","g":"LYO","t":"avf"}` | mjoseph | 5 · Produits, achats et stock |  | (c) maquette unique, gardé tel quel | 017 |
| 059 | Inventaire d’ouverture · établissement LYO | `{"v":"m","g":"LYO","t":"inventaire"}` | mjoseph | 5 · Produits, achats et stock | discutable, voir D1 | (c) maquette unique, gardé tel quel | 018 |
| 060 | Coordonnées · établissement LYO | `{"v":"m","g":"LYO","t":"coord"}` | mjoseph | 1 · Socle : moteur, session, sociétés, établissements, comptes, autorisations | discutable, voir D2 | (c) maquette unique, gardé tel quel | 020 |
| 061 | Équipe de l'établissement · établissement LYO | `{"v":"m","g":"LYO","t":"equipe"}` | mjoseph | 1 · Socle : moteur, session, sociétés, établissements, comptes, autorisations |  | (a) redessiné au module 1, accepté : `B-equipe` (fenêtres `B-autorisations-*`, `B-cocher-je-vends`, refus `C1`, `C2`) | 021 |
| 062 | Postes reconnus · établissement LYO | `{"v":"m","g":"LYO","t":"postes"}` | mjoseph | 2 · Inscription, vérification, connexion et double authentification | discutable, voir D3 | (c) maquette unique, gardé tel quel | 022 |
| 063 | Factures et devis · établissement LYO | `{"v":"m","g":"LYO","t":"pfact"}` | mjoseph | 7 · Devis, envois, preuves d'opération, ventes hors de France | discutable, voir D4 | (c) maquette unique, gardé tel quel | 023 |
| 064 | Prix de vente · établissement LYO | `{"v":"m","g":"LYO","t":"pprix"}` | mjoseph | 5 · Produits, achats et stock | discutable, voir D5 | (c) maquette unique, gardé tel quel | 024 |
| 065 | Relances · établissement LYO | `{"v":"m","g":"LYO","t":"prel"}` | mjoseph | 7 · Devis, envois, preuves d'opération, ventes hors de France | discutable, voir D6 | (c) maquette unique, gardé tel quel | 025 |
| 066 | Créer Devis · établissement MTR | `{"v":"m","g":"MTR","t":"devis","x":"new"}` | hperrin | 7 · Devis, envois, preuves d'opération, ventes hors de France | discutable, voir D7 | (c) maquette unique, gardé tel quel | – |
| 067 | Créer Facture · établissement MTR | `{"v":"m","g":"MTR","t":"factures","x":"new"}` | hperrin | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures | discutable, voir D8 | (c) maquette unique, gardé tel quel | – |
| 068 | Nouvel avoir · établissement MTR | `{"v":"m","g":"MTR","t":"avoirs","x":"new"}` | hperrin | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures |  | (c) maquette unique, gardé tel quel | – |
| 069 | Nouveau paiement · établissement MTR | `{"v":"m","g":"MTR","t":"paiements","x":"new"}` | hperrin | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures |  | (c) maquette unique, gardé tel quel | – |
| 070 | Nouveau produit · établissement MTR | `{"v":"m","g":"MTR","t":"produits","x":"new"}` | hperrin | 5 · Produits, achats et stock | fiche d'un produit né d'un document, article fabriqué (`pgProduitForm`, module 5) | (c) maquette unique, gardé tel quel | – |
| 071 | Nouveau service · établissement MTR | `{"v":"m","g":"MTR","t":"services","x":"new"}` | hperrin | 4 · Catalogue : clients, fournisseurs de la société, services, VIES |  | (c) maquette unique, gardé tel quel | – |
| 072 | Nouveau fournisseur · établissement MTR | `{"v":"m","g":"MTR","t":"fournisseurs","x":"new"}` | hperrin | 4 · Catalogue : clients, fournisseurs de la société, services, VIES |  | (c) maquette unique, gardé tel quel | – |
| 073 | Nouvelle facture d’achat · établissement MTR | `{"v":"m","g":"MTR","t":"achats","x":"new"}` | hperrin | 5 · Produits, achats et stock |  | (c) maquette unique, gardé tel quel | – |
| 074 | Créer Client · établissement MTR | `{"v":"m","g":"MTR","t":"clients","x":"new"}` | hperrin | 4 · Catalogue : clients, fournisseurs de la société, services, VIES |  | (c) maquette unique, gardé tel quel | – |

### Espace société (panneau `societe`) · 35 écrans

| N° | Titre affiché | Route | Accès | Partie | Pourquoi | État | N° actuel |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 075 | Bonjour J. Morel | `{"v":"acc"}` | jmorel, srenaud, drak, nlebrun, shaddad, lfontaine, hperrin, tgirard, jmasson, cferrand, lferrand, mjoseph | 11 · Tableaux de bord, graphiques, téléchargements par période, comptabilité de la société | discutable, voir D9 | (c) maquette unique, gardé tel quel | 028 |
| 076 | Stock et occasions · Registre des objets | `{"v":"fin","t":"stock","x":"reg"}` | jmorel, srenaud, drak, nlebrun, shaddad, lfontaine, hperrin, tgirard, jmasson, cferrand, lferrand, mjoseph | 12 · Livre de police et objets d'occasion | discutable, voir D10 | (c) maquette unique, gardé tel quel | – |
| 077 | Stock et occasions · Livre de police | `{"v":"fin","t":"stock","x":"lp"}` | jmorel, srenaud, drak, nlebrun, shaddad, lfontaine, hperrin, tgirard, jmasson, cferrand, lferrand, mjoseph | 12 · Livre de police et objets d'occasion | discutable, voir D10 | (c) maquette unique, gardé tel quel | – |
| 078 | Stock et occasions · Dépôt-vente | `{"v":"fin","t":"stock","x":"dep"}` | jmorel, srenaud, drak, nlebrun, shaddad, lfontaine, hperrin, tgirard, jmasson, cferrand, lferrand, mjoseph | 12 · Livre de police et objets d'occasion | discutable, voir D10 | (c) maquette unique, gardé tel quel | – |
| 079 | Stock et occasions · TVA sur marge | `{"v":"fin","t":"stock","x":"marge"}` | jmorel, srenaud, drak, nlebrun, shaddad, lfontaine, hperrin, tgirard, jmasson, cferrand, lferrand, mjoseph | 12 · Livre de police et objets d'occasion | discutable, voir D10 | (c) maquette unique, gardé tel quel | – |
| 080 | Charges | `{"v":"fin","t":"charges"}` | jmorel, srenaud, nlebrun, shaddad, lfontaine, jmasson, cferrand, lferrand | 10 · Charges, TVA de la société, crédit de TVA, banque de la société |  | (c) maquette unique, gardé tel quel | 032 |
| 081 | TVA | `{"v":"fin","t":"tva"}` | jmorel, srenaud, nlebrun, shaddad, lfontaine, jmasson, cferrand | 10 · Charges, TVA de la société, crédit de TVA, banque de la société |  | (c) maquette unique, gardé tel quel | 033 |
| 082 | Trésorerie | `{"v":"fin","t":"treso"}` | jmorel, srenaud, drak, nlebrun, shaddad, lfontaine, jmasson, cferrand | 10 · Charges, TVA de la société, crédit de TVA, banque de la société | trésorerie de la société (`pgTreso`, module 10) | (c) maquette unique, gardé tel quel | 034 |
| 083 | Impôts et taxes | `{"v":"fin","t":"impots"}` | jmorel, srenaud, drak | 10 · Charges, TVA de la société, crédit de TVA, banque de la société | impôts et taxes de la société (`pgImpots`, module 10) | (c) maquette unique, gardé tel quel | 035 |
| 084 | Rémunérations | `{"v":"fin","t":"remu"}` | jmorel, srenaud | 18 · Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine | rémunérations du dirigeant, mission de paie (`pgRemu`, module 18) | (c) maquette unique, gardé tel quel | 036 |
| 085 | Associés et dividendes | `{"v":"fin","t":"assoc"}` | jmorel, srenaud | 18 · Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine | associés et dividendes, mission juridique (`pgAssoc`, module 18) | (c) maquette unique, gardé tel quel | 037 |
| 086 | Ventes | `{"v":"ventes"}` | jmorel, srenaud, drak | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures | ventes de tous les établissements (`socVentes`, LP-24, module 6) | (c) maquette unique, gardé tel quel | 038 |
| 087 | Achats et dépenses | `{"v":"achats"}` | jmorel, srenaud, drak | 10 · Charges, TVA de la société, crédit de TVA, banque de la société | achats et dépenses de la société (`socAchats`, module 10) | (c) maquette unique, gardé tel quel | 039 |
| 088 | Vue d’ensemble | `{"v":"mc","t":"over"}` | jmorel, srenaud, drak, nlebrun, shaddad, lfontaine, jmasson, cferrand | 15 · Échanges entre le cabinet et le client lié (M18) et « Mon cabinet » | « Mon cabinet » (`mcOver`, module 15) | (c) maquette unique, gardé tel quel | 040 |
| 089 | À faire | `{"v":"mc","t":"todo"}` | jmorel, srenaud, nlebrun, shaddad, lfontaine, jmasson, cferrand | 15 · Échanges entre le cabinet et le client lié (M18) et « Mon cabinet » | « Mon cabinet » (`mcTodo`, module 15) | (c) maquette unique, gardé tel quel | 041 |
| 090 | Messages | `{"v":"mc","t":"msg"}` | jmorel, srenaud, nlebrun, shaddad, lfontaine, jmasson, cferrand | 15 · Échanges entre le cabinet et le client lié (M18) et « Mon cabinet » | « Mon cabinet » (`mcMsg`, module 15) | (c) maquette unique, gardé tel quel | 042 |
| 091 | Documents | `{"v":"mc","t":"docs"}` | jmorel, srenaud, nlebrun, shaddad, lfontaine, jmasson, cferrand | 15 · Échanges entre le cabinet et le client lié (M18) et « Mon cabinet » | « Mon cabinet » (`mcDocs`, module 15) | (c) maquette unique, gardé tel quel | 043 |
| 092 | Banque | `{"v":"mc","t":"banque"}` | jmorel, srenaud, nlebrun, shaddad, lfontaine, jmasson, cferrand | 10 · Charges, TVA de la société, crédit de TVA, banque de la société | discutable, voir D11 | (c) maquette unique, gardé tel quel | 044 |
| 093 | Comptabilité | `{"v":"mc","t":"compta"}` | jmorel, srenaud, nlebrun, shaddad, lfontaine, jmasson, cferrand | 16 · Production comptable du cabinet, première partie (M01 à M07) | comptabilité tenue par le cabinet, vue par le client (`mcCompta`, module 16) | (c) maquette unique, gardé tel quel | 045 |
| 094 | Déclarations | `{"v":"mc","t":"decl"}` | jmorel, srenaud, nlebrun, shaddad, lfontaine, jmasson, cferrand | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | discutable, voir D12 | (c) maquette unique, gardé tel quel | 046 |
| 095 | Paie | `{"v":"mc","t":"paie"}` | jmorel | 18 · Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine |  | (c) maquette unique, gardé tel quel | 047 |
| 096 | Juridique | `{"v":"mc","t":"jur"}` | jmorel, srenaud, nlebrun, shaddad, lfontaine, jmasson, cferrand | 18 · Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine |  | (c) maquette unique, gardé tel quel | 048 |
| 097 | Mission et honoraires | `{"v":"mc","t":"mission"}` | jmorel, srenaud, nlebrun, shaddad, lfontaine, jmasson, cferrand | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | discutable, voir D13 | (c) maquette unique, gardé tel quel | 049 |
| 098 | SAS Atelier Morel | `{"v":"mir"}` | jmorel, srenaud, nlebrun, shaddad, lfontaine, jmasson, cferrand | 15 · Échanges entre le cabinet et le client lié (M18) et « Mon cabinet » | « Le dossier vu par le cabinet », vue miroir (phase L70 du module 15) | (c) maquette unique, gardé tel quel | 050 |
| 099 | Liaison et partage | `{"v":"mc","t":"liaison"}` | jmorel, srenaud, drak, nlebrun, shaddad, lfontaine, jmasson, cferrand | 13 · Cabinets, équipe du cabinet et lien avec le client | lien avec le cabinet et partages (`mcLiaison`, module 13) | (c) maquette unique, gardé tel quel | 051 |
| 100 | Identité et paramètres fiscaux | `{"v":"soc","t":"id"}` | jmorel, srenaud, drak, nlebrun, shaddad, lfontaine, jmasson, cferrand | 1 · Socle : moteur, session, sociétés, établissements, comptes, autorisations | discutable, voir D14 | (c) maquette unique, gardé tel quel | 052 |
| 101 | Comptes et rôles | `{"v":"soc","t":"roles"}` | jmorel, srenaud, drak, nlebrun, shaddad, lfontaine, jmasson, cferrand, lferrand | 1 · Socle : moteur, session, sociétés, établissements, comptes, autorisations |  | (c) maquette unique, gardé tel quel | 029 |
| 102 | Journal d’audit | `{"v":"soc","t":"audit"}` | jmorel, srenaud, drak, nlebrun, shaddad, jmasson, cferrand | 1 · Socle : moteur, session, sociétés, établissements, comptes, autorisations |  | (c) maquette unique, gardé tel quel | 031 |
| 103 | Cabinet comptable | `{"v":"s","t":"cab"}` | nlebrun, shaddad, jmasson, cferrand | 13 · Cabinets, équipe du cabinet et lien avec le client | discutable, voir D15 | (c) maquette unique, gardé tel quel | 053 |
| 104 | Vérification de la société | `{"v":"s","t":"verif"}` | nlebrun, shaddad, lfontaine, jmasson, cferrand, lferrand | 2 · Inscription, vérification, connexion et double authentification |  | (b) couvert par `V2-verification-attente` du module 2 (états `V3` à `V8`) | 054 |
| 105 | Établissements | `{"v":"soc","t":"etabs"}` | nlebrun, shaddad, lfontaine, jmasson, cferrand, lferrand | 1 · Socle : moteur, session, sociétés, établissements, comptes, autorisations |  | (a) redessiné au module 1, accepté : `A-etablissements` (création `A-creation*`, fiche `A-modification*`, refus `C3` à `C5`) | 030 |
| 106 | Paramètres fiscaux de la société | `{"v":"s","t":"fisc"}` | nlebrun, shaddad, lfontaine, jmasson, cferrand | 3 · Paramètres fiscaux, régime de TVA, taux par territoire, versions des règles |  | (c) maquette unique, gardé tel quel | 055 |
| 107 | Les caisses | `{"v":"s","t":"caisses"}` | nlebrun, shaddad, lfontaine, jmasson, cferrand, lferrand | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures | caisses de tous les établissements (`pgSocCaisses`, LP-05, module 6) | (c) maquette unique, gardé tel quel | 056 |
| 108 | Télécharger les documents | `{"v":"s","t":"dl"}` | nlebrun, shaddad, lfontaine, jmasson, cferrand, lferrand | 11 · Tableaux de bord, graphiques, téléchargements par période, comptabilité de la société | téléchargements par période et export comptable (module 11) | (c) maquette unique, gardé tel quel | 057 |
| 109 | Stock et occasions | `{"v":"fin","t":"stock"}` | nlebrun, shaddad, lfontaine, jmasson | 12 · Livre de police et objets d'occasion | discutable, voir D10 | (c) maquette unique, gardé tel quel | 058 |

### Espace cabinet (panneau `cabinet`) · 120 écrans

| N° | Titre affiché | Route | Accès | Partie | Pourquoi | État | N° actuel |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 110 | Bonjour Claire | `{"v":"home"}` | claire, paul, ines, sarah, marc | 13 · Cabinets, équipe du cabinet et lien avec le client | discutable, voir D16 | (d) à moderniser | 066 |
| 111 | Atelier Morel · Synthèse | `{"v":"dos","d":"0427","t":"syn"}` | claire, paul, ines, sarah, marc | 16 · Production comptable du cabinet, première partie (M01 à M07) | synthèse du dossier (`tSyn`, module 16) | (d) à moderniser | 070 |
| 112 | Atelier Morel · Fiche | `{"v":"dos","d":"0427","t":"fiche"}` | claire, paul, ines, sarah, marc | 16 · Production comptable du cabinet, première partie (M01 à M07) | discutable, voir D17 | (d) à moderniser | – |
| 113 | Atelier Morel · Pièces | `{"v":"dos","d":"0427","t":"pieces"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | discutable, voir D18 | (d) à moderniser | – |
| 114 | Atelier Morel · Charges | `{"v":"dos","d":"0427","t":"charges"}` | claire, paul, ines, sarah | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | discutable, voir D19 | (d) à moderniser | – |
| 115 | Atelier Morel · Banque | `{"v":"dos","d":"0427","t":"banque"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | banque du dossier, affectation et rapprochement (`tBanque`, M05) | (d) à moderniser | – |
| 116 | Atelier Morel · Écritures | `{"v":"dos","d":"0427","t":"ecr"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | écritures (`tEcr`, M04) | (d) à moderniser | – |
| 117 | Atelier Morel · Comptes | `{"v":"dos","d":"0427","t":"comptes"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | comptes et lettrage (`tComptes`, M06) | (d) à moderniser | – |
| 118 | Atelier Morel · TVA | `{"v":"dos","d":"0427","t":"tva"}` | claire, paul, ines, sarah | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | discutable, voir D20 | (d) à moderniser | – |
| 119 | Atelier Morel · Contrôles | `{"v":"dos","d":"0427","t":"ctrl"}` | claire, paul, ines, sarah | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | révision et contrôles (`tCtrl`, M11) | (d) à moderniser | – |
| 120 | Atelier Morel · Conseil et IS | `{"v":"dos","d":"0427","t":"conseil"}` | claire, paul, ines, sarah | 18 · Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine | conseil et impôt sur les sociétés (`tConseil`, M21) | (d) à moderniser | – |
| 121 | Atelier Morel · Mission | `{"v":"dos","d":"0427","t":"mission"}` | claire, paul, ines, sarah, marc | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | discutable, voir D21 | (d) à moderniser | – |
| 122 | Atelier Morel · Échanges | `{"v":"dos","d":"0427","t":"echanges"}` | claire, paul, ines, sarah, marc | 15 · Échanges entre le cabinet et le client lié (M18) et « Mon cabinet » | discutable, voir D22 | (d) à moderniser | – |
| 123 | Hôtel des Tilleuls · Synthèse | `{"v":"dos","d":"0512","t":"syn"}` | claire, paul, ines, sarah, marc | 16 · Production comptable du cabinet, première partie (M01 à M07) | synthèse du dossier (`tSyn`, module 16) | (d) à moderniser | 071 |
| 124 | Hôtel des Tilleuls · Fiche | `{"v":"dos","d":"0512","t":"fiche"}` | claire, paul, ines, sarah, marc | 16 · Production comptable du cabinet, première partie (M01 à M07) | discutable, voir D17 | (d) à moderniser | – |
| 125 | Hôtel des Tilleuls · Pièces | `{"v":"dos","d":"0512","t":"pieces"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | discutable, voir D18 | (d) à moderniser | – |
| 126 | Hôtel des Tilleuls · Charges | `{"v":"dos","d":"0512","t":"charges"}` | claire, paul, ines, sarah | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | discutable, voir D19 | (d) à moderniser | – |
| 127 | Hôtel des Tilleuls · Banque | `{"v":"dos","d":"0512","t":"banque"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | banque du dossier, affectation et rapprochement (`tBanque`, M05) | (d) à moderniser | – |
| 128 | Hôtel des Tilleuls · Écritures | `{"v":"dos","d":"0512","t":"ecr"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | écritures (`tEcr`, M04) | (d) à moderniser | – |
| 129 | Hôtel des Tilleuls · Comptes | `{"v":"dos","d":"0512","t":"comptes"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | comptes et lettrage (`tComptes`, M06) | (d) à moderniser | – |
| 130 | Hôtel des Tilleuls · TVA | `{"v":"dos","d":"0512","t":"tva"}` | claire, paul, ines, sarah | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | discutable, voir D20 | (d) à moderniser | – |
| 131 | Hôtel des Tilleuls · Contrôles | `{"v":"dos","d":"0512","t":"ctrl"}` | claire, paul, ines, sarah | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | révision et contrôles (`tCtrl`, M11) | (d) à moderniser | – |
| 132 | Hôtel des Tilleuls · Conseil et IS | `{"v":"dos","d":"0512","t":"conseil"}` | claire, paul, ines, sarah | 18 · Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine | conseil et impôt sur les sociétés (`tConseil`, M21) | (d) à moderniser | – |
| 133 | Hôtel des Tilleuls · Mission | `{"v":"dos","d":"0512","t":"mission"}` | claire, paul, ines, sarah, marc | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | discutable, voir D21 | (d) à moderniser | – |
| 134 | Hôtel des Tilleuls · Échanges | `{"v":"dos","d":"0512","t":"echanges"}` | claire, paul, ines, sarah, marc | 15 · Échanges entre le cabinet et le client lié (M18) et « Mon cabinet » | discutable, voir D22 | (d) à moderniser | – |
| 135 | Dr A. K. · Synthèse | `{"v":"dos","d":"0388","t":"syn"}` | claire, paul, ines, sarah, marc | 16 · Production comptable du cabinet, première partie (M01 à M07) | synthèse du dossier (`tSyn`, module 16) | (d) à moderniser | 072 |
| 136 | Dr A. K. · Fiche | `{"v":"dos","d":"0388","t":"fiche"}` | claire, paul, ines, sarah, marc | 16 · Production comptable du cabinet, première partie (M01 à M07) | discutable, voir D17 | (d) à moderniser | – |
| 137 | Dr A. K. · Recettes et dépenses | `{"v":"dos","d":"0388","t":"banque"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | banque du dossier, affectation et rapprochement (`tBanque`, M05) | (d) à moderniser | – |
| 138 | Dr A. K. · Déclaration 2035 | `{"v":"dos","d":"0388","t":"bnc"}` | claire, paul, ines, sarah | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | déclaration 2035 (`tBnc`, module 17) | (d) à moderniser | – |
| 139 | Dr A. K. · Contrôles | `{"v":"dos","d":"0388","t":"ctrl"}` | claire, paul, ines, sarah | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | révision et contrôles (`tCtrl`, M11) | (d) à moderniser | – |
| 140 | Dr A. K. · Mission | `{"v":"dos","d":"0388","t":"mission"}` | claire, paul, ines, sarah, marc | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | discutable, voir D21 | (d) à moderniser | – |
| 141 | Dr A. K. · Échanges | `{"v":"dos","d":"0388","t":"echanges"}` | claire, paul, ines, sarah, marc | 15 · Échanges entre le cabinet et le client lié (M18) et « Mon cabinet » | discutable, voir D22 | (d) à moderniser | – |
| 142 | Lebrun Mobile · Synthèse | `{"v":"dos","d":"0633","t":"syn"}` | claire, paul, ines, sarah, marc | 16 · Production comptable du cabinet, première partie (M01 à M07) | synthèse du dossier (`tSyn`, module 16) | (d) à moderniser | 073 |
| 143 | Lebrun Mobile · Fiche | `{"v":"dos","d":"0633","t":"fiche"}` | claire, paul, ines, sarah, marc | 16 · Production comptable du cabinet, première partie (M01 à M07) | discutable, voir D17 | (d) à moderniser | – |
| 144 | Lebrun Mobile · Pièces | `{"v":"dos","d":"0633","t":"pieces"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | discutable, voir D18 | (d) à moderniser | – |
| 145 | Lebrun Mobile · Ventes et achats | `{"v":"dos","d":"0633","t":"vach"}` | claire, paul, ines, sarah | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | ventes et achats du client lus par le cabinet (`tVentesAchats`, LP-39) | (d) à moderniser | – |
| 146 | Lebrun Mobile · Charges | `{"v":"dos","d":"0633","t":"charges"}` | claire, paul, ines, sarah | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | discutable, voir D19 | (d) à moderniser | – |
| 147 | Lebrun Mobile · Banque | `{"v":"dos","d":"0633","t":"banque"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | banque du dossier, affectation et rapprochement (`tBanque`, M05) | (d) à moderniser | – |
| 148 | Lebrun Mobile · Écritures | `{"v":"dos","d":"0633","t":"ecr"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | écritures (`tEcr`, M04) | (d) à moderniser | – |
| 149 | Lebrun Mobile · Comptes | `{"v":"dos","d":"0633","t":"comptes"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | comptes et lettrage (`tComptes`, M06) | (d) à moderniser | – |
| 150 | Lebrun Mobile · TVA | `{"v":"dos","d":"0633","t":"tva"}` | claire, paul, ines, sarah | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | discutable, voir D20 | (d) à moderniser | – |
| 151 | Lebrun Mobile · Stock et occasions | `{"v":"dos","d":"0633","t":"stock"}` | claire, paul, ines, sarah | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | discutable, voir D23 | (d) à moderniser, retiré (R14.3 de l'étude de la partie 14) | – |
| 152 | Lebrun Mobile · Contrôles | `{"v":"dos","d":"0633","t":"ctrl"}` | claire, paul, ines, sarah | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | révision et contrôles (`tCtrl`, M11) | (d) à moderniser | – |
| 153 | Lebrun Mobile · Conseil et IS | `{"v":"dos","d":"0633","t":"conseil"}` | claire, paul, ines, sarah | 18 · Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine | conseil et impôt sur les sociétés (`tConseil`, M21) | (d) à moderniser | – |
| 154 | Lebrun Mobile · Mission | `{"v":"dos","d":"0633","t":"mission"}` | claire, paul, ines, sarah, marc | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | discutable, voir D21 | (d) à moderniser | – |
| 155 | Lebrun Mobile · Échanges | `{"v":"dos","d":"0633","t":"echanges"}` | claire, paul, ines, sarah, marc | 15 · Échanges entre le cabinet et le client lié (M18) et « Mon cabinet » | discutable, voir D22 | (d) à moderniser | – |
| 156 | Mobile Express · Synthèse | `{"v":"dos","d":"0641","t":"syn"}` | claire, paul, ines, sarah, marc | 16 · Production comptable du cabinet, première partie (M01 à M07) | synthèse du dossier (`tSyn`, module 16) | (d) à moderniser | 074 |
| 157 | Mobile Express · Fiche | `{"v":"dos","d":"0641","t":"fiche"}` | claire, paul, ines, sarah, marc | 16 · Production comptable du cabinet, première partie (M01 à M07) | discutable, voir D17 | (d) à moderniser | – |
| 158 | Mobile Express · Pièces | `{"v":"dos","d":"0641","t":"pieces"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | discutable, voir D18 | (d) à moderniser | – |
| 159 | Mobile Express · Ventes et achats | `{"v":"dos","d":"0641","t":"vach"}` | claire, paul, ines, sarah | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | ventes et achats du client lus par le cabinet (`tVentesAchats`, LP-39) | (d) à moderniser | – |
| 160 | Mobile Express · Charges | `{"v":"dos","d":"0641","t":"charges"}` | claire, paul, ines, sarah | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | discutable, voir D19 | (d) à moderniser | – |
| 161 | Mobile Express · Banque | `{"v":"dos","d":"0641","t":"banque"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | banque du dossier, affectation et rapprochement (`tBanque`, M05) | (d) à moderniser | – |
| 162 | Mobile Express · Écritures | `{"v":"dos","d":"0641","t":"ecr"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | écritures (`tEcr`, M04) | (d) à moderniser | – |
| 163 | Mobile Express · Comptes | `{"v":"dos","d":"0641","t":"comptes"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | comptes et lettrage (`tComptes`, M06) | (d) à moderniser | – |
| 164 | Mobile Express · TVA | `{"v":"dos","d":"0641","t":"tva"}` | claire, paul, ines, sarah | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | discutable, voir D20 | (d) à moderniser | – |
| 165 | Mobile Express · Stock et occasions | `{"v":"dos","d":"0641","t":"stock"}` | claire, paul, ines, sarah | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | discutable, voir D23 | (d) à moderniser, retiré (R14.3 de l'étude de la partie 14) | – |
| 166 | Mobile Express · Contrôles | `{"v":"dos","d":"0641","t":"ctrl"}` | claire, paul, ines, sarah | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | révision et contrôles (`tCtrl`, M11) | (d) à moderniser | – |
| 167 | Mobile Express · Conseil et IS | `{"v":"dos","d":"0641","t":"conseil"}` | claire, paul, ines, sarah | 18 · Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine | conseil et impôt sur les sociétés (`tConseil`, M21) | (d) à moderniser | – |
| 168 | Mobile Express · Mission | `{"v":"dos","d":"0641","t":"mission"}` | claire, paul, ines, sarah, marc | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | discutable, voir D21 | (d) à moderniser | – |
| 169 | Mobile Express · Échanges | `{"v":"dos","d":"0641","t":"echanges"}` | claire, paul, ines, sarah, marc | 15 · Échanges entre le cabinet et le client lié (M18) et « Mon cabinet » | discutable, voir D22 | (d) à moderniser | – |
| 170 | Troc Multimédia · Synthèse | `{"v":"dos","d":"0655","t":"syn"}` | claire, paul, ines, sarah, marc | 16 · Production comptable du cabinet, première partie (M01 à M07) | synthèse du dossier (`tSyn`, module 16) | (d) à moderniser | 075 |
| 171 | Troc Multimédia · Fiche | `{"v":"dos","d":"0655","t":"fiche"}` | claire, paul, ines, sarah, marc | 16 · Production comptable du cabinet, première partie (M01 à M07) | discutable, voir D17 | (d) à moderniser | – |
| 172 | Troc Multimédia · Pièces | `{"v":"dos","d":"0655","t":"pieces"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | discutable, voir D18 | (d) à moderniser | – |
| 173 | Troc Multimédia · Ventes et achats | `{"v":"dos","d":"0655","t":"vach"}` | claire, paul, ines, sarah | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | ventes et achats du client lus par le cabinet (`tVentesAchats`, LP-39) | (d) à moderniser | – |
| 174 | Troc Multimédia · Charges | `{"v":"dos","d":"0655","t":"charges"}` | claire, paul, ines, sarah | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | discutable, voir D19 | (d) à moderniser | – |
| 175 | Troc Multimédia · Banque | `{"v":"dos","d":"0655","t":"banque"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | banque du dossier, affectation et rapprochement (`tBanque`, M05) | (d) à moderniser | – |
| 176 | Troc Multimédia · Écritures | `{"v":"dos","d":"0655","t":"ecr"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | écritures (`tEcr`, M04) | (d) à moderniser | – |
| 177 | Troc Multimédia · Comptes | `{"v":"dos","d":"0655","t":"comptes"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | comptes et lettrage (`tComptes`, M06) | (d) à moderniser | – |
| 178 | Troc Multimédia · TVA | `{"v":"dos","d":"0655","t":"tva"}` | claire, paul, ines, sarah | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | discutable, voir D20 | (d) à moderniser | – |
| 179 | Troc Multimédia · Stock et occasions | `{"v":"dos","d":"0655","t":"stock"}` | claire, paul, ines, sarah | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | discutable, voir D23 | (d) à moderniser, retiré (R14.3 de l'étude de la partie 14) | – |
| 180 | Troc Multimédia · Contrôles | `{"v":"dos","d":"0655","t":"ctrl"}` | claire, paul, ines, sarah | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | révision et contrôles (`tCtrl`, M11) | (d) à moderniser | – |
| 181 | Troc Multimédia · Conseil et IS | `{"v":"dos","d":"0655","t":"conseil"}` | claire, paul, ines, sarah | 18 · Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine | conseil et impôt sur les sociétés (`tConseil`, M21) | (d) à moderniser | – |
| 182 | Troc Multimédia · Mission | `{"v":"dos","d":"0655","t":"mission"}` | claire, paul, ines, sarah, marc | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | discutable, voir D21 | (d) à moderniser | – |
| 183 | Troc Multimédia · Échanges | `{"v":"dos","d":"0655","t":"echanges"}` | claire, paul, ines, sarah, marc | 15 · Échanges entre le cabinet et le client lié (M18) et « Mon cabinet » | discutable, voir D22 | (d) à moderniser | – |
| 184 | Maison Ferrand · Synthèse | `{"v":"dos","d":"0702","t":"syn"}` | claire, paul, ines, sarah, marc | 16 · Production comptable du cabinet, première partie (M01 à M07) | synthèse du dossier (`tSyn`, module 16) | (d) à moderniser | 076 |
| 185 | Maison Ferrand · Fiche | `{"v":"dos","d":"0702","t":"fiche"}` | claire, paul, ines, sarah, marc | 16 · Production comptable du cabinet, première partie (M01 à M07) | discutable, voir D17 | (d) à moderniser | – |
| 186 | Maison Ferrand · Pièces | `{"v":"dos","d":"0702","t":"pieces"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | discutable, voir D18 | (d) à moderniser | – |
| 187 | Maison Ferrand · Ventes et achats | `{"v":"dos","d":"0702","t":"vach"}` | claire, paul, ines, sarah | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | ventes et achats du client lus par le cabinet (`tVentesAchats`, LP-39) | (d) à moderniser | – |
| 188 | Maison Ferrand · Charges | `{"v":"dos","d":"0702","t":"charges"}` | claire, paul, ines, sarah | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | discutable, voir D19 | (d) à moderniser | – |
| 189 | Maison Ferrand · Banque | `{"v":"dos","d":"0702","t":"banque"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | banque du dossier, affectation et rapprochement (`tBanque`, M05) | (d) à moderniser | – |
| 190 | Maison Ferrand · Écritures | `{"v":"dos","d":"0702","t":"ecr"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | écritures (`tEcr`, M04) | (d) à moderniser | – |
| 191 | Maison Ferrand · Comptes | `{"v":"dos","d":"0702","t":"comptes"}` | claire, paul, ines, sarah | 16 · Production comptable du cabinet, première partie (M01 à M07) | comptes et lettrage (`tComptes`, M06) | (d) à moderniser | – |
| 192 | Maison Ferrand · TVA | `{"v":"dos","d":"0702","t":"tva"}` | claire, paul, ines, sarah | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | discutable, voir D20 | (d) à moderniser | – |
| 193 | Maison Ferrand · Contrôles | `{"v":"dos","d":"0702","t":"ctrl"}` | claire, paul, ines, sarah | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | révision et contrôles (`tCtrl`, M11) | (d) à moderniser | – |
| 194 | Maison Ferrand · Conseil et IS | `{"v":"dos","d":"0702","t":"conseil"}` | claire, paul, ines, sarah | 18 · Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine | conseil et impôt sur les sociétés (`tConseil`, M21) | (d) à moderniser | – |
| 195 | Maison Ferrand · Mission | `{"v":"dos","d":"0702","t":"mission"}` | claire, paul, ines, sarah, marc | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | discutable, voir D21 | (d) à moderniser | – |
| 196 | Maison Ferrand · Échanges | `{"v":"dos","d":"0702","t":"echanges"}` | claire, paul, ines, sarah, marc | 15 · Échanges entre le cabinet et le client lié (M18) et « Mon cabinet » | discutable, voir D22 | (d) à moderniser | – |
| 197 | Mobile Express · Stock et occasions · Registre des objets | `{"v":"dos","d":"0641","t":"stock","x":"reg"}` | claire, paul, ines, sarah, marc | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | discutable, voir D23 | (d) à moderniser, retiré (R14.3 de l'étude de la partie 14) | – |
| 198 | Mobile Express · Stock et occasions · Livre de police | `{"v":"dos","d":"0641","t":"stock","x":"lp"}` | claire, paul, ines, sarah, marc | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | discutable, voir D23 | (d) à moderniser, retiré (R14.3 de l'étude de la partie 14) | – |
| 199 | Mobile Express · Stock et occasions · Dépôt-vente | `{"v":"dos","d":"0641","t":"stock","x":"dep"}` | claire, paul, ines, sarah, marc | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | discutable, voir D23 | (d) à moderniser, retiré (R14.3 de l'étude de la partie 14) | – |
| 200 | Mobile Express · Stock et occasions · TVA sur marge | `{"v":"dos","d":"0641","t":"stock","x":"marge"}` | claire, paul, ines, sarah, marc | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | discutable, voir D23 | (d) à moderniser, retiré (R14.3 de l'étude de la partie 14) | – |
| 201 | Troc Multimédia · Stock et occasions · Registre des objets | `{"v":"dos","d":"0655","t":"stock","x":"reg"}` | claire, paul, ines, sarah, marc | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | discutable, voir D23 | (d) à moderniser, retiré (R14.3 de l'étude de la partie 14) | – |
| 202 | Troc Multimédia · Stock et occasions · Livre de police | `{"v":"dos","d":"0655","t":"stock","x":"lp"}` | claire, paul, ines, sarah, marc | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | discutable, voir D23 | (d) à moderniser, retiré (R14.3 de l'étude de la partie 14) | – |
| 203 | Troc Multimédia · Stock et occasions · Dépôt-vente | `{"v":"dos","d":"0655","t":"stock","x":"dep"}` | claire, paul, ines, sarah, marc | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | discutable, voir D23 | (d) à moderniser, retiré (R14.3 de l'étude de la partie 14) | – |
| 204 | Troc Multimédia · Stock et occasions · TVA sur marge | `{"v":"dos","d":"0655","t":"stock","x":"marge"}` | claire, paul, ines, sarah, marc | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | discutable, voir D23 | (d) à moderniser, retiré (R14.3 de l'étude de la partie 14) | – |
| 205 | Lebrun Mobile · Stock et occasions · Registre des objets | `{"v":"dos","d":"0633","t":"stock","x":"reg"}` | claire, paul, ines, sarah, marc | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | discutable, voir D23 | (d) à moderniser, retiré (R14.3 de l'étude de la partie 14) | – |
| 206 | Lebrun Mobile · Stock et occasions · Livre de police | `{"v":"dos","d":"0633","t":"stock","x":"lp"}` | claire, paul, ines, sarah, marc | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | discutable, voir D23 | (d) à moderniser, retiré (R14.3 de l'étude de la partie 14) | – |
| 207 | Lebrun Mobile · Stock et occasions · Dépôt-vente | `{"v":"dos","d":"0633","t":"stock","x":"dep"}` | claire, paul, ines, sarah, marc | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | discutable, voir D23 | (d) à moderniser, retiré (R14.3 de l'étude de la partie 14) | – |
| 208 | Lebrun Mobile · Stock et occasions · TVA sur marge | `{"v":"dos","d":"0633","t":"stock","x":"marge"}` | claire, paul, ines, sarah, marc | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | discutable, voir D23 | (d) à moderniser, retiré (R14.3 de l'étude de la partie 14) | – |
| 209 | Cabinet Exemple | `{"v":"c","t":"dash"}` | claire, paul, ines, sarah, marc | 13 · Cabinets, équipe du cabinet et lien avec le client | discutable, voir D24 | (d) à moderniser | 059 |
| 210 | Collaborateurs | `{"v":"c","t":"collab"}` | claire | 13 · Cabinets, équipe du cabinet et lien avec le client |  | (d) à moderniser | 060 |
| 211 | Vérification du cabinet | `{"v":"c","t":"verif"}` | claire, paul, ines, sarah, marc | 2 · Inscription, vérification, connexion et double authentification | discutable, voir D25 | (d) modernisé, `images-module-2d` | 061 |
| 212 | Identité du cabinet | `{"v":"c","t":"id"}` | claire | 13 · Cabinets, équipe du cabinet et lien avec le client | identité du cabinet, code 69.20Y ou 69.20Z (`pgIdentiteCab`, module 13) | (d) à moderniser | 062 |
| 213 | Clients | `{"v":"c","t":"clients"}` | claire, paul, ines, sarah, marc | 13 · Cabinets, équipe du cabinet et lien avec le client |  | (d) à moderniser | 063 |
| 214 | Télécharger les documents | `{"v":"c","t":"dl"}` | claire, paul, ines, marc | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | discutable, voir D26 | (d) à moderniser | 064 |
| 215 | Journal d’audit | `{"v":"c","t":"audit"}` | claire | 13 · Cabinets, équipe du cabinet et lien avec le client | discutable, voir D27 | (d) à moderniser | 065 |
| 216 | À traiter | `{"v":"queue"}` | claire, paul, ines | 15 · Échanges entre le cabinet et le client lié (M18) et « Mon cabinet » | pièces et demandes à traiter avec les clients liés (`cabQueue`, module 15) | (d) à moderniser | 067 |
| 217 | Échéancier | `{"v":"ech"}` | claire, paul, ines, sarah, marc | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | échéancier des déclarations (`cabEch`, module 17) | (d) à moderniser | 068 |
| 218 | Messagerie | `{"v":"msgs"}` | claire, paul, ines, sarah, marc | 15 · Échanges entre le cabinet et le client lié (M18) et « Mon cabinet » | messagerie avec les clients liés (`cabMsgs`, module 15) | (d) à moderniser | 069 |
| 219 | Équipe et droits | `{"v":"team"}` | claire, paul, ines, sarah, marc | 13 · Cabinets, équipe du cabinet et lien avec le client | se fond avec « Collaborateurs » dans « Membres et équipes » (module 13) | (d) à moderniser | 077 |
| 220 | Veille et mises à jour | `{"v":"params"}` | claire, paul, ines, sarah, marc | 3 · Paramètres fiscaux, régime de TVA, taux par territoire, versions des règles | versions des règles fiscales (`cabVeille`, module 3) | (d) à moderniser | 078 |
| 221 | Journal d’audit | `{"v":"audit"}` | claire, paul, ines | 16 · Production comptable du cabinet, première partie (M01 à M07) | discutable, voir D28 | (d) à moderniser | 079 |
| 222 | Atelier Morel · Paie et DSN | `{"v":"dos","d":"0427","t":"paie"}` | paul, ines, sarah, marc | 18 · Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine |  | (d) à moderniser | 080 |
| 223 | Atelier Morel · Juridique | `{"v":"dos","d":"0427","t":"juridique"}` | paul, ines, marc | 18 · Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine |  | (d) à moderniser | 082 |
| 224 | Hôtel des Tilleuls · Juridique | `{"v":"dos","d":"0512","t":"juridique"}` | paul, ines, marc | 18 · Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine |  | (d) à moderniser | 083 |
| 225 | Lebrun Mobile · Juridique | `{"v":"dos","d":"0633","t":"juridique"}` | paul, ines, marc | 18 · Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine |  | (d) à moderniser | 084 |
| 226 | Mobile Express · Juridique | `{"v":"dos","d":"0641","t":"juridique"}` | paul, ines, marc | 18 · Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine |  | (d) à moderniser | 085 |
| 227 | Troc Multimédia · Juridique | `{"v":"dos","d":"0655","t":"juridique"}` | paul, ines | 18 · Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine |  | (d) à moderniser | – |
| 228 | Maison Ferrand · Juridique | `{"v":"dos","d":"0702","t":"juridique"}` | paul, ines, marc | 18 · Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine |  | (d) à moderniser | 086 |
| 229 | Juridique | `{"v":"jur"}` | marc | 18 · Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine | juridique du portefeuille (`cabJur`, module 18) | (d) à moderniser | 081 |

## 2. Les 86 écrans de l'`ECRANS.md` actuel, rangés

Même partie et même état que leurs correspondants parmi les 229 (colonne « = N° des 229 »).

### Espace établissement (panneau `app`) · 27 écrans

| N° | Titre affiché | Route | Accès | Partie | Pourquoi | État | = N° des 229 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 001 | Tableau de bord | `{"v":"m","g":"LYN","t":"dash"}` | nlebrun, ybernard, spetit, shaddad, lfontaine, hperrin, tgirard, kbenali, amorin, rdiallo, jmasson, cguerin, lrobin, cferrand, lferrand, mjoseph, plucien, jmarierose, droux, avidal | 11 · Tableaux de bord, graphiques, téléchargements par période, comptabilité de la société | tableau de bord et ses graphiques (`pgEtabDash`, module 11) | (c) maquette unique, gardé tel quel | 001, 028, 040 |
| 002 | La société | `{"v":"m","g":"LYN","t":"societe"}` | nlebrun, ybernard, spetit, shaddad, lfontaine, hperrin, tgirard, kbenali, amorin, rdiallo, jmasson, cguerin, lrobin, cferrand, lferrand, mjoseph, plucien, jmarierose, droux, avidal | 1 · Socle : moteur, session, sociétés, établissements, comptes, autorisations | page « La société » d'un établissement (`pgLaSociete`, module 1) | (c) maquette unique, gardé tel quel | 003, 029, 042 |
| 003 | Clients | `{"v":"m","g":"LYN","t":"clients"}` | nlebrun, ybernard, spetit, shaddad, lfontaine, hperrin, tgirard, kbenali, amorin, rdiallo, jmasson, cguerin, lrobin, cferrand, lferrand, mjoseph, plucien, jmarierose, droux, avidal | 4 · Catalogue : clients, fournisseurs de la société, services, VIES |  | (c) maquette unique, gardé tel quel | 005, 031, 044 |
| 004 | Devis | `{"v":"m","g":"LYN","t":"devis"}` | nlebrun, ybernard, spetit, shaddad, lfontaine, hperrin, tgirard, kbenali, amorin, rdiallo, jmasson, cguerin, lrobin, cferrand, lferrand, mjoseph, plucien, jmarierose, droux, avidal | 7 · Devis, envois, preuves d'opération, ventes hors de France |  | (c) maquette unique, gardé tel quel | 006, 032, 045 |
| 005 | Factures | `{"v":"m","g":"LYN","t":"factures"}` | nlebrun, ybernard, spetit, shaddad, lfontaine, hperrin, tgirard, kbenali, amorin, rdiallo, jmasson, cguerin, lrobin, cferrand, lferrand, mjoseph, plucien, jmarierose, droux, avidal | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures |  | (c) maquette unique, gardé tel quel | 007, 033, 046 |
| 006 | Avoirs | `{"v":"m","g":"LYN","t":"avoirs"}` | nlebrun, ybernard, spetit, shaddad, lfontaine, hperrin, tgirard, kbenali, amorin, rdiallo, jmasson, cguerin, lrobin, cferrand, lferrand, mjoseph, plucien, jmarierose, droux, avidal | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures |  | (c) maquette unique, gardé tel quel | 008, 034, 047 |
| 007 | Paiements | `{"v":"m","g":"LYN","t":"paiements"}` | nlebrun, ybernard, spetit, shaddad, lfontaine, hperrin, tgirard, kbenali, amorin, rdiallo, jmasson, cguerin, lrobin, cferrand, lferrand, mjoseph, plucien, jmarierose, droux, avidal | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures |  | (c) maquette unique, gardé tel quel | 009, 035, 048 |
| 008 | Les caisses | `{"v":"m","g":"LYN","t":"releves"}` | nlebrun, ybernard, spetit, shaddad, lfontaine, hperrin, tgirard, kbenali, amorin, rdiallo, jmasson, cguerin, lrobin, cferrand, lferrand, mjoseph, plucien, jmarierose, droux, avidal | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures | caisses du jour et leurs relevés (`pgReleves`, module 6) | (c) maquette unique, gardé tel quel | 010, 036, 049 |
| 009 | Clôtures de caisse | `{"v":"m","g":"LYN","t":"clotures"}` | nlebrun, ybernard, shaddad, lfontaine, hperrin, kbenali, jmasson, lrobin, cferrand, lferrand, mjoseph, plucien, avidal | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures |  | (c) maquette unique, gardé tel quel | 011, 050 |
| 010 | E-reporting | `{"v":"m","g":"LYN","t":"ereporting"}` | nlebrun, ybernard, shaddad, lfontaine, hperrin, kbenali, jmasson, lrobin, cferrand, lferrand, mjoseph, plucien, avidal | 9 · Facture électronique et e-reporting (SUPER PDP) |  | (c) maquette unique, gardé tel quel | 012, 051 |
| 011 | Caisse sécurisée | `{"v":"m","g":"LYN","t":"registre"}` | nlebrun, ybernard, shaddad, lfontaine, hperrin, kbenali, jmasson, lrobin, cferrand, lferrand, mjoseph, plucien, avidal | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures | registre de la caisse sécurisée (`pgRegistre`, module 6) | (c) maquette unique, gardé tel quel | 013, 052 |
| 012 | Télécharger les documents | `{"v":"m","g":"LYN","t":"dl"}` | nlebrun, ybernard, shaddad, lfontaine, hperrin, kbenali, jmasson, cferrand, lferrand, mjoseph, plucien | 11 · Tableaux de bord, graphiques, téléchargements par période, comptabilité de la société | téléchargements par période (`pgTelecharger`, module 11) | (c) maquette unique, gardé tel quel | 014, 053 |
| 013 | Produits | `{"v":"m","g":"LYN","t":"produits"}` | nlebrun, ybernard, spetit, shaddad, lfontaine, hperrin, tgirard, kbenali, amorin, rdiallo, jmasson, cguerin, lrobin, cferrand, lferrand, mjoseph, plucien, jmarierose, droux, avidal | 5 · Produits, achats et stock |  | (c) maquette unique, gardé tel quel | 015, 037, 054 |
| 014 | Services | `{"v":"m","g":"LYN","t":"services"}` | nlebrun, ybernard, spetit, shaddad, lfontaine, hperrin, tgirard, kbenali, amorin, rdiallo, jmasson, cguerin, lrobin, cferrand, lferrand, mjoseph, plucien, jmarierose, droux, avidal | 4 · Catalogue : clients, fournisseurs de la société, services, VIES |  | (c) maquette unique, gardé tel quel | 016, 038, 055 |
| 015 | Fournisseurs | `{"v":"m","g":"LYN","t":"fournisseurs"}` | nlebrun, ybernard, shaddad, lfontaine, hperrin, kbenali, jmasson, lrobin, cferrand, lferrand, mjoseph, plucien, avidal | 4 · Catalogue : clients, fournisseurs de la société, services, VIES | fournisseurs de la société, lus par l'établissement (module 4) | (c) maquette unique, gardé tel quel | 017, 056 |
| 016 | Factures d’achat | `{"v":"m","g":"LYN","t":"achats"}` | nlebrun, ybernard, shaddad, lfontaine, hperrin, kbenali, jmasson, lrobin, cferrand, lferrand, mjoseph, plucien, avidal | 5 · Produits, achats et stock |  | (c) maquette unique, gardé tel quel | 018, 057 |
| 017 | Avoirs fournisseur | `{"v":"m","g":"LYN","t":"avf"}` | nlebrun, ybernard, shaddad, lfontaine, hperrin, kbenali, jmasson, lrobin, cferrand, lferrand, mjoseph, plucien, avidal | 5 · Produits, achats et stock |  | (c) maquette unique, gardé tel quel | 019, 058 |
| 018 | Inventaire d’ouverture | `{"v":"m","g":"LYN","t":"inventaire"}` | nlebrun, ybernard, shaddad, lfontaine, hperrin, kbenali, jmasson, lrobin, cferrand, lferrand, mjoseph, plucien, avidal | 5 · Produits, achats et stock | discutable, voir D1 | (c) maquette unique, gardé tel quel | 020, 059 |
| 019 | Livre de police | `{"v":"m","g":"LYN","t":"police"}` | nlebrun, ybernard, shaddad, lfontaine, hperrin, tgirard, kbenali, jmasson | 12 · Livre de police et objets d'occasion |  | (c) maquette unique, gardé tel quel | 021, 039 |
| 020 | Coordonnées | `{"v":"m","g":"LYN","t":"coord"}` | nlebrun, ybernard, shaddad, lfontaine, hperrin, kbenali, jmasson, cferrand, lferrand, mjoseph, plucien | 1 · Socle : moteur, session, sociétés, établissements, comptes, autorisations | discutable, voir D2 | (c) maquette unique, gardé tel quel | 022, 060 |
| 021 | Équipe de l’établissement | `{"v":"m","g":"LYN","t":"equipe"}` | nlebrun, ybernard, shaddad, lfontaine, hperrin, kbenali, jmasson, lrobin, cferrand, lferrand, mjoseph, plucien, avidal | 1 · Socle : moteur, session, sociétés, établissements, comptes, autorisations |  | (a) redessiné au module 1, accepté : `B-equipe` (fenêtres `B-autorisations-*`, `B-cocher-je-vends`, refus `C1`, `C2`) | 023, 061 |
| 022 | Postes reconnus | `{"v":"m","g":"LYN","t":"postes"}` | nlebrun, ybernard, shaddad, hperrin, kbenali, jmasson, cferrand, mjoseph, plucien | 2 · Inscription, vérification, connexion et double authentification | discutable, voir D3 | (c) maquette unique, gardé tel quel | 024, 062 |
| 023 | Factures et devis | `{"v":"m","g":"LYN","t":"pfact"}` | nlebrun, ybernard, shaddad, lfontaine, hperrin, kbenali, jmasson, cferrand, lferrand, mjoseph, plucien | 7 · Devis, envois, preuves d'opération, ventes hors de France | discutable, voir D4 | (c) maquette unique, gardé tel quel | 025, 063 |
| 024 | Prix de vente | `{"v":"m","g":"LYN","t":"pprix"}` | nlebrun, ybernard, shaddad, lfontaine, hperrin, kbenali, jmasson, cferrand, lferrand, mjoseph, plucien | 5 · Produits, achats et stock | discutable, voir D5 | (c) maquette unique, gardé tel quel | 026, 064 |
| 025 | Relances | `{"v":"m","g":"LYN","t":"prel"}` | nlebrun, ybernard, shaddad, lfontaine, hperrin, kbenali, jmasson, cferrand, lferrand, mjoseph, plucien | 7 · Devis, envois, preuves d'opération, ventes hors de France | discutable, voir D6 | (c) maquette unique, gardé tel quel | 027, 065 |
| 026 | Charges de l’établissement | `{"v":"m","g":"LYN","t":"charges"}` | ybernard, hperrin, kbenali, mjoseph, plucien | 10 · Charges, TVA de la société, crédit de TVA, banque de la société |  | (c) maquette unique, gardé tel quel | 002, 041 |
| 027 | Caisse | `{"v":"m","g":"LYN","t":"caisse"}` | ybernard, spetit, hperrin, tgirard, kbenali, amorin, rdiallo, cguerin, mjoseph, plucien, jmarierose, droux | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures |  | (c) maquette unique, gardé tel quel | 004, 030, 043 |

### Espace société (panneau `societe`) · 31 écrans

| N° | Titre affiché | Route | Accès | Partie | Pourquoi | État | = N° des 229 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 028 | Bonjour J. Morel | `{"v":"acc"}` | jmorel, srenaud, drak, nlebrun, shaddad, lfontaine, jmasson, lrobin, cferrand, lferrand, avidal, lmarchand | 11 · Tableaux de bord, graphiques, téléchargements par période, comptabilité de la société | discutable, voir D9 | (c) maquette unique, gardé tel quel | 075 |
| 029 | Comptes | `{"v":"soc","t":"roles"}` | jmorel, srenaud, drak, nlebrun, shaddad, lfontaine, jmasson, lrobin, cferrand, lferrand, avidal, lmarchand | 1 · Socle : moteur, session, sociétés, établissements, comptes, autorisations |  | (c) maquette unique, gardé tel quel | 101 |
| 030 | Établissements | `{"v":"soc","t":"etabs"}` | jmorel, srenaud, drak, nlebrun, shaddad, lfontaine, jmasson, lrobin, cferrand, lferrand, avidal, lmarchand | 1 · Socle : moteur, session, sociétés, établissements, comptes, autorisations |  | (a) redessiné au module 1, accepté : `A-etablissements` (création `A-creation*`, fiche `A-modification*`, refus `C3` à `C5`) | 105 |
| 031 | Journal d’audit | `{"v":"soc","t":"audit"}` | jmorel, srenaud, drak, nlebrun, shaddad, jmasson, cferrand, lmarchand | 1 · Socle : moteur, session, sociétés, établissements, comptes, autorisations |  | (c) maquette unique, gardé tel quel | 102 |
| 032 | Charges | `{"v":"fin","t":"charges"}` | jmorel, srenaud, nlebrun, shaddad, lfontaine, jmasson, lrobin, cferrand, lferrand, avidal | 10 · Charges, TVA de la société, crédit de TVA, banque de la société |  | (c) maquette unique, gardé tel quel | 080 |
| 033 | TVA | `{"v":"fin","t":"tva"}` | jmorel, srenaud, nlebrun, shaddad, lfontaine, jmasson, cferrand | 10 · Charges, TVA de la société, crédit de TVA, banque de la société |  | (c) maquette unique, gardé tel quel | 081 |
| 034 | Trésorerie | `{"v":"fin","t":"treso"}` | jmorel, srenaud, drak, nlebrun, shaddad, lfontaine, jmasson, cferrand | 10 · Charges, TVA de la société, crédit de TVA, banque de la société | trésorerie de la société (`pgTreso`, module 10) | (c) maquette unique, gardé tel quel | 082 |
| 035 | Impôts et taxes | `{"v":"fin","t":"impots"}` | jmorel, srenaud, drak | 10 · Charges, TVA de la société, crédit de TVA, banque de la société | impôts et taxes de la société (`pgImpots`, module 10) | (c) maquette unique, gardé tel quel | 083 |
| 036 | Rémunérations | `{"v":"fin","t":"remu"}` | jmorel, srenaud | 18 · Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine | rémunérations du dirigeant, mission de paie (`pgRemu`, module 18) | (c) maquette unique, gardé tel quel | 084 |
| 037 | Associés et dividendes | `{"v":"fin","t":"assoc"}` | jmorel, srenaud | 18 · Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine | associés et dividendes, mission juridique (`pgAssoc`, module 18) | (c) maquette unique, gardé tel quel | 085 |
| 038 | Ventes | `{"v":"ventes"}` | jmorel, srenaud, drak | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures | ventes de tous les établissements (`socVentes`, LP-24, module 6) | (c) maquette unique, gardé tel quel | 086 |
| 039 | Achats et dépenses | `{"v":"achats"}` | jmorel, srenaud, drak | 10 · Charges, TVA de la société, crédit de TVA, banque de la société | achats et dépenses de la société (`socAchats`, module 10) | (c) maquette unique, gardé tel quel | 087 |
| 040 | Vue d’ensemble | `{"v":"mc","t":"over"}` | jmorel, srenaud, drak, nlebrun, shaddad, lfontaine, jmasson, cferrand | 15 · Échanges entre le cabinet et le client lié (M18) et « Mon cabinet » | « Mon cabinet » (`mcOver`, module 15) | (c) maquette unique, gardé tel quel | 088 |
| 041 | À faire | `{"v":"mc","t":"todo"}` | jmorel, srenaud, nlebrun, shaddad, lfontaine, jmasson, cferrand | 15 · Échanges entre le cabinet et le client lié (M18) et « Mon cabinet » | « Mon cabinet » (`mcTodo`, module 15) | (c) maquette unique, gardé tel quel | 089 |
| 042 | Messages | `{"v":"mc","t":"msg"}` | jmorel, srenaud, nlebrun, shaddad, lfontaine, jmasson, cferrand | 15 · Échanges entre le cabinet et le client lié (M18) et « Mon cabinet » | « Mon cabinet » (`mcMsg`, module 15) | (c) maquette unique, gardé tel quel | 090 |
| 043 | Documents | `{"v":"mc","t":"docs"}` | jmorel, srenaud, nlebrun, shaddad, lfontaine, jmasson, cferrand | 15 · Échanges entre le cabinet et le client lié (M18) et « Mon cabinet » | « Mon cabinet » (`mcDocs`, module 15) | (c) maquette unique, gardé tel quel | 091 |
| 044 | Banque | `{"v":"mc","t":"banque"}` | jmorel, srenaud, nlebrun, shaddad, lfontaine, jmasson, cferrand | 10 · Charges, TVA de la société, crédit de TVA, banque de la société | discutable, voir D11 | (c) maquette unique, gardé tel quel | 092 |
| 045 | Comptabilité | `{"v":"mc","t":"compta"}` | jmorel, srenaud, nlebrun, shaddad, lfontaine, jmasson, cferrand | 16 · Production comptable du cabinet, première partie (M01 à M07) | comptabilité tenue par le cabinet, vue par le client (`mcCompta`, module 16) | (c) maquette unique, gardé tel quel | 093 |
| 046 | Déclarations | `{"v":"mc","t":"decl"}` | jmorel, srenaud, nlebrun, shaddad, lfontaine, jmasson, cferrand | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | discutable, voir D12 | (c) maquette unique, gardé tel quel | 094 |
| 047 | Paie | `{"v":"mc","t":"paie"}` | jmorel | 18 · Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine |  | (c) maquette unique, gardé tel quel | 095 |
| 048 | Juridique | `{"v":"mc","t":"jur"}` | jmorel, srenaud, nlebrun, shaddad, lfontaine, jmasson, cferrand | 18 · Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine |  | (c) maquette unique, gardé tel quel | 096 |
| 049 | Mission et honoraires | `{"v":"mc","t":"mission"}` | jmorel, srenaud, nlebrun, shaddad, lfontaine, jmasson, cferrand | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | discutable, voir D13 | (c) maquette unique, gardé tel quel | 097 |
| 050 | SAS Atelier Morel | `{"v":"mir"}` | jmorel, srenaud, nlebrun, shaddad, lfontaine, jmasson, cferrand | 15 · Échanges entre le cabinet et le client lié (M18) et « Mon cabinet » | « Le dossier vu par le cabinet », vue miroir (phase L70 du module 15) | (c) maquette unique, gardé tel quel | 098 |
| 051 | Liaison et partage | `{"v":"mc","t":"liaison"}` | jmorel, srenaud, drak, nlebrun, shaddad, lfontaine, jmasson, cferrand | 13 · Cabinets, équipe du cabinet et lien avec le client | lien avec le cabinet et partages (`mcLiaison`, module 13) | (c) maquette unique, gardé tel quel | 099 |
| 052 | Identité et paramètres fiscaux | `{"v":"soc","t":"id"}` | jmorel, srenaud, drak, nlebrun, shaddad, lfontaine, jmasson, cferrand | 1 · Socle : moteur, session, sociétés, établissements, comptes, autorisations | discutable, voir D14 | (c) maquette unique, gardé tel quel | 100 |
| 053 | Cabinet comptable | `{"v":"s","t":"cab"}` | nlebrun, shaddad, jmasson, cferrand | 13 · Cabinets, équipe du cabinet et lien avec le client | discutable, voir D15 | (c) maquette unique, gardé tel quel | 103 |
| 054 | Vérification de la société | `{"v":"s","t":"verif"}` | nlebrun, shaddad, lfontaine, jmasson, lrobin, cferrand, lferrand, avidal | 2 · Inscription, vérification, connexion et double authentification |  | (b) couvert par `V2-verification-attente` du module 2 (états `V3` à `V8`) | 104 |
| 055 | Paramètres fiscaux de la société | `{"v":"s","t":"fisc"}` | nlebrun, shaddad, lfontaine, jmasson, cferrand | 3 · Paramètres fiscaux, régime de TVA, taux par territoire, versions des règles |  | (c) maquette unique, gardé tel quel | 106 |
| 056 | Les caisses | `{"v":"s","t":"caisses"}` | nlebrun, shaddad, lfontaine, jmasson, lrobin, cferrand, lferrand, avidal | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures | caisses de tous les établissements (`pgSocCaisses`, LP-05, module 6) | (c) maquette unique, gardé tel quel | 107 |
| 057 | Télécharger les documents | `{"v":"s","t":"dl"}` | nlebrun, shaddad, lfontaine, jmasson, lrobin, cferrand, lferrand, avidal | 11 · Tableaux de bord, graphiques, téléchargements par période, comptabilité de la société | téléchargements par période et export comptable (module 11) | (c) maquette unique, gardé tel quel | 108 |
| 058 | Stock et occasions | `{"v":"fin","t":"stock"}` | nlebrun, shaddad, lfontaine, jmasson | 12 · Livre de police et objets d'occasion | discutable, voir D10 | (c) maquette unique, gardé tel quel | 109 |

### Espace cabinet (panneau `cabinet`) · 28 écrans

| N° | Titre affiché | Route | Accès | Partie | Pourquoi | État | = N° des 229 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 059 | Cabinet Exemple | `{"v":"c","t":"dash"}` | claire, paul, ines, sarah, marc | 13 · Cabinets, équipe du cabinet et lien avec le client | discutable, voir D24 | (d) à moderniser, écran de l'espace du cabinet (décision de l'éditeur du 10/12/2026, confirmée le 13/12/2026 ; C16.5 de l'étude de la partie 16) | 209 |
| 060 | Collaborateurs | `{"v":"c","t":"collab"}` | claire | 13 · Cabinets, équipe du cabinet et lien avec le client |  | (d) à moderniser, écran de l'espace du cabinet (décision de l'éditeur du 10/12/2026, confirmée le 13/12/2026 ; C16.5 de l'étude de la partie 16) | 210 |
| 061 | Vérification du cabinet | `{"v":"c","t":"verif"}` | claire, paul, ines, sarah, marc | 2 · Inscription, vérification, connexion et double authentification | discutable, voir D25 | (d) à moderniser, écran de l'espace du cabinet (décision de l'éditeur du 10/12/2026, confirmée le 13/12/2026 ; C16.5 de l'étude de la partie 16) | 211 |
| 062 | Identité du cabinet | `{"v":"c","t":"id"}` | claire | 13 · Cabinets, équipe du cabinet et lien avec le client | identité du cabinet, code 69.20Y ou 69.20Z (`pgIdentiteCab`, module 13) | (d) à moderniser, écran de l'espace du cabinet (décision de l'éditeur du 10/12/2026, confirmée le 13/12/2026 ; C16.5 de l'étude de la partie 16) | 212 |
| 063 | Clients | `{"v":"c","t":"clients"}` | claire, paul, ines, sarah, marc | 13 · Cabinets, équipe du cabinet et lien avec le client |  | (d) à moderniser, écran de l'espace du cabinet (décision de l'éditeur du 10/12/2026, confirmée le 13/12/2026 ; C16.5 de l'étude de la partie 16) | 213 |
| 064 | Télécharger les documents | `{"v":"c","t":"dl"}` | claire, paul, ines, marc | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | discutable, voir D26 | (d) à moderniser, écran de l'espace du cabinet (C14.5 de l'étude de la partie 14, 13/12/2026) | 214 |
| 065 | Journal d’audit | `{"v":"c","t":"audit"}` | claire | 13 · Cabinets, équipe du cabinet et lien avec le client | discutable, voir D27 | (d) à moderniser, écran de l'espace du cabinet (décision de l'éditeur du 10/12/2026, confirmée le 13/12/2026 ; C16.5 de l'étude de la partie 16) | 215 |
| 066 | Bonjour Claire | `{"v":"home"}` | claire, paul, ines | 13 · Cabinets, équipe du cabinet et lien avec le client | discutable, voir D16 | (d) à moderniser, écran de l'espace du cabinet (décision de l'éditeur du 10/12/2026, confirmée le 13/12/2026 ; C16.5 de l'étude de la partie 16) | 110 |
| 067 | À traiter | `{"v":"queue"}` | claire, paul, ines | 15 · Échanges entre le cabinet et le client lié (M18) et « Mon cabinet » | pièces et demandes à traiter avec les clients liés (`cabQueue`, module 15) | (d) à moderniser, écran de l'espace du cabinet (C15.3 de l'étude de la partie 15, 13/12/2026) | 216 |
| 068 | Échéancier | `{"v":"ech"}` | claire, paul, ines, sarah, marc | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | échéancier des déclarations (`cabEch`, module 17) | (d) à moderniser, écran de l'espace du cabinet (décision de l'éditeur du 10/12/2026, confirmée le 13/12/2026 ; C16.5 de l'étude de la partie 16) | 217 |
| 069 | Messagerie | `{"v":"msgs"}` | claire, paul, ines, sarah, marc | 15 · Échanges entre le cabinet et le client lié (M18) et « Mon cabinet » | messagerie avec les clients liés (`cabMsgs`, module 15) | (d) à moderniser, écran de l'espace du cabinet (C15.3 de l'étude de la partie 15, 13/12/2026) | 218 |
| 070 | SAS Atelier Morel | `{"v":"dos","d":"0427","t":"syn"}` | claire, paul, ines | 16 · Production comptable du cabinet, première partie (M01 à M07) | synthèse du dossier (`tSyn`, module 16) | (d) à moderniser, écran de l'espace du cabinet (décision de l'éditeur du 10/12/2026, confirmée le 13/12/2026 ; C16.5 de l'étude de la partie 16) | 111 |
| 071 | SARL Hôtel des Tilleuls | `{"v":"dos","d":"0512","t":"syn"}` | claire, paul, ines | 16 · Production comptable du cabinet, première partie (M01 à M07) | synthèse du dossier (`tSyn`, module 16) | (d) à moderniser, écran de l'espace du cabinet (décision de l'éditeur du 10/12/2026, confirmée le 13/12/2026 ; C16.5 de l'étude de la partie 16) | 123 |
| 072 | Dr A. K., médecin | `{"v":"dos","d":"0388","t":"syn"}` | claire, paul, ines | 16 · Production comptable du cabinet, première partie (M01 à M07) | synthèse du dossier (`tSyn`, module 16) | (d) à moderniser, écran de l'espace du cabinet (décision de l'éditeur du 10/12/2026, confirmée le 13/12/2026 ; C16.5 de l'étude de la partie 16) | 135 |
| 073 | SAS Lebrun Mobile | `{"v":"dos","d":"0633","t":"syn"}` | claire, paul, ines | 16 · Production comptable du cabinet, première partie (M01 à M07) | synthèse du dossier (`tSyn`, module 16) | (d) à moderniser, écran de l'espace du cabinet (décision de l'éditeur du 10/12/2026, confirmée le 13/12/2026 ; C16.5 de l'étude de la partie 16) | 142 |
| 074 | SAS Mobile Express | `{"v":"dos","d":"0641","t":"syn"}` | claire, paul, ines | 16 · Production comptable du cabinet, première partie (M01 à M07) | synthèse du dossier (`tSyn`, module 16) | (d) à moderniser, écran de l'espace du cabinet (décision de l'éditeur du 10/12/2026, confirmée le 13/12/2026 ; C16.5 de l'étude de la partie 16) | 156 |
| 075 | SARL Troc Multimédia | `{"v":"dos","d":"0655","t":"syn"}` | claire, paul, ines | 16 · Production comptable du cabinet, première partie (M01 à M07) | synthèse du dossier (`tSyn`, module 16) | (d) à moderniser, écran de l'espace du cabinet (décision de l'éditeur du 10/12/2026, confirmée le 13/12/2026 ; C16.5 de l'étude de la partie 16) | 170 |
| 076 | SAS Maison Ferrand | `{"v":"dos","d":"0702","t":"syn"}` | claire, paul, ines | 16 · Production comptable du cabinet, première partie (M01 à M07) | synthèse du dossier (`tSyn`, module 16) | (d) à moderniser, écran de l'espace du cabinet (décision de l'éditeur du 10/12/2026, confirmée le 13/12/2026 ; C16.5 de l'étude de la partie 16) | 184 |
| 077 | Équipe et droits | `{"v":"team"}` | claire, paul, ines, sarah, marc | 13 · Cabinets, équipe du cabinet et lien avec le client | se fond avec « Collaborateurs » dans « Membres et équipes » (module 13) | (d) à moderniser, écran de l'espace du cabinet (décision de l'éditeur du 10/12/2026, confirmée le 13/12/2026 ; C16.5 de l'étude de la partie 16) | 219 |
| 078 | Veille et mises à jour | `{"v":"params"}` | claire, paul, ines, sarah, marc | 3 · Paramètres fiscaux, régime de TVA, taux par territoire, versions des règles | versions des règles fiscales (`cabVeille`, module 3) | (d) à moderniser, écran de l'espace du cabinet (décision de l'éditeur du 10/12/2026, confirmée le 13/12/2026 ; C16.5 de l'étude de la partie 16) | 220 |
| 079 | Journal d’audit | `{"v":"audit"}` | claire, paul, ines | 16 · Production comptable du cabinet, première partie (M01 à M07) | discutable, voir D28 | (d) à moderniser, écran de l'espace du cabinet (décision de l'éditeur du 10/12/2026, confirmée le 13/12/2026 ; C16.5 de l'étude de la partie 16) | 221 |
| 080 | SAS Atelier Morel | `{"v":"dos","d":"0427","t":"paie"}` | sarah | 18 · Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine |  | (d) à moderniser, écran de l'espace du cabinet (décision de l'éditeur du 10/12/2026, confirmée le 13/12/2026 ; C16.5 de l'étude de la partie 16) | 222 |
| 081 | Juridique | `{"v":"jur"}` | marc | 18 · Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine | juridique du portefeuille (`cabJur`, module 18) | (d) à moderniser, écran de l'espace du cabinet (décision de l'éditeur du 10/12/2026, confirmée le 13/12/2026 ; C16.5 de l'étude de la partie 16) | 229 |
| 082 | SAS Atelier Morel | `{"v":"dos","d":"0427","t":"juridique"}` | marc | 18 · Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine |  | (d) à moderniser, écran de l'espace du cabinet (décision de l'éditeur du 10/12/2026, confirmée le 13/12/2026 ; C16.5 de l'étude de la partie 16) | 223 |
| 083 | SARL Hôtel des Tilleuls | `{"v":"dos","d":"0512","t":"juridique"}` | marc | 18 · Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine |  | (d) à moderniser, écran de l'espace du cabinet (décision de l'éditeur du 10/12/2026, confirmée le 13/12/2026 ; C16.5 de l'étude de la partie 16) | 224 |
| 084 | SAS Lebrun Mobile | `{"v":"dos","d":"0633","t":"juridique"}` | marc | 18 · Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine |  | (d) à moderniser, écran de l'espace du cabinet (décision de l'éditeur du 10/12/2026, confirmée le 13/12/2026 ; C16.5 de l'étude de la partie 16) | 225 |
| 085 | SAS Mobile Express | `{"v":"dos","d":"0641","t":"juridique"}` | marc | 18 · Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine |  | (d) à moderniser, écran de l'espace du cabinet (décision de l'éditeur du 10/12/2026, confirmée le 13/12/2026 ; C16.5 de l'étude de la partie 16) | 226 |
| 086 | SAS Maison Ferrand | `{"v":"dos","d":"0702","t":"juridique"}` | marc | 18 · Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine |  | (d) à moderniser, écran de l'espace du cabinet (décision de l'éditeur du 10/12/2026, confirmée le 13/12/2026 ; C16.5 de l'étude de la partie 16) | 228 |

## 3. Écrans par partie et par état

Les 229 écrans acceptés, puis, à droite, les 86 de la liste actuelle.

| Partie | (a) | (b) | (c) | Total des 229 | (a) des 86 | (b) des 86 | (c) des 86 | Total des 86 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 · Socle : moteur, session, sociétés, établissements, comptes, autorisations | 3 | 0 | 8 | 11 | 2 | 0 | 5 | 7 |
| 2 · Inscription, vérification, connexion et double authentification | 0 | 1 | 3 | 4 | 0 | 1 | 2 | 3 |
| 3 · Paramètres fiscaux, régime de TVA, taux par territoire, versions des règles | 0 | 0 | 2 | 2 | 0 | 0 | 2 | 2 |
| 4 · Catalogue : clients, fournisseurs de la société, services, VIES | 0 | 0 | 11 | 11 | 0 | 0 | 3 | 3 |
| 5 · Produits, achats et stock | 0 | 0 | 13 | 13 | 0 | 0 | 5 | 5 |
| 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures | 0 | 0 | 24 | 24 | 0 | 0 | 9 | 9 |
| 7 · Devis, envois, preuves d'opération, ventes hors de France | 0 | 0 | 8 | 8 | 0 | 0 | 3 | 3 |
| 8 · Activités des établissements : restauration, hébergement, chantiers, location | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 9 · Facture électronique et e-reporting (SUPER PDP) | 0 | 0 | 2 | 2 | 0 | 0 | 1 | 1 |
| 10 · Charges, TVA de la société, crédit de TVA, banque de la société | 0 | 0 | 8 | 8 | 0 | 0 | 7 | 7 |
| 11 · Tableaux de bord, graphiques, téléchargements par période, comptabilité de la société | 0 | 0 | 7 | 7 | 0 | 0 | 4 | 4 |
| 12 · Livre de police et objets d'occasion | 0 | 0 | 7 | 7 | 0 | 0 | 2 | 2 |
| 13 · Cabinets, équipe du cabinet et lien avec le client | 0 | 0 | 9 | 9 | 0 | 0 | 9 | 9 |
| 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | 0 | 0 | 26 | 26 | 0 | 0 | 1 | 1 |
| 15 · Échanges entre le cabinet et le client lié (M18) et « Mon cabinet » | 0 | 0 | 14 | 14 | 0 | 0 | 7 | 7 |
| 16 · Production comptable du cabinet, première partie (M01 à M07) | 0 | 0 | 41 | 41 | 0 | 0 | 9 | 9 |
| 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | 0 | 0 | 24 | 24 | 0 | 0 | 3 | 3 |
| 18 · Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine | 0 | 0 | 18 | 18 | 0 | 0 | 11 | 11 |
| 19 · Stock avancé : comptage, casse, catégories, unités, import, cession d'un établissement | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20 · Pièces jointes, contacts et coordonnées bancaires des fournisseurs | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 21 · Données personnelles, conservation et effacements | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 22 · API v1 et webhooks | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 23 · Intégrations externes et paiement en ligne | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 24 · Abonnements et facturation des sociétés par l'éditeur | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 25 · Administration de l'éditeur | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 26 · Écrans communs et finition | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **Total** | **3** | **1** | **225** | **229** | **2** | **1** | **83** | **86** |

- Parties sans aucun écran existant : 8, 19, 20, 21, 22, 23, 24, 25, 26. Leurs écrans sont tous à dessiner (listes « Écrans à créer » du plan).
- Partie 1 : seuls « Établissements » et « Équipe de l'établissement » sont redessinés. « Comptes », « Journal d'audit », « La société », « Coordonnées » et « Identité » restent en (c).
- Partie 2 : « Vérification de la société » est couverte par les images acceptées. Restent en (c) « Postes reconnus » (D3) et « Vérification du cabinet » (D25).

## 4. Images du module 2 sans écran correspondant dans `ECRANS.md`

Sur les 97 écrans de `en-cours/images-module-2/` (98 pages avec `index.html`), 7 couvrent un écran existant : `V2-verification-attente`, `V3-verification-valide`, `V4-verification-expire-bientot`, `V5-nouveau-courrier`, `V6-courrier-epuise`, `V7-depot-de-pieces`, `V8-piece-deposee` remplacent « Vérification de la société » (104 des 229, 054 des 86).

Les 90 autres n'ont aucun écran correspondant : ce sont des écrans nouveaux de la partie 2.

- Sept d'entre eux sont dessinés sur la route d'un écran existant, qu'ils ne remplacent pas. Le menu y marque cet écran comme actif :
  - `V1`, `S1`, `S2` et `T3` montrent le tableau de bord de la société (`{"v":"acc"}`, 075 des 229) dans un état propre (premières étapes, société suspendue, résiliée, propriété acceptée) ; le tableau de bord lui-même reste tel qu'il est accepté (partie 11).
  - `T8`, `T8-transmission-proposer-refus` et `T9` sont la page « Transmettre la propriété », ouverte depuis « Comptes » (`{"v":"soc","t":"roles"}`, 101 des 229), qui reste telle qu'elle est acceptée (partie 1).

| Écran | Ce que c'est (`LISEZMOI.md`) | Groupe | Espace | Sur la route d'un écran existant |
| --- | --- | --- | --- | --- |
| `A1-inscription-type` | Inscription · étape 1, le type de la société | Inscription · type de la société | page publique | – |
| `A1-inscription-type-choisi` | Inscription · étape 1, un type choisi | Inscription · type de la société | page publique | – |
| `A1-inscription-type-refus` | Inscription · étape 1, aucun type choisi | Inscription · type de la société | page publique | – |
| `A2-cabinet-code` | Inscription · cabinet dont le code n’est pas 69.20Y ou 69.20Z | Inscription · SIREN et ses refus | page publique | – |
| `A2-diffusion-partielle` | Inscription · entrepreneur individuel en diffusion partielle | Inscription · SIREN et ses refus | page publique | – |
| `A2-inscription-cabinet` | Inscription · étape 2, un cabinet d’expertise comptable | Inscription · SIREN et ses refus | page publique | – |
| `A2-inscription-siren` | Inscription · étape 2, le SIREN lu au répertoire | Inscription · SIREN et ses refus | page publique | – |
| `A2-repertoire-indisponible` | Inscription · répertoire Sirene indisponible | Inscription · SIREN et ses refus | page publique | – |
| `A2-siren-ferme` | Inscription · entreprise cessée au répertoire | Inscription · SIREN et ses refus | page publique | – |
| `A2-siren-inconnu` | Inscription · SIREN inconnu au répertoire | Inscription · SIREN et ses refus | page publique | – |
| `A2-siren-invalide` | Inscription · SIREN mal formé | Inscription · SIREN et ses refus | page publique | – |
| `A2-siren-pris` | Inscription · le SIREN est déjà pris | Inscription · SIREN et ses refus | page publique | – |
| `A3-inscription-adresse-exemple` | Inscription · étape 3, une adresse d’exemple | Inscription · le propriétaire et ses refus | page publique | – |
| `A3-inscription-champs-obligatoires` | Inscription · étape 3, champs obligatoires | Inscription · le propriétaire et ses refus | page publique | – |
| `A3-inscription-erreurs` | Inscription · étape 3, les refus de saisie | Inscription · le propriétaire et ses refus | page publique | – |
| `A3-inscription-proprietaire` | Inscription · étape 3, le propriétaire | Inscription · le propriétaire et ses refus | page publique | – |
| `A3-mot-de-passe-refus` | Inscription · mots de passe refusés par la règle | Inscription · le propriétaire et ses refus | page publique | – |
| `A4-inscription-envoyee` | Inscription · vérifiez vos e-mails | Inscription · vérifiez vos e-mails | page publique | – |
| `L1-lien-aucun-etablissement` | Le lien · étape 4, aucun établissement coché | Le lien d'inscription | page publique | – |
| `L1-lien-avertissement` | Le lien · étape 4, un avertissement du code d’activité | Le lien d'inscription | page publique | – |
| `L1-lien-code-refuse` | Le lien · étape 4, un code d’établissement refusé | Le lien d'inscription | page publique | – |
| `L1-lien-diffusion-partielle` | Le lien · étape 4, établissement en diffusion partielle | Le lien d'inscription | page publique | – |
| `L1-lien-etablissements` | Le lien · étape 4, les établissements | Le lien d'inscription | page publique | – |
| `L1-lien-nic-refuse` | Le lien · étape 4, un NIC saisi à la main est refusé | Le lien d'inscription | page publique | – |
| `L2-lien-vente` | Le lien · étape 5, « Je vends moi-même ici » | Le lien d'inscription | page publique | – |
| `L2-lien-vente-mot-de-passe` | Le lien · étape 5, mot de passe incorrect | Le lien d'inscription | page publique | – |
| `L3-lien-case-non-cochee` | Le lien · étape 6, la case « définitif » non cochée | Le lien d'inscription | page publique | – |
| `L3-lien-confirmation` | Le lien · étape 6, la confirmation | Le lien d'inscription | page publique | – |
| `L3-lien-trop-de-courriers` | Le lien · étape 6, trop de courriers depuis cette adresse | Le lien d'inscription | page publique | – |
| `L4-lien-invalide` | Le lien · expiré, déjà servi ou inconnu | Le lien d'inscription | page publique | – |
| `K1-code-saisie` | Le code du courrier · la saisie | Le code du courrier recommandé (page publique) | page publique | – |
| `K2-code-faux` | Le code du courrier · code faux, expiré ou inconnu | Le code du courrier recommandé (page publique) | page publique | – |
| `K3-code-trop-de-saisies` | Le code du courrier · trop de saisies | Le code du courrier recommandé (page publique) | page publique | – |
| `K4-code-mot-de-passe` | Le code du courrier · mot de passe de l’inscription | Le code du courrier recommandé (page publique) | page publique | – |
| `K5-code-validation-impossible` | Le code du courrier · validation impossible | Le code du courrier recommandé (page publique) | page publique | – |
| `K6-code-procedure-editeur` | Le code du courrier · courrier d’une procédure de l’éditeur | Le code du courrier recommandé (page publique) | page publique | – |
| `V1-premieres-etapes` | Après l’inscription · les premières étapes du propriétaire | Premières étapes du propriétaire | administration de la société | tableau de bord de la société (075) |
| `X1-inscription-close` | Connexion · inscription close | Inscription close | administration de la société | – |
| `C1-connexion` | Connexion | Connexion | page publique | – |
| `C1-connexion-proprietaire` | Connexion · le propriétaire avec son adresse e-mail | Connexion | page publique | – |
| `C2-connexion-erreur` | Connexion · identifiant ou mot de passe faux | Connexion | page publique | – |
| `C2-connexion-forme` | Connexion · identifiant mal formé | Connexion | page publique | – |
| `C3-connexion-attente` | Connexion · trop d’essais, une attente | Connexion | page publique | – |
| `C4-connexion-poste-non-reconnu` | Connexion · mot de passe encore égal à l’identifiant, poste non reconnu | Connexion | page publique | – |
| `C5-connexion-compte-ferme` | Connexion · compte suspendu ou retiré | Connexion | page publique | – |
| `D1-2fa-code` | Double authentification · le code de l’application | Double authentification | page publique | – |
| `D2-2fa-code-faux` | Double authentification · code refusé | Double authentification | page publique | – |
| `D3-2fa-secours` | Double authentification · un code de secours | Double authentification | page publique | – |
| `D4-2fa-appareil` | Double authentification · reconnaître cet appareil | Double authentification | page publique | – |
| `D5-2fa-obligatoire` | Double authentification · exigée pour un compte du cabinet | Double authentification | page publique | – |
| `M1-lien-attente` | Mot de passe oublié · une attente avant de redemander | Mot de passe | page publique | – |
| `M1-lien-envoye` | Mot de passe oublié · lien envoyé | Mot de passe | page publique | – |
| `M1-mot-de-passe-oublie` | Mot de passe oublié · la demande | Mot de passe | page publique | – |
| `M2-lien-invalide` | Mot de passe oublié · lien expiré ou déjà servi | Mot de passe | page publique | – |
| `M2-mot-de-passe-enregistre` | Mot de passe oublié · mot de passe enregistré | Mot de passe | page publique | – |
| `M2-nouveau-mot-de-passe` | Mot de passe oublié · choisir un nouveau mot de passe | Mot de passe | page publique | – |
| `M2-nouveau-mot-de-passe-refus` | Mot de passe oublié · mot de passe refusé | Mot de passe | page publique | – |
| `M3-expert-comptable-identifiant` | Mot de passe · l’identifiant de l’expert-comptable | Mot de passe | page publique | – |
| `M3-expert-comptable-lien` | Mot de passe · le lien de l’expert-comptable de la société | Mot de passe | page publique | – |
| `M4-mot-de-passe-refus` | Premier mot de passe · refus : l’identifiant | Mot de passe | administration de la société | – |
| `M4-premier-mot-de-passe` | Premier mot de passe · un membre doit choisir le sien | Mot de passe | administration de la société | – |
| `P1-profil-proprietaire` | Profil · le propriétaire | Profil | administration de la société | – |
| `P10-profil-expert-comptable` | Profil · l’expert-comptable déclaré | Profil | administration de la société | – |
| `P11-adresse-confirmee` | Profil · la nouvelle adresse est confirmée | Profil | page publique | – |
| `P11-adresse-connexion-requise` | Profil · le lien de la nouvelle adresse se suit connecté | Profil | page publique | – |
| `P12-adresse-expert-confirmee` | Profil · la nouvelle adresse professionnelle de l’expert-comptable est confirmée | Profil | page publique | – |
| `P2-profil-adresse-en-attente` | Profil · une nouvelle adresse attend sa confirmation | Profil | administration de la société | – |
| `P3-profil-adresse-lien-envoye` | Profil · le lien est parti | Profil | administration de la société | – |
| `P3-profil-changer-adresse` | Profil · changer d’adresse de connexion | Profil | administration de la société | – |
| `P3-profil-inscription-close` | Profil · l’inscription de la société est close | Profil | administration de la société | – |
| `P4-profil-mot-de-passe` | Profil · changer le mot de passe | Profil | administration de la société | – |
| `P5-profil-2fa-activer` | Profil · mettre en service la double authentification | Profil | administration de la société | – |
| `P6-profil-codes-de-secours` | Profil · les codes de secours | Profil | administration de la société | – |
| `P7-profil-2fa-en-service` | Profil · double authentification en service | Profil | administration de la société | – |
| `P8-profil-2fa-desactiver` | Profil · désactiver la double authentification | Profil | administration de la société | – |
| `P9-profil-membre` | Profil · un responsable qui n’a pas encore choisi son mot de passe | Profil | panneau d’un établissement | – |
| `S1-societe-suspendue` | Société suspendue · ce que voit le propriétaire | Société suspendue ou close | administration de la société | tableau de bord de la société (075) |
| `S2-societe-resiliee` | Société résiliée ou révoquée · ce que voit le propriétaire | Société suspendue ou close | administration de la société | tableau de bord de la société (075) |
| `T1-transmission-proposition` | Transmission · la proposition vue par le nouveau propriétaire | Transmission de la propriété | administration de la société | – |
| `T2-transmission-refus` | Transmission · refuser la proposition | Transmission de la propriété | administration de la société | – |
| `T3-transmission-acceptee` | Transmission · la propriété est acceptée | Transmission de la propriété | administration de la société | tableau de bord de la société (075) |
| `T4-transmission-expiree` | Transmission · lien expiré, annulé ou qui ne vous est pas destiné | Transmission de la propriété | administration de la société | – |
| `T5-transmission-adresse-changee` | Transmission · l’adresse a changé depuis la demande | Transmission de la propriété | administration de la société | – |
| `T5-transmission-adresse-prise` | Transmission · l’adresse ne peut pas devenir celle d’un propriétaire | Transmission de la propriété | administration de la société | – |
| `T5-transmission-mot-de-passe` | Transmission · mot de passe incorrect | Transmission de la propriété | administration de la société | – |
| `T6-transmission-mot-de-passe-identifiant` | Transmission · le mot de passe est encore l’identifiant | Transmission de la propriété | administration de la société | – |
| `T7-transmission-caisse-ouverte` | Transmission · une caisse personnelle du propriétaire est ouverte | Transmission de la propriété | administration de la société | – |
| `T8-transmission-proposer` | Transmission · le propriétaire propose | Transmission de la propriété | administration de la société | « Comptes » (101) |
| `T8-transmission-proposer-refus` | Transmission · les comptes qui ne peuvent pas la recevoir | Transmission de la propriété | administration de la société | « Comptes » (101) |
| `T9-transmission-en-attente` | Transmission · en attente, vue du propriétaire | Transmission de la propriété | administration de la société | « Comptes » (101) |

Par espace : administration de la société 29 ; page publique 60 ; panneau d’un établissement 1 ; total 90.

Les espaces sont ceux du `LISEZMOI.md` du module 2.

## 5. Écrans dont la partie est discutable

Chaque cas est tranché ; la raison tient en une ligne.

| Cas | Écrans (229) | Écrans (86) | Parties possibles | Partie retenue | Raison |
| --- | --- | --- | --- | --- | --- |
| D1 · Inventaire d’ouverture | 020, 059 | 018 | 5 ou 19 | 5 · Produits, achats et stock | Le module 5 crée l'écran (`pgInventaires`, `pgInventaire`) ; le module 19 n'y ajoute que l'onglet « Comptage ». |
| D2 · Coordonnées | 022, 060 | 020 | 1, 4 ou 26 (aucune liste du plan ne cite `pgCoord`) | 1 · Socle : moteur, session, sociétés, établissements, comptes, autorisations | Nom, SIRET, e-mail et téléphone de l'établissement : données du socle ; la fiche acceptée `A-modification` porte déjà l'e-mail et le téléphone, sans remplacer cet écran du panneau de l'établissement. |
| D3 · Postes reconnus | 024, 062 | 022 | 1 ou 2 | 2 · Inscription, vérification, connexion et double authentification | Le plan le laisse en lecture au module 1 et le branche au module 2 ; reconnaître un poste sert la connexion (`C4-connexion-poste-non-reconnu`, postes du profil `P1`). |
| D4 · Factures et devis (paramètres) | 025, 063 | 023 | 3 (plan, lecture des taux), 6 ou 7 | 7 · Devis, envois, preuves d'opération, ventes hors de France | Délai de paiement par défaut et devis de dépannage : réglages des documents de vente, rangés avec « Relances » (module 7) ; le module 3 n'y lit que les taux. |
| D5 · Prix de vente (paramètres) | 026, 064 | 024 | 3 ou 5 (le plan le cite aux deux) | 5 · Produits, achats et stock | Barème qui tire le prix de vente du prix d'achat (famille `bareme`) : produits et achats ; le module 3 n'y lit que les taux. |
| D6 · Relances (paramètres) | 027, 065 | 025 | 6 ou 7 (aucune liste du plan ne cite `pgParamRel`) | 7 · Devis, envois, preuves d'opération, ventes hors de France | Le module 7 porte « envois et relances » (phase L27) et le geste `relance.envoyer`. |
| D7 · Créer Devis | 066 | – | 7 ou 8 | 7 · Devis, envois, preuves d'opération, ventes hors de France | Formulaire du devis (`pgDevisForm`, module 7) ; le module 8 n'y ajoute que les mentions d'assurance des chantiers. |
| D8 · Créer Facture | 067 | – | 6, 7 ou 8 | 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures | Formulaire de la facture (`pgFactureForm`, module 6) ; les modules 7 (hors de France) et 8 (nuitée, taxe de séjour, chantiers) y ajoutent des champs. |
| D9 · Tableau de bord de la société (« Bonjour ») | 075 | 028 | 1 ou 11 | 11 · Tableaux de bord, graphiques, téléchargements par période, comptabilité de la société | Tableau de bord de la société, ses chiffres et graphiques (`pgSocDash`, `socDash`, module 11) ; le module 1 n'y branche que la liste des membres. |
| D10 · Stock et occasions de la société et ses quatre onglets | 076, 077, 078, 079, 109 | 058 | 5 (le plan y cite `pgStock`) ou 12 | 12 · Livre de police et objets d'occasion | Ses quatre onglets sont le registre des objets, le livre de police, le dépôt-vente et la TVA sur la marge : objets d'occasion. |
| D11 · Banque (« Mon cabinet ») | 092 | 044 | 10 ou 11 | 10 · Charges, TVA de la société, crédit de TVA, banque de la société | `mcBank` et `socBanque` sont rebranchés au module 10 ; le module 11 n'y ajoute que l'affectation comptable de chaque opération. |
| D12 · Déclarations (« Mon cabinet ») | 094 | 046 | 17 ou 18 (le plan cite `mcDecl` au 18) | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | Ce que le cabinet déclare pour le client (TVA, liasse, 2035) et quand : les déclarations sont l'objet du module 17. |
| D13 · Mission et honoraires (« Mon cabinet ») | 097 | 049 | 9, 17 ou 18 (le plan cite `mcMission` au 18) | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | Lettre de mission et honoraires (M17) : le module 17 porte les honoraires ; le module 9 n'y ajoute que la facture reçue. |
| D14 · Identité et paramètres fiscaux | 100 | 052 | 1 ou 3 (le plan cite l'écran 100 au module 3) | 1 · Socle : moteur, session, sociétés, établissements, comptes, autorisations | La route `soc/id` est « Identité » (`pgSocId`, module 1) ; les paramètres fiscaux ont leur écran (106, module 3). |
| D15 · Cabinet comptable | 103 | 053 | 13 ou 14 | 13 · Cabinets, équipe du cabinet et lien avec le client | Équipe du dossier et lien avec le cabinet (`pgSocCabinet`, écran 103, S128) ; le module 14 n'y ajoute que l'expert-comptable déclaré. |
| D16 · Bonjour Claire (accueil du cabinet) | 110 | 066 | 2, 13 ou 16 | 13 · Cabinets, équipe du cabinet et lien avec le client | Accueil de l'équipe du cabinet (`cabHome`, module 13) ; le module 2 n'y branche que les dossiers en mise en place (`cabHome2`). |
| D17 · Onglet « Fiche » d’un dossier | 112, 124, 136, 143, 157, 171, 185 | – | 13 ou 16 | 16 · Production comptable du cabinet, première partie (M01 à M07) | Fiche et paramétrage du dossier (M01, `pgFiche`) ; la fiche du client du module 13 est celle de la liste « Clients » (`pgFicheClient`). |
| D18 · Onglet « Pièces » d’un dossier | 113, 125, 144, 158, 172, 186 | – | 14, 15 ou 16 (le plan cite `tPieces` aux trois) | 16 · Production comptable du cabinet, première partie (M01 à M07) | Affectation des pièces (M03) ; la lecture (14) et les questions (15) n'en sont que des parties. |
| D19 · Onglet « Charges » d’un dossier | 114, 126, 146, 160, 174, 188 | – | 10 ou 14 | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | Charges du client lues par le cabinet (`pgChargesClient`, LP-30, module 14) ; la même page de la société est au module 10. |
| D20 · Onglet « TVA » d’un dossier | 118, 130, 150, 164, 178, 192 | – | 10, 14 ou 17 | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | Préparation et dépôt de la CA3 par le cabinet (`tTva`, module 17) ; l'écran reprend la page TVA de la société en mode cabinet. |
| D21 · Onglet « Mission » d’un dossier | 121, 133, 140, 154, 168, 182, 195 | – | 16 ou 17 (le plan cite `tMission` aux deux) | 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires) | Temps, honoraires et lettre de mission (M17) ; le module 16 n'y ajoute que le paramétrage. |
| D22 · Onglet « Échanges » d’un dossier | 122, 134, 141, 155, 169, 183, 196 | – | 15 ou 17 (le plan cite `tEch` au 17) | 15 · Échanges entre le cabinet et le client lié (M18) et « Mon cabinet » | Demandes au client et messages du dossier (M18, `tEch`) : le module 15 ; la mention du module 17 vise sans doute l'échéancier. |
| D23 · Onglet « Stock et occasions » d’un dossier et ses quatre sous-onglets | 151, 165, 179, 197, 198, 199, 200, 201, 202, 203, 204, 205, 206, 207, 208 | – | 5, 12 ou 14 | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | Lecture par le cabinet des registres d'occasion du client (LP-39), à côté de « Stock et chiffres » que crée le module 14. Retiré le 13/12/2026 (R14.3 et C14.4 de l'étude de la partie 14 ; règles installées au commit 9f3bb93d) : le comptable ne lit jamais le livre, le registre ni les dépôts ; aucun onglet « Stock et chiffres » ; la valeur et les quantités du stock vont dans « Ventes et achats » (R14.1) et l'état du stock à une date (N14.2), la TVA sur la marge dans N14.4. |
| D24 · Cabinet Exemple (tableau de bord du cabinet) | 209 | 059 | 13 ou 14 | 13 · Cabinets, équipe du cabinet et lien avec le client | Tableau de bord du cabinet (`pgDashCab`) : étapes et liens au module 13 ; le module 14 n'y ajoute que des chiffres lus (LP-38). |
| D25 · Vérification du cabinet | 211 | 061 | 2 ou 13 (le plan cite `pgVerifCab` au 13) | 2 · Inscription, vérification, connexion et double authentification | Même courrier, même code et même chronologie que `V2-verification-attente` ; seule la vérification à l'Ordre est propre au cabinet. |
| D26 · Télécharger les documents (cabinet) | 214 | 064 | 11 ou 14 | 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré | Téléchargements des clients liés (`pgTelechargerCab`, LP-28, module 14). |
| D27 · Journal d’audit du cabinet | 215 | 065 | 1 ou 13 (aucune liste du plan ne cite `pgAuditCab`) | 13 · Cabinets, équipe du cabinet et lien avec le client | Journal de la société du cabinet, dans son panneau ; il se dessine sur le modèle du journal de la société (102, module 1). |
| D28 · Journal d’audit des dossiers | 221 | 079 | 13 ou 16 (aucune liste du plan ne cite `cabAudit`) | 16 · Production comptable du cabinet, première partie (M01 à M07) | Actions sur les dossiers, par le cabinet et par le client : piste d'audit de la production comptable. |

## 6. Écrans cités deux fois, ou sans route

- **Sans route** : aucun. Les 229 et les 86 ont chacun une route, qui se lit comme du JSON (vérifié).
- **Deux fois la même ligne** (même route exacte) : aucune, ni dans les 229, ni dans les 86 (vérifié).
- **Même écran, même onglet, route différente** : la page « Stock et occasions » ouvre l'onglet « Registre des objets » quand la route ne le nomme pas (`pgStock` : `x` vaut `reg` par défaut). Ces paires montrent le même onglet :
  - 109 « Stock et occasions » (`{"v":"fin","t":"stock"}`) = 076 « Stock et occasions · Registre des objets » ;
  - 151 « Lebrun Mobile · Stock et occasions » (`{"v":"dos","d":"0633","t":"stock"}`) = 205 « Lebrun Mobile · Stock et occasions · Registre des objets » ;
  - 165 « Mobile Express · Stock et occasions » (`{"v":"dos","d":"0641","t":"stock"}`) = 197 « Mobile Express · Stock et occasions · Registre des objets » ;
  - 179 « Troc Multimédia · Stock et occasions » (`{"v":"dos","d":"0655","t":"stock"}`) = 201 « Troc Multimédia · Stock et occasions · Registre des objets ».
- **Même écran vu par plusieurs comptes** (même route, établissement mis à part) : chaque écran de l'établissement est cité une fois par établissement (MTR pour H. Perrin, VIN pour T. Girard, LYO pour M. Joseph). La liste actuelle n'en garde qu'un (route `LYN`).
  - « Tableau de bord » : 001 (MTR), 028 (VIN), 040 (LYO) ;
  - « Charges de l'établissement » : 002 (MTR), 041 (LYO) ;
  - « La société » : 003 (MTR), 029 (VIN), 042 (LYO) ;
  - « Caisse » : 004 (MTR), 030 (VIN), 043 (LYO) ;
  - « Clients » : 005 (MTR), 031 (VIN), 044 (LYO) ;
  - « Devis » : 006 (MTR), 032 (VIN), 045 (LYO) ;
  - « Factures » : 007 (MTR), 033 (VIN), 046 (LYO) ;
  - « Avoirs » : 008 (MTR), 034 (VIN), 047 (LYO) ;
  - « Paiements » : 009 (MTR), 035 (VIN), 048 (LYO) ;
  - « Les caisses » : 010 (MTR), 036 (VIN), 049 (LYO) ;
  - « Clôtures de caisse » : 011 (MTR), 050 (LYO) ;
  - « E-reporting » : 012 (MTR), 051 (LYO) ;
  - « Caisse sécurisée » : 013 (MTR), 052 (LYO) ;
  - « Télécharger les documents » : 014 (MTR), 053 (LYO) ;
  - « Produits » : 015 (MTR), 037 (VIN), 054 (LYO) ;
  - « Services » : 016 (MTR), 038 (VIN), 055 (LYO) ;
  - « Fournisseurs » : 017 (MTR), 056 (LYO) ;
  - « Factures d’achat » : 018 (MTR), 057 (LYO) ;
  - « Avoirs fournisseur » : 019 (MTR), 058 (LYO) ;
  - « Inventaire d’ouverture » : 020 (MTR), 059 (LYO) ;
  - « Livre de police » : 021 (MTR), 039 (VIN) ;
  - « Coordonnées » : 022 (MTR), 060 (LYO) ;
  - « Équipe de l'établissement » : 023 (MTR), 061 (LYO) ;
  - « Postes reconnus » : 024 (MTR), 062 (LYO) ;
  - « Factures et devis » : 025 (MTR), 063 (LYO) ;
  - « Prix de vente » : 026 (MTR), 064 (LYO) ;
  - « Relances » : 027 (MTR), 065 (LYO).
- **Même route, titre différent** :
  - 010 « Les caisses · établissement MTR », 036 « Ma caisse · établissement VIN », 049 « Les caisses · établissement LYO » ;
  - 101 « Comptes et rôles » des 229 est 029 « Comptes » des 86 (S138 : une seule page « Comptes »).
- **Même titre, routes différentes, dans les 229** (écrans distincts) :
  - « Clients » : 005 (`{"v":"m","g":"MTR","t":"clients"}`), 031 (`{"v":"m","g":"VIN","t":"clients"}`), 044 (`{"v":"m","g":"LYO","t":"clients"}`), 213 (`{"v":"c","t":"clients"}`) ;
  - « Journal d’audit » : 102 (`{"v":"soc","t":"audit"}`), 215 (`{"v":"c","t":"audit"}`), 221 (`{"v":"audit"}`) ;
  - « Juridique » : 096 (`{"v":"mc","t":"jur"}`), 229 (`{"v":"jur"}`) ;
  - « Les caisses » : 010 (`{"v":"m","g":"MTR","t":"releves"}`), 049 (`{"v":"m","g":"LYO","t":"releves"}`), 107 (`{"v":"s","t":"caisses"}`) ;
  - « Télécharger les documents » : 014 (`{"v":"m","g":"MTR","t":"dl"}`), 053 (`{"v":"m","g":"LYO","t":"dl"}`), 108 (`{"v":"s","t":"dl"}`), 214 (`{"v":"c","t":"dl"}`).
- **Même titre, routes différentes, dans les 86** (écrans distincts ; un dossier du cabinet y prend le nom de la société cliente, quel que soit l'onglet) :
  - « Clients » : 003 (`{"v":"m","g":"LYN","t":"clients"}`), 063 (`{"v":"c","t":"clients"}`) ;
  - « Journal d’audit » : 031 (`{"v":"soc","t":"audit"}`), 065 (`{"v":"c","t":"audit"}`), 079 (`{"v":"audit"}`) ;
  - « Juridique » : 048 (`{"v":"mc","t":"jur"}`), 081 (`{"v":"jur"}`) ;
  - « Les caisses » : 008 (`{"v":"m","g":"LYN","t":"releves"}`), 056 (`{"v":"s","t":"caisses"}`) ;
  - « SARL Hôtel des Tilleuls » : 071 (`{"v":"dos","d":"0512","t":"syn"}`), 083 (`{"v":"dos","d":"0512","t":"juridique"}`) ;
  - « SAS Atelier Morel » : 050 (`{"v":"mir"}`), 070 (`{"v":"dos","d":"0427","t":"syn"}`), 080 (`{"v":"dos","d":"0427","t":"paie"}`), 082 (`{"v":"dos","d":"0427","t":"juridique"}`) ;
  - « SAS Lebrun Mobile » : 073 (`{"v":"dos","d":"0633","t":"syn"}`), 084 (`{"v":"dos","d":"0633","t":"juridique"}`) ;
  - « SAS Maison Ferrand » : 076 (`{"v":"dos","d":"0702","t":"syn"}`), 086 (`{"v":"dos","d":"0702","t":"juridique"}`) ;
  - « SAS Mobile Express » : 074 (`{"v":"dos","d":"0641","t":"syn"}`), 085 (`{"v":"dos","d":"0641","t":"juridique"}`) ;
  - « Télécharger les documents » : 012 (`{"v":"m","g":"LYN","t":"dl"}`), 057 (`{"v":"s","t":"dl"}`), 064 (`{"v":"c","t":"dl"}`).
- **Deux écrans du même nom mais distincts, à ne pas fondre** : le cabinet a deux journaux d'audit (215, celui de sa société, réservé au propriétaire ; 221, les actions sur les dossiers). Le plan fond en revanche 210 « Collaborateurs » et 219 « Équipe et droits » en « Membres et équipes » (module 13).

## 7. Écrans des 229 absents de la liste actuelle

- Formulaires de l'établissement (`x: "new"`) : 9 (066, 067, 068, 069, 070, 071, 072, 073, 074).
- Onglets de « Stock et occasions » de la société : 4 (076, 077, 078, 079).
- Autres onglets d'un dossier du cabinet (hors « Synthèse », « Paie », « Juridique ») : 76 (112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 136, 137, 138, 139, 140, 141, 143, 144, 145, 146, 147, 148, 149, 150, 152, 153, 154, 155, 157, 158, 159, 160, 161, 162, 163, 164, 166, 167, 168, 169, 171, 172, 173, 174, 175, 176, 177, 178, 180, 181, 182, 183, 185, 186, 187, 188, 189, 190, 191, 192, 193, 194, 195, 196).
- Onglets « Stock et occasions » d'un dossier du cabinet : 15 (151, 165, 179, 197, 198, 199, 200, 201, 202, 203, 204, 205, 206, 207, 208).
- Juridique d'un dossier : 1 (227).
- Total : 105. Ils restent des écrans acceptés, gardés tels quels dans leur partie comme les autres.
- 227 « Troc Multimédia · Juridique » manque à la liste actuelle, qui a le « Juridique » des cinq autres dossiers (082 à 086).

