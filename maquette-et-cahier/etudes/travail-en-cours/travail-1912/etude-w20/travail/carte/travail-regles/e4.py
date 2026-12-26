CH='cabinet-hors-des-etablissements.md'
e(CH,40,'En « Tenue dans PILIQI », les écritures que le cabinet passe',"La « Tenue dans PILIQI » demande la fonction « Comptabilité » du client, et le lien « Votre comptable » ; sans « Comptabilité », la production du cabinet porte sur les seuls dossiers non liés.")
e(CH,44,'La comptabilité de la société en « Tenue dans PILIQI », son FEC',"Comptabilité, FEC et « Tenue par mon cabinet » seulement avec « Comptabilité » ; sans elle, export des écritures (QR8) et journaux de « Ventes et achats ».")
M='comptabilite.md'
e(M,16,'« Tenue dans PILIQI », par défaut',"« Par défaut » seulement avec « Comptabilité » ; sans elle, « Tenue hors de PILIQI ».")
e(M,21,'Dans le cabinet lié, depuis le dossier de ce client',"Ces gestes supposent « Votre comptable » et « Comptabilité » chez le client.")
L='2-base-de-donnees/lignes_facture_editeur.md'
e(L,26,'etablissement_id',"`etablissement_id` nul aussi pour les lignes forfait, fonction, plafond, compte, facture et au-delà ; renseigné pour l'établissement et sa caisse.")
e(L,51,'`lignes_facture_editeur_objet_connu`',"Contrainte à refaire : elle refuse tout nouveau type de ligne ; ajouter les objets de la carte et dire pour chacun si l'établissement est nul.")
e('isolation-et-lectures.md',42,'son abonnement, ses suspensions, les références de ses moyens de paiement',"Ajouter les fonctions, options et caisses datées de la société à ce qu'elle lit d'elle-même ; les lignes de facture d'une caisse visent leur établissement.")
e('isolation-et-lectures.md',79,'Abonnements (tâche de facturation du mois',"Nommer dans `abonnements.md` la lecture par la tâche du mois des fonctions datées et des périodes de caisse de la société traitée, filtrée par elle.")
P='production-comptable-du-cabinet.md'
e(P,16,'en « Tenue dans PILIQI », il tient la comptabilité de la société',"« Tenue dans PILIQI » et « Tenue par mon cabinet » demandent « Comptabilité » chez le client lié ; sans elle, pas de tenue d'un exercice de ce client.")
e(P,23,'« Tenue par mon cabinet » (décision de Claude, option recommandée)',"Ajouter la condition : le client a « Comptabilité » et « Votre comptable » ; « Comptabilité » retirée, la tenue finit (QR12).")
e(P,38,'En « Tenue par mon cabinet », les comptes annuels et la liasse remis',"Comptes annuels « de la société » seulement quand elle a « Comptabilité » (ou le cabinet les produit dans le dossier d'un client non lié).")
I='isolation-espace-de-la-societe.md'
e(I,51,'sur la page « Trésorerie », pour les mêmes personnes, les espèces des caisses',"Page « Trésorerie » : avec la fonction « Trésorerie » ; les espèces des caisses seulement pour les établissements qui ont ou ont eu une caisse.")
e(I,54,'la comptabilité de la société, dans son espace seulement',"Seulement avec « Comptabilité » ; sans elle, seul l'export des écritures se lit.")
e(I,73,'l\'onglet « Semaines à venir » de la « Trésorerie »',"Avec la fonction « Trésorerie » ; les charges de ces semaines seulement avec « Charges ».")
e('isolation-cabinets.md',21,'pour préparer la CA3 d\'un client lié',"Lecture permise seulement si le client a « TVA en temps réel » (avec « Charges ») et « Votre comptable » (QR9).")
e('2-base-de-donnees/etablissements.md',42,'les autorisations de vente et une caisse personnelle',"La caisse personnelle n'existe que si la caisse au comptoir de l'établissement est active ; la base doit garder les périodes d'activation datées de la caisse (table à créer, W27).")
idee_md='9-site-public/idees-des-pages.md'; idee_js='9-site-public/idees-des-pages.json'
e(idee_md,534,'**118. ',"Question close : au mois sans engagement, ou à l'année avec 15 % de moins (12 mois payés d'avance, non remboursés) ; les fonctions se retirent au mois suivant ou à la fin de l'année.")
e(idee_js,1462,'"texte":',"Idée 118 : question close (au mois sans engagement, ou à l'année −15 %).")
