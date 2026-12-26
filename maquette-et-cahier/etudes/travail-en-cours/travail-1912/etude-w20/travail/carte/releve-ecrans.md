# Passage à la carte : relevé des écrans (22/12/2026)

Maquette : `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours` (5999 pages lues). La maquette change pendant le relevé (lots W26, W27, W28) : relevé de l’état lu le 22/12/2026. Le fichier de décision a reçu la consigne « Stock » pendant le relevé : prise en compte.

## Comptes

- Écrans relevés un par un (version courante) : 232, dont 119 à modifier (115, puis 4 montants de facture de PILIQI vus par la critique), 27 qui attendent la page d’abonnement des cabinets (W28) et 86 sans changement d’image.
- Écrans vraiment nouveaux à dessiner : 23 ; dessins qui remplacent un écran existant (ou déjà prévu par W27) : 5.
- Anciennes versions gardées telles quelles : 61. Pages écartées : 234.
- Questions : 18.
- Familles par fonction (dernière partie) : les écrans qui portent chaque fonction ; leur image ne change pas pour une société qui a la fonction.

## Règles de lecture

- Modèle : la page v8 de l’éditeur, corrigée (caisse en option hors du plafond, cabinet à part, plus de 500 factures sur devis, ajout tout de suite et retrait au mois suivant, « Comptabilité » grisée au micro). La caisse en option est remplacée par decision-editeur.md l. 55 : la caisse est dans le forfait.
- Case « Stock » (consigne du 22/12) : `proposition-stock/abonnements-a-la-carte-v9-stock.html`, proposition montrée à l’éditeur, pas encore acceptée. « Stock et fidélité » y devient « Stock » (5 € HT, prix à confirmer) ; « Acheter et stocker » devient « Acheter » ; la remise de fidélité passe dans « Vendre » ; « Garder » est complété (fichiers préparés 7 jours, pièces sans limite de place, 10 Mo au plus par fichier) ; les lignes de caisse quittent le forfait. Une ligne n’est jamais à la fois dans le forfait et dans une case payante.
- « Partie » vient de `ecrans-par-partie.tsv` ; « déduite » quand la page n’y est pas.
- Les caisses (compte, prix, écrans N24.15 à N24.19 et les 160 pages touchées) sont dans l’étude W27 (`../W27/etude-ecrans.md`) ; la carte y ajoute : caisse hors du plafond de 79 €. Remplacé par decision-editeur.md l. 55 : la caisse est dans le forfait, sans prix.

## Écarts trouvés à corriger partout

- La maquette dit « de 30 à 490 », « au plus 490 », « plus de 510 » et « 500 ou plus / 500 factures ou plus » : les règles disent de 30 à 480 et « plus de 500 » (N13.5, N24.10, N24.11, N24.14, N24.1 formule propre et cabinet, N25.21, SP8).
- La v8 garde « Caisse sécurisée » et « Autant de caisses que vous voulez » dans le forfait et « 500 factures ou plus » : à corriger (décision du 22/12).
- Les factures d’acompte ne comptent pas (décision de l’éditeur du 19/12, écrite dans la v8 retenue) : à changer dans `abonnements-formules.md` (« Factures comptées », qui les compte) et dans SP8 (« Ce qui compte »).
- Montant de l’exemple Mobile Express : 245,00 € HT aujourd’hui ; à la carte avec toutes les fonctions, 1 compte compris : 79 + 4 × 20 + 12 × 5 + 36 = 255,00 € HT, et 355,00 € HT avec 5 caisses ouvertes (W27). La différence vient des comptes compris (1 au lieu de 3). TVA et TTC à recalculer, et tout ce qui reprend la facture (charges, TVA, CA3, écritures, e-mails, espace de l’éditeur).
- La consigne « Stock » (ajoutée au fichier de décision pendant le relevé) : la fonction « Stock et fidélité » devient « Stock », la remise de fidélité passe dans le forfait (`proposition-stock/abonnements-a-la-carte-v9-stock.html`) ; tous les écrans de choix, la page publique et la case « Le stock bas et la fidélité » de N24.11 suivent.
- Les états « hors abonnement » (refus d’une page, autorisations grisées, désignation d’un cabinet) n’ont jamais été dessinés : aucune page de la maquette ne les montre.

## Écrans nouveaux à dessiner (« remplace » : pas compté comme nouveau)

| N° | Écran | Départ | Ce qu’il montre |
|---|---|---|---|
| C01 | Fenêtre « Changer vos fonctions et vos options » (remplace `images-module-24/N24.10-changer-votre-formule-fenetre.html`) | images-module-24/N24.10-changer-votre-formule-fenetre.html | Forfait 13 €, neuf fonctions cochables avec prix et contenu, comptes (1 compris), établissements, factures, caisses, total en direct ; dès quand.  |
| C02 | La même, plafond de 79 € atteint | C01 | Total « 79,00 € HT, plafond atteint » ; les autres fonctions cochables ne coûtent rien de plus (Q10). |
| C03 | La même, « Charges » ajoutée d’elle-même | C01, clic sur « TVA en temps réel » ou « Comptabilité » | « Charges » cochée et verrouillée avec sa raison et son prix (geste d’affichage : aucun appel au serveur) ; décochée toutes deux, « Charges » repart sauf si cochée avant. |
| C04 | La même, « Comptabilité » grisée au micro | C01 (EI au régime micro) | Ligne grisée avec sa raison (« au régime micro, la loi vous en dispense ») ; non grisée si un régime réel est enregistré. |
| C04b | Premières étapes d’un micro-entrepreneur | images-module-24/N24.11-premieres-etapes-votre-formule.html | Les fonctions à l’inscription avec « Comptabilité » grisée. |
| C06 | Confirmation du retrait d’une fonction (remplace `images-module-24/N24.10-changer-votre-formule-sous-la-complete.html`) | C01, fonction décochée | Effet au 1er du mois suivant (à l’année : fin de l’année payée), ce qui reste lisible ; « Votre comptable » : date de fin du lien ; double authentification. |
| C08 | Page d’une fonction non prise, propriétaire | Adresse d’une page hors abonnement | « Cette fonction n’est pas dans votre abonnement. » et « Ajouter cette fonction » (Q7). |
| C08b | La même, autre compte | Adresse d’une page hors abonnement | Même message, sans bouton. |
| C10 | Fiche d’un devis sans « Devis en ligne » | Fiche d’un devis émis | Ni « Envoyer par e-mail » ni lien ; imprimer, remis en main propre. |
| C10b | Fiche d’une facture sans « Paiement par lien » | Fiche d’une facture à encaisser | Aucun lien de paiement. |
| C11 | Menu et tableau de bord de la société au forfait seul | images-module-24/E24.4-menu-societe-abonnement.html | Menu sans TVA, Charges, Trésorerie, Cabinet comptable ni comptabilité, ni stock (inventaire, commandes, état du stock) ; tableau de bord sans chiffres ni graphiques. Les objets d’occasion et le livre de police restent (Q17). |
| C11b | Menu d’un établissement au forfait seul | Tableau de bord d’un établissement | Menu sans « Charges », « Paiement en ligne », inventaire ni commandes ; tableau de bord sans chiffres clés ni stock bas. Les objets d’occasion et le livre de police restent (Q17). |
| C12 | Autorisations d’une fonction non prise | Fenêtre des autorisations d’un compte | Autorisations grisées « Hors de votre abonnement », gardées sans effet. |
| C13 | Premières étapes : choisir ses fonctions (remplace `images-module-24/N24.11-premieres-etapes-votre-formule.html`) | images-module-24/N24.11-premieres-etapes-votre-formule.html | Forfait d’office, fonctions à cocher, plafond, paiement, factures, établissements, comptes, caisses, total. |
| C14 | Invitation du cabinet : choisir ses fonctions (remplace `images-module-13/N13.5-invitation-du-cabinet.html`) | images-module-13/N13.5-invitation-du-cabinet.html | « Votre comptable » cochée d’office, les autres proposées avec ce qu’elles apportent au cabinet ; sans « Votre comptable », l’invitation attend. |
| C15 | Désigner un cabinet sans « Votre comptable » | « Cabinet comptable » d’une société sans la fonction (adresse ou demande) | « Le lien avec un cabinet est dans « Votre comptable ». » et « Ajouter « Votre comptable » ». |
| C15b | Demande de rattachement reçue sans « Votre comptable » | « À faire » de la société | « Ajouter « Votre comptable » et accepter » en un geste. |
| C16 | Dossier du cabinet : client sans « Charges » | Dossier d’un client lié, onglets « Charges » et « TVA » | Ce que le cabinet ne peut pas faire (valider les charges, déposer la CA3), sans rien dire du prix (Q12) ; avec W28. Sans « Comptabilité » : écran existant R16.1-synthese-tenue-hors-de-piliqi (Q14). |
| C17 | Page « Abonnement » au forfait seul | images-module-24/N24.1-abonnement-actif.html | 13 € HT, aucune fonction, « Ajouter des fonctions ». |
| C18 | Page « Abonnement » : fonction ajoutée en cours de mois | images-module-24/N24.1-abonnement-actif.html | Ligne de la fonction au jour près et plafond au prorata (Q6). |
| C19 | Validation : caisse proposée avec son prix (remplace l’écran prévu par W27) | images-module-24/N24.15-validation-ouvrir-la-caisse-de-vos-etablissements.html (prévu par W27) | Prévu par W27, pas dessiné au moment du relevé : 20 € HT par mois et par établissement, hors du plafond. |
| C20 | « Charges » en lecture seule après son retrait | Page « Charges » de la société | Charges, notes de frais et indemnités lisibles et téléchargeables, sans ajout ; bandeau et « Ajouter cette fonction ». |
| C21 | CA3 notées lisibles après le retrait de « TVA en temps réel » | Page « TVA » de la société | Déclarations déjà notées seules, sans TVA en temps réel. |
| C22 | « Comptabilité » en lecture seule après son retrait | Page « Comptabilité » de la société | Exercices et mois tenus lisibles et téléchargeables, exercice en cours « Tenue hors de PILIQI ». |
| C23 | Produits et factures d’achat sans la case « Stock » | Pages « Produits » et « Factures d’achat » d’un établissement « Revente d’articles » | Aucune quantité en stock, ni commande, inventaire, casse ou état du stock ; « Ajouter cette fonction » pour le propriétaire. |
| C24 | Stock en lecture seule après le retrait de la case | Page « Produits » et état du stock | Ce qui a été fait reste lisible et téléchargeable, sans geste nouveau. |
| C25 | « Trésorerie » sans « TVA en temps réel » | Page « Trésorerie » | Banque, espèces, factures à encaisser, sans TVA estimée. |
| C28 | Fenêtre « Ajouter [fonction] » | C08, « Ajouter cette fonction » | Prix en plus, total nouveau, effet tout de suite, payé au jour près, double authentification. |

## Écrans existants, par famille

## À modifier

### Abonnement : à faire et états

Montre : Écran avec un montant de facture de PILIQI (245,28 €), sans formule nommée.

Change : Montants des factures de PILIQI à recalculer ; le reste ne change pas.

- `images-module-1d/images-module-24-E24.2-societe-suspendue-pour-impaye-administrateur.html` (partie societe/tableau-de-bord, déduite de l’écran d’origine)
- `images-module-1d/images-module-24-E24.2-societe-suspendue-pour-impaye-proprietaire.html` (partie societe/tableau-de-bord, déduite de l’écran d’origine)

Montre : Écran avec un montant de facture de PILIQI (100,80 €), sans formule nommée.

Change : Montants des factures de PILIQI à recalculer ; le reste ne change pas.

- `images-module-1d/images-module-24-E24.3-societe-resiliee-factures-et-reactivation.html` (partie societe/abonnement, déduite de l’écran d’origine)
- `images-module-1d/images-module-25-E25.3-societe-revoquee.html` (partie societe/tableau-de-bord, déduite de l’écran d’origine)

### Abonnement d’un cabinet

Montre : Invitation d’un client (« Votre client paie son propre abonnement… le lien avec votre cabinet est dans la formule Complète, que PILIQI lui propose d’office »).

Change : « le lien avec votre cabinet est dans « Votre comptable », que PILIQI lui coche d’office » (Q4).

- `images-module-1d/images-module-24-R24.1-inviter-sur-piliqi-qui-paie.html` (partie cabinet/inviter-le-client, déduite de l’écran d’origine)
- `images-module-24/R24.1-dossiers-invitations-envoyees-qui-paie.html` (partie cabinet/dossiers)

### Changement de prix

Montre : Annonce « Le prix de la formule Complète passe à 84,00 € HT par mois le 01/04/2028 » (prix fictif).

Change : Le changement de prix porte sur le forfait, une fonction, le plafond ou une option : reprendre l’exemple fictif sur le plafond (79 → 84 €, « Prix fictif »), à confirmer (Q9).

- `images-module-1d/images-module-24-E24.6-a-faire-changement-de-prix.html` (partie societe/tableau-de-bord, déduite de l’écran d’origine)
- `images-module-24/N24.1-abonnement-prix-annonce.html` (partie societe/abonnement)
- `images-module-24/N24.8-changement-de-prix.html` (partie societe/tableau-de-bord)

### Choisir ses fonctions

Montre : Fenêtre : boutons Simple 13 / Essentielle 25 / Étendue 45 / Complète 79 et leurs descriptions, « Vos options » (établissements, comptes, factures « de 30 à 490 », « 500 ou plus, sur devis »), « Dès le 01/01/2028 : 235,00 € HT », double authentification.

Change : Redessiner : forfait 13 € + neuf fonctions cochables (dont « Stock », à la place de « Stock et fidélité », proposition v9 à confirmer) avec leur prix et ce qu’elles ajoutent, total en direct, plafond 79 €, « Charges » ajoutée d’elle-même, comptes (1 compris), établissements, factures (30 à 480, plus de 500 sur devis), caisses (W27), « Demander un devis ». Fonctions non prises : aucune formule proposée d’office.

- `images-module-24/N24.10-changer-votre-formule-fenetre.html` (partie societe/formules-et-fonctions ; nouveaux : C01, C02, C03, C04)

Montre : Fenêtre d’une société à formule propre : « Les quatre formules », « au plus 490 factures en plus », « plus de 510 ».

Change : Fenêtre à tarif propre (Q8) : mêmes cases de fonctions à ses prix ; « au plus 480 », « plus de 500 ».

- `images-module-24/N24.10-changer-votre-formule-formule-propre.html` (partie societe/formules-et-fonctions)

Montre : Refus de changer la formule depuis un poste reconnu.

Change : Même refus, textes sans « formule » (Q1).

- `images-module-24/N24.10-changer-votre-formule-refus-poste-reconnu.html` (partie societe/formules-et-fonctions)

Montre : Prendre plus de factures à l’année (Hôtel des Tilleuls, Complète, 805,80 € HT, hausse 7,27 €), « 500 ou plus ».

Change : Fenêtre aux fonctions à la place de la formule ; montants à recalculer ; « de 30 à 480 », « plus de 500 ».

- `images-module-24/N24.10-prendre-plus-de-factures-a-l-annee.html` (partie societe/abonnement)

### Comptabilité (formule nommée)

Montre : « … la loi lui demande une comptabilité, que PILIQI tient dans la Complète. » + « Changer votre formule et vos options » (version courante).

Change : « … que PILIQI tient avec la fonction « Comptabilité ». » ; bouton « Ajouter « Comptabilité » » (avec « Charges »).

- `images-module-11/N11.1-tenue-sortie-du-micro.html` (partie societe/tenue-de-l-exercice)

Montre : « la Complète la tient avec votre comptable. Choisissez la formule qui vous convient. »

Change : « PILIQI la tient avec la fonction « Comptabilité » ; « Votre comptable » pour la tenir avec lui. » ; bouton « Choisir vos fonctions ».

- `images-module-11/N11.15-a-faire-passage-au-reel-formule.html` (partie societe/tableau-de-bord)

### Conditions générales

Montre : Conditions avec le bandeau « La formule Complète passe à 84,00 € ».

Change : Bandeau sur l’élément qui change (Q9) et texte à la carte.

- `images-module-1d/images-module-24-E24.9-conditions-changent-prix.html` (partie societe/abonnement, déduite de l’écran d’origine)
- `images-module-2b/N24.9-apercu-pdf-conditions-generales-version-03-12-20.html` (partie site-public/conditions-generales)
- `images-module-2b/N24.9-apercu-pdf-version-acceptee-conditions-generales.html` (partie site-public/conditions-generales)

Montre : § 1 les quatre formules (13/25/45/79) et options, § 2 année, § 3 jours comptés, § 8 « chaque formule… garde le prix ».

Change : Réécrire : forfait, neuf fonctions et leurs prix, plafond, « Charges » ajoutée d’elle-même, caisse en option, comptes (1 compris), factures, ajout tout de suite / retrait au mois suivant, prix gardés 12 mois ; nouvelle version présentée au propriétaire.

- `images-module-1d/images-module-24-E24.9-conditions-generales-abonnement.html` (partie societe/abonnement, déduite de l’écran d’origine)
- `images-module-24/N24.9-apercu-pdf-version-conditions-generales.html` (partie societe/abonnement)

### E-mails d’abonnement

Montre : E-mail de la facture de PILIQI : 308,12 € TTC, factures au-delà.

Change : Montant à recalculer ; pas de formule nommée.

- `images-module-24/EM24.1-email-votre-facture-carte.html` (partie societe/abonnement)
- `images-module-24/EM24.1-email-votre-facture-prelevement.html` (partie societe/abonnement)

Montre : « Le prix de votre formule Complète change » ; 79 → 84 € HT ; abonnement 245 → 250 € HT.

Change : « Le prix [du forfait | de la fonction | du plafond] change » ; exemple fictif (Q9) ; montants à recalculer.

- `images-module-24/EM24.11-email-le-prix-change.html` (partie societe/abonnement)

Montre : Objet et texte « formule ou options changées » ; « 150 factures au lieu de 200… 235,00 € HT ».

Change : « fonctions ou options changées » : fonctions ajoutées et retirées, date, nouveau total ; montants à recalculer.

- `images-module-24/EM24.15-email-formule-ou-options-changees.html` (partie societe/formules-et-fonctions)

Montre : Année qui se renouvelle : 846,60 € HT, 1 015,92 € TTC.

Change : Montants à recalculer (plafond, comptes, caisse) ; ajouter la liste des fonctions (Q1).

- `images-module-24/EM24.16-email-annee-qui-se-renouvelle.html` (partie societe/abonnement)

Montre : E-mails de paiement : refus, retard, rappels, mise en demeure, suspension, réactivation (montants des factures).

Change : Montants à recalculer ; textes inchangés (la suspension laisse « clôturer vos caisses »).

- `images-module-24/EM24.2-email-paiement-refuse.html` (partie societe/abonnement)
- `images-module-24/EM24.3-email-facture-en-retard.html` (partie societe/abonnement)
- `images-module-24/EM24.4-email-rappel-facture-carte.html` (partie societe/abonnement)
- `images-module-24/EM24.4-email-rappel-facture.html` (partie societe/abonnement)
- `images-module-24/EM24.5-email-mise-en-demeure-resolution.html` (partie societe/abonnement)
- `images-module-24/EM24.5-email-mise-en-demeure.html` (partie societe/abonnement)
- `images-module-24/EM24.6-email-societe-suspendue-pour-impaye.html` (partie societe/abonnement)
- `images-module-24/EM24.7-email-societe-de-nouveau-active.html` (partie societe/abonnement)

### Espace de l’éditeur

Montre : Vue du mois des abonnements : montants par société (308,12, 294,00, 103,20, 199,70 €).

Change : Montants à recalculer ; aucune formule nommée dans les colonnes.

- `images-module-25/N25.16-virement-recu.html` (partie editeur/abonnements)
- `images-module-25/N25.16-vue-du-mois.html` (partie editeur/abonnements)

Montre : « Écrire une formule propre » (formule de base Étendue, « au plus 490 factures en plus », « plus de 510 »), fiche avec ou sans formule propre, geste à deux opérateurs.

Change : « Écrire un tarif propre » (Q8) : prix propres du forfait, des fonctions, du plafond ; factures « au plus 480 », « plus de 500 ».

- `images-module-25/N25.21-ecrire-formule-propre.html` (partie editeur/societes)
- `images-module-25/N25.21-fiche-abonnement-formule-propre-en-vigueur.html` (partie editeur/societes)
- `images-module-25/N25.21-fiche-abonnement-sans-formule-propre.html` (partie editeur/societes)
- `images-module-25/N25.21-geste-formule-propre-en-attente.html` (partie editeur/a-traiter)
- `images-module-25/N25.21-geste-formule-propre-refus-meme-operateur.html` (partie editeur/a-traiter)

Montre : Fiche : « Formule Complète · chaque mois ».

Change : « Forfait + [fonctions] · chaque mois », plafond, caisses.

- `images-module-25/N25.4-fiche-societe-validee-abonnement.html` (partie editeur/societes)

### Facture de PILIQI

Montre : Liste des factures de PILIQI (montants, reste dû).

Change : Montants à recalculer ; aucune formule nommée.

- `images-module-24/N24.2-factures-de-piliqi-avec-factures-avoir-et-reste-du.html` (partie societe/abonnement)

Montre : Facture ou avoir de PILIQI : lignes « Formule Complète · avec Mobile Express… », options ; facture de l’année « 12 mois × 79,00 € 948,00, −142,20 » ; montants.

Change : Lignes : forfait, une ligne par fonction à son prix, ligne « Plafond de 79 € » en déduction quand il joue (Q5), caisses par établissement, comptes au-delà de 1 ; hausse en cours de mois ou d’année au prorata (Q6) ; tous les montants à recalculer.

- `images-module-24/N24.6-avoir-de-piliqi.html` (partie societe/abonnement)
- `images-module-24/N24.6-facture-de-l-annee.html` (partie societe/abonnement)
- `images-module-24/N24.6-facture-de-piliqi-deux-territoires.html` (partie societe/abonnement)
- `images-module-24/N24.6-facture-factures-au-dela.html` (partie societe/abonnement)
- `images-module-24/N24.6-facture-hausse-en-cours-d-annee.html` (partie societe/abonnement)
- `images-module-25/N25.16-avoir-de-piliqi.html` (partie editeur/abonnements)
- `images-module-25/N25.16-facture-de-piliqi.html` (partie editeur/abonnements)

### Facture de PILIQI importée

Montre : Facture de PILIQI reçue (308,12 € TTC) à attribuer, à importer en charge de toute la société, ou gardée après le départ.

Change : Montant de la facture de PILIQI à recalculer ; « Importer en charge » seulement avec la fonction « Charges ».

- `images-module-1d/images-module-24-E24.7-a-attribuer-facture-de-piliqi.html` (partie societe/facture-electronique, déduite de l’écran d’origine)
- `images-module-1d/images-module-24-E24.7-importer-en-charge-facture-de-piliqi.html` (partie societe/facture-electronique)

### Inscription : validation

Montre : Après la validation : « compte la formule Complète… 99,00 € HT ».

Change : Le forfait et les fonctions choisies aux premières étapes, le total et la caisse (N24.15 de W27) ; montant à recalculer.

- `images-module-1d/images-module-24-E24.1-verification-validee-abonnement-administrateur.html` (partie societe/verification, déduite de l’écran d’origine ; nouveaux : C19)
- `images-module-1d/images-module-24-E24.1-verification-validee-abonnement-proprietaire.html` (partie societe/verification, déduite de l’écran d’origine ; nouveaux : C19)

### Invitation d’un cabinet

Montre : Page d’après l’invitation sans la Complète : Étendue 45, 65,00 € HT, invitation « En attente », première facture 54,51 € HT.

Change : Devient « sans « Votre comptable » » : fonctions prises, invitation en attente jusqu’à « Votre comptable » ; montants à recalculer.

- `images-module-13/N13.5-invitation-du-cabinet-votre-abonnement-commence-sans-la-complete.html` (partie societe/cabinet-comptable)

Montre : Page « Votre abonnement commence » : Complète 79 + Villeurbanne 20.

Change : Fonctions prises avec leur prix, plafond, caisses ; montants à recalculer.

- `images-module-13/N13.5-invitation-du-cabinet-votre-abonnement-commence.html` (partie societe/cabinet-comptable)

Montre : Page d’invitation : « Votre formule » (Complète d’office), « Ce qu’il vous faut », quatre formules, « l’invitation attend que vous preniez la Complète », 99,00 € HT, « 500 ou plus ».

Change : Choix des fonctions, « Votre comptable » cochée d’office (Q4), sans elle l’invitation attend ; « de 30 à 480 », « plus de 500 » ; montant à recalculer.

- `images-module-13/N13.5-invitation-du-cabinet.html` (partie societe/cabinet-comptable ; nouveaux : C14)

Montre : « Cabinet Exemple attend votre lien : le lien avec un cabinet est dans la Complète. » Boutons « Changer votre formule… » / « Refuser ».

Change : « … est dans « Votre comptable ». » ; bouton « Ajouter « Votre comptable » ».

- `images-module-24/N24.14-a-faire-cabinet-attend-votre-lien.html` (partie societe/tableau-de-bord)

Montre : Fenêtre : Complète cochée, « 99,00 € HT au lieu de 65,00 € HT », « En enregistrant, vous prenez la Complète, et l’invitation… devient votre lien ».

Change : Fenêtre des fonctions avec « Votre comptable » cochée ; « En enregistrant, vous ajoutez « Votre comptable », et l’invitation devient votre lien » ; montants à recalculer.

- `images-module-24/N24.14-changer-votre-formule-prendre-la-complete.html` (partie societe/formules-et-fonctions)

Montre : Dossiers du cabinet : « le lien avec votre cabinet est dans la formule Complète, que PILIQI lui propose d’office ».

Change : « … dans « Votre comptable », que PILIQI lui coche d’office ».

- `images-module-24/N24.14-dossiers-invitation-en-attente.html` (partie cabinet/dossiers)

Montre : « Vous avez pris la Complète : l’invitation… est devenue votre lien » ; « à la prise de la Complète ».

Change : « Vous avez ajouté « Votre comptable » : … » ; « à l’ajout de « Votre comptable » ».

- `images-module-24/N24.14-mon-cabinet-sarl-boulangerie-quais-avec-lien-ne.html` (partie societe/cabinet-comptable)

Montre : « son invitation attend que vous preniez la Complète… Votre formule et votre abonnement ne changent pas. »

Change : « … attend que vous ajoutiez « Votre comptable »… Votre abonnement ne change pas. »

- `images-module-24/N24.14-refuser-l-invitation-fenetre.html` (partie societe/cabinet-comptable)

### Page publique « Abonnements »

Montre : Toute la page : quatre formules (cartes, « Ce qu’il vous faut », calculateur, tableau ligne par ligne), comptes compris 1/2/3/3, « Un pas à chaque formule », cabinets « vous choisissez votre formule », « 500 factures ou plus », image « Abonnement ».

Change : Refaire la page à la carte (page v8 de l’éditeur) : forfait, neuf fonctions (la case « Stock » avec ses lignes, la remise de fidélité dans le forfait, proposition v9 à confirmer ; forfait : « Acheter » au lieu de « Acheter et stocker », « Garder » complété, « Chaque établissement chez lui : ses ventes, ses achats, sa numérotation », lignes de caisse ôtées), plafond, caisse en option (pas « Autant de caisses que vous voulez » dans le forfait), comptes, factures (plus de 500 sur devis), à l’année, « Ce qui compte » (ôter « et la facture d’acompte » : les acomptes ne comptent pas, décision du 19/12), cabinets : lien vers leur page (W28) ; calculateur réécrit ; image refaite.

- `site-public/SP8-abonnements.html` (partie site-public/abonnements)

### Page « Abonnement »

Montre : Page « Abonnement » : « Formule [nom] » et sa phrase, prix par mois ou à l’année, « avec 1 établissement, 3 comptes et 20 factures compris », vos options, lignes « Ce mois-ci », « Changer votre formule et vos options ». Vue de l’administrateur, sans bouton.

Change : Remplacer la formule par « Forfait » (13 € HT) et la liste des fonctions prises avec leur prix, avec la ligne du plafond de 79 € quand il joue ; « 1 compte compris » au lieu de 3 ; ajouter la caisse par établissement à caisse ouverte (20 € HT, W27), hors plafond ; renommer le bouton (Q1) ; recalculer tous les montants (HT, TVA, TTC). Phrase « Seul le propriétaire change la formule et les options. » à reformuler (Q1).

- `images-module-1d/images-module-24-N24.1-abonnement-vue-de-l-administrateur.html` (partie societe/abonnement, déduite de l’écran d’origine)

Montre : Page « Abonnement » : « Formule [nom] » et sa phrase, prix par mois ou à l’année, « avec 1 établissement, 3 comptes et 20 factures compris », vos options, lignes « Ce mois-ci », « Changer votre formule et vos options ». Payé à l’année (Hôtel des Tilleuls, Complète, 70,55 € HT par mois, 846,60 € HT).

Change : Remplacer la formule par « Forfait » (13 € HT) et la liste des fonctions prises avec leur prix, avec la ligne du plafond de 79 € quand il joue ; « 1 compte compris » au lieu de 3 ; ajouter la caisse par établissement à caisse ouverte (20 € HT, W27), hors plafond ; renommer le bouton (Q1) ; recalculer tous les montants (HT, TVA, TTC). Recalculer avec les 15 % sur le prix plafonné, les comptes au-delà de 1 et la caisse (à l’année moins 15 % : W27, QW27-1).

- `images-module-24/N24.1-abonnement-a-l-annee.html` (partie societe/abonnement)
- `images-module-24/N24.1-abonnement-annee-qui-se-renouvelle.html` (partie societe/abonnement)

Montre : Page « Abonnement » : « Formule [nom] » et sa phrase, prix par mois ou à l’année, « avec 1 établissement, 3 comptes et 20 factures compris », vos options, lignes « Ce mois-ci », « Changer votre formule et vos options ».

Change : Remplacer la formule par « Forfait » (13 € HT) et la liste des fonctions prises avec leur prix, avec la ligne du plafond de 79 € quand il joue ; « 1 compte compris » au lieu de 3 ; ajouter la caisse par établissement à caisse ouverte (20 € HT, W27), hors plafond ; renommer le bouton (Q1) ; recalculer tous les montants (HT, TVA, TTC).

- `images-module-24/N24.1-abonnement-actif.html` (partie societe/abonnement)
- `images-module-24/N24.1-abonnement-carte-expire.html` (partie societe/abonnement)
- `images-module-24/N24.1-abonnement-en-retard.html` (partie societe/abonnement)
- `images-module-24/N24.1-abonnement-mandat-revoque.html` (partie societe/abonnement)
- `images-module-24/N24.1-abonnement-paiement-echoue.html` (partie societe/abonnement)
- `images-module-24/N24.1-abonnement-poste-reconnu.html` (partie societe/abonnement)
- `images-module-24/N24.1-abonnement-resiliation-a-venir.html` (partie societe/abonnement)
- `images-module-24/N24.1-abonnement-resiliee.html` (partie societe/abonnement)
- `images-module-24/N24.1-abonnement-suspendue-par-l-editeur.html` (partie societe/abonnement)
- `images-module-24/N24.1-abonnement-suspendue-pour-impaye.html` (partie societe/abonnement)
- `images-module-24/N24.1-abonnement-suspension-annoncee.html` (partie societe/abonnement)

Montre : Page « Abonnement » : « Formule [nom] » et sa phrase, prix par mois ou à l’année, « avec 1 établissement, 3 comptes et 20 factures compris », vos options, lignes « Ce mois-ci », « Changer votre formule et vos options ». Bandeau du nombre de factures.

Change : Remplacer la formule par « Forfait » (13 € HT) et la liste des fonctions prises avec leur prix, avec la ligne du plafond de 79 € quand il joue ; « 1 compte compris » au lieu de 3 ; ajouter la caisse par établissement à caisse ouverte (20 € HT, W27), hors plafond ; renommer le bouton (Q1) ; recalculer tous les montants (HT, TVA, TTC). Le bandeau des factures ne change pas.

- `images-module-24/N24.1-abonnement-au-dela-du-nombre.html` (partie societe/abonnement)
- `images-module-24/N24.1-abonnement-nombre-de-factures-proche.html` (partie societe/abonnement)

Montre : Page « Abonnement » : « Formule [nom] » et sa phrase, prix par mois ou à l’année, « avec 1 établissement, 3 comptes et 20 factures compris », vos options, lignes « Ce mois-ci », « Changer votre formule et vos options ». Baisse à venir de la formule ou des options.

Change : Remplacer la formule par « Forfait » (13 € HT) et la liste des fonctions prises avec leur prix, avec la ligne du plafond de 79 € quand il joue ; « 1 compte compris » au lieu de 3 ; ajouter la caisse par établissement à caisse ouverte (20 € HT, W27), hors plafond ; renommer le bouton (Q1) ; recalculer tous les montants (HT, TVA, TTC). La baisse à venir devient « retrait à venir » d’une fonction (au 1er du mois suivant, ou à la fin de l’année payée), annulable ; si « Votre comptable » : la date de fin du lien.

- `images-module-24/N24.1-abonnement-baisse-a-venir.html` (partie societe/abonnement)

Montre : Formule propre à une société (SAS Logistique Rivage), 800 factures, « au plus 490 factures en plus », 320,00 € HT.

Change : « Formule propre » devient un tarif propre (Q8) : forfait, fonctions et plafond au prix écrit pour la société ; « au plus 480 factures en plus » (plus de 500 : sur devis).

- `images-module-24/N24.1-abonnement-formule-propre.html` (partie societe/formules-et-fonctions)

Montre : Fenêtres passer à l’année / revenir au mois : « la Complète, 79,00 € HT, avec 1 établissement, 3 comptes… », lignes « Formule Complète · avec… ».

Change : Remplacer la formule par « Forfait » (13 € HT) et la liste des fonctions prises avec leur prix, avec la ligne du plafond de 79 € quand il joue ; « 1 compte compris » au lieu de 3 ; ajouter la caisse par établissement à caisse ouverte (20 € HT, W27), hors plafond ; renommer le bouton (Q1) ; recalculer tous les montants (HT, TVA, TTC). 15 % sur le prix plafonné et sur la caisse (W27, QW27-1).

- `images-module-24/N24.13-passer-a-l-annee-fenetre.html` (partie societe/abonnement)
- `images-module-24/N24.13-revenir-au-mois-fenetre.html` (partie societe/abonnement)

### Paiement de l’abonnement

Montre : Fenêtres de paiement posées sur la page « Abonnement » (formule, prix, « Changer votre formule et vos options » visibles derrière) ; montants des factures de PILIQI.

Change : Le fond suit la nouvelle page « Abonnement » ; montants à recalculer ; la fenêtre elle-même ne change pas.

- `images-module-24/N24.3-fenetre-carte.html` (partie societe/abonnement)
- `images-module-24/N24.3-fenetre-code-incorrect.html` (partie societe/abonnement)
- `images-module-24/N24.3-fenetre-prelevement-sepa.html` (partie societe/abonnement)
- `images-module-24/N24.3-regler-maintenant-choix.html` (partie societe/abonnement)
- `images-module-24/N24.3-regler-maintenant-rien-a-payer.html` (partie societe/abonnement)
- `images-module-24/N24.3-regler-maintenant-virement.html` (partie societe/abonnement)

### Paiement par lien (formule nommée)

Montre : « Paiement en ligne » « demande la formule Complète ».

Change : « demande la fonction « Paiement par lien » ».

- `images-module-06/N6.11-ecran-page-retiree-sp16-aide-enregistrer-paiemen.html` (partie etablissement/caisse)
- `site-public/SP16-aide-enregistrer-un-paiement-recu.html` (partie site-public/aide)

### Premières étapes (inscription)

Montre : « la Simple, 13,00 € HT par mois, est choisie d’office », bouton « Choisir votre formule » (version courante).

Change : « le forfait, 13,00 € HT par mois, est choisi d’office » ; bouton « Choisir vos fonctions ».

- `images-module-1d/images-module-24-E24.8-premieres-etapes-rien-n-est-facture.html` (partie societe/tableau-de-bord, déduite de l’écran d’origine)

Montre : « Ce qu’il vous faut » (neuf cases), quatre formules à bouton radio, paiement, factures, établissements 2 dont 1 compris, comptes 3 compris, « 99,00 € HT (118,80 € TTC) par mois ».

Change : Redessiner : le forfait choisi d’office, puis les neuf fonctions cochables avec prix (« Stock » remplace « Le stock bas et la fidélité ») (plus de formule ni de « Ce qu’il vous faut »), « Comptabilité » grisée au micro, plafond, 1 compte compris, caisses ; montant à recalculer.

- `images-module-24/N24.11-premieres-etapes-votre-formule.html` (partie societe/tableau-de-bord ; nouveaux : C13, C04b)

### Retirer une fonction

Montre : Descendre sous la Complète : lien du cabinet qui finit, comptabilité en lecture seule, paiement par lien arrêté, CA3 déposée par vous.

Change : Devient la confirmation du retrait de fonctions (au mois suivant) : un bloc par fonction retirée (« Votre comptable » : « Le lien avec [cabinet] prendra fin le JJ/MM/AAAA. » ; « Comptabilité » : lecture seule ; « Paiement par lien » : liens déjà envoyés payables).

- `images-module-24/N24.10-changer-votre-formule-sous-la-complete.html` (partie societe/formules-et-fonctions ; nouveaux : C06)

### Résiliation

Montre : Résiliation : page « Abonnement » derrière la fenêtre (« Formule Complète »), textes « payé à l’année, fin de l’année payée ou plus tôt ».

Change : Fond à la carte ; à l’année, l’arrêt plus tôt reste permis (Q3) ; la fenêtre ne change pas sinon.

- `images-module-24/N24.4-resilier-a-l-annee.html` (partie societe/abonnement)
- `images-module-24/N24.4-resilier-date-future.html` (partie societe/abonnement)
- `images-module-24/N24.4-resilier-fenetre.html` (partie societe/abonnement)
- `images-module-24/N24.4-resilier-refus-code.html` (partie societe/abonnement)
- `images-module-24/N24.4-resilier-refus-nom.html` (partie societe/abonnement)
- `images-module-24/N24.4-resilier-refus-poste-reconnu.html` (partie societe/abonnement)

Montre : « reprend aujourd’hui dans la formule Complète, avec 1 compte en plus et 20 factures ».

Change : « reprend aujourd’hui avec votre forfait et ces fonctions : … » ; montant à recalculer.

- `images-module-24/N24.5-reactiver-fenetre.html` (partie societe/abonnement)

Montre : Refus de réactiver, posé sur la page « Abonnement » (Formule Complète, 84,00 € HT).

Change : La page « Abonnement » en fond suit la carte (forfait, fonctions, montants) ; le refus ne change pas.

- `images-module-24/N24.5-reactiver-refus-societe-effacee.html` (partie societe/abonnement)
- `images-module-24/N24.5-reactiver-refus-societe-revoquee.html` (partie societe/abonnement)

### Site public

Montre : « Quatre formules : 13 €, 25 €, 45 € ou 79 € HT… », « L’abonnement compte votre formule et vos options », image « Abonnement ».

Change : « Un forfait à 13 € HT par mois, et les fonctions que vous ajoutez, jamais plus de 79 € HT… » ; « votre forfait, vos fonctions et vos options » ; image refaite (W27 : la caisse n’est plus comprise) ; « achats et stock », « Encaisser : la caisse » : dire que le stock (case « Stock », proposition v9 à confirmer) et la caisse s’ajoutent au forfait.

- `site-public/SP1-accueil.html` (partie site-public/accueil)

Montre : « L’abonnement compte vos établissements… » (et la caisse sécurisée).

Change : « L’abonnement compte votre forfait, vos fonctions, vos établissements, vos comptes et vos factures » ; caisse (W27).

- `site-public/SP10-aide-et-contact.html` (partie site-public/aide-et-contact)

Montre : Page « Avec votre comptable » : comptabilité, charges validées, CA3 déposée par le cabinet ; aucune formule nommée.

Change : Ajouter « avec la fonction « Votre comptable » » ; charges validées avec « Charges », écritures avec « Comptabilité » (lien vers « Abonnements »).

- `site-public/SP13-avec-votre-comptable.html` (partie site-public/avec-votre-comptable)

Montre : Paiement par lien « dans la formule Complète » ; TVA en temps réel, charges, « Trésorerie », comptabilité et comptable présentés sans dire qu’ils s’ajoutent ; « Tout établissement a sa caisse sécurisée ».

Change : « avec la fonction « Paiement par lien » » ; dire que ces fonctions s’ajoutent au forfait (lien vers « Abonnements ») ; la caisse en option à 20 € (W27) ; « Le stock naît des achats » : « avec la fonction « Stock » » (proposition v9 à confirmer).

- `site-public/SP2-ce-que-fait-piliqi.html` (partie site-public/ce-que-fait-piliqi)

Montre : « Vous reprenez ce que les règles tiennent » : stock repris par l’inventaire d’ouverture, crédit de TVA, bilan d’ouverture, présentés comme compris.

Change : Dire la fonction de chacun : stock avec « Stock » (proposition v9 à confirmer), crédit de TVA avec « TVA en temps réel », bilan d’ouverture avec « Comptabilité » (lien vers « Abonnements ») ; le livre de police reste (Q17).

- `site-public/SP9-commencer.html` (partie site-public/commencer)

### Site public : caisse

Montre : « Tout établissement a sa caisse sécurisée, avec ses clôtures et son ticket Z » : la caisse présentée comme comprise.

Change : « Tout établissement a son registre sécurisé… même sans caisse au comptoir » ; la caisse en option à 20 € HT (dessin prévu par W27).

- `site-public/SP4-caisse-securisee.html` (partie site-public/caisse-securisee)

Montre : Restauration, hébergement : la caisse présentée comme comprise.

Change : « avec l’option Caisse de l’établissement » ; « un hôtel qui ne vend qu’en facture n’a pas besoin de la caisse » (dessin prévu par W27).

- `site-public/SP5-pour-votre-activite.html` (partie site-public/pour-votre-activite)

Montre : « …avec les archives signées de chaque caisse ».

Change : « …de chaque établissement » (W27).

- `site-public/SP7-securite-et-donnees.html` (partie site-public/securite-et-donnees)

### Établissements

Montre : « … et l’établissement compris dans votre formule ne changent pas. »

Change : « … compris dans votre forfait … ».

- `images-module-1b/N1.1-etablissements-indiquer-comme-principal.html` (partie societe/etablissements)
- `images-module-1b/N1.3-ne-plus-indiquer-etablissement-comme-principal-c.html` (partie societe/etablissements)

Montre : « 20,00 € HT par mois… comme chaque établissement en plus de celui que comprend votre formule ».

Change : « … de celui que comprend votre forfait » ; avec la caisse proposée et son prix (W27).

- `images-module-1d/images-module-24-E24.5-creation-derniere-etape-apres-la-validation.html` (partie societe/etablissements, déduite de l’écran d’origine)

Montre : Liste des établissements : « Compris dans votre formule · compté 31 jours ce mois » ou « celui que comprend votre formule ».

Change : « votre forfait » au lieu de « votre formule » ; puces de caisse (W27).

- `images-module-1d/images-module-24-E24.5-etablissements-compte-ce-mois.html` (partie societe/etablissements, déduite de l’écran d’origine)
- `images-module-24/N24.5-liste-etablissements-maison-ferrand-avec-nouvel.html` (partie societe/etablissements)

## Attendent la page des cabinets (W28)

### Abonnement d’un cabinet

Montre : Abonnement du cabinet (Cabinet Exemple) : formule, prix, fenêtres « Changer votre formule et vos options », passer à l’année, résilier, factures de PILIQI.

Change : Remplacé par la page d’abonnement dédiée aux cabinets (étude W28) : jamais de caisse ni de « Votre comptable » ; plus de formule. Rien à dessiner avant W28.

- `images-module-1d/images-module-24-N24.1-abonnement-cabinet-espace-du-cabinet.html` (partie societe/abonnement, déduite de l’écran d’origine)
- `images-module-1d/images-module-24-N24.1-abonnement-cabinet.html` (partie societe/abonnement, déduite de l’écran d’origine)
- `images-module-24/N24.1-fenetre-changer-votre-formule-vos-options-cabine-apres.html` (partie societe/formules-et-fonctions)
- `images-module-24/N24.1-fenetre-changer-votre-formule-vos-options-cabine.html` (partie societe/formules-et-fonctions)
- `images-module-24/N24.1-fenetre-passer-annee-cabinet-exemple-apres.html` (partie societe/abonnement)
- `images-module-24/N24.1-fenetre-passer-annee-cabinet-exemple.html` (partie societe/abonnement)
- `images-module-24/N24.1-fenetre-resilier-abonnement-cabinet-exemple-apres.html` (partie societe/abonnement)
- `images-module-24/N24.1-fenetre-resilier-abonnement-cabinet-exemple.html` (partie societe/abonnement)
- `images-module-24/N24.1-onglet-factures-piliqi-cabinet-exemple.html` (partie societe/abonnement)
- `images-module-24/N24.1-retrait-invitation-envoyee-cabinet-confirmation-apres.html` (partie cabinet/dossiers)
- `images-module-24/N24.1-retrait-invitation-envoyee-cabinet-confirmation.html` (partie cabinet/dossiers)
- `images-module-24/N24.2-fenetre-changer-moyen-paiement-cabinet-exemple.html` (partie societe/abonnement)

Montre : Accueil du cabinet avec le bandeau « Ajoutez un moyen de paiement à votre abonnement » ou l’entrée « Abonnement » ; aucune formule nommée.

Change : Suit la page d’abonnement des cabinets (W28).

- `images-module-1d/images-module-24-R24.2-accueil-du-cabinet-espace-du-cabinet.html` (partie cabinet/accueil, déduite de l’écran d’origine)
- `images-module-1d/images-module-24-R24.2-accueil-du-cabinet-menu-et-a-faire.html` (partie cabinet/accueil, déduite de l’écran d’origine)

Montre : Écran de l’espace du cabinet qui porte le bandeau ou l’entrée « Abonnement » du cabinet (aucune formule nommée).

Change : Aucun changement de formule à l’écran ; l’entrée et le bandeau suivent la page d’abonnement des cabinets (W28).

- `images-module-1d/images-module-25-R25.2-menu-du-cabinet-assistance-de-piliqi.html` (partie cabinet/accueil, déduite de l’écran d’origine)
- `images-module-1d/images-module-26-N26.2-maintenance-bandeau-cabinet.html` (partie editeur/maintenances, déduite de l’écran d’origine)
- `images-module-1d/images-module-26-N26.3-trop-de-demandes-cabinet.html` (partie commun/coquille-des-ecrans, déduite de l’écran d’origine)
- `images-module-1d/images-module-26-N26.4-connexion-cabinet-perdue.html` (partie commun/coquille-des-ecrans, déduite de l’écran d’origine)
- `images-module-1d/images-module-26-R26.1-menu-du-compte-du-cabinet-informations-legales.html` (partie commun/menu-du-compte, déduite de l’écran d’origine)
- `images-module-1d/images-module-26-R26.1-menu-du-compte-du-cabinet-ouvert.html` (partie commun/menu-du-compte, déduite de l’écran d’origine)
- `images-module-1d/images-module-26-R26.2-carte-de-notification-cabinet-ouverture-de-session.html` (partie commun/cloche, déduite de l’écran d’origine)
- `images-module-1d/images-module-26-R26.2-carte-de-notification-cabinet-trois-cartes.html` (partie commun/cloche, déduite de l’écran d’origine)
- `images-module-1d/images-module-26-R26.2-carte-de-notification-cabinet-une-carte.html` (partie commun/cloche, déduite de l’écran d’origine)
- `images-module-26/N26.2-cloche-ouverte-avec-sa-carte-vue-paul-r-membre-c.html` (partie commun/cloche)
- `images-module-26/N26.2-menu-compte-ouvert-vu-paul-r-membre-cabinet.html` (partie commun/menu-du-compte)
- `images-module-26/N26.2-palette-ctrl-k-ouverte-vue-claire-proprietaire-c.html` (partie commun/recherche)
- `images-module-26/N26.2-palette-ctrl-k-ouverte-vue-paul-r-membre-cabinet.html` (partie commun/recherche)

## Sans changement d’image

### Abonnement : à faire et états

Montre : Mention générique de l’abonnement (moyen de paiement, suspension, résiliation, départ, actes de l’éditeur).

Change : Aucune formule ni montant de facture de PILIQI à l’écran : rien à changer.

- `images-module-1d/images-module-2-S2-societe-resiliee.html` (partie societe/tableau-de-bord, déduite de l’écran d’origine)
- `images-module-1d/images-module-24-E24.2-societe-suspendue-par-l-editeur.html` (partie societe/tableau-de-bord, déduite de l’écran d’origine)
- `images-module-1d/images-module-24-E24.6-a-faire-moyen-de-paiement.html` (partie societe/tableau-de-bord, déduite de l’écran d’origine)
- `images-module-1d/images-module-24-E24.6-a-faire-plateforme-a-designer.html` (partie societe/tableau-de-bord, déduite de l’écran d’origine)
- `images-module-1d/images-module-24-E24.6-a-faire-retard-et-suspension.html` (partie societe/tableau-de-bord, déduite de l’écran d’origine) — à modifier : « 270,00 € dus » devient le reste dû de Mobile Express (consignes-ecrans.md, CARTE-6)
- `images-module-1d/images-module-24-E24.6-a-faire-vue-de-l-administrateur.html` (partie societe/tableau-de-bord, déduite de l’écran d’origine) — à modifier : « 270,00 € dus » devient le reste dû de Mobile Express (consignes-ecrans.md, CARTE-6)
- `images-module-1d/images-module-25-E25.2-societe-mise-en-demeure.html` (partie societe/tableau-de-bord, déduite de l’écran d’origine)
- `images-module-1d/images-module-25-E25.2-societe-suspendue-par-l-editeur-motif-proprietaire.html` (partie societe/tableau-de-bord, déduite de l’écran d’origine)
- `images-module-1d/images-module-25-E25.2-societe-suspension-levee.html` (partie societe/tableau-de-bord, déduite de l’écran d’origine)
- `images-module-1d/images-module-25-E25.7-etablissement-bandeau-suspendu.html` (partie societe/etablissements, déduite de l’écran d’origine)
- `images-module-1d/images-module-25-E25.8-a-faire-actes-de-l-editeur-administrateur.html` (partie societe/tableau-de-bord, déduite de l’écran d’origine)
- `images-module-1d/images-module-25-E25.8-a-faire-actes-de-l-editeur-proprietaire.html` (partie societe/tableau-de-bord, déduite de l’écran d’origine)
- `images-module-21/N21.10-contrat-de-sous-traitance-page-publique.html` (partie site-public/sous-traitance)
- `images-module-21/N21.8-apres-votre-depart-donnees-activite-effacees-il.html` (partie societe/donnees-personnelles)
- `images-module-21/N21.8-apres-votre-depart-export-en-preparation.html` (partie societe/donnees-personnelles)
- `images-module-21/N21.8-apres-votre-depart-export-pret.html` (partie societe/donnees-personnelles)
- `images-module-21/N21.8-effacer-maintenant.html` (partie societe/donnees-personnelles)
- `images-module-21/N21.9-pdf-attestation-de-depart.html` (partie societe/donnees-personnelles)
- `images-module-22/C21b.4-pdf-attestation-de-depart-garder-jusqu-aux-delais-legaux.html` (partie societe/donnees-personnelles)
- `images-module-24/F24.1-societe-suspendue-declaration-de-tva.html` (partie societe/tableau-de-bord)
- `images-module-24/N24-confirmation-verifie-apres-appel-alerte.html` (partie societe/tableau-de-bord) — à modifier : « 270,00 € dus » devient le reste dû de Mobile Express (consignes-ecrans.md, CARTE-4)
- `images-module-24/N24.8-plateforme-a-designer.html` (partie societe/tableau-de-bord)
- `images-module-24/N24.8-prelevement-rejete.html` (partie societe/tableau-de-bord)
- `images-module-24/N24.8-sans-moyen.html` (partie societe/tableau-de-bord)
- `images-module-24/N24.8-suspension-annoncee.html` (partie societe/tableau-de-bord)
- `images-module-25/EM25.9-email-l-etablissement-est-suspendu.html` (partie editeur/societes)
- `images-module-25/EM25.9-email-la-suspension-est-levee.html` (partie editeur/societes)
- `images-module-25/EM25.9-email-votre-societe-est-suspendue-par-l-editeur.html` (partie editeur/societes)

### Chiffres clés (famille)

Montre : Tableau de bord de la société (chiffres, TVA) rangé dans le dossier des abonnements.

Change : Rien sur la formule ; voir la famille « Chiffres clés » et « TVA ».

- `images-module-24/N5.9-annulation-nomination-administrateur.html` (partie societe/comptes)
- `images-module-24/N5.9-nomination-administrateur-gardee.html` (partie societe/comptes)
- `images-module-24/N9.8-chiffres-detailles-graphique-tableau-bord.html` (partie societe/tableau-de-bord)

### Conditions générales

Montre : Page des conditions ou de confidentialité : pas de texte de formule dans l’image.

Change : Rien à changer à l’image ; le texte de la partie « Abonnement » est réécrit avec E24.9 et N24.9.

- `images-module-2b/N11-conditions-generales.html` (partie site-public/conditions-generales)
- `images-module-2b/N2b-apercu-pdf-version-conditions-generales.html` (partie site-public/conditions-generales)

### E-mails d’abonnement

Montre : Carte qui expire, mandat, résiliation, rappel de plateforme, moyen de paiement changé : aucune formule ni montant de formule.

Change : Rien à changer.

- `images-module-24/EM24.10-email-rappel-designer-plateforme.html` (partie societe/abonnement)
- `images-module-24/EM24.10-email-resiliation-de-votre-abonnement.html` (partie societe/abonnement)
- `images-module-24/EM24.12-email-alerte-moyen-de-paiement-change.html` (partie societe/abonnement)
- `images-module-24/EM24.8-email-carte-expire-bientot.html` (partie societe/abonnement)
- `images-module-24/EM24.9-email-mandat-n-est-plus-valable.html` (partie societe/abonnement)

Montre : Nombre de factures (80 %, première au-delà).

Change : Rien à changer (forfait).

- `images-module-24/EM24.13-email-nombre-de-factures-proche.html` (partie societe/formules-et-fonctions)
- `images-module-24/EM24.14-email-premiere-facture-au-dela.html` (partie societe/formules-et-fonctions)

### Espace de l’éditeur

Montre : Statistiques (factures et tickets par jour et territoire) : aucune statistique par formule.

Change : Rien à changer pour la carte (W27 y ajoute les caisses).

- `images-module-25/N25.18-statistiques-jour.html` (partie editeur/statistiques)
- `images-module-25/N25.18-statistiques-refus-operateur.html` (partie editeur/statistiques)
- `images-module-25/N25.18-statistiques-territoires.html` (partie editeur/statistiques)

Montre : Fiche d’une société : onglet « Abonnement » non ouvert, ou abonnement résilié, sans formule nommée.

Change : Rien à changer.

- `images-module-25/N25.4-fiche-societe-attente.html` (partie editeur/societes)
- `images-module-25/N25.4-fiche-societe-close.html` (partie editeur/societes)
- `images-module-25/N25.4-fiche-societe-mise-en-demeure.html` (partie editeur/societes)
- `images-module-25/N25.4-fiche-societe-resiliee.html` (partie editeur/societes)
- `images-module-25/N25.4-fiche-societe-revoquee.html` (partie editeur/societes)
- `images-module-25/N25.4-fiche-societe-suspendue-editeur.html` (partie editeur/societes)
- `images-module-25/N25.4-fiche-societe-suspendue-impaye.html` (partie editeur/societes)
- `images-module-25/N25.4-fiche-societe-validee-comptes.html` (partie editeur/societes)
- `images-module-25/N25.4-fiche-societe-validee-etablissements.html` (partie editeur/societes)
- `images-module-25/N25.4-fiche-societe-validee-ouvertures.html` (partie editeur/societes)
- `images-module-25/N25.4-fiche-societe-validee-procedures.html` (partie editeur/societes)
- `images-module-25/N25.4-fiche-societe-validee-verification.html` (partie editeur/societes)
- `images-module-25/N25.4-fiche-societe-validee.html` (partie editeur/societes)

### Facture de PILIQI

Montre : Liste vide des factures de PILIQI.

Change : Rien à changer.

- `images-module-24/N24.2-factures-de-piliqi-vide.html` (partie societe/abonnement)

### Facture de PILIQI importée

Montre : Facture de PILIQI à attribuer ou factures de PILIQI après le départ, sans montant ni formule.

Change : Rien à l’image (la règle « sans charges » d’abonnements.md, sur les factures de PILIQI, devient « sans la fonction Charges »).

- `images-module-1d/images-module-24-E24.10-apres-votre-depart-factures-de-piliqi.html` (partie societe/donnees-personnelles, déduite de l’écran d’origine) — à modifier : « 50,40 € TTC restent dus » se recalcule pour Troc Multimédia (consignes-ecrans.md, CARTE-6)
- `images-module-1d/images-module-24-E24.7-a-attribuer-importer-en-charge-de-toute-la-societe.html` (partie societe/facture-electronique, déduite de l’écran d’origine)
- `images-module-1d/images-module-24-E24.7-a-attribuer-sans-le-bouton.html` (partie societe/facture-electronique, déduite de l’écran d’origine)

### Factures comptées

Montre : « Abonnement · 16 factures sur les 20 de votre forfait ce mois-ci. »

Change : Texte gardé (le forfait existe).

- `images-module-24/N24.12-a-faire-nombre-de-factures.html` (partie societe/tableau-de-bord)

### Invitation d’un cabinet

Montre : « À faire » après le refus, sans entrée de l’invitation.

Change : Rien à changer.

- `images-module-24/N24.14-faire-apres-refus-sans-entree-avec-invitation-ca.html` (partie societe/tableau-de-bord)

### Journal d’audit

Montre : Journal d’audit : lignes d’abonnement (résiliation, moyen de paiement, réactivation).

Change : Aucune ligne de formule ; rien à changer (les lignes « fonction ajoutée / retirée » viennent avec les gestes).

- `images-module-1d/images-module-1b-E1.1-journal-d-audit-export-en-preparation.html` (partie societe/journal-d-audit)
- `images-module-1d/images-module-1b-E1.1-journal-d-audit-menu-d-export.html` (partie societe/journal-d-audit)
- `images-module-1d/images-module-1b-E1.1-journal-d-audit-periode-et-export.html` (partie societe/journal-d-audit)
- `images-module-1d/images-module-24-E24.11-journal-d-audit-abonnement.html` (partie societe/journal-d-audit, déduite de l’écran d’origine)
- `images-module-1d/images-module-25-E25.1-journal-d-audit-actes-de-l-editeur.html` (partie societe/journal-d-audit, déduite de l’écran d’origine)
- `images-module-1d/images-module-25-E25.1-journal-d-audit-intervention-de-l-editeur.html` (partie societe/journal-d-audit, déduite de l’écran d’origine)

### Menus

Montre : Menu complet de l’espace de la société (toutes les fonctions).

Change : Image gardée pour une société qui a tout ; ajouter le menu d’une société au forfait seul (C11).

- `images-module-1d/images-module-24-E24.4-menu-societe-abonnement.html` (partie societe/abonnement, déduite de l’écran d’origine ; nouveaux : C11)

### Page « Abonnement »

Montre : Refus « Abonnement » pour un compte sans accès.

Change : Aucun texte de formule : rien à changer.

- `images-module-1d/images-module-24-N24.1-abonnement-compte-sans-acces.html` (partie societe/abonnement, déduite de l’écran d’origine)

### Paiement de l’abonnement

Montre : Retour du prestataire d’encaissement.

Change : Rien à changer (montant 270,00 € d’une facture déjà émise, à aligner sur l’exemple).

- `images-module-24/N24.9-enregistrement-en-cours.html` (partie societe/abonnement)
- `images-module-24/N24.9-moyen-enregistre.html` (partie societe/abonnement)
- `images-module-24/N24.9-moyen-refuse.html` (partie societe/abonnement)
- `images-module-24/N24.9-paiement-en-cours-de-confirmation.html` (partie societe/abonnement)
- `images-module-24/N24.9-rien-enregistre.html` (partie societe/abonnement)

### Premières étapes (inscription)

Montre : Premières étapes d’une société invitée : pas de choix de formule.

Change : Rien à changer à l’image (le choix des fonctions se fait sur la page de l’invitation).

- `images-module-24/N24.11-societe-invitee-par-son-cabinet.html` (partie societe/tableau-de-bord)

### Site public

Montre : Page publique sans formule ni prix (inscription, démonstration, état du service, aide).

Change : Rien à changer pour la carte (SP11 : entrée « sans caisse » de W27).

- `site-public/SP11-demonstration.html` (partie site-public/demonstration)
- `site-public/SP12-etat-du-service.html` (partie hors liste, hors liste)
- `site-public/SP14-aide-page-introuvable.html` (partie site-public/aide)
- `site-public/SP14-aide-recherche-sans-reponse.html` (partie site-public/aide)
- `site-public/SP14-aide.html` (partie site-public/aide)

Montre : Page publique sans formule nommée (facture électronique, aide, cabinets).

Change : Rien à changer pour la carte ; SP6 : lien vers la page d’abonnement des cabinets (W28).

- `site-public/SP15-aide-emettre-les-factures-repetees.html` (partie site-public/aide)
- `site-public/SP3-facture-electronique.html` (partie site-public/facture-electronique)
- `site-public/SP6-cabinets.html` (partie site-public/cabinets)

### Établissements

Montre : Écran des établissements : « compté dans votre abonnement », dernier jour compté, sans formule.

Change : Aucune formule à l’écran ; la caisse de l’établissement est traitée par W27.

- `images-module-1d/images-module-24-E24.5-creation-derniere-etape-avant-la-validation.html` (partie societe/etablissements, déduite de l’écran d’origine)
- `images-module-1d/images-module-24-E24.5-fermer-un-etablissement-fenetre.html` (partie societe/etablissements, déduite de l’écran d’origine)
- `images-module-1d/images-module-24-E24.5-rouvrir-un-etablissement-fenetre.html` (partie societe/etablissements, déduite de l’écran d’origine)
- `images-module-24/N24.5-liste-etablissements-maison-ferrand-apres-fermet.html` (partie societe/etablissements)
- `images-module-24/N24.5-liste-etablissements-maison-ferrand-apres-reouve.html` (partie societe/etablissements)
- `images-module-24/N24.5-liste-etablissements-maison-ferrand-avec-nouvel-2.html` (partie societe/etablissements)

## Questions

- **Q1. Quel nom remplace « formule » dans les écrans (bouton « Changer votre formule et vos options ») ?** Option recommandée (décision de Claude, option recommandée) : « Changer vos fonctions et vos options » ; « votre abonnement », « votre forfait et vos fonctions ». Écrans : toute la page « Abonnement », N11, EM24.15, N24.10
- **Q2. Le compte compris dans le forfait est-il en plus de celui du propriétaire ?** Option recommandée (décision de Claude, option recommandée) : Oui, comme aujourd’hui (la v8 calcule ainsi : contenu de l’Essentielle 26 €). Écrans : N24.1, SP8
- **Q3. À l’année, la v8 dit que l’arrêt prend effet à la fin de l’année payée ; les règles permettent aussi un arrêt plus tôt, sans remboursement. Que garder ?** Option recommandée (décision de Claude, option recommandée) : Les règles (arrêt plus tôt permis, comme SP8). Écrans : N24.4, E24.9, SP8
- **Q4. Invitation d’un cabinet : quelles fonctions cochées d’office, à la place de « la Complète d’office » ?** Option recommandée (décision de Claude, option recommandée) : « Votre comptable » seule ; « Charges », « TVA en temps réel » et « Comptabilité » proposées avec ce qu’elles apportent au cabinet. Écrans : N13.5, N24.11, R24.1, N24.14
- **Q5. Sur la facture de PILIQI, comment montrer le plafond de 79 € ?** Option recommandée (décision de Claude, option recommandée) : Une ligne par fonction à son prix, puis une ligne « Plafond : −X € ». Écrans : N24.6, N25.16, N24.1
- **Q6. Une fonction ajoutée en cours de mois : comment compter le plafond ?** Option recommandée (décision de Claude, option recommandée) : Au jour près : chaque jour, le forfait et les fonctions de ce jour, au plus 79 € ÷ les jours du mois. Écrans : N24.1, N24.6
- **Q7. Quel message pour une fonction non prise (aujourd’hui « Cette fonction est dans la formule [nom]. ») ?** Option recommandée (décision de Claude, option recommandée) : « Cette fonction n’est pas dans votre abonnement. » avec « Ajouter cette fonction » pour le propriétaire. Écrans : C08, C08b
- **Q8. Que devient la « formule propre » au-delà de 500 factures ?** Option recommandée (décision de Claude, option recommandée) : Un tarif propre : prix du forfait, des fonctions, du plafond et des factures écrits pour la société par deux opérateurs. Écrans : N25.21, N24.1 et N24.10 formule propre
- **Q9. La maquette annonce un prix fictif (Complète 79 → 84 €). Sur quoi le reporter ?** Option recommandée (décision de Claude, option recommandée) : Sur le plafond, 79 → 84 €, toujours marqué « Prix fictif ». Écrans : EM24.11, N24.8, E24.6, N24.9, N24.1 prix annoncé
- **Q10. Plafond atteint, les fonctions non cochées sont-elles ajoutées d’elles-mêmes ?** Option recommandée (décision de Claude, option recommandée) : Non : la société les coche si elle les veut, l’écran dit « 0 € de plus ». Écrans : C02
- **Q11. La « Banque » (relevés importés) sert à la « Trésorerie » et à la « Comptabilité » : avec laquelle ?** Option recommandée (décision de Claude, option recommandée) : Import et solde avec l’une ou l’autre ; lettrage et rapprochement avec « Comptabilité » seule. Écrans : pages « Banque » de la société
- **Q12. La CA3 déposée par le cabinet demande-t-elle aussi « TVA en temps réel » chez le client ? La v8 la liste sous cette fonction, sa note du 19/12 ne demande que « Votre comptable » et « Charges ».** Option recommandée (décision de Claude, option recommandée) : Non : « Votre comptable » et « Charges » suffisent au cabinet. Écrans : C16, dossier du cabinet, SP8
- **Q13. Grise-t-on aussi d’autres fonctions qui ne servent à rien, comme la « TVA en temps réel » d’une société en franchise en base ? La décision du 22/12 ne cite que « Comptabilité » au micro ; W27 (QW27-6) recommande de griser chaque ligne inutile.** Option recommandée (décision de Claude, option recommandée) : Oui : griser avec sa raison une fonction qui ne sert pas ce jour-là (franchise en base sans sortie à venir pour « TVA en temps réel »), sans la bloquer pour le reste (QW27-6). Écrans : C01, C04, C04b, C13
- **Q14. Client lié à un cabinet sans la fonction « Comptabilité » : que fait le cabinet dans le dossier ?** Option recommandée (décision de Claude, option recommandée) : Comme un exercice « Tenue hors de PILIQI » aujourd’hui (écran R16.1-synthese-tenue-hors-de-piliqi). Écrans : dossier du cabinet, C16
- **Q15. La case « Stock » coûte-t-elle 5 € HT par mois, le prix de la case « Stock et fidélité » qu’elle remplace ?** Option recommandée (décision de Claude, option recommandée) : Oui, 5 € HT par mois, jusqu’à la réponse de l’éditeur. Écrans : C01, C13, SP8, N24.11
- **Q16. Case « Stock » ajoutée par une société qui achète déjà : comment part le stock ?** Option recommandée (décision de Claude, option recommandée) : Par un inventaire d’ouverture, ouvert à l’ajout de la case (aujourd’hui fermé dès la première vente d’un produit suivi). Écrans : C23, « Inventaire d’ouverture »
- **Q17. Sans la case « Stock », que deviennent les objets d’occasion et le livre de police ?** Option recommandée (décision de Claude, option recommandée) : Ils restent dans le forfait avec leur suivi objet par objet : la loi l’impose. Écrans : C23, « Livre de police », « Stock et occasions »
- **Q18. Sans la case « Stock », que font « Comptabilité » (stock de clôture, N11.9) et « Chiffres clés » (marge brute au coût de sortie du grand livre du stock) ?** Option recommandée (décision de Claude, option recommandée) : La valeur du stock de clôture se saisit à la main, comme pour les matières premières ; le graphique de marge brute des articles suivis ne s’affiche pas (les objets d’occasion gardent leur marge). Écrans : N11.9-valider-le-stock, « Clôture de l’exercice », tableaux de bord

## Familles par fonction

Écrans courants qui portent chaque fonction (hors anciennes versions et pages « avant »). Pour une société sans la fonction, l’entrée de menu et les boutons disparaissent (ou la page reste en lecture après un retrait) ; les images à ajouter sont dans « Écrans nouveaux ».

### TVA en temps réel (8 € HT par mois) : 164 pages

Sans elle : pas de page « TVA » ni de bloc TVA au tableau de bord (les réglages fiscaux restent dans la base) ; « Charges » s’ajoute avec elle ; après retrait, les CA3 notées restent lisibles.

Dont 28 pages de dossier du cabinet (onglet de la fonction) : `images-module-14/N14.4-lien-sans-tous-les-etablissements.html`, `images-module-14/N14.4-tva-sur-la-marge-cabinet.html`, `images-module-14/N14.4-ventes-dans-l-union-et-e-reporting-cabinet.html`, `images-module-14/N14.5-guichet-unique-oss-cabinet.html`, `images-module-17/N17.1-tva-dossier-non-lie-apres-note-depot-ca3-etat-de.html`, `images-module-17/R17.1-tva-a-preparer.html`, `images-module-17/R17.1-tva-accord-donne.html`, `images-module-17/R17.1-tva-collaboratrice-prepare-sans-valider.html`, `images-module-17/R17.1-tva-dossier-non-lie.html`, `images-module-17/R17.1-tva-envoyee-pour-accord.html`, `images-module-17/R17.1-tva-lettre-de-mission-non-signee.html`, `images-module-17/R17.1-tva-lien-partiel.html`, `images-module-17/R17.1-tva-lien-termine.html`, `images-module-17/R17.1-tva-noter-le-depot.html`, `images-module-17/R17.1-tva-preparee.html`, `images-module-17/R17.1-tva-rectificative-a-la-baisse.html`, `images-module-17/R17.1-tva-rectificative-apres-la-date-limite.html`, `images-module-17/R17.1-tva-rejetee-apres-l-echeance.html`, `images-module-17/R17.1-tva-rejetee.html`, `images-module-17/R17.1-tva-relance-envoyee.html`, `images-module-17/R17.1-tva-remplace-un-depot.html`, `images-module-17/R17.1-tva-sans-chef-de-mission.html`, `images-module-17/R17.1-tva-sans-signataire.html`, `images-module-17/R17.1-tva-societe-suspendue.html`, `images-module-17/R17.1-tva-teletransmise.html`, `images-module-17/R17.1-tva-trimestrielle-marge-et-ventes-dans-l-union.html`, `images-module-26b/F14.11a-R17.1-tva-preparee.html`, `images-module-26b/F26.22-R17.1-tva-lien-termine.html`

- `images-module-03/` : F3.15-tva-de-la-societe-echeance-vers-le, N3.5-saisie-ou-modification-credit-tva-depart-societe-apres, N3.5-saisie-ou-modification-credit-tva-depart-societe
- `images-module-05/` : N5.9-achats-a-verifier-cest-verifie, N5.9-achats-a-verifier-liste, N5.9-carte-achats-a-verifier
- `images-module-07/` : N7.15-declaration-guichet-unique-paiement-note, N7.15-declaration-oss-deposee, N7.15-declaration-oss-en-retard, N7.15-declaration-oss-noter-le-depot, N7.15-declaration-oss-noter-le-paiement, N7.15-declaration-oss-prete, N7.15-guichet-unique-oss, N7.8-ventes-a-distance-approche-du-seuil, N7.8-ventes-a-distance-inscrite-au-guichet-unique, N7.8-ventes-a-distance-lecture, N7.8-ventes-a-distance-noter-l-inscription, N7.8-ventes-a-distance-noter-la-fin-de-l-inscription, N7.8-ventes-a-distance-seuil-depasse, N7.8-ventes-a-distance, N7.8-ventes-distance-fin-inscription-notee, N7.9-ventes-dans-l-union-aucune-vente, N7.9-ventes-dans-l-union
- `images-module-10/` : C10.3-tva-ca3-avoirs-en-b5-et-ligne-21, E10.3-tva-ecart-avec-la-note, E10.3-tva-sans-cabinet, E10.3-tva-societe-suspendue, F10.1-tva-lignes-de-la-ca3-en-euros, F10.10-tva-regles-appliquees, F10.2-tva-declaration-calculee-depuis-vos-pieces, F10.3-tva-estimation-unique, F10.4-tva-ligne-26-remboursement-demande, N10.1-noter-une-ca3-credit, N10.1-noter-une-ca3-nouvelle-note, N10.1-noter-une-ca3-refus-26-27, N10.1-noter-une-ca3-refus-date, N10.1-noter-une-ca3-refus-due-et-credit, N10.1-noter-une-ca3-sous-le-seuil, N10.1-noter-une-ca3-tva-due, N10.2-aucune-demande, N10.2-decision-notee, N10.2-fenetre-noter-la-decision, N10.2-fenetre-parts-differentes, N10.2-fenetre-periode-sans-la-part, N10.2-janvier-credit-de-l-annee, N10.2-remboursement-demande, N10.2-remboursement-sous-le-seuil, N10.2-societe-suspendue, N10.3-annulation-nomination-administrateur, N10.3-fenetre-corriger-avec-un-motif, N10.3-fenetre-modifier-credit-tva-depart-apres, N10.3-fenetre-modifier-credit-tva-depart, N10.3-fenetre-previsionnel, N10.3-immobilisations, N10.3-nomination-administrateur-gardee, N10.3-prorata-definitif-a-confirmer, N10.3-prorata-en-cours, N10.3-prorata-premiere-annee, N10.3-prorata-regularisation-en-baisse
- `images-module-11/` : F11.5-valeur-negative-des-graphiques, F11.6-achats-ht-du-mois, N11.11-page-tableau-bord-societe-micro-entrepreneur-sar
- `images-module-13/` : R13.1-credit-de-tva-de-depart-societe-du-cabinet-apres, R13.1-credit-de-tva-de-depart-societe-du-cabinet
- `images-module-14/` : N14.2-fenetre-corriger-credit-tva-depart-avec-motif-ob-apres, N14.2-fenetre-corriger-credit-tva-depart-avec-motif-ob, N14.2-tva-apres-confirmer-credit-bandeau-verifier-reti, N14.2-tva-ca3-notee-vue-expert-comptable-declare
- `images-module-17/` : F17.2-F17.3-F17.4-081-tva-du-mois, N17.1-saisie-ou-modification-credit-tva-societe-son-pr-apres, N17.1-saisie-ou-modification-credit-tva-societe-son-pr, N17.4-correction-credit-tva-depart-champ-edition-apres, N17.4-correction-credit-tva-depart-champ-edition, N17.4-modification-credit-tva-depart-expert-comptable-apres, N17.4-modification-credit-tva-depart-expert-comptable, N17.8-accord-sur-la-ca3-compte-et-montant, N17.8-accord-sur-la-ca3-paiement-partiel, N17.8-accord-sur-la-ca3-sans-compte, N17.8-accord-sur-une-rectificative-a-la-baisse
- `images-module-1d/` : images-module-03-E3.10-tva-societe-jour-de-depot-non-saisi, images-module-03-E3.10-tva-societe-sans-tva, images-module-03-E3.10-tva-societe-simplifie-jusqu-a-la-cloture, images-module-03-E3.5-menu-de-la-societe-version-des-regles, images-module-03-E3.8-a-faire-franchise-documents-et-versions, images-module-03-E3.8-a-faire-regimes-et-exercice, images-module-07-E7.9-tableau-de-bord-de-la-societe-a-faire, images-module-07-E7.9-tva-de-la-societe-guichet-unique, images-module-07-E7.9-tva-de-la-societe-ventes-dans-l-union, images-module-09-E9.8-a-faire-de-la-societe-non-connectee, images-module-09-E9.8-a-faire-de-la-societe, images-module-09-E9.8-a-faire-nomination-deja-decidee, images-module-10-E10.3-a-faire-ca3-non-deposee, images-module-10-E10.3-a-faire-ca3-sans-majoration, images-module-10-E10.3-a-faire-janvier, images-module-10-E10.3-tva-copiee-du-cabinet, images-module-10-E10.3-tva-ligne-19-immobilisations, images-module-10-E10.3-tva-lignes-de-la-ca3, images-module-10-E10.3-tva-regularisation-et-retard, images-module-10-E10.3-tva-remboursement-forfaitaire-agricole, images-module-10-E10.3-tva-simplifie-agricole, images-module-11-E11.5-accueil-de-la-societe-fin-d-annee, images-module-11-E11.5-accueil-de-la-societe, images-module-12-E12.6-a-faire-demenagement, images-module-14-E14.2-noter-une-ca3, images-module-14-E14.2-tva-credit-a-verifier, images-module-14-N14.4-tva-sur-la-marge-expert-comptable, images-module-14-N14.4-ventes-dans-l-union-et-e-reporting-expert-comptable, images-module-15-E15.7-075-administrateur, images-module-15-E15.7-075-mon-expert-comptable, images-module-17-E17.1-tva-de-la-societe-ca3-notee-par-l-expert-comptable-declare, images-module-17-E17.1-tva-de-la-societe-en-attente-de-votre-accord, images-module-17-E17.1-tva-de-la-societe-rejetee, images-module-17-F17.4-E14.2-noter-une-ca3, images-module-17-F17.4-E14.2-tva-credit-a-verifier, images-module-17-N17.10-noter-un-depot-fenetre-expert-comptable-declare, images-module-19-E19.5-a-faire-comptable-don, images-module-20-N20.4-carte-comptes-bancaires-a-verifier-administrateur, images-module-21-E21.1-075-tableau-de-bord-a-faire-donnees-personnelles, images-module-22-E22.1-075-tableau-de-bord-menu-api-et-webhooks, images-module-22-E22.9-075-tableau-de-bord-a-faire-jeton-et-webhook, images-module-23-E23.10-menu-societe-integrations, images-module-23-E23.9-a-faire-societe, images-module-26-E26.2-menu-du-compte-societe-informations-legales, images-module-26-E26.2-menu-du-compte-societe-ouvert
- `images-module-20/` : N20.4-aucun-compte-a-verifier, N20.4-carte-apres-verifie-administrateur, N20.4-carte-comptes-bancaires-a-verifier-proprietaire
- `images-module-25/` : N25.11-cadre-rouge-tva
- `images-module-26/` : F26.17-tableau-de-bord-societe-ma-demonstration, N26.2-annulation-nomination-responsable-administrateur, N26.2-maintenance-bandeau-societe, N26.2-nomination-responsable-gardee-proprietaire, N26.2-palette-ctrl-k-ouverte-vue-s-haddad-proprietaire, N26.3-trop-de-demandes-societe, N26.4-connexion-societe-perdue, N26.5-carte-de-notification-societe-une-carte

### Charges (8 € HT par mois) : 168 pages

Sans elle (et sans « TVA en temps réel » ni « Comptabilité ») : pas de page « Charges », de notes de frais, d’indemnités kilométriques ni d’« Importer en charge » ; le comptable n’a rien à valider et le cabinet ne dépose pas la CA3.

Dont 25 pages de dossier du cabinet (onglet de la fonction) : `images-module-14/R14.2-apercu-piece-charge.html`, `images-module-14/R14.2-charges-assistante.html`, `images-module-14/R14.2-charges-collaboratrice.html`, `images-module-14/R14.2-charges-sans-report-du-credit.html`, `images-module-14/R14.2-charges-sans-signataire.html`, `images-module-14/R14.2-fenetre-ajouter-une-charge-apres.html`, `images-module-14/R14.2-fenetre-ajouter-une-charge-assistante-apres.html`, `images-module-14/R14.2-fenetre-ajouter-une-charge-assistante.html`, `images-module-14/R14.2-fenetre-ajouter-une-charge-sans-signataire-apres.html`, `images-module-14/R14.2-fenetre-ajouter-une-charge-sans-signataire.html`, `images-module-14/R14.2-fenetre-ajouter-une-charge-signataire-apres.html`, `images-module-14/R14.2-fenetre-ajouter-une-charge-signataire.html`, `images-module-14/R14.2-fenetre-ajouter-une-charge.html`, `images-module-14/R14.2-fenetre-charges-d-une-case.html`, `images-module-14/R14.2-fenetre-corriger-une-charge-apres.html`, `images-module-14/R14.2-fenetre-corriger-une-charge.html`, `images-module-14/R14.2-fenetre-supprimer-une-charge-apres.html`, `images-module-14/R14.2-fenetre-supprimer-une-charge.html`, `images-module-14/R14.2-renvoyer-une-charge.html`, `images-module-14/R14.2-role-sans-acces.html`, `images-module-17/F17.12-R14.2-charges-collaboratrice.html`, `images-module-17/F17.12-R14.2-renvoyer-une-charge.html`, `images-module-17/N17.12-charge-validee-collaboratrice.html`, `images-module-17/N17.12-modification-charge-formulaire-edition-apres.html`, `images-module-17/N17.12-modification-charge-formulaire-edition.html`

- `images-module-04/` : F4.12-charges-aide-du-fournisseur
- `images-module-09-exemples/` : X9.1-charge-loyer, X9.1-facture-recue-loyer, X9.10-charge-cadeaux, X9.10-facture-recue-cadeaux, X9.2-charge-electricite, X9.2-facture-recue-electricite, X9.3-charge-telephone, X9.3-facture-recue-telephone, X9.4-charge-honoraires, X9.4-facture-recue-honoraires, X9.5-charge-gazole, X9.5-facture-recue-gazole, X9.6-charge-hotel, X9.6-facture-recue-hotel, X9.7-charge-fournitures, X9.7-refuser-doublon, X9.8-charge-sous-traitance, X9.8-facture-recue-sous-traitance, X9.9-facture-recue-transport
- `images-module-09/` : N9.4-importer-en-charge-type, N9.7-confirmation-supprimer-charge-valider-apres, N9.7-confirmation-supprimer-charge-valider, N9.7-lecture-piece-charge-ecran-lecture-pieces
- `images-module-10/` : C10.2-ajouter-une-charge-saint-martin-ht-et-taxe-de-la-piece, F10.13-ajouter-une-charge-autoliquidation, F10.5-charges-sans-les-remboursements, F10.8-ajouter-une-charge-taux, F10.9-ajouter-une-charge-nature-de-la-ligne, N10.1-choix-mois-reprendre-ce-mois-ci-nouvelle-charge-apres, N10.1-choix-mois-reprendre-ce-mois-ci-nouvelle-charge, N10.1-confirmation-supprimer-charge-charge-valider-cha-apres, N10.1-confirmation-supprimer-charge-charge-valider-cha, N10.1-fenetre-charges-d-une-case, N10.1-fenetre-corriger-avec-motif-charge-validee-extou-apres, N10.1-fenetre-corriger-avec-motif-charge-validee-extou, N10.1-fenetre-piece-charge-apercu-piece-detail-charge, N10.1-fenetre-types-charge-types-habituels-coches-type, N10.10-etat-annuel-des-trajets-sans-trajet, N10.10-etat-annuel-des-trajets, N10.11-trajet-dans-les-charges-refus-carte-grise, N10.11-trajet-dans-les-charges-sans-trajet, N10.11-trajet-dans-les-charges, N10.3-charges-societe-m-brunet-ferme-val-regime-agrico, N10.3-charges-societe-s-carpentier-domaine-cedres-regi, N10.4-aucune-note, N10.4-deposer-une-note, N10.4-fenetre-ajouter-trajet-deplacement-avec-mon-vehi-apres, N10.4-fenetre-ajouter-trajet-deplacement-avec-mon-vehi, N10.4-lecture-seule, N10.4-mes-notes-de-frais, N10.4-piece-deja-deposee, N10.4-remplacer-la-piece, N10.6-charges-societe-vues-administrateur-selection-et, N10.8-ajouter-un-trajet-premier-trajet, N10.8-ajouter-un-trajet-refus-kilometres, N10.8-ajouter-un-trajet
- `images-module-14/` : E14.1-fenetre-ajouter-une-charge-expert-comptable-declare-apres, E14.1-fenetre-ajouter-une-charge-expert-comptable-declare, E14.1-menu-du-compte-expert-comptable-declare
- `images-module-16/` : N16.1-classer-sans-ecriture, N16.1-joindre-a-une-ecriture, N16.1-joindre-a-une-operation-bancaire
- `images-module-17/` : N17.12-apercu-piece-charge, N17.12-correction-charge-validee-formulaire-charge-edit-apres, N17.12-correction-charge-validee-formulaire-charge-edit, N17.12-saisie-chiffres-piece-deposee-sans-chiffres-form-apres, N17.12-saisie-chiffres-piece-deposee-sans-chiffres-form, N17.12-suppression-charge-confirmation-apres, N17.12-suppression-charge-confirmation
- `images-module-1d/` : images-module-04-E4.12-charges-fournisseur-de-la-societe, images-module-09-E9.7-ajouter-un-type-de-charge, images-module-09-E9.7-charges-a-valider-d-une-facture-recue, images-module-09-E9.7-supprimer-un-type-de-charge, images-module-09-N9.4-facture-recue-charge, images-module-09-exemples-X9.1-facture-recue-loyer, images-module-09-exemples-X9.10-facture-recue-cadeaux, images-module-09-exemples-X9.2-facture-recue-electricite, images-module-09-exemples-X9.3-facture-recue-telephone, images-module-09-exemples-X9.4-facture-recue-honoraires, images-module-09-exemples-X9.5-facture-recue-gazole, images-module-09-exemples-X9.6-facture-recue-hotel, images-module-09-exemples-X9.7-refuser-doublon, images-module-09-exemples-X9.8-facture-recue-sous-traitance, images-module-09-exemples-X9.9-facture-recue-transport, images-module-10-E10.1-ajouter-une-charge-article-283, images-module-10-E10.1-ajouter-une-charge-bien-union, images-module-10-E10.1-ajouter-une-charge-cadeau, images-module-10-E10.1-ajouter-une-charge-carburant, images-module-10-E10.1-ajouter-une-charge-debits-et-immobilisation, images-module-10-E10.1-ajouter-une-charge-hotel-en-deplacement, images-module-10-E10.1-ajouter-une-charge-ligne-mixte, images-module-10-E10.1-ajouter-une-charge-saint-martin, images-module-10-E10.1-ajouter-une-charge-service-hors-de-france, images-module-10-E10.1-ajouter-une-charge-sous-traitance, images-module-10-E10.1-charges-avoir-fournisseur, images-module-10-E10.1-charges-entete-et-tva-du-mois, images-module-10-E10.1-charges-franchise-ou-forfait-agricole, images-module-10-E10.1-charges-menu-reprendre-et-avoir, images-module-10-E10.1-charges-societe-mixte-sans-prorata, images-module-10-E10.1-charges-societe-suspendue, images-module-10-E10.1-charges-tva-du-mois-remboursement-demande, images-module-10-E10.2-ajouter-une-charge-etablissement, images-module-10-E10.2-charges-etablissement-ferme, images-module-10-E10.2-charges-etablissement-ligne-mixte, images-module-14-E14.1-charges-expert-comptable, images-module-14-F14.10-tva-du-mois-votre-tableau-de-bord, images-module-14-F14.9-types-de-charge-montres-au-comptable, images-module-16-N16.1-pieces-acces-incomplets, images-module-16-N16.1-pieces-exercice-clos, images-module-16-N16.1-pieces-expert-comptable-declare, images-module-17-F17.12-E14.1-charges-expert-comptable, images-module-17-F17.12-F14.10-tva-du-mois-votre-tableau-de-bord, images-module-17-F17.12-F14.9-types-de-charge-montres-au-comptable, images-module-20-E20.6-charges-lecture-d-une-piece-en-plusieurs-fichiers, images-module-20-E20.6-charges-lecture-d-une-piece-illisible-corriger
- `images-module-20/` : F20.2-E10.1-ajouter-une-charge-carburant-pieces, F20.2-E10.2-ajouter-une-charge-etablissement-pieces, F20.2-E4.12-charges-fournisseur-de-la-societe-pieces, F20.6-N10.4-piece-deja-deposee-message, F20.6-N10.4-remplacer-la-piece-ancienne-gardee, N20.6-fenetre-corriger-charge-validee-motif-obligatoir-apres, N20.6-fenetre-corriger-charge-validee-motif-obligatoir
- `images-module-20b/` : F20b.1-C10.2-ajouter-une-charge-saint-martin-ht-et-taxe-de-la-piece-pieces, F20b.1-E10.1-ajouter-une-charge-article-283-pieces, F20b.1-E10.1-ajouter-une-charge-bien-union-pieces, F20b.1-E10.1-ajouter-une-charge-cadeau-pieces, F20b.1-E10.1-ajouter-une-charge-debits-et-immobilisation-pieces, F20b.1-E10.1-ajouter-une-charge-hotel-en-deplacement-pieces, F20b.1-E10.1-ajouter-une-charge-ligne-mixte-pieces, F20b.1-E10.1-ajouter-une-charge-saint-martin-pieces, F20b.1-E10.1-ajouter-une-charge-service-hors-de-france-pieces, F20b.1-E10.1-ajouter-une-charge-sous-traitance-pieces, F20b.1-F10.13-ajouter-une-charge-autoliquidation-pieces, F20b.1-F10.8-ajouter-une-charge-taux-pieces, F20b.1-F10.9-ajouter-une-charge-nature-de-la-ligne-pieces, F20b.1-F4.12-charges-aide-du-fournisseur-pieces, N20.2-fenetre-types-charge-societe-liste-types-societe, N20.6-confirmation-suppression-charge-valider-apres, N20.6-confirmation-suppression-charge-valider, N20.6-fenetre-ecrire-chiffres-charge-deposee-sans-chif-apres, N20.6-fenetre-ecrire-chiffres-charge-deposee-sans-chif
- `images-module-25/` : N25.11-cadre-rouge-charges

### Chiffres clés (5 € HT par mois) : 100 pages

Sans elle : tableaux de bord sans chiffres, graphiques, marge ni meilleurs produits (l’« À faire » reste).

- `images-module-03/` : N3.5-saisie-ou-modification-credit-tva-depart-societe-apres, N3.5-saisie-ou-modification-credit-tva-depart-societe
- `images-module-04/` : N4.6-fiches-a-anonymiser-vide, N4.6-fiches-a-anonymiser
- `images-module-05/` : N5.9-achats-a-verifier-cest-verifie, N5.9-achats-a-verifier-liste, N5.9-carte-achats-a-verifier
- `images-module-06/` : N6.15-ecran-ly-lyon-3e-guillotiere-lebrun-mobile-lyn-m
- `images-module-07/` : N7.5-tableau-bord-etablissement-vu-observateur-etabli, N7.5-tableau-bord-vu-observateur-etablissement-c-more
- `images-module-09-exemples/` : N9.8-ecran-rr-rennes-renovation-mobile-express-rrn-me
- `images-module-10/` : N10.3-annulation-nomination-administrateur, N10.3-nomination-administrateur-gardee
- `images-module-11/` : F11.1-deconnexion-hors-des-raccourcis-lyon, F11.1-deconnexion-hors-des-raccourcis-montreuil, F11.10-sans-vue-du-cabinet-dans-un-etablissement, F11.2-a-faire-et-a-surveiller-montreuil, F11.3-chiffres-lus-des-totaux-du-jour, F11.5-valeur-negative-des-graphiques, F11.6-achats-ht-du-mois, N11.11-page-tableau-bord-societe-micro-entrepreneur-sar
- `images-module-12/` : F12.14-menu-etablissement
- `images-module-18/` : F18.9-E15.7-075-mon-cabinet
- `images-module-1d/` : images-module-03-E3.5-menu-de-la-societe-version-des-regles, images-module-03-E3.8-a-faire-franchise-documents-et-versions, images-module-03-E3.8-a-faire-regimes-et-exercice, images-module-03-E3.8-tableau-de-bord-etablissement-regime-non-choisi, images-module-04-E4.1-a-faire-fiches-a-anonymiser, images-module-05-E5.11-tableau-de-bord-stock-a-surveiller, images-module-07-E7.9-a-faire-rendre-ce-qui-a-ete-recu, images-module-07-E7.9-tableau-de-bord-a-faire, images-module-07-E7.9-tableau-de-bord-de-la-societe-a-faire, images-module-08-E8.10-tableau-de-bord-chantiers, images-module-08-E8.10-tableau-de-bord-hebergement, images-module-08-E8.10-tableau-de-bord-location, images-module-09-E9.8-a-faire-de-l-etablissement, images-module-09-E9.8-a-faire-de-la-societe-non-connectee, images-module-09-E9.8-a-faire-de-la-societe, images-module-09-E9.8-a-faire-nomination-deja-decidee, images-module-10-E10.3-a-faire-ca3-non-deposee, images-module-10-E10.3-a-faire-ca3-sans-majoration, images-module-10-E10.3-a-faire-janvier, images-module-11-E11.1-tableau-de-bord-d-un-etablissement, images-module-11-E11.1-tableau-de-bord-de-lyon, images-module-11-E11.1-tableau-de-bord-du-proprietaire, images-module-11-E11.5-accueil-de-la-societe-fin-d-annee, images-module-11-E11.5-accueil-de-la-societe, images-module-11-F11.4-graphiques-et-tva-d-un-administrateur, images-module-12-E12.6-a-faire-demenagement, images-module-12-E12.6-a-faire-depots, images-module-15-E15.6-001-a-faire-question-du-comptable, images-module-15-E15.7-075-administrateur, images-module-15-E15.7-075-mon-cabinet, images-module-15-E15.7-075-mon-expert-comptable, images-module-19-E19.5-a-faire-comptable-don, images-module-19-E19.5-a-faire-inventaire-douze-mois, images-module-19-E19.5-a-faire-inventaire-onze-mois, images-module-19-E19.5-a-faire, images-module-20-N20.4-carte-comptes-bancaires-a-verifier-administrateur, images-module-21-E21.1-075-tableau-de-bord-a-faire-donnees-personnelles, images-module-22-E22.1-075-tableau-de-bord-menu-api-et-webhooks, images-module-22-E22.2-menu-d-un-etablissement-api-et-webhooks, images-module-22-E22.9-075-tableau-de-bord-a-faire-jeton-et-webhook, images-module-22-E22.9-tableau-de-bord-d-un-etablissement-a-faire, images-module-23-E23.10-menu-societe-integrations, images-module-23-E23.9-a-faire-etablissement-proprietaire, images-module-23-E23.9-a-faire-etablissement-responsable, images-module-23-E23.9-a-faire-societe, images-module-26-E26.1-menu-du-compte-etablissement-ferme, images-module-26-E26.1-menu-du-compte-etablissement-informations-legales, images-module-26-E26.1-menu-du-compte-etablissement-ouvert, images-module-26-E26.11-palette-aucun-resultat, images-module-26-E26.11-palette-ouverte, images-module-26-E26.11-palette-saisie, images-module-26-E26.2-menu-du-compte-societe-informations-legales, images-module-26-E26.2-menu-du-compte-societe-ouvert
- `images-module-20/` : N20.4-aucun-compte-a-verifier, N20.4-carte-apres-verifie-administrateur, N20.4-carte-comptes-bancaires-a-verifier-proprietaire
- `images-module-22/` : C21b.1-tableau-de-bord-d-un-etablissement-demandes-et-fiches-a-anonymiser
- `images-module-26/` : F26.17-tableau-de-bord-societe-ma-demonstration, F26.20-menu-du-compte-panneau-administrateur, F26.20-menu-du-compte-panneau-proprietaire, N26.1-panneau-etablissement-cabinet-ou-il-facture-ses, N26.2-annulation-nomination-responsable-administrateur, N26.2-maintenance-bandeau-etablissement-metropole, N26.2-maintenance-bandeau-societe, N26.2-nomination-responsable-gardee-proprietaire, N26.2-palette-ctrl-k-ouverte-vue-s-haddad-proprietaire, N26.20-cloche-ouverte-avec-sa-carte-vue-fontaine-admini, N26.20-palette-ctrl-k-ouverte-vue-fontaine-administrate, N26.3-trop-de-demandes-etab, N26.3-trop-de-demandes-societe, N26.4-connexion-etablissement-perdue, N26.4-connexion-etablissement-revenue, N26.4-connexion-societe-perdue, N26.5-carte-de-notification-etablissement-ouverture-de-session, N26.5-carte-de-notification-etablissement-trois-cartes, N26.5-carte-de-notification-etablissement-une-carte, N26.5-carte-de-notification-societe-une-carte

### Trésorerie (5 € HT par mois) : 6 pages

Sans elle : pas de page « Trésorerie » ; avec elle mais sans « TVA en temps réel » : pas de TVA estimée.

- `images-module-10/` : F10.3-tresorerie-estimation-unique, N10.7-tresorerie-semaines-a-venir-refus-compte, N10.7-tresorerie-semaines-a-venir-sans-releve, N10.7-tresorerie-semaines-a-venir
- `images-module-1d/` : images-module-10-E10.4-tresorerie-sans-releve, images-module-10-E10.4-tresorerie

### Stock des produits (dans le forfait ; remplace « Stock et fidélité ») : 316 pages

Remplacée par decision-editeur.md l. 25 à 33 : la case de l'éditeur est « Stockage », la place des documents déposés (prix à confirmer, questions.md Q1 et Q15), une autre fonction que le stock ; le stock des produits, ses commandes, les quantités proposées depuis le stock bas, l'inventaire, la casse et la remise de fidélité sont dans le forfait. Ces pages ne dépendent d'aucune fonction et ne changent pas pour la carte, sauf `images-module-05/N5.13-proposer-depuis-le-stock-bas-formule-legere`, état de refus « dans la Simple ou l'Essentielle », qui se retire (consignes-ecrans.md, CARTE-7).

- `images-module-03/` : F3.14-nouveau-produit-taux-des-dom
- `images-module-04/` : N4.6-fiches-a-anonymiser-vide, N4.6-fiches-a-anonymiser
- `images-module-05/` : F5.1-liste-nouvel-article-fabrique, F5.1-modification-sans-suivi-de-stock, F5.11-inventaire-bouton-actif, F5.13-bandeau-inventaire, F5.13-stock-actuel-fiche, F5.19-numero-d-inventaire, F5.2-fournisseur-en-lecture-seule, F5.20-liste-vide-des-produits, F5.4-code-barres-avertissement, F5.8-avoir-numero-facultatif, F5.9-mouvements-grand-livre, N5.11-commandes-vide, N5.11-commandes, N5.12-nouvelle-commande-refus-sans-fournisseur, N5.12-nouvelle-commande-vide, N5.12-nouvelle-commande, N5.13-proposer-depuis-le-stock-bas-formule-legere, N5.13-proposer-depuis-le-stock-bas-vide, N5.13-proposer-depuis-le-stock-bas, N5.14-commande-brouillon, N5.14-commande-refus-annuler, N5.14-commande, N5.15-reprendre-une-commande-quantite-au-dessus, N5.15-reprendre-une-commande-vide, N5.15-reprendre-une-commande, N5.2-apres-premiere-vente, N5.2-inventaire-saisie, N5.2-inventaire-validation, N5.2-rattacher-fiche-produit-modele-declinaisons-apres, N5.2-rattacher-fiche-produit-modele-declinaisons, N5.5-reprise-commande-fournisseur-dans-saisie-facture-apres, N5.5-reprise-commande-fournisseur-dans-saisie-facture, N5.8-etat-du-stock-aucun-stock, N5.8-etat-du-stock-date-a-venir, N5.8-etat-du-stock-societe, N5.8-etat-du-stock, N5.9-achats-a-verifier-cest-verifie, N5.9-achats-a-verifier-liste, N5.9-carte-achats-a-verifier
- `images-module-06/` : N6.15-ecran-ly-lyon-3e-guillotiere-lebrun-mobile-lyn-m
- `images-module-07/` : N7.5-tableau-bord-etablissement-vu-observateur-etabli, N7.5-tableau-bord-vu-observateur-etablissement-c-more
- `images-module-09-exemples/` : N9.8-ecran-rr-rennes-renovation-mobile-express-rrn-me, X9.9-facture-recue-transport
- `images-module-10/` : N10.3-annulation-nomination-administrateur, N10.3-nomination-administrateur-gardee
- `images-module-11/` : F11.1-deconnexion-hors-des-raccourcis-lyon, F11.1-deconnexion-hors-des-raccourcis-montreuil, F11.10-sans-vue-du-cabinet-dans-un-etablissement, F11.2-a-faire-et-a-surveiller-montreuil, F11.3-chiffres-lus-des-totaux-du-jour, F11.5-valeur-negative-des-graphiques, F11.6-achats-ht-du-mois
- `images-module-12/` : C12.7-releve-decembre, C12.7-releve-janvier, F12.10-registre, F12.10-tva-sur-marge, F12.11-registre, F12.12-depot-vente, F12.14-menu-etablissement, F12.14-menu-societe, F12.9-fiche-produit, F12.9-liste-des-produits, N12.2-historique-recepisses-declaration-prealable, N12.3-registre-objets-objet-mis-atelier, N12.3-registre-objets-objet-remis-vente, N12.3-registre-objets-objet-reserve
- `images-module-19/` : E19.4-apres-premiere-vente, E19.4-inventaire-saisie, F19.2-bandeau-inventaire, F19.2-stock-actuel-fiche, F19.4-liste-inventaires-raison-du-bouton, N19.1-comptages-et-casses-lecture-seule, N19.1-comptages-et-casses-sans-stock, N19.1-comptages-et-casses-sans-valeur, N19.1-comptages-et-casses-vide, N19.1-comptages-et-casses, N19.11-produits-groupes-par-modele-refus-deja-dans-le-modele, N19.11-produits-groupes-par-modele-vide, N19.11-produits-groupes-par-modele, N19.12-fiche-modele-detacher-apres, N19.12-fiche-modele-detacher, N19.12-fiche-modele-vide, N19.12-fiche-modele, N19.13-saisie-en-grille-achat-refus-quantite, N19.13-saisie-en-grille-achat-vide, N19.13-saisie-en-grille-achat, N19.14-choix-de-la-declinaison-a-la-caisse-refus-sans-stock, N19.2-fiche-casse-validee-perte-vol-ou-destruction-acc, N19.2-fiche-comptage-brouillon, N19.2-fiche-comptage-code-barres-inconnu, N19.2-fiche-comptage-compteur, N19.2-fiche-comptage-ligne-changee, N19.2-fiche-comptage-produit-non-suivi, N19.2-fiche-comptage-quantite-negative, N19.2-fiche-inventaire-complet, N19.3-valider-comptage-demarque-inconnue, N19.3-valider-comptage-partiel, N19.3-valider-comptage-sans-ecart, N19.3-valider-comptage-sans-valeur, N19.3-valider-comptage-simultane, N19.3-valider-inventaire-complet, N19.4-casse-destruction-accident-sans-piece, N19.4-casse-destruction-avec-piece, N19.4-casse-destruction-invendu-neuf, N19.4-casse-don, N19.4-casse-motif-vide, N19.4-casse-objet-occasion, N19.4-casse-perte, N19.4-casse-quantite-trop-grande, N19.4-casse-sans-valeur, N19.4-casse-vol-avec-plainte, N19.4-casse-vol-sans-plainte, N19.4-don-valide-attestation-attendue, N19.4-don-valide-dont-attestation-beneficiaire-est-joi, N19.4-transfert-sortie, N19.7-import-inventaire-apercu, N19.7-import-inventaire-deja-importe, N19.7-import-inventaire-deja-vendu, N19.7-import-inventaire-en-cours, N19.7-import-inventaire-fichier-refuse-modele, N19.7-import-inventaire-fichier, N19.7-import-inventaire-repris, N19.7-import-inventaire-resultat-partiel, N19.9-entree-transfert-produit-inconnu
- `images-module-1d/` : images-module-03-E3.6-taux-a-une-date, images-module-03-E3.6-taux-corse, images-module-03-E3.6-taux-guyane-sans-champ, images-module-03-E3.6-taux-saint-martin, images-module-03-E3.6-taux-societe-sans-tva, images-module-03-E3.8-tableau-de-bord-etablissement-regime-non-choisi, images-module-04-E4.1-a-faire-fiches-a-anonymiser, images-module-05-E5.1-liste-produits-archives, images-module-05-E5.1-liste-produits-lecture-seule, images-module-05-E5.1-liste-produits-menu-ouvert, images-module-05-E5.1-liste-produits-sans-valeur, images-module-05-E5.1-liste-produits-vide, images-module-05-E5.1-liste-produits, images-module-05-E5.11-tableau-de-bord-stock-a-surveiller, images-module-05-E5.14-stock-et-occasions-valeur-du-stock, images-module-05-E5.2-fiche-produit-achats, images-module-05-E5.2-fiche-produit-mouvements, images-module-05-E5.2-fiche-produit-prix-a-revoir, images-module-05-E5.2-fiche-produit-prix, images-module-05-E5.2-fiche-produit-sans-valeur, images-module-05-E5.3-modification-produit-denree, images-module-05-E5.3-modification-produit-sous-le-seuil, images-module-05-E5.3-modification-produit, images-module-05-E5.4-liste-achats-lecture-seule, images-module-05-E5.4-liste-achats-vide, images-module-05-E5.4-liste-achats, images-module-05-E5.5-acquisition-ue, images-module-05-E5.5-code-barres, images-module-05-E5.5-creer-produit-prix-impose, images-module-05-E5.5-creer-produit, images-module-05-E5.5-doublon-averti, images-module-05-E5.5-doublon-refuse, images-module-05-E5.5-escompte-franchise, images-module-05-E5.5-facture-a-recevoir, images-module-05-E5.5-importation-usd, images-module-05-E5.5-mentions-et-refus, images-module-05-E5.5-totaux-par-taux, images-module-05-E5.5-totaux-tva-a-verifier, images-module-05-E5.5-tva-a-la-main, images-module-05-E5.6-fiche-achat-a-recevoir, images-module-05-E5.6-joindre-la-facture, images-module-05-E5.8-fiche-inventaire, images-module-05-E5.8-liste-inventaires, images-module-07-E7.9-a-faire-rendre-ce-qui-a-ete-recu, images-module-07-E7.9-tableau-de-bord-a-faire, images-module-07-E7.9-tableau-de-bord-de-la-societe-a-faire, images-module-08-E8.10-tableau-de-bord-chantiers, images-module-08-E8.10-tableau-de-bord-hebergement, images-module-08-E8.10-tableau-de-bord-location, images-module-08-E8.5-produit-formule-hebergement, images-module-09-E9.8-a-faire-de-l-etablissement, images-module-09-E9.8-a-faire-de-la-societe-non-connectee, images-module-09-E9.8-a-faire-de-la-societe, images-module-09-E9.8-a-faire-nomination-deja-decidee, images-module-09-N9.4-refuser-la-facture, images-module-09-N9.4-refuser-sans-motif, images-module-09-exemples-X9.9-facture-recue-transport, images-module-10-E10.3-a-faire-ca3-non-deposee, images-module-10-E10.3-a-faire-ca3-sans-majoration, images-module-10-E10.3-a-faire-janvier, images-module-11-E11.1-tableau-de-bord-d-un-etablissement, images-module-11-E11.1-tableau-de-bord-de-lyon, images-module-11-E11.1-tableau-de-bord-du-proprietaire, images-module-11-E11.5-accueil-de-la-societe-fin-d-annee, images-module-11-E11.5-accueil-de-la-societe, images-module-11-F11.4-graphiques-et-tva-d-un-administrateur, images-module-12-E12.2-avant-recepisse, images-module-12-E12.2-livre-societe, images-module-12-E12.2-ouvrir-un-livre, images-module-12-E12.3-registre-des-objets, images-module-12-E12.4-contrat-de-depot, images-module-12-E12.4-depot-vente-echeance, images-module-12-E12.4-depot-vente-vide, images-module-12-E12.4-depot-vente, images-module-12-E12.4-prolonger, images-module-12-E12.4-regler-le-deposant-trop, images-module-12-E12.4-regler-le-deposant, images-module-12-E12.4-rendre-lobjet, images-module-12-E12.4-restitution, images-module-12-E12.5-globalisation, images-module-12-E12.5-releve-decembre, images-module-12-E12.5-releve-janvier, images-module-12-E12.5-tva-sur-marge, images-module-12-E12.6-a-faire-demenagement, images-module-12-E12.6-a-faire-depots, images-module-12-E12.6-fiche-objet-renove, images-module-12-E12.6-fiche-objet, images-module-15-E15.6-001-a-faire-question-du-comptable, images-module-15-E15.7-075-administrateur, images-module-15-E15.7-075-mon-expert-comptable, images-module-19-E19.1-produits-aucun-inventaire, images-module-19-E19.1-produits-lecture-seule, images-module-19-E19.1-produits-menu-ouvert, images-module-19-E19.1-produits-sans-valeur, images-module-19-E19.1-produits, images-module-19-E19.10-bandeau-cession-en-cours, images-module-19-E19.12-etat-du-stock-aucun-inventaire, images-module-19-E19.12-etat-du-stock-par-categorie, images-module-19-E19.12-etat-du-stock-societe, images-module-19-E19.12-etat-du-stock, images-module-19-E19.2-fiche-produit-mouvements, images-module-19-E19.2-fiche-produit-sans-valeur, images-module-19-E19.3-modification-produit-unite-changee, images-module-19-E19.3-modification-produit, images-module-19-E19.4-liste-inventaires-apres-vente, images-module-19-E19.4-liste-inventaires-avant-vente, images-module-19-E19.5-a-faire-comptable-don, images-module-19-E19.5-a-faire-inventaire-douze-mois, images-module-19-E19.5-a-faire-inventaire-onze-mois, images-module-19-E19.5-a-faire, images-module-19-E19.8-stock-et-occasions-societe, images-module-20-E20.1-073-nouvelle-facture-d-achat-fichiers-acceptes-et-documents-joints, images-module-20-E20.1-073-nouvelle-facture-d-achat-fichiers-en-controle, images-module-20-E20.2-fiche-achat-piece-et-documents-joints, images-module-20-N20.4-carte-comptes-bancaires-a-verifier-administrateur, images-module-21-E21.1-075-tableau-de-bord-a-faire-donnees-personnelles, images-module-22-E22.1-075-tableau-de-bord-menu-api-et-webhooks, images-module-22-E22.2-menu-d-un-etablissement-api-et-webhooks, images-module-22-E22.9-075-tableau-de-bord-a-faire-jeton-et-webhook, images-module-22-E22.9-tableau-de-bord-d-un-etablissement-a-faire, images-module-23-E23.10-menu-societe-integrations, images-module-23-E23.9-a-faire-etablissement-proprietaire, images-module-23-E23.9-a-faire-etablissement-responsable, images-module-23-E23.9-a-faire-societe, images-module-26-E26.1-menu-du-compte-etablissement-ferme, images-module-26-E26.1-menu-du-compte-etablissement-informations-legales, images-module-26-E26.1-menu-du-compte-etablissement-ouvert, images-module-26-E26.11-palette-aucun-resultat, images-module-26-E26.11-palette-ouverte, images-module-26-E26.11-palette-saisie, images-module-26-E26.2-menu-du-compte-societe-informations-legales, images-module-26-E26.2-menu-du-compte-societe-ouvert, images-module-26-E26.5-liste-inventaire-telephone, images-module-26-E26.5-liste-produits-telephone
- `images-module-20/` : N20.1-joindre-un-document-libelle, N20.1-liste-fichiers-piece-brouillon-apres-retrait-fic, N20.2-fiche-achat-lecture-seule-societe-suspendue, N20.2-fiche-achat-piece-bloquee-et-question-du-comptable, N20.2-fiche-achat-piece-manquante-et-documents-joints, N20.4-aucun-compte-a-verifier, N20.4-carte-apres-verifie-administrateur, N20.4-carte-comptes-bancaires-a-verifier-proprietaire
- `images-module-20b/` : F20b.2-E5.5-acquisition-ue-piece, F20b.2-E5.5-code-barres-piece, F20b.2-E5.5-creer-produit-piece, F20b.2-E5.5-creer-produit-prix-impose-piece, F20b.2-E5.5-doublon-averti-piece, F20b.2-E5.5-doublon-refuse-piece, F20b.2-E5.5-escompte-franchise-piece, F20b.2-E5.5-facture-a-recevoir-piece, F20b.2-E5.5-importation-usd-piece, F20b.2-E5.5-mentions-et-refus-piece, F20b.2-E5.5-totaux-tva-a-verifier-piece, F20b.2-E5.5-tva-a-la-main-piece, N20b.2-fenetre-reprendre-commande-choix-commande-fourni-apres, N20b.2-fenetre-reprendre-commande-choix-commande-fourni
- `images-module-21/` : F21.1-077-livre-de-police-completer-la-piece-d-identite, N21.1-cloture-livre-police-etablissement
- `images-module-22/` : C21b.1-tableau-de-bord-d-un-etablissement-demandes-et-fiches-a-anonymiser, F21b.3-livre-de-police-phrase-du-cabinet, F21b.4-stock-et-occasions-phrase-du-cabinet, N21b.3-apercu-recepisse-declaration-prealable-pdf-ou-ph, N21b.3-cloture-livre-police-etablissement-confirmation-apres, N21b.3-cloture-livre-police-etablissement-confirmation
- `images-module-26/` : F26.17-tableau-de-bord-societe-ma-demonstration, F26.20-menu-du-compte-panneau-administrateur, F26.20-menu-du-compte-panneau-proprietaire, N26.2-annulation-nomination-responsable-administrateur, N26.2-maintenance-bandeau-etablissement-metropole, N26.2-maintenance-bandeau-societe, N26.2-nomination-responsable-gardee-proprietaire, N26.2-palette-ctrl-k-ouverte-vue-s-haddad-proprietaire, N26.20-cloche-ouverte-avec-sa-carte-vue-fontaine-admini, N26.20-factures-achat-panneau-etablissement-vue-fontain, N26.20-inventaire-ouverture-panneau-etablissement-vue-f, N26.20-inventaire-ouverture-panneau-etablissement-vue-s, N26.20-palette-ctrl-k-ouverte-vue-fontaine-administrate, N26.20-produits-panneau-etablissement-vue-fontaine-admi, N26.20-produits-panneau-etablissement-vue-s-haddad-prop, N26.3-trop-de-demandes-etab, N26.3-trop-de-demandes-societe, N26.4-connexion-etablissement-perdue, N26.4-connexion-etablissement-revenue, N26.4-connexion-societe-perdue, N26.5-carte-de-notification-etablissement-ouverture-de-session, N26.5-carte-de-notification-etablissement-trois-cartes, N26.5-carte-de-notification-etablissement-une-carte, N26.5-carte-de-notification-societe-une-carte

### Devis en ligne (8 € HT par mois) : 36 pages

Sans elle : pas d’« Envoyer par e-mail » ni de lien sur un devis ou un contrat de location ; le devis se remet, s’imprime ou s’envoie hors de PILIQI. Après retrait, un lien déjà envoyé reste acceptable jusqu’à sa date.

- `images-module-07/` : F7.4-devis-noter-l-acceptation, F7.8-devis-tuile-a-relancer, N7.1-fiche-devis-refuse, N7.1-lien-devis-particulier, N7.1-lien-devis-professionnel, N7.1-lien-devis-reponse-incomplete, N7.1-pdf-des-la-premiere-visite, N7.1-retractation-pas-de-droit, N7.3-modele-envoi-d-un-devis, N7.3-modele-rappel-d-un-devis
- `images-module-08/` : E8.2-devis-sans-attestation, N8.9-recevoir-un-depot-au-dela-du-prix, N8.9-recevoir-un-depot-caisse-fermee, N8.9-recevoir-un-depot
- `images-module-1d/` : images-module-07-E7.1-devis-colonne-envoi, images-module-07-E7.1-devis-etat-retracte, images-module-07-E7.1-devis-filtres-retracte-et-hors-etablissement, images-module-07-E7.1-devis-nouvelle-version-remplace, images-module-07-E7.2-devis-envoyer-par-e-mail-apercu-et-copie, images-module-07-E7.2-devis-envoyer-par-e-mail-message-trop-long, images-module-07-E7.2-devis-modifier-confirmation, images-module-07-E7.2-devis-noter-le-refus, images-module-07-E7.2-devis-rappeler-au-client, images-module-07-E7.2-devis-retirer-le-lien-confirmation, images-module-07-E7.2-devis-retractation-en-ligne-recue, images-module-07-E7.2-fiche-devis-accepte-envois, images-module-07-E7.2-fiche-devis-brouillon, images-module-07-E7.2-fiche-devis-envoye-envois, images-module-07-F7.5-fiche-devis-sans-autorisation, images-module-08-E8.2-devis-avenant, images-module-08-E8.2-devis-chantier, images-module-08-E8.2-devis-deux-taux, images-module-23-E23.1-lien-de-paiement-refus-devis, images-module-26-E26.5-liste-devis-telephone
- `images-module-26/` : N26.20-devis-panneau-etablissement-vue-fontaine-adminis, N26.20-devis-panneau-etablissement-vue-s-haddad-proprie

### Comptabilité (15 € HT par mois) : 264 pages

Sans elle : exercice « Tenue hors de PILIQI », les écritures se font et s’exportent ; pas d’écriture saisie, lettrage, rapprochement, immobilisations, clôture, comptes annuels, liasse ni FEC (après retrait : lecture seule, C22) ; grisée au micro (sauf régime réel enregistré). « Charges » s’ajoute avec elle. La page « Banque » sert aussi à la « Trésorerie » (Q11).

Dont 89 pages de dossier du cabinet (onglet de la fonction) : `images-module-13/N13.4-banque-dossier-apres-validation-propositions-ope.html`, `images-module-13/N13.4-comptabilite-assistant-brouillard.html`, `images-module-13/N13.4-comptabilite-double-authentification.html`, `images-module-13/N13.4-comptabilite-exercice-clos.html`, `images-module-13/N13.4-comptabilite-lien-insuffisant.html`, `images-module-13/N13.4-comptabilite-lien-termine.html`, `images-module-13/N13.4-comptabilite-remise-du-fec.html`, `images-module-13/N13.4-comptabilite-sans-signataire.html`, `images-module-13/N13.4-comptabilite-tenue-dans-piliqi.html`, `images-module-13/N13.4-comptabilite-tenue-par-le-cabinet-banque.html`, `images-module-13/N13.4-comptabilite-tenue-par-le-cabinet-comptes.html`, `images-module-13/N13.4-comptabilite-tenue-par-le-cabinet-ecritures.html`, `images-module-16/F16.16-comptabilite-assistant.html`, `images-module-16/F16.16-comptabilite-sans-signataire.html`, `images-module-16/F16.16-comptabilite-tenue-dans-piliqi.html`, `images-module-16/F16.17-banque-etat-de-rapprochement.html`, `images-module-16/N16.11-fenetre-ecriture-depuis-un-modele-apres.html`, `images-module-16/N16.11-fenetre-ecriture-depuis-un-modele-mois-fige.html`, `images-module-16/N16.11-fenetre-ecriture-depuis-un-modele-vide.html`, `images-module-16/N16.11-fenetre-ecriture-depuis-un-modele.html`, `images-module-16/N16.12-banque-regle-du-dossier-creee.html`, `images-module-16/N16.12-fenetre-regle-du-dossier-apres.html`, `images-module-16/N16.12-fenetre-regle-du-dossier-depuis-une-operation.html`, `images-module-16/N16.12-fenetre-regle-du-dossier-refus-version.html`, `images-module-16/N16.12-fenetre-regle-du-dossier.html`, `images-module-16/N16.12-regles-du-dossier-refus.html`, `images-module-16/N16.12-regles-du-dossier-vide.html`, `images-module-16/N16.12-regles-du-dossier-vue-par-ines.html`, `images-module-16/N16.12-regles-du-dossier.html`, `images-module-16/N16.2-saisie-ecriture-desequilibree.html`, `images-module-16/N16.2-saisie-ecriture-mois-fige.html`, `images-module-16/N16.2-saisie-ecriture-prete.html`, `images-module-16/N16.2-saisie-ecriture-sans-piece.html`, `images-module-16/N16.3-balance-agee-et-relance.html`, `images-module-16/N16.3-lettrage-partiel.html`, `images-module-16/N16.3-lettrage-total.html`, `images-module-16/N16.4-banque-apres-validation-proposition-affectation.html`, `images-module-16/N16.4-fenetre-affecter-operation-cote-cabinet-apres-2.html`, `images-module-16/N16.4-fenetre-affecter-operation-cote-cabinet-apres.html`, `images-module-16/N16.4-fenetre-affecter-operation-cote-cabinet.html`, `images-module-16/N16.4-importer-un-releve-deja-importe.html`, `images-module-16/N16.4-importer-un-releve.html`, `images-module-16/N16.4-operation-classee-attente-compte-4711-cote-cabin.html`, `images-module-16/N16.4-releves-et-continuite.html`, `images-module-16/N16.5-edition-livre-journal.html`, `images-module-16/N16.5-editions-du-dossier.html`, `images-module-16/N16.5-fenetre-edition-balance-agee-meme-modele-que-cel-apres.html`, `images-module-16/N16.5-fenetre-edition-balance-agee-meme-modele-que-cel.html`, `images-module-16/N16.5-fenetre-edition-balance-meme-modele-que-celle-li-apres.html`, `images-module-16/N16.5-fenetre-edition-balance-meme-modele-que-celle-li.html`, `images-module-16/N16.5-fenetre-edition-centralisateur-mensuel-meme-mode-apres.html`, `images-module-16/N16.5-fenetre-edition-centralisateur-mensuel-meme-mode.html`, `images-module-16/N16.5-fenetre-edition-grand-livre-meme-modele-que-cell-apres.html`, `images-module-16/N16.5-fenetre-edition-grand-livre-meme-modele-que-cell.html`, `images-module-16/N16.5-fenetre-figer-novembre-dossier-cote-cabinet-apres.html`, `images-module-16/N16.5-fenetre-figer-novembre-dossier-cote-cabinet.html`, `images-module-16/N16.5-fichier-pdf-livre-journal-novembre-telechargemen.html`, `images-module-16/N16.6-fiche-ecriture-brouillard.html`, `images-module-16/N16.6-fiche-ecriture-validee.html`, `images-module-16/Q16.1-tenue-hors-de-piliqi-d-un-client-lie.html`, `images-module-16/R16.4-banque-non-partagee.html`, `images-module-16/R16.4-banque-tenue-dans-piliqi.html`, `images-module-16/R16.4-banque-tenue-par-mon-cabinet.html`, `images-module-16/R16.5-ecritures-brouillards.html`, `images-module-16/R16.5-ecritures-copie-au-rattachement.html`, `images-module-16/R16.5-ecritures-exercice-clos.html`, `images-module-16/R16.5-ecritures-validees-et-extourne.html`, `images-module-16/R16.6-comptes-balance.html`, `images-module-16/R16.6-comptes-clients.html`, `images-module-16/R16.6-comptes-fournisseurs.html`, `images-module-16/R16.6-comptes-grand-livre-sans-mouvement.html`, `images-module-16/R16.6-comptes-grand-livre.html`, `images-module-17/F17.12-F16.16-comptabilite-assistant.html`, `images-module-17/F17.12-F16.16-comptabilite-sans-signataire.html`, `images-module-17/F17.12-F16.16-comptabilite-tenue-dans-piliqi.html`, `images-module-17/F17.12-N13.4-comptabilite-assistant-brouillard.html`, `images-module-17/F17.12-N13.4-comptabilite-double-authentification.html`, `images-module-17/F17.12-N13.4-comptabilite-remise-du-fec.html`, `images-module-17/F17.12-N13.4-comptabilite-sans-signataire.html`, `images-module-17/F17.12-N13.4-comptabilite-tenue-dans-piliqi.html`, `images-module-17/F17.12-N13.4-comptabilite-tenue-par-le-cabinet-ecritures.html`, `images-module-17/N17.12-fec-produit-dossier-telechargement-etat-fec-prod.html`, `images-module-17/N17.12-fec-produit-remis-societe-etat-fec-remis.html`, `images-module-17/N17.12-mois-novembre-fige-confirmation-etat-fige.html`, `images-module-17/N17.12-saisie-ecriture-formulaire-nouvelle-ecriture-apres.html`, `images-module-17/N17.12-saisie-ecriture-formulaire-nouvelle-ecriture.html`, `images-module-18/N18.8-saisie-ecriture-de-paie.html`, `images-module-23/R23.2-banque-versement-du-prestataire-a-affecter.html`, `images-module-26b/F18.19-saisie-ecriture-de-paie.html`

- `images-module-10/` : F10.6-banque-releves-importes, F10.7-banque-sous-mon-cabinet, N10.5-banque-aucun-releve, N10.5-banque-comptes-et-operations, N10.5-banque-sans-cabinet, N10.5-fichier-illisible, N10.5-importer-un-releve, N10.5-operations-ecartees, N10.5-partager-avec-mon-cabinet, N10.5-releve-deja-importe
- `images-module-11/` : C11.1-fec-de-l-expert-comptable-declare, C11.1-fenetre-produire-a-nouveau-fec-expert-comptable-declare-apres, C11.1-fenetre-produire-a-nouveau-fec-expert-comptable-declare, C11.1-grand-livre-de-l-expert-comptable-declare, C11.5-exercice-en-cours-a-l-arrivee, N11.1-banque-societe-vue-expert-comptable-declare-c-ma, N11.1-changer-la-tenue, N11.1-conditions-manquantes, N11.1-exercice-clos, N11.1-fenetre-affecter-un-remboursement-expert-comptable-apres, N11.1-fenetre-affecter-un-remboursement-expert-comptable, N11.1-fenetre-contre-passer-l-affectation-expert-comptable-apres, N11.1-fenetre-contre-passer-l-affectation-expert-comptable, N11.1-fenetre-telecharger-grand-livre-vu-expert-compta, N11.1-lien-termine, N11.1-reprendre-l-exercice, N11.1-societe-suspendue, N11.1-tenue-dans-piliqi, N11.1-tenue-hors-de-piliqi, N11.1-tenue-par-mon-cabinet, N11.10-cloture-etapes, N11.10-cloturer-l-exercice, N11.10-exercice-clos, N11.10-mois-non-figes, N11.11-apercu-pdf-comptes-annuels-arretes, N11.11-apercu-pdf-liasse-fiscale-preparee, N11.11-arreter-les-comptes, N11.11-comptes-annuels, N11.11-comptes-arretes, N11.11-entrepreneur-individuel, N11.11-liasse-preparee, N11.11-societe-micro-entreprise, N11.12-apercu-pdf-description-comptabilite-description, N11.12-balance-lue-administrateur-fontaine-sas-mobile-e, N11.12-fec-controle-echoue, N11.12-fec-exercice-clos, N11.12-fec-exercice-en-cours, N11.12-fec-tenue-hors-de-piliqi, N11.12-fec-tenue-par-mon-cabinet, N11.12-fichier-fec-ou-ecritures-telecharge-apercu-son-d, N11.12-production-nouveau-fec-confirmation-avec-double-apres, N11.12-production-nouveau-fec-confirmation-avec-double, N11.14-bilan-d-ouverture-apercu, N11.14-bilan-d-ouverture-compte-inconnu, N11.14-bilan-d-ouverture-deja-importe, N11.14-bilan-d-ouverture-ecart, N11.14-bilan-d-ouverture-sans, N11.14-bilan-d-ouverture-valide, N11.14-bilan-d-ouverture-valider, N11.14-bilan-d-ouverture-vide, N11.17-apercu-pdf-registre-immobilisations-amortissemen, N11.17-page-balance-menu-entrepreneur-individuel-bnc-ma, N11.17-page-cloture-exercice-menu-entrepreneur-individu, N11.17-page-ecritures-menu-entrepreneur-individuel-bnc, N11.17-page-fichier-ecritures-menu-entrepreneur-individ, N11.17-page-grand-livre-menu-entrepreneur-individuel-bn, N11.17-page-lettrage-menu-entrepreneur-individuel-bnc-m, N11.17-page-tenue-exercice-menu-entrepreneur-individuel, N11.17-registre-des-immobilisations-et-des-amortissements, N11.2-apercu-pdf-livre-journal-societe, N11.2-autre-tenue, N11.2-brouillards-a-valider, N11.2-confirmation-suppression-brouillard-apres, N11.2-confirmation-suppression-brouillard, N11.2-ecritures-vide, N11.2-ecritures, N11.2-extourner, N11.2-figer-un-mois, N11.2-mois-fige-de-lui-meme, N11.2-societe-suspendue, N11.3-saisie-compte-hors-plan, N11.3-saisie-compte-nouvelle-subdivision-apres, N11.3-saisie-compte-nouvelle-subdivision, N11.3-saisie-equilibree, N11.3-saisie-mois-fige, N11.3-saisie-non-equilibree, N11.3-saisie-validee, N11.3-saisie-vide, N11.4-apercu-pdf-grand-livre-compte-apres-telecharger, N11.4-fenetre-designer-une-subdivision-apres, N11.4-fenetre-designer-une-subdivision, N11.4-fenetre-ouvrir-une-subdivision-apres, N11.4-fenetre-ouvrir-une-subdivision, N11.4-grand-livre-aucun-mouvement, N11.4-grand-livre-telecharger, N11.4-grand-livre-un-etablissement, N11.4-grand-livre, N11.4-plan-de-comptes-de-la-societe, N11.5-balance-comptes-auxiliaires, N11.5-balance-correction-en-cours, N11.5-balance-ecart, N11.5-balance-un-etablissement, N11.5-balance, N11.5-fenetre-telecharger-balance-pdf-csv-xlsx-apres, N11.5-fenetre-telecharger-balance-pdf-csv-xlsx, N11.6-lettrage-delettrer, N11.6-lettrage-ecart, N11.6-lettrage-tout-lettre, N11.6-lettrage, N11.7-affecter-a-classer, N11.7-affecter-parts-differentes, N11.7-affecter-un-remboursement, N11.7-affecter-une-operation, N11.7-aucune-banque, N11.7-banque-operations-a-affecter, N11.7-contre-passer-l-affectation, N11.7-fichier-liste-operations-banque-societe-telechar, N11.7-liste-remboursements-rapprocher-apres-affectatio, N11.7-remboursements-a-rapprocher, N11.8-ajouter-sans-date, N11.8-ajouter-une-immobilisation, N11.8-apercu-pdf-plan-amortissement-immobilisation, N11.8-apercu-pdf-tableau-immobilisations-amortissement, N11.8-immobilisation-fiche, N11.8-immobilisation-imprimante, N11.8-immobilisations, N11.8-sortir-ou-ceder, N11.9-ajouter-un-travail, N11.9-liste-travaux-inventaire-apres-marquer-sans-obje, N11.9-sans-objet-avec-motif, N11.9-tout-valide, N11.9-travail-inventaire-repris-sans-objet-faire-avant, N11.9-travaux-d-inventaire, N11.9-valider-le-stock, N11.9-valider-les-dotations, N11.9-valider-une-charge-constatee-d-avance
- `images-module-16/` : F16.11-comptabilite-sous-titre-tenue-dans-piliqi, F16.11-comptabilite-sous-titre-tenue-hors-de-piliqi, F16.12-affecter-mettre-en-attente, F16.17-cloture-compte-4711-et-etats, F16.23-lettrage-partiel, F16.8-saisie-desequilibree, F16.8-saisie-mois-fige, F16.8-saisie-piece-a-indiquer
- `images-module-17/` : N17.7-comptes-arretes-apres-enregistrement-arrete-prop, Q17.7-arreter-les-comptes-option-a
- `images-module-1d/` : images-module-10-E10.7-banque-du-cabinet-aucun-releve, images-module-10-E10.7-banque-du-cabinet-non-partagee, images-module-10-E10.7-banque-du-cabinet-plusieurs-comptes, images-module-11-E11.6-comptabilite-tenue-dans-piliqi, images-module-11-E11.6-comptabilite-tenue-hors-de-piliqi, images-module-11-N11.1-lecture-seule, images-module-11-N11.10-lecture-seule, images-module-11-N11.11-lecture-seule, images-module-11-N11.2-lecture-seule, images-module-11-N11.4-grand-livre-administrateur, images-module-11-N11.6-lettrage-lecture-seule, images-module-11-N11.7-banque-lecture-seule, images-module-11-N11.8-immobilisations-administrateur, images-module-11-N11.9-lecture-seule, images-module-14-E14.4-banque-lecture-seule, images-module-14-E14.4-comptabilite-lecture-seule, images-module-16-E16.1-comptabilite-apres-retrait-de-la-declaration, images-module-16-E16.1-comptabilite-expert-comptable-declare, images-module-16-E16.1-comptabilite-fec-remis, images-module-16-E16.1-comptabilite-fin-du-lien, images-module-16-E16.1-comptabilite-tenue-dans-piliqi, images-module-16-E16.1-comptabilite-tenue-par-mon-cabinet, images-module-23-E23.7-affecter-versement-du-prestataire-attente, images-module-23-E23.7-affecter-versement-du-prestataire-charge, images-module-23-E23.7-affecter-versement-du-prestataire-choix, images-module-23-E23.7-banque-versements-du-prestataire
- `images-module-23/` : N23.10-banque-versement-du-compte-de-la-societe, N23.7-banque-societe-apres-affectation-versement-strip
- `images-module-25/` : N25.11-page-interdite

### Votre comptable (15 € HT par mois) : 147 pages

Sans elle : pas d’entrée « Cabinet comptable » ni d’expert-comptable déclaré ; désignation et demande de rattachement proposent de l’ajouter ; à son retrait le lien finit le jour où le retrait prend effet, avec la copie des échanges (le cabinet voit le lien terminé : écran R16.1-synthese-lien-termine). Jamais proposée à un cabinet.

- `images-module-09-exemples/` : N9.1-cabinet-comptable-societe-vu-proprietaire, N9.1-mission-honoraires-societe-vu-proprietaire
- `images-module-11/` : N11.1-justificatifs-societe-vus-expert-comptable-decla
- `images-module-13/` : F13.16-dossier-sans-signataire, F13.16-equipe-lue-par-le-lien, F13.17-ont-acces-equipe-du-dossier, F13.19-code-avant-enregistrer-et-fin-du-lien, N13.1-page-cabinet-comptable-vue-jm-j-morel-proprietai, N13.2-fenetre-corriger-adresse-personne-invitee-expert-apres, N13.2-fenetre-corriger-adresse-personne-invitee-expert, N13.2-nouveau-lien-envoye-personne-expert-comptable-de-apres, N13.2-nouveau-lien-envoye-personne-expert-comptable-de, N13.2-page-cabinet-comptable-apres-designation-autre-c, N13.2-page-liaison-partage-vue-nl-n-lebrun-proprietair, N13.2-reactivation-personne-expert-comptable-declare-c-apres, N13.2-reactivation-personne-expert-comptable-declare-c, N13.2-reintegration-personne-retiree-expert-comptable-apres, N13.2-reintegration-personne-retiree-expert-comptable, N13.2-retrait-personne-expert-comptable-declare-confir-apres, N13.2-retrait-personne-expert-comptable-declare-confir, N13.2-suspension-personne-expert-comptable-declare-con-apres, N13.2-suspension-personne-expert-comptable-declare-con
- `images-module-15/` : F15.11-090-phrase-d-en-tete, F15.6-098-poser-une-question, F15.7-088-administrateur, F15.7-090-administrateur, F15.7-098-echanges-lecture-seule, N15.3-fenetre-nouveau-fil-client-j-morel-j-masson-suje-apres, N15.3-fenetre-nouveau-fil-client-j-morel-j-masson-suje, N15.4-anciens-echanges, N15.4-mon-expert-comptable-documents, N15.4-mon-expert-comptable-messages, N15.4-rattachement-au-cabinet, N15.4-visionneuse-copie-figee-echanges-pdf-remise-fin, N15.4-visionneuse-document-remis-cabinet-pdf-bulletins, N15.5-questions-de-votre-comptable, N15.7-documents-mon-cabinet-vus-administrateur-fontain, N15.7-documents-mon-cabinet-vus-r-lambert-administrate, N15.7-dossier-vu-cabinet-vu-fontaine-administrateur, N15.7-messages-mon-cabinet-vus-r-lambert-administrateu, N15.7-vue-ensemble-mon-cabinet-vue-r-lambert-administr
- `images-module-16/` : N16.1-classer-sans-ecriture, N16.1-fichier-depot-societe-telecharge-piece-jointe-ju, N16.1-joindre-a-une-ecriture, N16.1-joindre-a-une-operation-bancaire, N16.1-justificatifs-expert-comptable-declare, N16.1-pieces-declaration-retiree, N16.1-pieces-expert-comptable-declare-apres-classement, N16.1-pieces-expert-comptable-declare-apres-jointure-p-2, N16.1-pieces-expert-comptable-declare-apres-jointure-p
- `images-module-17/` : F17.10-F17.22-097-mission-et-honoraires-equipe, F17.12-F17.13-097-mission-et-honoraires-factures, F17.22-E15.1-088-cabinet-non-verifie, F17.22-E15.1-088-vue-d-ensemble, F17.22-F15.6-098-poser-une-question, F17.22-F15.7-088-administrateur, N17.17-revision-vue-par-la-societe-aucune-revision, N17.17-revision-vue-par-la-societe-visee-niveau-3, N17.17-revision-vue-par-la-societe, N17.7-lecture-pdf-lettre-mission-version-2, N17.7-lettre-de-mission-signature-du-client
- `images-module-18/` : E18.1-apercu-compte-rendu-dsn-societe, E18.2-apercu-document-juridique-depose-societe, F18.9-F17.22-E15.1-088-cabinet-non-verifie, F18.9-F17.22-E15.1-088-vue-d-ensemble, F18.9-F17.22-F15.6-098-poser-une-question, N18.1-apercu-piece-paie-deposee-bulletins-journal-paie, N18.2-fenetre-noter-formalite-cote-societe-apres, N18.2-fenetre-noter-formalite-cote-societe, N18.3-juridique-espace-jm-j-masson-proprietaire-sarl-t, N18.3-juridique-espace-nb-n-bernard-administrateur-sas, N18.4-fenetre-demander-variables-decembre-vue-expert-c-apres, N18.4-fenetre-demander-variables-decembre-vue-expert-c, N18.4-juridique-espace-cp-c-perrin-administrateur-sarl, N18.4-juridique-espace-sr-s-renaud-proprietaire-sarl-h, N18.4-paie-espace-cp-c-perrin-administrateur-sarl-troc, N18.4-paie-espace-jm-j-masson-proprietaire-sarl-troc-m, N18.4-relance-demande-variables-envoyee-echange-paie, N18.4-societe-compte-paie-en-lecture-seule, N18.4-societe-variables-du-mois, N18.9-juridique-espace-rl-r-lambert-administrateur-tou, N18.9-paie-espace-rl-r-lambert-administrateur-tous-eta
- `images-module-19/` : N19.1-fiche-comptage-ou-casse-validee-lue-lecture-seul-2
- `images-module-1c/` : images-module-18-N18.4-societe-compte-paie-en-lecture-seule, images-module-22-F21b.1-N18.4-societe-compte-paie-en-lecture-seule-bande
- `images-module-1d/` : images-module-09-E9.14-liaison-et-partage-facture-electronique, images-module-13-E13.1-liaison-et-partage-cabinet-lie, images-module-13-E13.1-liaison-et-partage-code-de-double-authentification, images-module-13-E13.1-liaison-et-partage-expert-comptable-declare, images-module-13-E13.2-ajouter-une-personne, images-module-13-E13.2-cabinet-comptable-cabinet-lie-verifie, images-module-13-E13.2-cabinet-comptable-expert-comptable-declare, images-module-13-E13.2-declarer-un-autre-expert-comptable, images-module-13-E13.2-designer-un-autre-cabinet, images-module-13-E13.2-fin-du-lien, images-module-13-E13.2-inviter-votre-expert-comptable, images-module-14-N14.1-ventes-et-achats-case-fermee, images-module-14-N14.1-ventes-et-achats-journaux, images-module-14-N14.1-ventes-et-achats-mois-par-mois, images-module-14-N14.1-ventes-et-achats-piece-ouverte, images-module-14-N14.1-ventes-et-achats-suivi-des-pieces, images-module-14-N14.2-etat-du-stock-expert-comptable, images-module-14-N14.2-etat-du-stock-sans-produit, images-module-15-E15.1-088-cabinet-non-verifie, images-module-15-E15.1-088-vue-d-ensemble, images-module-15-E15.3-090-fil-paie, images-module-15-E15.3-090-fil-vide, images-module-15-E15.3-090-messages, images-module-15-E15.4-091-copie-des-echanges, images-module-15-E15.4-091-depots-retirer, images-module-15-E15.6-001-a-faire-question-du-comptable, images-module-15-E15.6-018-factures-d-achat-puce-du-comptable, images-module-15-F15.7-098-administrateur, images-module-15-N15.1-echanges-expert-comptable, images-module-15-N15.1-echanges-sans-echange, images-module-15-N15.2-nouvelle-demande-expert-comptable, images-module-15-N15.5-fiche-de-la-piece, images-module-15-N15.5-fiche-lien-termine, images-module-15-N15.5-fiche-repondue, images-module-15-N15.5-repondre, images-module-16-N16.1-pieces-acces-incomplets, images-module-16-N16.1-pieces-exercice-clos, images-module-16-N16.1-pieces-expert-comptable-declare, images-module-17-E17.2-mission-et-honoraires-lettre-signee-par-les-deux-cotes, images-module-17-E17.2-mission-et-honoraires-mandat-temps-passe-et-ordre, images-module-17-F17.22-F15.7-098-administrateur, images-module-17-N17.7-lettre-de-mission-lecture-par-un-administrateur, images-module-18-E18.1-paie-correction, images-module-18-E18.1-paie-dsn-deposee-et-historique, images-module-18-E18.1-paie-pieces-deposees-et-dsn-a-deposer, images-module-18-E18.1-paie-variables-absences-entrees-sorties, images-module-18-E18.2-juridique-correction, images-module-18-E18.2-juridique-decision-deposee-et-formalites, images-module-18-E18.2-juridique-delai-passe, images-module-18-F18.9-F17.22-F15.7-098-administrateur, images-module-18-N18.4-expert-comptable-variables-du-mois, images-module-19-E19.13-etat-du-stock-expert-comptable, images-module-19-N19.1-comptages-et-casses-expert-comptable, images-module-20-E20.10-n14-1-piece-ouverte-fichiers-recus-et-documents-joints, images-module-22-F21b.2-F15.7-098-administrateur-bande
- `images-module-2/` : N2-ecran-justificatifs-expert-comptable-declare-s-m
- `images-module-20/` : N20.2-fiche-achat-piece-bloquee-et-question-du-comptable
- `images-module-22/` : F21b.1-N18.4-societe-compte-paie-en-lecture-seule-bande, F21b.2-F15.7-088-administrateur-bande, F21b.2-F15.7-090-administrateur-bande, F21b.2-F15.7-098-echanges-lecture-seule-bande, N21b.2-onglet-controles-dossier-vu-cabinet-lecture-seul

### Paiement par lien (20 € HT par mois) : 73 pages

Sans elle : pas d’entrée « Paiement en ligne », de compte Stripe à connecter ni de lien sur les factures ; après retrait, un lien déjà envoyé reste payable.

- `images-module-06/` : N6.11-ecran-page-retiree-sp16-aide-enregistrer-paiemen
- `images-module-1c/` : images-module-23-N23.5-integrations-administrateur
- `images-module-1d/` : images-module-06-E6.11-paiement-en-ligne-envoyer-par-e-mail, images-module-06-E6.11-paiement-en-ligne-lien-et-qr-code, images-module-06-E6.11-paiement-en-ligne-paye, images-module-06-E6.11-paiement-en-ligne-sans-compte-stripe, images-module-23-E23.1-fiche-facture-contestation, images-module-23-E23.1-fiche-facture-fenetre-lien-cree, images-module-23-E23.1-fiche-facture-fenetre-nouveau-lien, images-module-23-E23.1-fiche-facture-lien-devis-signe-hors-etablissement, images-module-23-E23.1-fiche-facture-paiement-en-attente, images-module-23-E23.1-lien-de-paiement-refus-compte-non-branche, images-module-23-E23.1-lien-de-paiement-refus-devis, images-module-23-E23.1-lien-de-paiement-refus-rien-a-payer, images-module-23-E23.1-message-envoye-payer-en-ligne, images-module-23-E23.1-message-envoye-recu-de-paiement, images-module-23-E23.1-message-envoye-recu-paiement-en-ligne, images-module-23-E23.11-journal-d-audit-paiement-en-ligne, images-module-23-E23.2-modele-envoi-payer-en-ligne, images-module-23-E23.2-modele-relance-payer-en-ligne, images-module-23-E23.3-facture-envoyer-par-e-mail-lien, images-module-23-E23.3-facture-relancer-lien, images-module-23-E23.9-a-faire-societe, images-module-23-N23.1-compte-a-reconnecter, images-module-23-N23.1-compte-branche, images-module-23-N23.1-compte-coupe-d-office, images-module-23-N23.1-compte-coupe, images-module-23-N23.1-compte-en-attente-de-verification, images-module-23-N23.1-compte-en-erreur, images-module-23-N23.1-compte-non-branche, images-module-23-N23.1-compte-poste-reconnu, images-module-23-N23.1-compte-societe-suspendue, images-module-23-N23.1-versements, images-module-23-N23.2-notifications-vide, images-module-23-N23.2-notifications, images-module-23-N23.6-fenetre-brancher-le-compte, images-module-23-N23.6-fenetre-brancher-titulaire-refuse, images-module-23-N23.6-fenetre-changer-le-secret, images-module-23-N23.6-fenetre-couper-le-compte, images-module-23-N23.6-fenetre-double-authentification, images-module-25-E25.2-societe-mise-en-demeure, images-module-25-E25.2-societe-suspension-levee, images-module-25-E25.7-etablissement-bandeau-suspendu, images-module-25-E25.8-a-faire-actes-de-l-editeur-administrateur, images-module-25-E25.8-a-faire-actes-de-l-editeur-proprietaire, images-module-26-E26.6-journal-d-audit-heure-repetee, images-module-2b-N10-politique-de-confidentialite, images-module-2b-N12-cookies-et-traceurs
- `images-module-23/` : EM23.1-email-paiement-en-ligne-conteste, EM23.2-email-compte-a-reconnecter, N23.1-compte-debranche, N23.1-compte-vue-du-responsable, N23.1-fiche-facture-avec-lien-retire-section-paiement, N23.11-compte-stripe-refuse, N23.11-confirmer-le-compte-stripe-nom-different, N23.11-confirmer-le-compte-stripe, N23.11-connexion-n-a-pas-abouti, N23.12-compte-d-un-etablissement, N23.12-fenetre-couper-compte-compte-propre-etablissemen-apres, N23.12-fenetre-couper-compte-compte-propre-etablissemen, N23.3-fiche-facture-fac-mtr-2027-000391-apres-relance, N23.3-page-publique-indisponible, N23.5-integrations-administrateur, N23.5-integrations-proprietaire, N23.8-compte-de-la-societe-branche, N23.8-compte-de-la-societe-non-branche, N23.8-compte-de-la-societe-poste-reconnu, N23.8-compte-stripe-propre-creteil-soleil-etat-coupe-m, N23.8-compte-stripe-societe-etat-coupe-page-n23-8-apre, N23.8-fenetre-brancher-le-compte-de-la-societe, N23.8-fenetre-couper-le-compte-de-la-societe, N23.8-fenetre-double-authentification, N23.9-paiement-en-ligne-compte-de-la-societe

### Caisse au comptoir (étude W27, remplacée par decision-editeur.md l. 55 : la caisse est dans le forfait, sans option ni prix) : 64 pages

Sans objet (decision-editeur.md l. 55) : aucune page ne montre d'option, de prix ni de ligne de caisse ; texte d'avant la décision : Changements écran par écran dans `../W27/etude-ecrans.json` et `.md` (écrits pour les quatre formules : la carte y ajoute la caisse hors du plafond de 79 €). Jamais proposée à un cabinet. Groupes de pages que W27 décrit sans les lister un par un : listes des établissements de Maison Ferrand ; e-mails et pages qui citent une facture de PILIQI de Mobile Express ; facture de PILIQI de Mobile Express importée en charge ; abonnement d'Atelier Morel (une caisse à Grands Champs) ; factures de Mobile Express vues par l'éditeur ; « Les caisses » retiré du menu d'une société qui n'a aucune caisse ; bulle de « Je vends moi-même ici » ; écrans du cabinet qui montrent une caisse (dessin au lot W28).

- `images-module-1/` : A-creation-etape-4
- `images-module-13/` : N13.5-invitation-du-cabinet-votre-abonnement-commence-sans-la-complete, N13.5-invitation-du-cabinet-votre-abonnement-commence, N13.5-invitation-du-cabinet
- `images-module-24/` : E24.1-verification-validee-abonnement-administrateur, E24.1-verification-validee-abonnement-proprietaire, E24.5-creation-derniere-etape-apres-la-validation, E24.5-creation-derniere-etape-avant-la-validation, E24.5-etablissements-compte-ce-mois, E24.6-a-faire-changement-de-prix, E24.8-premieres-etapes-rien-n-est-facture, E24.9-conditions-changent-prix, E24.9-conditions-generales-abonnement, EM24.11-email-le-prix-change, EM24.15-email-formule-ou-options-changees, N24.1-abonnement-actif, N24.1-abonnement-baisse-a-venir, N24.1-abonnement-carte-expire, N24.1-abonnement-en-retard, N24.1-abonnement-formule-propre, N24.1-abonnement-mandat-revoque, N24.1-abonnement-paiement-echoue, N24.1-abonnement-poste-reconnu, N24.1-abonnement-prix-annonce, N24.1-abonnement-resiliation-a-venir, N24.1-abonnement-suspension-annoncee, N24.1-abonnement-vue-de-l-administrateur, N24.10-changer-votre-formule-fenetre, N24.10-changer-votre-formule-formule-propre, N24.10-changer-votre-formule-refus-poste-reconnu, N24.10-changer-votre-formule-sous-la-complete, N24.11-premieres-etapes-votre-formule, N24.13-passer-a-l-annee-fenetre, N24.14-changer-votre-formule-prendre-la-complete, N24.2-factures-de-piliqi-avec-factures-avoir-et-reste-du, N24.3-fenetre-carte, N24.3-fenetre-code-incorrect, N24.3-fenetre-prelevement-sepa, N24.3-regler-maintenant-choix, N24.3-regler-maintenant-rien-a-payer, N24.3-regler-maintenant-virement, N24.4-resilier-date-future, N24.4-resilier-fenetre, N24.4-resilier-refus-code, N24.4-resilier-refus-nom, N24.4-resilier-refus-poste-reconnu, N24.5-liste-etablissements-maison-ferrand-avec-nouvel-2, N24.6-avoir-de-piliqi, N24.6-facture-de-piliqi-deux-territoires, N24.9-apercu-pdf-version-conditions-generales
- `images-module-25/` : N25.16-vue-du-mois, N25.18-statistiques-territoires, N25.21-ecrire-formule-propre, N25.21-geste-formule-propre-en-attente, N25.21-geste-formule-propre-refus-meme-operateur, N25.4-fiche-societe-validee-abonnement
- `site-public/` : SP1-accueil, SP10-aide-et-contact, SP16-aide-enregistrer-un-paiement-recu, SP2-ce-que-fait-piliqi, SP4-caisse-securisee, SP5-pour-votre-activite, SP7-securite-et-donnees, SP8-abonnements

## Anciennes versions, gardées telles quelles

- `images-module-1d/images-module-1b-E1.1-journal-d-audit-export-en-preparation.html` remplace : `images-module-1b/E1.1-journal-d-audit-export-en-preparation.html`
- `images-module-1d/images-module-1b-E1.1-journal-d-audit-menu-d-export.html` remplace : `images-module-1b/E1.1-journal-d-audit-menu-d-export.html`
- `images-module-1d/images-module-1b-E1.1-journal-d-audit-periode-et-export.html` remplace : `images-module-1b/E1.1-journal-d-audit-periode-et-export.html`
- `images-module-1d/images-module-2-S2-societe-resiliee.html` remplace : `images-module-2/S2-societe-resiliee.html`
- `images-module-1d/images-module-24-E24.1-verification-validee-abonnement-administrateur.html` remplace : `images-module-1c/images-module-24-E24.1-verification-validee-abonnement-administrateur.html`, `images-module-24/E24.1-verification-validee-abonnement-administrateur.html`
- `images-module-1d/images-module-24-E24.1-verification-validee-abonnement-proprietaire.html` remplace : `images-module-24/E24.1-verification-validee-abonnement-proprietaire.html`
- `images-module-1d/images-module-24-E24.10-apres-votre-depart-factures-de-piliqi.html` remplace : `images-module-24/E24.10-apres-votre-depart-factures-de-piliqi.html`
- `images-module-1d/images-module-24-E24.11-journal-d-audit-abonnement.html` remplace : `images-module-24/E24.11-journal-d-audit-abonnement.html`
- `images-module-1d/images-module-24-E24.2-societe-suspendue-par-l-editeur.html` remplace : `images-module-24/E24.2-societe-suspendue-par-l-editeur.html`
- `images-module-1d/images-module-24-E24.2-societe-suspendue-pour-impaye-administrateur.html` remplace : `images-module-1c/images-module-24-E24.2-societe-suspendue-pour-impaye-administrateur.html`, `images-module-24/E24.2-societe-suspendue-pour-impaye-administrateur.html`
- `images-module-1d/images-module-24-E24.2-societe-suspendue-pour-impaye-proprietaire.html` remplace : `images-module-24/E24.2-societe-suspendue-pour-impaye-proprietaire.html`
- `images-module-1d/images-module-24-E24.3-societe-resiliee-factures-et-reactivation.html` remplace : `images-module-24/E24.3-societe-resiliee-factures-et-reactivation.html`
- `images-module-1d/images-module-24-E24.4-menu-societe-abonnement.html` remplace : `images-module-24/E24.4-menu-societe-abonnement.html`
- `images-module-1d/images-module-24-E24.5-creation-derniere-etape-apres-la-validation.html` remplace : `images-module-24/E24.5-creation-derniere-etape-apres-la-validation.html`
- `images-module-1d/images-module-24-E24.5-creation-derniere-etape-avant-la-validation.html` remplace : `images-module-24/E24.5-creation-derniere-etape-avant-la-validation.html`
- `images-module-1d/images-module-24-E24.5-etablissements-compte-ce-mois.html` remplace : `images-module-24/E24.5-etablissements-compte-ce-mois.html`
- `images-module-1d/images-module-24-E24.5-fermer-un-etablissement-fenetre.html` remplace : `images-module-24/E24.5-fermer-un-etablissement-fenetre.html`
- `images-module-1d/images-module-24-E24.5-rouvrir-un-etablissement-fenetre.html` remplace : `images-module-24/E24.5-rouvrir-un-etablissement-fenetre.html`
- `images-module-1d/images-module-24-E24.6-a-faire-changement-de-prix.html` remplace : `images-module-24/E24.6-a-faire-changement-de-prix.html`
- `images-module-1d/images-module-24-E24.6-a-faire-moyen-de-paiement.html` remplace : `images-module-24/E24.6-a-faire-moyen-de-paiement.html`
- `images-module-1d/images-module-24-E24.6-a-faire-plateforme-a-designer.html` remplace : `images-module-24/E24.6-a-faire-plateforme-a-designer.html`
- `images-module-1d/images-module-24-E24.6-a-faire-retard-et-suspension.html` remplace : `images-module-24/E24.6-a-faire-retard-et-suspension.html`
- `images-module-1d/images-module-24-E24.6-a-faire-vue-de-l-administrateur.html` remplace : `images-module-1c/images-module-24-E24.6-a-faire-vue-de-l-administrateur.html`, `images-module-24/E24.6-a-faire-vue-de-l-administrateur.html`
- `images-module-1d/images-module-24-E24.7-a-attribuer-facture-de-piliqi.html` remplace : `images-module-24/E24.7-a-attribuer-facture-de-piliqi.html`
- `images-module-1d/images-module-24-E24.7-a-attribuer-importer-en-charge-de-toute-la-societe.html` remplace : `images-module-24/E24.7-a-attribuer-importer-en-charge-de-toute-la-societe.html`
- `images-module-1d/images-module-24-E24.7-a-attribuer-sans-le-bouton.html` remplace : `images-module-1c/images-module-24-E24.7-a-attribuer-sans-le-bouton.html`, `images-module-24/E24.7-a-attribuer-sans-le-bouton.html`
- `images-module-1d/images-module-24-E24.8-premieres-etapes-rien-n-est-facture.html` remplace : `images-module-24/E24.8-premieres-etapes-rien-n-est-facture.html`
- `images-module-1d/images-module-24-E24.9-conditions-changent-prix.html` remplace : `images-module-24/E24.9-conditions-changent-prix.html`
- `images-module-1d/images-module-24-E24.9-conditions-generales-abonnement.html` remplace : `images-module-24/E24.9-conditions-generales-abonnement.html`
- `images-module-1d/images-module-24-N24.1-abonnement-cabinet-espace-du-cabinet.html` remplace : `images-module-24/N24.1-abonnement-cabinet-espace-du-cabinet.html`
- `images-module-1d/images-module-24-N24.1-abonnement-cabinet.html` remplace : `images-module-24/N24.1-abonnement-cabinet.html`
- `images-module-1d/images-module-24-N24.1-abonnement-compte-sans-acces.html` remplace : `images-module-1c/images-module-24-N24.1-abonnement-compte-sans-acces.html`, `images-module-24/N24.1-abonnement-compte-sans-acces.html`
- `images-module-1d/images-module-24-N24.1-abonnement-vue-de-l-administrateur.html` remplace : `images-module-1c/images-module-24-N24.1-abonnement-vue-de-l-administrateur.html`, `images-module-24/N24.1-abonnement-vue-de-l-administrateur.html`
- `images-module-1d/images-module-24-R24.1-inviter-sur-piliqi-qui-paie.html` remplace : `images-module-24/R24.1-inviter-sur-piliqi-qui-paie.html`
- `images-module-1d/images-module-24-R24.2-accueil-du-cabinet-espace-du-cabinet.html` remplace : `images-module-24/R24.2-accueil-du-cabinet-espace-du-cabinet.html`
- `images-module-1d/images-module-24-R24.2-accueil-du-cabinet-menu-et-a-faire.html` remplace : `images-module-24/R24.2-accueil-du-cabinet-menu-et-a-faire.html`
- `images-module-1d/images-module-25-E25.1-journal-d-audit-actes-de-l-editeur.html` remplace : `images-module-25/E25.1-journal-d-audit-actes-de-l-editeur.html`
- `images-module-1d/images-module-25-E25.1-journal-d-audit-intervention-de-l-editeur.html` remplace : `images-module-25/E25.1-journal-d-audit-intervention-de-l-editeur.html`
- `images-module-1d/images-module-25-E25.2-societe-mise-en-demeure.html` remplace : `images-module-25/E25.2-societe-mise-en-demeure.html`
- `images-module-1d/images-module-25-E25.2-societe-suspendue-par-l-editeur-motif-proprietaire.html` remplace : `images-module-25/E25.2-societe-suspendue-par-l-editeur-motif-proprietaire.html`
- `images-module-1d/images-module-25-E25.2-societe-suspension-levee.html` remplace : `images-module-25/E25.2-societe-suspension-levee.html`
- `images-module-1d/images-module-25-E25.3-societe-revoquee.html` remplace : `images-module-25/E25.3-societe-revoquee.html`
- `images-module-1d/images-module-25-E25.7-etablissement-bandeau-suspendu.html` remplace : `images-module-25/E25.7-etablissement-bandeau-suspendu.html`
- `images-module-1d/images-module-25-E25.8-a-faire-actes-de-l-editeur-administrateur.html` remplace : `images-module-1c/images-module-25-E25.8-a-faire-actes-de-l-editeur-administrateur.html`, `images-module-25/E25.8-a-faire-actes-de-l-editeur-administrateur.html`
- `images-module-1d/images-module-25-E25.8-a-faire-actes-de-l-editeur-proprietaire.html` remplace : `images-module-25/E25.8-a-faire-actes-de-l-editeur-proprietaire.html`
- `images-module-1d/images-module-25-R25.2-menu-du-cabinet-assistance-de-piliqi.html` remplace : `images-module-25/R25.2-menu-du-cabinet-assistance-de-piliqi.html`
- `images-module-1d/images-module-26-N26.2-maintenance-bandeau-cabinet.html` remplace : `images-module-26/N26.2-maintenance-bandeau-cabinet.html`
- `images-module-1d/images-module-26-N26.3-trop-de-demandes-cabinet.html` remplace : `images-module-26/N26.3-trop-de-demandes-cabinet.html`
- `images-module-1d/images-module-26-N26.4-connexion-cabinet-perdue.html` remplace : `images-module-26/N26.4-connexion-cabinet-perdue.html`
- `images-module-1d/images-module-26-R26.1-menu-du-compte-du-cabinet-informations-legales.html` remplace : `images-module-26/R26.1-menu-du-compte-du-cabinet-informations-legales.html`
- `images-module-1d/images-module-26-R26.1-menu-du-compte-du-cabinet-ouvert.html` remplace : `images-module-26/R26.1-menu-du-compte-du-cabinet-ouvert.html`
- `images-module-1d/images-module-26-R26.2-carte-de-notification-cabinet-ouverture-de-session.html` remplace : `images-module-26/R26.2-carte-de-notification-cabinet-ouverture-de-session.html`
- `images-module-1d/images-module-26-R26.2-carte-de-notification-cabinet-trois-cartes.html` remplace : `images-module-26/R26.2-carte-de-notification-cabinet-trois-cartes.html`
- `images-module-1d/images-module-26-R26.2-carte-de-notification-cabinet-une-carte.html` remplace : `images-module-26/R26.2-carte-de-notification-cabinet-une-carte.html`

## Pages écartées

### honoraires du cabinet ou loyer « … € HT par mois », sans rapport avec l’abonnement (72)

`images-module-03/E3.11-dossier-fiche-fiscalite-reglages-de-la-societe.html`, `images-module-13/N13.1-dossier-dr-k-apres-refus-sa-demande-lien.html`, `images-module-15/E15.2-089-a-faire.html`, `images-module-15/F15.6-098-poser-une-question.html`, `images-module-15/F15.7-098-administrateur.html`, `images-module-15/N15.2-signature-lettre-mission-proprietaire-client-lec.html`, `images-module-15/N15.3-repondre-controle.html`, `images-module-15/N15.3-repondre-envoyee.html`, `images-module-15/N15.3-repondre-fichiers.html`, `images-module-15/N15.3-repondre-photos.html`, `images-module-15/N15.3-repondre-refus-fichiers.html`, `images-module-15/N15.3-repondre-sans-document.html`, `images-module-15/N15.3-repondre.html`, `images-module-16/N16.1-demande-lien-dr-k-refusee.html`, `images-module-16/R16.1-synthese-client-non-lie.html`, `images-module-16/R16.1-synthese-lien-insuffisant.html`, `images-module-16/R16.1-synthese-lien-termine.html`, `images-module-16/R16.1-synthese-sans-signataire.html`, `images-module-16/R16.1-synthese-societe-suspendue.html`, `images-module-16/R16.1-synthese-tenue-hors-de-piliqi.html`, `images-module-16/R16.1-synthese-tenue-par-mon-cabinet.html`, `images-module-16/R16.2-fiche-chef-de-mission.html`, `images-module-17/E17.2-mission-et-honoraires-lettre-signee-par-les-deux-cotes.html`, `images-module-17/E17.2-mission-et-honoraires-mandat-temps-passe-et-ordre.html`, `images-module-17/F17.10-F17.22-097-mission-et-honoraires-equipe.html`, `images-module-17/F17.12-F17.13-097-mission-et-honoraires-factures.html`, `images-module-17/F17.20-R16.1-synthese-client-non-lie.html`, `images-module-17/F17.22-F15.6-098-poser-une-question.html`, `images-module-17/F17.22-F15.7-098-administrateur.html`, `images-module-17/N17.16-fenetre-preparer-la-lettre-de-mission-apres.html`, `images-module-17/N17.16-fenetre-preparer-la-lettre-de-mission-premiere-lettre.html`, `images-module-17/N17.16-fenetre-preparer-la-lettre-de-mission-refus.html`, `images-module-17/N17.16-fenetre-preparer-la-lettre-de-mission-sans-modele.html`, `images-module-17/N17.16-fenetre-preparer-la-lettre-de-mission.html`, `images-module-17/N17.6-lettre-de-mission-modele-et-rubriques.html`, `images-module-17/N17.6-lettre-de-mission-signer-pour-le-cabinet.html`, `images-module-17/N17.7-lecture-pdf-lettre-mission-version-2.html`, `images-module-17/N17.7-lettre-de-mission-lecture-par-un-administrateur.html`, `images-module-17/N17.7-lettre-de-mission-signature-du-client.html`, `images-module-17/R17.4-mission-chef-de-mission.html`, `images-module-17/R17.4-mission-collaboratrice-son-temps.html`, `images-module-17/R17.4-mission-lettre-non-signee.html`, `images-module-17/R17.4-mission-signataire-lettre-a-signer.html`, `images-module-17/R17.4-mission-signee-hors-de-piliqi.html`, `images-module-17/R17.4-mission-temps-au-dela-du-budget.html`, `images-module-18/F18.2-R16.2-fiche-chef-de-mission.html`, `images-module-18/F18.6-N17.6-lettre-de-mission-signer-pour-le-cabinet.html`, `images-module-18/F18.9-F17.22-F15.6-098-poser-une-question.html`, `images-module-18/F18.9-F17.22-F15.7-098-administrateur.html`, `images-module-18/F18.9-R16.1-synthese-tenue-par-mon-cabinet.html`, `images-module-1c/images-module-15-F15.7-098-administrateur.html`, `images-module-1c/images-module-17-F17.22-F15.7-098-administrateur.html`, `images-module-1c/images-module-17-N17.7-lettre-de-mission-lecture-par-un-administrateur.html`, `images-module-1c/images-module-18-F18.9-F17.22-F15.7-098-administrateur.html`, `images-module-1c/images-module-22-F21b.2-F15.7-098-administrateur-bande.html`, `images-module-1d/images-module-15-E15.2-089-a-faire.html`, `images-module-1d/images-module-15-F15.7-098-administrateur.html`, `images-module-1d/images-module-17-E17.2-mission-et-honoraires-lettre-signee-par-les-deux-cotes.html`, `images-module-1d/images-module-17-E17.2-mission-et-honoraires-mandat-temps-passe-et-ordre.html`, `images-module-1d/images-module-17-F17.22-F15.7-098-administrateur.html`, `images-module-1d/images-module-17-N17.7-lettre-de-mission-lecture-par-un-administrateur.html`, `images-module-1d/images-module-18-F18.9-F17.22-F15.7-098-administrateur.html`, `images-module-1d/images-module-22-F21b.2-F15.7-098-administrateur-bande.html`, `images-module-20/F20.1-N15.3-repondre-refus-fichiers-trop-lourd.html`, `images-module-22/F21b.2-F15.7-098-administrateur-bande.html`, `images-module-26/F26.2-dossier-fiche-echeance-maison-ferrand.html`, `images-module-26/F26.2-dossier-fiche-fiscalite-maison-ferrand.html`, `images-module-26/F26.2-fiche-chef-de-mission-atelier-morel.html`, `images-module-26/N26.1-revue-annuelle-vigilance-dossier-cabinet.html`, `images-module-26b/F14.11a-F26.2-fiche-chef-de-mission-atelier-morel.html`, `images-module-26b/F14.11a-R16.1-synthese-tenue-par-mon-cabinet.html`, `images-module-26b/F26.22-R16.2-fiche-chef-de-mission.html`

### « 2 comptes en plus du vôtre » : décompte des comptes de l’équipe, sans formule ni prix (2)

`images-module-03/E3.5-menu-de-la-societe-version-des-regles.html`, `images-module-1d/images-module-03-E3.5-menu-de-la-societe-version-des-regles.html`

### réglages fiscaux (crédit de TVA, régimes) : « abonnement » ou « formule » sans rapport avec l’abonnement à PILIQI (7)

`images-module-03/E3.8-a-faire-franchise-documents-et-versions.html`, `images-module-03/E3.8-a-faire-regimes-et-exercice.html`, `images-module-03/F3.15-dossier-fiche-echeance-vers-le.html`, `images-module-03/N3.5-saisie-ou-modification-credit-tva-depart-societe-apres.html`, `images-module-03/N3.5-saisie-ou-modification-credit-tva-depart-societe.html`, `images-module-1d/images-module-03-E3.8-a-faire-franchise-documents-et-versions.html`, `images-module-1d/images-module-03-E3.8-a-faire-regimes-et-exercice.html`

### même numéro d’écran qu’une page à changer, mais aucune formule ni prix dans celle-ci (8)

`images-module-06/N6.11-ventes-en-attente-repris-ailleurs.html`, `images-module-06/N6.11-ventes-en-attente.html`, `images-module-11/N11.15-a-faire-plafond-du-micro.html`, `images-module-11/N11.15-faire-r-lemoine-sans-rappel-formules-passage-ree.html`, `images-module-13/N13.5-invitation-cabinet-refusee-client-confirmation.html`, `images-module-13/N13.5-invitation-du-cabinet-adresse-deja-utilisee.html`, `images-module-13/N13.5-invitation-du-cabinet-cabinet-suspendu.html`, `images-module-13/N13.5-invitation-du-cabinet-lien-plus-valable.html`

### formule d’hébergement d’un produit (hôtel) (3)

`images-module-08/E8.5-produit-formule-hebergement.html`, `images-module-08/N8.2-sejour-formule-petit-dejeuner.html`, `images-module-1d/images-module-08-E8.5-produit-formule-hebergement.html`

### copie « avant » (depart-*) : jamais modifiée (128)

`images-module-15/depart-E15.2-089-a-faire.html`, `images-module-15/depart-F15.6-098-poser-une-question.html`, `images-module-15/depart-F15.7-098-administrateur.html`, `images-module-16/depart-R16.1-synthese-a-faire-de-la-comptabilite.html`, `images-module-16/depart-R16.1-synthese-client-non-lie.html`, `images-module-16/depart-R16.1-synthese-lien-insuffisant.html`, `images-module-16/depart-R16.1-synthese-lien-termine.html`, `images-module-16/depart-R16.1-synthese-sans-signataire.html`, `images-module-16/depart-R16.1-synthese-societe-suspendue.html`, `images-module-16/depart-R16.1-synthese-tenue-dans-piliqi.html`, `images-module-16/depart-R16.1-synthese-tenue-hors-de-piliqi.html`, `images-module-16/depart-R16.1-synthese-tenue-par-mon-cabinet.html`, `images-module-16/depart-R16.2-fiche-chef-de-mission.html`, `images-module-16/depart-R16.2-fiche-collaboratrice.html`, `images-module-17/depart-E17.2-mission-et-honoraires-lettre-signee-par-les-deux-cotes.html`, `images-module-17/depart-E17.2-mission-et-honoraires-mandat-temps-passe-et-ordre.html`, `images-module-17/depart-F17.10-F17.22-097-mission-et-honoraires-equipe.html`, `images-module-17/depart-F17.12-F17.13-097-mission-et-honoraires-factures.html`, `images-module-17/depart-F17.20-R16.1-synthese-client-non-lie.html`, `images-module-17/depart-F17.22-F15.6-098-poser-une-question.html`, `images-module-17/depart-F17.22-F15.7-098-administrateur.html`, `images-module-17/depart-N17.4-temps-passe-du-dossier-par-membre.html`, `images-module-17/depart-N17.6-lettre-de-mission-deposer-hors-de-piliqi.html`, `images-module-17/depart-N17.6-lettre-de-mission-envoyer-au-client-et-versions.html`, `images-module-17/depart-N17.6-lettre-de-mission-modele-et-rubriques.html`, `images-module-17/depart-N17.7-lettre-de-mission-lecture-par-un-administrateur.html`, `images-module-17/depart-N17.7-lettre-de-mission-signature-du-client.html`, `images-module-17/depart-R17.4-mission-chef-de-mission.html`, `images-module-17/depart-R17.4-mission-collaboratrice-son-temps.html`, `images-module-17/depart-R17.4-mission-lettre-non-signee.html`, `images-module-17/depart-R17.4-mission-signataire-lettre-a-signer.html`, `images-module-17/depart-R17.4-mission-signee-hors-de-piliqi.html`, `images-module-17/depart-R17.4-mission-temps-au-dela-du-budget.html`, `images-module-18/depart-F18.2-R16.2-fiche-chef-de-mission.html`, `images-module-18/depart-F18.6-N17.6-lettre-de-mission-signer-pour-le-cabinet.html`, `images-module-18/depart-F18.9-F17.22-F15.6-098-poser-une-question.html`, `images-module-18/depart-F18.9-F17.22-F15.7-098-administrateur.html`, `images-module-18/depart-F18.9-R16.1-synthese-tenue-par-mon-cabinet.html`, `images-module-1b/depart-E1.1-journal-d-audit-export-en-preparation.html`, `images-module-1b/depart-E1.1-journal-d-audit-menu-d-export.html`, `images-module-1b/depart-E1.1-journal-d-audit-periode-et-export.html`, `images-module-1c/depart-images-module-15-F15.7-098-administrateur.html`, `images-module-1c/depart-images-module-17-F17.22-F15.7-098-administrateur.html`, `images-module-1c/depart-images-module-17-N17.7-lettre-de-mission-lecture-par-un-administrateur.html`, `images-module-1c/depart-images-module-18-F18.9-F17.22-F15.7-098-administrateur.html`, `images-module-1c/depart-images-module-22-F21b.2-F15.7-098-administrateur-bande.html`, `images-module-1c/depart-images-module-24-E24.1-verification-validee-abonnement-administrateur.html`, `images-module-1c/depart-images-module-24-E24.2-societe-suspendue-pour-impaye-administrateur.html`, `images-module-1c/depart-images-module-24-E24.6-a-faire-vue-de-l-administrateur.html`, `images-module-1c/depart-images-module-24-N24.1-abonnement-vue-de-l-administrateur.html`, `images-module-1c/depart-images-module-25-E25.8-a-faire-actes-de-l-editeur-administrateur.html`, `images-module-1d/depart-images-module-15-F15.7-098-administrateur.html`, `images-module-1d/depart-images-module-17-F17.22-F15.7-098-administrateur.html`, `images-module-1d/depart-images-module-17-N17.7-lettre-de-mission-lecture-par-un-administrateur.html`, `images-module-1d/depart-images-module-18-F18.9-F17.22-F15.7-098-administrateur.html`, `images-module-1d/depart-images-module-22-F21b.2-F15.7-098-administrateur-bande.html`, `images-module-1d/depart-images-module-24-E24.6-a-faire-vue-de-l-administrateur.html`, `images-module-1d/depart-images-module-24-N24.1-abonnement-cabinet-espace-du-cabinet.html`, `images-module-1d/depart-images-module-24-N24.1-abonnement-cabinet.html`, `images-module-1d/depart-images-module-24-N24.1-abonnement-vue-de-l-administrateur.html`, `images-module-1d/depart-images-module-24-R24.1-inviter-sur-piliqi-qui-paie.html`, `images-module-1d/depart-images-module-24-R24.2-accueil-du-cabinet-menu-et-a-faire.html`, `images-module-1d/depart-images-module-25-E25.8-a-faire-actes-de-l-editeur-administrateur.html`, `images-module-1d/depart-images-module-25-R25.2-menu-du-cabinet-assistance-de-piliqi.html`, `images-module-1d/depart-images-module-26-N26.2-maintenance-bandeau-cabinet.html`, `images-module-1d/depart-images-module-26-N26.3-trop-de-demandes-cabinet.html`, `images-module-1d/depart-images-module-26-N26.4-connexion-cabinet-perdue.html`, `images-module-1d/depart-images-module-26-R26.1-menu-du-compte-du-cabinet-informations-legales.html`, `images-module-1d/depart-images-module-26-R26.1-menu-du-compte-du-cabinet-ouvert.html`, `images-module-1d/depart-images-module-26-R26.2-carte-de-notification-cabinet-ouverture-de-session.html`, `images-module-1d/depart-images-module-26-R26.2-carte-de-notification-cabinet-trois-cartes.html`, `images-module-1d/depart-images-module-26-R26.2-carte-de-notification-cabinet-une-carte.html`, `images-module-20/depart-F20.1-N15.3-repondre-refus-fichiers-trop-lourd.html`, `images-module-22/depart-C21b.4-pdf-attestation-de-depart-garder-jusqu-aux-delais-legaux.html`, `images-module-22/depart-F21b.2-F15.7-098-administrateur-bande.html`, `images-module-24/depart-E24.1-verification-validee-abonnement-administrateur.html`, `images-module-24/depart-E24.1-verification-validee-abonnement-proprietaire.html`, `images-module-24/depart-E24.10-apres-votre-depart-factures-de-piliqi.html`, `images-module-24/depart-E24.11-journal-d-audit-abonnement.html`, `images-module-24/depart-E24.2-societe-suspendue-par-l-editeur.html`, `images-module-24/depart-E24.2-societe-suspendue-pour-impaye-administrateur.html`, `images-module-24/depart-E24.2-societe-suspendue-pour-impaye-proprietaire.html`, `images-module-24/depart-E24.3-societe-resiliee-factures-et-reactivation.html`, `images-module-24/depart-E24.4-menu-societe-abonnement.html`, `images-module-24/depart-E24.5-creation-derniere-etape-apres-la-validation.html`, `images-module-24/depart-E24.5-creation-derniere-etape-avant-la-validation.html`, `images-module-24/depart-E24.5-etablissements-compte-ce-mois.html`, `images-module-24/depart-E24.5-fermer-un-etablissement-fenetre.html`, `images-module-24/depart-E24.5-rouvrir-un-etablissement-fenetre.html`, `images-module-24/depart-E24.6-a-faire-changement-de-prix.html`, `images-module-24/depart-E24.6-a-faire-moyen-de-paiement.html`, `images-module-24/depart-E24.6-a-faire-plateforme-a-designer.html`, `images-module-24/depart-E24.6-a-faire-retard-et-suspension.html`, `images-module-24/depart-E24.6-a-faire-vue-de-l-administrateur.html`, `images-module-24/depart-E24.7-a-attribuer-facture-de-piliqi.html`, `images-module-24/depart-E24.7-a-attribuer-importer-en-charge-de-toute-la-societe.html`, `images-module-24/depart-E24.7-a-attribuer-sans-le-bouton.html`, `images-module-24/depart-E24.8-premieres-etapes-rien-n-est-facture.html`, `images-module-24/depart-E24.9-conditions-changent-prix.html`, `images-module-24/depart-E24.9-conditions-generales-abonnement.html`, `images-module-24/depart-F24.1-societe-suspendue-declaration-de-tva.html`, `images-module-24/depart-R24.1-dossiers-invitations-envoyees-qui-paie.html`, `images-module-24/depart-R24.1-inviter-sur-piliqi-qui-paie.html`, `images-module-24/depart-R24.2-accueil-du-cabinet-espace-du-cabinet.html`, `images-module-24/depart-R24.2-accueil-du-cabinet-menu-et-a-faire.html`, `images-module-25/depart-E25.1-journal-d-audit-actes-de-l-editeur.html`, `images-module-25/depart-E25.1-journal-d-audit-intervention-de-l-editeur.html`, `images-module-25/depart-E25.2-societe-mise-en-demeure.html`, `images-module-25/depart-E25.2-societe-suspendue-par-l-editeur-motif-proprietaire.html`, `images-module-25/depart-E25.2-societe-suspension-levee.html`, `images-module-25/depart-E25.3-societe-revoquee.html`, `images-module-25/depart-E25.7-etablissement-bandeau-suspendu.html`, `images-module-25/depart-E25.8-a-faire-actes-de-l-editeur-administrateur.html`, `images-module-25/depart-E25.8-a-faire-actes-de-l-editeur-proprietaire.html`, `images-module-25/depart-F25.7-journal-d-audit-filtre-origine-l-editeur.html`, `images-module-25/depart-R25.2-menu-du-cabinet-assistance-de-piliqi.html`, `images-module-26/depart-E26.6-journal-d-audit-heure-repetee.html`, `images-module-26/depart-F26.2-dossier-fiche-echeance-maison-ferrand.html`, `images-module-26/depart-F26.2-dossier-fiche-fiscalite-maison-ferrand.html`, `images-module-26/depart-F26.2-fiche-chef-de-mission-atelier-morel.html`, `images-module-26/depart-R26.1-menu-du-compte-du-cabinet-informations-legales.html`, `images-module-26/depart-R26.1-menu-du-compte-du-cabinet-ouvert.html`, `images-module-26/depart-R26.2-carte-de-notification-cabinet-ouverture-de-session.html`, `images-module-26/depart-R26.2-carte-de-notification-cabinet-trois-cartes.html`, `images-module-26/depart-R26.2-carte-de-notification-cabinet-une-carte.html`, `images-module-26b/depart-F14.11a-F26.2-fiche-chef-de-mission-atelier-morel.html`, `images-module-26b/depart-F14.11a-R16.1-synthese-tenue-par-mon-cabinet.html`, `images-module-26b/depart-F26.22-R16.2-fiche-chef-de-mission.html`

### même numéro d’écran qu’une page à changer, sans texte de formule à l’image (4)

`images-module-1b/N1.1-liste-etablissements-apres-changement-etablissem.html`, `images-module-1b/N1.3-equipe-etablissement-apres-redonner-acces-vidal.html`, `images-module-1b/N1.3-equipe-redonner-l-acces.html`, `images-module-1b/N1.3-ne-plus-indiquer-etablissement-comme-principal-c-apres.html`

### page de référence des menus, sans texte de formule à changer (1)

`images-module-1d/REF-14-menu-proprietaire-administration-du-cabinet.html`

### journal d’audit : heure répétée, sans formule (2)

`images-module-1d/images-module-26-E26.6-journal-d-audit-heure-repetee.html`, `images-module-26/E26.6-journal-d-audit-heure-repetee.html` — à modifier : « 000009, 235,20 € » devient le montant de la facture de septembre 2027 de Mobile Express à la carte (consignes-ecrans.md, CARTE-4)

### page d’index d’une galerie (pas un écran) (7)

`images-module-05/index.html`, `images-module-08/index.html`, `images-module-11/index.html`, `images-module-13/index.html`, `images-module-16/index.html`, `images-module-24/index.html`, `images-module-25/index.html`
