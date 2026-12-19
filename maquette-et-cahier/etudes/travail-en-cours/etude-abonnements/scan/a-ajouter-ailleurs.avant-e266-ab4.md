# À ajouter ailleurs : pages hors des lots AB (19/12/2026)

Ces pages ne sont pas des pages d'abonnement (elles ne sont ni dans etude-v/passe-c/mesure/abonnements-exclus.txt ni dans le plan AB). Les questions QM182 à QM184 (questions.txt, option a) et le passage aux quatre formules les touchent. Chaque changement est écrit comme dans un plan : « avant » → « après », texte lu à l'écran de la page au commit c88b3302, et encore le même dans l'arbre de travail du 19/12/2026. Les originaux de la maquette unique (E, EM) et les pages de départ (« depart-… ») ne changent jamais.

## 1. W2 : N5.13, état « formule Légère » (texte corrigé pour le plan W)

La formule Légère n'existe plus. Les quantités proposées depuis le stock bas sont dans l'Étendue et dans la Complète (abonnements-formules.md l. 24 et l. 36), et le menu ne montre que les fonctions de la formule active (l. 42, QM181). L'état devient donc celui d'une société dans la Simple ou dans l'Essentielle. SAS Mobile Express reste dans la Complète.

Page renommée :

- images-module-05/N5.13-proposer-depuis-le-stock-bas-formule-legere.html devient images-module-05/N5.13-proposer-depuis-le-stock-bas-formule-essentielle.html.
- Changer le nom partout où W le cite : lots, nouveaux_ecrans, galerie de la partie 5, plan.md l. 231 et l. 749.

Changements :

- **Z140**, à la place de l'ancien texte : « Ajout · nouvel écran : fenêtre « Proposer depuis le stock bas » de la commande à Caisse Pro Solutions ; état « refus », la société dans la Simple ou l'Essentielle ; à 390 px : une ligne par produit ».
  - Règles : achats-et-stock.md l. 117 ; abonnements-formules.md l. 24, l. 36 et l. 42 (QM140, QM181).
- **Z141** : « Changé · sans fenêtre : la nouvelle commande de N5.12 seule, sans le lien “Proposer depuis le stock bas”, qu'aucune phrase ne remplace : la Simple et l'Essentielle n'ont pas les quantités proposées depuis le stock bas (QM140, QM181) ».
  - Règles : abonnements-formules.md l. 24, l. 36 et l. 42 ; données fixes proposées W6.
- **Z142** : le texte reste. Règles : achats-et-stock.md l. 117 ; abonnements-formules.md l. 24, l. 36 et l. 42 (QM140, QM181).
- **Z134, Z136, Z138 et Z139** : les textes restent. Règles : achats-et-stock.md l. 117 ; abonnements-formules.md l. 24 et l. 36 (QM140).

L'ancienne citation « abonnements.md l. 33 et l. 48 » ne vaut plus, parce que l. 33 est remplacée par abonnements-formules.md l. 36.

nouveaux_ecrans de cette page : `etat` passe à « refus (Simple ou Essentielle) ». Les autres champs restent.

QM140 du plan W :

- **Titre** : « « Proposer depuis le stock bas » dans la Simple et l'Essentielle (N5.13) ».
- **Option a** : « le lien « Proposer depuis le stock bas » n'est pas dans « Nouvelle commande », et aucune phrase ne le remplace. L'état N5.13-proposer-depuis-le-stock-bas-formule-essentielle est illustratif : il montre la nouvelle commande sans le lien (données fixes proposées W6). SAS Mobile Express reste dans la Complète (l. 188 ; données fixes proposées de l'étude des abonnements). »

Données fixes proposées W6, première puce :

- « **N5.13-proposer-depuis-le-stock-bas-formule-essentielle** : la nouvelle commande de Montreuil telle qu'elle serait si SAS Mobile Express était dans l'Essentielle (ou la Simple). Le lien « Proposer depuis le stock bas » n'y est pas, et aucune phrase ne le remplace (QM140, `abonnements-formules.md` l. 24, l. 36 et l. 42). L'état ne change pas la formule de la société, la Complète (l. 188). »

Plan W, plan.md l. 131 (C21) :

- « L'état Légère de N5.13 est illustratif (QM140) » devient « L'état Simple ou Essentielle de N5.13 est illustratif (QM140) ».
- La suite de C21 cite N24.10-descendre (W4). Cette page est abandonnée : ce qui se coupe en descendant se lit dans AB1, N24.10-changer-votre-formule-sous-la-complete.

## 2. QM182 : la facture K7Q2XD9M4PTH8WRC-000009 est payée le 15/10/2027

Page : images-module-1d/images-module-26-E26.6-journal-d-audit-heure-repetee.html. C'est la page à part de E26.6, dans le lot V6 du plan V. L'original images-module-26/E26.6 reste tel quel, comme E24.11 et E25.1.

Changement :

- Retiré · « 02/11/2027 10:31 Opérations Suspension levée (paiement reçu) La société (hors établissement) Le système Afficher » → rien ; « 02/11/2027 10:30 Opérations Facture de PILIQI réglée : K7Q2XD9M4PTH8WRC-000009, 235,20 € La société (hors établissement) S. Haddad Afficher » → rien ; « 02/11/2027 08:00 Opérations Société suspendue pour impayé La société (hors établissement) Le système Afficher » → rien.
- Pourquoi : -000009 (septembre 2027, échéance le 15/10/2027) est payée à son échéance (N24.2). Une suspension pour impayé tomberait le trentième jour après l'échéance, le 14/11/2027 (abonnements.md l. 77), jamais le 02/11/2027.
- Ligne de bande : « Retiré · les trois lignes du 02/11/2027 (suspension pour impayé, K7Q2XD9M4PTH8WRC-000009 réglée, suspension levée) : -000009 est payée le 15/10/2027, à son échéance (abonnements.md l. 77 ; QM182) ».
- Règles : abonnements.md l. 77 ; abonnements-formules.md l. 53 ; QM182.

Les lignes de 31/10/2027, celles de l'heure répétée, ne changent pas.

À relire en même temps : la même page et les originaux E24.11 et E26.6 montrent aussi, le 10/11/2027, « Moyen de paiement de l'abonnement retiré : prélèvement SEPA, compte ••••8802 », puis, le 15/11/2027, une carte •••• 4242 ajoutée. Or :

- les données fixes (l. 132) donnent à SAS Mobile Express le mandat PLQ-ME-000417, IBAN ••••1234 ;
- N24.8-prelevement-rejete montre le prélèvement de -000010 rejeté le 15/11/2027.

Aucune question ne le tranche encore. Ce n'est pas changé ici.

## 3. QM183 : cinq établissements ouverts pour SAS Mobile Express au 03/12/2027

Pages de l'espace de l'éditeur, hors de l'onglet « Abonnement ». L'onglet « Abonnement » de la fiche, N25.4-fiche-societe-validee-abonnement, est dans AB2.

images-module-25/N25.4-fiche-societe-validee.html (identité de la fiche) :

- Changé · « Établissements 4 » → « Établissements 5 ».
- Règles : donnees-fixes-des-images.md l. 116 et l. 174 ; QM183.
- Ligne de bande : « Changé · « Établissements 5 » : Paris 11e · Oberkampf, Montreuil · Croix-de-Chavaux, Vincennes · Château, Saint-Denis · Centre (ouvert le 12/11/2027) et Cayenne · Centre (QM183) ».

images-module-25/N25.4-fiche-societe-validee-etablissements.html (onglet « Établissements ») :

- Ajout · une ligne avant celle de Cayenne · Centre, de la même forme : « Saint-Denis · Centre SDE · 97400 Saint-Denis [SIRET] La Réunion [activités] Ouvert Version majeure 1 Suspendre cet établissement ».
- Le SIRET et les activités de SDE ne sont dans aucune ligne des données fixes : ils se fixent dans la ligne de QM183 des données fixes proposées avant le dessin. Le SIRET suit le SIREN 005 569 900, avec une clé de Luhn juste, et ne reprend ni 00011, ni 00029, ni 00037, ni 00045.
- Règles : donnees-fixes-des-images.md l. 26, l. 116 et l. 174 ; QM183.

## 4. QM184 : SAS Atelier Morel, J. Morel

« SARL Atelier Morel » devient « SAS Atelier Morel » sur les pages de l'espace de l'éditeur. Les originaux E et leurs pages de départ restent tels quels. Les e-mails de l'abonnement sont dans AB3. N25.16-vue-du-mois est dans AB2 : sa ligne « SARL Atelier Morel » y est refaite.

Règles de toutes les pages de cette partie : donnees-fixes-des-images.md l. 62 à 64 et l. 118 ; QM184.

| Page (images-module-25/) | Changements |
|---|---|
| N25.10-etat-levee.html | « Suspension de SARL Atelier Morel » → « Suspension de SAS Atelier Morel » ; « Procédure de l’éditeur · SARL Atelier Morel » → « Procédure de l’éditeur · SAS Atelier Morel » |
| N25.10-etat-mise-en-demeure-envoyee.html | les deux mêmes |
| N25.10-etat-prete-a-suspendre.html | les deux mêmes |
| N25.10-etat-suspendue.html | les deux mêmes |
| N25.10-suspension-levee.html | « Société SARL Atelier Morel · 001 122 332 » → « Société SAS Atelier Morel · 001 122 332 » |
| N25.12-journal-chaine-rompue.html | « Suspension levée SARL Atelier Morel » → « Suspension levée SAS Atelier Morel » |
| N25.12-journal-liste.html | « Suspension levée SARL Atelier Morel » → « Suspension levée SAS Atelier Morel » |
| N25.12-journal-ligne.html | « Société SARL Atelier Morel » → « Société SAS Atelier Morel » |
| N25.3-societes-liste.html | « SARL Atelier Morel 3f6ad9ee-1b2e… » → « SAS Atelier Morel 3f6ad9ee-1b2e… » |
| N25.4-fiche-societe-suspendue-editeur.html | les trois « SARL Atelier Morel » (en-tête, titre de la fiche, « Dénomination ») → « SAS Atelier Morel » |
| index.html (galerie de la partie 25) | la carte de N25.4-fiche-societe-suspendue-editeur : « La fiche de SARL Atelier Morel » → « La fiche de SAS Atelier Morel » |

La date de validation de SAS Atelier Morel suit QM152 a du plan W : le 11/01/2027, et aucune page ne change pour elle.
