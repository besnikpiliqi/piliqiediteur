# Relecture adversariale : place des documents déposés et « Stockage »

Objet relu : `propositions.json` (29 objets, numérotés de 0 à 28 dans l'ordre du fichier), `propositions.md`, `questions.md`, les trois relevés, et les règles touchées, lues en entier à HEAD fd76b5d0. Les propositions de la carte (`../carte/propositions-regles.json` et leur simulation `../carte/travail-propositions/simulation/`) ont aussi été relues, parce qu'elles changent les mêmes lignes.

Une correction marquée **[vérifiée]** s'écrit « objet n : remplacer X par Y ». Ses X et Y exacts sont dans `critique-outils/corrections.json` (29 remplacements). Appliqués l'un après l'autre par `python3 -I`, chaque X paraît exactement une fois au moment où il s'applique. Les 29 passent, sans saut de ligne et sans « Prendre « Stockage » » restant. Le changement de `conservation-et-effacements.md:41` est dans `critique-outils/objet-ligne41.json` : son `ancien` paraît une fois à HEAD, et la ligne est la même dans la simulation de la carte.

Les corrections marquées **[à écrire]** touchent une ligne de règle hors des objets (abonnements.md:37, abonnements-formules.md:53, `questions.md`) ou ajoutent une phrase. Elles ne sont pas vérifiées par le programme.

## Ce qui est vérifié et juste

À HEAD fd76b5d0, les 10 `ancien` correspondent exactement à leur ligne, et chacun n'y paraît qu'une fois. Aucun `nouveau` ne contient de saut de ligne. Aucune ligne n'est insérée au milieu d'un fichier : les 19 lignes « fin » vont après le dernier groupe. Tous les renvois se résolvent. Sans la carte, tailles après application, en caractères (`len` Python, égal à `wc -m` en `LC_ALL=C.UTF-8`) :

| Fichier | Taille |
|---|---|
| emails-audit-fichiers.md | 38 148 |
| abonnements-formules.md | 33 931 |
| vitesse-et-tables-de-totaux.md | 36 368 |
| administration-de-l-editeur.md | 31 218 |
| abonnements.md | 30 845 |

Tous ces fichiers restent sous 40 000. La démonstration (maquette) n'est pas touchée. La réception des factures électroniques n'est jamais bloquée (objets 12 et 3).

Attention : en locale POSIX, `wc -m` compte des octets (emails-audit-fichiers.md : 39 556). Il faut le lancer en `LC_ALL=C.UTF-8`.

---

## Défauts graves

### G1. Collision avec les propositions de la carte : lignes, règles en double, valeurs contraires

Gravité : grave. Les deux études ne peuvent pas s'appliquer telles quelles l'une après l'autre.

**Preuve.**
- Contre la simulation de la carte, 6 `ancien` sur 10 ne correspondent plus : objets 0 (vitesse:18), 1 (vitesse:61), 3 (abonnements:74), 5 (tableau-de-bord:59), 6 (administration:69) et 8 (administration:97).
- La carte ajoute déjà sa propre règle de la place :
  - emails-audit-fichiers.md, ligne 124 de la simulation, « Place des fichiers déposés » (2 345 caractères) ;
  - abonnements-formules.md, ligne 60 de la simulation, « Stockage » (565 caractères).
- Sur le fond, les deux études se contredisent :
  - **1 Go.** La carte dit 1 000 000 000 octets (`tarifs_abonnement.place_comprise_octets`). L'objet 18 dit 1 073 741 824.
  - **Ce que dépose le comptable.** Pour la carte, il « ne compte jamais ». Pour l'objet 24, il compte dans la place du client.
  - **Fichier joint à une écriture.** L'objet 11 le compte. La carte ne le liste pas.
  - **Message de refus.** La carte affiche « Votre place de 1 Go est pleine » partout, avec un chiffre. L'objet 16 interdit tout chiffre dans un établissement.
  - **Verbe.** La carte dit « Ajouter cette fonction ». Les objets 16, 20 et 25 disent « Prendre « Stockage » ».
  - **Nom de l'ancre.** La carte dit « Place des fichiers déposés », l'objet 10 dit « Place des documents déposés ».
- `propositions.md` ne cite jamais les propositions de la carte.

**Correction.** Un seul jeu de règles, où les objets de cette étude remplacent les deux lignes de la carte (emails « Place des fichiers déposés » et abonnements-formules « Stockage ») et ses changements sur place de la place. Chaque `ancien` se reconstruit sur le texte après la carte. Point par point :
- **1 Go = 1 073 741 824 octets.** C'est le calcul des 10 Mo de `app/Domain/Fichiers/ControleDesFichiers.php:44` (`10 * 1024 * 1024`). La valeur de la colonne de la carte se corrige en conséquence.
- **Fichier joint à une écriture : retiré du compte** (I1). La carte l'emporte sur ce point.
- **Ce que déposent le cabinet lié et l'expert-comptable déclaré chez leur client ne compte jamais et ne se refuse jamais** (I3). La carte l'emporte sur ce point.
- **Aucun chiffre dans un établissement.** Cette étude l'emporte.
- **Verbe : « Ajouter « Stockage » ».** C'est celui de la carte ; corrections V20 et V25 [vérifiées], et les Y de G3b, G6a et M1 l'emploient.
- **Nom de l'ancre : « Place des documents déposés ».** Ce sont les mots de l'éditeur (`../carte/decision-editeur.md:37`). Le renvoi de la carte dans tableau-de-bord.md:59 se met à jour.

### G2. Le texte est écrit sur les quatre formules, que la carte retire

Gravité : grave. Appliqué seul, il contredit les règles en vigueur. Appliqué après la carte, il casse ses renvois.

**Preuve.**
- Ancres mortes après la carte :
  - « Abonnements · formules » (objets 3, 10, 16 et 27) ; le titre de la simulation est « Abonnements · forfait et fonctions » ;
  - « Baisser n'efface rien » (objets 3 et 23) ;
  - « Changer la formule, les options » (objet 19) ;
  - « ni une baisse de formule » (objet 3).
- Appliqué à HEAD, il contredit les règles en vigueur :
  - l'objet 19 fait de « Stockage » une fonction payée à part, contre abonnements-formules.md:19 et :33 (les fonctions sont celles d'une formule) et abonnements.md:24 (« une nouvelle fonction … font une nouvelle formule datée ») ;
  - l'objet 24 donne au cabinet un « abonnement à part », contre abonnements-formules.md:27 (« Un cabinet d'expertise comptable choisit l'une des quatre formules ») ;
  - rien ne dit la ligne de facture de « Stockage » (abonnements.md:45), sa TVA par territoire (:51), son prorata, ni sa remise à l'année.

**Correction.** N'appliquer les objets 3, 10, 16, 19, 23, 24 et 27 qu'avec la carte, ou après elle, réécrits sur son vocabulaire :
- « Abonnements · forfait et fonctions » ;
- « Retirer une fonction n'efface rien » (simulation, ligne 44) ;
- « Changer les fonctions, les options » (ligne 43) ;
- « Fonctions prises et garde commune » (ligne 55).

La ligne de facture, la TVA et la date d'effet de « Stockage » viennent alors de la règle commune des fonctions de la carte. L'objet 19 y renvoie au lieu de les redire.

### G3. Ordre des verrous non fixé, et un refus qui peut se perdre

Gravité : grave. Risque d'interblocage, et un refus qui ne laisse ni trace d'audit ni seuil.

**Preuve.**
- L'objet 14 verrouille `place_documents` « en dernier », puis écrit la ligne du journal d'audit du refus.
- Le journal est chaîné par établissement et par société (emails-audit-fichiers.md:39), et sa chaîne se verrouille sur une ligne de tête (tables-de-la-base.md:165).
- Joindre des fichiers s'inscrit aussi au journal (demandes-repetees.md:29).
- Un effacement (charge ou brouillon supprimé, conservation:46) écrit sa trace au journal et retire de la place (objet 15). Aucun texte ne fixe l'ordre dans lequel il prend ces deux verrous : il peut être l'inverse de celui du dépôt.
- « rien ne s'écrit, hors la ligne du journal d'audit du refus et le seuil » : si le refus lève une exception, la transaction est annulée, et la ligne d'audit et le seuil sont perdus.
- Un refus rejoué renvoie le résultat enregistré (demandes-repetees.md:35), alors que l'objet 19 promet « un envoi refusé avant se refaisant ».

**Correction** [vérifiée].
- G3a, objet 14 : remplacer « se verrouille en dernier, puis la place utilisée » par « se verrouille après la ligne de tête du journal d'audit que le geste écrit, refus compris, dans le même ordre que l'effacement d'un fichier (tête du journal, puis place), puis la place utilisée ».
- G3b, objet 14 : remplacer « tout l'envoi se refuse et rien ne s'écrit, hors la ligne du journal d'audit du refus et le seuil de la place pleine, que note la fonction de la base ; » par « tout l'envoi se refuse : aucune ligne de fichier ne s'écrit, et la transaction se valide, jamais annulée par une exception, avec la seule ligne du journal d'audit du refus et le seuil de la place pleine, que note la fonction de la base ; un refus ne garde pas le résultat du jeton, et l'envoi refait après l'ajout de « Stockage » est une demande neuve ; ».
- G3c, objet 26 : remplacer « chacune verrouille en dernier la ligne de la société du contexte (`FOR UPDATE`) » par « chacune verrouille en dernier, après la ligne de tête du journal d'audit du geste, la ligne de la société du contexte (`FOR UPDATE`) ».

### G4. Place jamais rendue, total faux chaque nuit, objets orphelins

Gravité : grave. Le total s'écarte de façon répétée et des fichiers restent dans le stockage objet sans ligne.

**Preuve.**
- La liste fermée des baisses (objet 15, et conservation-et-effacements.md:41) oublie deux cas :
  - un fichier accepté dont le document n'existe plus quand il doit le rejoindre (brouillon ou charge supprimé pendant ses contrôles). emails-audit-fichiers.md:102 dit seulement « rejoint sa pièce dans la transaction qui relit son document » ;
  - un fichier accepté jamais joint (formulaire abandonné). conservation:41 efface sa ligne d'envoi au bout de 30 jours, mais rien n'efface le fichier ni ne rend sa place.
- La somme de chaque nuit, « gardés ou encore en contrôle » (objet 26), ne compte pas ces fichiers. Elle « corrige » donc un écart chaque nuit.
- La somme lit plusieurs tables. En `READ COMMITTED`, des requêtes séparées peuvent compter deux fois, ou zéro fois, un fichier qui passe de l'envoi à la pièce.
- Sous RLS, la somme ne voit que les établissements lisibles du contexte (tables-de-la-base.md:120 et :127-128). Si le contexte ne les a pas tous, fermés et cédés compris, la somme sort près de zéro, et la nuit fausse tous les totaux.
- Le texte ne dit pas que les objets d'un envoi s'écrivent dans le compartiment sans verrou, où ils restent tant que leur pièce n'est pas définitive (securite-du-code.md:37-38). Dans le compartiment verrouillé, Object Lock rendrait impossibles « effaçant aussitôt » et l'effacement à 30 jours.
- Aucune tâche n'efface un objet sans ligne après une panne entre l'écriture de l'objet et la validation de la transaction.

**Correction** [vérifiée].
- G4a, objet 15 : remplacer « d'une charge supprimée avant sa validation ou d'un brouillon d'achat ou d'avoir supprimé, » par « d'une charge supprimée avant sa validation ou d'un brouillon d'achat ou d'avoir supprimé, accepté quand son document n'existe plus (supprimé pendant ses contrôles) ou jamais joint (formulaire abandonné), effacé avec sa ligne d'envoi au bout des 30 jours (voir « Conservation et effacements »), ».
- Nouvel objet, changement sur place de conservation-et-effacements.md ligne 41 (`critique-outils/objet-ligne41.json`). Son `ancien` est la ligne actuelle. Son `nouveau` ajoute, après « après 30 jours » : « , avec le fichier accepté qui n'a rejoint aucune pièce, resté jusque-là dans le compartiment sans verrou (voir « Sécurité du code »), sa place rendue (voir « E-mails, journal d'audit, téléchargements, fichiers reçus », « Place des documents déposés ») (décision de Claude ; fichier jamais joint : décision de Claude, option recommandée) ».
- G4b, objet 14 : remplacer « un envoi refusé effaçant aussitôt ses objets déjà écrits ; » par « les objets d'un envoi s'écrivant dans le compartiment sans verrou, où ils restent tant que leur pièce n'est pas définitive (voir « Sécurité du code »), un envoi refusé effaçant aussitôt ses objets déjà écrits, et la tâche de chaque nuit effaçant, une société à la fois, un objet de ce compartiment sans ligne depuis plus d'un jour ; ».
- G4c, objet 26 : remplacer « la vérification compare la place à la somme des tailles des fichiers qui comptent, gardés ou encore en contrôle, lue sur un index partiel de chaque table de fichiers, » par « la vérification, dans un contexte dont les établissements lisibles sont tous ceux de la société, ouverts, fermés ou cédés, compare la place à la somme, lue après le verrou en une seule requête, donc sur un seul instantané, des tailles des fichiers qui comptent (fichiers joints à leur pièce, retirés ou remplacés compris, et fichiers d'un envoi en contrôle ou accepté pas encore joint, jamais la ligne d'envoi d'un fichier déjà joint), sur un index partiel de chaque table de fichiers, ».

### G5. Société effacée : la ligne de la place serait supprimée

Gravité : grave. Contradiction avec une règle ferme, et une erreur à chaque vérification de nuit.

**Preuve.**
- L'objet 23 dit : « « Effacer maintenant » efface la ligne de la place avec la société ».
- La ligne de la société n'est jamais supprimée (donnees-personnelles.md:49, conservation-et-effacements.md:52).
- L'objet 26 dit : « la ligne … vit autant qu'elle, une ligne absente étant une erreur ». La vérification lèverait donc une erreur sur chaque société effacée.

**Correction** [vérifiée].
- G5a, objet 26 : remplacer « la ligne naît dans la fonction qui crée la société et vit autant qu'elle, une ligne absente étant une erreur, jamais un zéro ; » par « la ligne naît dans la fonction qui crée la société et n'est jamais supprimée, une ligne absente étant une erreur, jamais un zéro ; à l'effacement de la société, elle passe à zéro avec ses alertes, et la vérification de chaque nuit saute une société effacée ; ».
- G5b, objet 23 : remplacer « « Effacer maintenant » efface la ligne de la place avec la société, « Garder jusqu'aux délais légaux » la garde. » par « « Effacer maintenant » remet la place à zéro sans supprimer sa ligne, gardée comme celle de la société (voir « Données personnelles », « Départ ») ; avec « Garder jusqu'aux délais légaux », chaque effacement à son terme la baisse. ».

### G6. Isolation : le refus révèle d'autres établissements et montre l'abonnement dans un établissement

Gravité : grave.

**Preuve.**
- « la place des documents déposés est pleine » s'affiche à tout compte (objet 16). Un vendeur dont l'établissement n'a presque aucun fichier devine que d'autres en déposent : c'est interdit par CLAUDE.md « Produit » et isolation-et-lectures.md:24.
- Le bouton « Prendre « Stockage » », dans un écran d'un établissement, contredit abonnements.md:37 (« aucun écran d'un établissement ne montre l'abonnement »). Aucun objet ne modifie cette ligne.

**Correction.**
- G6a, objet 16 [vérifiée] : remplacer « dans le panneau d'un établissement, sans aucun chiffre pour personne, « Ces fichiers n'ont pas été enregistrés : la place des documents déposés est pleine. Rien ne s'efface. », avec « Prendre « Stockage » » pour le propriétaire, » par « dans le panneau d'un établissement, sans aucun chiffre pour personne, le propriétaire et l'administrateur qui a accès à tous les établissements lisent seuls « Ces fichiers n'ont pas été enregistrés : la place des documents déposés de la société est pleine. Rien ne s'efface. », le propriétaire avec « Ajoutez « Stockage » dans l'espace de la société, page « Abonnement ». », sans bouton, ».
- G6b, objet 16 [vérifiée] : remplacer « et « Demandez au propriétaire. » pour tout autre compte ; » par « et tout autre compte lit seulement « Ces fichiers n'ont pas été enregistrés pour le moment. Rien ne s'efface. Demandez au propriétaire. », sans parler de la place ; ».
- [à écrire] Un objet qui change abonnements.md:37 pour y écrire cette seule exception : le renvoi du propriétaire vers la page « Abonnement », sans montant ni bouton.

### G7. Une obligation de TVA bloquée par un refus de dépôt

Gravité : grave. Une régularisation de TVA obligatoire, ou une TVA due, ne peut plus entrer dans la CA3.

**Preuve.**
- L'objet 11 compte la pièce d'un avoir sur une charge, et l'objet 14 peut donc la refuser.
- Cet avoir « se dépose et se valide comme une charge » (charges-et-tva.md:47), et une charge ne se valide pas sans pièce (charges-et-tva.md:29).
- Refusé, l'avoir ne se valide pas. La TVA déduite sur la charge n'est jamais réduite « dans la même proportion » (charges:47), et la CA3 surestime la déduction.
- Charge autoliquidée (charges-et-tva.md:34-35, :78) :
  - la TVA autoliquidée entre dans la CA3 seulement pour les charges validées (tva-exigible-et-regimes.md:32) ;
  - une pièce refusée laisse la charge « à valider » : la TVA due n'est alors pas déclarée.
- Même mécanisme pour « Corriger » une pièce illisible (charges-et-tva.md:30, LPF art. A. 102 B-2) : la pièce lisible peut être refusée.

**Correction.**
- G7a, objet 11 [vérifiée] : remplacer « la pièce d'une charge, d'une note de frais ou d'un avoir sur une charge ; » par « la pièce d'une charge ou d'une note de frais ; ».
- G7b, objet 12 [vérifiée] : remplacer « et les factures de PILIQI ; » par « et les factures de PILIQI ; la pièce d'un avoir sur une charge validée et la pièce lisible que joint « Corriger » ; ce que déposent chez leur client le cabinet lié et l'expert-comptable déclaré ; la pièce jointe que la société met dans un fil, un message, une demande ou une question du dossier de son cabinet, rangée chez le cabinet ; ». Ce remplacement porte aussi I3 et I4.
- [à écrire] Pour la charge autoliquidée, la règle est à trancher par l'éditeur : l'ajouter à Q1 au lieu de choisir.
  - Le contrôle de la place se fait à l'envoi, souvent avant que la case « Autoliquidation » soit cochée. L'exemption se lit donc sur la charge déjà enregistrée, jamais sur le formulaire.
  - Option recommandée (a) : la pièce jointe à une charge enregistrée avec l'autoliquidation cochée ne compte pas et ne se refuse jamais.
  - Option (b) : elle compte, et la charge reste à valider, la TVA due n'étant pas déclarée par PILIQI. Cette option est contraire à la loi : à déconseiller.

---

## Défauts importants

### I1. Le fichier joint à une écriture n'est pas dans la case de l'éditeur

**Preuve.** La case de l'éditeur liste les achats et les avoirs avec leurs pièces, les charges et les notes de frais, les documents déposés pour le comptable et les documents des fournisseurs (`../carte/decision-editeur.md:29`). Elle ne nomme pas le fichier joint à une écriture. Pourtant, `questions.md:20` (Q3 a) l'y range, en disant « seulement ceux de la case ».

**Correction.**
- Objet 11 [vérifiée] : remplacer « le fichier joint à une écriture ; » (avec l'espace qui le précède) par rien.
- [à écrire] Retirer « fichiers joints à une écriture » de Q3 a.

### I2. Le bon de rachat signé tombe dans les deux listes

**Preuve.**
- Le bon de rachat signé est la pièce de l'achat que crée le livre de police (achats-et-stock.md:26). Il entre donc dans « Comptent … la pièce … d'un achat » (objet 11) et dans « Ne comptent jamais … livre de police » (objet 12).
- La formule de l'objet 12, « que demande la loi ou un geste qui ne se bloque jamais », laisse hors des deux listes les fichiers facultatifs : preuve d'exportation, pièce d'un réglage fiscal.

**Correction** [vérifiée]. Objet 12 : remplacer « tout autre fichier reçu, que demande la loi ou un geste qui ne se bloque jamais (livre de police, » par « tout autre fichier reçu (livre de police, bon de rachat signé compris, même devenu la pièce de l'achat du rachat, contrat de dépôt, ».

### I3. Ce que dépose le comptable chez son client : à exclure du compte

**Preuve.**
- L'objet 16 fait lire au cabinet « [société] ne reçoit plus de document déposé pour le moment ». Le cabinet apprend ainsi l'état de la place de son client, contre abonnements.md:38 (le cabinet ne voit rien de l'abonnement du client).
- L'expert-comptable déclaré est refusé, alors que le cabinet lié ne l'est jamais (objet 24). La différence n'a pas de raison.
- La carte, elle, ne compte jamais ce que dépose le comptable.

**Correction** [vérifiée]. Ces dépôts ne comptent jamais (G7b, objet 12), et :
- I3a, objet 16 : supprimer « ; au cabinet lié et à l'expert-comptable déclaré qui déposent chez leur client, « Ces fichiers n'ont pas été enregistrés : [société] ne reçoit plus de document déposé pour le moment. », sans rien dire de son abonnement ».
- I3b, objet 24 : remplacer « ce que son équipe dépose chez un client se range chez le client et compte dans la place du client (voir « E-mails, journal d'audit, téléchargements, fichiers reçus », « Refus faute de place »). » par « ce que son équipe dépose chez un client se range chez le client et ne compte dans aucune place, et les pièces jointes de ses échanges comprennent celles que le client y met. ».
- I3d, objet 27 : remplacer « , et pour le cabinet lié et l'expert-comptable déclaré chez leur client, » par « , ».
- [à écrire] Dire ce choix dans Q3, puisque l'éditeur a demandé que la place se mette à jour « à chaque telechargement ».

### I4. Pièces jointes du client dans les fils du cabinet : non classées

**Preuve.**
- Les fils, les messages, les demandes et les questions du dossier sont des tables du cabinet (isolation-et-lectures.md:44 ; echanges-cabinet-client.md:27). Les dépôts de la société restent des tables de la société, « même à l'endroit d'une demande » (isolation-et-lectures.md:44).
- L'objet 11 ne dit pas où classer la pièce jointe que le client met dans un message du cabinet.
- Une telle pièce ne peut pas compter chez le client. Elle est rangée dans une table que la vérification de nuit du client ne lit pas et n'a pas le droit de lire. Le total serait donc « corrigé » à la baisse chaque nuit, comme dans G4.

**Correction.** Seuls comptent les fichiers rangés dans les tables de la société. La pièce jointe du client dans un fil du cabinet appartient au cabinet et compte dans la place du cabinet (I3b).
- I4a, objet 11 [vérifiée] : remplacer « les dépôts et les pièces jointes des échanges gardés par la société (dépôts, réponses aux questions sur ses pièces, échanges de l'expert-comptable déclaré) » par « les dépôts et les pièces jointes que la société met elle-même dans les échanges qu'elle garde (dépôts, même à l'endroit d'une demande de son cabinet, réponses aux questions sur ses pièces, échanges avec l'expert-comptable déclaré) ».
- I4b : voir G7b (objet 12).
- [à écrire] Ajouter ce choix à Q3.

### I5. L'alerte de 80 % ne part jamais à la fin de « Stockage »

**Preuve.** L'objet 20 ne note un seuil qu'à un envoi qui le franchit. Si « Stockage » prend fin alors que la place est à 900 Mo, aucun envoi ne franchit 80 % : il n'y a pas d'alerte avant le premier refus. Il en va de même après une correction de nuit qui fait monter la place.

**Correction** [vérifiée]. Objet 20 : remplacer « un seuil se réarme quand la place repasse sous 80 % ou quand « Stockage » est pris ; » par « un seuil se réarme quand la place repasse sous 80 % ou quand « Stockage » est pris ; à la fin de « Stockage » et après une correction de la nuit, chaque seuil se réévalue aussitôt sur la place utilisée et part s'il est atteint ; ».

[à écrire] Dans l'objet 22, la confirmation du retrait le dit aussi dès 80 %.

### I6. Baisser la place comprise doit être une hausse ; le prix est écrit en dur

**Preuve.**
- Moins de factures ou de comptes compris est une hausse (abonnements.md:25), avec un préavis de trois mois et aucune hausse dans les douze mois après la validation (abonnements.md:82).
- Les objets 18 et 19 ne disent rien d'une place comprise plus petite.
- Le prix de « Stockage » est écrit en dur, 5 € HT.

**Correction** [vérifiée].
- I6a, objet 18 : remplacer « jamais écrite dans le code ; » par « jamais écrite dans le code, une place comprise plus petite étant une hausse (voir « Abonnements », « Changement de prix ») ; ».
- I6b, objet 19 : remplacer « 5 € HT par mois, » par « au prix lu dans la table datée des fonctions, jamais écrit dans le code (5 € HT par mois à sa création), ».

### I7. RLS : la place se lit dans un établissement ; unicité et contrôle d'isolation absents

**Preuve.**
- Le contexte d'un établissement porte sa société (tables-de-la-base.md:120 et :127-128), et la politique ordinaire d'une table de la société la rend donc lisible au rôle de PILIQI. Seul le code l'empêche. Le relevé `releve-base.md` le signalait.
- L'unicité (societe_id) et le contrôle par `app:verifier-isolation` ne sont pas écrits, alors que le point 6 du protocole les exige.

**Correction** [vérifiée]. Objet 26 : remplacer « deux fonctions de la base, `SECURITY DEFINER`, la tiennent, » par « sa politique de lecture du rôle de PILIQI exige un contexte sans établissement actif dont les établissements lisibles sont tous ceux de la société (page « Abonnement », vérification de chaque nuit), toute autre lecture passant par ses fonctions ; unicité (societe_id), que `app:verifier-isolation` contrôle ; deux fonctions de la base, `SECURITY DEFINER`, la tiennent, ».

### I8. Taille des fichiers après la carte : plus de 40 000 caractères

**Preuve.** Avec la carte et cette étude :

| Fichier | Taille |
|---|---|
| emails-audit-fichiers.md | 40 573 |
| abonnements-formules.md | 42 933 |

Sans les deux lignes en double de la carte :

| Fichier | Taille |
|---|---|
| emails-audit-fichiers.md | 38 227 |
| abonnements-formules.md | 42 367 |

abonnements-formules.md dépasse encore. Même sans la ligne des tests (1 776 caractères), il reste à environ 40 591 : déplacer cette seule ligne ne suffit pas. Avec la carte et les corrections de cette critique, vitesse-et-tables-de-totaux.md fait environ 37 574 caractères : il tient.

**Correction** [à écrire]. Mettre le thème dans son propre fichier, `place-des-documents.md` (titre « Place des documents déposés et « Stockage » »).
- Il prend les objets 10 à 17 et 18 à 25, environ 12 200 caractères avant corrections.
- Ses `paths` : `**/*{Place,Stockage}*` et `**/*{Place,Stockage}*/**`.
- CLAUDE.md : une ligne dans le tableau ; l'objet 9 se réécrit vers ce fichier.
- emails-audit-fichiers.md (environ 33 250 caractères) et abonnements-formules.md (environ 35 161 caractères) gardent une ligne de renvoi chacun.
- Les renvois à rediriger vers ce fichier sont ceux des objets 5 (« Alertes de la place »), 10 (« Place comprise »), 18 et 21 (« Place des documents déposés »), 24 (« Refus faute de place »), 26, 27 et 28.
- Ces tailles sont à refaire par la simulation avant de les annoncer.

### I9. Conditions générales non mises à jour

**Preuve.** abonnements-formules.md:53 (ligne 53 aussi dans la simulation de la carte) liste ce que disent les conditions générales. Ni la place comprise, ni le refus à place pleine, ni « Stockage » n'y sont. La limite est opposable seulement si elle y est écrite.

**Correction** [à écrire]. Ajouter à la ligne 53, après la carte : « la place comprise des documents déposés, le refus d'un dépôt à place pleine, que rien ne s'efface, et « Stockage » ».

---

## Défauts moyens

- **M1. Société pas encore validée.** inscription-et-verification.md:51 permet les achats, le catalogue et les fournisseurs avant la validation, donc des dépôts qui comptent. Rien ne dit si « Stockage » s'ajoute avant que l'abonnement existe. Correction [vérifiée], objet 19 : remplacer « le propriétaire seul la prend ou la retire, » par « le propriétaire seul l'ajoute ou la retire, une fois la société validée (avant, la place comprise s'applique, et il lit « « Stockage » s'ajoute une fois la société validée. »), ».
- **M2. Fichier refusé comme doublon.** Le même fichier, refusé par son empreinte (achats-et-stock.md:33), doit rendre sa place. Correction [à écrire] : l'ajouter à la liste de l'objet 15, et le tester.
- **M3. Statistiques de l'éditeur.** Avec très peu de sociétés, la somme des places (objets 6 et 7) révèle celle d'une société. La règle « moins de 10 » ne vaut que pour des nombres. Correction [vérifiée], objet 6 : remplacer « la place utilisée par toutes les sociétés, additionnée ; » par « la place utilisée par toutes les sociétés, additionnée, montrée seulement à partir de 10 sociétés (« moins de 10 sociétés » sinon) ; ».
- **M4. Page « Abonnement » : texte incomplet et zéro mal affiché.** « Ne comptent pas : les documents faits par PILIQI et les factures électroniques reçues. » (objet 21) oublie le livre de police, l'assurance, les chantiers et le reste. Une place de 0 octet s'afficherait « moins de 0,1 Mo ». Correction [vérifiée], objet 21 : remplacer « « moins de 0,1 Mo » plutôt que zéro ; la barre change de couleur à 80 % et pleine ; dessous, « Ne comptent pas : les documents faits par PILIQI et les factures électroniques reçues. » ; » par « « 0 Mo » à zéro et « moins de 0,1 Mo » au-dessus ; la barre change de couleur à 80 % et pleine ; dessous, « Ne comptent pas : les documents faits par PILIQI, les factures électroniques reçues et les fichiers que la loi demande, comme le livre de police. » ; ».
- **M5. `paths`.** Ceux d'emails-audit-fichiers.md ne chargent pas une classe `Place*` ou `Stockage*`. Le fichier à part de I8 règle ce point.
- **M6. Sonder la place en envoyant des fichiers.** Un compte peut deviner la place restante en essayant des envois de tailles différentes. Les messages neutres de G6 limitent ce qu'il apprend : rien de plus à écrire.

## Défauts de forme

- **F1. Objet 17 sans marque, et début ambigu** [vérifiée]. Sans marque, l'objet 17 se lit comme une décision de l'éditeur, et « Sans sa pièce refusée » se comprend mal.
  - Remplacer « Sans sa pièce refusée, un achat » par « Quand sa pièce est refusée faute de place, un achat ».
  - Remplacer « une facture reçue par la plateforme, jamais refusée, sert de pièce. » par « une facture reçue par la plateforme, jamais refusée, sert de pièce (décision de Claude, option recommandée). ».
- **F2. Unité de 1 Go.** « 1 Go » et « 1,0 Go » doivent suivre une seule forme. Choisir une décimale seulement quand elle n'est pas nulle (objet 21, après M4).
- **F3. Message de l'administrateur.** Il est désigné par renvoi (« le message des seuils des factures », objets 16 et 20). Citer le texte exact : « Seul le propriétaire change la formule et les options. » (abonnements-formules.md:41), ou celui qui le remplace après la carte.

## Tests manquants (à ajouter à l'objet 25)

- Dépôt pendant la vérification de nuit, et dépôt en même temps qu'un effacement : ni interblocage, ni écart (groupe `concurrence`).
- Fichier accepté pendant la vérification de nuit : compté une seule fois.
- Jeton d'un envoi refusé, rejoué après l'ajout de « Stockage » : accepté comme une demande neuve.
- Document supprimé pendant le contrôle de son fichier, et formulaire abandonné : place rendue au bout des 30 jours, objet effacé, et pas d'écart la nuit.
- Fin de « Stockage » avec une place entre 80 % et 100 % : l'alerte de 80 % part.
- Établissement fermé ou cédé : ses fichiers restent dans la somme de nuit, que le contexte de nuit lit.
- Société effacée : sa ligne reste, à zéro, et la nuit la saute.
- Dépôt du cabinet lié et de l'expert-comptable déclaré chez un client à place pleine : accepté, non compté, sans message sur la place.
- Pièce jointe du client dans un fil du cabinet : non comptée chez le client, comptée dans la place du cabinet.
- Avoir sur une charge validée et pièce de « Corriger », à place pleine : acceptés et non comptés.
- Copies (JPEG d'un HEIC, photo nettoyée, PDF « Une seule pièce ») : non comptées, seul l'original compte. Taille mesurée par le serveur, jamais celle qu'annonce le navigateur.
- Fichier en double refusé : place rendue (M2).
- Effacement d'un exercice au bout des dix ans : la place baisse.
- Retrait de « Stockage » en paiement à l'année : fin à la fin de l'année payée.
- Société pas encore validée : place comprise appliquée et « Stockage » refusé (M1).
- Vendeur, administrateur et propriétaire, à place pleine, dans un établissement : chacun son texte, et aucun mot sur la place pour le vendeur (G6).
- `app:verifier-isolation` sur `place_documents`, lecture refusée dans le contexte d'un établissement, et somme de l'éditeur cachée sous 10 sociétés (I7, M3).
- Objets orphelins du compartiment sans verrou : effacés par la tâche de nuit, une société à la fois (G4).
