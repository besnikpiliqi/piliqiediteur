# -*- coding: utf-8 -*-
OUT='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W28-abonnement/recherche-logiciels-francais.md'
ROWS=["Accès du cabinet (prix, à partir de quand gratuit)",
"Gratuité selon le nombre de clients",
"Avantage pour les clients amenés",
"Commission ou partage de revenu au cabinet",
"Niveaux de partenaire",
"Qui paie l'abonnement du client",
"Prix par dossier (outil de production)",
"Conditions contre les abus"]
NT="non trouvé"
S=[]; IDS={}
def src(key,url,note=""):
    IDS[key]=len(S)+1; S.append((url,note))
def c(*keys): return " ".join("[S%d]"%IDS[k] for k in keys)

# sources
src('pl_port','https://www.pennylane.com/fr/portail-expert-comptable','page et son fichier de données _payload.json')
src('pl_tar','https://www.pennylane.com/fr/tarifs')
src('pl_crea','https://www.pennylane.com/fr/cabinet-createur')
src('pl_parr','https://www.pennylane.com/fr/expert-comptable/cabinet','parrainage de confrères')
src('pl_cgpar','https://assets.ctfassets.net/b76knntgaaiu/6Tua3AXXQQg5QsuanFb4mE/ca494ee8bae85d412ee1f4ea2c5eb3b5/V3_Conditions_Ge_ne_rales_de_l_offre_de_Parrainage_avril_2024.pdf','conditions datées du 15/04/2024')
src('pl_dir','https://www.pennylane.com/fr/parrainage/dirigeant','lue par résumé automatique de la page')
src('pl_cgpu','https://assets.ctfassets.net/b76knntgaaiu/5xI5OW53DQCseVvcsO0mlS/3f83a47a18631c1ed09ea9e23a3ab6b9/PENNYLANE_CABINETS_CGPU_DEC25.pdf','conditions cabinets, version du 16/12/2025')
src('pl_cha','https://www.pennylane.com/fr/expert-comptable/charte')
src('pl_blog','https://www.pennylane.com/fr/blog/contenu-expert-comptable/cno-2023-questions-pennylane','article de 2023')
src('pl_help','https://help.pennylane.com/fr/articles/18631-creer-un-acces-pour-son-expert-comptable')
src('cj_pl','https://cjec.anecs-cjec.org/reduction/pennylane/','offre CJEC (jeunes experts-comptables), page modifiée le 14/02/2025')
src('pl_com','https://www.pennylane.com/fr/partenaires/partenaire-commercial')
src('ti_acc','https://www.tiime.fr/')
src('ti_tar','https://www.tiime.fr/tarifs')
src('ti_ec','https://www.tiime.fr/ec/')
src('ti_gar','https://www.tiime.fr/ec/garder-ma-prod')
src('ti_parr','https://www.tiime.fr/parrainage-2026')
src('ax','https://axonaut.com/affiliation','version anglaise servie à la lecture')
src('ax_pdf','https://axonaut.com/cgv/axonaut_espacepartner_conditions_en.pdf','conditions datées de mars 2021 : anciennes')
src('in_aff','https://www.indy.fr/affiliation/')
src('in_ec','https://www.indy.fr/expert-comptable/')
src('in_cab','https://www.indy.fr/cabinet-comptable/')
src('ev_tar','https://www.evoliz.com/tarifs/')
src('ev_ec','https://www.evoliz.com/secteur/expert-comptable/')
src('se_acc','https://go.sellsy.com/blog/sellsy-facturation-les-benefices-de-lacces-gratuit-pour-les-experts-comptables','article sans date lue')
src('se_ec','https://go.sellsy.com/experts-comptables-devenir-partenaire')
src('se_part','https://go.sellsy.com/partenaires')
src('ab','https://abby.fr/partenaires')
src('fr_aff','https://www.freebe.me/formulaire/affiliation')
src('fr_part','https://www.freebe.me/formulaire/programme-partenaire')
src('he_ec','https://www.henrri.com/profil-expert-comptable/')
src('he_tar','https://www.henrri.com/nos-formules/')
src('he_home','https://www.henrri.com/','accueil')
src('qb','https://app.ipaidthat.io/mag/entrepreneur/fermeture-quickbooks-explications-alternatives/','article du 25/01/2023, site tiers qui cite l\'annonce de QuickBooks')
src('cj_sage','https://cjec.anecs-cjec.org/reduction/sage/','page modifiée le 26/10/2026')
src('cj_ceg','https://cjec.anecs-cjec.org/reduction/cegid/','page modifiée le 04/05/2026')
src('cj_myu','https://cjec.anecs-cjec.org/reduction/myunisoft/','page modifiée le 12/01/2026')
src('cj_ful','https://cjec.anecs-cjec.org/reduction/fulll/','page modifiée le 03/02/2026')
src('cj_acd','https://cjec.anecs-cjec.org/reduction/acd-on-demand/','page modifiée le 18/08/2026')
src('cj_agi','https://cjec.anecs-cjec.org/reduction/bobbee-by-agiris/','page modifiée le 28/10/2025')
src('cj_mac','https://cjec.anecs-cjec.org/reduction/macompta-fr/','page modifiée le 14/01/2026')
src('cj_meg','https://cjec.anecs-cjec.org/reduction/meg/','page modifiée le 16/03/2026')
src('cj_sep','https://cjec.anecs-cjec.org/reduction/septeofinanceaccounting/','page modifiée le 15/07/2026')
src('cj_dex','https://cjec.anecs-cjec.org/reduction/dext/','page modifiée le 24/11/2026')
src('ebp','https://www.ebp.com/wp-content/uploads/2025/10/ebp-plaquette-service-expert-0425.pdf','plaquette d\'avril 2025')
src('inq','https://www.inqom.com/','accueil, aucun prix')
src('dg','https://www.dougs.fr/parrainage','lue par résumé automatique de la page')
src('qo_pro','https://qonto.com/fr/accountants/program')
src('qo_ec','https://qonto.com/fr/accountants')
src('qo_com','https://community.qonto.com/fr/clubqonto/articles/devenir-partenaire-qonto','article du 30/09/2025, affiliation grand public')
src('sh_cli','https://www.shine.fr/experts-comptables/shine-pour-vos-clients/')
src('sh_dev','https://www.shine.fr/devenir-partenaire/')
src('sh_ec','https://www.shine.fr/experts-comptables/')
src('sh_blog','https://www.shine.fr/blog/integrer-shine-offre-cabinet-comptable/')
src('tide','https://www.tide.co/fr-FR/partners-accountants/')
src('sum','https://www.sumup.com/fr-fr/partenaire/')
src('ls','https://www.lightspeedhq.com/fr/partenaires/')
src('hib','https://www.hiboutik.com/fr/')
src('til','https://www.tillersystems.com/fr/')

A=[]  # (titre, [8 valeurs], note)
def act(t,v,note=""):
    assert len(v)==8,(t,len(v)); A.append((t,[x or NT for x in v],note))
def titre(t): A.append(('#',t,''))

titre("Logiciels de facturation, de gestion et de comptabilité pour TPE et PME")
act("Pennylane",[
"Production comptable : 8 € HT par dossier et par mois, 2 € pour SCI et LMNP "+c('pl_blog','pl_help')+" (mêmes chiffres dans les données de la page portail, rubrique « Tarifs cabinet », non affichée dans le texte lu "+c('pl_port')+"). Cabinet créateur : voir la ligne « gratuité ». Sans compte de production, le cabinet a un accès gratuit en lecture et export au dossier de son client "+c('pl_help')+".",
"Pas de gratuité selon le nombre. **Remise selon le revenu apporté** (rubrique « Remises cabinet », présente dans les données de la page, non affichée dans le texte lu : à confirmer) : 0 % sous 1 000 € par mois, 5 % dès 1 000 €, 6 % dès 2 000 €, 7 % dès 4 000 €, 8 % dès 6 000 €, 10 % dès 8 000 €, 12 % dès 10 000 €, 14 % dès 12 500 €, 16 % dès 15 000 €, 18 % dès 17 500 €, 20 % au-delà de 20 000 €. Le montant compté (« volume d'affaires récurrent ») = plans collaboratifs facturés au cabinet + plans de pilotage facturés au cabinet + plans de pilotage payés par les dirigeants "+c('pl_port')+". Calcul : 1 000 € = 125 dossiers à 8 €. Offre de départ : 50 premiers dossiers gratuits pendant 1 an (CJEC, jusqu'à 4 800 €, une seule fois, créateurs ou associés) "+c('cj_pl')+" ; la page « cabinet créateur » dit à la fois « 6 mois » et « un an » (**contradiction**) "+c('pl_crea')+".",
"Plan « Collaboratif » compris pour tous les clients du cabinet "+c('pl_port','pl_blog')+". Parrainage d'une entreprise par une entreprise : essai gratuit pour le filleul "+c('pl_dir','pl_cgpar')+".",
"Aucune commission en argent sur l'abonnement du client : le partage se fait par la remise sur la facture du cabinet "+c('pl_cha','pl_port')+". La remise qui dépasse la facture du mois n'est ni versée ni reportée (art. 12.4) "+c('pl_cgpu')+". Parrainage d'un **confrère** (pas d'un client) : carte-cadeau à la personne, 200 € quand le filleul a migré 10 % de ses dossiers, puis 300 € à 70 % "+c('pl_parr','pl_cgpar')+".",
"Pas de paliers nommés trouvés ; seuls les paliers de remise ci-dessus. Un programme « prescripteur » existe, avantages non chiffrés "+c('pl_com')+".",
"Deux voies "+c('pl_cgpu','pl_blog')+" : le client paie Pennylane (client « direct »), ou le cabinet est facturé par Pennylane et refacture au prix qu'il veut (revendeur, annexe 4-B). Sans dérogation écrite, le cabinet ne doit pas recueillir l'accord du client pour un plan avancé (art. 10.2.4). Plans clients : Starter 7 €, Basique 14 €, Essentiel 24 € HT par mois ; Premium « 49 € HT par mois + module comptable » sur le portail "+c('pl_port')+" et 79 € avec le module comptable sur la page tarifs "+c('pl_tar')+" : l'écart peut venir du module (49 € sans, 79 € avec), à confirmer.",
"8 € HT (2 € SCI/LMNP) "+c('pl_blog','pl_help')+". Prix de l'outil comptable bloqué pour la durée du bon de commande (art. 12.2) "+c('pl_cgpu')+".",
"Parrainage de confrères : filleul jamais client ni en discussion, aucun lien de capital, parrain à jour de ses paiements, premier déclarant seul récompensé, **5 filleuls par an au plus** (conditions d'avril 2024) "+c('pl_cgpar')+" alors que la page dit « pas de limite » (**contradiction**) "+c('pl_parr')+". Parrainage d'entreprise : non résilié après le premier mois "+c('pl_cgpar')+". Accès cabinet réservé aux inscrits à l'Ordre "+c('pl_cha')+". Cabinet revendeur : il doit résilier ou fermer le dossier d'un client qui ne paie pas "+c('pl_cgpu')+".",
],"À savoir aussi : un dossier rattaché à un cabinet n'en est détaché qu'avec l'accord de ce cabinet "+c('pl_help')+".")

act("Tiime",[
"0 € pour le cabinet pour déployer la plateforme agréée et récupérer les données de ses clients, même s'ils prennent l'offre gratuite "+c('ti_gar','ti_ec')+". Prix de Tiime Expert (production) : pas de prix public trouvé.",
"Sans objet pour cet accès : gratuit quel que soit le nombre "+c('ti_gar')+".",
"Offre client « Free » à 0 € "+c('ti_tar','ti_acc')+" ; accès du comptable aux données de facturation dès l'offre gratuite "+c('ti_acc')+". Parrainage entre entreprises : 80 € pour le parrain et 80 € pour le filleul "+c('ti_parr')+".",
"",
"Annonce de 3 000 cabinets partenaires, proposés aux entreprises qui cherchent un comptable "+c('ti_tar')+" ; pas de niveaux trouvés.",
"Le client paie son offre : Gratuit, ou Initial 9,99 €, Smart 17,99 €, Business 24,99 € HT par mois (facturés à l'année ; prix plus élevés pour les grands effectifs) "+c('ti_acc','ti_tar')+".",
"Pas de prix public trouvé (Tiime Expert).",
"Parrainage réservé aux clients qui paient ; validé après la période d'essai du filleul "+c('ti_parr')+".",
])

act("Axonaut",[
"Accès gratuit au compte de ses clients, sur leur invitation "+c('ax')+".",
"Pas de gratuité d'accès à compter d'un nombre ; la récompense est en argent.",
"1 mois offert à chaque client recommandé "+c('ax')+".",
"**Commission sur ce que paie le client** : 15 % (dès l'inscription), 20 %, puis 25 % ; 12 mois, sauf niveau Gold : 25 % sur tous ses clients tant qu'il reste Gold. Au moins 300 € par client dès que celui-ci a payé 300 € HT "+c('ax')+". Ancienne version (mars 2021) : 300 € par client, sans pourcentage "+c('ax_pdf')+".",
"Selon les abonnements mensuels HT apportés dans l'année : Starter (0), Bronze (200 €), Silver (500 €), Gold (1 000 €). Niveau gardé jusqu'au 31/12 de l'année suivante ; chaque client garde le taux du jour de son arrivée "+c('ax')+".",
"Le client paie Axonaut ; le cabinet facture ses propres services à côté "+c('ax')+".",
"Sans objet (pas un outil de production comptable).",
"Client ayant réellement payé ; commission facturable 60 jours après le paiement, relevé chaque trimestre ; lien et prospect réservés 90 jours ; partenaire immatriculé (SIREN) "+c('ax')+". Ancienne version : rien si le client résilie avant d'avoir payé 300 € ou s'il est remboursé "+c('ax_pdf')+".",
])

act("Indy",[
"Pas d'accès cabinet extérieur trouvé : Indy fait travailler des experts-comptables partenaires dans son application "+c('in_ec')+".",
"",
"Offre « Essentiel » gratuite "+c('in_cab')+" ; par l'affiliation, outil gratuit ou 1 mois offert sur le payant "+c('in_aff')+".",
"Affiliation **ouverte au public** (pas une offre aux cabinets) : jusqu'à 345 € par utilisateur apporté "+c('in_aff')+".",
"",
"Le client paie Indy ; avec expert-comptable, offres « Sérénité » dès 63 € HT par mois "+c('in_ec')+".",
"Sans objet.",
"",
])

act("Evoliz",[
"Accès « Expert-Comptable » (lecture et export) compris dans les formules du client, un par formule "+c('ev_tar')+". Page cabinet : comptes de test pour les clients, tous les dossiers sous un seul identifiant "+c('ev_ec')+".",
"",
"Essai de 15 jours "+c('ev_tar')+".",
"Pas de montant publié ; la page invite à devenir « partenaire » ou « ambassadeur » "+c('ev_ec')+".",
"Deux rôles nommés (partenaire qui déploie, ambassadeur qui prescrit), sans seuils "+c('ev_ec')+".",
"Le client : Essentielle 29 € HT par mois (290 € par an), Avancée 49 € (490 € par an) "+c('ev_tar')+".",
"Sans objet.",
"",
])

act("Sellsy",[
"Accès gratuit de l'expert-comptable au compte de ses clients "+c('se_acc')+".",
"",
"Pas d'avantage chiffré trouvé.",
"Partenariat « Ambassadeur » : « revenus complémentaires », taux non publié "+c('se_part')+".",
"Trois niveaux d'engagement : Ambassadeur (recommande), Accrédité (vend et intègre), Revendeur ; pas de seuils publiés "+c('se_part')+". Formulaire « Cabinets comptables » "+c('se_ec')+".",
"Le client ; ou un revendeur "+c('se_part')+".",
"Sans objet.",
"",
])

act("Abby",[
"Pas d'offre aux cabinets trouvée.",
"",
"La page partenaires propose des remises négociées aux utilisateurs d'Abby, dont chez des cabinets en ligne "+c('ab')+".",
"",
"",
"Le client (offre gratuite et offres payantes) ; montants non vérifiés.",
"Sans objet.",
"",
],"Accès du comptable réservé aux offres payantes selon un site tiers : non vérifié (résumé de recherche).")

act("Freebe",[
"Pas d'accès cabinet trouvé.",
"",
"Filleul d'un affilié : 2 mois offerts "+c('fr_aff')+".",
"Affiliation : un pourcentage de chaque paiement pendant les 12 premiers mois (taux montré après validation) "+c('fr_aff')+". Programme partenaire : commission « selon l'accord » "+c('fr_part')+". Rien de propre aux experts-comptables.",
"",
"Le client.",
"Sans objet.",
"SIRET actif ; au moins 100 € accumulés avant de facturer ; paiement compté s'il est confirmé à 30 jours et non remboursé à 90 jours ; relevé par trimestre "+c('fr_aff')+".",
])

act("Henrri",[
"**Gratuit** : accès expert-comptable à plusieurs dossiers et connexion à l'outil de production, 0 € "+c('he_ec')+". La page annonce 5 269 experts-comptables clients "+c('he_ec')+".",
"Gratuit sans condition de nombre "+c('he_ec')+".",
"Formule gratuite pour les entreprises "+c('he_ec','he_tar')+".",
"Programme « Ambassadeur » dédié aux experts-comptables : « récompensé pour vos recommandations », aucun montant publié "+c('he_ec')+".",
"Ambassadeur : ressources, support prioritaire, suivi ; pas de seuils "+c('he_ec')+".",
"Le client : formule gratuite à 0 €, puis formules payantes à 5 €, 17 € et 39 € HT par mois facturées à l'année (60 €, 204 €, 468 € par an), ou 7 €, 19 € et 49 € au mois ; l'accès expert-comptable figure dans chaque formule "+c('he_tar')+". L'accueil les nomme Pro, Expert et VIP+ "+c('he_home')+".",
"Sans objet.",
"",
])

act("QuickBooks France",[
"**Arrêté** : QuickBooks Online et QuickBooks Experts-Comptables indisponibles après le 31/12/2023 "+c('qb')+".",
"Sans objet.","Sans objet.","Sans objet.","Sans objet.","Sans objet.","Sans objet.","Sans objet.",
])

titre("Outils de production des cabinets")
act("Sage (offre aux jeunes experts-comptables, CJEC)",[
"Production « Génération Experts » : gratuite la 1re année pour 1 collaborateur, quel que soit le nombre de dossiers (installée) ; en ligne : 874 € pour le 1er utilisateur la 1re année ; dossier du cabinet offert ; puis tarif catalogue "+c('cj_sage')+".",
"Dossier du cabinet : 10 bulletins de paie gratuits "+c('cj_sage')+".",
"Pas trouvé (pages Sage refusées à la lecture).",
"",
"Points « Sage » et remise jusqu'à 25 % : vus seulement dans un résumé de recherche, **non vérifié** (sage.com a répondu 403).",
"Prix donnés au cabinet par dossier client (voir ligne suivante).",
"Sage Active Starter 6 € et Essentials 12 € par mois et par dossier, dégressifs selon le volume ; paie 3 € par bulletin "+c('cj_sage')+".",
"Offre réservée aux membres du CJEC "+c('cj_sage')+".",
])
act("Cegid (Loop)",[
"Cegid Loop offert 1 an, jusqu'à 30 dossiers « Entreprise » et 15 « Dirigeant », avec engagement de 36 mois "+c('cj_ceg')+".",
"Non (plafond de dossiers, pas un seuil pour devenir gratuit).",
"","",
"",
"",
"Ensuite, tarif selon le nombre de dossiers ; montant non publié "+c('cj_ceg')+".",
"Réservé aux créateurs de cabinet « ex nihilo » membres du CJEC "+c('cj_ceg')+".",
])
act("MyUnisoft",[
"100 premiers dossiers offerts 1 an (jusqu'à 10 200 €), 50 % sur migrations, formations et gestion interne la 1re année "+c('cj_myu')+".",
"Non (offre de départ seulement).",
"","","",
"",
"Pas de prix public. Calcul tiré de l'offre : 10 200 € / 100 dossiers / 12 = 8,50 € par dossier et par mois (ordre de grandeur, pas un tarif annoncé).",
"Offre réservée aux membres du CJEC "+c('cj_myu')+".",
])
act("Inqom",["Pas de prix public trouvé "+c('inq')+".","","","","","","Pas de prix public trouvé.",""])
act("Fulll",[
"Prix public : production dès 135 € par utilisateur et par mois ; paie 2 € par bulletin ; outils de gestion 5 € par mois. Offre CJEC : 1re année offerte, puis 20 % de remise les 2 suivantes "+c('cj_ful')+".",
"","","","",
"",
"Facturé par utilisateur, pas par dossier "+c('cj_ful')+".",
"Offre réservée aux membres du CJEC "+c('cj_ful')+".",
])
act("ACD (On Demand)",[
"Dès 160 € HT par mois à la première licence ; 6 premiers mois offerts (CJEC) "+c('cj_acd')+".",
"","","","","",
"Pas de prix par dossier trouvé.",
"Offre CJEC.",
])
act("Agiris (bobbee)",[
"Offre CJEC « exclusive », montant non publié "+c('cj_agi')+".",
"","","","","","Pas de prix public trouvé.","",
])
act("macompta.fr",[
"10 premiers dossiers offerts 1 an (CJEC) "+c('cj_mac')+".",
"Non (les 10 premiers, pendant 1 an).",
"","","",
"",
"5 € HT par dossier et par mois (comptabilité, immobilisations, facturation, déclarations) ; 9 € avec paie et DSN, plus 3,75 € par bulletin "+c('cj_mac')+".",
"Offre réservée aux membres du CJEC.",
])
act("RCA (MEG)",[
"Adhérent CJEC : offre « Full Services », qui cite « MEG (licences Premium) gratuit et illimité pendant un an », puis un tarif de 215 € HT par mois et par site la 1re année, 300 € la 2e, 380 € ensuite ; installé « ex nihilo » depuis moins d'un an : la même offre gratuite 1 an ; 25 % sur les logiciels à la carte "+c('cj_meg')+". La présentation de la page est confuse : à faire confirmer.",
"","","","","","Tarif par site, pas par dossier "+c('cj_meg')+".","Offre réservée aux membres du CJEC.",
])
act("Septeo (Ingeneo)",[
"Offert la 1re année jusqu'à 30 dossiers, avec engagement de 3 ans "+c('cj_sep')+".",
"Non (offre de départ).","","","","","Non publié.","Nouveaux clients membres du CJEC "+c('cj_sep')+".",
])
act("Dext (saisie des pièces)",[
"Packs de dossiers avec engagement d'un an : 10 dossiers 209 €, 20 dossiers 349 €, 30 : 434 €, 40 : 519 €, 50 : 604 € (période non précisée) ; CJEC : −50 % la 1re année, −25 % la 2e "+c('cj_dex')+".",
"","","","","",
"Prix par paquet de dossiers, dégressif (calcul : 20,90 € par dossier à 10, 12,08 € à 50) "+c('cj_dex')+".",
"Engagement annuel "+c('cj_dex')+".",
])
act("EBP",[
"Accès aux dossiers des clients avec un seul identifiant ; console « Hubbix » et dossier de démonstration gratuit 1 an ; trois niveaux de « Services Expert » (prix non publiés) "+c('ebp')+".",
"","10 % sur la formation aux niveaux Business et Intégral (pour le cabinet, pas pour le client) "+c('ebp')+".","",
"Essentiel, Business, Intégral : des niveaux de **service**, pas des seuils de clients "+c('ebp')+".",
"Le client (logiciels EBP du client) "+c('ebp')+".","Non publié.","",
])

titre("Cabinet en ligne")
act("Dougs (cabinet en ligne, pas un éditeur vendu aux cabinets)",[
"Sans objet : Dougs est lui-même le cabinet.",
"",
"Filleul : 1 mois de comptabilité offert, essai de 30 jours ; ne se cumule pas avec un autre parrainage ou partenariat "+c('dg')+".",
"Programme d'affiliation au pourcentage et mois offerts au parrain : vus seulement dans un résumé de recherche, **non vérifié**.",
"","Le client.","Sans objet.",
"Pas de cumul "+c('dg')+".",
])

titre("Banques en ligne et comptes professionnels")
act("Qonto",[
"Compte Qonto du cabinet offert 1 an "+c('qo_pro')+".",
"",
"3 mois gratuits pour les clients du cabinet "+c('qo_pro','qo_ec')+".",
"Montant non publié sur les pages lues (conditions sur legal.qonto.com, non lues ; inscription par la plateforme PartnerStack). L'affiliation **grand public** verse une commission à l'inscription et un bonus à l'activation du compte (premier virement entrant) "+c('qo_com')+".",
"Annuaire des cabinets partenaires, interlocuteur dédié, sans engagement "+c('qo_pro')+". Statut « Top Partenaire » : cité par un cabinet tiers, non vérifié.",
"Le client.",
"Sans objet.",
"Affiliation grand public : bonus seulement à l'activation du compte "+c('qo_com')+".",
])
act("Shine (by Cegid)",[
"Offre cabinet comprise dans le modèle « revente » ; connexion aux logiciels Cegid gratuite "+c('sh_cli','sh_ec')+".",
"",
"Offres réservées aux clients des cabinets partenaires (« Easy » gratuite, « Smart », « Premium » sans prix publié) "+c('sh_cli')+".",
"« Commission d'apporteur d'affaires » pour chaque recommandation éligible, montant non publié "+c('sh_dev')+".",
"",
"**Au choix du cabinet** : « Prescription » (Shine facture le client) ou « Revente » (le cabinet achète et refacture au tarif de son choix) "+c('sh_cli')+".",
"Sans objet.",
"Entrepreneur « éligible » ; détail non publié "+c('sh_dev')+".",
],"Le blog de Shine conseille au cabinet de facturer son accompagnement même quand l'outil est gratuit pour le client "+c('sh_blog')+".")
act("Tide",[
"Partenariat gratuit et sans engagement, portail dédié "+c('tide')+".",
"",
"Offres de bienvenue et avantages pour les clients recommandés "+c('tide')+".",
"Commission pour chaque client éligible recommandé, montant non publié "+c('tide')+".",
"Pas de niveaux trouvés.",
"Le client (compte sans abonnement mensuel) "+c('tide')+".",
"Sans objet.",
"Contrat signé obligatoire ; code de parrainage personnel "+c('tide')+".",
])
act("Memo Bank",["Aucun programme pour les experts-comptables trouvé (recherche seulement).","","","","","","Sans objet.",""])

titre("Logiciels de caisse")
act("SumUp",[
"Pas d'offre propre aux experts-comptables trouvée.","",
"",
"Programmes généraux, montants non publiés : recommandation (« commissions de parrainage »), affiliation, revente (« de commissions et de remises évolutives ») "+c('sum')+".",
"Recommandation, affiliation, revendeur, intégration "+c('sum')+".",
"Le commerçant, ou un revendeur.","Sans objet.","",
])
act("Lightspeed",[
"Pas de prix d'accès cabinet trouvé.","",
"",
"Programme de recommandation ouvert aussi aux cabinets d'expertise comptable : « primes ponctuelles et commissions continues », montants non publiés "+c('ls')+".",
"Recommandation ou revente ; un responsable dédié pour les « partenaires éligibles » "+c('ls')+".",
"Le commerçant, ou un revendeur "+c('ls')+".","Sans objet.","",
])
act("Hiboutik",["Aucune offre aux experts-comptables trouvée sur l'accueil (exports comptables seulement) "+c('hib')+".","","","","","","Sans objet.",""])
act("Tiller",["Aucune offre aux experts-comptables trouvée sur l'accueil "+c('til')+".","","","","","","Sans objet.",""])
act("L'Addition",["Aucune offre trouvée ; la page partenaires a refusé la lecture (accès refusé).","","","","","","Sans objet.",""])
act("Zelty",["Aucune offre trouvée ; l'adresse /partenaires n'existe pas (404).","","","","","","Sans objet.",""])

out=[]
w=out.append
w("# Logiciels français et leurs offres aux experts-comptables")
w("")
w("Toutes les pages ont été lues le 22/12/2026. Chaque fait porte le numéro de sa source (liste à la fin). « Non trouvé » veut dire : rien sur les pages lues ou dans les recherches faites, pas que cela n'existe pas. « Non vérifié » : vu seulement dans un résumé de recherche ou une source tierce. « Calcul » : chiffre tiré par moi des chiffres lus. Aucun formulaire rempli, aucun compte créé, simulateurs non utilisés.")
w("")
w("## En bref")
w("")
w("1. Je n'ai trouvé **aucun éditeur** qui rende l'accès du cabinet gratuit **à partir d'un nombre de clients**. Le plus proche : Pennylane, qui baisse la facture du cabinet de 0 à 20 % selon l'argent que ses clients rapportent chaque mois (rubrique non affichée dans le texte de la page : à confirmer) "+c('pl_port')+".")
w("2. Pour un logiciel de facturation ou de gestion, la règle courante est : le cabinet entre **gratuitement** dans le dossier de son client (Tiime, Evoliz, Sellsy, Axonaut, Henrri ; chez Pennylane, en lecture seule quand le cabinet n'a pas de compte) ; c'est le client qui paie, ou qui a une offre gratuite.")
w("3. Pour un outil de production, le cabinet **paie** (au dossier, à l'utilisateur ou au site) ; la gratuité sert à attirer les cabinets qui se créent, pour un temps et un nombre de dossiers bornés.")
w("4. La **commission en argent** existe chez des logiciels de gestion et des banques. Axonaut : 15 à 25 %. Shine, Tide, Freebe et Lightspeed : commission annoncée, taux non publié.")
w("5. Deux façons de faire payer le client : **prescription** (l'éditeur facture le client) ou **revente** (le cabinet est facturé et refacture au prix qu'il veut) : Shine et Pennylane proposent les deux.")
w("6. Point à contrôler avant de proposer une commission : les règles de déontologie des experts-comptables sur les commissions reçues (**non vérifiées** ici).")
w("")
for t,v,note in A:
    if t=='#':
        w("## "+v); w(""); continue
    w("### "+t); w("")
    w("| Point | Relevé |"); w("|---|---|")
    for r,x in zip(ROWS,v): w("| %s | %s |"%(r,x.replace('|','/')))
    if note: w(""); w(note)
    w("")

w("## Les mécanismes qui reviennent")
w("")
w("| N° | Mécanisme | Qui le fait | Chiffres lus |")
w("|---|---|---|---|")
M=[
("Accès du cabinet au dossier du client, gratuit ; le client paie","Tiime, Evoliz, Sellsy, Axonaut, Henrri, Pennylane (lecture seule)","0 €. "+c('ti_gar','ev_tar','se_acc','ax','he_ec','pl_help')),
("Offre de départ pour un cabinet qui se crée, bornée (durée, dossiers, engagement)","Pennylane, MyUnisoft, Cegid, Septeo, macompta.fr, Fulll, Sage, ACD, RCA","50 dossiers 1 an ; 100 dossiers 1 an ; 30 + 15 dossiers 1 an (36 mois) ; 30 dossiers 1 an (3 ans) ; 10 dossiers 1 an ; 1 an puis −20 % ; 1 an ; 6 mois ; 1 an. "+c('cj_pl','cj_myu','cj_ceg','cj_sep','cj_mac','cj_ful','cj_sage','cj_acd','cj_meg')),
("Remise sur la facture du cabinet selon le volume ou le revenu apporté","Pennylane ; Sage (dégressif) ; Dext (paquets)","0 à 20 % (Pennylane) "+c('pl_port','cj_sage','cj_dex')),
("Prix au dossier (Pennylane baisse le prix pour les SCI et LMNP ; ailleurs le prix change avec la paie ou la formule)","Pennylane, macompta.fr, Sage","8 € (2 € SCI/LMNP) ; 5 € (9 € avec paie) ; 6 € (Starter) ou 12 € (Essentials). "+c('pl_blog','cj_mac','cj_sage')),
("Revente : le cabinet est facturé et refacture librement","Pennylane, Shine ; revendeurs Sellsy, SumUp, Lightspeed","Prix libre pour le client. "+c('pl_cgpu','sh_cli','se_part','sum','ls')),
("Prescription : le cabinet recommande, l'éditeur facture le client","Pennylane, Shine, Axonaut, Tide","Aucune facturation pour le cabinet. "+c('pl_cgpu','sh_cli','ax','tide')),
("Commission en argent sur les clients apportés","Axonaut, Shine, Tide, Freebe, Lightspeed, SumUp ; affiliations grand public (Indy, Qonto)","15 à 25 %, 12 mois ou sans limite au niveau Gold (Axonaut) ; 12 mois (Freebe) ; jusqu'à 345 € (Indy, grand public). "+c('ax','fr_aff','sh_dev','tide','ls','sum','in_aff')),
("Niveaux de partenaire selon les abonnements apportés","Axonaut (chiffré) ; Sellsy (rôles sans seuils)","200 / 500 / 1 000 € HT par mois. "+c('ax','se_part')),
("Avantage pour le client amené par le cabinet","Qonto, Axonaut, Shine, Tide","3 mois ; 1 mois ; offres réservées. "+c('qo_pro','ax','sh_cli','tide')),
("Avantage de parrainage entre clients (hors cabinets)","Tiime, Freebe, Indy, Dougs, Pennylane","80 € ; 2 mois ; 1 mois ; 1 mois ; essai gratuit. "+c('ti_parr','fr_aff','in_aff','dg','pl_dir')),
("Dossier ou compte du cabinet lui-même offert","Pennylane (dossier du cabinet, offre CJEC), Qonto, Sage","Compte 1 an (Qonto) ; 10 bulletins (Sage). "+c('cj_pl','qo_pro','cj_sage')),
("Cadeau à la personne qui amène un autre cabinet","Pennylane","200 € puis 300 €, 5 filleuls par an au plus. "+c('pl_parr','pl_cgpar')),
("Prix du cabinet bloqué","Pennylane","Durée du bon de commande. "+c('pl_cgpu','pl_cha')),
]
for i,(a,b,d) in enumerate(M,1): w("| %d | %s | %s | %s |"%(i,a,b,d))
w("")
w("## Conditions contre les abus relevées")
w("")
for x in [
"Le client doit avoir **réellement payé** : 300 € HT encaissés avant le minimum de commission ; commission facturable 60 jours après le paiement (Axonaut) "+c('ax')+".",
"Paiement compté seulement s'il est confirmé à 30 jours et non remboursé à 90 jours ; seuil de 100 € avant de facturer (Freebe) "+c('fr_aff')+".",
"Rien si le client résilie avant le seuil ou est remboursé (Axonaut, conditions de 2021) "+c('ax_pdf')+".",
"Récompense après un usage réel : 10 % puis 70 % des dossiers migrés ; abonnement non résilié après le premier mois ; pour le compte pro, paiement par carte dans les 30 jours (Pennylane) "+c('pl_cgpar')+" ; bonus à l'activation du compte, au premier virement entrant (Qonto, grand public) "+c('qo_com')+".",
"Filleul nouveau, sans lien de capital avec le parrain ; le premier qui déclare l'emporte ; parrain à jour de ses paiements ; plafond de 5 par an (Pennylane) "+c('pl_cgpar')+".",
"Apport réservé un temps limité : 90 jours (Axonaut) "+c('ax')+".",
"Taux figé au jour de l'arrivée du client ; niveau gardé jusqu'à la fin de l'année suivante (Axonaut) "+c('ax')+".",
"Avantage plafonné à la facture : jamais d'argent versé ni reporté (Pennylane) "+c('pl_cgpu')+".",
"Accès cabinet réservé aux inscrits à l'Ordre (Pennylane) "+c('pl_cha')+" ; partenaire immatriculé (Axonaut, Freebe) "+c('ax','fr_aff')+".",
"Offres de départ : une seule fois par adhérent, créateurs seulement, engagement de 36 mois (Pennylane, Cegid au CJEC) "+c('cj_pl','cj_ceg')+".",
"Je n'ai trouvé nulle part de définition d'un « client actif » (connexion ou factures récentes) : les conditions lues s'appuient sur le **paiement** et la durée.",
]: w("- "+x)
w("")
w("## Contradictions et limites")
w("")
for x in [
"Pennylane, cabinet créateur : « 6 mois » et « un an » sur la même page "+c('pl_crea')+".",
"Pennylane Premium : 49 € + module comptable (portail) et 79 € avec le module (page tarifs) : pas forcément contradictoire, à confirmer "+c('pl_port','pl_tar')+".",
"Pennylane parrainage entre cabinets : « pas de limite » (page) contre 5 par an (conditions de 2024) "+c('pl_parr','pl_cgpar')+".",
"La grille de remise et le tarif cabinet de Pennylane viennent des données de la page, non du texte affiché : à confirmer auprès de la page rendue dans un navigateur ou d'un document commercial.",
"Plusieurs prix d'outils de production viennent de la page d'une association de jeunes experts-comptables (CJEC) : ce sont des offres réservées, parfois mises à jour il y a plus d'un an.",
"Non lus : conditions du programme Qonto (legal.qonto.com), pages de Sage (403), pages de Dougs (403 sauf le parrainage, par résumé), Zelty, L'Addition, Memo Bank.",
]: w("- "+x)
w("")
w("## Sources (lues le 22/12/2026)")
w("")
for i,(u,n) in enumerate(S,1):
    w("- [S%d] %s%s"%(i,u," (%s)"%n if n else ""))
w("")
open(OUT,'w',encoding='utf-8').write('\n'.join(out))
print(len(S),'sources', len([1 for a in A if a[0]!='#']),'acteurs')
