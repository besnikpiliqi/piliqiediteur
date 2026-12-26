# Vague B : coordination après le dessin

## État

L'objectif « A à F à 0 » n'est pas atteint : il reste 2 lignes en C, qui ne peuvent pas descendre à 0 sans toucher à un fichier de lot (voir « Les 2 lignes de C »). A, B, D, E, F et « Reste à dessiner » sont à 0. G (34 liens) reste, comme prévu : la maquette cliquable n'a pas été touchée.

Rien n'est commité, poussé ni publié. La porte n'a pas changé (sha256 36e6954ce06626e7a349bd02479cd1b2bec9c1b499d45bbedf7552f9f007885c).

## Ce qui a été fait

- Point 1 (section F) : `images-module-05/N5.13-proposer-depuis-le-stock-bas-formule-legere.html` et ses 4 images déplacés dans `/tmp/claude-0/s/776445562285/scratchpad/retires/vague-b/`, chemin gardé. L'index du module 05 ne la nommait déjà plus.
- Section D : « (retirée en vague B) » écrit à la ligne 18 de `images-module-1d/LISEZMOI-ECH-W2.md`, rien d'autre (copie d'avant : `travail/vague-b-dessin/avant/LISEZMOI-ECH-W2.md.avant`).
- Point 3 : `travail/vague-b-dessin/a-commiter-vague-b.txt`, 1 300 chemins (247 pages HTML, 1 042 images WebP, 11 LISEZMOI) ; aucun absent, aucun vide, aucun doublon entre lots, aucune variante figée ni aucun fichier gelé. Les 1 056 fichiers suivis modifiés de la maquette y sont tous, les 244 autres sont nouveaux.
- `travail/vague-b-dessin/a-retirer-vague-b.txt` : les 5 fichiers suivis déplacés.
- Les fichiers non suivis apparus depuis le début du dessin hors de ces listes sont sous `maquette-et-cahier/etudes/` (copies de travail de l'étude) : ils ne sont pas listés.
- Pages couvertes par les lots : 205 entrées (175 pages vivantes, 23 variantes, 7 index), 42 écrans nouveaux, 1 page retirée.

## Les 2 lignes de C (WBa-C11, WBb-C8)

« 30,00 € » est encore sur la page : faux positif de la porte, qui cherche une sous-chaîne. Le texte est contenu dans « 330,00 € », que les mêmes entrées imposent (`ce_qui_change`) et rangent dans `deja_sur_la_page`, et que la copie « avant » montrait déjà. Aucune page juste ne peut satisfaire les deux. Les pages n'ont pas été contournées (ni balise au milieu du nombre, ni caractère invisible), et ni la porte ni les lots n'ont été modifiés.

Correction proposée, à décider par qui tient le plan : dans `lots/WBa.json` (WBa-C11) et `lots/WBb.json` (WBb-C8), dans `doit_disparaitre`, remplacer « 30,00 € » par « 6 × 5,00 € 30,00 € ». Vérifié avec les fonctions `n()` et `visible()` de la porte : ce texte est sur les deux copies « avant » et sur aucune des deux pages dessinées. Non essayé dans la porte entière : à relancer après le changement, la section B pouvant demander d'accorder aussi `ce_qui_change`.

## Porte entière

```
== A. Montants : 0 problème(s)
== B. Consignes justes avant le dessin : 0 problème(s)
== C. Pages corrigées et écrans nouveaux : 2 problème(s)
   WBa-C11 : « 30,00 € » est encore sur la page
   WBb-C8 : « 30,00 € » est encore sur la page
== D. Liens et documents : 0 problème(s)
== E. Écrans et captures : 0 problème(s)
== Reste à dessiner : 0 page(s) et écran(s) (pas encore dessiné)
== F. Reste à retirer (coordinateur) : 0 page(s)
== G. Reste à relier (maquette cliquable, après le dessin) : 34 lien(s)
TOTAL : 36 (dont 0 à dessiner, 0 à retirer et 34 à relier)
```

## Restes signalés par les lots, non traités (hors de la porte et des points 1 et 3)

À voir d'abord, défauts visibles que la porte ne voit pas :
- WBc-C12 à C14 : les lignes de « Ce mois-ci » de novembre font 267,00 € HT, 48,08 € de TVA et 315,08 € TTC, le pied et « Montant prévu » montrent 257,00 / 46,08 / 303,08 € ; il manque un cas de calcul. `N24.1-abonnement-en-retard` est à vérifier de même.
- WBa-C10 et C14 : les totaux de novembre (267,00 / 48,08 / 315,08 €) se disent « fixé par la facture du 01/12/2027 », faute du même cas de calcul.
- WBc-C16 : la facture de l'année dit « au total ci-dessous » au lieu d'un montant par ligne ; il manque les cas annuels par ligne.
- `N24.12-a-faire-nombre-de-factures.html` : « 16 factures sur les 20 ce mois-ci » pour une société payée à l'année (hors lot).
- EM24.16 : envoyé le 07/01/2028 pour un renouvellement le 06/02/2028 (au plus tard le 06/01/2028), et au seul propriétaire.
- N25 : la fiche de SAS Mobile Express dit la facture -000012 « Payée », la vue du mois « Prélèvement prévu ».
- N11.1 : deux boutons, « Ajouter cette fonction » et « Changer vos fonctions et vos options » : contradiction à trancher.

Ensuite :
- Site public : `LISEZMOI.md`, `recadrages.json` et `recadrages_def.py` non repris ; textes hors consigne de SP1, SP2 et SP10 (dont la commission non dite sur SP1).
- Anciennes lignes de bande avec d'anciens montants (E24.1, E24.2, E24.8, EM24.11, EM24.15, C19 et C20 de WBf), et chapeau de `images-module-23/index.html`.
- Section G : 34 liens à relier ; `N25.7-a-traiter-gestes-a-approuver` n'a pas l'onglet « Commissions », donc pas de bouton de départ ; l'état de la maquette cliquable doit aussi ôter la page retirée (`decisions.json`, `_reliure.json`, `_global.json`).
