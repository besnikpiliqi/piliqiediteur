# Consignes du lot AB4 (premières étapes, validation, établissements, conditions générales, invitation du cabinet, site public)

Tu dessines le lot AB4 du plan des abonnements, seul de ton lot. Un autre dessinateur travaille en même temps sur le lot W2 (autres pages) : ne touche à aucune page hors de AB4.

## Ce que tu lis d'abord

`/tmp/claude-0/s/776445562285/scratchpad/etude-abonnements/consignes-dessin-ab.md`, en entier. Il vaut pour toi, avec ces changements, qui priment :

1. Ton lot est AB4. Partout où ces consignes disent « AB1 à AB3 » ou « ton lot », lis AB4. La phrase « AB4 ne se dessine pas maintenant » ne vaut plus. Les lots AB1, AB2, AB3, K1 à K3, W1, W1b, W3 et W6 sont faits et commités ; W3 a créé `site-public/SP10-aide-et-contact.html` (« Écrire à l'éditeur »).
2. **Site public** : l'interdit sur `EC/site-public/` est levé pour `site-public/SP1-accueil.html` et `site-public/SP8-abonnements.html` seulement, les deux pages de AB4 ; aucune autre page du site public ne se touche. Ces deux pages n'ont pas de palette à poser (plan.md, « Palette »).
3. **Règles** : les règles des abonnements viennent d'être réécrites. Lis les nouvelles, en lecture seule :
   - `/tmp/claude-0/s/776445562285/scratchpad/consolidation/nouveau/abonnements.md`
   - `/tmp/claude-0/s/776445562285/scratchpad/consolidation/nouveau/abonnements-formules.md`

   Elles remplacent, pour toi, celles de `/home/user/piliqiediteur/.claude/rules/`. Les numéros de ligne cités dans le plan (champ `regles` et lignes de bande) sont ceux des anciennes règles : n'y touche pas, la bande s'écrit telle que le plan la donne.
4. **Plan corrigé** : `plan.json` a été mis à jour pour deux textes de `images-module-1d/images-module-24-E24.9-conditions-generales-abonnement.html` (page à part à créer), selon les nouvelles règles : le rappel du renouvellement « un mois au moins avant », et la résiliation à l'année « à la fin de l'année payée, ou plus tôt, au jour que vous choisissez, sans remboursement des jours qui restent ». Prends `plan.json` tel qu'il est aujourd'hui ; `plan.md` peut encore dire l'ancien texte de ces deux changements : `plan.json` prime.
5. **SP8** : son corps devient celui de la page des quatre formules de l'éditeur (`etude-w/formules-editeur/abonnements-quatre-formules-v7.html`), comme le dit le plan. Avant de la poser, relis-la contre les deux nouvelles règles. Une phrase de cette page qui contredit une règle (prix, options, paiement à l'année, résiliation, renouvellement, factures au-delà, cabinet) s'écrit comme la règle le dit, sur SP8 seulement ; dis chaque cas dans ton compte rendu (phrase d'avant, phrase posée, règle). Rien d'autre ne change dans cette page de l'éditeur : son fichier source ne se modifie pas.
6. **Porte** : la même commande, avec AB4 :

   `flock /tmp/claude-0/s/776445562285/scratchpad/etude-v/verif/porte.lock python3 -I /tmp/claude-0/s/776445562285/scratchpad/etude-abonnements/verif/porte-lot-ab.py AB4 --base 7464d804 --sans-comptes --avant /tmp/claude-0/s/776445562285/scratchpad/controles/resultats/porte-C`

   Les fichiers changés des lots AB1 à AB3, K1 à K3, W1, W1b, W3, W6 et W2 (en cours) ne sont que des avertissements.
7. **Décision du 19/12/2026** (zéro erreur pour le code, pas pour la maquette) : elle vaut comme les consignes communes le disent. Les pages « palette seule » ne se recapturent pas.

## Ce qui ne change pas

Tous les interdits des consignes communes restent : aucun `git` qui écrit, rien sous `/home/user/piliqiediteur`, ni `CLAUDE.md`, ni `.claude/`, ni `EC/donnees-fixes-des-images.md`, ni `m01.js`, aucune page `depart-*`, aucun fichier supprimé, Python avec `python3 -I`, aucun site Internet.

## Compte rendu

Celui des consignes communes, plus la liste des phrases de SP8 changées pour suivre les nouvelles règles.
