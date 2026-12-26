# Plan W24 : remettre chaque écran modernisé du cabinet à la disposition de son modèle

Tu prépares un plan de dessin, sans dessiner ni changer aucune page. Tu écris seulement dans `W/etude-w24/` (W = `/tmp/claude-0/s/776445562285/scratchpad/etude-w20`, EC = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours`, R = `/home/user/piliqiediteur/.claude/rules`, en lecture seule).

## La décision de l'éditeur (20/12/2026)

Un écran modernisé de l'espace du cabinet qui a son modèle dans la maquette unique garde la disposition de ce modèle (cartes, grilles à deux colonnes, onglets avec leur nombre, puces, tuiles de chiffres, frises, tableaux, blocs) et y ajoute tout ce que l'écran modernisé avait de plus et ce que les règles y changent, sans rien perdre (`R/nouveau-piliqi.md` l. 19, `R/ecrans.md` l. 17, `R/cabinet-hors-des-etablissements.md` l. 23). « Charges » et « TVA » sont le même écran dans la société et dans le dossier, seuls les gestes suivent les droits de chacun (`R/charges-et-tva.md` l. 12, `R/declaration-de-tva.md` l. 22). Une règle l'emporte toujours sur le modèle : ce qu'une règle retire ou change reste retiré ou changé.

## Ce que tu lis

- Le relevé `W/travail/audit-modeles/rapport.md` en entier, et ses captures `W/travail/audit-modeles/modeles/*.png` (regarde celles des vues qui s'écartent).
- Les pages d'essai déjà refaites, pour la manière : consignes `W/consignes-w23.md`, `W/consignes-w23b.md`, `W/consignes-w23c.md`, et les pages `EC/images-module-14/R14.1-suivi-des-pieces.html`, `R14.1-journal-ventes.html`, `R14.1-mois-par-mois.html` (leurs captures claires 1280).
- Pour chaque vue qui s'écarte, les règles de son thème (le tableau de `/home/user/piliqiediteur/CLAUDE.md` dit quel fichier lire) : cherche si l'écart vient d'une règle (exemples à vérifier : « À traiter » retiré, `R/tableau-de-bord.md` ; noms et groupes du menu selon les autorisations ; pas de chiffres clés d'un client pour le cabinet dans la synthèse ; droits tenus par rôle et non par personne ; fenêtre « Nouveau dossier »).

## Ce que tu écris

1. `W/etude-w24/plan.md` : pour chaque vue du tableau 1 du relevé qui s'écarte (et pour les pages des vues « Journaux », « Mois par mois », « Suivi des pièces », « Charges », « TVA » qui ne sont pas encore refaites), un paragraphe :
   - « Revient du modèle » : chaque élément de disposition du modèle à reprendre, en mots précis (exemple : « grille à deux colonnes : Identité | Fiscalité, puis Mission et équipe | Social… ») ;
   - « Reste de l'écran modernisé » : tout ce qu'il a de plus, à garder ;
   - « Reste retiré ou changé par une règle » : chaque élément du modèle qu'une règle écarte, avec le fichier et la ligne ;
   - la liste exacte des pages à refaire (chemin sous EC), copies `images-module-1d` comprises, et pour chacune ce que son état a de propre (rôle, refus, vide…).
   Ne touche pas aux vues qui suivent déjà leur modèle.
2. Un découpage en lots de 15 pages au plus, nommés `W24a`, `W24b`… (l'ordre : d'abord les vues de « Ventes et achats » restantes, puis « Charges », puis « TVA », puis les autres vues du dossier, puis l'accueil, l'équipe, « Télécharger les documents », le journal des dossiers et la fenêtre du nouveau dossier).
3. Pour chaque lot, une consigne prête à donner à un agent de dessin, `W/etude-w24/consignes-W24x.md`, écrite sur le modèle de `W/consignes-w23b.md` : correction en place (copie d'abord dans `W/travail/W24x/avant/`, remplacements par un script Python, ligne `<li><b>Corrigé le 21/12/2026</b> · … (<fichier> l. <n>).</li>` en tête de la bande, recapture des quatre images par `cap-lot.sh`, `verifier.py` du lot à 0 problème, rien hors de la liste fermée du lot, donnees-fixes-des-images.md en ajout seul).
4. `W/etude-w24/questions.md` : seulement les points qu'aucune règle ni le modèle ne tranchent, chacun avec une option a recommandée, en français simple.

Écris en français simple, phrases courtes. N'envoie rien sur Internet. Lance Python avec `python3 -I` et mets `timeout` devant toute recherche large. Termine par un compte rendu court : nombre de vues, de pages et de lots, et les points de `questions.md`.
