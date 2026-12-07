# À ajouter aux corrections T1 de la maquette (relevé pendant la réécriture des règles)
- S105 : « Cet établissement n'est pas ouvert à votre compte » (app-etab.js:261, app-cabr2.js:362) peut révéler un autre établissement : dire « Page introuvable » pour un établissement d'une autre société, et pour un établissement de la société non ouvert au compte, la page « Cette page n'est pas ouverte à votre compte. » (à vérifier avec isolation).
- S21 : app-livre.js:270 montre une copie de la pièce d'identité jointe (JPG, PNG, HEIC) : PILIQI ne garde aucune copie de la pièce d'identité.
- S106 : version des règles en bas du menu de l'espace cabinet et de l'espace société, lien vers « Veille et mises à jour » (écran absent côté société).
- S102 : listes de l'établissement en cartes sur téléphone ; images téléphone à refaire.
- S57 : listes chargées par période ; une autre période ou la recherche dans toutes les périodes ouvre une nouvelle page.
- Q3 (éditeur) : app-cabr2.js montre encore la grille des graphiques au cabinet : à retirer (ni cabinet ni expert-comptable déclaré ne voient les graphiques).
