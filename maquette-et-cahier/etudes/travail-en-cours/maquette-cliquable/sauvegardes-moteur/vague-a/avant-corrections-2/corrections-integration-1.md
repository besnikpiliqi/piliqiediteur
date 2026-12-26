# Corrections des défauts de `verification-integration-1.md`

Rien n'est commité, poussé ni publié. Aucun fichier de la maquette ne change. Aucune page n'est redessinée.
Copies d'avant : `maquette-cliquable/sauvegardes-moteur/vague-a/avant-corrections-1/`. Outils : `integration/`.

| N° | Défaut | Suite |
|---|---|---|
| 1 | `controle-restauration.py` à 2 165 écarts | Fait : 0 écart, code 0 |
| 2 | Rennes : 10 cibles « MTR » sur 24 | Écarté pour cette vague : aucun écran de Rennes à relier |
| 3 | Frise d'inscription à 5 et 6 étapes | Fait pour l'entreprise ; A1 et le cabinet en vague C |
| 4 | Section G de la porte vide | Fait |
| 5 | `candidats_hors` périmés | Fait : 0 mention |
| 6 | Anciens textes des vagues B et C | Écarté : pages d'une autre vague |
| 7 | « Caisse » du propriétaire « à dessiner » | Écarté : aucune caisse d'un propriétaire n'est dessinée |
| 8 | Pages sans chemin de clic | Écarté : aucun bouton existant ne les ouvre |
| 9 | Neuf scripts à la racine du scratchpad | Fait |

## 1. `controle-restauration.py`

`travail/W25/controle-restauration.py` comparait des index bruts. Même référence (`retires/w25/avant-tgz`) et mêmes champs ;
il aligne désormais toutes les entrées de référence d'une page, une à une et dans l'ordre, sur les boutons de même libellé.
Seuls sont admis : page retirée par un lot, élément redécidé par un lot postérieur (libellé de lot absent de la référence,
ou lien listé dans un fichier de liens d'un lot à partir de W25), bouton disparu (tous ses homonymes déjà appariés).

- Sur la version 22 : 13 035 entrées, 0 écart, code 0 (9 772 au même index, 2 831 à un autre, 383 reprises, 27 pages
  retirées, 22 boutons disparus). Sur le moteur sauvegardé de la version 21 (`--moteur`) : 0 écart aussi.
- Témoins sur une copie du moteur, chacun en code 1 : deux cibles « Ouvrir » échangées ; une entrée ôtée ; une cible
  changée (`/tmp/claude-0/s/776445562285/scratchpad/corr-v22/temoin.py`, sur une copie du moteur nommée `moteur-temoin`, retirée après l'essai ; sortie `o-temoin.txt`, même dossier).
- `travail/W26/controle-restauration-w26.py` (lot W26, hors de la chaîne) n'est pas modifié : 1 329 écarts d'index bruts.
  Le contrôle W25 aligné couvre la même référence et les mêmes champs.

## 2. Rennes

Balayage des 4 689 pages de la maquette (`menus.py`, établissement lu dans le menu et l'en-tête) : 67 pages de Rennes,
dont les titres sont attestations, avoir, chantiers, devis (création seulement), factures (création et fiches), facture
reçue, réglage « Factures et devis », services, situations, retenues, tableau de bord, téléchargements et une fiche client.
Aucune n'est une liste de devis ou de factures, une caisse ou « Les caisses », un stock bas, une fiche de ticket ou de la
carte microSD, ni une nouvelle facture d'achat. Les tickets TK-RRN-2027-008187 à 008192 ne sont cités que par les tableaux
de bord. Les 14 cibles et « Caisse » restent « à dessiner » ; aucune ne mène à Montreuil. La demande de
`coordination-dessin.md` (les 24 cibles et « Caisse » mènent à Rennes) n'est donc remplie qu'à 10 sur 24 : ces écrans sont
à dessiner.

## 3. Frise d'inscription

`integration/frise_w29.py --ecrire` (entrées « W29 » dans `w20.json` et `decisions.json` des parties 2 et 2b) : 7 boutons
mènent à `2b:A3-inscription-proprietaire-v2`, à 5 étapes (les 8 de la vérification, moins celui du cabinet).

- Comparaison des liens de `publie-tout` avant et après (`carte_publie.py`, `diff_carte.py`, 3 670 pages, 166 999
  éléments) : 7 différences, ces 7 boutons.
- `essai-frise.js` : les 7 clics arrivent sur « Étape 3 sur 5 » sans « Votre vente », puis « Recevoir le lien
  d'inscription » mène à `2:A4-inscription-envoyee` ; 0 faute, 0 erreur JavaScript.
- `2:A2-inscription-cabinet` garde l'ancienne page (parcours du cabinet, vague C) ; A1 reste à 6 étapes jusqu'à la vague C
  (colonne « vague » de `recouvrements.tsv`).

## 4. Section G de la porte

`verif/porte-lot-w29.py` ajoute aux clés retirées celles que donnent les chemins de retrait des lots, en plus des
`sources.json` du moteur. sha256 : `28ff9ea93e46e761a804eaceac789dad9b15836c073767bc4dc66ab957e9575e`.

- Sur le moteur sauvegardé de la version 21 : G 93, code 1 (les 93 liens attendus).
- Témoin (un lien vers `1:B-cocher-je-vends` posé dans une copie du moteur) : B 1 et G 1, code 1 ; l'ancienne porte disait 0.
  Scripts et sorties : `/tmp/claude-0/s/776445562285/scratchpad/corr-v22/porte-temoin.py`, `o-porte-temoin-neuve.txt`, `-ancienne.txt` et `-v21.txt`, même dossier.
- Porte officielle sous `flock`, sur le moteur actuel : A à G 0, TOTAL 0, code 0.

## 5. Listes périmées

`moteur/inventaire.py` relancé sur les parties 05, 07, 15, 19, 21, 22, 25 et 26c : 0 mention d'une page retirée dans
`moteur/parties/`, `_global.json`, `_reliure.json` et `publie-tout`, et plus de `pages_retirees` périmé en partie 22. Cette
relance changeait aussi le menu du compte de N. Bernard sur `26c:E18.3-remunerations-correction-acces` (8e différence à la
première comparaison) : une entrée de maintien (`maintien-w29.json`) lui garde sa cible.

## 6. Anciens textes (écarté)

`recouvrements.tsv` range `E24.5-creation-derniere-etape-apres-la-validation` en vague B ; E3.13, F3.15, N17.10 de
l'expert-comptable déclaré et F18.8-N17.10 en vague C (aussi dans `renvoyees_a_la_vague_c` de `lots/W27i.json`). Les
corriger serait redessiner des pages d'une autre vague. Ils sont notés dans les « Restes à dire sur la page de revue » de
`integration-v22.md`.

## 7. « Caisse » du propriétaire (écarté)

Balayage des entrées de menu actives : les pages « Caisse » sont celles d'un responsable ou d'un vendeur ; celles d'un
propriétaire sont « Caisse sécurisée » ou « Les caisses de la société ». Aucune n'est sa caisse. Relier la caisse de
H. Perrin mènerait à la caisse d'un autre compte : « à dessiner » reste (décision de Claude, option recommandée, déjà dans
`integration-v22.md`).

## 8. Pages sans chemin (écarté)

`orphelins.py` sur les deux cartes : les mêmes pages avant et après. `EM01-lien-inscription` est l'e-mail lui-même,
`L1-lien-avertissement` (et v2) l'arrivée par son lien, F10.12 un état à une date, E8.8 « premier hébergement » et F8.2
des états de formulaire : aucun bouton dessiné ne les ouvre, et une décision entrante détournerait un bouton qui fait autre
chose. `A1-inscription-type-choisi` a des liens entrants (« Retour » de l'étape 2). Toutes s'ouvrent par « Tous les
écrans ».

## 9. Scripts

`rennes.py`, `pages_touchees.py`, `idem.py`, `diff_w20.py`, `restaurer.py`, `diff_dec.py`, `etat_caisse.py`,
`chercher_pages.py` et `caisses.py` sont dans `integration/` (les deux qui lisent `caisses.py` suivent son chemin).

## Remarque non comptée par la vérification

L'entrée « Équipe de l'établissement » de S. Haddad à Montreuil mène à une page de Vincennes, avant la vague A comme après.
Aucune page d'équipe de Montreuil vue par le propriétaire n'est dessinée. Non corrigée ; notée dans les restes.

## Chaîne, essais et publication

- `integrer.py appliquer`, `refaire-parties.sh`, `relier.py`, `refaire-tout.sh` (36 parties « RÉSULTAT : OK »),
  `assembler.py` (36 parties, 3 670 pages, 200 fichiers, 78,5 Mo) et `essai.html`.
- `controle_w29.py` : 0 écart inexpliqué (40 122 pareilles, 55 pages retirées, 32 reprises par W29, 17 boutons ôtés,
  2 F6.10).
- `essais-w29.sh` : essai-tout et fenêtres sans erreur ; menu, gestes (181 réagissent, 118 rien, 81 introuvables) et
  en-tête à 0 erreur ; les mêmes 8 délais sur « ⋯ » qu'avant ; liens du voile 266 essayés, 0 erreur sur les deux pages.
- `a-publier-v22.json` refait (38 fichiers, 47 592 120 octets), moitiés -1 (27) et -2 (11, `manifeste.json` compris),
  disjointes, d'union égale ; `etat-publie-publie-tout.json` inchangé.
- `a-commiter-integration.txt` reste vide : aucun fichier suivi de la maquette n'est modifié.
- `integration-v22.md` est mis à jour.
