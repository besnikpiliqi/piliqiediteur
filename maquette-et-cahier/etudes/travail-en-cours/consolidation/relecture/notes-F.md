# Notes du rédacteur du groupe F (prix-et-tva.md partagé en prix-et-tva.md et tva-sur-la-marge.md, prix-et-tva-des-achats.md, achats-et-stock.md, paiements-et-avoirs.md, demandes-repetees.md, catalogue.md, documents-de-vente.md, devis.md, hebergement-chantiers-location.md, territoires-et-ventes-hors-de-france.md)

33 lignes réécrites, 5 supprimées, 10 ajoutées ; 28 lignes déplacées à l'identique vers tva-sur-la-marge.md (plus 17 lignes neuves : front matter, titre, introduction, renvoi). Scripts : consolidation/scripts-F/.

Choix du rédacteur (à juger) :
1. Partage de prix-et-tva.md : le bloc « TVA sur la marge » sorti d'un seul tenant vers tva-sur-la-marge.md (même `paths:` que prix-et-tva.md), au lieu du découpage proposé par la synthèse ; renvoi laissé dans prix-et-tva.md.
2. achats-et-stock.md non partagé (36 344 caractères).
3. S002 (cumul) : définition de « par cumul » de G1-31 ajoutée, avec une exception écrite par le rédacteur : la répartition des encaissements garde son propre ordre (renvoi à « TVA exigible et régimes de TVA ») ; la ligne du menu dit « chaque cumul arrondi ».
4. S003 : seconde moitié non écrite (« un établissement qui reçoit… par facture d'achat ou inventaire d'ouverture » contredit catalogue.md, qui refuse un fournisseur ayant le SIREN de la société). Le transfert entre établissements ne se lit plus qu'une fois (ligne « Transfert entre établissements », renvoi à societe-et-etablissements.md) ; quatre lignes neutralisées supprimées.
5. S041 : « voir aussi la ligne sur les biens expédiés depuis la Corse » retiré (relève de S010, loi à relire).
6. « Paiement en ligne (étape 11) » reste dans paiements-et-avoirs.md.
7. S248 appliqué aussi à paiements-et-avoirs.md, ligne « carte seule » (avec S252) ; S251 ou S252 appliqués aussi, hors de leur `ou`, à paiements-et-avoirs.md (« frais de Stripe », « Le compte Stripe de la société et celui d'un établissement ») et demandes-repetees.md (« Paiement en ligne »).
8. S016 (loi fausse) : pain et riz des DOM exonérés, pas 0 % (BOI-TVA-GEO-20-20, § 65) ; S018 cite le § 67.
9. H2 : ligne ajoutée dans documents-de-vente.md (un brouillon ne compte ni dans les tuiles « Ventes », ni dans un total, ni dans un graphique, seulement dans « À émettre »).
10. Citation convertie dans achats-et-stock.md : « societe-et-etablissements.md l. 96 » → ancre « aucun transfert de marchandises entre établissements » ; la citation cassée « paiements-et-avoirs.md l. 104 » retirée avec le transfert.

Risques signalés :
- S261 : l'exemple « OCC-2027-000045 » laisse croire à une numérotation par année, alors que le livre de police tient un numéro d'ordre continu par établissement.
- S016 et S018 : des ventes exonérées peuvent rendre la société « mixte » (prorata, charges-et-tva.md) : droit à déduction à vérifier.
- H2 : le libellé « À émettre » doit être celui de tableau-de-bord.md.
- Renvois approximatifs anciens : catalogue.md et paiements-et-avoirs.md citent « Documents de vente », « Devis signé hors de l'établissement » ; societe-et-etablissements.md cite « Documents de vente », « Devis à un particulier » : ces sections sont dans devis.md.
- Ligne à ajouter à CLAUDE.md : `| TVA sur la marge, suite de « Prix et TVA des ventes » : base et calcul objet par objet, dépôt-vente, option pour le régime général, globalisation et relevé de la marge globale | `tva-sur-la-marge.md` |` ; et tva-sur-la-marge.md dans le rappel des centimes entiers.
