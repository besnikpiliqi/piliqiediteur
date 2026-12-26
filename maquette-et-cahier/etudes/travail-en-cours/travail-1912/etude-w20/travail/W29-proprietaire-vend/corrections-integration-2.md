# Corrections des défauts de `verification-integration-2.md`

Rien n'est commité, poussé ni publié. Aucun fichier de la maquette ne change. Aucune page n'est redessinée.
Copies d'avant : `maquette-cliquable/sauvegardes-moteur/vague-a/avant-corrections-2/`. Outils : `integration/`
(`corrections2_w29.py`, `essai-corrections2.js`). Sorties : `/tmp/claude-0/s/776445562285/scratchpad/corr-v22-2/`.

| N° | Défaut | Suite |
|---|---|---|
| 1 | Rennes : 9 cibles sur 24, « Caisse » à dessiner | Écarté : il faut dessiner des écrans |
| 2 | Compte « 10 sur 24 » faux | Fait |
| 3 | « Je vends moi-même ici » et « Votre vente » | Écarté : pages d'autres vagues ; REF-13 ajoutée aux restes |
| 4 | Pages sans chemin de clic | Écarté : suites d'e-mails, états et redessins ; aucun bouton à corriger |
| 5 | Vendeur : « Factures » et « Ma caisse » | « Ma caisse » fait ; « Factures » gardé |
| 6 | Liens étranges | « Refuser » et « Annuler » faits ; menu de Rennes gardé |
| 7 | Publication en deux envois | Un seul envoi possible, noté ; deux moitiés gardées |

## 1. Rennes (écarté)

Pages de Rennes de `publie-tout` (`rennes.py`, `o-rennes-pages.txt`) : celles de H. Perrin, responsable, et deux de
S. Haddad (le tableau de bord et une facture reçue).

- Les devis de Rennes sont quatre formulaires « Créer un devis » (E8.2) : ni liste, ni devis envoyé ou accepté.
- Les factures sont des formulaires « Créer une facture » (E8.3, C8.2) et des fiches de facture ou d'avoir (E8.4) : aucune
  liste de brouillons.
- Les tickets TK-RRN ne sont cités que par les deux tableaux de bord et la page de téléchargement (E8.11) : aucune fiche.
- Aucune page de Rennes ne montre une caisse, « Les caisses », un stock bas, la carte microSD ou une nouvelle facture d'achat.

Relier l'un de ces boutons demande un écran neuf, ce que cette intégration ne fait pas. Aucun ne mène à Montreuil. Écrans
à dessiner : les huit lignes « Rennes » et la ligne « Rennes » de « Caisse » des restes de `integration-v22.md`.

## 2. Compte de Rennes (fait)

Les 9 : E8.3, E8.2, E8.4 cinq fois (retenue échue deux fois, avoir de situation, facture de chantier deux fois, dont
« FAC-RRN-2027-000391 ») et X9.8 deux fois. Les 15 : facture d'achat 1, caisses 2, brouillons 1, devis 2, stock bas 1,
tickets 6, produits en stock bas 1, carte microSD 1. « 10 » et « 14 » sont remplacés dans `corrections-integration-1.md`
(3 endroits) et `verification-integration-1.md` (5 endroits).

## 3. « Je vends moi-même ici » et « Votre vente » (écarté)

Relu sur `publie-tout` : « Je vends moi-même ici » sur E24.5 « après la validation » et REF-13 ; « Votre vente » sur A1
(trois états), A2 du cabinet (deux pages) et `2:A3-inscription-proprietaire`. `ecrans-vagues/recouvrements.tsv` range
E24.5 « après » en vague B et A1 en vague C ; `lots/W28a.json` porte REF-13. Ôter ces textes, c'est redessiner ces pages.
REF-13 manquait aux « Restes à dire » de `integration-v22.md` : ajoutée.

## 4. Pages sans chemin de clic (écarté)

Liens entrants relus sur `publie-tout` (`qui.py`) et chemins depuis les rôles (`o-chemins.txt`).

- Aucun lien entrant : EM01, EM06, T7, F10.12, F17.20-094, F20.5, E20.8, PR5 « cédé ».
- L1, L3 et V1 suivent EM01 ; T1, T2 et T3 suivent EM06 : ces e-mails arrivent dans une boîte, hors de PILIQI.
  - `2:A4-inscription-envoyee` n'a que le logo, « Se connecter », « recommencez la demande » et les liens du pied ;
    « Ouvrez le lien de l'e-mail » y est le texte d'une chronologie, pas un bouton.
  - « Envoyer la proposition » mène à `T9-transmission-en-attente` et « Renvoyer le lien » y reste : c'est leur résultat.
- Le tableau de bord de Rennes n'est atteint que depuis les pages de Rennes de S. Haddad ; aucun bouton d'une autre page ne
  nomme Rennes.
- Le reste, page par page (`six.py`, `six2.py`, sur `carte-apres.json`) :
  - `20:F20.5` a le texte de `09:N9.4-facture-recue-a-traiter`, et `20:E20.8` ce texte plus la ligne « Compte de paiement
    lu dans la facture » : deux redessins de la fiche DM-2027-118452. Les boutons de cette facture ouvrent la fiche N9.4
    (16 liens entrants) ; aucun lien de la partie 20 n'ouvre N9.4.
  - `17:F17.20-094-declarations` : « Déclarations » ouvre son redessin `18:F18.14-F17.20-094-declarations` (21 liens).
  - `10:F10.12` est « Impôts et taxes » à une autre date ; l'entrée de menu mène aux redessins des parties 17 et 18.
  - `2:T7` est l'état « caisse ouverte » de la page qu'ouvre l'e-mail de transmission.
  - `2c:PR5` est la seule page de l'établissement cédé : aucune autre ne porte une entrée « Postes reconnus » de cet
    établissement.
  - `09:N9.4-refuser-sans-motif`, `2b:A2-diffusion-partielle-v2` et `2b:L3-lien-adresse-introuvable` sont des états (erreur
    ou résultat d'un envoi).

Leur donner une entrée demande un bouton de plus sur une page dessinée, de détourner un bouton qui a déjà son résultat, ou
de choisir un autre redessin d'une même fiche. Elles s'ouvrent par « Tous les écrans ». Une rectification :
`18:F18.8-F17.20-083-impots-et-taxes` s'atteint en deux clics depuis S. Haddad (« Associés et dividendes », puis « Impôts
et taxes »).

## 5. Vendeur R. Diallo

- « Ma caisse » de F6.10 (fait) : mène à `06:E6.6-ma-caisse-especes-a-part`, la page que « Ma caisse » ouvre sur REF-9,
  marquée « Autre exemple ». Les restes passent de 103 à 102 boutons.
- « Factures » (gardé) : F6.10 est la seule page de R. Diallo où « Factures » est ouverte (règle 7). N6.13 montre les
  « Modèles répétés », pas la liste des factures.

## 6. Liens étranges

- « Refuser » d'un compte bancaire à confirmer (fait). Cause : deux décisions à la main de la partie 20 le prenaient pour
  le refus d'une facture reçue. `20:N20.3-compte-bancaire-a-confirmer-proprietaire` et `20:N20.3-confirmer-le-compte` mènent
  à `N20.3-refuser-le-compte-motif-obligatoire` (même fournisseur, même compte à confirmer), dont « Annuler » revient à la
  fiche.
- « Annuler » et « Fermer » de la clôture du livre de police (fait). Cause : le lien du lot W20n, « retour à la page de
  départ », alors que cette page porte la fenêtre « Nouveau dépôt ». La fenêtre se ferme maintenant sur place, sur le livre
  de Nantes.
  - Sans autre changement, « Clore », qui mène à la page affichée, n'aurait plus rien fait après la fermeture. `assembler.py`
    redessine la page dans ce cas (décision de Claude, option recommandée) : ce correctif vaut pour toutes les fenêtres
    fermées sur place.
- Menu de Rennes (gardé) : une entrée reste au compte de la page (règle 7). S. Haddad n'a que deux pages de Rennes, déjà
  reliées par « Tableau de bord » et « Factures d'achat » ; les autres entrées mènent à ses pages de Montreuil.

## 7. Publication

`a-publier-v22.json` et ses moitiés ne changent pas (refaits, identiques octet pour octet) : 38 fichiers, 47 592 128 octets
(8 de plus), moitié 1 de 27 fichiers et 23 024 917 octets, moitié 2 de 11 fichiers et 24 567 211 octets avec
`manifeste.json`, disjointes, d'union égale. Avec `page.html` : 39 fichiers, 47 654 363 octets, le plus gros de 3,6 Mo,
sous les limites qu'annonce `publish_files` (256 fichiers, 64 Mio par appel, 32 Mio par fichier) : un seul envoi ne laisse
aucun état à moitié changé. Aucun envoi n'est essayé. `page.html` a changé (correctif du point 6) : c'est elle qui se
publie comme page.

## Contrôles

- Liens de `publie-tout` avant et après (`carte_publie.py`, `diff_carte.py`, 3 670 pages) : 5 différences, les 5 boutons
  des points 5 et 6. Fichiers changés : `donnees/06.json`, `12.json`, `20.json`, `page.html`, `essai.html`.
- `essai-corrections2.js`, à 1 280 et 390 px : 0 faute, 0 erreur JavaScript (`o-essai-corrections2.txt`).
- Porte `porte-lot-w29.py` sous `flock`, non modifiée : A à G à 0, TOTAL 0, code 0.
- `controle-restauration.py` : 13 035 entrées, 0 écart, code 0. `controle_w29.py` : 0 écart inexpliqué, code 0.
- `refaire-tout.sh` : « RÉSULTAT : OK » pour les 36 parties. Sa dernière ligne, « INSTABLE : 33 parties », est la même
  qu'aux deux passes précédentes de la version 22 (`corr-v22/o-refaire-tout2.txt`,
  `sauvegardes-moteur/vague-a/o-refaire-tout.txt`) : `stabilite.py` compare à une sauvegarde ancienne
  (`integration-v22.md`).
- `essais-w29.sh` (serveur 8765 lancé et arrêté par son PID), sur l'assemblage corrigé : code 0 partout, 0 erreur
  (tout, fenêtres à 1 280 et 390 px sur 1 041 pages, menu, gestes : 181 réagissent, 118 sans effet, 81 introuvables,
  0 erreur, comme avant ; en-tête ; liens dans le voile : 260 sur essai.html et sur page.html). Face à la sortie d'avant,
  `tout.txt` diffère de deux lignes (rôle « Visiteur », menu de S. Haddad) : la nouvelle donne le titre de la page de même
  adresse au manifeste, l'ancienne celui d'une page précédente, lu trop tôt.
- `a-commiter-integration.txt` reste vide : aucun fichier suivi de la maquette n'est modifié.

## Trouvé en chemin, non corrigé (hors de la liste)

64 liens « Annuler », « Fermer » ou « × » de 36 pages mènent à une page qui porte une autre fenêtre
(`o-scan-fermer.txt`). Certains sont justes (fenêtre du dessous) ; d'autres non, par exemple « Annuler » de
`07:N7.4-noter-une-preuve`, qui ouvre « Annuler la preuve ». Noté dans les restes de `integration-v22.md`.
