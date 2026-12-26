import json, os
W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/'
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
def E(id, ecran, page, dossier, dep, depdos, compte, libelle, zone, raison, modeles, autres=None):
    chemin = depdos + '/' + dep + '.html'
    assert os.path.isfile(EC + chemin), chemin
    assert not os.path.exists(EC + dossier + '/' + page + '.html'), page
    return {'id': id, 'ecran': ecran, 'page_nouvelle': page, 'dossier': dossier,
            'depart': {'page': dep, 'chemin': chemin, 'compte': compte, 'libelle': libelle, 'menu': zone},
            'raison': raison, 'modeles_vus_par_un_autre_compte': modeles, 'autres_boutons': autres or []}
CDS = "Claire D., propriétaire du cabinet, passée dans l'administration de la société Cabinet Exemple (en-tête « Claire D. · Propriétaire · Cabinet Exemple », menu de REF-14)"
CDC = "Claire D., propriétaire du cabinet (espace du cabinet)"
lots = {}
lots['W25c'] = [
 E('W25c-1', "Page « Régime de TVA » de la société Cabinet Exemple, dans son administration, vue par Claire D. : même écran que celui de la société Lebrun (N3.1), avec les données de Cabinet Exemple (société d'expertise comptable à l'IS, prestations de services) ; aucun régime encore choisi, le choix à faire ; son bouton d'enregistrement mène à la page -apres (régime enregistré, l'étape cochée).",
   'R13.1-regime-de-tva-societe-du-cabinet', 'images-module-13', 'R13.1-accueil-proprietaire-etapes-depliees', 'images-module-13', CDC, 'Choisir le régime de TVA', 'contenu',
   "tva-exigible-et-regimes.md (régimes de TVA, choix avant toute opération réelle) ; ecrans.md (passage de la propriétaire du cabinet à l'administration de sa société)",
   ['03:N3.1-regime-de-tva', '26:N25.2-administration-societe-cabinet-vue-proprietaire', 'roles:REF-14-menu-proprietaire-administration-du-cabinet'],
   ['R13.1-accueil-cabinet-non-actif #35 et #36, R13.1-accueil-sans-dossier #35 (même libellé)']),
 E('W25c-2', "Page « Votre TVA avant PILIQI : avez-vous un crédit de TVA ? » (crédit de TVA de départ) de la société Cabinet Exemple, dans son administration, vue par Claire D. : même écran que N3.5 de la société Lebrun, rempli d'un exemple ; son bouton principal mène à la page -apres (réponse enregistrée).",
   'R13.1-credit-de-tva-de-depart-societe-du-cabinet', 'images-module-13', 'R13.1-accueil-proprietaire-etapes-depliees', 'images-module-13', CDC, 'Votre TVA avant PILIQI : avez-vous un crédit de TVA ?', 'contenu',
   "declaration-de-tva.md l. 19 ; prorata-et-credit-de-tva.md (crédit de TVA de départ)",
   ['03:N3.5-saisie-ou-modification-credit-tva-depart-societe', '03:N3.5-saisie-ou-modification-credit-tva-depart-societe-apres', '26:N25.2-administration-societe-cabinet-vue-proprietaire'],
   ['« Répondre » de R13.1-accueil-cabinet-non-actif #38']),
 E('W25c-3', "Page « Établissements » de l'administration de la société Cabinet Exemple, vue par Claire D. : la liste de ses établissements (au moins Lyon 2e, où il facture ses honoraires), comme la page des établissements d'une société.",
   'R13.5-etablissements-societe-du-cabinet', 'images-module-13', 'R13.5-identite-du-cabinet', 'images-module-13', CDC, 'Gérer dans l’administration', 'contenu',
   "societe-et-etablissements.md (établissements, SIRET) ; cabinets.md (le cabinet a au moins un établissement, où il facture ses honoraires)",
   ['25:N25.4-fiche-societe-validee-etablissements', '1b:N1.1-etablissements-indiquer-comme-principal', '26:N25.2-administration-societe-cabinet-vue-proprietaire']),
 E('W25c-4', "Page « Mon temps » de Claire D. dans l'espace du cabinet : même écran que celui d'Inès B. (N17.4), avec ses dossiers et sa semaine.",
   'R17.1-mon-temps-proprietaire-du-cabinet', 'images-module-17', 'R17.1-tva-noter-le-depot', 'images-module-17', CDC, 'Mon temps', 'menu',
   "missions-du-cabinet.md ou production-comptable-du-cabinet.md (temps passé, honoraires) : lire la règle de « Mon temps »",
   ['17:N17.4-mon-temps-saisie-et-semaine'], ['« Mon temps » du menu de R17.1-tva-dossier-non-lie et N17.1-tva-dossier-non-lie-apres-note-depot-ca3-etat-de']),
 E('W25c-5', "Page « Identification du client (vigilance) » du dossier 0719 SARL Boulangerie des Quais, étape 1 de la mise en place, vue par Claire D. : identification du client et de son bénéficiaire effectif, niveau de risque à choisir sans valeur précochée (« Faible », « Moyen », « Élevé ») avec la vigilance qui en suit montrée à côté, décision d'accepter la mission ; remplie d'un exemple ; son bouton d'enregistrement mène à -apres (étape 1 faite, « 1 sur 6 étapes faites »).",
   'R9.4-identification-du-client-vigilance', 'images-module-09', 'F9.4-dossier-du-cabinet-date-de-l-obligation', 'images-module-09', CDC, 'Vérifier l’identité', 'contenu',
   "equipe-du-cabinet.md l. 30 et lignes voisines (vigilance anti-blanchiment, conservation)",
   ['18:N18.2-revue-annuelle-vigilance-dossier', '18:N18.2-revue-annuelle-vigilance-dossier-apres']),
 E('W25c-6', "Page « Bilan d'ouverture » du dossier 0719 SARL Boulangerie des Quais, vue par Claire D. dans l'espace du cabinet : la société tenait sa comptabilité ailleurs, son premier exercice dans PILIQI s'ouvre par un bilan d'ouverture égal au bilan de clôture précédent, importé d'un FEC ou d'une balance, ou saisi, contrôlé équilibré, puis validé par le cabinet qui tient la comptabilité ; montrée avec une balance importée prête à valider ; son bouton « Valider » mène à -apres (écriture d'à-nouveaux au journal AN, étape 3 faite).",
   'R9.4-bilan-d-ouverture-du-dossier', 'images-module-09', 'F9.4-dossier-du-cabinet-date-de-l-obligation', 'images-module-09', CDC, 'Passer les écritures de création', 'contenu',
   "comptabilite-cloture-banque-et-tresorerie.md l. 24 à 28 (bilan d'ouverture)",
   ['11:N11.14-bilan-d-ouverture-apercu', '11:N11.14-bilan-d-ouverture-valider', '11:N11.14-bilan-d-ouverture-valide']),
]
CM = "C. Martin, expert-comptable déclaré de SAS Mobile Express"
lots['W25d'] = [
 E('W25d-1', "Fenêtre de lecture du paiement d'un rachat RB-NTE-2027-0412, dans le suivi des pièces du dossier, vue par Inès B. : la pièce d'achat du rachat avec, sous la même case, son paiement (montant, mode, date, référence et, en espèces, la caisse et sa clôture) ; lecture seule, « Fermer ».",
   'R14.1-fenetre-paiement-du-rachat', 'images-module-14', 'R14.1-suivi-des-pieces', 'images-module-14', "Inès B., membre du cabinet, collaboratrice comptable du dossier", 'RB-NTE-2027-0412', 'contenu',
   "cabinet-hors-des-etablissements.md l. 20 (le paiement d'un rachat se lit sur sa pièce d'achat, sous la même case)",
   ['14:R14.1-fenetre-rachat'], ['la même carte dans R14.1-fenetre-poser-une-question*, et dans N14.1-ventes-et-achats-suivi-des-pieces (Jean P.)']),
 E('W25d-2', "Page « TVA » de SARL Troc Multimédia vue par Jean P., expert-comptable déclaré, juste après « Noter la CA3 » : la CA3 du 3e trimestre 2027 notée (montant payé, crédit reporté), bandeau de réussite court ; même état que E17.1 (vu par le propriétaire), avec l'en-tête et le menu de Jean P.",
   'N14.2-tva-ca3-notee-vue-expert-comptable-declare', 'images-module-14', 'E14.2-noter-une-ca3', 'images-module-14', "Jean P., expert-comptable déclaré de SARL Troc Multimédia", 'Noter la CA3', 'contenu',
   "declaration-de-tva.md (noter une CA3 déposée) ; charges-et-tva.md (même écran pour la société et pour son comptable)",
   ['17:E17.1-tva-de-la-societe-ca3-notee-par-l-expert-comptable-declare'], ['« Noter la CA3 » de 17:F17.4-E14.2-noter-une-ca3 #24']),
 E('W25d-3', "Fenêtre « Contre-passer l'affectation » d'une opération déjà affectée de la banque de SAS Mobile Express, vue par C. Martin : même fenêtre que N11.7 (vue par le propriétaire), avec l'en-tête et le menu de C. Martin ; son bouton principal mène à -apres (l'opération revenue à affecter, l'écriture de contre-passation notée).",
   'N11.1-fenetre-contre-passer-l-affectation-expert-comptable', 'images-module-11', 'N11.1-banque-societe-vue-expert-comptable-declare-c-ma', 'images-module-11', CM, 'Contre-passer l’affectation', 'contenu',
   "comptabilite-cloture-banque-et-tresorerie.md (banque, rapprochement, lettrage, compte d'attente) : lire ce qui dit la contre-passation d'une affectation",
   ['11:N11.7-contre-passer-l-affectation'], ['« Contre-passer l’affectation » #26 et #29 de la même page']),
 E('W25d-4', "Fenêtre « Affecter un remboursement » à une opération de la banque de SAS Mobile Express, vue par C. Martin : même fenêtre que N11.7-affecter-un-remboursement (vue par le propriétaire), avec l'en-tête et le menu de C. Martin ; son bouton principal mène à -apres.",
   'N11.1-fenetre-affecter-un-remboursement-expert-comptable', 'images-module-11', 'N11.1-banque-societe-vue-expert-comptable-declare-c-ma', 'images-module-11', CM, 'Affecter', 'contenu',
   "paiements-et-avoirs.md (remboursement noté) ; comptabilite-cloture-banque-et-tresorerie.md (banque)",
   ['11:N11.7-affecter-un-remboursement'], ['« Affecter » #34 et #35 de la même page']),
]
lots['W25e'] = [
 E('W25e-1', "Fenêtre « Confirmer avec votre mot de passe » après « Enregistrer » du nom, dans le profil de N. Roux, vendeur : le nouveau nom écrit, le mot de passe actuel demandé ; son bouton principal mène à -apres (nom changé, bandeau de réussite court, « Un changement de nom ne réécrit aucun document déjà émis »).",
   'N10.9-fenetre-changer-le-nom', 'images-module-10', 'N10.9-mes-vehicules', 'images-module-10', "N. Roux, vendeur de l'établissement Montreuil · Croix-de-Chavaux", 'Enregistrer', 'contenu',
   "connexion-et-securite.md l. 53 (chacun change son nom, son adresse e-mail et son mot de passe en donnant son mot de passe actuel)",
   ['2b:P9-profil-membre-v2', '2b:P4-profil-mot-de-passe-v2'], ['« Enregistrer » #12 de N10.9-mes-vehicules-refus-format et N10.9-mes-vehicules-vide']),
 E('W25e-2', "Fenêtre « Confirmer avec votre mot de passe » après « Enregistrer » de l'adresse e-mail de contact, dans le profil de N. Roux : la nouvelle adresse de contact, le mot de passe actuel demandé ; son bouton principal mène à -apres (adresse de contact enregistrée ; un simple contact, qui ne sert pas à se connecter).",
   'N10.9-fenetre-changer-l-adresse-de-contact', 'images-module-10', 'N10.9-mes-vehicules', 'images-module-10', "N. Roux, vendeur", 'Enregistrer', 'contenu',
   "connexion-et-securite.md l. 53 et l. 54 (seules l'adresse de connexion du propriétaire et celle d'un expert-comptable de la société demandent une confirmation par lien)",
   ['2b:P9-profil-membre-v2', '2:P3-profil-changer-adresse'], ['« Enregistrer » #13 de N10.9-mes-vehicules-refus-format et N10.9-mes-vehicules-vide']),
 E('W25e-3', "Fiche du modèle « Coque cuir iPhone 15 » juste après « Détacher » : la déclinaison Bleu CCU-IP15-BLE détachée, le modèle n'a plus que ses autres déclinaisons, bandeau de réussite court ; la fiche, ses documents et son stock n'ont pas changé.",
   'N19.12-fiche-modele-detacher-apres', 'images-module-19', 'N19.12-fiche-modele-detacher', 'images-module-19', "K. Benali, responsable de l'établissement Paris 11e · Oberkampf", 'Détacher', 'contenu',
   "catalogue.md l. 52 (modèle et déclinaisons)", ['19:N19.12-fiche-modele']),
 E('W25e-4', "Menu du compte ouvert de J. Lambert, compte d'une inscription close : seulement « Télécharger mes données », « Votre profil » et « Déconnexion », par-dessus la page « Inscription close ».",
   'X1-inscription-close-menu-du-compte', 'images-module-2', 'X1-inscription-close', 'images-module-2', "J. Lambert, compte d'une inscription close de SARL Garage Lambert", 'JL J. Lambert Inscription close · SARL Garage Lambert', 'entete',
   "inscription-et-verification.md l. 50", ['26:E26.2-menu-du-compte-societe-ouvert', '2:P3-profil-inscription-close']),
 E('W25e-5', "Modèle répété « SAS Nettoyage Pro Est » juste après « Suspendre » : état « Suspendu », plus aucun brouillon préparé tant qu'il l'est, boutons « Reprendre » et « Arrêter », bandeau de réussite court.",
   'N6.14-modele-repete-suspendu', 'images-module-06', 'N6.14-modele-repete', 'images-module-06', "K. Benali, responsable de l'établissement Paris 11e · Oberkampf", 'Suspendre', 'contenu',
   "documents-de-vente.md l. 118 (un modèle répété se suspend, reprend ou s'arrête, et ne se supprime jamais)", ['06:N6.14-modele-repete']),
 E('W25e-6', "Confirmation « Arrêter ce modèle répété ? » (fenêtre) sur N6.14-modele-repete : ce que fait l'arrêt (plus aucun brouillon, les factures déjà préparées restent, il ne se supprime pas et ne reprend plus), « Annuler » et « Arrêter » ; son bouton « Arrêter » mène à -apres (état « Arrêté », lecture seule, bandeau court).",
   'N6.14-modele-repete-arreter', 'images-module-06', 'N6.14-modele-repete', 'images-module-06', "K. Benali", 'Arrêter', 'contenu',
   "documents-de-vente.md l. 118", ['06:N6.14-modele-repete']),
 E('W25e-7', "Caisse de Montreuil juste après « Appliquer 5 % » : la remise de fidélité inscrite sur le total, marquée « Fidélité », le total du ticket recalculé une fois, ligne par ligne.",
   'N6.16-remise-de-fidelite-appliquee', 'images-module-06', 'N6.16-remise-de-fidelite-proposee', 'images-module-06', "H. Perrin, responsable de l'établissement Montreuil · Croix-de-Chavaux", 'Appliquer 5 %', 'contenu',
   "catalogue.md l. 83 ; prix-et-tva.md (remise sur le total, répartie sur les lignes)", ['06:N6.16-remise-de-fidelite-proposee']),
 E('W25e-8', "Profil de S. Marchetti, expert-comptable de SAS Maison Ferrand, juste après « Terminer » la mise en service de la double authentification : « Double authentification : en service », codes de secours en service, bandeau de réussite court.",
   'N2-profil-expert-comptable-2fa-en-service', 'images-module-2', 'N2-fenetre-mettre-service-double-authentification-e-apres', 'images-module-2', "S. Marchetti, expert-comptable de SAS Maison Ferrand", 'Terminer', 'contenu',
   "connexion-et-securite.md l. 37 (un lot de codes n'est en service qu'après « Terminer »)", ['2b:P10-profil-expert-comptable-v2', '2b:P7-profil-2fa-en-service-v2']),
]
OB = "Opérateur B, opérateur de l'éditeur, pendant une ouverture d'accès à SAS Mobile Express (cadre rouge)"
lots['W25f'] = [
 E('W25f-%d' % (i + 1), "Page « %s » de SAS Mobile Express lue par Opérateur B dans le cadre rouge de l'ouverture : même bandeau rouge fixe et même cadre que N25.11-ouverte-cadre-rouge, contenu de la page « %s » de la société (celle que voit le propriétaire S. Haddad), en lecture seule : aucun bouton d'écriture, ni e-mail, ni téléchargement ; les boutons d'écriture de la page de la société n'y figurent pas." % (t, t),
   'N25.11-cadre-rouge-' + s, 'images-module-25', 'N25.11-ouverte-cadre-rouge', 'images-module-25', OB, t, 'menu',
   "administration-de-l-editeur.md l. 40 à 42 (l'ouverture vise l'espace de la société, qui ne montre que ses pages, en lecture seule, dans un cadre rouge)",
   ['25:N25.11-ouverte-cadre-rouge', m], ['« %s » du menu de N25.11-page-interdite' % t])
 for i, (t, s, m) in enumerate([('Charges', 'charges', '10:E10.1-charges-entete-et-tva-du-mois'), ('TVA', 'tva', '10:E10.3-tva-regularisation-et-retard'),
                                ('Paramètres fiscaux', 'parametres-fiscaux', '09:E9.9-parametres-fiscaux-rythme-de-l-e-reporting'), ('Identité', 'identite', '09:E9.9-identite-taille-de-l-entreprise')])
] + [
 E('W25f-5', "Page « Votre profil » d'Opérateur A, administrateur de l'éditeur, dans l'espace de l'éditeur : nom, identifiant, mot de passe, double authentification (exigée dans l'espace de l'éditeur), appareils et connexions ; en-tête et menu de l'espace de l'éditeur.",
   'N26.21-profil-operateur-editeur', 'images-module-26', 'N26.21-menu-compte-ouvert-vu-operateur-editeur', 'images-module-26', "Opérateur A, administrateur de l'éditeur", 'Votre profil', 'menu',
   "ecrans.md l. 75 ; connexion-et-securite.md (profil) ; administration-de-l-editeur.md (sécurité de son espace)",
   ['2b:P9-profil-membre-v2', '2b:P15-profil-appareils-connexions'])
]
for lot, ecrans in lots.items():
    json.dump({'lot': lot, 'ecrans': ecrans}, open(W + 'lots/%s.json' % lot, 'w'), ensure_ascii=False, indent=1)
    print(lot, len(ecrans))
