# Écrire un chapitre du guide « Faire sa comptabilité pas à pas » (PILIQI)

PILIQI est un logiciel de gestion français. Son aide porte un guide pour une personne QUI N'EST PAS COMPTABLE et qui veut tenir seule la comptabilité de sa société ; il sert aussi à qui a un comptable. Chaque chapitre = un fichier `R/aide-compta/chapitres/<id>.json` (R = /tmp/claude-0/s/776445562285/scratchpad). **Le modèle à imiter en tout (forme, ton, longueur) : `chapitres/ajouter-une-charge.json`.** La liste des chapitres, leurs titres et leur phrase : `parcours.py` (n'y touche pas ; reprends le titre exact).

Clés : id, titre, page (l'entrée exacte du menu de la société qui s'ouvre : Tenue de l’exercice, Paramètres fiscaux, Banque, Écritures, Grand livre, Balance, Lettrage, Immobilisations, Contrôles, Clôture de l’exercice, Fichier des écritures, TVA, Impôts et taxes, Rémunérations, Associés et dividendes, Fournisseurs, Charges, Recettes, Livre des recettes, Registre des achats), partie, moment, fonction (« Comptabilité », « Charges »… ou vide), seul (qui fait quoi sans comptable, une phrase), avec (avec un comptable), but (une ou deux phrases : quand et pourquoi), avant (ce qu'il faut avoir sous la main), etapes (facultatif : l'ordre des clics, boutons entre « »), groupes → champs {c libellé EXACT de l'écran, q quoi écrire, o où le trouver, e un exemple, a l'erreur à éviter ; o, e, a peuvent être vides ; "libre": true quand l'élément n'est pas un champ de saisie}, reperes (tableaux {t, tete, lignes}), exemples ({t, champs, ecriture [[compte, libellé, débit, crédit]], note}), hors ([[libellé, raison]] : les seuls filtres et champs déjà expliqués), suite, regles (numéros qui prouvent), ecrans (numéros du dossier « Société » ; « E123 » pour un écran d'un établissement).

## Méthode
1. Lis les règles de la partie dans /home/user/piliqiediteur/.claude/rules (LECTURE SEULE) : `societe/<partie>.md`, ses suites, et les fichiers communs qu'on te donne. Coupe les lignes longues (`cut -c1-1500`). Une règle se retrouve par `grep -rn "\[CCB33\]"`.
2. Lis chaque écran : `python3 -I /dev/shm/scr.py societe <numéro> 9000 | cut -c1-9000` (les valeurs des champs sont entre ⟦ ⟧). Les écrans d'une partie : lignes de `R/plan-parties/donnees/dossiers-ecrans.tsv` (colonnes : dossier, numéro, partie, code, titre, phrase, largeur, page). La liste des champs de chaque partie avec leurs écrans : `R/aide-compta/champs.txt`.
3. Écris le chapitre, puis `cd R/aide-compta && python3 -I verif.py <id>` jusqu'à « 0 défaut ». Choisis les écrans du chapitre pour que tous les champs utiles y soient, un seul écran par variante.
4. Relis-toi comme un restaurateur ou un artisan qui n'a jamais fait de comptabilité : chaque phrase se comprend-elle ? sait-il quoi taper ?

## Ce qui est interdit
- Inventer : tout montant, seuil, taux, date, numéro de compte, délai ou obligation vient d'une règle (note son numéro dans `regles`) ou de l'écran. Ce qu'aucune règle ne dit s'écrit sans chiffre, ou ne s'écrit pas, et tu le signales dans ta réponse. Aucune recherche sur Internet.
- Un mot de comptable sans son explication la première fois du chapitre. Exemples : « au débit (colonne de gauche) », « lettrer (relier un paiement à sa facture) ».
- Dire que PILIQI fait ce qu'il ne fait pas. Dis clairement ce qui se passe hors de PILIQI (déposer la CA3, la liasse, la 2035, payer un impôt, déposer la DSN) : « Déposez-la sur …, puis notez-la ici ».
- Parler des protections internes de PILIQI, d'un accès de l'éditeur, d'un historique (« désormais », « nouveau »), d'un autre logiciel nommé, de magasins (dis « établissement »).
- Des phrases longues : 20 mots, deux phrases par case au plus en général. Le vouvoiement. L'apostrophe ’ et les guillemets « ».
- Modifier un autre fichier que tes chapitres. Aucun commit.

## Exactitude
Les écritures d'exemple sont équilibrées, avec les comptes que PILIQI emploie (règles CPT41 à CPT60 de `commun/ecritures-comptables.md`, `commun/plan-de-comptes-et-editions.md`, table des types de charge CHT32). Les exemples suivent la société Mobile Express de l'écran quand c'est possible (2027), avec des montants simples. Avec un comptable, dis ce que le propriétaire peut encore faire et ce que seul le comptable fait, selon la tenue choisie (CPT12 à CPT20).

## Réponse finale, courte
Les chapitres écrits avec leur nombre de champs, le résultat de verif.py, puis la liste des points que ni une règle ni un écran ne tranche (chemin introuvable, bouton absent, champ incompréhensible) : une ligne chacun, avec le numéro de l'écran ou de la règle.
