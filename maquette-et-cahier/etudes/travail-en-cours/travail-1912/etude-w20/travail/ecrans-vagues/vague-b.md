# Vague B : lots de dessin de la carte, de l'abonnement, de « Paiement par lien », de la commission et de la place des documents

Maquette : commit 28b7ae5c (vague A commitée), branche claude/sauvegarde-maquette-cahier. Règles : commit a38cd995 (W30 lots 1, 1 bis et 2 bis), lues par `git show`. Rien n'est dessiné dans ce travail : les lots disent quoi dessiner, `W/consignes-vague-b.md` comment, et la porte le contrôle. Ce fichier se refait par `vague-b-outils/bilan_vague_b.py`.

Règle des vagues (décision de Claude) : chaque page se redessine une seule fois, dans la vague de sa dernière dépendance. Vague A : faite (W29 et part de W27i). Vague B : maintenant (carte, abonnement, « Paiement par lien », commission, « Stockage » et place des documents, avec les pages de W29 et de W27i qui les recoupent). Vague C : après le commit des règles de W30 lot 2 (espace du cabinet, pages vues par un membre du cabinet ou par l'expert-comptable déclaré, W28) ; aucune page de vague C n'entre en vague B.

Page vivante : la copie de images-module-1d, sinon celle de images-module-1c, sinon l'original. Une autre variante se corrige (sa propre entrée, « variante à corriger ») si son texte visible est celui de la page vivante ; sinon elle est figée et ne se touche pas. Les pages depart-* ne se touchent jamais. Les prix sont ceux des règles, les montants ceux de `vague-b-outils/calculs-vague-b.json`.

W = `/tmp/claude-0/s/776445562285/scratchpad/etude-w20`

## Fichiers

- Lots : `W/lots/WBa.json` à `W/lots/WBj.json` ; liens à écrire dans la maquette cliquable : `W/lots/WB-liens.json`.
- Consignes de dessin : `W/consignes-vague-b.md`.
- Porte : `W/verif/porte-vague-b.py` ; sortie `W/travail/ecrans-vagues/o-porte-vague-b.txt` ; empreintes des variantes figées `W/travail/ecrans-vagues/empreintes-vague-b-avant-dessin.json` (questions.md Q46).
- Table recalibrée : `W/travail/ecrans-vagues/vague-b-table.tsv` ; écart au relevé : `W/travail/ecrans-vagues/vague-b-ecarts.md` ; décisions : `W/travail/ecrans-vagues/questions.md` (Q35 à Q74).
- Outils : `W/travail/ecrans-vagues/vague-b-outils/` (`generer_vague_b.py` et ses modules, `calculs-vague-b.json`, `ecarts_vague_b.py`, `consignes_vague_b.py`, `bilan_vague_b.py`) ; essai de la porte : `W/travail/ecrans-vagues/essai-porte-b/`.

## Nombres

| Lot | Objet | Pages vivantes | Index | Variantes à corriger | Variantes figées | Écrans nouveaux | Page à retirer |
|---|---|---|---|---|---|---|---|
| WBa | Page « Abonnement » de la société : le forfait et les fonctions au lieu de la formule, le plafond, la place des documents déposés. | 19 | 0 | 2 | 0 | 4 | 0 |
| WBb | Choisir ses fonctions : fenêtre « Changer vos fonctions et vos options », premières étapes, passage à l'année, société invitée par son cabinet. | 19 | 1 | 1 | 4 | 9 | 0 |
| WBc | Factures de PILIQI et leur paiement : lignes du forfait et des fonctions, montants de la carte, facture des commissions. | 19 | 0 | 1 | 4 | 3 | 0 |
| WBd | E-mails de l'abonnement et changement de prix. | 18 | 0 | 0 | 2 | 2 | 0 |
| WBe | États de la société (suspension, résiliation, réactivation, révocation) et index du module 24. | 18 | 1 | 1 | 6 | 0 | 0 |
| WBf | « Paiement en ligne » de l'établissement : la commission dite, la case de la connexion, « Caisse » en tête de « Ventes ». | 20 | 1 | 17 | 0 | 3 | 0 |
| WBg | Compte Stripe de la société, page « Intégrations » et versements de Stripe : la commission retenue par Stripe. | 23 | 0 | 1 | 4 | 0 | 0 |
| WBh | Espace de l'éditeur : « Factures de PILIQI », onglet « Commissions », « À traiter », forfait propre, statistiques. | 11 | 1 | 0 | 0 | 5 | 0 |
| WBi | Les fonctions ailleurs dans PILIQI (achats, lien de paiement, guichet unique, régime micro, e-reporting par journée), pages d'une fonction non prise et place pleine. | 16 | 3 | 0 | 6 | 16 | 1 |
| WBj | Site public : les fonctions, la commission, plus de « moi-même ici », citation morte de la bande. | 12 | 0 | 0 | 0 | 0 | 0 |
| Total | | 175 | 7 | 23 | 26 | 42 | 1 |

Vague B : 175 pages vivantes et 7 index (de 12 à 23 par lot, index compris), 205 entrées de lot en tout, 42 écrans nouveaux ; chaque page vivante est dans un seul lot, ses variantes à corriger avec elle. 18 pages que le relevé rangeait en vague B en sortent (questions.md Q41) ; 23 liens s'écrivent dans la maquette cliquable après le dessin (`lots/WB-liens.json`) ; 20 écrans nouveaux s'ouvrent par un état ou une adresse et se relient quand la page qui les ouvre existe (`vague-b-ecarts.md`).

## Ordre du dessin

Deux lots se dessinent en même temps seulement s'ils n'ont aucun fichier commun : c'est le cas de tous les lots (vérifié par cet outil sur les pages, les écrans nouveaux et la page retirée). Les captures de chaque lot vont dans son propre dossier (`dessin-1d/ECH-<lot>/`), ce que `cap-lot.sh` permet en parallèle. La porte se lance sous `flock` : deux lots ne la lancent jamais en même temps.

Dépendances :

- WBe après WBa : l'index images-module-24/index.html montre les écrans du lot WBa.
- WBe après WBb : l'index images-module-24/index.html montre les écrans du lot WBb.
- WBe après WBc : l'index images-module-24/index.html montre les écrans du lot WBc.
- WBe après WBd : l'index images-module-24/index.html montre les écrans du lot WBd.
- WBi après WBc : l'écran nouveau C24 part de images-module-24-E24.6-a-faire-retard-et-suspension.html, page du lot WBc ; l'écran nouveau W30-PLACE-COMPTABLE part de images-module-24-E24.6-a-faire-retard-et-suspension.html, page du lot WBc ; l'écran nouveau W30-FIN-STOCKAGE part de images-module-24-E24.6-a-faire-retard-et-suspension.html, page du lot WBc.
- WBj après WBa : l'accueil du site public (SP1) montre l'image de la page « Abonnement » (lot WBa).

Chaînes, en parallèle, chacune dans son ordre :

- Chaîne 1 : WBa, puis WBj.
- Chaîne 2 : WBc, puis WBi.
- Chaîne 3 : WBb, puis WBd.
- Chaîne 4 : WBf, puis WBg, puis WBh.
- Quand WBa, WBb, WBc et WBd sont faits (porte du lot à 0 en A à E) : WBe, en parallèle des lots qui restent.

Après le dessin, le coordinateur, dans cet ordre :

1. Une fois WBi fait (l'index du module 05 n'a plus le lien, questions.md Q50) : retirer `images-module-05/N5.13-proposer-depuis-le-stock-bas-formule-legere.html` et ses images vers `/tmp/claude-0/s/776445562285/scratchpad/retires/vague-b/` (section F), puis écrire « (retirée en vague B) » à la ligne 18 de `images-module-1d/LISEZMOI-ECH-W2.md` (section D).
2. Relier la maquette cliquable : les 23 liens de `lots/WB-liens.json` (le bouton « Proposer depuis le stock bas » de N5.13 et les écrans nouveaux), puis les écrans nouveaux qui s'ouvrent par un état, et ôter la page retirée du moteur (`decisions.json`, `_reliure.json`, `_global.json`) : section G.
3. Relancer la porte jusqu'à 0, puis commiter la maquette avec les listes `travail/vague-b-dessin/<lot>-a-commiter.txt`.

## Porte

`cd /tmp/claude-0/s/776445562285/scratchpad/etude-w20 && flock verif/porte.lock python3 -I verif/porte-vague-b.py [--lot <lot>]`

Sections : A montants (chaque montant nouveau d'un cas de l'entrée ou des règles) ; B consignes justes avant le dessin (textes de la règle, citations, lots disjoints, aucune page de vague C, liens) ; C pages corrigées et écrans nouveaux (« doit disparaître », « doit apparaître », menu cible et « Caisse » en tête de « Ventes » pour un propriétaire, ni « moi-même ici », ni « neuf fonctions », ni « Paiement par lien » vendu ou à 20 €, bulle à 0,22 € TTC au texte de la règle, aucun ancien texte de la commission, bande, citations, variantes figées inchangées, écran nouveau qui n'est pas son modèle et ne nomme aucune ancienne formule) ; D liens et documents de la page retirée ; E écrans et captures (marques de travail, « magasin », citations hors de la bande, quatre images récentes, alertes du rapport) ; « Reste à dessiner » ; F page à retirer ; G liens à relier. Code 1 tant qu'il reste quelque chose, 2 pour un lot inconnu.

Résultat avant tout dessin :

- A. Montants : 0 problème(s)
- B. Consignes justes avant le dessin : 0 problème(s)
- C. Pages corrigées et écrans nouveaux : 0 problème(s) (pas encore dessiné)
- D. Liens et documents : 0 problème(s) (pas encore dessiné)
- E. Écrans et captures : 0 problème(s) (pas encore dessiné)
- Reste à dessiner : 247 page(s) et écran(s) (pas encore dessiné)
- F. Reste à retirer (coordinateur) : 1 page(s)
- G. Reste à relier (maquette cliquable, après le dessin) : 34 lien(s)
- TOTAL : 282 (dont 247 à dessiner, 1 à retirer et 34 à relier) ; code 1.

B est à 0 : les consignes sont justes avant le dessin ; C, D et E n'ont rien à dire tant que rien n'est dessiné.

## Essai de la porte

`essai-porte-b/essai.py` fait chaque cas dans une copie à part (`essai-porte-b/cas/<cas>/`, jamais dans la maquette), avec `--superpose`, `--avant`, `--rapports`, `--sortie` et `--empreintes`, et vérifie que la porte trouve ce qu'elle doit : 68 cas justes sur 68 (`essai-porte-b/o-essai.txt`).

- OK · départ : A à E vides avant tout dessin (0 ligne(s))
- OK · juste : aucune ligne en A à E pour SP3 et EM24.17
- OK · juste, à dessiner : SP3 et EM24.17 ne sont plus « à dessiner »
- OK · sans-ligne-change : attendu trouvé : WBj-C7 : la bande n.a pas de nouvelle ligne « Changé »
- OK · ppl-20 : attendu trouvé : WBj-C7 : « Paiement par lien » vendu à 20 €
- OK · ppl-case : attendu trouvé : WBj-C7 : « Paiement par lien » avec une case à cocher
- OK · neuf-fonctions : attendu trouvé : WBj-C7 : « neuf fonctions » reste à l.écran
- OK · moi-meme-attribut : attendu trouvé : WBj-C7 : « moi-même ici » reste dans le HTML
- OK · bulle-mauvais-prix : attendu trouvé : WBj-C7 : bulle « Paiement par lien » à 0,30 €
- OK · bulle-du-releve : attendu trouvé : WBj-C7 : texte de bulle du relevé
- OK · citation-morte : attendu trouvé : WBj-C7 : « developpement.md l. 35 » est encore dans la bande; WBj-C7 : cite developpement.md l. 35, ligne vide
- OK · ecran-copie-du-modele : attendu trouvé : WBd EM-C1 : écran nouveau identique à son modèle
- OK · ecran-sans-nouvel-ecran : attendu trouvé : WBd EM-C1 : la bande ne commence pas par la ligne « Nouvel écran »
- OK · ecran-formule : attendu trouvé : WBd EM-C1 : ancien nom de formule à l.écran : « Votre formule »
- OK · page-formule : attendu trouvé : WBj-C7 : ancien nom de formule à l.écran : « l'Étendue »
- OK · page-prix-entier : attendu trouvé : WBj-C7 : montant 45,00 nouveau sur la page
- OK · b-formule-sans-consigne : attendu trouvé : WBj-C7 : texte à changer sans consigne, ancien nom de formule : « ….*l'Étendue
- OK · b-prix-sans-consigne : attendu trouvé : WBj-C7 : texte à changer sans consigne, prix « 25 € HT » ni des règles
- OK · magasin : attendu trouvé : SP3-facture-electronique : le mot « magasin » à l.écran
- OK · citation-hors-bande : attendu trouvé : SP3-facture-electronique : citation de règle ou de question à l.écran
- OK · images-vieilles : attendu trouvé : SP3-facture-electronique : image clair-1280 plus vieille que la page
- OK · page-identique : attendu trouvé : WBj-C7 : page identique à sa copie avant
- OK · ecran-texte-manquant : attendu trouvé : WBd EM-C1 : « Ajouter « Stockage » » n.est pas sur l.écran nouveau
- OK · ecran-montant-invente : attendu trouvé : WBd EM-C1 : montant 12,34 sur l.écran nouveau
- OK · ecran-sans-bande-citee : attendu trouvé : WBd EM-C1 : la bande ne cite pas la règle de l.écran
- OK · menu-sans-caisse : attendu trouvé : WBf\-C1 : menu différent du menu cible; WBf\-C1 : « Caisse » n.est pas en tête de « Ventes »
- OK · figee-changee : attendu trouvé : WBb\-C2 : la variante figée .* a changé
- OK · b-formule-consigne : attendu trouvé : WBa-C5 : consigne qui montre un ancien nom de formule : « Formule Essentielle »
- OK · b-ppl-20-consigne : attendu trouvé : WBb-C7 : consigne qui vend « Paiement par lien » à 20 €
- OK · b-commission-page-societe : attendu trouvé : WBa-C5 : texte de la page « Paiement en ligne » sur images-module-24/N24\.1-abonnement-actif\.html
- OK · b-commission-autre-page : attendu trouvé : WBg-C8 : texte de la page « Paiement en ligne » sur images-module-23/N23\.11-compte-stripe-refuse\.html
- OK · b-case-ailleurs : attendu trouvé : WBf-C4 : case de la commission sur images-module-23/N23\.1-compte-branche\.html
- OK · b-bulle-ailleurs : attendu trouvé : WBf-C4 : texte de la bulle de la commission sur images-module-23/N23\.1-compte-branche\.html
- OK · b-commission-page-du-lien : attendu trouvé : WBf W30-ESSAI-LIEN : la commission sur images-module-23/E23\.3-essai-page-du-lien\.html
- OK · b-place-texte-faux : attendu trouvé : WBi W30-FIN-STOCKAGE : texte de la place ou de la fin du lien qui n.est pas celui de sa règle
- OK · b-citation-morte-oubliee : attendu trouvé : WBa-C5 : citation morte « api-et-webhooks\.md l\. 21 » de la bande, que l.entrée ne remplace pas
- OK · b-citation-juste-morte : attendu trouvé : WBa-C5 : cite api-et-webhooks\.md l\. 99, au-delà de sa fin
- OK · b-citation-dite-morte-vivante : attendu trouvé : WBa-C5 : « abonnements-formules\.md l\. 19 » donnée comme citation morte, mais vivante
- OK · a-recalcul-plafond : attendu trouvé : recalcul : ME-PRIX-FICTIF, ht 250,00 € dans calculs-vague-b\.json, 258,00 € au recalcul
- OK · a-recalcul-annee : attendu trouvé : recalcul : HT-ANNEE, par_mois 67,00 € dans calculs-vague-b\.json, 67,15 € au recalcul
- OK · a-recalcul-versement : attendu trouvé : recalcul : VERS-7Q2F-1202, versement « frais_de_stripe » 28,60 €, 27,28 € au recalcul
- OK · b-place-panneau : attendu trouvé : WBi-C11 : la place dans le panneau d.un établissement \(« Il reste 0 Mo »\)
- OK · b-place-inclus : attendu trouvé : WBa W30-PLACE-PLEINE : texte de la place ou de la fin du lien qui n.est pas celui de sa règle : « 1,2 Go utilisés sur 1 Go inclus »
- OK · b-place-negative : attendu trouvé : WBa W30-PLACE-PLEINE : place négative « -0,2 Go »
- OK · b-lr-bulle : attendu trouvé : WBb-C8 : commission montrée à Logistique Rivage
- OK · b-lr-place : attendu trouvé : WBa-C11 : « 1 Go compris » pour Logistique Rivage, dont le forfait propre comprend 5 Go
- OK · b-fiche-montant : attendu trouvé : WBh-C11 : montant ou place utilisée sur la fiche d.une société vue par l.éditeur
- OK · b-plafond-faux : attendu trouvé : WBa-C9 : « Plafond de 78 € HT par mois » : le plafond de la règle est 79 € HT
- OK · b-490 : attendu trouvé : WBh-C8 : nombre de factures d.avant la carte « 490 »
- OK · b-ht-mois : attendu trouvé : WBa-C13 : société payée à l.année, factures comptées au mois
- OK · b-ht-annee-faux : attendu trouvé : WBa-C13 : nombre de l.année 250
- OK · b-glissee : attendu trouvé : WBi-C11 : bande, « .*abonnements-formules\.md l\. 36 \(le bon de commande.* » : abonnements-formules\.md l\. 36 ne dit pas le bon de commande
- OK · b-l91-oublie : attendu trouvé : WBh W30-A-TRAITER : cite administration-de-l-editeur\.md l\. 91 sans faire montrer « Vérifiez-les
- OK · b-trop-retenu : attendu trouvé : WBc W30-PDF-COMMISSIONS : ancien texte de la commission à montrer \(« Trop retenu
- OK · b-ancienne-bulle : attendu trouvé : WBa-C1 : ancien texte de la commission à montrer \(« 0,20 € HT pour PILIQI »\)
- OK · b-panneau-sans-manquer : attendu trouvé : WBi C23 : écran du panneau d.un établissement sans « doit_manquer »
- OK · b-citation-titre : attendu trouvé : WBi-C3 : cite guichet-unique-oss\.md l\. 12, un titre
- OK · a-recalcul-ht-annee : attendu trouvé : recalcul : HT-FACTURES-ANNEE, « nombre_de_l_annee_apres » 300, 305 au recalcul
- OK · a-recalcul-toutes : attendu trouvé : recalcul : COM-NOV-TOUTES, ttc 18,07 € dans calculs-vague-b\.json, 18,04 € au recalcul
- OK · a-recalcul-com-nov : attendu trouvé : recalcul : ME-COM-NOV, ht 11,40 € dans calculs-vague-b\.json, 10,83 € au recalcul
- OK · a-recalcul-avoir : attendu trouvé : recalcul : ME-AVOIR-COM, tva −0,05 € dans calculs-vague-b\.json, −0,04 € au recalcul
- OK · copies-justes : A à E vides avec les copies telles quelles des lots et des calculs (0 ligne(s))
- OK · c23-juste : aucune ligne de la place du panneau pour C23 sans chiffre
- OK · c23-chiffres : attendu trouvé : WBi C23 : la place dans le panneau d.un établissement \(« Il reste 2,1 Mo »\); WBi C23 : « Il reste » est sur l.écran, qui ne doit pas le montrer
- OK · retrait-documents : D signale l'index du module 05 et la ligne 18 du LISEZMOI-ECH-W2
- OK · retrait-F : F à 0 quand la page est absente
- OK · sans-rapport : E signale le rapport absent
- OK · lot-inconnu : code 2

## Lots

### WBa

Page « Abonnement » de la société : le forfait et les fonctions au lieu de la formule, le plafond, la place des documents déposés. Se dessine après : vague A commitée (maquette 28b7ae5c) ; règles a38cd995.

- WBa-C1 `images-module-1d/images-module-24-N24.1-abonnement-vue-de-l-administrateur.html` (page vivante)
- WBa-C2 `images-module-1c/images-module-24-N24.1-abonnement-vue-de-l-administrateur.html` (variante à corriger)
- WBa-C3 `images-module-24/N24.1-abonnement-vue-de-l-administrateur.html` (variante à corriger)
- WBa-C4 `images-module-24/N24.1-abonnement-a-l-annee.html` (page vivante)
- WBa-C5 `images-module-24/N24.1-abonnement-actif.html` (page vivante)
- WBa-C6 `images-module-24/N24.1-abonnement-annee-qui-se-renouvelle.html` (page vivante)
- WBa-C7 `images-module-24/N24.1-abonnement-au-dela-du-nombre.html` (page vivante)
- WBa-C8 `images-module-24/N24.1-abonnement-baisse-a-venir.html` (page vivante)
- WBa-C9 `images-module-24/N24.1-abonnement-carte-expire.html` (page vivante)
- WBa-C10 `images-module-24/N24.1-abonnement-en-retard.html` (page vivante)
- WBa-C11 `images-module-24/N24.1-abonnement-formule-propre.html` (page vivante)
- WBa-C12 `images-module-24/N24.1-abonnement-mandat-revoque.html` (page vivante)
- WBa-C13 `images-module-24/N24.1-abonnement-nombre-de-factures-proche.html` (page vivante)
- WBa-C14 `images-module-24/N24.1-abonnement-paiement-echoue.html` (page vivante)
- WBa-C15 `images-module-24/N24.1-abonnement-poste-reconnu.html` (page vivante)
- WBa-C16 `images-module-24/N24.1-abonnement-prix-annonce.html` (page vivante)
- WBa-C17 `images-module-24/N24.1-abonnement-resiliation-a-venir.html` (page vivante)
- WBa-C18 `images-module-24/N24.1-abonnement-resiliee.html` (page vivante)
- WBa-C19 `images-module-24/N24.1-abonnement-suspendue-par-l-editeur.html` (page vivante)
- WBa-C20 `images-module-24/N24.1-abonnement-suspendue-pour-impaye.html` (page vivante)
- WBa-C21 `images-module-24/N24.1-abonnement-suspension-annoncee.html` (page vivante)
- C17 `images-module-24/N24.1-abonnement-forfait-seul.html` (écran nouveau : Page « Abonnement » au forfait seul)
- C18 `images-module-24/N24.1-abonnement-fonction-ajoutee.html` (écran nouveau : Page « Abonnement » : fonction ajoutée en cours de mois)
- C26 `images-module-24/N24.1-abonnement-place-a-80.html` (écran nouveau : Page « Abonnement » : place des documents à 80 %)
- W30-PLACE-PLEINE `images-module-24/N24.1-abonnement-place-au-dela.html` (écran nouveau : Page « Abonnement » : place au-delà de la place comprise)

### WBb

Choisir ses fonctions : fenêtre « Changer vos fonctions et vos options », premières étapes, passage à l'année, société invitée par son cabinet. Se dessine après : vague A commitée (maquette 28b7ae5c) ; règles a38cd995.

- WBb-C1 `images-module-13/index.html` (index)
- WBb-C2 `images-module-1d/images-module-24-E24.1-verification-validee-abonnement-administrateur.html` (page vivante)
- WBb-C3 `images-module-1c/images-module-24-E24.1-verification-validee-abonnement-administrateur.html` (variante à corriger)
- WBb-C4 `images-module-1d/images-module-24-E24.1-verification-validee-abonnement-proprietaire.html` (page vivante)
- WBb-C5 `images-module-1d/images-module-24-E24.5-creation-derniere-etape-apres-la-validation.html` (page vivante)
- WBb-C6 `images-module-1d/images-module-24-E24.8-premieres-etapes-rien-n-est-facture.html` (page vivante)
- WBb-C7 `images-module-24/N24.10-changer-votre-formule-fenetre.html` (page vivante)
- WBb-C8 `images-module-24/N24.10-changer-votre-formule-formule-propre.html` (page vivante)
- WBb-C9 `images-module-24/N24.10-changer-votre-formule-refus-poste-reconnu.html` (page vivante)
- WBb-C10 `images-module-24/N24.10-changer-votre-formule-sous-la-complete.html` (page vivante)
- WBb-C11 `images-module-24/N24.10-prendre-plus-de-factures-a-l-annee.html` (page vivante)
- WBb-C12 `images-module-24/N24.11-premieres-etapes-votre-formule.html` (page vivante)
- WBb-C13 `images-module-24/N24.11-societe-invitee-par-son-cabinet.html` (page vivante)
- WBb-C14 `images-module-24/N24.13-passer-a-l-annee-fenetre.html` (page vivante)
- WBb-C15 `images-module-24/N24.13-revenir-au-mois-fenetre.html` (page vivante)
- WBb-C16 `images-module-24/N24.14-a-faire-cabinet-attend-votre-lien.html` (page vivante)
- WBb-C17 `images-module-24/N24.14-changer-votre-formule-prendre-la-complete.html` (page vivante)
- WBb-C18 `images-module-24/N24.14-mon-cabinet-sarl-boulangerie-quais-avec-lien-ne.html` (page vivante)
- WBb-C19 `images-module-24/N24.14-refuser-l-invitation-fenetre.html` (page vivante)
- WBb-C20 `images-module-13/N13.5-invitation-du-cabinet-votre-abonnement-commence-sans-la-complete.html` (page vivante)
- WBb-C21 `images-module-13/N13.5-invitation-du-cabinet-votre-abonnement-commence.html` (page vivante)
- C02 `images-module-24/N24.10-changer-vos-fonctions-plafond-atteint.html` (écran nouveau : La fenêtre, plafond de 79 € atteint)
- C03 `images-module-24/N24.10-changer-vos-fonctions-charges-ajoutee.html` (écran nouveau : La fenêtre, « Charges » ajoutée d'elle-même)
- C04 `images-module-24/N24.10-changer-vos-fonctions-comptabilite-grisee.html` (écran nouveau : La fenêtre, « Comptabilité » grisée au micro)
- C04b `images-module-24/N24.11-premieres-etapes-micro-entrepreneur.html` (écran nouveau : Premières étapes d'un micro-entrepreneur)
- C28 `images-module-24/N24.10-ajouter-une-fonction-fenetre.html` (écran nouveau : Fenêtre « Ajouter [fonction] »)
- W30-RETRAIT-STOCKAGE `images-module-24/N24.10-retirer-stockage-place-au-dela.html` (écran nouveau : Confirmation du retrait de « Stockage », place au-delà de la place comprise)
- W30-RETRAIT-VC `images-module-24/N24.10-retirer-votre-comptable.html` (écran nouveau : Confirmation du retrait de « Votre comptable » : fin du lien avec le cabinet)
- C15 `images-module-24/N24.14-designer-un-cabinet-sans-votre-comptable.html` (écran nouveau : Désigner un cabinet sans « Votre comptable »)
- C15b `images-module-24/N24.14-demande-de-rattachement-sans-votre-comptable.html` (écran nouveau : Demande de rattachement reçue sans « Votre comptable »)
- Variantes figées, qui ne se touchent pas : `images-module-24/E24.1-verification-validee-abonnement-administrateur.html`, `images-module-24/E24.1-verification-validee-abonnement-proprietaire.html`, `images-module-24/E24.5-creation-derniere-etape-apres-la-validation.html`, `images-module-24/E24.8-premieres-etapes-rien-n-est-facture.html`.

### WBc

Factures de PILIQI et leur paiement : lignes du forfait et des fonctions, montants de la carte, facture des commissions. Se dessine après : vague A commitée (maquette 28b7ae5c) ; règles a38cd995.

- WBc-C1 `images-module-1d/images-module-24-E24.10-apres-votre-depart-factures-de-piliqi.html` (page vivante)
- WBc-C2 `images-module-1d/images-module-24-E24.6-a-faire-retard-et-suspension.html` (page vivante)
- WBc-C3 `images-module-1d/images-module-24-E24.6-a-faire-vue-de-l-administrateur.html` (page vivante)
- WBc-C4 `images-module-1c/images-module-24-E24.6-a-faire-vue-de-l-administrateur.html` (variante à corriger)
- WBc-C5 `images-module-1d/images-module-24-E24.7-a-attribuer-facture-de-piliqi.html` (page vivante)
- WBc-C6 `images-module-1d/images-module-24-E24.7-importer-en-charge-facture-de-piliqi.html` (page vivante)
- WBc-C7 `images-module-24/N24-confirmation-verifie-apres-appel-alerte.html` (page vivante)
- WBc-C8 `images-module-24/N24.2-factures-de-piliqi-avec-factures-avoir-et-reste-du.html` (page vivante)
- WBc-C9 `images-module-24/N24.3-fenetre-carte.html` (page vivante)
- WBc-C10 `images-module-24/N24.3-fenetre-code-incorrect.html` (page vivante)
- WBc-C11 `images-module-24/N24.3-fenetre-prelevement-sepa.html` (page vivante)
- WBc-C12 `images-module-24/N24.3-regler-maintenant-choix.html` (page vivante)
- WBc-C13 `images-module-24/N24.3-regler-maintenant-rien-a-payer.html` (page vivante)
- WBc-C14 `images-module-24/N24.3-regler-maintenant-virement.html` (page vivante)
- WBc-C15 `images-module-24/N24.6-avoir-de-piliqi.html` (page vivante)
- WBc-C16 `images-module-24/N24.6-facture-de-l-annee.html` (page vivante)
- WBc-C17 `images-module-24/N24.6-facture-de-piliqi-deux-territoires.html` (page vivante)
- WBc-C18 `images-module-24/N24.6-facture-factures-au-dela.html` (page vivante)
- WBc-C19 `images-module-24/N24.6-facture-hausse-en-cours-d-annee.html` (page vivante)
- WBc-C20 `images-module-24/N24.9-paiement-en-cours-de-confirmation.html` (page vivante)
- W30-PDF-COMMISSIONS `images-module-24/N24.6-facture-des-commissions.html` (écran nouveau : PDF de la facture des commissions du mois)
- W30-PDF-COMPLEMENTAIRE `images-module-24/N24.6-facture-complementaire-des-commissions.html` (écran nouveau : PDF de la facture complémentaire des commissions)
- W30-PDF-AVOIR-COMMISSION `images-module-24/N24.6-avoir-d-une-commission-remboursee.html` (écran nouveau : PDF de l'avoir d'une commission remboursée par l'éditeur)
- Variantes figées, qui ne se touchent pas : `images-module-24/E24.10-apres-votre-depart-factures-de-piliqi.html`, `images-module-24/E24.6-a-faire-retard-et-suspension.html`, `images-module-24/E24.6-a-faire-vue-de-l-administrateur.html`, `images-module-24/E24.7-a-attribuer-facture-de-piliqi.html`.

### WBd

E-mails de l'abonnement et changement de prix. Se dessine après : vague A commitée (maquette 28b7ae5c) ; règles a38cd995.

- WBd-C1 `images-module-1d/images-module-24-E24.6-a-faire-changement-de-prix.html` (page vivante)
- WBd-C2 `images-module-1d/images-module-24-E24.9-conditions-changent-prix.html` (page vivante)
- WBd-C3 `images-module-24/EM24.1-email-votre-facture-carte.html` (page vivante)
- WBd-C4 `images-module-24/EM24.1-email-votre-facture-prelevement.html` (page vivante)
- WBd-C5 `images-module-24/EM24.11-email-le-prix-change.html` (page vivante)
- WBd-C6 `images-module-24/EM24.15-email-formule-ou-options-changees.html` (page vivante)
- WBd-C7 `images-module-24/EM24.16-email-annee-qui-se-renouvelle.html` (page vivante)
- WBd-C8 `images-module-24/EM24.2-email-paiement-refuse.html` (page vivante)
- WBd-C9 `images-module-24/EM24.3-email-facture-en-retard.html` (page vivante)
- WBd-C10 `images-module-24/EM24.4-email-rappel-facture-carte.html` (page vivante)
- WBd-C11 `images-module-24/EM24.4-email-rappel-facture.html` (page vivante)
- WBd-C12 `images-module-24/EM24.5-email-mise-en-demeure-resolution.html` (page vivante)
- WBd-C13 `images-module-24/EM24.5-email-mise-en-demeure.html` (page vivante)
- WBd-C14 `images-module-24/EM24.6-email-societe-suspendue-pour-impaye.html` (page vivante)
- WBd-C15 `images-module-24/EM24.7-email-societe-de-nouveau-active.html` (page vivante)
- WBd-C16 `images-module-24/N24.8-changement-de-prix.html` (page vivante)
- WBd-C17 `images-module-24/EM24.13-email-nombre-de-factures-proche.html` (page vivante)
- WBd-C18 `images-module-24/EM24.14-email-premiere-facture-au-dela.html` (page vivante)
- EM-C1 `images-module-24/EM24.17-email-place-des-documents-a-80.html` (écran nouveau : E-mail : place des documents déposés à 80 %)
- EM-C2 `images-module-24/EM24.18-email-place-des-documents-pleine.html` (écran nouveau : E-mail : place des documents déposés pleine)
- Variantes figées, qui ne se touchent pas : `images-module-24/E24.6-a-faire-changement-de-prix.html`, `images-module-24/E24.9-conditions-changent-prix.html`.

### WBe

États de la société (suspension, résiliation, réactivation, révocation) et index du module 24. Se dessine après : WBa, WBb, WBc et WBd (l’index du module 24 montre leurs pages).

- WBe-C1 `images-module-1b/N1.1-etablissements-indiquer-comme-principal.html` (page vivante)
- WBe-C2 `images-module-1b/N1.3-ne-plus-indiquer-etablissement-comme-principal-c.html` (page vivante)
- WBe-C3 `images-module-1d/images-module-24-E24.2-societe-suspendue-pour-impaye-administrateur.html` (page vivante)
- WBe-C4 `images-module-1c/images-module-24-E24.2-societe-suspendue-pour-impaye-administrateur.html` (variante à corriger)
- WBe-C5 `images-module-1d/images-module-24-E24.2-societe-suspendue-pour-impaye-proprietaire.html` (page vivante)
- WBe-C6 `images-module-1d/images-module-24-E24.3-societe-resiliee-factures-et-reactivation.html` (page vivante)
- WBe-C7 `images-module-1d/images-module-24-E24.5-etablissements-compte-ce-mois.html` (page vivante)
- WBe-C8 `images-module-1d/images-module-25-E25.3-societe-revoquee.html` (page vivante)
- WBe-C9 `images-module-1d/images-module-26-E26.6-journal-d-audit-heure-repetee.html` (page vivante)
- WBe-C10 `images-module-24/N24.4-resilier-a-l-annee.html` (page vivante)
- WBe-C11 `images-module-24/N24.4-resilier-date-future.html` (page vivante)
- WBe-C12 `images-module-24/N24.4-resilier-fenetre.html` (page vivante)
- WBe-C13 `images-module-24/N24.4-resilier-refus-code.html` (page vivante)
- WBe-C14 `images-module-24/N24.4-resilier-refus-nom.html` (page vivante)
- WBe-C15 `images-module-24/N24.4-resilier-refus-poste-reconnu.html` (page vivante)
- WBe-C16 `images-module-24/N24.5-liste-etablissements-maison-ferrand-avec-nouvel.html` (page vivante)
- WBe-C17 `images-module-24/N24.5-reactiver-fenetre.html` (page vivante)
- WBe-C18 `images-module-24/N24.5-reactiver-refus-societe-effacee.html` (page vivante)
- WBe-C19 `images-module-24/N24.5-reactiver-refus-societe-revoquee.html` (page vivante)
- WBe-C20 `images-module-24/index.html` (index)
- Variantes figées, qui ne se touchent pas : `images-module-24/E24.2-societe-suspendue-pour-impaye-administrateur.html`, `images-module-24/E24.2-societe-suspendue-pour-impaye-proprietaire.html`, `images-module-24/E24.3-societe-resiliee-factures-et-reactivation.html`, `images-module-24/E24.5-etablissements-compte-ce-mois.html`, `images-module-25/E25.3-societe-revoquee.html`, `images-module-26/E26.6-journal-d-audit-heure-repetee.html`.

### WBf

« Paiement en ligne » de l'établissement : la commission dite, la case de la connexion, « Caisse » en tête de « Ventes ». Se dessine après : vague A commitée (maquette 28b7ae5c) ; règles a38cd995.

- WBf-C1 `images-module-1d/images-module-23-N23.1-compte-a-reconnecter.html` (page vivante)
- WBf-C2 `images-module-23/N23.1-compte-a-reconnecter.html` (variante à corriger)
- WBf-C3 `images-module-1d/images-module-23-N23.1-compte-branche.html` (page vivante)
- WBf-C4 `images-module-23/N23.1-compte-branche.html` (variante à corriger)
- WBf-C5 `images-module-1d/images-module-23-N23.1-compte-coupe-d-office.html` (page vivante)
- WBf-C6 `images-module-23/N23.1-compte-coupe-d-office.html` (variante à corriger)
- WBf-C7 `images-module-1d/images-module-23-N23.1-compte-coupe.html` (page vivante)
- WBf-C8 `images-module-23/N23.1-compte-coupe.html` (variante à corriger)
- WBf-C9 `images-module-1d/images-module-23-N23.1-compte-en-attente-de-verification.html` (page vivante)
- WBf-C10 `images-module-23/N23.1-compte-en-attente-de-verification.html` (variante à corriger)
- WBf-C11 `images-module-1d/images-module-23-N23.1-compte-en-erreur.html` (page vivante)
- WBf-C12 `images-module-23/N23.1-compte-en-erreur.html` (variante à corriger)
- WBf-C13 `images-module-1d/images-module-23-N23.1-compte-non-branche.html` (page vivante)
- WBf-C14 `images-module-23/N23.1-compte-non-branche.html` (variante à corriger)
- WBf-C15 `images-module-1d/images-module-23-N23.1-compte-poste-reconnu.html` (page vivante)
- WBf-C16 `images-module-23/N23.1-compte-poste-reconnu.html` (variante à corriger)
- WBf-C17 `images-module-1d/images-module-23-N23.1-compte-societe-suspendue.html` (page vivante)
- WBf-C18 `images-module-23/N23.1-compte-societe-suspendue.html` (variante à corriger)
- WBf-C19 `images-module-1d/images-module-23-N23.1-versements.html` (page vivante)
- WBf-C20 `images-module-23/N23.1-versements.html` (variante à corriger)
- WBf-C21 `images-module-1d/images-module-23-N23.2-notifications-vide.html` (page vivante)
- WBf-C22 `images-module-23/N23.2-notifications-vide.html` (variante à corriger)
- WBf-C23 `images-module-1d/images-module-23-N23.2-notifications.html` (page vivante)
- WBf-C24 `images-module-23/N23.2-notifications.html` (variante à corriger)
- WBf-C25 `images-module-1d/images-module-23-N23.6-fenetre-brancher-le-compte.html` (page vivante)
- WBf-C26 `images-module-23/N23.6-fenetre-brancher-le-compte.html` (variante à corriger)
- WBf-C27 `images-module-1d/images-module-23-N23.6-fenetre-brancher-titulaire-refuse.html` (page vivante)
- WBf-C28 `images-module-23/N23.6-fenetre-brancher-titulaire-refuse.html` (variante à corriger)
- WBf-C29 `images-module-1d/images-module-23-N23.6-fenetre-changer-le-secret.html` (page vivante)
- WBf-C30 `images-module-23/N23.6-fenetre-changer-le-secret.html` (variante à corriger)
- WBf-C31 `images-module-1d/images-module-23-N23.6-fenetre-couper-le-compte.html` (page vivante)
- WBf-C32 `images-module-23/N23.6-fenetre-couper-le-compte.html` (variante à corriger)
- WBf-C33 `images-module-1d/images-module-23-N23.6-fenetre-double-authentification.html` (page vivante)
- WBf-C34 `images-module-23/N23.6-fenetre-double-authentification.html` (variante à corriger)
- WBf-C35 `images-module-23/N23.1-compte-debranche.html` (page vivante)
- WBf-C36 `images-module-23/N23.1-compte-vue-du-responsable.html` (page vivante)
- WBf-C37 `images-module-23/N23.9-paiement-en-ligne-compte-de-la-societe.html` (page vivante)
- WBf-C38 `images-module-23/index.html` (index)
- W30-PEL-SANS-TVA `images-module-23/N23.1-compte-branche-cayenne.html` (écran nouveau : « Paiement en ligne » d'un établissement sans TVA (Cayenne))
- W30-PEL-ZERO `images-module-23/N23.1-compte-branche-sans-commission.html` (écran nouveau : « Paiement en ligne » sans commission (forfait propre à 0 €))
- W30-CASE-COCHEE `images-module-23/N23.6-fenetre-brancher-case-cochee.html` (écran nouveau : Connexion du compte Stripe : case cochée)

### WBg

Compte Stripe de la société, page « Intégrations » et versements de Stripe : la commission retenue par Stripe. Se dessine après : vague A commitée (maquette 28b7ae5c) ; règles a38cd995.

- WBg-C1 `images-module-1c/images-module-23-N23.5-integrations-administrateur.html` (page vivante)
- WBg-C2 `images-module-23/N23.5-integrations-administrateur.html` (variante à corriger)
- WBg-C3 `images-module-1d/images-module-23-E23.7-affecter-versement-du-prestataire-attente.html` (page vivante)
- WBg-C4 `images-module-1d/images-module-23-E23.7-affecter-versement-du-prestataire-charge.html` (page vivante)
- WBg-C5 `images-module-1d/images-module-23-E23.7-affecter-versement-du-prestataire-choix.html` (page vivante)
- WBg-C6 `images-module-1d/images-module-23-E23.7-banque-versements-du-prestataire.html` (page vivante)
- WBg-C7 `images-module-23/N23.10-banque-versement-du-compte-de-la-societe.html` (page vivante)
- WBg-C8 `images-module-23/N23.11-compte-stripe-refuse.html` (page vivante)
- WBg-C9 `images-module-23/N23.11-confirmer-le-compte-stripe-nom-different.html` (page vivante)
- WBg-C10 `images-module-23/N23.11-confirmer-le-compte-stripe.html` (page vivante)
- WBg-C11 `images-module-23/N23.11-connexion-n-a-pas-abouti.html` (page vivante)
- WBg-C12 `images-module-23/N23.12-compte-d-un-etablissement.html` (page vivante)
- WBg-C13 `images-module-23/N23.12-fenetre-couper-compte-compte-propre-etablissemen-apres.html` (page vivante)
- WBg-C14 `images-module-23/N23.12-fenetre-couper-compte-compte-propre-etablissemen.html` (page vivante)
- WBg-C15 `images-module-23/N23.5-integrations-proprietaire.html` (page vivante)
- WBg-C16 `images-module-23/N23.7-banque-societe-apres-affectation-versement-strip.html` (page vivante)
- WBg-C17 `images-module-23/N23.8-compte-de-la-societe-branche.html` (page vivante)
- WBg-C18 `images-module-23/N23.8-compte-de-la-societe-non-branche.html` (page vivante)
- WBg-C19 `images-module-23/N23.8-compte-de-la-societe-poste-reconnu.html` (page vivante)
- WBg-C20 `images-module-23/N23.8-compte-stripe-propre-creteil-soleil-etat-coupe-m.html` (page vivante)
- WBg-C21 `images-module-23/N23.8-compte-stripe-societe-etat-coupe-page-n23-8-apre.html` (page vivante)
- WBg-C22 `images-module-23/N23.8-fenetre-brancher-le-compte-de-la-societe.html` (page vivante)
- WBg-C23 `images-module-23/N23.8-fenetre-couper-le-compte-de-la-societe.html` (page vivante)
- WBg-C24 `images-module-23/N23.8-fenetre-double-authentification.html` (page vivante)
- Variantes figées, qui ne se touchent pas : `images-module-23/E23.7-affecter-versement-du-prestataire-attente.html`, `images-module-23/E23.7-affecter-versement-du-prestataire-charge.html`, `images-module-23/E23.7-affecter-versement-du-prestataire-choix.html`, `images-module-23/E23.7-banque-versements-du-prestataire.html`.

### WBh

Espace de l'éditeur : « Factures de PILIQI », onglet « Commissions », « À traiter », forfait propre, statistiques. Se dessine après : vague A commitée (maquette 28b7ae5c) ; règles a38cd995.

- WBh-C1 `images-module-25/N25.16-avoir-de-piliqi.html` (page vivante)
- WBh-C2 `images-module-25/N25.16-facture-de-piliqi.html` (page vivante)
- WBh-C3 `images-module-25/N25.16-virement-recu.html` (page vivante)
- WBh-C4 `images-module-25/N25.16-vue-du-mois.html` (page vivante)
- WBh-C5 `images-module-25/N25.18-statistiques-jour.html` (page vivante)
- WBh-C6 `images-module-25/N25.21-ecrire-formule-propre.html` (page vivante)
- WBh-C7 `images-module-25/N25.21-fiche-abonnement-formule-propre-en-vigueur.html` (page vivante)
- WBh-C8 `images-module-25/N25.21-fiche-abonnement-sans-formule-propre.html` (page vivante)
- WBh-C9 `images-module-25/N25.21-geste-formule-propre-en-attente.html` (page vivante)
- WBh-C10 `images-module-25/N25.21-geste-formule-propre-refus-meme-operateur.html` (page vivante)
- WBh-C11 `images-module-25/N25.4-fiche-societe-validee-abonnement.html` (page vivante)
- WBh-C12 `images-module-25/index.html` (index)
- W30-COMMISSIONS-TOTAUX `images-module-25/N25.16-commissions-totaux-du-mois.html` (écran nouveau : Onglet « Commissions » : totaux de chaque mois)
- W30-COMMISSIONS-LISTE `images-module-25/N25.16-commissions-liste-du-mois.html` (écran nouveau : Onglet « Commissions » : liste d'un mois, par page)
- W30-COMMISSIONS-REFUS `images-module-25/N25.16-commissions-refus-approbation.html` (écran nouveau : Onglet « Commissions » refusé à un compte limité à l'approbation)
- W30-A-TRAITER `images-module-25/N25.7-a-traiter-commissions.html` (écran nouveau : « À traiter » : entrées de la commission et « Marquer traitée »)
- W30-AVOIR-A-DEUX `images-module-25/N25.16-avoir-d-une-commission-remboursee.html` (écran nouveau : Avoir d'une commission remboursée, par deux opérateurs)

### WBi

Les fonctions ailleurs dans PILIQI (achats, lien de paiement, guichet unique, régime micro, e-reporting par journée), pages d'une fonction non prise et place pleine. Se dessine après : WBc (les écrans nouveaux C24, W30-PLACE-COMPTABLE et W30-FIN-STOCKAGE partent de la page E24.6-a-faire-retard-et-suspension, que WBc corrige).

- WBi-C1 `images-module-05/index.html` (index)
- WBi-C2 `images-module-06/N6.11-ecran-page-retiree-sp16-aide-enregistrer-paiemen.html` (page vivante)
- WBi-C3 `images-module-07/N7.15-guichet-unique-oss.html` (page vivante)
- WBi-C4 `images-module-11/N11.1-tenue-sortie-du-micro.html` (page vivante)
- WBi-C5 `images-module-11/N11.14-bilan-d-ouverture-apres-le-micro.html` (page vivante)
- WBi-C6 `images-module-11/N11.15-a-faire-passage-au-reel-formule.html` (page vivante)
- WBi-C7 `images-module-11/N11.15-faire-r-lemoine-sans-rappel-formules-passage-ree.html` (page vivante)
- WBi-C8 `images-module-11/index.html` (index)
- WBi-C9 `images-module-1d/images-module-05-E5.4-liste-achats-lecture-seule.html` (page vivante)
- WBi-C10 `images-module-1d/images-module-05-E5.4-liste-achats-vide.html` (page vivante)
- WBi-C11 `images-module-1d/images-module-05-E5.4-liste-achats.html` (page vivante)
- WBi-C12 `images-module-1d/images-module-05-E5.9-prix-de-vente-lecture-seule.html` (page vivante)
- WBi-C13 `images-module-1d/images-module-05-E5.9-prix-de-vente.html` (page vivante)
- WBi-C14 `images-module-1d/images-module-06-E6.11-paiement-en-ligne-choisi.html` (page vivante)
- WBi-C15 `images-module-1d/images-module-06-E6.11-paiement-en-ligne-sans-compte-stripe.html` (page vivante)
- WBi-C16 `images-module-1d/images-module-07-E7.9-tva-de-la-societe-guichet-unique.html` (page vivante)
- WBi-C17 `images-module-1d/images-module-2b-N10-politique-de-confidentialite.html` (page vivante)
- WBi-C18 `images-module-09/N9.6-e-reporting-attente-de-la-cloture.html` (page vivante)
- WBi-C19 `images-module-09/index.html` (index)
- C08 `images-module-1d/images-module-24-C08-fonction-non-prise-proprietaire.html` (écran nouveau : Page d'une fonction non prise, propriétaire)
- C08b `images-module-1d/images-module-24-C08b-fonction-non-prise-autre-compte.html` (écran nouveau : La même, autre compte)
- C10 `images-module-1d/images-module-24-C10-devis-sans-devis-en-ligne.html` (écran nouveau : Fiche d'un devis sans « Devis en ligne »)
- C11 `images-module-1d/images-module-24-C11-societe-au-forfait-seul.html` (écran nouveau : Menu et tableau de bord de la société au forfait seul)
- C11b `images-module-1d/images-module-24-C11b-etablissement-au-forfait-seul.html` (écran nouveau : Menu d'un établissement au forfait seul)
- C12 `images-module-1d/images-module-24-C12-autorisations-hors-abonnement.html` (écran nouveau : Autorisations d'une fonction non prise)
- C20 `images-module-1d/images-module-24-C20-charges-apres-retrait.html` (écran nouveau : « Charges » en lecture seule après son retrait)
- C21 `images-module-1d/images-module-24-C21-tva-apres-retrait.html` (écran nouveau : CA3 notées lisibles après le retrait de « TVA en temps réel »)
- C22 `images-module-1d/images-module-24-C22-comptabilite-apres-retrait.html` (écran nouveau : « Comptabilité » en lecture seule après son retrait)
- C23 `images-module-1d/images-module-24-C23-depot-refuse-place-pleine.html` (écran nouveau : Dépôt d'une pièce refusé, place pleine, dans le panneau d'un établissement)
- C23b `images-module-1d/images-module-24-C23b-depot-refuse-place-pleine-espace-de-la-societe.html` (écran nouveau : Dépôt d'une pièce refusé, place pleine, dans l'espace de la société)
- C24 `images-module-1d/images-module-24-C24-a-faire-place-a-80.html` (écran nouveau : « À faire » : place des documents à 80 %)
- W30-PLACE-COMPTABLE `images-module-1d/images-module-24-W30-alerte-place-pleine-envoi-du-comptable.html` (écran nouveau : Alerte : place pleine née d'un envoi du comptable)
- W30-FIN-STOCKAGE `images-module-1d/images-module-24-W30-alerte-fin-de-stockage.html` (écran nouveau : Alerte : « Stockage » a pris fin, place au-delà de la place comprise)
- C25 `images-module-1d/images-module-24-C25-tresorerie-sans-tva.html` (écran nouveau : « Trésorerie » sans « TVA en temps réel »)
- C27 `images-module-1d/images-module-24-C27-charge-en-attente-de-sa-piece.html` (écran nouveau : Charge en attente de sa pièce, place pleine)
- `images-module-05/N5.13-proposer-depuis-le-stock-bas-formule-legere.html` (page à retirer par le coordinateur)
- Variantes figées, qui ne se touchent pas : `images-module-05/E5.4-liste-achats-lecture-seule.html`, `images-module-05/E5.4-liste-achats-vide.html`, `images-module-05/E5.4-liste-achats.html`, `images-module-05/E5.9-prix-de-vente-lecture-seule.html`, `images-module-05/E5.9-prix-de-vente.html`, `images-module-2b/N10-politique-de-confidentialite.html`.

### WBj

Site public : les fonctions, la commission, plus de « moi-même ici », citation morte de la bande. Se dessine après : WBa (l’accueil SP1 montre l’image de la page « Abonnement »).

- WBj-C1 `site-public/SP1-accueil.html` (page vivante)
- WBj-C2 `site-public/SP10-aide-et-contact.html` (page vivante)
- WBj-C3 `site-public/SP13-avec-votre-comptable.html` (page vivante)
- WBj-C4 `site-public/SP16-aide-enregistrer-un-paiement-recu.html` (page vivante)
- WBj-C5 `site-public/SP2-ce-que-fait-piliqi.html` (page vivante)
- WBj-C6 `site-public/SP9-commencer.html` (page vivante)
- WBj-C7 `site-public/SP3-facture-electronique.html` (page vivante)
- WBj-C8 `site-public/SP4-caisse-securisee.html` (page vivante)
- WBj-C9 `site-public/SP5-pour-votre-activite.html` (page vivante)
- WBj-C10 `site-public/SP7-securite-et-donnees.html` (page vivante)
- WBj-C11 `site-public/SP11-demonstration.html` (page vivante)
- WBj-C12 `site-public/SP12-etat-du-service.html` (page vivante)

## Pages qui sortent de la vague B (questions.md Q41)

- `images-module-1d/images-module-06-E6.11-paiement-en-ligne-envoyer-par-e-mail.html` : la fenêtre du lien, son envoi et la fiche payée ne montrent jamais la commission (commission-paiement-en-ligne.md l. 28) ; aucun autre changement ne la touche.
- `images-module-1d/images-module-06-E6.11-paiement-en-ligne-lien-et-qr-code.html` : la fenêtre du lien, son envoi et la fiche payée ne montrent jamais la commission (commission-paiement-en-ligne.md l. 28) ; aucun autre changement ne la touche.
- `images-module-1d/images-module-06-E6.11-paiement-en-ligne-paye.html` : la fenêtre du lien, son envoi et la fiche payée ne montrent jamais la commission (commission-paiement-en-ligne.md l. 28) ; aucun autre changement ne la touche.
- `images-module-1d/images-module-23-E23.1-fiche-facture-contestation.html` : la commission reste due sur un paiement remboursé ou contesté, sans avoir (commission-paiement-en-ligne.md l. 26) ; aucune page d'un établissement ne la montre hors « Paiement en ligne » (commission-paiement-en-ligne.md l. 28) : la ligne conditionnelle du relevé W30 tombe.
- `images-module-1d/images-module-23-E23.1-fiche-facture-fenetre-lien-cree.html` : la fenêtre du lien et l'e-mail du lien ne montrent jamais la commission (commission-paiement-en-ligne.md l. 28) ; aucun autre changement ne la touche.
- `images-module-1d/images-module-23-E23.1-fiche-facture-fenetre-nouveau-lien.html` : la fenêtre du lien et l'e-mail du lien ne montrent jamais la commission (commission-paiement-en-ligne.md l. 28) ; aucun autre changement ne la touche.
- `images-module-1d/images-module-23-E23.1-fiche-facture-remboursement-a-noter.html` : la commission reste due sur un paiement remboursé ou contesté, sans avoir (commission-paiement-en-ligne.md l. 26) ; aucune page d'un établissement ne la montre hors « Paiement en ligne » (commission-paiement-en-ligne.md l. 28) : la ligne conditionnelle du relevé W30 tombe.
- `images-module-1d/images-module-23-E23.3-facture-envoyer-par-e-mail-lien.html` : la fenêtre du lien et l'e-mail du lien ne montrent jamais la commission (commission-paiement-en-ligne.md l. 28) ; aucun autre changement ne la touche.
- `images-module-1d/images-module-23-E23.3-facture-relancer-lien.html` : la fenêtre du lien et l'e-mail du lien ne montrent jamais la commission (commission-paiement-en-ligne.md l. 28) ; aucun autre changement ne la touche.
- `images-module-1d/images-module-23-E23.8-rembourser-paiement-en-ligne.html` : la commission reste due sur un paiement remboursé ou contesté, sans avoir (commission-paiement-en-ligne.md l. 26) ; aucune page d'un établissement ne la montre hors « Paiement en ligne » (commission-paiement-en-ligne.md l. 28) : la ligne conditionnelle du relevé W30 tombe.
- `images-module-1d/images-module-23-E23.8-rembourser-prerempli-depuis-la-facture.html` : la commission reste due sur un paiement remboursé ou contesté, sans avoir (commission-paiement-en-ligne.md l. 26) ; aucune page d'un établissement ne la montre hors « Paiement en ligne » (commission-paiement-en-ligne.md l. 28) : la ligne conditionnelle du relevé W30 tombe.
- `images-module-23/EM23.1-email-paiement-en-ligne-conteste.html` : la commission reste due sur un paiement remboursé ou contesté, sans avoir (commission-paiement-en-ligne.md l. 26) ; aucune page d'un établissement ne la montre hors « Paiement en ligne » (commission-paiement-en-ligne.md l. 28) : la ligne conditionnelle du relevé W30 tombe.
- `images-module-23/N23.13-contre-passer-un-paiement-en-ligne-fenetre.html` : la commission reste due sur un paiement remboursé ou contesté, sans avoir (commission-paiement-en-ligne.md l. 26) ; aucune page d'un établissement ne la montre hors « Paiement en ligne » (commission-paiement-en-ligne.md l. 28) : la ligne conditionnelle du relevé W30 tombe.
- `images-module-24/N24.9-enregistrement-en-cours.html` : page de retour de l'encaissement, qui ne montre ni montant ni formule ni fonction (le paiement ne s'enregistre qu'à la notification signée, abonnements.md l. 61) : la consigne de la carte (« le montant de 270,00 € devient le reste dû ») ne la touche pas ; seule N24.9-paiement-en-cours-de-confirmation montre ce montant (questions.md Q41).
- `images-module-24/N24.9-moyen-enregistre.html` : page de retour de l'encaissement, qui ne montre ni montant ni formule ni fonction (le paiement ne s'enregistre qu'à la notification signée, abonnements.md l. 61) : la consigne de la carte (« le montant de 270,00 € devient le reste dû ») ne la touche pas ; seule N24.9-paiement-en-cours-de-confirmation montre ce montant (questions.md Q41).
- `images-module-24/N24.9-moyen-refuse.html` : page de retour de l'encaissement, qui ne montre ni montant ni formule ni fonction (le paiement ne s'enregistre qu'à la notification signée, abonnements.md l. 61) : la consigne de la carte (« le montant de 270,00 € devient le reste dû ») ne la touche pas ; seule N24.9-paiement-en-cours-de-confirmation montre ce montant (questions.md Q41).
- `images-module-24/N24.9-rien-enregistre.html` : page de retour de l'encaissement, qui ne montre ni montant ni formule ni fonction (le paiement ne s'enregistre qu'à la notification signée, abonnements.md l. 61) : la consigne de la carte (« le montant de 270,00 € devient le reste dû ») ne la touche pas ; seule N24.9-paiement-en-cours-de-confirmation montre ce montant (questions.md Q41).
- `images-module-25/N25.2-tableau-de-bord-administrateur.html` : aucune règle ne met les commissions au tableau de bord de l'éditeur : elles se lisent à l'onglet « Commissions » (commission-paiement-en-ligne.md l. 32) ; la ligne conditionnelle du relevé W30 tombe.

## Ce qui reste pour la vague C (après le commit des règles de W30 lot 2)

Chaque page s'y dessine une seule fois, avec ses changements de la vague B (questions.md Q44) : forfait et fonctions au lieu des formules, « 1 compte en plus de celui du propriétaire », bulle de « Paiement par lien » au texte de la règle, « Caisse » en tête de « Ventes » pour un propriétaire, plus de « moi-même ici », citations mortes corrigées.

`recouvrements.tsv` range 169 pages vivantes en vague C, avec 36 variantes à corriger (W30-lot2 140, W28 31, carte 30, W29 12, W30-lot1 11, W27i 7 ; une page peut venir de plusieurs lots) ; celles que touchent la carte ou W30 lot 1 y prennent leurs changements de la vague B.

Le balayage de toute la maquette (`vague-b-outils/scan-vague-b.json`) trouve encore une marque de la vague B sur ces pages de vague C, hors des lots :

- `images-module-1d/images-module-24-N24.1-abonnement-cabinet-espace-du-cabinet.html` (C) : ancienne formule : « Abonnement Factures de PILIQI Votre abonnement Formule Étendue · chaque mois · tout de l'Essentielle, plus la  » ; « 3 comptes » : « 66,00 € HT par mois : l'Étendue, 45,00 € HT, avec 3 comptes et 20 factures compris ; vos options : 3 comptes e ».
- `images-module-1d/images-module-24-N24.1-abonnement-cabinet.html` (C) : ancienne formule : « Abonnement Factures de PILIQI Votre abonnement Formule Étendue · chaque mois · tout de l'Essentielle, plus la  » ; « 3 comptes » : « : l'Étendue, 45,00 € HT, avec 1 établissement, 3 comptes et 20 factures compris ; vos options : 1 établissemen ».
- `images-module-1d/images-module-24-R24.1-inviter-sur-piliqi-qui-paie.html` (C) : ancienne formule : « société ; le lien avec votre cabinet est dans la formule Complète, que PILIQI lui propose d'office. Établissem ».
- `images-module-24/N24.1-abonnement-cabinet-espace-du-cabinet.html` (C (variante)) : ancienne formule : « Abonnement Factures de PILIQI Votre abonnement Formule Étendue · chaque mois · tout de l'Essentielle, plus la  » ; « 3 comptes » : « 66,00 € HT par mois : l'Étendue, 45,00 € HT, avec 3 comptes et 20 factures compris ; vos options : 3 comptes e ».
- `images-module-24/N24.1-abonnement-cabinet.html` (C (variante)) : ancienne formule : « Abonnement Factures de PILIQI Votre abonnement Formule Étendue · chaque mois · tout de l'Essentielle, plus la  » ; « 3 comptes » : « : l'Étendue, 45,00 € HT, avec 1 établissement, 3 comptes et 20 factures compris ; vos options : 1 établissemen ».
- `images-module-24/N24.1-retrait-invitation-envoyee-cabinet-confirmation-apres.html` (C) : ancienne formule : « société ; le lien avec votre cabinet est dans la formule Complète, que PILIQI lui propose d'office. Garage Dub ».
- `images-module-24/N24.1-retrait-invitation-envoyee-cabinet-confirmation.html` (C) : ancienne formule : « société ; le lien avec votre cabinet est dans la formule Complète, que PILIQI lui propose d'office. SARL Boula ».
- `images-module-24/N24.14-dossiers-invitation-en-attente.html` (C) : ancienne formule : « société ; le lien avec votre cabinet est dans la formule Complète, que PILIQI lui propose d'office. SARL Boula ».
- `images-module-24/R24.1-dossiers-invitations-envoyees-qui-paie.html` (C) : ancienne formule : « société ; le lien avec votre cabinet est dans la formule Complète, que PILIQI lui propose d'office. SARL Boula ».
- `images-module-24/R24.1-inviter-sur-piliqi-qui-paie.html` (C (variante)) : ancienne formule : « société ; le lien avec votre cabinet est dans la formule Complète, que PILIQI lui propose d'office. Établissem ».
- `images-module-13/N13.5-invitation-du-cabinet.html` (C) : ancienne formule : « Déjà inscrit ? Se connecter 1 Votre compte et votre formule 2 Votre abonnement commence Étape 1 sur 2 Votre co » ; « 3 comptes » : « et signature en ligne. Étendue 45 € HT 3 comptes compris. Ajoute la TVA en temps réel, les charges, les chiffr ».
- `images-module-1d/REF-13-menu-proprietaire-panneau-du-cabinet.html` (C) : « moi-même ici » : « Ventes », parce que Claire D. a coché « Je vends moi-même ici » dans cet établissement ; du groupe « Achats », ».
- `images-module-1d/images-module-09-exemples-X9.4-facture-recue-honoraires.html` (C) : menu du propriétaire sans « Caisse » en tête de « Ventes ».
- `images-module-1d/images-module-24-E24.9-conditions-generales-abonnement.html` (C) : ancienne formule : « de l'article 28, § 3, du RGPD] . L'abonnement 1. Les formules et leur prix. Votre société choisit l'une des qu ».
- `images-module-24/N24.9-apercu-pdf-version-conditions-generales.html` (C) : ancienne formule : « de l'article 28, § 3, du RGPD] . L'abonnement 1. Les formules et leur prix. Votre société choisit l'une des qu ».
- `images-module-26/N26.1-panneau-etablissement-cabinet-ou-il-facture-ses.html` (C) : menu du propriétaire sans « Caisse » en tête de « Ventes ».
- `images-module-2b/N24.9-apercu-pdf-conditions-generales-version-03-12-20.html` (C) : ancienne formule : « et les administrateurs. Le prix de la formule Complète passe à 84,00 € HT par mois le 01/04/2028 ; vos options ».
- `images-module-2b/N24.9-apercu-pdf-version-acceptee-conditions-generales.html` (C) : ancienne formule : « et les administrateurs. Le prix de la formule Complète passe à 84,00 € HT par mois le 01/04/2028 ; vos options ».
- `site-public/SP8-abonnements.html` (C) : ancienne formule : « Il vous en faut plus ? Cochez vos options sous les formules : des établissements, des comptes, des factures. C » ; « 3 comptes » : « Sans paiement de vos factures par un lien 3 comptes compris Étendue 45 € HT par mois pour votre société Votre  ».
- `images-module-09-exemples/X9.4-facture-recue-honoraires.html` (C (variante)) : menu du propriétaire sans « Caisse » en tête de « Ventes ».
- C14, C16 : vague C : vus par la société invitée sur la page de l'invitation du cabinet (C14) et par le cabinet (C16).
- page « Abonnement » du cabinet, phrase de la place de l'invitation : vague C (cabinet) : la phrase « Les documents que [Cabinet] déposera chez vous compteront dans la place de vos documents ; ses dépôts ne sont jamais refusés. » (place-des-documents.md l. 22) va sur la page de l'invitation elle-même, images-module-13/N13.5-invitation-du-cabinet.html, écran C14, où la personne choisit ses fonctions (cabinets.md l. 52) ; jamais sur « Votre abonnement commence » (WBb-C20, WBb-C21) (questions.md Q71).
- `images-module-1d/images-module-17-N17.10-noter-un-depot-fenetre-expert-comptable-declare.html` (C) : menu de l'expert-comptable déclaré qui allume « TVA » au lieu de « Impôts et taxes » (sa page de fond, N17.10-impots-et-taxes-expert-comptable-declare, allume « Impôts et taxes ») ; à corriger au dessin de la vague C (questions.md Q44).
- SP6 (page publique des cabinets) et SP8 (page publique des abonnements, avec la bulle de « Paiement par lien ») citent dans leur bande « developpement.md l. 35 », ligne vide au commit a38cd995 (la règle est à la l. 36) ; elles sont de vague C (W28, cabinets) et se corrigent là, avec leurs changements de la vague B (Q44).

21 pages de vague C hors des lots portent encore une marque ; les pages qu'un autre lot retire (W28, W30 lot 2) ne se redessinent pas (questions.md Q6) ; la page de l'API refusée (N22.2) ne se redessine dans aucune vague (Q2). Le détail, avec les faux positifs, est dans `vague-b-ecarts.md`.

## Décisions de Claude (questions.md)

- Q35. Découpage de la vague B en lots et ordre du dessin (décision de Claude, option recommandée).
- Q36. Données de la carte corrigées avant d'entrer dans les lots (décision de Claude, option recommandée).
- Q37. Logistique Rivage : commission à 0 € par son forfait propre (décision de Claude, option recommandée).
- Q38. Texte de la bulle de « Paiement par lien » (décision de Claude, option recommandée).
- Q39. Données fixes des commissions de novembre 2027 (décision de Claude, option recommandée).
- Q40. Données fixes de la place des documents déposés (décision de Claude, option recommandée).
- Q41. Pages qui sortent de la vague B et page retirée (décision de Claude, option recommandée).
- Q42. Pages ajoutées à la vague B (décision de Claude, option recommandée).
- Q43. Écrans nouveaux de la vague B et écrans de la carte non dessinés (décision de Claude, option recommandée).
- Q44. Ce que la vague B laisse à la vague C (décision de Claude, option recommandée).
- Q45. « 1 compte en plus de celui du propriétaire » et « 5,00 € de moins » (décision de Claude, option recommandée).
- Q46. Empreintes « avant dessin » de la porte de la vague B (décision de Claude, option recommandée).
- Q47. E-mails de la place des documents déposés (décision de Claude, option recommandée).
- Q48. Index du module 23 et vignettes des écrans nouveaux (décision de Claude, option recommandée).
- Q49. Dessin à la main et états des écrans nouveaux (décision de Claude, option recommandée).
- Q50. L'index du module 05 ôte le lien de la page retirée en se dessinant (décision de Claude, option recommandée).
- Q51. WBi se dessine après WBc ; aucun ancien nom de formule sur un écran nouveau (décision de Claude, option recommandée).
- Q52. Tout l'ancien vocabulaire des formules quitte les pages de la vague B (décision de Claude, option recommandée).
- Q53. Logistique Rivage : 9 comptes, dont 1 compris ; Boulangerie des Quais à l'acceptation de l'invitation (décision de Claude, option recommandée).
- Q54. Place des documents déposés de Hôtel des Tilleuls et d'Atelier Morel (décision de Claude, option recommandée).
- Q55. Vue du mois de « Factures de PILIQI » de l'éditeur : seulement des cas (décision de Claude, option recommandée).
- Q56. Versements de Stripe : frais de Stripe et commission de PILIQI (décision de Claude, option recommandée).
- Q57. Confirmation du retrait de « Votre comptable » (décision de Claude, option recommandée).
- Q58. Retrait et fin de « Stockage » au-delà de la place comprise (décision de Claude, option recommandée).
- Q59. Identifiants C23 et C24 de la vague B (décision de Claude, option recommandée).
- Q60. Citations mortes des bandes (décision de Claude, option recommandée).
- Q61. Fiche de l'abonnement d'une société vue par l'éditeur (décision de Claude, option recommandée).
- Q62. Comptes de Hôtel des Tilleuls, Brasserie du Quai et Boulangerie des Quais (décision de Claude, option recommandée).
- Q63. Résilier à l'année : date de fin choisie (décision de Claude, option recommandée).
- Q64. Statistiques de l'éditeur : place de toutes les sociétés et commissions du mois (décision de Claude, option recommandée).
- Q65. Hôtel des Tilleuls : factures comptées sur l'année payée (décision de Claude, option recommandée).
- Q66. Boulangerie des Quais : dates de la place de ses documents (Q40 complétée) (décision de Claude, option recommandée).
- Q67. Logistique Rivage : place comprise de son forfait propre (décision de Claude, option recommandée).
- Q68. Remise d'une hausse du taux : sans objet (décision de Claude, option recommandée).
- Q69. « À traiter » de l'éditeur : paiements illisibles et commissions possibles (décision de Claude, option recommandée).
- Q70. Refus d'un dépôt faute de place : panneau et espace de la société (décision de Claude, option recommandée).
- Q71. Phrase de la place sur la page de l'invitation d'un cabinet (décision de Claude, option recommandée).
- Q72. Factures en plus au forfait public : 480 en plus, 500 par mois (décision de Claude, option recommandée).
- Q73. Remboursement d'une commission par l'éditeur, son avoir, et la facture complémentaire (décision de Claude, option recommandée).
- Q74. Plafond fictif de l'exemple d'un changement de prix (décision de Claude, option recommandée).

Décisions déjà écrites qui servent ici : Q2 (N22.2 et les autres pages de l'API) ; Q4 (pages qui omettent « Paiement en ligne » et vague B) ; Q6 (page qu'un lot change et qu'un autre retire).
