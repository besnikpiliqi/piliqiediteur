# Relecture de la place des documents : chaque défaut, traité

## Comment lire ce fichier

**Les deux fichiers de propositions**
- C*n* : objet *n* de `propositions-finales-apres-carte.json`, la version recommandée, appliquée après la carte.
- T*n* : objet *n* de `propositions-finales.json`, la version qui ne sert que sans la carte.
- Les règles de `place-des-documents.md` portent les mêmes textes dans les deux versions, au vocabulaire près : C23 à C37 correspondent à T16 à T30.

**Ce que contrôle `verifier.py`** (résultat dans `verification.txt`)
- Lignes en place : chaque ligne « ancien » est exacte, et aucun objet n'ajoute de saut de ligne.
- Numéros : les lignes de chaque fichier gardent leur numéro.
- Tailles : chaque fichier reste sous 40 000 caractères.
- Renvois : tous les renvois se résolvent.
- Mots : aucun « Prendre « Stockage » » et aucun « Place des fichiers déposés » ne reste.
- Corrections : chacune des 29 corrections vérifiées de la relecture est reprise mot pour mot ou adaptée, avec sa raison.
- Tests : les 18 tests manquants sont présents.
- Dépôt : il reste inchangé.

**Base de travail.** La relecture a été faite sur fd76b5d0 et sur une ancienne simulation de la carte, donc ses tailles et ses numéros de ligne ont vieilli. Les règles du dépôt sont maintenant à HEAD 369ce777. e1a783f2 a annulé fd76b5d0, puis 0e2d87f8 et 369ce777 ont suivi, sans toucher aucune ligne de cette étude. Tout est recalculé sur HEAD 369ce777, et, pour la version recommandée, sur HEAD 369ce777 plus la copie figée des propositions de la carte.

## Défauts graves

### G1. Collision avec la carte : corrigé
- **Version recommandée.** Un seul jeu de règles, bâti sur la carte. Les lignes de la carte sur la place sont réécrites en place :

  | Fichier | Lignes | Objets |
  |---|---|---|
  | vitesse-et-tables-de-totaux.md | 18, 61 | C0, C1 |
  | abonnements.md | 74, 97 | C5, C6 |
  | tableau-de-bord.md | 59 | C8 |
  | CLAUDE.md | 68 | C11 |
  | abonnements-formules.md | 15, 20, 24, 53, 55, 56 | C13 à C18 |
  | emails-audit-fichiers.md | 124 | C19 |
  | nouveau-piliqi.md | 31 | C20 |
  | tables-de-la-base.md | 225 | C21 |

- **Unité.** 1 Go vaut 1 073 741 824 octets (C31), comme les 10 Mo de `app/Domain/Fichiers/ControleDesFichiers.php:44`. La valeur décimale de la carte est soumise à l'éditeur (Q5).
- **Fichier joint à une écriture.** Il est retiré du compte (C24, C25).
- **Dépôts du cabinet.** Ce que déposent le cabinet lié et l'expert-comptable déclaré chez leur client ne compte jamais (C25, C36).
- **Établissement.** Il ne montre aucun chiffre (C29, C33).
- **Verbe.** « Ajouter « Stockage » » (C29, C32).
- **Nom.** « Place des documents déposés » partout. Après application, `verification.txt` ne trouve plus aucun « fichiers déposés ».

### G2. Vocabulaire des quatre formules : corrigé, en deux versions
- **Version recommandée (C).** Elle emploie le vocabulaire de la carte :
  - « Abonnements · forfait et fonctions » ;
  - « Changer vos fonctions et vos options » ;
  - « Seul le propriétaire change les fonctions et les options. » ;
  - « Retirer une fonction n'efface rien » ;
  - `tarifs_fonctions`.
- **« Stockage » dans la version recommandée.** C'est une fonction : C18 renvoie aux dates, gardes, ligne de facture, TVA et plafond communs à toute fonction.
- **Version sans la carte (T).** Elle garde le vocabulaire des formules du dépôt. « Stockage » y est une option, au même prix dans chaque formule :
  - T13 : ligne 33 des options ;
  - T32 : règle propre, dates, facture, TVA ;
  - T5, T6 : abonnements.md 45 et 51, ligne de facture et territoire.
- **Contrôle.** `verifier.py` refuse « Abonnements · formules » dans la version C, et le vocabulaire de la carte dans la version T.

### G3. Ordre des verrous et refus perdu : corrigé, en partie adapté
- **Ordre des verrous.** Repris de la relecture et étendu à tout geste qui change la place (C27, C38) : la ligne de la société dans `place_documents` se verrouille en dernier, après les lignes de tête du journal d'audit que le geste écrit.
- **Refus validé.** Le refus se valide, il n'est jamais annulé par une exception. Sa ligne d'audit et son seuil restent (C27).
- **Jeton : adapté.** La correction G3b disait « un refus ne garde pas le résultat du jeton », ce qui contredit demandes-repetees.md ligne 35 : « Une demande répétée après une réponse perdue renvoie le résultat déjà enregistré, sans doublon ». La règle retenue :
  - le refus s'enregistre sous le jeton de l'envoi, comme toute réponse ;
  - l'écran qui le montre donne un jeton neuf ;
  - l'envoi refait est donc une demande neuve (C27), testé dans C37.

### G4. Place jamais rendue, total faux la nuit, objets orphelins : corrigé
- **Fichier jamais joint.** Le fichier accepté mais jamais joint s'efface avec sa ligne d'envoi au bout de 30 jours et rend sa place : C28, et C22 (conservation-et-effacements.md ligne 41, objet de la relecture repris, son renvoi redirigé vers « Place des documents déposés », « La place ne baisse que »).
- **Compartiment sans verrou.** Les objets d'un envoi y restent tant que leur pièce n'est pas définitive (securite-du-code.md lignes 37-38). Un envoi refusé efface aussitôt ses objets. La tâche de nuit efface, une société à la fois, un objet sans ligne depuis plus d'un jour (C27).
- **Somme de la nuit.** Elle compte les fichiers joints, retirés ou remplacés, et ceux d'un envoi en contrôle ou accepté pas encore joint, jamais deux fois (C38).

### G5. Société effacée : corrigé
- **La ligne reste.** La ligne de `place_documents` naît avec la société et n'est jamais supprimée. À l'effacement de la société, elle passe à zéro, et la nuit la saute (C38).
- **Comme la ligne de la société.** « Effacer maintenant » remet la place à zéro et garde la ligne, comme celle de la société (C35). Preuve : donnees-personnelles.md ligne 49.

### G6. Isolation dans un établissement : corrigé
- **Messages.** Chaque compte a son message (C29) :
  - aucun chiffre pour personne dans un établissement ;
  - le vendeur lit seulement « Ces fichiers n'ont pas été enregistrés pour le moment. Rien ne s'efface. Demandez au propriétaire. » ;
  - les chiffres ne se lisent que dans l'espace de la société, pour le propriétaire et l'administrateur qui a accès à tous les établissements.
- **Exception écrite.** abonnements.md ligne 37 dit qu'aucun écran d'un établissement ne montre l'abonnement. Le refus d'un dépôt faute de place y est ajouté comme seule exception, sans chiffre ni bouton (C4, T4).
- **Aucun autre écran.** Aucun écran d'un établissement ne montre la place (C33).

### G7. Obligation de TVA bloquée par un refus : corrigé
- **Jamais comptés.** Trois pièces ne comptent jamais et ne se refusent donc jamais (C25) :
  - l'avoir sur une charge validée ;
  - la pièce lisible de « Corriger » ;
  - la pièce d'une charge déjà enregistrée avec l'autoliquidation. Elle se lit sur la charge enregistrée, jamais sur le formulaire.
- **Sans sa pièce.** C30 dit ce que deviennent l'achat et la charge, et que ces trois pièces passent toujours.
- **Question.** L'exemption de l'autoliquidation est soumise à l'éditeur dans Q1.

## Défauts importants

- **I1. Fichier joint à une écriture : corrigé.** Il est hors de la liste qui compte (C24) et nommé dans « tout autre fichier reçu » (C25). Q3 le dit à l'éditeur, puisque sa case ne le nomme pas.
- **I2. Bon de rachat dans les deux listes : corrigé.** Il n'est plus que dans « Ne comptent jamais », « même devenu la pièce de l'achat du rachat » (C25).
- **I3. Dépôts du comptable chez son client : corrigé.**
  - Ils ne comptent jamais (C25).
  - Ce que l'équipe du cabinet dépose chez un client se range chez le client et ne compte dans aucune place (C36).
  - Lectures hors portée : la règle vaut « pour tout compte qui ne voit pas tous les établissements » (C39).
  - Test sans un mot sur la place (C37).
- **I4. Pièces jointes du client dans les fils du cabinet : corrigé.**
  - Seuls comptent les fichiers rangés dans les tables de la société (C24).
  - La pièce jointe que la société met dans un fil de son cabinet se range chez le cabinet (C25) et compte dans la place du cabinet (C36).
- **I5. Alerte de 80 % à la fin de « Stockage » : corrigé.**
  - À la fin de « Stockage » et après une correction de la nuit, chaque seuil se réévalue (C32).
  - Une troisième fonction de la base fait cette réévaluation (C38).
  - La confirmation du retrait avertit dès 80 % (C34).
- **I6. Place comprise et prix : corrigé.**
  - La place comprise se lit dans la ligne datée des prix (`place_comprise_octets`), et une place plus petite est une hausse (C31).
  - Le prix de « Stockage » n'est jamais écrit dans le code : `tarifs_fonctions` en version C (C18), prix daté avec ceux des options en version T (T32).
- **I7. Lecture de la place dans un établissement, unicité et contrôle d'isolation : corrigé.**
  - `place_documents` a l'unicité (societe_id), contrôlée par `app:verifier-isolation`, et une politique de lecture qui exige un contexte sans établissement actif (C38).
  - La fonction de la base ne rend que oui ou non (C39).
  - Testé dans C37.
- **I8. Fichiers de plus de 40 000 caractères : corrigé.**
  - **Fichier à part.** La place a son fichier, `place-des-documents.md`, de 19 257 caractères dans la version recommandée et 19 224 dans l'autre (C23 à C37). Les plus gros fichiers touchés restent sous la limite : vitesse-et-tables-de-totaux.md fait 37 497 caractères et tables-de-la-base.md 37 075 (`verification.txt`).
  - **Titre.** « Place des documents déposés », et non « … et « Stockage » ». Des guillemets dans un titre cassent tout renvoi `voir « Titre »`. De plus, « Stockage » reste une règle des fonctions, dans abonnements-formules.md.
  - **Chemins.** `**/*{PlaceDocuments,Stockage,Piece,Fichier,Upload}*`, élargis aux classes des fichiers reçus, où le contrôle se code (`app/Domain/Fichiers/`).
  - **Sommaire.** CLAUDE.md ligne 85 nomme le nouveau fichier sur la même ligne, en place (C12, T12). Une ligne ajoutée à la fin tomberait hors du tableau, et une ligne insérée décalerait les numéros, ce que la vérification interdit.
- **I9. Conditions générales : corrigé.** Elles disent la place comprise, le refus d'un dépôt qui la dépasserait et que rien ne s'efface (C16) ; en version T, elles disent aussi l'option « Stockage » et son prix (T14).

## Défauts moyens

- **M1. Société pas encore validée : corrigé, adapté.** La relecture demandait de refuser « Stockage » avant la validation. Or la carte laisse choisir les fonctions aux premières étapes (abonnements-formules.md ligne 42 après la carte : « Le propriétaire choisit aux premières étapes les fonctions… et en change jusqu'à la validation »). « Stockage » choisie avant la validation prend donc effet à la validation, la place comprise s'appliquant jusque-là (C18, T32, test dans C37).
- **M2. Doublon : corrigé.** Un fichier refusé comme doublon rend sa place (C28, test dans C37). Preuve : achats-et-stock.md ligne 33.
- **M3. Somme de l'éditeur : corrigé.** Elle n'est montrée qu'à partir de 10 sociétés (C9, C3, C39, test dans C37).
- **M4. Page « Abonnement » : corrigé.** Elle affiche « 0 Mo » à zéro et « moins de 0,1 Mo » au-dessus, et la liste de ce qui ne compte pas nomme les fichiers que la loi demande (C33).
- **M5. Chemins du fichier : corrigé** par le fichier à part et ses chemins (voir I8).
- **M6. Sonder la place par des envois : pas un défaut.** Preuve :
  - dans un établissement, aucun compte ne lit de chiffre, et celui qui ne voit pas tous les établissements ne lit même pas le mot « place » (C29) ;
  - un envoi n'apprend que oui ou non, comme la fonction de la base (C39) ;
  - chaque refus laisse sa ligne au journal d'audit (C27) ;
  - les seuls comptes qui lisent les chiffres, le propriétaire et l'administrateur qui a accès à tous les établissements, les lisent déjà sur la page « Abonnement ».

  Comme la relecture le dit elle-même, il n'y a rien de plus à écrire.

## Défauts de forme

- **F1. Marque et début ambigu : corrigé.** L'objet porte sa marque et commence par « Quand sa pièce est refusée faute de place » (C30).
- **F2. Écriture de « 1 Go » : corrigé.** Une seule forme, à une décimale, sans décimale quand elle est nulle : « 1 Go », « 614,4 Mo » (C31, C33).
- **F3. Message de l'administrateur : corrigé.** Le texte exact est écrit dans le refus (C29) et dans les alertes (C32). Version C : « Seul le propriétaire change les fonctions et les options. » Version T : « Seul le propriétaire change la formule et les options. »

## Tests manquants (18) : tous ajoutés à la règle des tests (C37, T30)

`verifier.py` cherche chacun de ces tests dans la règle des tests des deux versions et en trouve 18 sur 18 :

- **Concurrence**
  - Dépôt pendant la vérification de la nuit, et dépôt en même temps qu'un effacement, sans interblocage ni écart.
  - Fichier accepté pendant la nuit, compté une seule fois.
- **Envois et jetons**
  - Jeton rejoué, et envoi refait sous un jeton neuf après l'ajout de « Stockage ».
  - Document supprimé pendant le contrôle, et formulaire abandonné, place rendue au bout des 30 jours.
- **« Stockage »**
  - Réévaluation à la fin de « Stockage », entre 80 % et 100 %.
  - Retrait en paiement à l'année.
  - « Stockage » choisie avant la validation.
- **Ce qui compte ou non**
  - Dépôts du cabinet lié et de l'expert-comptable déclaré.
  - Pièce jointe d'un client dans un fil du cabinet.
  - Avoir sur une charge validée et « Corriger ».
  - Copies (JPEG d'un HEIC, photo nettoyée, PDF « Une seule pièce ») et taille mesurée par le serveur.
- **Place rendue**
  - Doublon.
  - Exercice effacé au bout des dix ans.
- **Fermeture et effacement**
  - Établissement fermé ou cédé.
  - Ligne gardée à zéro quand la société est effacée, et sautée par la nuit.
- **Messages et isolation**
  - Chaque compte son texte, aucun mot sur la place pour le vendeur.
  - `app:verifier-isolation` sur `place_documents`, lecture refusée dans un établissement, somme de l'éditeur sous 10 sociétés.
- **Tâche de nuit**
  - Objets du compartiment sans verrou effacés la nuit, une société à la fois.

## Deux défauts trouvés à la dernière relecture, corrigés

- **Place restante négative.** Après le retrait de « Stockage » au-delà de la place comprise, « Il reste [x] Mo » serait négatif. Le message écrit « 0 Mo » dès que la place utilisée atteint ou dépasse la place comprise (C29).
- **Arrondi de l'envoi.** La taille d'un envoi refusé s'arrondit au dixième du dessus, et toute autre taille au dixième du dessous (C29, C31). Un refus ne dit donc jamais « Il reste 5 Mo ; cet envoi pèse 5 Mo ».
- **« plus que le [1 Go] compris ».** Ce texte était faux à la place comprise exacte, et, arrondi au dixième du dessous, entre 1 et 1,1 Go. Il devient « occupent [1,4 Go] pour [1 Go] compris » dans la confirmation du retrait et dans l'alerte de fin de « Stockage » (C34).
- **Tests.** Les trois cas sont ajoutés à la règle des tests (C37).

## Les 29 corrections vérifiées de la relecture

`verification.txt` en donne la liste ligne par ligne.
- **Reprises mot pour mot (18)** : G4c, G5a, G5b, G6a, G6b, G7a, I1, I4a, I2, I3a, I3d, V20, V25, I6a, M3, M4+F2, F1, F1b.
- **Adaptées (11), chacune avec sa raison** : G3a, G3b, G3c, G4a, G4b, G7b+I3c+I4b, I3b, I5, I6b, M1, I7. Les raisons : la contradiction avec demandes-repetees.md, le vocabulaire de la carte, les trois fonctions de la base, et le même contenu reformulé.
- **Objet de la ligne 41 de conservation-et-effacements.md** : repris dans les deux versions (C22, T15).
