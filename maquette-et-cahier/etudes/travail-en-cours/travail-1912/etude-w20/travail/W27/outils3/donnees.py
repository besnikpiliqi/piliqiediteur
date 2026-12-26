# Données du livrable W27 : écrans touchés par la caisse en option.
M24='images-module-24/'
MOB_ABO=('Mobile Express (S. Haddad, propriétaire)')
TABLE_ME=("Mobile Express : 245,00 → 345,00 € HT par mois ; TVA 42,70 → 56,40 € (53,00 € à 20 % sur 265,00 € et 3,40 € à 8,5 % sur 40,00 €) ; "
 "TTC prévu 287,70 → 401,40 € ; facture de novembre 000012 : 261,20 → 373,20 € HT, 308,12 → 437,19 € TTC ; facture d'octobre 000010 : 245,00 → 325,00 € HT, 294,00 → 390,00 € TTC ; "
 "reste dû après l'avoir 000011 (inchangé, −20,00 € HT, −24,00 € TTC) : 270,00 → 366,00 € ; factures de juin à septembre : 196,00 → 276,00 € HT, 235,20 → 331,20 € TTC")
existants=[]
def E(page,compte,changement,montants='Aucun montant ne change.',pages=None):
    d={'page':page,'compte':compte,'changement':changement,'montants':montants}
    if pages: d['pages']=pages
    existants.append(d)
# --- Site public
E('site-public/SP8-abonnements.html','Visiteur du site public',
  "Partie « Encaisser » de « dans chaque formule » : « Autant de caisses que vous voulez » devient « La caisse au comptoir, en option : tickets, caisses de vos vendeurs, ventes en attente et tables, 20 € HT par mois et par établissement » ; « Caisse sécurisée : ticket Z chaque jour… » reste, car le registre signé et les clôtures tiennent aussi les factures. Partie « Équipe » : « Chaque établissement chez lui : sa caisse, son stock, sa numérotation » devient « Chaque établissement chez lui : son stock, sa numérotation et, s'il en a une, sa caisse ». Simulateur « Vos options » : nouvelle rangée « Des caisses » (− +, de 0 au nombre d'établissements), sous « Des établissements en plus » ; son total change d'un geste sans appel au serveur. Tableau « Les formules, ligne par ligne » : nouvelle ligne « Option : chaque caisse · 20 € HT par mois » dans les quatre colonnes ; « E-reporting de votre caisse, chaque jour » devient « E-reporting de vos ventes aux particuliers, chaque jour ». « Au-delà de votre nombre » : « …leur réception et votre caisse continuent » devient « …leur réception et vos clôtures continuent ». Texte du principe : ajouter « chaque caisse, 20 € HT par mois ».",
  "Simulateur : chaque caisse ajoute 20,00 € HT (24,00 € TTC à 20 %) par mois ; à l'année, 17,00 € HT par mois, soit 204,00 € HT par an et par caisse. Les totaux de départ du simulateur restent ceux d'aujourd'hui, avec 0 caisse.")
E('site-public/SP1-accueil.html','Visiteur du site public',
  "« Quatre formules : 13 €, 25 €, 45 € ou 79 € HT par mois pour votre société, un établissement et 20 factures par mois compris » garde ses prix et ajoute « la caisse au comptoir en option, 20 € HT par mois et par établissement ». « Ma caisse, sécurisée dans chaque établissement / Tout établissement a sa caisse sécurisée… » devient « Vos ventes, sécurisées dans chaque établissement : registre signé, clôture et ticket Z chaque jour, avec ou sans caisse au comptoir ». « Chaque établissement a sa caisse, son stock… » devient « Chaque établissement a son stock, sa numérotation et, s'il vend au comptoir, sa caisse ». « L'abonnement d'une société : une ligne par établissement, jour par jour » devient « une ligne par établissement et par caisse, jour par jour ».")
E('site-public/SP2-ce-que-fait-piliqi.html','Visiteur du site public',
  "Bloc « Encaisser · Au comptoir comme à distance » : sous « Trouver, scanner, encaisser », ajouter « Avec l'option Caisse, 20 € HT par mois et par établissement. Sans elle, l'établissement facture et encaisse ses factures. » ; « La caisse demande une connexion » reste.")
E('site-public/SP4-caisse-securisee.html','Visiteur du site public',
  "Titre « Ma caisse est sécurisée, et je sais ce qui le prouve. » reste. « Tout établissement a sa caisse sécurisée, avec ses clôtures et son ticket Z, même quand la loi ne l'exige pas. » devient « Tout établissement a son registre sécurisé, avec ses clôtures et son ticket Z, même sans caisse au comptoir : vos factures, avoirs et paiements y sont signés. La caisse au comptoir est une option, 20 € HT par mois et par établissement. » ; la partie « L'attestation » reste (une attestation par établissement, avec ou sans caisse).")
E('site-public/SP5-pour-votre-activite.html','Visiteur du site public',
  "Restauration (« Sur place » ou « À emporter », tables, addition provisoire) : ajouter « avec l'option Caisse de l'établissement ». Hébergement : ajouter « Un hôtel qui ne vend qu'en facture n'a pas besoin de la caisse. » ; « La caisse demande une connexion » reste.")
E('site-public/SP10-aide-et-contact.html','Visiteur du site public',
  "« Que coûte PILIQI ? » : « L'abonnement compte vos établissements… » devient « L'abonnement compte votre formule, vos établissements en plus et vos caisses… ». « …avec les archives signées de chaque caisse » devient « …avec les archives signées de chaque établissement ».")
E('site-public/SP7-securite-et-donnees.html','Visiteur du site public',
  "« …avec les archives signées de chaque caisse » devient « …avec les archives signées de chaque établissement ».")
E('site-public/SP16-aide-enregistrer-un-paiement-recu.html','Visiteur du site public',
  "« …celui qui ne les accepte pas les retire dans les réglages de sa caisse » devient « …dans les moyens de paiement de l'établissement » ; ajouter « Sans caisse, un paiement en espèces se note sur la facture, au nom de qui le reçoit, dans le relevé « Hors des caisses ». »")
E(M24+'N24.9-apercu-pdf-version-conditions-generales.html','Propriétaire de Mobile Express (aperçu du PDF des conditions)',
  "Article du prix : après « 20 € HT par établissement en plus, 5 € HT par compte en plus », ajouter « 20 € HT par caisse, une caisse étant le comptoir d'un établissement, avec les caisses personnelles de ses vendeurs » ; article « Les jours comptés » : « chaque caisse compte pour les jours où elle est ouverte et son établissement ouvert ». Nouvelle version datée des conditions, acceptée avant la première caisse ouverte.")
E(M24+'E24.9-conditions-generales-abonnement.html','Propriétaire (page des conditions dans l\'espace de la société)',
  "À refaire sur les formules actuelles : la page dit encore « 49,00 € HT par établissement ouvert et par mois, tout compris : caisses, comptes… ». Elle reprend le texte du PDF N24.9, option Caisse comprise.",
  "49,00 € HT par établissement disparaît : prix des quatre formules et des options, dont 20 € HT par caisse.")
E(M24+'E24.9-conditions-changent-prix.html','Propriétaire de Maison Ferrand (C. Ferrand), dans la Complète (liée à un cabinet)',
  "« Le prix de l'abonnement passe à 54,00 € HT par établissement et par mois le 01/04/2028 · Prix fictif » devient « Le prix de la formule Complète passe à 84,00 € HT par mois le 01/04/2028 ; vos options, caisses comprises, ne changent pas. Vous pouvez résilier sans frais jusque-là. » ; « Ce qui change » ajoute « L'option Caisse : 20 € HT par mois et par établissement qui vend au comptoir. »",
  "54,00 € HT par établissement disparaît ; 84,00 € HT pour la Complète, comme N24.8 et EM24.11.")
# --- Inscription, premières étapes, validation
E(M24+'N24.11-premieres-etapes-votre-formule.html','Propriétaire de Brasserie du Quai (É. Garnier), avant la validation',
  "Bloc « Votre formule », sous les options : nouvelle ligne « Caisses : vous les choisissez à la validation de la société, établissement par établissement, 20 € HT par mois chacune. » ; « Votre abonnement dès la validation : 99,00 € HT (118,80 € TTC) par mois » devient « …par mois, sans caisse ».",
  "99,00 € HT (118,80 € TTC) reste : aucune caisse n'est encore choisie.")
E(M24+'E24.8-premieres-etapes-rien-n-est-facture.html','Propriétaire de Brasserie du Quai, avant la validation',
  "À refaire sur les formules actuelles : « Ensuite, 49,00 € HT par établissement ouvert et par mois · Prix fictif » devient « Ensuite, votre formule et vos options, et 20 € HT par mois pour chaque caisse que vous ouvrirez à la validation. »",
  "49,00 € HT disparaît.")
for n,cpt in [('E24.1-verification-validee-abonnement-proprietaire.html','Propriétaire de Brasserie du Quai'),('E24.1-verification-validee-abonnement-administrateur.html','Administrateur de tous les établissements de Brasserie du Quai (M. Bailly), sans bouton')]:
    E(M24+n,cpt,
      "« Votre abonnement commence » à refaire sur les formules actuelles (il dit « 49,00 € HT par établissement · Prix fictif ») : une ligne par prix, Formule Complète avec Brasserie du Quai (BRA), Établissement en plus Le Petit Quai (PQU), « Caisse · Brasserie du Quai » et « Caisse · Le Petit Quai » choisies à l'écran qui précède ; « Établissements comptés aujourd'hui : 2 » et « Caisses comptées aujourd'hui : 2 » ; première facture le 01/01/2028 pour les jours du 06/12 au 31/12. « Ce que la validation ouvre » : « Les tickets… » devient « Les factures, avoirs, paiements et devis numérotés de vos établissements, et les tickets de ceux qui ont leur caisse ».",
      "Par mois : 79,00 + 20,00 + 20,00 + 20,00 = 139,00 € HT, TVA 27,80 €, 166,80 € TTC. Première facture (26 jours sur 31) : 66,26 + 16,77 + 16,77 + 16,77 = 116,57 € HT, TVA 23,31 €, 139,88 € TTC.")
for n in ['N13.5-invitation-du-cabinet.html','N13.5-invitation-du-cabinet-votre-abonnement-commence.html']:
    E('images-module-13/'+n,'Personne invitée par Cabinet Exemple, futur propriétaire de Boulangerie des Quais',
      "La page de l'invitation, qui valide la société sans courrier, propose aussi les caisses : une case « Ouvrir la caisse » par établissement de l'invitation (Lyon 2e, Villeurbanne), non cochée, « 20 € HT par mois chacune » ; « Votre abonnement commence » montre leurs lignes.",
      "Avec la Complète et les 2 caisses : 99,00 → 139,00 € HT par mois, 118,80 → 166,80 € TTC ; première facture du 06/12 au 31/12 : 83,03 → 116,57 € HT, 99,64 → 139,88 € TTC.")
E('images-module-13/N13.5-invitation-du-cabinet-votre-abonnement-commence-sans-la-complete.html','Futur propriétaire de Boulangerie des Quais (Étendue)',
  "Mêmes lignes de caisse que la page avec la Complète.",
  "Par mois : 65,00 → 105,00 € HT, 78,00 → 126,00 € TTC ; première facture (26 jours sur 31) : 37,74 + 16,77 + 16,77 + 16,77 = 88,05 € HT (au lieu de 54,51), TVA 17,61 € (au lieu de 10,90), 105,66 € TTC (au lieu de 65,41).")
E(M24+'N24.14-changer-votre-formule-prendre-la-complete.html','Propriétaire de Boulangerie des Quais (E. Collin)',
  "« Vos options » : nouvelle ligne « Caisses : 2 (Lyon 2e, Villeurbanne) », chacune avec sa case ; le texte de la Simple « vendre, encaisser… » reste.",
  "« Dès aujourd'hui : 99,00 € HT par mois (118,80 € TTC), au lieu de 65,00 € HT » devient « 139,00 € HT par mois (166,80 € TTC), au lieu de 105,00 € HT ».")
# --- Établissements
E('images-module-1/A-creation-etape-4.html','Propriétaire (créer un établissement, récapitulatif)',
  "Sous le coût de l'établissement, ajouter « Sa caisse vous sera proposée après son contrôle au répertoire Sirene : 20 € HT par mois si vous l'ouvrez. »")
E(M24+'E24.5-creation-derniere-etape-apres-la-validation.html','Propriétaire de Maison Ferrand (Cave Ferrand · Terreaux, CAV)',
  "À refaire sur les formules actuelles : « 49,00 € HT par mois · Prix fictif » devient « Établissement en plus : 20 € HT par mois, au jour près » ; ajouter « Sa caisse vous sera proposée après son contrôle au répertoire Sirene : 20 € HT par mois de plus si vous l'ouvrez. » ; « Je vends moi-même ici : cochée » reste ; la ligne des numéros « TK-CAV-2027-000001 » devient « (tickets : avec sa caisse) ».",
  "49,00 € HT disparaît ; 20,00 € HT par mois pour l'établissement, 20,00 € HT pour sa caisse si elle s'ouvre.")
E(M24+'E24.5-creation-derniere-etape-avant-la-validation.html','Propriétaire de Maison Ferrand, avant la validation',
  "Ajouter « Sa caisse vous sera proposée à la validation de votre société. »")
E(M24+'E24.5-etablissements-compte-ce-mois.html','Propriétaire de Maison Ferrand',
  "La colonne de ce qui est compté ce mois dit aussi la caisse : « Caisse ouverte » ou « Sans caisse ».")
E('Lot : listes des établissements de Maison Ferrand','Propriétaire de Maison Ferrand (C. Ferrand)',
  "Chaque carte d'établissement montre « Caisse ouverte » (LYO, FDF) ou « Sans caisse » (MAR, GUS, SPM, CAV) ; une carte sans caisse a le bouton « Ouvrir la caisse », une carte avec caisse « Fermer la caisse », au propriétaire seul ; le filtre « Tout / Ouverts / Fermés » garde ses nombres.",
  'Aucun montant ne change.',
  [M24+'N24.5-liste-etablissements-maison-ferrand-apres-fermet.html',M24+'N24.5-liste-etablissements-maison-ferrand-apres-reouve.html',M24+'N24.5-liste-etablissements-maison-ferrand-avec-nouvel.html','images-module-1/A-etablissements.html'])
E(M24+'N24.5-liste-etablissements-maison-ferrand-avec-nouvel-2.html','Propriétaire de Maison Ferrand, avant la validation de la société',
  "Page d'avant la validation (« Rien n'est facturé avant la validation ») : aucune carte ne montre de caisse ni de bouton de caisse ; sous le message « Établissement créé », ajouter « Sa caisse vous sera proposée à la validation de votre société. »")
# --- Abonnement de Mobile Express
ABO_TXT=("« Votre abonnement » : « vos options : 4 établissements, 10 comptes et 180 factures en plus » devient « …4 établissements, 5 caisses, 10 comptes et 180 factures en plus ». "
 "« Ce mois-ci » : après chaque établissement, sa ligne « Caisse · [établissement] » : Paris 11e · Oberkampf, Montreuil · Croix-de-Chavaux et Vincennes · Château, 31 jours sur 31, 20,00 € à 20 % ; Créteil · Soleil, « 0 jour · fermé le 30/11/2027 » ; Saint-Denis · Centre, 31 jours sur 31, 20,00 € à 8,5 % ; Cayenne · Centre, 31 jours sur 31, 20,00 €, sans TVA. "
 "Ajouter sous « Un établissement en plus se compte au jour près » : « Une caisse aussi, les jours où elle et son établissement sont ouverts. » ; bouton « Changer votre formule et vos options » inchangé.")
ABO_MT=("Total HT prévu 245,00 → 345,00 € ; TVA 42,70 → 56,40 € (« 53,00 € à 20 % sur 265,00 € et 3,40 € à 8,5 % sur 40,00 € (Saint-Denis) ; Cayenne, sans TVA ») ; TTC prévu 287,70 → 401,40 € ; "
 "dernière facture 000012 : 308,12 → 437,19 € TTC, « facture de novembre : 373,20 € HT, dont 14 factures au-delà, 4,20 € HT » ; prochaine facture, montant prévu 401,40 € TTC.")
for n in ['N24.1-abonnement-actif.html','N24.1-abonnement-carte-expire.html','N24.1-abonnement-mandat-revoque.html','N24.1-abonnement-poste-reconnu.html','N24.1-abonnement-resiliation-a-venir.html','N24.1-abonnement-vue-de-l-administrateur.html']:
    E(M24+n,'Propriétaire de Mobile Express (S. Haddad) ; vue de l\'administrateur sans bouton' if 'administrateur' in n else 'Propriétaire de Mobile Express (S. Haddad)',ABO_TXT,ABO_MT)
E(M24+'N24.1-abonnement-baisse-a-venir.html','Propriétaire de Mobile Express',ABO_TXT,ABO_MT+" Bandeau : « votre abonnement passera à 235,00 € HT (275,70 € TTC) » devient « 335,00 € HT (389,40 € TTC) ».")
E(M24+'N24.1-abonnement-prix-annonce.html','Propriétaire de Mobile Express',ABO_TXT,ABO_MT+" Bandeau : « votre abonnement passe à 250,00 € HT » devient « 350,00 € HT ».")
E(M24+'N24.1-abonnement-suspension-annoncee.html','Propriétaire de Mobile Express',ABO_TXT,ABO_MT+" Reste dû de la facture 000010 : 270,00 → 366,00 €.")
for n in ['N24.1-abonnement-en-retard.html','N24.1-abonnement-paiement-echoue.html']:
    E(M24+n,'Propriétaire de Mobile Express',ABO_TXT,ABO_MT+" Facture d'octobre 000010 : 294,00 → 390,00 € TTC ; reste dû après l'avoir : 270,00 → 366,00 €.")
for n in ['N24.10-changer-votre-formule-fenetre.html','N24.10-changer-votre-formule-sous-la-complete.html','N24.10-changer-votre-formule-refus-poste-reconnu.html']:
    E(M24+n,'Propriétaire de Mobile Express',
      "Fenêtre « Changer votre formule et vos options » : dans « Vos options », nouvelle rangée « Caisses : 5, une par établissement qui vend au comptoir », qui se déplie en une case par établissement ouvert compté sur l'abonnement : Paris 11e · Oberkampf, Montreuil · Croix-de-Chavaux, Vincennes · Château, Saint-Denis · Centre et Cayenne · Centre, toutes cochées, chaque case « 20 € HT par mois » ; une case décochée devient une fermeture de caisse, avec la garde de la fenêtre « Fermer la caisse ». Le fond de page suit la page « Abonnement » ci-dessus. Le refus depuis un poste reconnu reste.",
      ABO_MT+" « Dès le 01/01/2028 : 235,00 € HT par mois (275,70 € TTC), au lieu de 245,00 € HT » devient « 335,00 € HT par mois (389,40 € TTC), au lieu de 345,00 € HT ».")
E(M24+'N24.13-passer-a-l-annee-fenetre.html','Propriétaire de Mobile Express',
  "Le fond de page suit la page « Abonnement ». Le texte de la fenêtre garde ses phrases.",
  ABO_MT+" « 2 499,00 € HT (2 934,54 € TTC) pour douze mois… au lieu de 2 940,00 € HT en douze mois : 441,00 € HT de moins » devient « 3 519,00 € HT (4 094,28 € TTC)… au lieu de 4 140,00 € HT en douze mois : 621,00 € HT de moins » (TVA 540,60 € à 20 % et 34,68 € à 8,5 %).")
for n in ['N24.3-fenetre-carte.html','N24.3-fenetre-code-incorrect.html','N24.3-fenetre-prelevement-sepa.html','N24.4-resilier-date-future.html','N24.4-resilier-fenetre.html','N24.4-resilier-refus-code.html','N24.4-resilier-refus-nom.html','N24.4-resilier-refus-poste-reconnu.html']:
    E(M24+n,'Propriétaire de Mobile Express','Fond de page : la page « Abonnement » ci-dessus ; la fenêtre ne change pas.',ABO_MT)
for n in ['N24.3-regler-maintenant-choix.html','N24.3-regler-maintenant-rien-a-payer.html','N24.3-regler-maintenant-virement.html']:
    E(M24+n,'Propriétaire de Mobile Express','Fond de page et fenêtre « Régler maintenant » : montants seulement.',ABO_MT+" Facture 000010 : 294,00 → 390,00 € TTC ; reste dû : 270,00 → 366,00 €.")
E(M24+'N24.6-facture-de-piliqi-deux-territoires.html','Propriétaire de Mobile Express',
  "Aperçu du PDF de la facture 000012 : après chaque ligne d'établissement, sa ligne « Caisse · [établissement] » avec son code, son territoire, sa période et « n sur 30 » : Paris 11e, Montreuil, Vincennes, Créteil, 30 sur 30, 20,00 € à 20 % ; Saint-Denis, du 12/11 au 30/11, 19 sur 30, 12,67 € à 8,5 % ; Cayenne, du 02/11 au 30/11, 29 sur 30, 19,33 €, « TVA non applicable, art. L. 211-92 du CIBS ». Liste des factures : montants de chaque mois.",
  "Total HT taxable à 20 % 229,20 → 309,20 € ; à 8,5 % 12,67 → 25,34 € ; hors TVA 19,33 → 38,66 € ; TVA à 20 % 45,84 → 61,84 € ; TVA à 8,5 % 1,08 → 2,15 € ; total HT 261,20 → 373,20 € ; TTC 308,12 → 437,19 € ; « Prélèvement SEPA de 437,19 € ». Liste : 000010 245,00 → 325,00 € HT, 294,00 → 390,00 € TTC, reste dû 366,00 € ; 000009 à 000006 196,00 → 276,00 € HT, 235,20 → 331,20 € TTC ; « Reste dû : 366,00 € TTC ».")
for n in ['N24.2-factures-de-piliqi-avec-factures-avoir-et-reste-du.html','N24.6-avoir-de-piliqi.html']:
    E(M24+n,'Propriétaire de Mobile Express',"Liste « Factures de PILIQI » : montants de chaque mois ; l'avoir 000011 garde ses lignes (l'établissement Créteil compté deux fois, jamais sa caisse).",
      "000012 261,20 → 373,20 € HT, 308,12 → 437,19 € TTC ; 000010 245,00 → 325,00 € HT, 294,00 → 390,00 € TTC ; 000009 à 000006 196,00 → 276,00 € HT, 235,20 → 331,20 € TTC ; « Reste dû : 270,00 € TTC » devient « 366,00 € TTC » ; dans l'avoir, « passe de 294,00 € à 270,00 € » devient « passe de 390,00 € à 366,00 € ».")
E('Lot : e-mails et pages qui citent une facture de PILIQI de Mobile Express','Propriétaire de Mobile Express ; administrateur de tous les établissements',
  "Montants seulement, selon la table de Mobile Express.",TABLE_ME,
  [M24+'EM24.1-email-votre-facture-carte.html',M24+'EM24.1-email-votre-facture-prelevement.html',M24+'EM24.2-email-paiement-refuse.html',M24+'EM24.3-email-facture-en-retard.html',M24+'EM24.4-email-rappel-facture-carte.html',M24+'EM24.4-email-rappel-facture.html',M24+'EM24.5-email-mise-en-demeure.html',M24+'N24-confirmation-verifie-apres-appel-alerte.html',M24+'N24.8-prelevement-rejete.html',M24+'N24.8-suspension-annoncee.html',M24+'N24.8-changement-de-prix.html',M24+'N24.8-sans-moyen.html',M24+'N24.9-paiement-en-cours-de-confirmation.html',M24+'E24.6-a-faire-retard-et-suspension.html',M24+'E24.6-a-faire-vue-de-l-administrateur.html',M24+'E24.6-a-faire-changement-de-prix.html',M24+'E24.11-journal-d-audit-abonnement.html','images-module-25/E25.1-journal-d-audit-actes-de-l-editeur.html','images-module-25/E25.1-journal-d-audit-intervention-de-l-editeur.html','images-module-26/E26.6-journal-d-audit-heure-repetee.html'])
E(M24+'EM24.11-email-le-prix-change.html','Comptes de Mobile Express qui lisent l\'abonnement',"Montants seulement.","« votre abonnement passe de 245,00 € HT à 250,00 € HT par mois » devient « de 345,00 € HT à 350,00 € HT » ; le prix de la Complète (79,00 → 84,00 € HT) ne change pas.")
E(M24+'EM24.15-email-formule-ou-options-changees.html','Propriétaire',"L'e-mail « Votre abonnement change » nomme aussi une caisse ouverte ou fermée : « Caisse de [établissement] ouverte le JJ/MM/AAAA : 20 € HT par mois. »")
E('Lot : facture de PILIQI de Mobile Express importée en charge','Propriétaire de Mobile Express',
  "La facture 000012 dans « À attribuer » et son import en charge de « Toute la société » : ses montants par taux.",
  "TTC 308,12 → 437,19 € ; base à 20 % 229,20 → 309,20 €, TVA 45,84 → 61,84 € ; base à 8,5 % 12,67 → 25,34 €, TVA 1,08 → 2,15 € ; hors TVA 19,33 → 38,66 €.",
  [M24+'E24.7-a-attribuer-facture-de-piliqi.html',M24+'E24.7-a-attribuer-importer-en-charge-de-toute-la-societe.html',M24+'E24.7-a-attribuer-sans-le-bouton.html','images-module-1d/images-module-24-E24.7-importer-en-charge-facture-de-piliqi.html'])
# --- Atelier Morel (une caisse à Grands Champs, ATM)
E('Lot : abonnement d\'Atelier Morel (une caisse à Grands Champs)','Propriétaire d\'Atelier Morel (J. Morel) ; administrateur',
  "Ligne « Caisse · Atelier Morel · Grands Champs » sous la formule ; « votre option : 1 compte en plus » devient « vos options : 1 caisse et 1 compte en plus ».",
  "84,00 → 104,00 € HT par mois ; factures H3M8WQ5R2NXV7D4P-000009 et -000010 : 100,80 → 124,80 € TTC chacune ; -000011 (du 01 au 13/11, 13 jours sur 30) : 36,40 → 45,07 € HT, 43,68 → 54,08 € TTC ; reste dû 245,28 → 303,68 €. Les mois résiliés ou suspendus restent à 0,00 €.",
  [M24+'N24.1-abonnement-suspendue-pour-impaye.html',M24+'N24.1-abonnement-resiliee.html',M24+'N24.1-abonnement-suspendue-par-l-editeur.html',M24+'N24.5-reactiver-fenetre.html',M24+'N24.5-reactiver-refus-societe-effacee.html',M24+'N24.5-reactiver-refus-societe-revoquee.html',M24+'EM24.5-email-mise-en-demeure-resolution.html',M24+'EM24.6-email-societe-suspendue-pour-impaye.html',M24+'EM24.7-email-societe-de-nouveau-active.html',M24+'E24.2-societe-suspendue-pour-impaye-proprietaire.html',M24+'E24.2-societe-suspendue-pour-impaye-administrateur.html',M24+'E24.3-societe-resiliee-factures-et-reactivation.html'])
# --- Formule propre (Logistique Rivage, sans caisse)
for n in ['N24.1-abonnement-formule-propre.html','N24.10-changer-votre-formule-formule-propre.html']:
    E(M24+n,'Propriétaire de Logistique Rivage (C. Delmas)',
      "« Votre formule propre » : nouvelle ligne « Option « caisse » : 20,00 € HT par mois » ; « Ce mois-ci » : « Caisses : aucune » ; dans la fenêtre, la rangée « Caisses : 0 », une case par établissement, aucune cochée. L'entrée « Les caisses » du menu de la société disparaît (aucune caisse).",
      "320,00 € HT par mois reste : aucune caisse.")
for n in ['N25.21-ecrire-formule-propre.html','N25.21-geste-formule-propre-en-attente.html','N25.21-geste-formule-propre-refus-meme-operateur.html']:
    E('images-module-25/'+n,'Opérateurs de l\'éditeur (geste à deux)',
      "Nouveau champ « Prix de l'option « caisse » : 20,00 € HT par mois », avec ceux des options établissement et compte, et dans « Après » : « caisse, 20,00 € HT ».")
# retirer du lot de Mobile Express les pages sans montant d'abonnement
for d in existants:
    if d.get('pages') and d['page'].startswith('Lot : e-mails et pages qui citent'):
        d['pages']=[p for p in d['pages'] if not p.endswith(('N24.8-changement-de-prix.html','N24.8-sans-moyen.html','E24.6-a-faire-changement-de-prix.html'))]
E(M24+'E24.6-a-faire-changement-de-prix.html','Propriétaire de Mobile Express',
  "À refaire sur les formules actuelles : « Il passe à 54,00 € HT par établissement et par mois · Prix fictif » devient « Le prix de la formule Complète passe à 84,00 € HT par mois le 01/04/2028 ; vos options, caisses comprises, ne changent pas. »",
  "54,00 € HT par établissement disparaît ; 84,00 € HT pour la Complète, comme N24.8 et EM24.11.")
# --- Espace de l'éditeur
E('images-module-25/N25.16-vue-du-mois.html','Administrateur de l\'éditeur (Opérateur A)',"Montants seulement.",
  "Mobile Express 000012 : 308,12 → 437,19 € TTC ; 000010 : 294,00 → 390,00 € TTC ; Maison Ferrand R2H7KD5W9CL4P8NA-000011 : 199,70 → 245,40 € TTC (caisses de Lyon · Les Halles, 24,00 € TTC, et de Fort-de-France, 21,70 € TTC) ; Cabinet Exemple C3K7PW5N9QTX2D8H-000012 : 103,20 € TTC, inchangé (aucune caisse).")
E('Lot : factures de Mobile Express vues par l\'éditeur','Opérateurs de l\'éditeur',"Montants seulement ; l'aperçu de la facture reçoit les lignes « Caisse · [établissement] ».",
  "294,00 → 390,00 € TTC ; reste dû 270,00 → 366,00 € ; aperçu de 000012 comme N24.6.",
  ['images-module-25/N25.16-avoir-de-piliqi.html','images-module-25/N25.16-facture-de-piliqi.html','images-module-25/N25.16-virement-recu.html'])
E('images-module-25/N25.4-fiche-societe-validee-abonnement.html','Administrateur de l\'éditeur',
  "Nouvelle ligne sous les établissements : « Caisses : 5 ouvertes » (sans montant, la fiche n'en montre aucun).")
E('images-module-25/N25.18-statistiques-territoires.html','Administrateur de l\'éditeur',
  "Nouvelle colonne « Avec une caisse » dans « Établissements par territoire et par activité », comptée comme les autres (« moins de 10 » sous 10, aucun nombre par société).")
# --- Menus de l'espace de la société : « Les caisses »
E('Lot : « Les caisses » retiré du menu d\'une société qui n\'a aucune caisse','Propriétaire et administrateur de Hôtel des Tilleuls (S. Renaud), de Logistique Rivage, et de Brasserie du Quai avant sa validation',
  "L'entrée « Les caisses » du menu de l'espace de la société disparaît tant qu'aucun établissement n'a sa caisse ; le reste du menu ne bouge pas.",'Aucun montant ne change (Hôtel des Tilleuls garde 846,60 € HT par an ; Logistique Rivage 320,00 € HT par mois).',
  None)
# --- Panneau d'un établissement qui garde sa caisse
E('Lot : bulle de « Je vends moi-même ici »','Propriétaire dans « Équipe de l\'établissement » (Lyon · Les Halles, Montreuil) ; création et nomination d\'un compte',
  "La bulle « Cochée, elle vous donne ici les autorisations de vente (…) et une caisse personnelle. » devient « (…) et, si l'établissement a sa caisse, une caisse personnelle. » ; « Elle se décoche quand votre caisse personnelle est fermée » reste. Rien d'autre ne change : ces établissements gardent leur caisse.",
  'Aucun montant ne change.',None)
# --- Espace du cabinet : seulement relevé ici, dessin au lot W28
E('Lot : écrans du cabinet qui montrent une caisse (dessin au lot W28)','Propriétaire de Cabinet Exemple (Claire D.) ; membres du cabinet',
  "Un cabinet n'a jamais de caisse : son panneau perd « Caisse », « Les caisses » et « Réglages de la caisse » ; « Je vends moi-même ici » ne donne plus de caisse personnelle ; « Les caisses » quitte le menu de l'administration du cabinet ; « Changer votre formule et vos options » du cabinet n'a pas la rangée « Caisses ». Le nom de « Clôtures de caisse » et de « Caisse sécurisée » dans son panneau est une question. Ses pages d'abonnement ne changent pas.",
  "Aucun montant ne change : Cabinet Exemple n'a aucune ligne de caisse (103,20 € TTC en novembre, inchangé).",None)
nouveaux=[]
def N(nom,depart,compte,bouton,modele,regle): nouveaux.append({'nom':nom,'depart':depart,'compte':compte,'bouton':bouton,'modele':modele,'regle':regle})
N('images-module-24/N24.15-validation-ouvrir-la-caisse-de-vos-etablissements.html','images-module-2/K1-code-saisie.html (et K4-code-mot-de-passe.html)','Propriétaire de Brasserie du Quai (É. Garnier), qui vient de saisir le code',
  '« Valider » du code du courrier ; ensuite « Continuer », qui mène à E24.1-verification-validee-abonnement-proprietaire.html',
  'E24.1-verification-validee-abonnement-proprietaire.html (cartes) et les cases de N24.10-changer-votre-formule-fenetre.html',
  "Titre « Vos établissements vendent-ils au comptoir ? ». Une ligne par établissement contrôlé (Brasserie du Quai · BRA, Le Petit Quai · PQU) avec la case « Ouvrir la caisse », non cochée, et « 20 € HT par mois » ; texte : « La caisse sert à vendre au comptoir : tickets, caisses de vos vendeurs, ventes en attente et tables. Sans caisse, l'établissement facture, encaisse ses factures et garde ses clôtures et son registre sécurisé. Vous l'ouvrirez ou la fermerez plus tard dans « Établissements ». » ; total du mois mis à jour d'un geste sans appel au serveur ; « Continuer ». Exemple : les deux cases cochées.")
N('images-module-24/N24.15-validation-ouvrir-la-caisse-aucune-cochee.html','N24.15-validation-ouvrir-la-caisse-de-vos-etablissements.html','Propriétaire de Brasserie du Quai','« Continuer » sans aucune case','N24.15-validation-ouvrir-la-caisse-de-vos-etablissements.html',
  "Même écran, aucune case cochée : « Aucune caisse : vos établissements facturent. » ; E24.1 montre alors « Caisses comptées aujourd'hui : 0 ».")
N('images-module-24/EM24.17-email-votre-societe-est-validee.html','Envoi automatique à la validation','Propriétaire de Brasserie du Quai','—','EM24.15-email-formule-ou-options-changees.html',
  "L'e-mail de la validation, qu'aucune page ne montre encore : formule, établissements comptés, caisses ouvertes, chaque ligne HT et TTC par mois (139,00 € HT, 166,80 € TTC), date de la première facture (01/01/2028) et version des conditions acceptées.")
N('images-module-24/N24.16-a-faire-ouvrir-la-caisse-nouvel-etablissement.html','Tableau de bord de l\'espace de la société de Maison Ferrand (À faire)','Propriétaire de Maison Ferrand (C. Ferrand)',
  'Carte « À faire », rangée « En attente », boutons « Ouvrir la caisse » et « Pas de caisse ici »','E24.6-a-faire-moyen-de-paiement.html',
  "Après le contrôle concluant de Cave Ferrand · Terreaux (CAV) au répertoire Sirene : « Cave Ferrand · Terreaux est contrôlé. Vend-il au comptoir ? Sa caisse coûte 20 € HT par mois. » ; « Ouvrir la caisse » ouvre la fenêtre N24.17 ; « Pas de caisse ici » ferme la carte, l'établissement restant ouvrable plus tard dans « Établissements ».")
N('images-module-24/N24.16-a-faire-ouvrir-la-caisse-vue-de-l-administrateur.html','Tableau de bord de l\'espace de la société de Maison Ferrand','Administrateur de tous les établissements de Maison Ferrand',
  'Aucun bouton','N24.16-a-faire-ouvrir-la-caisse-nouvel-etablissement.html',"Même carte, sans bouton : « Seul le propriétaire ouvre une caisse. »")
N('images-module-26/N26.23-cloche-ouvrir-la-caisse-nouvel-etablissement.html','Cloche de l\'espace de la société','Propriétaire de Maison Ferrand',
  'Carte de la cloche « Cave Ferrand · Terreaux est contrôlé : ouvrir sa caisse ? », qui mène à la carte de l\'« À faire »','N26.20-cloche-ouverte-avec-sa-carte-vue-fontaine-admini.html',
  "Une carte par établissement contrôlé qui n'a ni caisse ni « Pas de caisse ici ».")
N('images-module-24/N24.17-fenetre-ouvrir-la-caisse.html','« Établissements » (bouton « Ouvrir la caisse » d\'une carte sans caisse), « À faire » N24.16 ou « Changer votre formule et vos options »','Propriétaire de Maison Ferrand',
  '« Ouvrir la caisse »','N24.13-passer-a-l-annee-fenetre.html (fenêtre avec code de double authentification)',
  "Fenêtre « Ouvrir la caisse de Cave Ferrand · Terreaux » : prix « 20,00 € HT par mois, au jour près : 11,61 € HT pour les 18 jours qui restent en décembre (ouverte le 14/12/2027) » ; ce qu'elle ouvre (page « Caisse », caisses personnelles, ventes en attente, tables, réglages de la caisse) ; code de l'application d'authentification ; « Annuler », « Ouvrir la caisse ». Jamais depuis un poste reconnu (« L'abonnement ne se gère pas depuis un poste reconnu. ») ; geste avec son jeton, au journal d'audit ; e-mail EM24.15.")
N('images-module-24/N24.18-fenetre-fermer-la-caisse.html','« Établissements » (bouton « Fermer la caisse ») ou « Changer votre formule et vos options » (case décochée)','Propriétaire de Mobile Express',
  '« Fermer la caisse »','N24.17-fenetre-ouvrir-la-caisse.html',
  "Fenêtre « Fermer la caisse de Vincennes · Château » : « Elle reste comptée jusqu'à la fin d'aujourd'hui. Les tickets, les clôtures et le registre restent lisibles et se téléchargent. Rouvrir la caisse reprend la même numérotation des tickets. » ; code de double authentification ; « Fermer la caisse ».")
N('images-module-24/N24.18-fenetre-fermer-la-caisse-refus.html','N24.18-fenetre-fermer-la-caisse.html','Propriétaire de Mobile Express','« Fermer la caisse »','N24.4-resilier-refus-code.html',
  "Refus dans la fenêtre : « Fermez d'abord les caisses personnelles ouvertes (2), encaissez ou abandonnez les ventes en attente (1) et les tables ouvertes (0). »")
N('images-module-06/N6.17-menu-etablissement-sans-caisse-responsable.html','Choix de l\'établissement Logistique Rivage · Lyon · Vaise (LYV)','Responsable de Lyon · Vaise',
  'Entrée « Tableau de bord »','REF-6-menu-proprietaire-panneau-de-montreuil.html (menu de référence)',
  "Menu sans « Caisse », « Ma caisse », « Les caisses », « Réglages de la caisse », ventes en attente ni tables ; « Clôtures de caisse » (nom à trancher), « E-reporting » et « Caisse sécurisée » restent ; « Moyens de paiement » entre dans les réglages de l'établissement.")
N('images-module-06/N6.17-menu-etablissement-sans-caisse-vendeur.html','Choix de l\'établissement Lyon · Vaise','Vendeur de Lyon · Vaise','Entrée « Factures »','N6.17-menu-etablissement-sans-caisse-responsable.html',"Menu d'un vendeur sans « Caisse » ni « Ma caisse ».")
N('images-module-11/E11.7-tableau-de-bord-etablissement-sans-caisse.html','Menu « Tableau de bord » de Lyon · Vaise','Responsable de Lyon · Vaise',
  'Raccourcis « Nouvelle facture », « Nouveau devis », « Facture d\'achat » (sans « Caisse »)','images-module-11/E11.1-tableau-de-bord-d-un-etablissement.html',
  "Bloc « Aujourd'hui » sans « Caisses ouvertes » ni panier moyen des tickets : factures du jour, encaissé par mode, à encaisser ; « À faire » sans entrée de caisse ; aucune mention de prix : « Cet établissement n'a pas de caisse. Seul le propriétaire l'ouvre. »")
N('images-module-06/N6.18-moyens-de-paiement-etablissement-sans-caisse.html','Réglages de l\'établissement de Lyon · Vaise','Responsable de Lyon · Vaise',
  'Onglet « Moyens de paiement »','images-module-06/N6.4-reglages-de-la-caisse.html',
  "Seulement « Moyens de paiement acceptés » (espèces toujours acceptées, carte, chèque, virement, titres-restaurant, chèques-vacances) ; ni ticket de 80 mm, ni fond de caisse, ni tables.")
N('images-module-06/N6.19-paiement-especes-sans-caisse.html','Fiche d\'une facture de Lyon · Vaise ou « Paiements » → « Nouveau paiement »','Vendeur ou responsable de Lyon · Vaise',
  '« Encaisser » ou « Nouveau paiement », mode « Espèces »','images-module-06/E6.11-paiement-refus-especes.html',
  "Mode « Espèces » permis sans caisse : « Noté à votre nom, dans le relevé « Hors des caisses ». » ; refus au-delà de 1 000 € TTC, comme E6.11 (code monétaire et financier, L. 112-6).")
N('images-module-06/N6.20-releve-hors-des-caisses.html','« Paiements » de Lyon · Vaise, filtre « Espèces »','Responsable de Lyon · Vaise',
  'Onglet « Hors des caisses »','images-module-06/E6.6-releves-aucune-caisse.html',
  "Liste des espèces notées hors d'une caisse, par jour et par compte, avec leur total ; elles entrent dans la clôture du jour de l'établissement.")
N('images-module-06/N6.21-clotures-etablissement-sans-caisse.html','Menu « Clôtures de caisse » de Lyon · Vaise','Responsable de Lyon · Vaise',
  'Ligne d\'une journée','images-module-06/F6.1-clotures-chaque-jour.html (liste) et images-module-06/E6.7-fiche-cloture-contenu.html (fiche)',
  "Clôture du jour sans rubrique « Tickets » : factures, avoirs, paiements par mode (dont « Hors des caisses »), grands totaux, ticket Z de la journée.")
N('images-module-1/B-equipe-etablissement-sans-caisse.html','« Équipe de l\'établissement » de Lyon · Vaise','Propriétaire de Logistique Rivage (C. Delmas)',
  'Case « Je vends moi-même ici »','images-module-1/B-equipe.html',
  "Bulle : « Cochée, elle vous donne ici les autorisations de vente (créer et émettre une facture, enregistrer un encaissement, utiliser un bon d'avoir) » ; sans caisse personnelle ; « Autorisations 12 sur 40 » : sans les autorisations de la caisse (ouvrir et fermer sa caisse, compter, ventes en attente, tables).")
N('images-module-08/N8.13-recevoir-un-depot-sans-caisse.html','Contrat de location d\'un établissement sans caisse','Vendeur ou responsable','« Recevoir le dépôt »','images-module-08/N8.9-recevoir-un-depot-caisse-fermee.html',
  "Dépôt de garantie en espèces noté hors des caisses, au nom de qui le reçoit ; les autres modes comme aujourd'hui.")
N('site-public/SP11-demonstration.html (nouvelle entrée de « Qui regarde »)','Page « Démonstration »','Visiteur','« Responsable de Lyon · Vaise (sans caisse) »','SP11-demonstration.html',
  "La démonstration ajoute un établissement sans caisse : Logistique Rivage · Lyon · Vaise, données fixes et justes avec les pages N6.17 à N6.21 et E11.7.")
N('images-module-24/E24.5-fermer-un-etablissement-avec-sa-caisse-fenetre.html','« Établissements » de Maison Ferrand, carte de Fort-de-France (FDF)','Propriétaire de Maison Ferrand',
  '« Fermer l’établissement »','images-module-24/E24.5-fermer-un-etablissement-fenetre.html',
  "Même fenêtre que celle de Marigot (sans caisse), pour un établissement qui a sa caisse : « Sa caisse aussi cesse d'être comptée après le dernier jour compté ; fermez d'abord les caisses personnelles ouvertes. Elle sera de nouveau comptée à la réouverture. » ; payée à l'année : « Sa caisse reste payée jusqu'à la fin de l'année payée, sans remboursement. »")
N('images-module-24/N24.19-etablissements-caisse-ouverte-ou-sans-caisse.html','« Établissements » de l\'espace de la société de Maison Ferrand','Propriétaire de Maison Ferrand','Puces « Caisse ouverte » / « Sans caisse » et boutons « Ouvrir la caisse » / « Fermer la caisse »','images-module-24/N24.5-liste-etablissements-maison-ferrand-avec-nouvel.html',
  "Variante de la liste après l'ouverture de la caisse de Cave Ferrand · Terreaux : sa carte passe « Caisse ouverte · depuis le 14/12/2027 ».")
fictifs=[]
def F(societe,etab,caisse,pages,raison,effet): fictifs.append({'societe':societe,'etablissement':etab,'caisse':caisse,'pages_qui_montrent_une_caisse':pages,'raison':raison,'effet':effet})
G='Garde sa caisse ouverte'
F('SAS Mobile Express','MTR Montreuil · Croix-de-Chavaux',G,873,'Vente au comptoir, tickets, caisses personnelles, relevés','Ligne de caisse sur les pages de l\'abonnement (20,00 € à 20 %)')
F('SAS Mobile Express','PAR Paris 11e · Oberkampf (siège)',G,25,'Ventes en attente, tickets','Ligne de caisse (20,00 € à 20 %)')
F('SAS Mobile Express','VIN Vincennes · Château',G,15,'« Ma caisse » de ses vendeurs','Ligne de caisse (20,00 € à 20 %)')
F('SAS Mobile Express','SDE Saint-Denis · Centre (La Réunion)',G,1,'Menu avec « Caisse »','Ligne de caisse (20,00 € à 8,5 % ; 12,67 € en novembre)')
F('SAS Mobile Express','CAY Cayenne · Centre (Guyane)',G,1,'Menu avec « Caisse »','Ligne de caisse (20,00 €, sans TVA ; 19,33 € en novembre)')
F('SAS Mobile Express','CRS Créteil · Soleil (fermé le 30/11/2027)',G,0,'Vu seulement sur l\'abonnement ; ouvert en novembre','Caisse comptée jusqu\'au 30/11, 0 jour en décembre')
for code,nb,why in [('VGO Vannes · Hôtel du Golfe (Hébergement)',62,'Menu avec « Caisse »'),('RRN Rennes · Rénovation (Chantiers)',56,'Tickets TK-RRN et « 2 caisses ouvertes » sur son tableau de bord (E8.10, E8.11)'),('LOR Lorient · Location',29,'Dépôts reçus caisse ouverte (N8.9)'),('LYP Lyon · Presqu\'île (Restauration)',14,'Tables et addition provisoire'),('MAR Marigot · Rue de la République (Saint-Martin)',6,'Menu avec « Caisse »'),('NCO Nantes · Commerce',3,'Menu avec « Caisse »'),('AJA Ajaccio · Cours Napoléon (Corse)',1,'Menu avec « Caisse »')]:
    F('SAS Mobile Express',code,G,nb,why,'Établissement d\'exemple absent des pages de l\'abonnement (règle des données fixes) : aucun montant ne change')
F('SAS Maison Ferrand','LYO Lyon · Les Halles',G,43,'Caisse personnelle du propriétaire (C1), réglages','Facture de novembre vue par l\'éditeur : + 24,00 € TTC')
F('SAS Maison Ferrand','FDF Fort-de-France (Martinique)',G,7,'Menu avec « Caisse »','+ 21,70 € TTC (20,00 € à 8,5 %)')
F('SAS Maison Ferrand','MAR Marigot · Boutique et location de voitures, GUS Gustavia · Hôtel (fermé temporairement), SPM Saint-Pierre · Gîte','Sans caisse',0,'Vus seulement dans les listes des établissements','Montrent « Sans caisse » et « Ouvrir la caisse » dans les listes ; aucun montant ne change')
F('SAS Maison Ferrand','CAV Cave Ferrand · Terreaux (nouvel établissement)','Sans caisse, puis caisse ouverte le 14/12/2027 sur les nouveaux écrans',0,'Exemple de la caisse proposée après le contrôle d\'un nouvel établissement','N24.16, N24.17, N24.19, N26.23 ; 11,61 € HT en décembre')
F('Troc Multimédia','NTE Nantes · Talensac',G,7,'Menu avec « Caisse »','Aucune page d\'abonnement : rien ne change')
F('Lebrun Mobile','LYN Lyon 3e · Guillotière',G,2,'Menu avec « Caisse »','Aucune page d\'abonnement : rien ne change')
F('SAS Atelier Morel','ATM Grands Champs',G,0,'93 pages de son espace montrent « Les caisses » : la garder évite de redessiner ces menus','Ses factures changent : 100,80 → 124,80 € TTC ; 43,68 → 54,08 € TTC ; reste dû 245,28 → 303,68 €')
F('SARL Boulangerie des Quais','Lyon 2e et Villeurbanne','Deux caisses ouvertes à l\'acceptation de l\'invitation',0,'Une boulangerie vend au comptoir ; montre les cases de caisse sur la page de l\'invitation','65,00 → 105,00 € HT (Étendue) ; 99,00 → 139,00 € HT (Complète) ; première facture 54,51 → 88,05 € HT')
F('SAS Brasserie du Quai','BRA Brasserie du Quai et PQU Le Petit Quai','Deux caisses ouvertes à la validation (N24.15)',0,'Exemple de la caisse proposée à la validation','139,00 € HT (166,80 € TTC) par mois ; première facture 116,57 € HT (139,88 € TTC) ; « Les caisses » absent de son menu avant la validation')
F('SARL Hôtel des Tilleuls','HTL','Sans caisse',0,'Aucun panneau ne le montre ; il facture ses séjours','Ses montants ne changent pas (846,60 € HT par an) ; « Les caisses » quitte le menu de ses 12 pages')
F('SAS Logistique Rivage','LYV Lyon · Vaise, MAR Marseille · Joliette, BDX, LIL, NAN, STR','Sans caisse',0,'800 factures par mois, aucune vente au comptoir : l\'exemple d\'un établissement sans caisse','320,00 € HT par mois inchangé ; nouveaux écrans N6.17 à N6.21, E11.7, B-equipe-etablissement-sans-caisse')
F('Autres sociétés vues dans l\'espace de la société (Studio Marchal, Atelier Lemoine, Atelier Colin, Atelier Rey, Librairie Vasseur, Ferme du Val, Domaine des Cèdres, Garage Lambert, Nadia Perret)','leurs établissements',G,0,'Leur menu montre « Les caisses »','Aucune page d\'abonnement : rien ne change')
F('Cabinet Exemple','CAB Cabinet Exemple · Lyon 2e, SIE Paris · Siège, LY2','Jamais de caisse (lot W28)',9,'Un cabinet n\'a pas de caisse','Panneau redessiné au lot W28 ; abonnement inchangé')
