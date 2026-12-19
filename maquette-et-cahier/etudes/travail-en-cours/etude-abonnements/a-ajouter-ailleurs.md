# À ajouter ailleurs : hors des lots AB (19/12/2026)

Le 19/12/2026, le coordinateur a changé de cap : ne se fait plus que ce qui touche une règle, une fonction, un droit ou une mention, rien pour les seules données d'exemple. Il ne reste donc, hors des lots AB, que la correction de N5.13 dans le lot W2 : la page nomme la formule Légère, qui n'existe plus. Il n'y a pas de lot AB5. Version d'avant ce changement de cap : scan/a-ajouter-ailleurs.avant-changement-de-cap.md.

## 1. W2 : N5.13, état « formule Légère »

La formule Légère n'existe plus. Les quantités proposées depuis le stock bas sont dans l'Étendue et la Complète (abonnements-formules.md l. 24 et l. 36), et le menu ne montre que les fonctions de la formule active (l. 42, QM181). L'état est donc celui d'une société dans la Simple ou l'Essentielle. SAS Mobile Express reste dans la Complète.

### Fait le 19/12/2026 dans etude-w/plan.json et etude-w/plan.md

Copies d'avant : etude-w/plan.avant-n513.json et etude-w/plan.avant-n513.md. Le nom de la page reste images-module-05/N5.13-proposer-depuis-le-stock-bas-formule-legere.html.

- **Z140** : « Ajout · nouvel écran : fenêtre « Proposer depuis le stock bas » de la commande à Caisse Pro Solutions ; état « refus », la société dans la Simple ou l'Essentielle ; à 390 px : une ligne par produit ». Règles : achats-et-stock.md l. 117 ; abonnements-formules.md l. 24, l. 36 et l. 42 (QM140, QM181).
- **Z141** : « Changé · sans fenêtre : la nouvelle commande de N5.12 seule, sans le lien “Proposer depuis le stock bas”, qu'aucune phrase ne remplace : la Simple et l'Essentielle n'ont pas les quantités proposées depuis le stock bas (QM140, QM181) ». Règles : abonnements-formules.md l. 24, l. 36 et l. 42 ; données fixes proposées W6.
- **Z142** : texte gardé. Règles : achats-et-stock.md l. 117 ; abonnements-formules.md l. 24, l. 36 et l. 42 (QM140, QM181).
- **Z134, Z136, Z138 et Z139** : textes gardés. Règles : achats-et-stock.md l. 117 ; abonnements-formules.md l. 24 et l. 36 (QM140). L'ancienne citation « abonnements.md l. 33 et l. 48 » ne reste nulle part : l. 33 est remplacée par abonnements-formules.md l. 36.
- Les mêmes changements sur les trois pages N5.13 du lot W2.
- nouveaux_ecrans : les pages vide et remplie prennent les règles de Z134 ; la page -formule-legere prend celles de Z140 et l'état « refus (Simple ou Essentielle) ».
- etude-w/plan.md : ligne des règles des pages N5.13 et ligne de la page -formule-legere (« refus (Simple ou Essentielle) ; règles : achats-et-stock.md l. 117 ; abonnements-formules.md l. 24, l. 36 et l. 42 (QM140, QM181) »), écrites à la main : etude-w/scripts/faire_plan_w.py n'a pas été relancé, car il réécrirait plan.json et plan.md sans les changements faits à la main après la reprise par K.

### Reste à porter dans le plan W (hors de etude-w/plan.json)

Le coordinateur a demandé de ne rien changer d'autre dans le plan W. Ces trois textes nomment encore la Légère.

- **QM140** (etude-w/questions.txt, plan.json « questions », plan.md) :
  - titre : « « Proposer depuis le stock bas » dans la Simple et l'Essentielle (N5.13) » ;
  - option a : « le lien « Proposer depuis le stock bas » n'est pas dans « Nouvelle commande », et aucune phrase ne le remplace. L'état N5.13-proposer-depuis-le-stock-bas-formule-legere est illustratif : il montre la nouvelle commande d'une société dans la Simple ou l'Essentielle, sans le lien (données fixes proposées W6). SAS Mobile Express reste dans la Complète (l. 188). »
- **Données fixes proposées W6**, première puce (etude-w/donnees-fixes-proposees.md l. 67) : « **N5.13-proposer-depuis-le-stock-bas-formule-legere** : la nouvelle commande de Montreuil telle qu'elle serait si SAS Mobile Express était dans la Simple ou l'Essentielle. Le lien « Proposer depuis le stock bas » n'y est pas, et aucune phrase ne le remplace (QM140, `abonnements-formules.md` l. 24, l. 36 et l. 42). L'état ne change pas la formule de la société, la Complète (l. 188). »
- **C21** (etude-w/plan.md l. 131) : « L'état Légère de N5.13 est illustratif (QM140) » devient « L'état Simple ou Essentielle de N5.13 est illustratif (QM140) ». La suite de C21 cite N24.10-descendre (W4) : cette page est abandonnée ; ce qui se coupe en descendant se lit dans AB1, N24.10-changer-votre-formule-sous-la-complete.

## 2. Abandonné le 19/12/2026

Ces pages ne changeaient que pour accorder des données d'exemple ; aucune n'est dans un lot.

- QM182 : les deux pages à part de E25.1 (total du journal d'audit, 49 entrées) ; les pages à part de E26.6 et de E24.11 sortent aussi du lot AB4.
- QM183 : l'identité de la fiche de SAS Mobile Express dans l'espace de l'éditeur (« Établissements 4 ») et son onglet « Établissements » (ligne de Saint-Denis · Centre et son SIRET proposé) ; le balayage des pages qui comptent les établissements de la société (scan/me-trois.txt, scan/balayage_sde.txt) n'a pas de suite.
- QM184 : « SARL Atelier Morel » devenant « SAS Atelier Morel » sur onze pages de la partie 25 (N25.3, N25.4-fiche-societe-suspendue-editeur, cinq N25.10, trois N25.12, galerie).
- QM185 : l'histoire du moyen de paiement de SAS Mobile Express dans son journal d'audit.
