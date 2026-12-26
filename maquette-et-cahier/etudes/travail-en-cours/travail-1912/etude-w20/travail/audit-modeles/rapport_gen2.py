import json
W='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/audit-modeles/'
p1=open(W+'rapport-part1.md').read()
o=[]; A=o.append
A('## 4. « Charges » et « TVA » : le même écran dans la société et dans le dossier (précision de l’éditeur)\n')
A('Modèle pris : (1) onglet « Charges » / « TVA » du dossier du cabinet (`{v:"dos",d:"0427",t:"charges"|"tva"}`, Paul R.) ; (2) pages « Charges » / « TVA » de la société (`{v:"fin",t:"charges"|"tva"}`, S. Haddad). Captures : `modeles/dos-charges.png`, `soc-charges.png`, `dos-tva.png`, `soc-tva.png`, et pour un dossier à plusieurs établissements `dos-charges-0641.png`, `dos-tva-0641.png`.\n')
A('**Dans la démonstration, les deux écrans ont les mêmes blocs dans le même ordre** : Charges = « Ce qui est déjà saisi », « Charges de novembre 2027 », « La TVA du mois » ; TVA = « TVA de novembre 2027 · CA3 », « Déclaration CA3 · calculée en direct depuis la comptabilité », « Comment ce montant est calculé », « Règles appliquées », crédit de TVA, « Déclarations de TVA 2027 ». Ils diffèrent seulement par ce que chaque compte ou chaque dossier a : le tableau des charges a une colonne « ÉTABLISSEMENT » et un bouton « Supprimer un type » dans la société (S. Haddad) et, pour la colonne seule, dans le dossier à trois établissements 0641, mais pas dans le dossier 0427 ; la TVA de la société a le tableau du crédit (Déclaration / Solde / État / Gestes) et « Modifier », le dossier a « Le crédit de TVA de la société » avec « Indiquer le crédit de TVA » et deux bandeaux (« Crédit de TVA… à indiquer », « 8 pièces… pas encore comptabilisées » avec « Voir les pièces » / « Préparer la déclaration »). Ce sont des écarts voulus du modèle entre droits et nombre d’établissements, pas des écarts de mise en page.\n')
A('### 4.1 Charges\n')
A('**Distance commune aux pages R14.2-charges-\\* (modernisées)** — ce que l’écran de la société n’a pas perdu et que ces pages ont perdu :')
for t in ['les trois sélecteurs « Période », « Vue », « Établissement » → trois groupes de puces (« Année 2027 », « Toute la société… », « Toutes les charges », « À valider N », « Renvoyées au client N ») ; l’écran n’est plus le même ;',
 'les boutons « Types de charge » et « Ajouter un type » (le dossier du modèle les a ; « F14.9 » les montre au comptable) : il ne reste que « Télécharger » et « Ajouter une charge » ;',
 'la ligne de 12 mois cliquables (Janv. … Déc.) au-dessus du tableau des charges ;',
 'la colonne « Établissement » pour les dossiers à plusieurs établissements : les pages R14.2-charges-sans-report-du-credit (dossier 0641, trois boutiques) et R14.2-charges-sans-signataire (0702, cinq établissements) n’ont dans leur tableau que État, Type et date, Fournisseur et n°, TTC, TVA déductible, Gestes ; l’établissement n’apparaît que comme pastille de filtre (« Paris 11e · Oberkampf et Montreuil · Croix-de-Chavaux »), alors que le modèle 0641 a la colonne ;',
 'les gestes de la colonne GESTES : le modèle a des boutons compacts (« Corriger », « Valider ») ; les pages ont des boutons à texte empilés (« Pièce », « Modifier », « Renvoyer », « Supprimer », « Valider ») ;',
 'dans « La TVA du mois » : le sélecteur « Mois » et le tableau « TVA du mois après le report du crédit » (colonnes Réelle / Estimation avec les charges à valider ; lignes TVA collectée, TVA déductible, TVA du mois, Crédit reporté, TVA à payer, Crédit à reporter) → quatre chiffres et une phrase (« TVA du mois après le report du crédit : 0,00 € ») ; le titre devient « …telle que la société la compte ».']: A('- '+t)
A('Ce que ces pages ont de plus : en-tête et onglets du dossier (dont « Ventes et achats »), « Votre rôle dans ce dossier », pastilles « À valider / Renvoyées au client ».\n')
A('| Page | Ce qui la distance de l’écran Charges de la société | Détail propre à la page |')
A('|---|---|---|')
for r in [
 ('R14.2-charges-collaboratrice (SAS Lebrun Mobile)','toute la distance commune ci-dessus','phrase de rôle ; boutons « Valider » présents dans les gestes'),
 ('R14.2-charges-assistante (SAS Atelier Morel)','distance commune','phrase de rôle « sans rien valider » ; aucun bouton « Valider » dans les gestes (vérifié dans le texte de la page) ; le modèle n’a pas de variante de rôle'),
 ('R14.2-charges-sans-signataire (SAS Maison Ferrand)','distance commune ; dossier 0702 à cinq établissements sans colonne Établissement','bandeau « Ce dossier n’a pas de signataire » ; aucun bouton « Valider » dans les gestes'),
 ('R14.2-charges-sans-report-du-credit (SAS Mobile Express)','distance commune ; dossier 0641 à trois boutiques sans colonne Établissement','la phrase sous « La TVA du mois » devient « Sans le report du crédit de TVA : votre lien n’ouvre que 2 des 3 établissements, le crédit de la société n’est pas compté ici »'),
 ('R14.2-role-sans-acces (juriste)','page refusée : seul le nom du dossier et un message ; aucun bloc de l’écran','le modèle n’a pas d’état refusé'),
 ('R14.2-renvoyer-une-charge (fenêtre)','le texte capturé est identique à celui de R14.2-charges-collaboratrice : la fenêtre n’apparaît pas dans le texte de la page, je n’ai pas pu vérifier son contenu ; le modèle n’a pas de fenêtre « Renvoyer » (je n’ai pas pu en ouvrir). Le fond a la même distance commune','—'),
 ('F17.12-R14.2-charges-collaboratrice, F17.12-R14.2-renvoyer-une-charge','copies corrigées des deux pages ci-dessus : mêmes écarts','—'),
 ('F17.12-E14.1-charges-expert-comptable','**suit l’écran de la société** : 3 blocs, 29 colonnes, sélecteurs, mois, « Types de charge / Ajouter un type », colonne Établissement','ajoute « Valider les 3 charges » et « Voir les charges à valider »'),
 ('F17.12-F14.10-tva-du-mois-votre-tableau-de-bord','**suit l’écran de la société** (page Charges avec « La TVA du mois » et son tableau Réelle / Estimation)','le tableau de la TVA du mois est mis en évidence'),
 ('F17.12-F14.9-types-de-charge-montres-au-comptable','**suit l’écran de la société** (boutons Types de charge visibles)','met en évidence « Types de charge » pour le comptable'),
]: A('| '+' | '.join(r)+' |')
A('\n### 4.2 TVA\n')
A('**Distance commune aux pages R17.1-tva-\\* (modernisées, 22 pages + N17.1-tva-dossier-non-lie + 2 copies F14.11a / F26.22)** :')
for t in ['le titre « TVA de novembre 2027 · CA3 » est gardé mais perd le gros « Montant à payer » à droite et la phrase d’échéance sous le titre ;',
 'les quatre tuiles « Selon la comptabilité », « Avec les pièces en attente », « État de la déclaration », « Échéance » → « TVA de la période », « Estimation avec les charges à valider », « État de la déclaration », « Échéance » (avec icônes) ;',
 'la frise horizontale des six étapes (1 À préparer … 6 Accusé DGFiP) → six cartes encadrées avec date et auteur ;',
 'le bloc « Déclaration CA3 · calculée en direct depuis la comptabilité » (tableau Ligne / Libellé et ce qu’elle veut dire / Base HT / TVA) → « TVA de la période, calculée par PILIQI sur les ventes et les charges enregistrées » (mêmes lignes, libellés explicatifs raccourcis, ligne E2 et mentions « dont la marge » retirées) ;',
 '« Comment ce montant est calculé » et « Règles appliquées » : deux blocs ouverts avec liste de puces → un seul bloc replié, une phrase ;',
 'le bloc de crédit : dans le dossier du modèle « Le crédit de TVA de la société » avec « Indiquer le crédit de TVA » ; la page le garde, mais perd le tableau Déclaration / Solde / État / Gestes et le bouton « Modifier » de la société ;',
 '« Déclarations de TVA 2027 » : gardé (+ colonne État, lignes « Déposée / copiée »).']: A('- '+t)
A('Ce que ces pages ont de plus : en-tête du dossier, onglets, « Votre rôle », bandeau « Tenue par mon cabinet », boutons « Valider et envoyer au client », « Recalculer », « Relancer le client », « Préparer la déclaration », « Noter le dépôt » ; accord du client ; cartes d’état.\n')
A('| Page | Distance de l’écran TVA (société / dossier du modèle) | Détail propre à la page |')
A('|---|---|---|')
tv=[
 ('R17.1-tva-a-preparer, R17.1-tva-preparee, R17.1-tva-envoyee-pour-accord, R17.1-tva-accord-donne, R17.1-tva-relance-envoyee, R17.1-tva-teletransmise','distance commune (mêmes 5 blocs, tous réduits)','seul l’état et les boutons changent'),
 ('R17.1-tva-rejetee, R17.1-tva-rejetee-apres-l-echeance, R17.1-tva-remplace-un-depot','distance commune','R17.1-tva-remplace-un-depot ajoute « Historique des dépôts de la période » ; R17.1-tva-rejetee : le rejet est signalé dans l’état de la déclaration (je n’ai pas distingué bandeau ou ligne d’étape)'),
 ('R17.1-tva-collaboratrice-prepare-sans-valider, R17.1-tva-sans-chef-de-mission, R17.1-tva-sans-signataire (Maison Ferrand), R17.1-tva-lettre-de-mission-non-signee','distance commune','« Valider et envoyer au client », « Recalculer » et « Télétransmettre » sont présents dans le texte des pages ; je n’ai pas vérifié s’ils sont grisés ; bandeaux : « Ce dossier n’a pas de signataire valable » (Maison Ferrand), « Lettre de mission non signée » ; collaboratrice : phrase de rôle'),
 ('R17.1-tva-dossier-non-lie (Boulangerie des Quais), N17.1-tva-dossier-non-lie-apres-note-depot-ca3-etat-de, R17.1-tva-noter-le-depot','distance commune','client non lié : seule la déclaration est préparée ; « Noter le dépôt » en fenêtre (le modèle n’a pas de fenêtre)'),
 ('R17.1-tva-lien-partiel (Lebrun Mobile)','**page réduite** : seuls « TVA de novembre 2027 » et un bandeau ; manquent Déclaration CA3, Comment ce montant est calculé, Règles appliquées, crédit, Déclarations de TVA 2027','lien partiel : le cabinet n’a pas ce droit'),
 ('R17.1-tva-lien-termine (Café Rivol), R17.1-tva-societe-suspendue (Hôtel des Tilleuls)','**page réduite** : titre + tableau « Déclarations de TVA 2027 » (lecture seule) ; manquent Déclaration CA3, Comment…, Règles…, crédit','copie fixée à la date de fin / de suspension'),
 ('R17.1-tva-rectificative-a-la-baisse, R17.1-tva-rectificative-apres-la-date-limite','**autre page** : « Rectificative de septembre / octobre 2027 » (+ « Historique des dépôts » pour la seconde) ; manquent Déclaration CA3, Comment…, Règles…, crédit','pas de modèle de rectificative dans la démonstration'),
 ('R17.1-tva-trimestrielle-marge-et-ventes-dans-l-union (Troc Multimédia)','distance commune, sans « Déclarations de TVA 2027 » ni Règles ; ajoute « TVA sur la marge », « Ventes dans l’Union », « E-reporting du mois »','sujets sans modèle (TVA sur la marge / OSS)'),
 ('F17.4-E14.2-tva-credit-a-verifier, F17.4-E14.2-noter-une-ca3','**suivent l’écran TVA de la société** (même 6 blocs, « Votre crédit de TVA », « Modifier »)','ajoutent « Noter une CA3 » et « Confirmer le crédit / Corriger » ; déclaration « estimation de la période en cours » (4e trimestre)'),
 ('N17.1-saisie-ou-modification-credit-tva-societe-son-pr, …-apres','**suivent l’écran TVA de la société** (fenêtre posée sur le même écran)','« Indiquer mon crédit de TVA », « Donner mon accord », « Poser une question », puis « Modifier » après'),
 ('N17.8-accord-sur-la-ca3-compte-et-montant, …-paiement-partiel, …-sans-compte, N17.8-accord-sur-une-rectificative-a-la-baisse','**suivent l’écran TVA de la société** (même 6 blocs) ; fenêtre d’accord par-dessus','choix du compte de paiement, montant, paiement partiel'),
]
for r in tv: A('| '+' | '.join(r)+' |')
A('\nLes pages `N17.8-ajouter-un-compte-de-paiement…`, `N17.8-compte-de-paiement-retire`, `N17.8-reglages-fiscaux-comptes-de-paiement-des-impots`, `N17.8-retirer-un-compte-de-paiement-fenetre`, `N17.1-cloture-*` et `F17.12-F16.16 / N13.4 / F17.13` ne redessinent ni Charges ni TVA : non classées ici.\n')
A('**À retenir pour la décision du 20/12/2026** : sur Charges et TVA, les pages « société » et « comptable » corrigées (F17.12, F17.4, N17.1-saisie, N17.8) suivent déjà l’écran unique ; ce sont les pages R14.2 et R17.1 (celles de l’onglet du dossier) qui s’en écartent. Les ajouts propres au cabinet (rôle, validation, relance, accord du client) peuvent se loger dans la même mise en page.\n')
A('## 5. Pages modernisées sans modèle dans la démonstration (écrans nouveaux)\n')
for r in [
 ('R14.3-stock-et-occasions-retire','onglet « Stock et occasions » retiré : pas de page, seulement la mention de sa disparition.'),
 ('R22.1-page-api-et-webhooks-du-cabinet','page « API et webhooks » du cabinet, nouvelle ; à vérifier : les règles refusent l’API publique depuis le 15/12/2026.'),
 ('R23.1-ventes-et-achats-clotures-paiement-en-ligne et R23.1-ventes-et-achats-encaissements-paiement-en-ligne','états des vues « Journaux » de « Ventes et achats » (onglet nouveau du dossier, traité à part).'),
 ('R14.1-* (19 pages dont mois par mois, suivi des pièces, journaux)','« Ventes et achats » : onglet nouveau, non relevé ici (déjà repris par ailleurs).'),
 ('REF-1 à REF-10, REF-13, REF-14','menus latéraux des autres espaces (société, établissement, administration) : hors espace du cabinet, non comparés.'),
 ('R26.2-* (3 cartes de notification)','cartes de notification isolées, sans vue équivalente : le modèle n’a que la liste de la cloche (« Notifications / Tout marquer comme lu », `modeles/cloche.png`), qui n’est pas comparée ici (aucune ligne du tableau 1).'),
 ('R17.2-revision-cycles-et-visas','bloc « Révision : cycles et visas » : nouveau, sans équivalent dans la démonstration.'),
 ('R15.2-a-traiter-retire','page de l’écran « À traiter » retiré (l’état « retiré » seul).'),
 ('R13.1-accueil-proprietaire-etapes-depliees, R13.4-membres-avis-quinze-fois','états d’écrans existants (comptés avec leur écran).'),
 ('Fenêtres sans modèle : R13.3-mettre-fin-au-lien, R13.3-inviter-limite-du-jour, R13.4-designer-responsable, R15.1-annuler / joindre / nouveau-fil / passer-en-paie / redemander, R15.3-nouveau-fil, R17.1-tva-noter-le-depot, R17.3-noter-le-depot, R18.3-fenetre-*, R14.2-renvoyer-une-charge','fenêtres nouvelles : la démonstration ne les a pas.'),
]: A(f'- **{r[0]}** : {r[1]}')
A('')
A('## 6. Les chiffres\n')
nv=len(json.load(open(W+'verdicts.json')))
V=json.load(open(W+'verdicts.json'))
s=sum(1 for x in V if x[4]=='suit son modèle'); e=nv-s
A('- Pages modernisées retrouvées (« Modernisé » ou nom en R, modules 13–18, 21–26b et 1d) : **265** = 228 regardées + 2 de la vérification (2d-VC7) + 19 « Ventes et achats » non reprises (R14.1-*, déjà traitées à part) + 16 copies de la série `1d` non revues (doublons). **Pages vues : 230.** En plus, hors de ces 265 (pages de la société ou du comptable : séries F17.12, F17.4, N17.1-saisie, N17.8) : 15 pages Charges/TVA regardées pour la précision de l’éditeur, soit **245** au total.')
A(f'- Vues du modèle comparées : **{nv}** lignes au tableau 1. Deux sont des pages de la société (Charges, TVA : références du dossier, dont les 11 pages corrigées suivent) : en ne gardant que l’espace du cabinet, **{nv-2} vues**.')
A(f'- Espace du cabinet seul ({nv-2} vues) : **{s-2} suivent** leur modèle, **{e} s’en écartent**. (Avec les deux pages de la société : {s} suivent, {e} s’écartent.) Les accueils 209 et 110 sont deux lignes pour les mêmes 12 pages : l’un s’écarte (209), l’autre suit (110).')
A('- Vues du modèle sans page modernisée : fenêtre « Renvoyer une charge » (pas de modèle), onglet « Ventes et achats » (pas de modèle).\n')
A('## 7. Ce que je n’ai pas pu ouvrir ou comparer\n')
for t in ['La fenêtre « Renvoyer une charge » : aucun point de clic trouvé dans la démonstration, donc pas de modèle.',
 'Le modèle de l’onglet « Ventes et achats » : il n’existe pas dans la démonstration (l’onglet tombe sur Synthèse).',
 'Environ cent variantes d’état (refus, vide, bandeau, rôle) : jugées par comparaison des titres et boutons avec la page principale, pas toutes regardées une à une.',
 'Les menus des autres espaces (REF-13, REF-14, société, établissement, administration) : hors périmètre.',
 'Seize copies de la série `1d` : non revues (doublons des pages numérotées).']: A('- '+t)
open(W+'rapport.md','w').write(p1+'\n'+'\n'.join(o)+'\n')
print(nv,s,e)
