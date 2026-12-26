# Partie 07 · rapport (envois d'e-mails, devis, preuves d'exonération, détaxe, ventes dans l'Union)

Début 02:57:21 UTC, fin 03:11 UTC (20/12/2026) : environ 14 minutes.

## Éléments
- 137 pages (9 retirées écartées), 4 683 éléments cliquables ; 1 644 « à décider » en 164 gestes, tous décidés.
- Mécaniques : 3 039 · par règle (`regles`, 214 entrées) : 1 343 · par élément (`elements`) : 301.
- Tout est produit par `outils/generer.py` (relit `inventaire.json`, écrit `decisions.json`) ; relançable. `outils/parcours.js` : le parcours cliqué.

## Marques (sortie de `construire.py`)
- Liens : 831, plus 162 « Autre exemple » · hors : 3 211 (surtout les entrées de menu des autres parties, mécaniques, et les listes de factures / avoirs / clients) · affichage : 448 · à dessiner : 31 boutons en 16 écrans · sans effet : 0.
- « Au plus proche » : 221.

## Pages atteignables depuis « Commencer » (`E7.1-devis-colonne-envoi`, la liste des devis)
**48 / 137** par les seuls liens (137 / 137 depuis l'index). Les 89 autres sont :
- des états d'un même écran qu'aucun bouton n'ouvre (erreurs de formulaire, « lecture seule », « sans autorisation », variantes de nature d'un devis ou d'une facture, filtres de liste, paliers de relance, états du lien public : expiré, retiré, inconnu…) ;
- la famille du propriétaire S. Haddad (tableau de bord de la société, identité, TVA, ventes à distance, ventes dans l'Union : 12 pages), d'un autre compte que H. Perrin : le passage de l'un à l'autre se fait par le menu, et la règle 7 l'interdit à un lien ;
- le tableau de bord après rétractation (E7.9-a-faire-rendre-ce-qui-a-ete-recu) et la fiche d'un devis accepté d'un particulier avant rétractation : aucun bouton ne mène à ces états.

## Choix notables
- **Menus** de H. Perrin : Tableau de bord → E7.9, Devis → liste E7.1, Factures et devis → E7.4, Relances → E7.5 ; **Clients, Factures, Avoirs → `hors`** (listes dessinées en parties 4 et 6 ; la partie 7 ne montre que des fiches). Marigot et Saint-Denis (même H. Perrin, même rôle, donc « même compte » pour le moteur) mènent aux mêmes pages de Montreuil : seule page de la partie pour l'écran. C. Morel (observateur) : aucune page de ce compte hors F7.5, donc « à dessiner » pour ses 8 entrées (règle 7).
- **PDF** d'un devis, d'un ticket, d'un avoir, d'une facture, « Télécharger le devis signé » : `hors 12:F12.9-facture-pdf` (seul aperçu de PDF d'un document de vente, celui d'une facture). Le PDF d'un avoir est seul à part : « Voir le PDF envoyé » d'un avoir → à dessiner.
- **Pied des pages publiques** (Mentions légales, Confidentialité, CGU, Aide) → pages 2b:N9, N10, N11, N13.
- **Lien du devis** : « Vérifier ma réponse » → récapitulatif, « Accepter » → devis accepté, « Refuser » → refus enregistré, « Confirmer la rétractation » → rétractation reçue (« Autre exemple » pour le client professionnel et le devis urgent).
- **E-mails** : « Voir le message envoyé » → l'aperçu de l'e-mail de la ligne (envoi, rappel, confirmation d'acceptation) ; « Lire le devis et répondre » → N7.1-lien-devis-professionnel (le client de l'aperçu est SAS Nettoyage Pro Est).
- **Fenêtres** : « Fermer » / « Annuler » → la page sous la fenêtre quand elle est dessinée, sinon l'état le plus proche (`au_plus_proche`) ; les confirmations menant à un refus restent sur la page (« Noter » d'une preuve déjà notée ou à date future, « Annuler la preuve » sans motif, visa hors délai, validité passée, ni date ni délai d'un devis).
- **« Imprimer un bon de livraison »** : affichage (impression par le navigateur, `documents-de-vente.md` l. 130). « Retirer le palier », « Ajouter », « Chercher un client », « Ajouter un produit / service », client choisi, sommaire des fiches client, « Déposer un logo » : affichage. « Voir les chiffres » : affichage (consigne).
- **Formulaires « Créer »** : un devis créé → fiche de brouillon (E7.2) ; une facture créée → sa fiche (F7.7 / N7.4) ; « Annuler » → liste des devis (page) ou des factures (`hors` partie 6). « Enregistrer » d'un réglage : même page.

## Écrans à dessiner (16 écrans, 31 boutons)
Tous **« manque pour la maquette seulement »** (une règle ou un écran voisin donne le résultat) :
1. Aperçu du PDF d'un avoir (5 « Voir le PDF envoyé » / avoir) : `documents-de-vente.md`.
2. Fiche d'un devis refusé (6 : « Voir » DEV-…070 et « Noter le refus ») : `devis.md`.
3. Fiche d'un devis transformé en facture (5 : « Voir » DEV-…069).
4. Fiche d'un ticket après l'annulation du bordereau de détaxe (1).
5. Fichier CSV et fichier tableur de « Ventes dans l'Union » (2 + 2).
6. Annulation de la nomination d'un administrateur, nomination gardée, démonstration créée (1 chacun, comme en parties 9, 11, 12, 23, 24).
7. Sept écrans vus par l'observateur C. Morel (tableau de bord de l'établissement et de la carte, Clients, Factures, Avoirs, Factures et devis, Relances), en lecture seule : `comptes-et-equipe.md`.
Aucun « manque pour le code ».

## Contradictions vues entre pages
- DEV-MTR-2027-000074 : « Envoyé » sur la fiche E7.2 et les e-mails, « Remplacé par DEV-…082 » dans les listes E7.1.
- La liste E7.1-colonne-envoi n'a pas DEV-…079 (Camille Roux) que les pages d'envois, d'e-mails et E7.1-etat-retracte montrent ; son total (« Devis 7 ») diffère de « Devis 8 » de E7.1-etat-retracte.
- Les fiches de facture de la partie sont FAC-…399 (export, preuves), FAC-…262 (régularisation), FAC-…415 (devis signé hors de l'établissement) et FAC-…384/408 (envois) : aucune n'est FAC-…391 du tableau de bord.
- Le tableau de bord de la société et celui de l'établissement comptent différemment les ventes à preuve (7 contre 3 + 3).
- Contrôle visuel : `E7.1-devis-colonne-envoi` et `E7.2-devis-rappeler-au-client`, 390 et 1280, clair et sombre : 3 différences sur 8 captures, de 21 à 36 pixels (en-tête, écart ≤ 3 ; 390 sombre, écart max 42 sur 36 pixels), sans conséquence visible.

## Vérification
`verifier.py 07` : **RÉSULTAT : OK**, 0 « à décider ». Parcours cliqué (Playwright, sous verrou) : liste des devis → fiche DEV-…074 → « Rappeler au client » → « Rappeler » → fiche → « Voir le message envoyé » (envoi) → « Lire le devis et répondre » → « Vérifier ma réponse » → « Accepter » (devis accepté) ; retour arrière correct. 3 images gardées dans `controle/`.

## Ce qui a gêné dans le moteur
- Les puces de filtre (« Tous / En échec / Refusés / Relances » des envois) ne sont pas des éléments cliquables de l'inventaire : leurs états (N7.2-envois-en-echec…) restent sans lien d'entrée.
- Le moteur tient H. Perrin de Marigot ou Saint-Denis pour le même compte que celui de Montreuil (même personne, même rôle) : une entrée de menu y mène aux pages de Montreuil sans « Autre exemple », ce qui fait voir un autre établissement.
