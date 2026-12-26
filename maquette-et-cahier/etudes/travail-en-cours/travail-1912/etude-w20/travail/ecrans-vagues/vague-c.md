# Vague C : l'espace comptable et les pages de son client

Rien n'est dessiné ici : `vague-c-table.tsv` dit quoi faire, page par page ; ce fichier dit les menus, les lots et l'ordre. Les règles priment. Page vivante, variante à corriger, variante figée : définitions de `vague-b.md` ; les pages `depart-*`, les figées et la maquette unique ne se touchent pas. La table se refait et se contrôle par `vague-c-outils/generer_vague_c.py` (données : `lignes_a.py`, `lignes_b.py`).

## Nombres

| Lot | Objet | Corriger | Index | Variantes à corriger | Figées | Nouvelles | Retirer |
|---|---|---|---|---|---|---|---|
| WCa | Modèles : menus de référence, accueil, « Dossiers », « Mon expert-comptable », « Échanges » | 12 | 0 | 1 | 3 | 0 | 1 |
| WCb | Établissement et société du cabinet | 14 | 0 | 0 | 1 | 4 | 6 |
| WCc | Accueil et « À faire » du cabinet | 19 | 0 | 11 | 0 | 0 | 16 |
| WCd | Dossiers, « Invitations et demandes » | 13 | 0 | 2 | 0 | 0 | 9 |
| WCe | Naissance d'un dossier, équipe, foyer fiscal, lien terminé, refus | 23 | 0 | 0 | 0 | 2 | 56 |
| WCf | Fiche, synthèse, dossier BNC, menus d'un membre | 20 | 0 | 0 | 0 | 0 | 9 |
| WCg | Expert-comptable déclaré ; TVA, banque et échéancier des deux comptables | 17 | 0 | 4 | 1 | 6 | 107 |
| WCh | Honoraires, temps, lettre de mission | 14 | 0 | 6 | 1 | 3 | 4 |
| WCi | Abonnement et départ du cabinet, inscription, conditions | 15 | 0 | 1 | 2 | 4 | 6 |
| WCj | Vérification du cabinet | 24 | 0 | 4 | 0 | 0 | 0 |
| WCk | « Mon expert-comptable » | 22 | 0 | 0 | 5 | 2 | 18 |
| WCl | « Échanges », TVA, tenue, paie et juridique de la société | 25 | 0 | 1 | 5 | 0 | 63 |
| WCm | Index des modules 03 à 19 | 0 | 13 | 0 | 0 | 0 | 0 |
| WCn | Index des modules 1c, 2 à 2d, 20 à 26b | 0 | 13 | 0 | 0 | 0 | 0 |
| Total | | 218 | 26 | 30 | 18 | 21 | 295 |

Les 169 pages de la vague C : 132 à corriger, 29 à retirer, 8 sans dessin. Aucun fichier n'est dans deux lots ; un lot compte de 12 à 25 dessins (corriger, index, nouvelles), les retraits revenant au coordinateur. Six index de la vague B et deux de ses pages se reprennent : `images-module-1d/images-module-24-E24.9-conditions-changent-prix.html` (WCi) et `images-module-24/N24.14-mon-cabinet-sarl-boulangerie-quais-avec-lien-ne.html` (WCk).

Sans dessin, la passe suffit : `R17.5-echeancier-dates-2028`, `F26.22-R17.5-echeancier-chef`, `N13.1-fiche-membre-qualite-radiee`, `F26.22-N13.1-fiche-d-un-membre`, `F26.22-N13.3-retirer-un-membre` (0388 est lié, ses lignes restent). Les 3 pages « mission non prévue » (`R18.1-onglets-sans-mission-*`) et celles du propriétaire (`R18.1-onglets-proprietaire-*`) restent telles quelles. Rien à faire : `F3.7-la-societe-type-de-societe` (page d'une « Entreprise »), `SP6` et `SP8` (site public, refait à part).

## Menus cibles

Entre crochets, le groupe. Le pied est partout « Règles fiscales 2027.4 » et « Veille et mises à jour ». Aucun menu n'a « Nouveau dossier », « Cabinet comptable », « Mon cabinet », « À traiter » ni « API et webhooks ».

- **Propriétaire du cabinet** (REF-11), en-tête « Espace comptable » : Accueil · Dossiers · Invitations et demandes · Portefeuille · Juridique · Échéancier · Messagerie · [Dossiers] 0427, 0512, 0388, 0633, 0641, 0655, 0702, 0731 · [Cabinet] Membres et équipes · Identité du cabinet · Méthodes du cabinet · Vérification · Télécharger les documents · Honoraires à facturer · Mon temps · Journal des dossiers · Journal d'audit · Données personnelles · Abonnement · Assistance de PILIQI. « Inviter un client » est le bouton de « Dossiers » et d'« Invitations et demandes ».
- **Membre du cabinet** (REF-12), même en-tête : le même menu sans Invitations et demandes, Méthodes du cabinet, Journal d'audit, Données personnelles, Abonnement ni Assistance de PILIQI ; [Mes dossiers] ne liste que les dossiers où il a un rôle ; « Membres et équipes » et « Identité du cabinet » en lecture.
- **Expert-comptable déclaré** (REF-5), même en-tête : Accueil · Membres et équipes · Échéancier · Messagerie · Télécharger les documents (si sa déclaration l'accorde) · [Mon dossier] SARL Troc Multimédia. Ses membres ont le même menu, « Membres et équipes » en lecture.
- **Établissement du cabinet** (REF-13) : Tableau de bord · La société · [Ventes] Clients, Factures, Avoirs, Paiements, Clôtures, E-reporting, Registre sécurisé, Télécharger les documents · [Catalogue] Services · [Achats] Factures d'achat · [Paramètres] Coordonnées, Équipe de l'établissement, Réglages des factures, Relances, Données personnelles, Paiement en ligne. Un membre qui a « Facturer » : Tableau de bord, Clients, Factures, Avoirs, Paiements, Services.
- **Espace de la société du cabinet** (REF-14) : Tableau de bord · Comptes · Établissements · Paramètres fiscaux · Ventes · Recettes · Charges · TVA · Facture électronique · Télécharger les documents · [Finances] Banque, Trésorerie, Impôts et taxes, Rémunérations, Associés et dividendes · [Comptabilité] Tenue de l'exercice, Écritures, Grand livre, Balance, Lettrage, Immobilisations, Contrôles, Clôture de l'exercice, Fichier des écritures · Intégrations.
- **Propriétaire d'une société avec « Votre comptable »** (REF-1) : Tableau de bord · Mon expert-comptable · Échanges · Comptes · Vérification · Identité · Établissements · Paramètres fiscaux · Les caisses · Ventes · Recettes · Achats et dépenses · Fournisseurs · Stock et occasions · Charges · TVA · Facture électronique · Télécharger les documents · Journal d'audit · [Finances] et [Comptabilité] comme REF-14 · Données personnelles · Intégrations · Abonnement · Assistance de PILIQI. L'administrateur de tous les établissements (REF-3) lit « Mon expert-comptable » et « Échanges ».

### Onglets d'un dossier

| Qui | Onglets |
|---|---|
| Propriétaire, signataire | Synthèse · Fiche · Pièces · Ventes et achats · Charges · Banque · Écritures · Comptes · TVA · Contrôles · Paie et DSN · Juridique · Conseil et IS · Mission · Échanges |
| Chef de mission, collaborateur comptable, assistant | les mêmes, sans Paie et DSN ni Juridique ; dans « Mission », le collaborateur et l'assistant ne lisent que leur temps |
| Gestionnaire de paie | Synthèse · Fiche · Paie et DSN · Échanges |
| Juriste | Synthèse · Fiche · Juridique · Échanges |
| Consultation | Synthèse · Fiche · Ventes et achats · Charges |
| Expert-comptable déclaré | ceux du propriétaire, sans Mission ; « Fiche » en lecture ; ses membres : ceux de leur rôle ci-dessus, sans Mission |
| Dossier au lien terminé | Fiche · Contrôles · Mission · Échanges, en lecture |

La barre suit le rôle écrit sur la page. Un dossier à la déclaration contrôlée (BNC) garde sa barre propre, avec « Recettes et dépenses » et « Déclaration », sans « Paie et DSN », « Juridique » ni « Conseil et IS » (`missions-du-cabinet.md:15`).

## L'expert-comptable déclaré

Ses 116 pages, dessinées avec la coquille de la société : 106 se retirent, l'écran du dossier du cabinet servant aux deux (cible écrite dans la table). Dix se corrigent :

- propres à lui, cinq : menu (REF-5), « Accueil », « Fiche », profil, mise en service de la double authentification ;
- communes aux deux comptables, cinq, à dessiner dans la coquille du dossier du cabinet : crédit de TVA de départ à vérifier, fenêtre qui le corrige, réglages juridiques, contre-passation d'une affectation, liste « Justificatifs » d'« Échanges ».

Huit écrans naissent avec son équipe (WC14 à WC21), dont un seul exemple d'un membre : les autres suivent les boutons du rôle. « Nouveau membre » et la fiche sont ceux d'un cabinet, avec le rôle du dossier en plus (`equipe-du-cabinet.md:79`).

Sur aucun de ses écrans : lettre de mission, honoraires, qualité ou signataire qui bloque, onglet « Mission » (`equipe-du-cabinet.md:81`). Il note une CA3 par `R17.1-tva-noter-le-depot`, sans « Télétransmettre ».

« Mon expert-comptable » et « Échanges », vues par la société, gardent leur place : WCk et WCl n'y corrigent que les titres, les mots, ce que la société ne doit pas lire et la gestion du comptable et de ses membres.

## Passe par programme (coordinateur, avant les lots)

Sur chaque page vivante et variante à corriger, hors pages à retirer. Entre parenthèses : pages vivantes + variantes. Aucune n'est comptée dans les écrans à dessiner.

1. En-tête : `<span class="bctx">` « Espace du cabinet » (661 + 42) et « Expert-comptable déclaré » (7 + 3) → « Espace comptable ».
2. Menu du cabinet : « Nouveau dossier » (283 + 32) → « Invitations et demandes » chez le propriétaire, ôté chez un membre ; lien 0719 ôté (287 + 32), sauf sur les cinq pages 0719 du lot WCe et `R17.1-tva-noter-le-depot` ; pastille du 0388 « Non relié » → « Lié » (568 + 42) ; « Espace relié depuis le » → « Lié depuis le » (653 + 42 pages portent « Espace relié »).
3. Menu de la société : « Cabinet comptable » (1 015 + 21) → « Mon expert-comptable », puis « Échanges », chez le propriétaire et l'administrateur de tous les établissements d'une société qui a « Votre comptable » ; ôté partout ailleurs, société du cabinet comprise ; groupe « Mon cabinet » ôté (553 + 29 pages portent ces mots) ; entrée « API et webhooks » ôtée (49 + 6).
4. « Tenue par mon cabinet » (252) → « Tenue par mon expert-comptable » ; « Vous tenez la comptabilité dans votre dossier ; le FEC que vous remettez devient celui de la société. » (243) → « Vous tenez la comptabilité de la société, dans son propre grand livre. »
5. « Déposée le … · copiée dans la société » (18) → « Déposée le … ».
6. « le client les retrouve dans « Mon cabinet » » → « dans « Échanges » » (8) ; « Bulletins, DSN et variables du mois sont dans « Mon cabinet › Paie ». » (7) → « Bulletins et DSN sont dans « Rémunérations », les variables du mois dans « Échanges ». » ; « sont sous « Mon cabinet › Paie » » (3) → « sont dans « Rémunérations » » ; « Ouvrir « Mon cabinet » » (3) → « Ouvrir « Échanges » ».
7. « ; ceux d'un dossier non lié se saisissent » ôté (5) ; « Avant cela, il crée et travaille ses dossiers non liés. » (17) et « En attendant, vous créez et travaillez vos dossiers non liés. » (10) → les phrases du lot WCj.
8. Pages N11.12 du FEC (5) : la phrase sur le cabinet lié et le déclaré → « Votre expert-comptable, cabinet lié ou déclaré, le produit depuis le dossier de la société, dans l'espace comptable. »
9. Onglets d'un dossier : « Comptabilité » (38, dont 33 hors des lots) → « Écritures » et « Comptes » ; barre du rôle écrit sur la page quand un membre la regarde.

« Mon cabinet » reste ensuite sur une dizaine de pages isolées : le programme les liste, le coordinateur les relit.

## Écrans nouveaux

Vingt et un, dans `images-module-1d/` ; contenu exact et page de départ dans la table :

| Écran | Contenu | Lot |
|---|---|---|
| WC1 | Établissement du cabinet vu par un membre qui a « Facturer » | WCb |
| WC2 | « Équipe de l'établissement » du cabinet, case « Facturer » | WCb |
| WC3 | « Nouveau client » › « Depuis un dossier » | WCb |
| WC4 | Facture refusée : client sans lien | WCb |
| WC5 | Noter le refus de la mission | WCe |
| WC6 | Foyer fiscal : changer le dossier de rattachement | WCe |
| WC7 | « Ajouter des honoraires » | WCh |
| WC8 | « Rentabilité » | WCh |
| WC9 | Répartir une provision non imputée | WCh |
| WC10 | E-mail du départ du cabinet aux clients | WCi |
| WC11 | Quatre avis du départ dans l'« À faire » du client | WCi |
| WC12 | Date du départ aux cinq endroits où un lien naîtrait | WCi |
| WC13 | Réactivation refusée, départ non terminé | WCi |
| WC14 | Déclaré : « Membres et équipes » | WCg |
| WC15 | Déclaré : « Nouveau membre » | WCg |
| WC16 | Déclaré : fiche d'un membre et ses gestes | WCg |
| WC17 | Déclaré : refus au-delà du nombre ouvert, « Demander un compte » | WCg |
| WC18 | Déclaré : demande envoyée | WCg |
| WC19 | Société : ligne « Membres de votre cabinet comptable » dans « Changer vos fonctions et vos options » | WCk |
| WC20 | Société : « À faire » de la demande, « Ajouter un compte » et « Refuser » | WCk |
| WC21 | Déclaré : dossier vu par un membre, exemple unique | WCg |

Leur vignette va dans l'index du module 26 (WC1 à WC4), 13 (WC5), 18 (WC6), 17 (WC7 à WC9), 24 (WC10 à WC13, WC19, WC20) et 13 (WC14 à WC18, WC21).

Les autres images attendues par `nouveau-piliqi.md:43` viennent d'une page corrigée : invitation, liste, acceptation, page de l'invitation, refus (WCd) ; dossier né d'un lien, lien terminé, barre selon le rôle, refus d'un onglet (WCe) ; « À faire » à deux choix, rappel, provision (WCc) ; crédits masqués (WCf) ; ancienne lettre papier (WCh) ; « Quitter PILIQI » (WCi) ; « Effacer maintenant » (WCj).

## Données communes

0388 (Dr A. K.) est lié depuis le 03/12/2027 : huit dossiers au menu, sept liés, un au lien terminé (0731). Sur les pages d'« Invitations et demandes » qui montrent sa demande ouverte ou refusée, 0388 n'est ni au menu ni dans une liste. 0719 n'existe que sur les pages de sa mise en place, « Lié depuis le 03/12/2027 ».

## Ordre du dessin

1. La passe, puis WCa, accepté avant la suite : ses pages sont les modèles.
2. En parallèle, chaîne par chaîne : WCc, WCd, WCj ; WCe, WCf, WCg ; WCb, WCh, WCi ; WCk, WCl. WC12 part de l'invitation (WCd) : WCi après WCd.
3. Retraits par le coordinateur, une fois l'écran cible fait : la page et ses variantes à corriger vont dans `retires/vague-c/`, le lien de la maquette cliquable passe à la cible écrite dans la table. Aucune page dessinée ne pointe vers une page retirée.
4. WCm et WCn en dernier.

Hors vague C : les pages « API et webhooks » de la société et d'un établissement (module 22) restent à retirer, aucun écran n'en existant (`api-et-webhooks.md:16`).

## Différences avec `consignes-vague-b.md`

- Aucune ligne « Changé » ni étiquette « Ajout », « Nouveau », « Retiré » : la bande décrit l'écran tel qu'il est et cite sa règle (`fichier.md`, ligne) ; la porte vérifie la citation, plus le nombre de lignes « Changé ».
- Ni prix de carte ni calcul nouveau : seule la commission, 0,22 € TTC.
- Pour les écrans des deux comptables, le modèle est `/tmp/claude-0/s/776445562285/scratchpad/espace-comptable/vues.js` ; « Fiche » reste dans la barre du déclaré.
- Lots, table et captures portent les noms WCa à WCn.

## Points à trancher par l'éditeur

Un seul, qui ne bloque pas le dessin : Dr A. K. (0388) est lié dans toute la maquette (recommandé, appliqué), ou se retire de la maquette.
