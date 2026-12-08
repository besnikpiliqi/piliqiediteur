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

# Points ouverts des règles des cabinets, des comptes et de l'isolation (08/12)
- Membres du cabinet dans l'établissement du cabinet : autorisations d'établissement que le propriétaire coche, jamais précochées ; graphiques (réservés à un administrateur ou un responsable), « Charges : ajouter », téléchargement et portée par établissement à préciser dans la maquette.
- Côté société : qui signe la lettre de mission (EF-M18-09) — décision de Claude à écrire avec les écrans du cabinet : le propriétaire, avec la double authentification ; qui dépose les pièces dans « Mon cabinet » : le propriétaire et l'administrateur de tous les établissements.
- Autorisation « Articles fabriqués : créer et modifier » : nom et règle de Claude (`comptes-et-equipe.md`), à montrer dans la maquette.
- Transmission de la propriété d'un cabinet complétée par analogie ; « Je vends moi-même ici » décochée à la transmission (décision de Claude).
- Attendent leur lot : page « Stock et occasions » de la société, échéancier du cabinet, lecteur externe, Z de caisse envoyé au cabinet chaque soir.
- `cahier/2` : RG-BD-05 « d'un client » (le cabinet relie son dossier à la fiche client de son propre établissement) ; `invitations_cabinet.type_activite` devient les établissements et activités choisis ; `controles_livre_cabinet` disparaît (S130).

# Points ouverts des règles des charges, des paiements et de la facture électronique (08/12, pour le relecteur TVA et caisse)
- Prorata de déduction : CIBS L. 223-11 et suivants non lus sur Légifrance ; prorata gardé exact (sans l'arrondi par excès de la doctrine) ; 0 % la première année sans vente ; option L. 223-15, secteurs distincts L. 223-16, exclusions L. 223-13 et L. 223-14 à relire au lot.
- Restauration sur place : prestation de services en droit, alors que `prix-et-tva.md` traite l'article fabriqué comme un bien (exigibilité, e-reporting).
- CA3 propre d'un cabinet (sans cabinet lié) : circuit non décrit.
- Remboursement forfaitaire agricole : valeur du menu des régimes ? mention ?
- Régime simplifié agricole : formulaire et calendrier à relire au lot L35.
- Autoliquidation du bâtiment : ligne de la CA3 et code AE à relire.
- Titres-restaurant : aucun plafond journalier codé.
- Dépôt de garantie : ne paie jamais un loyer impayé (choix strict).
- Société sans établissement dans un territoire de la TVA : réception par SUPER PDP sans inscription à l'annuaire à revérifier ; établissement d'une collectivité dont le siège est en métropole : ventes non transmises, à revérifier (DGFiP, SUPER PDP).
- Rappels de CLAUDE.md : régime de TVA des seuls établissements d'un territoire de la TVA ; jetons des dépôts de garantie ; TGCA dans le rappel des montants ; exception d'arrondi de l'état de la TGCA.

# Points ouverts des règles des collectivités d'outre-mer (08/12)
- Guyane et Mayotte, à étendre comme les trois collectivités (décision de Claude : oui, tout ce qui vaut « hors des territoires de la TVA ») : note de calcul, aucun aperçu de l'e-reporting, aides sur l'obligation de la caisse, aucun n° de TVA sur les documents, natures propres à la TVA non proposées, nature « Prestation à un professionnel établi dans un territoire de la TVA ».
- Non tranchés par l'étude : TVA sur la marge et « Objets d'occasion » à Saint-Martin et dans les établissements sans taxe ; mention de l'option pour les débits à Saint-Martin ; détaxe et deux taux de la restauration à Saint-Martin ; mise en page sans taxe à Saint-Barthélemy et Saint-Pierre-et-Miquelon ; mentions d'un export ou d'une nature hors champ depuis ces collectivités (exonération française qui n'y existe pas) ; l'avoir de Saint-Martin et la règle « Copie » ; refus par la base d'une vente sans n° TGCA.
