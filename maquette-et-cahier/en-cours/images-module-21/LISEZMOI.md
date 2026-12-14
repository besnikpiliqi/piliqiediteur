# Partie 21 · données personnelles, conservation et effacements

Images (pas de code) des écrans de la partie 21 de la maquette de PILIQI : les demandes des personnes (page « Données personnelles », « Noter une demande », fiche d'une demande, PDF de la réponse), le registre des traitements, la conservation et l'effacement d'un exercice clos depuis dix ans, les violations signalées, le départ d'une société et son attestation, le contrat de sous-traitance et la liste des sous-traitants de PILIQI, les pièces d'un salarié, la limitation d'une fiche client et ses états, et les e-mails au propriétaire. Ouvrir `index.html` : 92 pages, chacune en clair et en sombre, à 1 280 px et à 390 px (368 images WebP sans perte, facteur 2, aucune de plus de 16 383 px de haut), plus 70 images « Tel qu'il est » (clair seulement, 1 280 et 390 px). Chaque page existe aussi en HTML autonome (`<nom>.html`), sans script ni appel extérieur. Rien n'est commité ni poussé ; seuls ce dossier et `dessin-p21/` ont été écrits ; les pages des parties précédentes sont lues, jamais modifiées.

Les règles installées dans `.claude/rules/` (commit f4cfcdd2) priment sur l'étude `partie-21.md` ; chaque ligne « Ajout », « Changé » ou « Retiré » de la bande dit sa règle (fichier et ligne, lus dans le texte installé au moment de la fabrication : si un fichier de règles change ensuite, les numéros de ligne se refont par `outils/build21.py`) ou son défaut.

## Les groupes

| Groupe | Pages |
|---|---|
| Ajouts aux écrans existants (E21.1 à E21.6), liseré « Ajout » | 17 |
| Corrections proposées (F21.1 et F21.2 ensemble, F21.3), cadre « Correction proposée » | 7 |
| Écrans modernisés (R21.1, R21.2), marque « Modernisé » | 3 |
| Écrans nouveaux (N21.1 à N21.11, e-mails EM21.1 à EM21.4), marque « Nouvel écran » | 65 |

Aucune page « Question ouverte » : les six questions Q21.1 à Q21.6 appliquent la recommandation (a) partout, et la bande le dit « Q21.n, recommandation appliquée (a) · ».

## Notes qui valent pour toutes les pages (dites ici une seule fois)

- D1 à D9 et Q21.3 à Q21.6 : décisions de droit de l'étude, à numéroter dans `cahier/4` (renvoi : R340 à R352). D1 : les demandes des personnes, un registre de la société, une échéance (réception plus un mois, au même quantième ou au dernier jour du mois), une réponse écrite que la société envoie elle-même ; D2 : ce que fait chaque droit (export, rectification, anonymisation, limitation) ; D3 : une demande reçue par l'éditeur, transmise à la seule société désignée ; D4 : le contrat de sous-traitance et la liste publique des sous-traitants (Scaleway SAS à Paris pour l'hébergement et les sauvegardes ; le prestataire d'e-mail et le partenaire de la CA3 restent « à choisir ») ; D5 : le registre prérempli des traitements ; D6 : la violation, avis à la société dans les 24 heures ; D7 : numéro de sécurité sociale jamais lu, aucune copie de pièce d'identité, mineurs et patients ; D8 : la liste fermée des effacements reçoit les durées de la partie 21 ; D9 : le départ d'une société, états, instruction, attestation. Q21.3 a : l'administrateur d'une sélection d'établissements qui a « Paie » lit « Rémunérations » filtrée sur ses établissements employeurs, mais ni « Mon cabinet » ni les échanges « Paie ». Q21.4 a : les documents d'un exercice s'effacent au bout de dix ans, sur l'accord du propriétaire. Q21.5 a : une vente exonérée pour des soins ne porte jamais la fiche d'un client particulier. Q21.6 a : l'éditeur désigne un délégué à la protection des données.
- Q21.1 et Q21.2 : option a appliquée dans les pages (la liste des demandes se tient dans la page « Données personnelles » ; une anonymisation attend le règlement d'une facture due, d'un devis sans réponse ou la clôture d'un brouillon).
- Méthode : chaque page part d'une page déjà publiée (« hôte ») ou d'un écran figé de la maquette vivante, lu puis complété ; la bande d'annotation d'origine est remplacée par la nôtre ; les liserés « Ajout » ou « Correction proposée » des parties précédentes sont neutralisés, pour que seul ce que la partie 21 ajoute ou corrige soit encadré. L'hôte, sans aucun changement, est l'image « Tel qu'il est » (`depart-<page>-clair-<1280|390>.webp`, avec `depart-<page>.html`). Les pages « Nouvel écran » qui n'ont pas d'écran existant derrière elles (PDF, e-mails, pages publiques, états de « Données personnelles ») n'ont pas de « Tel qu'il est ». Les écrans de la maquette unique de la société et des établissements sont gardés tels quels ; seuls les ajouts exigés par une règle sont dessinés, en liseré ; l'espace du cabinet est modernisé.
- Le livre de police des écrans 198, 202 et 206 : à 390 px, l'écran 077 dépasse 16 383 px de haut ; l'hôte et son « Tel qu'il est » y sont tronqués à 1 700 px de contenu (classe `p21-tronque`), la correction reste lisible.
- Aucun écran d'un établissement ne nomme un autre établissement ni une autre société ; une demande, un export, un avis et une attestation ne se désignent que par leur uuid, jamais par un `id` ; « Demande introuvable dans la société. » répond à un uuid inconnu ou d'ailleurs ; le responsable d'un établissement ne voit que les demandes nées d'une fiche de son établissement ; ni le vendeur, ni le cabinet lié, ni l'expert-comptable déclaré ne voient jamais une demande.
- Données fictives, ancrées au vendredi 03/12/2027 : SAS Mobile Express (S. Haddad propriétaire, H. Perrin responsable de Montreuil), Troc Multimédia (J. Masson, société résiliée de N21.8), cabinet Exemple (Claire D., Sarah V.) ; personnes (Camille Roux, Mathieu Lambert, Julien Faure, Nadia Benhamou, Élodie Marchand, Thibault Renard), adresses e-mail en `.example`, dates, échéances et numéros de facture inventés ; aucun nom de prestataire d'e-mail, de partenaire de la CA3, de délégué ni d'éditeur n'est inventé : ils restent entre crochets.
- États illustratifs, qui n'existent pas dans la maquette actuelle (la bande le dit en « Données fixes ») : C. Lemoine, administrateur d'une sélection d'établissements, Karim Aubert (entrepreneur individuel), Sofia K., Hélène Garnier, « Créer Facture » d'un établissement de soins, une fiche à l'utilisation limitée, une facture due derrière la fenêtre « Anonymiser », l'exercice 2016 (clos depuis dix ans au 03/12/2027).
- Textes écrits par Claude, à relire : le bandeau « Société suspendue : lecture seule… » ; « Cette page n'est pas ouverte à votre compte. » ; le message préparé de « Prévenir mon cabinet » ; « Mon cabinet reste fermé à votre compte… » ; la phrase de « Limiter l'utilisation » et le texte « Utilisation limitée » ; la colonne « Pour quoi » et « Base » des quatre durées de N10 ; la case de confirmation d'une fiche d'entrepreneur individuel ; le bandeau de prolongation ; le bandeau d'échéance passée ; les paragraphes des PDF (réponse, registre, attestation) autour des mentions imposées ; les motifs de la colonne « Pourquoi » de « Conservation » ; « Cette année n'est pas celle de l'exercice à effacer. » et « Ce code est faux ou périmé. » ; « Aucun exercice n'est clos depuis dix ans : il n'y a rien à effacer. » ; « Aucune violation signalée… » ; les étapes et les chiffres de l'avis de violation ; le texte autour de l'objet des e-mails ; le texte des deux choix de N21.8.
- Contrôles faits sur chaque page, aux 4 variantes : aucun appel extérieur, aucun script, Inter chargée, pas de défilement latéral de la page à 390 px, aucune image de plus de 16 383 px de haut, aucun mot « magasin », images présentes et non vides. Alertes restantes, toutes héritées des pages hôtes (contrastes des pastilles et boutons déjà publiés, « proposé » à 3,58, boutons verts à 3,77, onglet actif de la fiche client, en-têtes de tableau cachés à 390 px, étiquettes « SMALL », « B », « INPUT » et `fi-ta` signalées « texte coupé », `lpfl-b` du livre de police à 390 px) ; le contraste des éléments propres à la partie 21 est vérifié.
- Isolation : chaque geste qui écrit porte son jeton, relit sa fiche dans sa portée avant d'écrire et s'inscrit au journal d'audit de la société ; les gestes qui ne changent que l'affichage (onglets, filtres, ouvrir une bulle, échéance calculée dans la fenêtre « Noter une demande ») n'appellent pas le serveur.

## Défauts trouvés (corrections proposées)

Les pages d'origine ne sont pas modifiées : chaque correction est une copie, le texte corrigé entouré d'un liseré, la page d'origine en « Tel qu'il est ».

- F21.1 et F21.2 : le livre de police de l'espace de la société (écrans 077, 198, 202 et 206) disait « Données personnelles : visibles seulement par la société et son cabinet » et « conservées pendant la durée légale ». Il dit maintenant que la société seule les voit (le cabinet lié et l'expert-comptable déclaré ne lisent jamais l'identité du livre) et qu'elles s'effacent dix ans après l'inscription, au jour anniversaire. Le champ « Copie de la pièce » est retiré : PILIQI ne garde aucune copie de pièce d'identité (la partie 12, F12.3, le proposait déjà). Doute : les écrans 198, 202 et 206 portent aussi l'onglet « Stock et occasions » du cabinet, que le module 14 (R14.3) retire déjà ; non repris ici.
- F21.3 (numérotation de la consigne ; le F21.3 de l'étude, une ligne de `cahier/5`, n'est pas un écran) : la bande de `images-module-18/E18.3-remunerations-correction-acces`, `…-pieces-et-dsn` et `…-atelier-morel` dit que « Rémunérations » ne s'ouvre qu'au propriétaire et à l'administrateur de tous les établissements ; faux depuis Q21.3 a (l'administrateur d'une sélection l'ouvre, filtrée). L'écran ne change pas, seule la bande est corrigée.
- Hors de la partie, vus sans y toucher : le texte vivant « Le cabinet rapproche… / contrôle les registres… » (`app-livre.js`, `app-fin3.js`) contredit `cabinets.md` l. 21 (le cabinet ne voit ni la page du livre ni l'identité), à reprendre avec la partie 12 ; `images-module-18/N18.4-societe-compte-paie-en-lecture-seule` et les pages F15.7-* du module 15 disent « administrateur de tous les établissements » sans le cas d'une sélection (non propre à Q21.3).

## Ce qui n'est pas dessiné, et pourquoi

- « À faire » d'un établissement (demandes du responsable, fiches à anonymiser rappelées) : la partie 21 ne le change que par la ligne de règle citée sur E21.4 ; le tableau de bord d'un établissement n'est pas redessiné.
- Le menu complet de l'administrateur d'une sélection d'établissements (E21.2 et E21.3 montrent seulement sa colonne « Paie » et sa page « Rémunérations » filtrée).
- L'onglet « Conservation » et la page « Données personnelles » du cabinet avec la vigilance de cinq ans : seule `N21.1-donnees-personnelles-cabinet` (Hélène Garnier) montre la page ; la ligne de la vigilance n'est pas dessinée.
- L'attestation de départ du choix « Garder jusqu'aux délais légaux » : même présentation que « Effacer maintenant » (N21.9), avec un « Gardé jusqu'au » par catégorie.
- N21.11 : l'état « saisie » de la société est E21.3 (fenêtre) et l'état « ZIP prêt » du cabinet est R21.2 (ZIP prêt) ; ils ne sont pas redessinés sous N21.11.
- Aucune page de questions : l'option a est appliquée.

## Ce qui change, page par page

Les lignes ci-dessous sont celles de la bande d’annotation de chaque page.

### E21.1 (1 page)

- `E21.1-075-tableau-de-bord-a-faire-donnees-personnelles`
  - Ajout : 075 « Tableau de bord » de l’espace de la société, vu par le propriétaire (aussi par l’administrateur de tous les établissements, sauf ce qui est réservé au propriétaire) : quatre cartes dans l’« À faire » et l’entrée « Données personnelles » du menu.
  - Ajout : carte « Données personnelles · 3 demandes ouvertes · la prochaine échoit le 29/11/2027 », puce « Échue » ou « Dans 8 jours », bouton « Ouvrir » ; elle disparaît quand aucune demande n’est ouverte (donnees-personnelles.md l. 23 ; tableau-de-bord.md l. 53).
  - Ajout : carte « Violation de données signalée par PILIQI le 02/12/2027 », « Lire l’avis » : propriétaire seul (donnees-personnelles.md l. 40 ; tableau-de-bord.md l. 53).
  - Ajout : carte « Exercice 2016 clos depuis dix ans : ses documents peuvent s’effacer », « Voir » : propriétaire seul, rien ne s’efface sans son accord (donnees-personnelles.md l. 46).
  - Ajout : carte « Nouveau sous-traitant de PILIQI à partir du 02/01/2028 », annoncée trente jours avant : propriétaire seul (donnees-personnelles.md l. 37).
  - Ajout : entrée « Données personnelles » au menu, après « Journal d’audit » : propriétaire et administrateur de tous les établissements (donnees-personnelles.md l. 20).

### F21.1 (4 pages)

- `F21.1-077-livre-de-police-completer-la-piece-d-identite`
  - Changé : « Données personnelles : visibles seulement par la société et son cabinet. » devient « Données personnelles : visibles seulement par la société ; jamais par son cabinet. » : le cabinet lié et l’expert-comptable déclaré ne lisent jamais l’identité du livre de police (F21.1 ; cabinets.md l. 21 ; livre-de-police-et-occasion.md l. 45).
  - Changé : la phrase dit combien de temps : « Effacées dix ans après l’inscription du rachat, au jour anniversaire. », au lieu d’une durée absente ou « conservées pendant la durée légale » (F21.2 ; livre-de-police-et-occasion.md l. 45 ; caisse-et-clotures.md l. 125).
  - Retiré : le champ « Copie de la pièce » (photo ou PDF) et sa bulle « Seuls la société et son cabinet la voient » : PILIQI ne garde aucune copie d’une pièce d’identité, le livre n’en garde que la nature, le numéro, la date et l’autorité (donnees-personnelles.md l. 43 ; déjà proposé par F12.3 du module 12).
- `F21.1-198-livre-de-police-completer-la-piece-d-identite`
  - Changé : « Données personnelles : visibles seulement par la société et son cabinet. » devient « Données personnelles : visibles seulement par la société ; jamais par son cabinet. » : le cabinet lié et l’expert-comptable déclaré ne lisent jamais l’identité du livre de police (F21.1 ; cabinets.md l. 21 ; livre-de-police-et-occasion.md l. 45).
  - Changé : la phrase dit combien de temps : « Effacées dix ans après l’inscription du rachat, au jour anniversaire. », au lieu d’une durée absente ou « conservées pendant la durée légale » (F21.2 ; livre-de-police-et-occasion.md l. 45 ; caisse-et-clotures.md l. 125).
  - Retiré : le champ « Copie de la pièce » (photo ou PDF) et sa bulle « Seuls la société et son cabinet la voient » : PILIQI ne garde aucune copie d’une pièce d’identité, le livre n’en garde que la nature, le numéro, la date et l’autorité (donnees-personnelles.md l. 43 ; déjà proposé par F12.3 du module 12).
- `F21.1-202-livre-de-police-completer-la-piece-d-identite`
  - Changé : « Données personnelles : visibles seulement par la société et son cabinet. » devient « Données personnelles : visibles seulement par la société ; jamais par son cabinet. » : le cabinet lié et l’expert-comptable déclaré ne lisent jamais l’identité du livre de police (F21.1 ; cabinets.md l. 21 ; livre-de-police-et-occasion.md l. 45).
  - Changé : la phrase dit combien de temps : « Effacées dix ans après l’inscription du rachat, au jour anniversaire. », au lieu d’une durée absente ou « conservées pendant la durée légale » (F21.2 ; livre-de-police-et-occasion.md l. 45 ; caisse-et-clotures.md l. 125).
  - Retiré : le champ « Copie de la pièce » (photo ou PDF) et sa bulle « Seuls la société et son cabinet la voient » : PILIQI ne garde aucune copie d’une pièce d’identité, le livre n’en garde que la nature, le numéro, la date et l’autorité (donnees-personnelles.md l. 43 ; déjà proposé par F12.3 du module 12).
- `F21.1-206-livre-de-police-completer-la-piece-d-identite`
  - Changé : « Données personnelles : visibles seulement par la société et son cabinet. » devient « Données personnelles : visibles seulement par la société ; jamais par son cabinet. » : le cabinet lié et l’expert-comptable déclaré ne lisent jamais l’identité du livre de police (F21.1 ; cabinets.md l. 21 ; livre-de-police-et-occasion.md l. 45).
  - Changé : la phrase dit combien de temps : « Effacées dix ans après l’inscription du rachat, au jour anniversaire. », au lieu d’une durée absente ou « conservées pendant la durée légale » (F21.2 ; livre-de-police-et-occasion.md l. 45 ; caisse-et-clotures.md l. 125).
  - Retiré : le champ « Copie de la pièce » (photo ou PDF) et sa bulle « Seuls la société et son cabinet la voient » : PILIQI ne garde aucune copie d’une pièce d’identité, le livre n’en garde que la nature, le numéro, la date et l’autorité (donnees-personnelles.md l. 43 ; déjà proposé par F12.3 du module 12).

### N21.1 (12 pages)

- `N21.1-contrat-de-sous-traitance`
  - Ajout : onglet « Contrat de sous-traitance » : version acceptée, date, propriétaire qui l’a acceptée et PDF (donnees-personnelles.md l. 37).
- `N21.1-donnees-personnelles-aucune-demande`
  - Ajout : texte « Aucune demande. Quand une personne vous demande ses données, notez-la ici : PILIQI suit son échéance. » (étude 21, messages ; donnees-personnelles.md l. 18).
- `N21.1-donnees-personnelles-cabinet`
  - Ajout : page « Données personnelles » de l’espace du cabinet, pour son propriétaire seul (donnees-personnelles.md l. 20).
- `N21.1-donnees-personnelles-compte-sans-acces`
  - Ajout : message « Cette page n’est pas ouverte à votre compte. » : il ne dit ni qu’une demande existe, ni combien, ni où (donnees-personnelles.md l. 20 ; donnees-personnelles.md l. 19).
- `N21.1-donnees-personnelles-demandes`
  - Ajout : page « Données personnelles » au menu de l’espace de la société, après « Journal d’audit » : propriétaire et administrateur de tous les établissements (donnees-personnelles.md l. 20).
  - Ajout : onglets « Demandes », « Registre des traitements », « Conservation », « Violations signalées », « Sous-traitants de PILIQI », « Contrat de sous-traitance » (donnees-personnelles.md l. 39 ; donnees-personnelles.md l. 26 ; donnees-personnelles.md l. 40 ; donnees-personnelles.md l. 38 ; donnees-personnelles.md l. 37).
  - Ajout : liste des demandes : personne, canal, natures, reçue le, échéance avec sa puce (« Échue depuis 4 jours », « Dans 8 jours »), état parmi « Reçue », « Prolongée », « Faite », « Faite en partie », « Refusée », établissements visés (donnees-personnelles.md l. 22 ; donnees-personnelles.md l. 23).
  - Ajout : filtres « Ouvertes », « Faites », « Refusées » : ils ne changent que l’affichage d’une liste déjà lue et n’appellent pas le serveur (donnees-personnelles.md l. 54).
- `N21.1-donnees-personnelles-demandes-ouvertes`
  - Ajout : page « Données personnelles » au menu de l’espace de la société, après « Journal d’audit » : propriétaire et administrateur de tous les établissements (donnees-personnelles.md l. 20).
  - Ajout : onglets « Demandes », « Registre des traitements », « Conservation », « Violations signalées », « Sous-traitants de PILIQI », « Contrat de sous-traitance » (donnees-personnelles.md l. 39 ; donnees-personnelles.md l. 26 ; donnees-personnelles.md l. 40 ; donnees-personnelles.md l. 38 ; donnees-personnelles.md l. 37).
  - Ajout : liste des demandes : personne, canal, natures, reçue le, échéance avec sa puce (« Échue depuis 4 jours », « Dans 8 jours »), état parmi « Reçue », « Prolongée », « Faite », « Faite en partie », « Refusée », établissements visés (donnees-personnelles.md l. 22 ; donnees-personnelles.md l. 23).
  - Ajout : filtres « Ouvertes », « Faites », « Refusées » : ils ne changent que l’affichage d’une liste déjà lue et n’appellent pas le serveur (donnees-personnelles.md l. 54).
- `N21.1-donnees-personnelles-demandes-refusees`
  - Ajout : page « Données personnelles » au menu de l’espace de la société, après « Journal d’audit » : propriétaire et administrateur de tous les établissements (donnees-personnelles.md l. 20).
  - Ajout : onglets « Demandes », « Registre des traitements », « Conservation », « Violations signalées », « Sous-traitants de PILIQI », « Contrat de sous-traitance » (donnees-personnelles.md l. 39 ; donnees-personnelles.md l. 26 ; donnees-personnelles.md l. 40 ; donnees-personnelles.md l. 38 ; donnees-personnelles.md l. 37).
  - Ajout : liste des demandes : personne, canal, natures, reçue le, échéance avec sa puce (« Échue depuis 4 jours », « Dans 8 jours »), état parmi « Reçue », « Prolongée », « Faite », « Faite en partie », « Refusée », établissements visés (donnees-personnelles.md l. 22 ; donnees-personnelles.md l. 23).
  - Ajout : filtres « Ouvertes », « Faites », « Refusées » : ils ne changent que l’affichage d’une liste déjà lue et n’appellent pas le serveur (donnees-personnelles.md l. 54).
- `N21.1-donnees-personnelles-responsable-de-l-etablissement`
  - Ajout : entrée « Données personnelles » au menu de l’établissement, pour le responsable (donnees-personnelles.md l. 20).
  - Ajout : la liste ne montre que les demandes nées d’une fiche de l’établissement : ni l’onglet « Registre », ni « Conservation », ni les autres établissements, ni « Noter une demande » (la demande se note depuis la fiche) (donnees-personnelles.md l. 20 ; tableau-de-bord.md l. 53).
- `N21.1-donnees-personnelles-societe-en-lecture-seule`
  - Ajout : bandeau de lecture seule ; « Noter une demande » reste actif, l’export d’une personne se prépare, la réponse se prépare (donnees-personnelles.md l. 35).
- `N21.1-registre-des-traitements`
  - Ajout : onglet « Registre des traitements » : quatre traitements préremplis d’après les activités des établissements et le lien avec le cabinet, et « Télécharger le registre (PDF) » (donnees-personnelles.md l. 39 ; donnees-personnelles.md l. 60).
- `N21.1-sous-traitants-de-piliqi`
  - Ajout : onglet « Sous-traitants de PILIQI » : nom, service, lieu des données et date, avec le lien vers la page publique ; la plateforme agréée y est dite destinataire, jamais sous-traitant (donnees-personnelles.md l. 38).
- `N21.1-sous-traitants-de-piliqi-nouveau-sous-traitant-annonce`
  - Ajout : onglet « Sous-traitants de PILIQI » : nom, service, lieu des données et date, avec le lien vers la page publique ; la plateforme agréée y est dite destinataire, jamais sous-traitant (donnees-personnelles.md l. 38).
  - Ajout : bandeau de l’annonce trente jours avant : le nouveau sous-traitant, sa date, l’opposition et la résiliation sans frais (donnees-personnelles.md l. 37).

### R21.1 (1 page)

- `R21.1-menu-du-cabinet-donnees-personnelles`
  - Ajout : entrée « Données personnelles » au menu, pour le propriétaire du cabinet seul : demandes sur les données du cabinet, registre, violations signalées et conservation (donnees-personnelles.md l. 20).

### E21.2 (2 pages)

- `E21.2-101-comptes-colonne-paie`
  - Ajout : 101 « Comptes », écran de la maquette vivante : la colonne « Paie » qui dit qui lit la paie.
  - Ajout : colonne « Paie » entre « Établissements » et « Statut » : « Oui » pour le propriétaire et l’administrateur de tous les établissements qui ont l’autorisation « Paie », « — » pour les autres (comptes-et-equipe.md l. 65).
  - Ajout : entrée « Données personnelles » au menu : propriétaire et administrateur de tous les établissements (donnees-personnelles.md l. 20).
- `E21.2-101-comptes-colonne-paie-administrateur-d-une-selection`
  - Ajout : 101 « Comptes », écran de la maquette vivante : une ligne d’exemple, C. Lemoine, administrateur de deux établissements, montre la cellule « Ses établissements ».
  - Ajout : colonne « Paie » entre « Établissements » et « Statut » : « Oui » pour le propriétaire et l’administrateur de tous les établissements qui ont l’autorisation « Paie », « — » pour les autres (comptes-et-equipe.md l. 65).
  - Ajout : pour un administrateur d’une sélection d’établissements coché « Paie », la cellule dit « Ses établissements » : il lit « Rémunérations » pour ses seuls établissements employeurs, jamais « Mon cabinet » (comptes-et-equipe.md l. 65 ; comptes-et-equipe.md l. 66).
  - Ajout : entrée « Données personnelles » au menu : propriétaire et administrateur de tous les établissements (donnees-personnelles.md l. 20).

### N21.2 (6 pages)

- `N21.2-noter-une-demande-aucune-nature`
  - Ajout : message « Cochez au moins une demande. » (étude 21, messages ; donnees-personnelles.md l. 18).
- `N21.2-noter-une-demande-reception-a-venir`
  - Ajout : message « La date de réception ne peut pas être à venir. » (étude 21, messages ; donnees-personnelles.md l. 21).
- `N21.2-noter-une-demande-reception-le-31-janvier-2028`
  - Ajout : reçue le 31/01/2028, l’échéance tombe le 29/02/2028 (dernier jour du mois qui n’a pas de 31) (donnees-personnelles.md l. 21).
- `N21.2-noter-une-demande-remplie`
  - Ajout : une personne qui n’est pas cliente se note depuis la page (donnees-personnelles.md l. 18).
- `N21.2-noter-une-demande-transmise-par-piliqi`
  - Ajout : canal « Transmise par PILIQI » : l’éditeur a transmis la demande dans l’« À faire » de la société sans chercher la personne (donnees-personnelles.md l. 36).
- `N21.2-noter-une-demande-vide`
  - Ajout : fenêtre « Noter une demande » ouverte depuis la page : nom, adresse, natures, reçue le (le jour même proposé), canal, et « À répondre au plus tard le 03/01/2028. » calculé dans le navigateur (donnees-personnelles.md l. 18 ; donnees-personnelles.md l. 21).

### R21.2 (2 pages)

- `R21.2-222-paie-et-dsn-pieces-d-un-salarie`
  - Ajout : carte « Pièces d’un salarié » et bouton « Préparer les pièces d’un salarié » : le ZIP des bulletins d’un salarié nommé, pour le gestionnaire de paie et le signataire du dossier, dans les établissements employeurs que le lien ouvre (donnees-personnelles.md l. 56 ; donnees-personnelles.md l. 55).
  - Ajout : phrase « Les fichiers de la DSN et les bulletins contiennent le numéro de sécurité sociale des salariés : PILIQI ne le lit jamais. » (donnees-personnelles.md l. 42).
- `R21.2-222-paie-et-dsn-pieces-d-un-salarie-pret`
  - Ajout : carte « Pièces d’un salarié » et bouton « Préparer les pièces d’un salarié » : le ZIP des bulletins d’un salarié nommé, pour le gestionnaire de paie et le signataire du dossier, dans les établissements employeurs que le lien ouvre (donnees-personnelles.md l. 56 ; donnees-personnelles.md l. 55).

### E21.3 (3 pages)

- `E21.3-084-remunerations-administrateur-d-une-selection`
  - Ajout : 084 « Rémunérations » de l’écran de la maquette vivante, vu par un administrateur d’une sélection d’établissements qui a « Paie » : seule page des finances qu’il ouvre.
  - Ajout : section « Vos établissements employeurs » : la paie ne se lit que pour les établissements de sa portée, sans aucun autre nom ni nombre (comptes-et-equipe.md l. 65).
  - Ajout : section « Pièces d’un salarié », limitée à ses établissements (donnees-personnelles.md l. 56).
  - Retiré : bouton « Ouvrir la paie » de l’encart « Paie faite par le cabinet » : il mène à « Mon cabinet », fermé à l’administrateur d’une sélection (comptes-et-equipe.md l. 64 ; echanges-cabinet-client.md l. 21).
  - Ajout : phrase « « Mon cabinet » reste fermé à votre compte » sous l’encart, pour que le retrait du bouton se comprenne (écrite par Claude, à relire).
- `E21.3-084-remunerations-pieces-d-un-salarie`
  - Ajout : 084 « Rémunérations », vue par le propriétaire : la section « Pièces d’un salarié » s’ajoute sous les pièces et la DSN.
  - Ajout : section « Pièces d’un salarié » et bouton « Préparer les pièces d’un salarié » : le ZIP des bulletins d’un salarié nommé, pour qui lit la paie (donnees-personnelles.md l. 56 ; donnees-personnelles.md l. 55).
  - Ajout : phrase « Les fichiers de la DSN et les bulletins contiennent le numéro de sécurité sociale des salariés : PILIQI ne le lit jamais. » (donnees-personnelles.md l. 42).
- `E21.3-084-remunerations-pieces-d-un-salarie-fenetre`
  - Ajout : 084 « Rémunérations » : la fenêtre ouverte par « Préparer les pièces d’un salarié » (même fenêtre que N21.11).
  - Ajout : fenêtre « Pièces d’un salarié » : le nom choisi parmi les pièces déposées, les mois, les établissements employeurs que le compte lit, « Préparer le ZIP » (donnees-personnelles.md l. 56 ; donnees-personnelles.md l. 55).

### F21.3 (3 pages)

- `F21.3-E18.3-remunerations-atelier-morel`
  - Changé : l’annotation « la page ne s’ouvre qu’au propriétaire et à l’administrateur de tous les établissements qui ont « Paie » » devient « la page s’ouvre au propriétaire et à l’administrateur qui a « Paie » : celui de tous les établissements, parmi les finances ; celui d’une sélection d’établissements, seule page des finances qu’il ouvre, pour ses seuls établissements employeurs » (F21.3 ; comptes-et-equipe.md l. 65).
- `F21.3-E18.3-remunerations-correction-acces`
  - Changé : l’annotation « la page ne s’ouvre qu’au propriétaire et à l’administrateur de tous les établissements qui ont « Paie » » devient « la page s’ouvre au propriétaire et à l’administrateur qui a « Paie » : celui de tous les établissements, parmi les finances ; celui d’une sélection d’établissements, seule page des finances qu’il ouvre, pour ses seuls établissements employeurs » (F21.3 ; comptes-et-equipe.md l. 65).
- `F21.3-E18.3-remunerations-pieces-et-dsn`
  - Changé : l’annotation « la page ne s’ouvre qu’au propriétaire et à l’administrateur de tous les établissements qui ont « Paie » » devient « la page s’ouvre au propriétaire et à l’administrateur qui a « Paie » : celui de tous les établissements, parmi les finances ; celui d’une sélection d’établissements, seule page des finances qu’il ouvre, pour ses seuls établissements employeurs » (F21.3 ; comptes-et-equipe.md l. 65).

### N21.3 (15 pages)

- `N21.3-anonymiser-refus-facture-due`
  - Ajout : message « Ce client a une facture due, un devis en cours ou un brouillon : sa fiche s’anonymisera une fois réglés ou clos. » ; la demande reste « Faite en partie » avec ce motif (catalogue.md l. 34 ; donnees-personnelles.md l. 31).
- `N21.3-demande-echeance-passee`
  - Ajout : puce « Échue depuis 4 jours » en rouge et bandeau ; « Prolonger de deux mois » refuse après l’échéance (donnees-personnelles.md l. 21 ; donnees-personnelles.md l. 23).
- `N21.3-demande-faite`
  - Ajout : état « Faite » ; « Voir la réponse » ; la demande et sa réponse s’effacent cinq ans après la réponse, le 19/11/2032 (donnees-personnelles.md l. 26 ; donnees-personnelles.md l. 22).
- `N21.3-demande-faite-en-partie`
  - Ajout : état « Faite en partie » : chaque donnée gardée porte son motif (obligation légale et son texte, facture due, défense d’un droit) ; l’« À faire » rappelle la fiche une fois la facture réglée (donnees-personnelles.md l. 22 ; donnees-personnelles.md l. 31).
- `N21.3-demande-introuvable`
  - Ajout : message « Demande introuvable dans la société. », identique pour un uuid inconnu et pour un uuid d’ailleurs (donnees-personnelles.md l. 19).
- `N21.3-demande-ouverte`
  - Ajout : en-tête de la demande : personne, natures, reçue le et canal, échéance et sa puce, état, établissements visés (donnees-personnelles.md l. 18 ; donnees-personnelles.md l. 21 ; donnees-personnelles.md l. 22).
  - Ajout : « Rechercher la personne » : nom ou adresse e-mail seulement, résultats par établissement avec une case chacun, chaque recherche au journal d’audit (donnees-personnelles.md l. 54).
  - Ajout : gestes « Préparer l’export », « Anonymiser », « Limiter », « Prolonger de deux mois », « Préparer la réponse », « Prévenir mon cabinet » (donnees-personnelles.md l. 28 ; donnees-personnelles.md l. 30 ; donnees-personnelles.md l. 32).
- `N21.3-demande-prolongee`
  - Ajout : section « Prolongation » : le motif, la nouvelle échéance (04/12/2027 + deux mois = 04/02/2028) et « Préparer la lettre de prolongation » (donnees-personnelles.md l. 21).
- `N21.3-demande-refusee`
  - Ajout : état « Refusée » avec son motif ; la réponse dit toujours la réclamation à la CNIL et le recours au juge (donnees-personnelles.md l. 22 ; donnees-personnelles.md l. 25).
- `N21.3-export-en-preparation`
  - Ajout : export d’une personne préparé par une tâche filtrée par la société et par les uuid des fiches choisies, établissement par établissement, désigné par son uuid, relu au téléchargement, effacé au septième jour (donnees-personnelles.md l. 55 ; donnees-personnelles.md l. 28).
- `N21.3-export-expire`
  - Ajout : export d’une personne préparé par une tâche filtrée par la société et par les uuid des fiches choisies, établissement par établissement, désigné par son uuid, relu au téléchargement, effacé au septième jour (donnees-personnelles.md l. 55 ; donnees-personnelles.md l. 28).
- `N21.3-export-pret`
  - Ajout : export d’une personne préparé par une tâche filtrée par la société et par les uuid des fiches choisies, établissement par établissement, désigné par son uuid, relu au téléchargement, effacé au septième jour (donnees-personnelles.md l. 55 ; donnees-personnelles.md l. 28).
- `N21.3-preparer-l-export`
  - Ajout : export d’une personne préparé par une tâche filtrée par la société et par les uuid des fiches choisies, établissement par établissement, désigné par son uuid, relu au téléchargement, effacé au septième jour (donnees-personnelles.md l. 55 ; donnees-personnelles.md l. 28).
- `N21.3-prevenir-mon-cabinet`
  - Ajout : fenêtre « Prévenir mon cabinet » : un message prérempli dans « Mon cabinet », sans aucune donnée jointe (donnees-personnelles.md l. 24).
- `N21.3-prolonger-de-deux-mois`
  - Ajout : fenêtre « Prolonger de deux mois » : la prolongation se note avant l’échéance, avec son motif (donnees-personnelles.md l. 21).
- `N21.3-prolonger-refuse-apres-l-echeance`
  - Ajout : message « L’échéance est passée : la prolongation devait se noter avant. » (étude 21, messages ; donnees-personnelles.md l. 21).

### E21.4 (9 pages)

- `E21.4-creer-facture-soins-sans-fiche-nominative`
  - Ajout : Créer Facture (E4.10) dans un établissement qui vend des soins à finalité thérapeutique exonérés : le client particulier ne se choisit plus.
  - Changé : le champ « Client » ne propose plus de fiche de particulier : « Vente sans fiche nominative » (donnees-personnelles.md l. 44).
  - Retiré : les boutons « Créer » et « Chercher un client » du champ, pour une vente de soins à un particulier : aucune fiche ne s’y choisit ni ne s’y crée (donnees-personnelles.md l. 44).
  - Ajout : l’aide « La note d’honoraires nominative se fait dans le logiciel de soins. » (donnees-personnelles.md l. 44).
- `E21.4-donnees-personnelles-du-client-anonymisation-refusee`
  - Ajout : Fenêtre « Données personnelles du client » (N4.5) : l’anonymisation demandée est refusée tant que la fiche a une facture due, un devis envoyé sans réponse ou un brouillon.
  - Ajout : alerte « Ce client a une facture due, un devis en cours ou un brouillon : sa fiche s’anonymisera une fois réglés ou clos. » (catalogue.md l. 34).
  - Ajout : liste « Demandes de cette personne » et bouton « Noter une demande » dans la fenêtre (donnees-personnelles.md l. 18).
  - Ajout : la demande d’effacement reste alors « Faite en partie », avec ce motif, et l’« À faire » rappelle la fiche une fois la facture réglée, le devis répondu ou le brouillon clos (donnees-personnelles.md l. 31).
- `E21.4-fiche-client-demandes-de-cette-personne`
  - Ajout : Fiche d’un client, onglet « Synthèse » : la carte « Demandes de cette personne » sous « Activité récente ».
  - Ajout : carte « Demandes de cette personne » : les demandes notées depuis cette fiche, avec natures, canal, échéance et état ; sans demande, la carte n’apparaît pas (donnees-personnelles.md l. 18 ; donnees-personnelles.md l. 22).
  - Ajout : bouton « Noter une demande » sous la liste (donnees-personnelles.md l. 18).
- `E21.4-fiche-client-entrepreneur-individuel-anonymiser`
  - Ajout : Fenêtre « Données personnelles du client » d’un entrepreneur individuel : la confirmation se donne dans la fenêtre du geste.
  - Ajout : case « Je confirme l’anonymisation de cette fiche d’entrepreneur individuel » : sa confirmation s’inscrit au journal d’audit, jamais sur la fiche ; le SIREN reste (catalogue.md l. 34).
- `E21.4-fiche-client-entrepreneur-individuel-menu`
  - Ajout : Fiche d’un client professionnel entrepreneur individuel : le menu « ⋯ » reçoit les gestes de la fiche d’un particulier.
  - Ajout : « Noter une demande » et « Limiter l’utilisation » (donnees-personnelles.md l. 18 ; catalogue.md l. 34).
  - Ajout : « Données personnelles » (export de la fiche, anonymisation), comme pour un particulier (catalogue.md l. 34).
- `E21.4-fiche-client-limiter-l-utilisation`
  - Ajout : Fiche d’un client : la fenêtre « Limiter l’utilisation », avec la liste fermée des motifs.
  - Ajout : fenêtre « Limiter l’utilisation » : un motif choisi dans la liste de « Données personnelles » (exactitude contestée, traitement illicite dont la personne refuse l’effacement, données gardées pour un droit en justice de la personne, opposition en cours d’examen) (donnees-personnelles.md l. 32 ; catalogue.md l. 34).
- `E21.4-fiche-client-menu-noter-une-demande-et-limiter`
  - Ajout : Fiche d’un client particulier (E4.3), menu « ⋯ » : deux gestes s’ajoutent à « Données personnelles » et « Archiver ».
  - Ajout : « Noter une demande » : propriétaire et responsables de l’établissement (donnees-personnelles.md l. 18).
  - Ajout : « Limiter l’utilisation » : par les comptes qui anonymisent la fiche ou traitent la demande (catalogue.md l. 34).
- `E21.4-fiche-client-noter-une-demande`
  - Ajout : Fiche d’un client : la fenêtre « Noter une demande », avec la fiche déjà choisie (même fenêtre que N21.2).
  - Ajout : fenêtre « Noter une demande » : personne (la fiche), natures, date de réception, canal, et « À répondre au plus tard le 11/12/2027. » calculé dans le navigateur, sans appeler le serveur (donnees-personnelles.md l. 21).
- `E21.4-fiche-client-utilisation-limitee`
  - Ajout : Fiche d’un client limitée : le bandeau, la pastille et « Lever la limitation » au menu.
  - Ajout : bandeau « Utilisation limitée depuis le JJ/MM/AAAA : [motif]. Elle ne se choisit plus sur un document nouveau. » (catalogue.md l. 34).
  - Ajout : « Lever la limitation » à la place de « Limiter l’utilisation » dans le menu (donnees-personnelles.md l. 32).
  - Ajout : pastille « Utilisation limitée » près du nom (écrite par Claude, à relire).

### N21.4 (2 pages)

- `N21.4-pdf-reponse-a-votre-demande-acces-avec-export`
  - Ajout : PDF daté « Réponse à votre demande » : l’en-tête de la société, la personne, la date de la demande et celle de la réponse ; « Ce que nous avons fait » ; « Ce que nous gardons, pourquoi et jusqu’à quand » ; la réclamation à la CNIL et le recours au juge (donnees-personnelles.md l. 24 ; donnees-personnelles.md l. 22).
  - Ajout : l’export joint, avec sa date de fin de validité au septième jour (donnees-personnelles.md l. 55).
- `N21.4-pdf-reponse-a-votre-demande-faite-en-partie`
  - Ajout : PDF daté « Réponse à votre demande » : l’en-tête de la société, la personne, la date de la demande et celle de la réponse ; « Ce que nous avons fait » ; « Ce que nous gardons, pourquoi et jusqu’à quand » ; la réclamation à la CNIL et le recours au juge (donnees-personnelles.md l. 24 ; donnees-personnelles.md l. 22).
  - Ajout : chaque donnée gardée porte son motif et son terme, dont la facture due qui retient l’anonymisation (donnees-personnelles.md l. 31 ; catalogue.md l. 34).

### E21.5 (1 page)

- `E21.5-n13-aide-et-contact-exercer-mes-droits`
  - Ajout : N13 « Aide et contact » : la carte « Exercer mes droits sur mes données » distingue les données de compte de l’éditeur des données d’une entreprise.
  - Changé : texte de la carte : « Vos données de compte : téléchargez-les depuis votre profil, ou écrivez-nous. Vos données chez une entreprise qui utilise PILIQI : écrivez-lui, c’est elle qui vous répond ; si vous nous écrivez en la nommant, nous lui transmettons votre demande. » à la place de « Accès, rectification, effacement : écrivez-nous ; ou téléchargez vos données depuis votre profil. » (donnees-personnelles.md l. 36).

### N21.5 (1 page)

- `N21.5-pdf-registre-des-traitements`
  - Ajout : PDF daté : une page par traitement avec finalités, personnes, données, destinataires, durées, sous-traitants et mesures de sécurité ; les rubriques que la société seule connaît portent « À compléter par la société » (donnees-personnelles.md l. 39 ; donnees-personnelles.md l. 60).

### E21.6 (1 page)

- `E21.6-n10-politique-de-confidentialite-donnees-personnelles`
  - Ajout : N10 « Politique de confidentialité » : le délégué, la partie « entreprises », la demande à une entreprise, les durées nouvelles.
  - Ajout : « Notre délégué à la protection des données : [nom ou organisme], [adresse e-mail]. » dans « Qui est responsable » (donnees-personnelles.md l. 48).
  - Ajout : partie « Les données que nous traitons pour les entreprises » : sous-traitant et contrat, traces techniques d’un an, réponse à un devis, séjours et locations, numéro de sécurité sociale des salariés, pièces d’identité, mineurs et patients (donnees-personnelles.md l. 37 ; donnees-personnelles.md l. 42 ; donnees-personnelles.md l. 43 ; donnees-personnelles.md l. 44).
  - Ajout : « Si une entreprise qui utilise PILIQI détient vos données, adressez-lui votre demande : c’est elle qui vous répond. Si vous nous écrivez en la nommant, nous lui transmettons votre demande, sans chercher vos données. » dans « Vos droits » (donnees-personnelles.md l. 36).
  - Ajout : phrase sur les factures électroniques et la plateforme agréée dans « Qui reçoit les données » (donnees-personnelles.md l. 38).
  - Ajout : quatre lignes de durées : demande et réponse cinq ans, fichier préparé sept jours, nom de contact d’une entreprise cliente trois ans, documents d’un exercice dix ans puis effacés sur accord (donnees-personnelles.md l. 26 ; catalogue.md l. 34 ; donnees-personnelles.md l. 46).

### N21.6 (5 pages)

- `N21.6-conservation`
  - Ajout : onglet « Conservation » : chaque donnée avec sa durée et son motif, dont les durées nouvelles de la partie 21 : demandes cinq ans après la réponse, export sept jours, contact d’un fournisseur trois ans (caisse-et-clotures.md l. 108 ; donnees-personnelles.md l. 26).
  - Ajout : « Exercices clos depuis dix ans » avec « Effacer » : rien ne s’efface sans l’accord du propriétaire, et un exercice gardé se repropose chaque année (donnees-personnelles.md l. 46).
- `N21.6-conservation-aucun-exercice`
  - Ajout : onglet « Conservation » : chaque donnée avec sa durée et son motif, dont les durées nouvelles de la partie 21 : demandes cinq ans après la réponse, export sept jours, contact d’un fournisseur trois ans (caisse-et-clotures.md l. 108 ; donnees-personnelles.md l. 26).
  - Ajout : état vide « Aucun exercice n’est clos depuis dix ans : il n’y a rien à effacer. » (donnees-personnelles.md l. 46).
- `N21.6-effacer-un-exercice`
  - Ajout : fenêtre de confirmation : l’année de l’exercice retapée et la double authentification ; l’accord s’inscrit au journal d’audit sans la donnée effacée (donnees-personnelles.md l. 46 ; donnees-personnelles.md l. 57).
- `N21.6-effacer-un-exercice-annee-fausse`
  - Ajout : fenêtre de confirmation : l’année de l’exercice retapée et la double authentification ; l’accord s’inscrit au journal d’audit sans la donnée effacée (donnees-personnelles.md l. 46 ; donnees-personnelles.md l. 57).
  - Ajout : refus en alerte claire, sans rien effacer : « Cette année n’est pas celle de l’exercice à effacer. » (texte écrit par Claude, à relire ; donnees-personnelles.md l. 46).
- `N21.6-effacer-un-exercice-code-faux`
  - Ajout : fenêtre de confirmation : l’année de l’exercice retapée et la double authentification ; l’accord s’inscrit au journal d’audit sans la donnée effacée (donnees-personnelles.md l. 46 ; donnees-personnelles.md l. 57).
  - Ajout : refus en alerte claire, sans rien effacer : « Ce code est faux ou périmé. » (texte écrit par Claude, à relire ; donnees-personnelles.md l. 46).

### N21.7 (4 pages)

- `N21.7-avis-de-violation-lu`
  - Ajout : avis marqué lu : le lecteur et l’instant de la lecture (donnees-personnelles.md l. 40).
- `N21.7-avis-de-violation-non-lu`
  - Ajout : fiche d’un avis : étapes datées, catégories et nombre approximatif de personnes et d’enregistrements de cette société seulement, conséquences, mesures, contact, et « Vous devrez peut-être la notifier à la CNIL dans les 72 heures. » (donnees-personnelles.md l. 40).
  - Ajout : « Marquer comme lu » : le lecteur et l’instant s’inscrivent au journal d’audit (donnees-personnelles.md l. 58).
- `N21.7-violations-signalees-aucune`
  - Ajout : état vide « Aucune violation signalée… » (étude 21, D6 ; donnees-personnelles.md l. 40).
- `N21.7-violations-signalees-liste`
  - Ajout : liste des avis : date, nature et état « Lu » ou « Non lu » ; chaque avis reste dans la page, avec sa documentation (donnees-personnelles.md l. 40).

### N21.8 (3 pages)

- `N21.8-apres-votre-depart-export-en-preparation`
  - Ajout : bandeau « Résiliée · conservation légale » et export complet « En préparation · prêt au plus tard le 15/12/2027 » (donnees-personnelles.md l. 47 ; outillage.md l. 73).
- `N21.8-apres-votre-depart-export-pret`
  - Ajout : export « Prêt » avec « Télécharger l’export complet » (outillage.md l. 73).
  - Ajout : choix « Garder jusqu’aux délais légaux » (par défaut) ou « Effacer maintenant », avec ce que chacun garde (donnees-personnelles.md l. 47).
- `N21.8-effacer-maintenant`
  - Ajout : fenêtre de confirmation : le nom de la société retapé et la double authentification ; l’attestation de départ est ensuite annoncée par e-mail (donnees-personnelles.md l. 47).

### N21.9 (1 page)

- `N21.9-pdf-attestation-de-depart`
  - Ajout : PDF daté : par catégorie, « Effacé le », « Gardé jusqu’au » et « Pourquoi » ; la ligne de la société et de ses établissements et les pièces propres de PILIQI gardées ; la signature de l’éditeur et l’uuid de l’attestation (donnees-personnelles.md l. 47 ; outillage.md l. 73).

### N21.10 (3 pages)

- `N21.10-contrat-de-sous-traitance-page-publique`
  - Ajout : contrat versionné : objet et durée, instructions et confidentialité, sous-traitants ultérieurs, aide, fin du contrat, audits (CG21.1 à CG21.6 ; donnees-personnelles.md l. 37).
- `N21.10-sous-traitants-de-piliqi-page-publique`
  - Ajout : liste publique : nom, service, lieu des données, depuis le ; hébergement chez Scaleway SAS à Paris, région fr-par ; aucun sous-traitant hors de l’Union européenne (donnees-personnelles.md l. 38 ; outillage.md l. 70).
  - Ajout : « Ce qui n’est pas un sous-traitant » : la plateforme agréée, destinataire que la société désigne ; l’antivirus, sur les serveurs de PILIQI (donnees-personnelles.md l. 38).
- `N21.10-sous-traitants-de-piliqi-page-publique-changement-annonce`
  - Ajout : liste publique : nom, service, lieu des données, depuis le ; hébergement chez Scaleway SAS à Paris, région fr-par ; aucun sous-traitant hors de l’Union européenne (donnees-personnelles.md l. 38 ; outillage.md l. 70).
  - Ajout : « Ce qui n’est pas un sous-traitant » : la plateforme agréée, destinataire que la société désigne ; l’antivirus, sur les serveurs de PILIQI (donnees-personnelles.md l. 38).
  - Ajout : changement annoncé trente jours avant : le nouveau sous-traitant et sa date (donnees-personnelles.md l. 37).

### N21.11 (8 pages)

- `N21.11-pieces-d-un-salarie-expire-cabinet`
  - Ajout : Le ZIP s’est effacé au septième jour : on le prépare de nouveau. (donnees-personnelles.md l. 56 ; donnees-personnelles.md l. 55).
- `N21.11-pieces-d-un-salarie-expire-societe`
  - Ajout : Le ZIP s’est effacé au septième jour : on le prépare de nouveau. (donnees-personnelles.md l. 56 ; donnees-personnelles.md l. 55).
- `N21.11-pieces-d-un-salarie-inconnu-cabinet`
  - Ajout : Le nom ne figure pas dans les pièces déposées : « Aucun salarié de ce nom dans les pièces déposées. » (donnees-personnelles.md l. 56 ; donnees-personnelles.md l. 55).
- `N21.11-pieces-d-un-salarie-inconnu-societe`
  - Ajout : Le nom ne figure pas dans les pièces déposées : « Aucun salarié de ce nom dans les pièces déposées. » (donnees-personnelles.md l. 56 ; donnees-personnelles.md l. 55).
- `N21.11-pieces-d-un-salarie-preparation-cabinet`
  - Ajout : Le ZIP est en préparation : la fenêtre se ferme, il reste dans la liste des exports. (donnees-personnelles.md l. 56 ; donnees-personnelles.md l. 55).
- `N21.11-pieces-d-un-salarie-preparation-societe`
  - Ajout : Le ZIP est en préparation : la fenêtre se ferme, il reste dans la liste des exports. (donnees-personnelles.md l. 56 ; donnees-personnelles.md l. 55).
- `N21.11-pieces-d-un-salarie-pret-societe`
  - Ajout : Le ZIP est prêt, valable sept jours. (donnees-personnelles.md l. 56 ; donnees-personnelles.md l. 55).
- `N21.11-pieces-d-un-salarie-saisie-cabinet`
  - Ajout : La fenêtre à remplir : un nom, des mois, les établissements employeurs. (donnees-personnelles.md l. 56 ; donnees-personnelles.md l. 55).

### EM21.1 (1 page)

- `EM21.1-email-demande-qui-echoit`
  - Ajout : objet « Une demande sur des données personnelles échoit le 11/12/2027 » ; le corps nomme la personne, les natures, l’échéance et « Ouvrir la demande » (donnees-personnelles.md l. 18 ; tableau-de-bord.md l. 53).

### EM21.2 (1 page)

- `EM21.2-email-violation-de-donnees`
  - Ajout : objet « PILIQI vous signale une violation de données » ; le corps dit ce qui est connu, la date, « Lire l’avis » et « Vous devrez peut-être la notifier à la CNIL dans les 72 heures. » (donnees-personnelles.md l. 40 ; donnees-personnelles.md l. 58).

### EM21.3 (2 pages)

- `EM21.3-email-demande-transmise-par-piliqi`
  - Ajout : objet « Une demande vous a été transmise par PILIQI » ; le corps nomme la personne et sa demande, dit que PILIQI n’a rien cherché et que la société répond (donnees-personnelles.md l. 59).
- `EM21.3-email-nouveau-sous-traitant`
  - Ajout : objet « Nouveau sous-traitant de PILIQI à partir du 02/01/2028 » : le nom, le service, la date, l’opposition et la résiliation sans frais (donnees-personnelles.md l. 37).

### EM21.4 (1 page)

- `EM21.4-email-attestation-de-depart`
  - Ajout : objet « Votre attestation de départ » ; le lien, désigné par l’uuid de l’attestation, est valable 30 jours (donnees-personnelles.md l. 47).


## Balayage des données du 14/12/2026

- Données fixes · SIREN 498 … 53 (numéro réel, masqué) → 004 981 270 (2 pages, dont 1 « tel qu’il est »).
- Images · 2 pages recapturées sur 2 modifiées (6 images, mêmes variantes qu’avant : clair et sombre à 1 280 et à 390 px, clair seul pour les pages « tel qu’il est », WebP sans perte, mêmes noms) : R21.1-menu-du-cabinet-donnees-personnelles, depart-R21.1-menu-du-cabinet-donnees-personnelles.

## Lot G (14/12/2026)

- Retirées de la revue : `F21.1-198-…`, `F21.1-202-…` et `F21.1-206-…`, sans redessin. L'onglet « Stock et occasions » du dossier (écrans 197 à 208) est retiré de l'espace du cabinet (R14.3), et le comptable ne voit ni le livre de police ni la pièce d'identité du vendeur (cabinets.md l. 21). Leurs images restent pour mémoire.
