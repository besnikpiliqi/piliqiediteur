# Écrans à dessiner : abonnement des cabinets d'expertise comptable

Étude du 22/12/2026 (raisons et règles : `proposition.md`, même dossier). Les écrans suivent les options a des questions QCAB1 à QCAB10 ; un écran qui dépend d'une autre réponse le dit. Aucun ne se code avant que son image soit acceptée par l'éditeur (protocole, point 8). Chacun se dessine comme les autres, en clair et en sombre, à 390 et 1280 pixels de large.

Les chemins partent de `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/`. « À redessiner » : l'écran existe, on le complète ; « neuf » : il n'existe pas ; « à vérifier » : à relire, peut-être sans changement.

Ces écrans s'écrivent avec les mots de la carte (forfait, fonctions, « Votre comptable »), une fois le passage à la carte fait ; les données fixes restent celles de la maquette (Cabinet Exemple, SARL Boulangerie des Quais).

## 1. Site public

| N° | Écran | État | Ce qui change | Dépend de |
|---|---|---|---|---|
| 1 | `site-public/SP17-abonnement-des-cabinets.html` | neuf | Page « Abonnement des cabinets » : titre « Votre cabinet sur PILIQI : 0 € HT par mois » ; ce qui est compris ; ce qui se paie (prix HT) ; ce qui n'est jamais proposé à un cabinet et pourquoi ; vos clients (ce qu'ils paient, 3 mois offerts, « PILIQI ne vous verse rien ») ; simulateur en deux volets (votre cabinet, un de vos clients) calculé dans le navigateur ; comment commencer ; conditions ; questions fréquentes ; bouton « Inscrire mon cabinet ». Un état du simulateur par réglage (1 membre ; 6 membres et 2 bureaux ; à l'année) | QCAB1, QCAB3, QCAB5, QCAB10 |
| 2 | `site-public/SP6-cabinets.html` | à redessiner | Bloc « Votre abonnement : 0 € HT par mois » avec lien vers SP17 ; bouton « Inscrire mon cabinet » au lieu de « Inscrire ma société » | QCAB10 |
| 3 | `site-public/SP8-abonnements.html` | à redessiner | Encadré « Vous êtes un cabinet d'expertise comptable ? » vers SP17 ; pour une entreprise, « Invitée par votre expert-comptable : 3 mois offerts » | QCAB5, QCAB10 |
| 4 | `site-public/SP13-avec-votre-comptable.html` | à vérifier | Une phrase sur l'Offre de bienvenue quand la société naît de l'invitation de son cabinet | QCAB5 |
| 5 | `site-public/SP18-trouver-un-cabinet.html` | neuf, seulement si l'annuaire est retenu | Annuaire public : champ code postal, liste de vingt fiches au plus, rangées par proximité puis par nom, fiche publiée (dénomination, ville, site, contact, présentation, « accepte de nouveaux clients ») ; état vide ; état « aucun résultat » | QCAB7 |
| 6 | `images-module-24/E24.9-conditions-generales-abonnement.html` | à redessiner | Partie « Cabinets » des conditions générales : Offre cabinet, conditions (vérification à l'Ordre, usage pour l'activité d'expertise comptable, un compte par personne), fin avec préavis de six mois ; Offre de bienvenue des clients | QCAB1, QCAB4, QCAB5 |
| 7 | `images-module-03/F3.7-la-societe-type-de-societe.html` | à vérifier | Au choix « Cabinet d'expertise comptable » : « 0 € HT par mois une fois vérifié à l'Ordre » et lien vers SP17 | QCAB1 |

## 2. Espace du cabinet

| N° | Écran | État | Ce qui change | Dépend de |
|---|---|---|---|---|
| 8 | `images-module-24/N24.1-abonnement-cabinet.html` | à redessiner | « Offre cabinet · 0 € HT par mois, depuis le … » ; ce qui est compris ; ce qui se paie ce mois-ci, ou « Rien à payer ce mois-ci » ; « Aucun moyen de paiement n'est demandé tant que rien n'est à payer » ; prochaine facture ou « aucune facture prévue » ; bloc « Historique de votre offre » (validation, vérification, début de l'offre, options) ; bloc « Vos avantages » (fiche de l'annuaire, aide) ; la liste des établissements comptés ne garde que les établissements payés | QCAB1, QCAB3, QCAB7 |
| 9 | `images-module-24/N24.1-abonnement-cabinet-espace-du-cabinet.html` | à redessiner (ou retirer) | La ligne « Espace du cabinet » disparaît : un cabinet sans établissement ouvert ne paie que ses options (membres au-delà de 3, factures en plus). L'écran devient l'état « Offre cabinet, siège fermé, avec un membre en plus » (5 € HT) | QCAB1, QCAB3 |
| 10 | `images-module-24/N24.1-fenetre-changer-votre-formule-vos-options-cabine.html` et `…-cabine-apres.html` | à redessiner | Version du cabinet : membres en plus, factures en plus, chaque mois ou à l'année ; une ligne grise « Jamais proposé à un cabinet : caisse, « Votre comptable », « Stock et fidélité » » ; plus de choix de formule | QCAB1, QCAB3 |
| 11 | `images-module-24/N24.1-onglet-factures-piliqi-cabinet-exemple.html` | à redessiner | Une facture avec « Offre cabinet · 0,00 € HT » puis « 1 membre en plus · 5,00 € HT » ; et l'état vide « Aucune facture : rien n'a été dû » (s'inspirer de `images-module-24/N24.2-factures-de-piliqi-vide.html`) | QCAB1 |
| 12 | `images-module-24/N24.1-fenetre-passer-annee-cabinet-exemple.html` et `…-apres.html` | à redessiner | 15 % de moins sur les seules lignes payées ; si rien n'est payé, « Rien à payer à l'année » et bouton désactivé | QCAB1 |
| 13 | `images-module-24/N24.2-fenetre-changer-moyen-paiement-cabinet-exemple.html` | à redessiner | Phrase « Aucun moyen de paiement n'est demandé tant que rien n'est à payer » quand aucune option ne se paie | QCAB1 |
| 14 | `images-module-24/N24.1-fenetre-resilier-abonnement-cabinet-exemple.html` | à vérifier | Texte des effets : rien n'est remboursé ni dû pour l'Offre cabinet | QCAB1 |
| 15 | `images-module-24/R24.2-accueil-du-cabinet-espace-du-cabinet.html` et `R24.2-accueil-du-cabinet-menu-et-a-faire.html` | à redessiner | Étape « Votre Offre cabinet » dans la liste des étapes ; carte « Encore 42 jours pour faire vérifier votre inscription à l'Ordre » avant la vérification | QCAB4 |
| 16 | `images-module-24/N24.1-abonnement-cabinet-attente-verification.html` | neuf | État « Offre cabinet en attente de votre vérification à l'Ordre : encore 42 jours » ; délai arrêté : « Votre demande attend la vérification de l'éditeur : le délai est arrêté » ; après 60 jours, « Vous payez le forfait seul (13 € HT par mois) jusqu'à votre vérification ; vos fonctions restent lisibles » | QCAB4 |
| 17 | `images-module-24/EM24.17-email-fin-de-l-offre-cabinet.html` | neuf | E-mail au propriétaire : fin de l'offre (radiation constatée, ou 60 jours sans vérification), la date, ce qui se paiera ensuite (le forfait seul et ses options), les fonctions arrêtées mais lisibles, la résiliation sans frais | QCAB4 |
| 18 | `images-module-24/N24.1-abonnement-cabinet-options-arretees.html` et `images-module-24/EM24.18-email-options-arretees-pour-impaye.html` | neufs | Bandeau et e-mail : « Vos options sont arrêtées pour impayé : membres au-delà de 3 suspendus, autres établissements suspendus, factures en plus ramenées à 20, ces jours ne sont pas facturés ; votre espace reste ouvert ; tout reprend au paiement » ; avant le 30e jour, la mise en demeure propose au propriétaire de choisir les 3 membres qui restent (sinon les signataires d'un dossier d'abord) (à comparer à `images-module-24/EM24.6-email-societe-suspendue-pour-impaye.html`) | QCAB8 |
| 19 | `images-module-24/R24.1-inviter-sur-piliqi-qui-paie.html` et `images-module-13/R13.3-inviter-sur-piliqi.html` | à redessiner | Phrase : « Votre client paie son propre abonnement. S'il crée sa société par votre invitation, ses 3 premiers mois de forfait et de fonctions sont offerts par PILIQI. PILIQI ne vous verse rien. » | QCAB5 |
| 20 | `images-module-24/R24.1-dossiers-invitations-envoyees-qui-paie.html` | à redessiner | La même phrase | QCAB5 |
| 21 | `images-module-13/R13.5-identite-du-cabinet-annuaire.html` | neuf, seulement si l'annuaire est retenu | Dans « Identité du cabinet » : « Votre fiche dans l'annuaire » (publier ou retirer, présentation, site, contact, « accepte de nouveaux clients », aperçu de la fiche publique) ; le propriétaire seul ; s'inspirer de `images-module-13/R13.5-identite-du-cabinet.html` | QCAB7 |
| 22 | `images-module-24/N24.1-cabinet-clients-qui-comptent.html` | neuf, seulement avec un seuil de clients | « 4 clients comptés sur 5 », liste des dossiers liés avec la seule raison déjà visible (« lié depuis moins de 90 jours », « société suspendue »), date de fin de la grâce | QCAB1 option b, QCAB2 option b |

## 3. Client invité par son cabinet

| N° | Écran | État | Ce qui change | Dépend de |
|---|---|---|---|---|
| 23 | `images-module-13/N13.5-invitation-du-cabinet.html` | à redessiner | Encadré : « Vos 3 premiers mois de forfait et de fonctions sont offerts par PILIQI. PILIQI ne verse rien à votre cabinet pour votre inscription. » ; choix des fonctions de la carte, « Votre comptable » proposé d'office | QCAB5 |
| 24 | `images-module-13/N13.5-invitation-du-cabinet-votre-abonnement-commence.html` | à redessiner | Lignes HT et TTC par mois, puis « Offre de bienvenue · du 06/12/2027 au 05/03/2028 » avec ce qu'elle offre et ce qui reste à payer (l'établissement de Villeurbanne) ; date de la première facture ; « Ajoutez un moyen de paiement avant le … » ; à l'année : « Votre année payée commence le 06/03/2028 » | QCAB5 |
| 25 | `images-module-13/N13.5-invitation-du-cabinet-votre-abonnement-commence-sans-la-complete.html` | à redessiner | Devient « sans « Votre comptable » » avec la carte ; même encadré de l'offre | QCAB5 |
| 26 | `images-module-24/N24.11-societe-invitee-par-son-cabinet.html` | à redessiner | Premières étapes de la société invitée : rappel de l'offre et de sa date de fin | QCAB5 |
| 27 | `images-module-24/N24.1-abonnement-offre-de-bienvenue.html` | neuf | Page « Abonnement » du client pendant l'offre : « Offre de bienvenue jusqu'au 05/03/2028 (encore 71 jours) », ce qui est offert, ce qui se paie ; s'inspirer de `images-module-24/N24.1-abonnement-actif.html` | QCAB5 |
| 28 | `images-module-24/N24.6-facture-offre-de-bienvenue.html` | neuf | Facture de PILIQI du client : lignes au prix plein, ligne « Offre de bienvenue (invitation de votre expert-comptable), du … au … » négative, au même taux, sans nommer le cabinet, puis l'établissement en plus payé | QCAB5 |
| 29 | `images-module-24/EM24.19-email-fin-de-l-offre-de-bienvenue.html` | neuf | E-mail 15 jours avant la fin de l'offre : date de fin, prix qui commence, « Ajoutez un moyen de paiement » s'il manque | QCAB5 |
| 30 | `images-module-24/E24.6-a-faire-moyen-de-paiement.html` | à vérifier | Le texte de l'« À faire » quand le moyen de paiement manque à la fin de l'offre | QCAB5 |
| 31 | E-mail d'invitation du client par son cabinet | à retrouver dans la maquette (non trouvé sous ce nom) ; neuf s'il n'existe pas | Une ligne : « Vos 3 premiers mois de forfait et de fonctions sont offerts » | QCAB5 |

## 4. Espace de l'éditeur

| N° | Écran | État | Ce qui change | Dépend de |
|---|---|---|---|---|
| 32 | `images-module-25/N25.21-fiche-abonnement-sans-formule-propre.html` (et `N25.21-fiche-abonnement-formule-propre-en-vigueur.html`) | à redessiner | La fiche montre « Offre cabinet, depuis le … (vérifié le …) » pour un cabinet, ou « Offre de bienvenue, du … au … » pour une société invitée ; jamais un montant | QCAB1, QCAB5 |
| 33 | `images-module-25/N25.22-annuaire-retirer-une-fiche.html` | neuf, seulement si l'annuaire est retenu | L'éditeur retire une fiche de l'annuaire contraire aux conditions, avec le motif, inscrit au journal de l'éditeur | QCAB7 |

## 5. Ce qui ne change pas

- Le cabinet ne voit rien de l'abonnement de ses clients : aucun écran du cabinet ne montre l'Offre de bienvenue d'un client, hors la facture de PILIQI importée en charge chez le client, qu'il lit comme toute charge (abonnements.md l. 38) : la ligne de l'offre s'y voit, sans nommer le cabinet.
- `images-module-24/E24.8-premieres-etapes-rien-n-est-facture.html` (« Rien n'est facturé avant la validation ») reste juste.
