# Ajouts au plan de construction (étude W14)

Phrases à ajouter, telles quelles, à `cahier/5-plan-de-construction.md` (branche `claude/sauvegarde-maquette-cahier`, commit 317abf30 de la maquette), par l'appelant, une fois les lots W14a et W14b dessinés et acceptés. L'étude ne touche pas au plan. Chaque ajout dit sa section, sa puce et l'endroit exact.

Les questions QW14-1 à QW14-7 sont citées « (QW14-n, option a) ». Si l'appelant écrit leur option a dans les règles avant d'ajouter ces phrases, comme pour le lot W13, il remplace chaque « (QW14-n, option a) » par « (`<fichier>.md`, QW14-n, décision de Claude, option recommandée, 20/12/2026) ». Les fichiers visés sont :
- `cabinets.md` pour QW14-1 à QW14-6 ;
- `conservation-et-effacements.md` et `cabinets.md` pour QW14-7.

Sinon, les phrases restent telles quelles, et la puce « Questions ouvertes » de chaque lot les tient ouvertes.

---

## L48 · Dossiers, invitations et liens (vers la ligne 2154)

### 1. « Écrans », dernière puce

Remplacer :

```
  - la page d'activation `/invitation-cabinet/{jeton}` et la page de rattachement.
```

par :

```
  - la page d'activation `/invitation-cabinet/{jeton}` et la page de rattachement ;
  - l'étape 2 de la page d'activation avec une autre formule que la Complète : la société validée sans lien, l'invitation « En attente » (`images-module-13/` N13.5-invitation-du-cabinet-votre-abonnement-commence-sans-la-complete) ; l'entrée « [Cabinet] attend votre lien : le lien avec un cabinet est dans la Complète. » de l'« À faire » du propriétaire, dans l'espace de la société, et sa fenêtre « Refuser l'invitation » (`images-module-24/` N24.14-a-faire-cabinet-attend-votre-lien, N24.14-refuser-l-invitation-fenetre) ; la page « Dossiers » du cabinet avec l'invitation « En attente », sans la raison ni date de fin (`images-module-24/` N24.14-dossiers-invitation-en-attente) (étude W14 du 20/12/2026) ; le premier bouton de l'entrée, « Changer votre formule et vos options », et la prise de la Complète qui fait naître le lien : L83.
```

### 2. « Règles appliquées », première sous-puce (`cabinets.md`)

Après « « (a) Entreprise pas encore inscrite », », ajouter :

```
« Sur la page de son invitation, la personne choisit aussi sa formule » (S095), 
```

La suite de la sous-puce, « « (b) Société déjà inscrite », … », ne change pas.

### 3. « Tests », avant la puce « - concurrence : deux activations du même jeton, une seule société ; deux invitations du même SIREN en même temps, une seule ouverte ; »

Ajouter ces deux puces :

```
  - invitation acceptée avec une autre formule que la Complète (S095) : la société naît validée, sans lien, et l'abonnement commence ; l'invitation passe « En attente », que l'expiration à 7 jours ne touche jamais, et le cabinet la voit « En attente », sans la raison ni date de fin ; l'entrée « [Cabinet] attend votre lien » ne se montre qu'au propriétaire, dans l'espace de la société, jamais dans un établissement, et s'arrête quand l'invitation prend fin ; le cabinet la retire, et le propriétaire de la société la refuse depuis l'entrée, avec la double authentification redemandée même sur un appareil de confiance, un jeton, et le journal d'audit de la société et celui du cabinet (QW14-1, option a) ; tout autre compte refusé ; elle s'efface 48 heures après sa fin, 7 jours après un refus (QW14-7, option a) ; avec la Complète, le lien naît à l'acceptation, comme avant ;
  - une société dont l'invitation d'un cabinet est « En attente » accepte la demande de rattachement d'un autre cabinet : l'invitation prend fin dans la même transaction, « Close » pour son cabinet, et seule la demande devient le lien (QW14-6, option a) ;
```

### 4. « Tests », puce « concurrence »

Remplacer :

```
  - concurrence : deux activations du même jeton, une seule société ; deux invitations du même SIREN en même temps, une seule ouverte ;
```

par :

```
  - concurrence : deux activations du même jeton, une seule société ; deux invitations du même SIREN en même temps, une seule ouverte ; le retrait d'une invitation « En attente » par le cabinet et son refus par le propriétaire de la société en même temps, un seul geste écrit (`cabinets.md`, S201) ;
```

### 5. « Tests », puce « navigateur »

Remplacer :

```
  - navigateur : chaque geste de 110, 209, 213, 103, 099 et des pages d'activation et de rattachement.
```

par :

```
  - navigateur : chaque geste de 110, 209, 213, 103, 099 et des pages d'activation et de rattachement ; chaque geste de N13.5-invitation-du-cabinet-votre-abonnement-commence-sans-la-complete, N24.14-a-faire-cabinet-attend-votre-lien (hors son premier bouton, en L83), N24.14-refuser-l-invitation-fenetre et N24.14-dossiers-invitation-en-attente.
```

### 6. « Relevé des lots (19/12/2026) », à la fin de la puce

Après « … à leur place (`images-module-1d/LISEZMOI-ECH-W13g.md`). », ajouter :

```
 Le lot W14 de l'étude (20/12/2026) a dessiné l'invitation « En attente » d'une société validée sans la Complète (S095) : l'étape 2 de la page d'activation sans la Complète (N13.5), l'entrée de l'« À faire » du propriétaire, le refus de l'invitation depuis son espace et la page « Dossiers » du cabinet (N24.14) ; la prise de la Complète qui fait naître le lien est en L83 (étude W14 du 20/12/2026, `etudes/etude-w14/classement.json` et `etudes/etude-w14/consignes-w14.md` ; `images-module-1d/LISEZMOI-ECH-W14a.md`, `images-module-1d/LISEZMOI-ECH-W14b.md`).
```

### 7. « Questions ouvertes (relevé des lots) », à la fin de la puce

Après « … une réponse de l'éditeur, quand elle vient, change la règle. », ajouter :

```
 QW14-1 (refus depuis l'« À faire »), QW14-2 (établissements, cases et partages du lien né de l'invitation), QW14-3 (textes), QW14-6 (demande d'un autre cabinet) et QW14-7 (effacement d'une invitation refusée), posées à l'éditeur par l'étude W14 du 20/12/2026 (`etudes/etude-w14/consignes-w14.md`, « Résumé ») : le lot code leur option a une fois écrite dans la règle ; une réponse de l'éditeur, quand elle vient, change la règle.
```

---

## L83 · Abonnements (vers la ligne 2841)

### 8. « Écrans »

Après « N24.13 « Passer à l'année », « Revenir au mois » ; », ajouter :

```
N24.14 « Changer votre formule et vos options » ouverte par le premier bouton de l'entrée « [Cabinet] attend votre lien » de l'« À faire », la Complète choisie, qui fait naître le lien (N24.14-changer-votre-formule-prendre-la-complete ; l'entrée et le refus de l'invitation sont en L48) (étude W14 du 20/12/2026) ; 
```

### 9. « Ce que le lot écrit »

Après la puce qui commence par « - « Changer votre formule et vos options » (formule, options, nombre de factures, paiement, annuler une baisse à venir) : », ajouter cette puce :

```
  - la prise de la Complète par une société validée dont l'invitation d'un cabinet est « En attente » (`cabinets.md`, S095) : la fenêtre envoie l'invitation qu'elle a lue ; la transaction verrouille d'abord la ligne de la société et relit l'invitation (`cabinets.md`, S201) ; l'invitation devient le lien dans la même transaction, avec ses établissements, les cases par défaut, toutes sauf le téléchargement des documents par période, et aucun partage, que le propriétaire règle ensuite (QW14-2, option a) ; une invitation qui n'est plus « En attente » ne laisse rien écrire, ni formule ni lien : « L'invitation de [Cabinet] ne peut plus devenir votre lien : fermez la fenêtre et rouvrez-la. » (QW14-4, option a) ; un cabinet qui n'est plus vérifié, plus actif, ou suspendu, ne fait pas naître le lien : la Complète se prend, l'invitation prend fin dans la même transaction, « Close » pour le cabinet, ce que la fenêtre dit avant l'enregistrement (QW14-5, option a) ; le lien qui naît s'inscrit aussi au journal d'audit du cabinet ; le bouton « Changer votre formule et vos options » de l'entrée « [Cabinet] attend votre lien » de L48, pour le propriétaire seul ;
```

### 10. « Tests », puce « changement de formule »

Remplacer :

```
  - changement de formule : propriétaire seul, double authentification, poste reconnu refusé ; monter le jour même ; baisse à venir annulée ; baisse sous la Complète qui finit le lien à 00:00 ; revenir à la Complète ;
```

par :

```
  - changement de formule : propriétaire seul, double authentification, poste reconnu refusé ; monter le jour même ; baisse à venir annulée ; baisse sous la Complète qui finit le lien à 00:00 ; revenir à la Complète ; prendre la Complète avec une invitation « En attente » : le lien naît dans la même transaction, avec les établissements de l'invitation, les cases par défaut et aucun partage ; invitation retirée, refusée ou déjà devenue le lien entre l'ouverture de la fenêtre et l'enregistrement : rien ne s'écrit ; cabinet plus vérifié, plus actif ou suspendu : la Complète prise sans lien, l'invitation « Close » ;
```

### 11. « Tests », puce « concurrence »

Remplacer :

```
  - concurrence (groupe `concurrence`) : deux changements de formule en même temps ; un changement de formule pendant la tâche du 1er du mois ; une notification et « Régler maintenant » en même temps ;
```

par :

```
  - concurrence (groupe `concurrence`) : deux changements de formule en même temps ; un changement de formule pendant la tâche du 1er du mois ; une notification et « Régler maintenant » en même temps ; avec une invitation « En attente », la prise de la Complète et son retrait par le cabinet, la prise de la Complète et son refus par le propriétaire dans un autre onglet, deux prises de la Complète, la prise de la Complète et la tâche de chaque heure : un seul lien au plus, et rien d'écrit par le geste qui perd (`cabinets.md`, S201 ; QW14-4, option a) ;
```

### 12. « Tests », puce « navigateur »

Remplacer :

```
  - navigateur : chaque geste de N24.1 à N24.13, de E24.1 à E24.11.
```

par :

```
  - navigateur : chaque geste de N24.1 à N24.14, de E24.1 à E24.11.
```

### 13. « Questions ouvertes (relevé des lots) », à la fin de la puce

Après « … Q24.4, S097-30 (hors le devis), S097-an, S103, S109 et S138-jour sont tranchées (décision de l'éditeur du 19/12/2026) : le lot code leur décision. », ajouter :

```
 QW14-2 (établissements, cases et partages du lien né de l'invitation), QW14-4 (fenêtre périmée ou gestes en même temps) et QW14-5 (cabinet qui n'est plus vérifié ou actif, ou suspendu, à la prise de la Complète), posées à l'éditeur par l'étude W14 du 20/12/2026 (`etudes/etude-w14/consignes-w14.md`, « Résumé ») : le lot code leur option a une fois écrite dans la règle ; une réponse de l'éditeur, quand elle vient, change la règle.
```

---

## Résumé du plan (vers la ligne 5300)

### 14. « Écrans nécessaires que la maquette ne montre pas »

Après « … (étude W13 du 20/12/2026, `etudes/etude-w13/classement.json` et `etudes/etude-w13/consignes-w13.md`). », ajouter :

```
 Le lot W14 de l'étude a dessiné ceux de l'invitation « En attente » d'une société validée sans la Complète, pour L48 et L83 (étude W14 du 20/12/2026, `etudes/etude-w14/classement.json` et `etudes/etude-w14/consignes-w14.md`).
```

---

## Ce qui ne change pas

- La puce « Marques » de L48 : aucune marque « Attend l'écran de la maquette » ne visait l'invitation « En attente ». Les écrans manquaient sans marque, et l'ajout 6 les relève.
- La marque « Textes des écrans » de L83 : N24.14-changer-votre-formule-prendre-la-complete a déjà les textes de la règle. Son aide des factures dit le devis au-delà de 490 factures en plus et 0,30 € HT au-delà du nombre du mois, et elle n'a plus la phrase du mot de passe. Elle ne s'ajoute donc pas aux 45 pages de cette marque.
- L90 : le menu sans « Cabinet comptable » ni « Mon cabinet » dans l'Étendue suit sa garde déjà écrite (`abonnements-formules.md` l. 30). Rien ne s'y ajoute.
