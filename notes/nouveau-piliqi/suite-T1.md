# À ajouter aux corrections T1 de la maquette (relevé pendant la réécriture des règles)
- S105 : « Cet établissement n'est pas ouvert à votre compte » (app-etab.js:261, app-cabr2.js:362) peut révéler un autre établissement : dire « Page introuvable » pour un établissement d'une autre société, et pour un établissement de la société non ouvert au compte, la page « Cette page n'est pas ouverte à votre compte. » (à vérifier avec isolation).
- S21 : app-livre.js:270 montre une copie de la pièce d'identité jointe (JPG, PNG, HEIC) : PILIQI ne garde aucune copie de la pièce d'identité.
- S106 : version des règles en bas du menu de l'espace cabinet et de l'espace société, lien vers « Veille et mises à jour » (écran absent côté société).
- S102 : listes de l'établissement en cartes sur téléphone ; images téléphone à refaire.
- S57 : listes chargées par période ; une autre période ou la recherche dans toutes les périodes ouvre une nouvelle page.
- Q3 (éditeur) : app-cabr2.js montre encore la grille des graphiques au cabinet : à retirer (ni cabinet ni expert-comptable déclaré ne voient les graphiques).

# Points ouverts des règles d'argent (pour le relecteur TVA et caisse)
- CLAUDE.md « Ensuite plus rien ne s'arrondit » : exception de l'arrondi de la CA3 à l'euro (S16) ; « aucune TVA ne s'affiche en franchise en base » : ajouter l'activité exonérée (S96) ; rappels « ligne par ligne » et « jamais recalculer la TVA d'un total » : exceptions de la marge et de la globalisation.
- Base HT d'un encaissement de services : part TTC (facture-electronique.md, cumul par taux) et TVA (S19, prorata du TTC) : une seule répartition gardée ?
- Société sans cabinet lié : aucune période « déclarée » ; peut-elle noter ses déclarations faites hors de PILIQI (S94, S98) ?
- Exercice décalé (S15) : d'où vient le crédit de départ, où commence la chaîne ?
- Guyane et Mayotte dans TvaDeLaPeriode et la CA3 d'une société qui a d'autres établissements.
- Nature de charge par ligne (S18) : maquette à aligner (travaille par type).
- Recharges (débours) et ventes à distance (OSS) dans la CA3 : non tranché.
- Corse : taux appliqués à un bien livré depuis la métropole : mécanisme à concevoir.
- Modèle M6-b : ligne sur la marge dans les colonnes « PU HT » et « Total HT » : image à faire accepter.
- Acomptes : acompte sur devis avec ligne sur la marge, devis annulé après acompte (« rien n'est remboursé »), série du reçu d'acompte, écran absent de la maquette.
- Codes e-reporting de la marge (TMA1) à relire.
- societe-et-etablissements.md : régime « activité exonérée », régime daté, fin du simplifié (S15), alerte 1 100 000 € (S16), ligne 95 (S96) — confiés à l'agent société.
# Corrections maquette repérées (charges)
- app-real3.js : info-bulle « exigibilité des services viendra avec la comptabilité » contredit S19, S98.
- app-fin2.js : compteur sur le menu TVA (aucun menu n'affiche de nombre).
- Tableau de bord de l'établissement : un seul graphique ; S153 garde les dix-neuf.

# Points ouverts des règles de la société et des types (08/12)
- Vente à distance : l'année précédente (L. 232-16) que PILIQI ne voit pas ; seuil écrit en HT.
- Remboursement forfaitaire agricole : sous quel régime, quelle mention (pas L. 233-3).
- Taxe de séjour : fraction de centime avec les taxes additionnelles ; taxe proportionnelle des hébergements non classés ; état du logeur (R. 2333-51).
- Acomptes d'un chantier : quelle situation les déduit.
- Taux de la restauration et de l'hébergement dans les DOM : à relire.
- Ligne « travaux dans un logement » : comment elle se marque (fiche du service ?) dans la maquette.
- Texte de la certification du client (travaux à 10 % ou 5,5 %) : au lot, modèle de l'administration.
- Grands totaux perpétuels : place des débours, de la taxe de séjour et des dépôts de garantie.
- Guyane et Mayotte hors de la facture électronique et de l'e-reporting : à revérifier (DGFiP) avant le premier établissement de ces territoires.
- Rappels de CLAUDE.md à réécrire (textes proposés dans le compte rendu de l'agent société du 08/12) : « Produit », « Vocabulaire », propriétaire qui vend, produits suivis en stock et articles fabriqués, franchise et activité exonérée, exception 69.20Y du point 2.
