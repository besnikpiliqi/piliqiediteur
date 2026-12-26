import re

def _on(p): return p['on'][0] if p['on'] else ''

def familles(P, courantes):
    def ok(f): return '/site-public/' not in f and '/images-module-24/' not in f and 'images-module-24-' not in f
    base=[f for f in sorted(courantes) if ok(f)]
    def liste(pred): return [f[len('en-cours/'):] for f in base if pred(P[f])]
    soc_etab=lambda p: p['sp'] in ('soc','etab')
    F=[]
    def add(fonction, prix, sans, pred):
        ch=liste(pred)
        onglets={'TVA en temps réel':('TVA',),'Charges':('Charges',),'Comptabilité':('Écritures','Comptabilité','Comptes','Banque')}.get(fonction,())
        cab=[f[len('en-cours/'):] for f in base if P[f]['sp']=='cab' and re.match(r'\d{4}',_on(P[f])) and P[f]['tab'] and P[f]['tab'][0].split(' ')[0] in onglets]
        F.append({'fonction':fonction,'prix':prix,'sans_la_fonction':sans,'nombre':len(ch)+len(cab),'nombre_societe':len(ch),'nombre_cabinet':len(cab),'chemins':ch,'chemins_cabinet':cab})
    add('TVA en temps réel','8 € HT par mois',
        'Sans elle : pas de page « TVA » ni de bloc TVA au tableau de bord (les réglages fiscaux restent dans la base) ; « Charges » s’ajoute avec elle ; après retrait, les CA3 notées restent lisibles.',
        lambda p: soc_etab(p) and (_on(p)=='TVA' or (_on(p)=='Tableau de bord' and re.search(r'TVA du mois|TVA à payer|TVA estimée',p['v']))))
    add('Charges','8 € HT par mois',
        'Sans elle (et sans « TVA en temps réel » ni « Comptabilité ») : pas de page « Charges », de notes de frais, d’indemnités kilométriques ni d’« Importer en charge » ; le comptable n’a rien à valider et le cabinet ne dépose pas la CA3.',
        lambda p: soc_etab(p) and (_on(p) in ('Charges','Charges de l’établissement','Mes notes de frais') or 'Importer en charge' in p['v']))
    add('Chiffres clés','5 € HT par mois',
        'Sans elle : tableaux de bord sans chiffres, graphiques, marge ni meilleurs produits (l’« À faire » reste).',
        lambda p: soc_etab(p) and _on(p)=='Tableau de bord' and re.search(r'Chiffre d’affaires|Marge brute|Meilleurs produits|année précédente',p['v']))
    add('Trésorerie','5 € HT par mois',
        'Sans elle : pas de page « Trésorerie » ; avec elle mais sans « TVA en temps réel » : pas de TVA estimée.',
        lambda p: soc_etab(p) and _on(p)=='Trésorerie')
    def stock(p):
        on=_on(p); v=p['v']
        if p['sp'] not in ('soc','etab'): return False
        if on in ('Inventaire d’ouverture','Stock et occasions','Commandes'): return True
        if on=='Produits': return bool(re.search(r'\bStock\b|[Ee]n stock|stock bas|[Cc]ommande|[Ii]nventaire|\b[Cc]asse\b|depuis le stock',v))
        if on=='Tableau de bord': return bool(re.search(r'stock bas|en stock|depuis le stock',v))
        if on=='Factures d’achat': return bool(re.search(r'à recevoir|[Cc]ommande|stock bas',v))
        if on=='Caisse': return bool(re.search(r'en stock',v))
        return False
    add('Stock (remplace « Stock et fidélité »)','5 € HT par mois, prix à confirmer (Q15)',
        'Proposition v9 montrée à l’éditeur, à confirmer (consigne du 22/12) : la case « Stock » porte le stock de chaque produit, les commandes et les quantités proposées, la marchandise reçue avant sa facture, l’inventaire, la casse, l’état du stock. Sans elle : les factures d’achat restent (forfait), sans quantité en stock, ni inventaire, commande, casse ou état du stock ; dépendances à vérifier (livre de police, location, dépôt-vente, articles fabriqués). La remise de fidélité passe dans le forfait : ses écrans ne dépendent plus d’aucune fonction.',
        stock)
    add('Devis en ligne','8 € HT par mois',
        'Sans elle : pas d’« Envoyer par e-mail » ni de lien sur un devis ou un contrat de location ; le devis se remet, s’imprime ou s’envoie hors de PILIQI. Après retrait, un lien déjà envoyé reste acceptable jusqu’à sa date.',
        lambda p: p['sp']!='cab' and ((_on(p)=='Devis' and re.search(r'Envoyer par e-mail|[Ll]ien du devis|Copier le lien|Bon pour accord|en ligne',p['v'])) or (p['sp'] in ('pub','') and 'Bon pour accord' in p['v']) or (_on(p)=='Contrats de location' and re.search(r'Envoyer par e-mail|le lien',p['v']))))
    add('Comptabilité','15 € HT par mois',
        'Sans elle : exercice « Tenue hors de PILIQI », les écritures se font et s’exportent ; pas d’écriture saisie, lettrage, rapprochement, immobilisations, clôture, comptes annuels, liasse ni FEC (après retrait : lecture seule, C22) ; grisée au micro (sauf régime réel enregistré). « Charges » s’ajoute avec elle. La page « Banque » sert aussi à la « Trésorerie » (Q11).',
        lambda p: p['sp']=='soc' and _on(p) in ('Comptabilité','Écritures','Grand livre','Balance','Lettrage','Banque','Clôture de l’exercice','Immobilisations','Fichier des écritures','Tenue de l’exercice'))
    add('Votre comptable','15 € HT par mois',
        'Sans elle : pas d’entrée « Cabinet comptable » ni d’expert-comptable déclaré ; désignation et demande de rattachement proposent de l’ajouter ; à son retrait le lien finit le jour où le retrait prend effet, avec la copie des échanges (le cabinet voit le lien terminé : écran R16.1-synthese-lien-termine). Jamais proposée à un cabinet.',
        lambda p: (p['sp']=='soc' and _on(p) in ('Cabinet comptable','Liaison et partage','Messages','Documents','Échanges','Vue d’ensemble','Juridique','Paie','Mission et honoraires','Justificatifs','Ventes et achats','Pièces','Le dossier vu par le cabinet')) or (p['sp']=='etab' and re.search(r'[Qq]uestions? (de votre|du) comptable',p['v'])))
    add('Paiement par lien','20 € HT par mois',
        'Sans elle : pas d’entrée « Paiement en ligne », de compte Stripe à connecter ni de lien sur les factures ; après retrait, un lien déjà envoyé reste payable.',
        lambda p: p['sp']!='cab' and (_on(p)=='Paiement en ligne' or re.search(r'Payer en ligne|[Ll]ien de paiement|paiement en ligne de|Compte de paiement en ligne|Compte Stripe',p['v'])))
    import json
    w27=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W27/etude-ecrans.json'))['existants']
    ch=sorted(set(x['page'] for x in w27 if 'en-cours/'+x['page'] in P))
    lots=[x['page'] for x in w27 if 'en-cours/'+x['page'] not in P]
    F.append({'fonction':'Caisse au comptoir (étude W27)','prix':'20 € HT par mois et par établissement, hors du plafond','sans_la_fonction':'Changements écran par écran dans `../W27/etude-ecrans.json` et `.md` (écrits pour les quatre formules : la carte y ajoute la caisse hors du plafond de 79 €). Jamais proposée à un cabinet. Groupes de pages que W27 décrit sans les lister un par un : '+' ; '.join(l.replace('Lot : ','') for l in lots)+'.','nombre':len(ch),'nombre_societe':len(ch),'nombre_cabinet':0,'chemins':ch,'chemins_cabinet':[]})
    return F

E=lambda i,n,d,m,fam: {'id':i,'nom':n,'depart':d,'montre':m,'famille':fam}
NOUVEAUX=[
 E('C01','Fenêtre « Changer vos fonctions et vos options »','images-module-24/N24.10-changer-votre-formule-fenetre.html','Forfait 13 €, neuf fonctions cochables avec prix et contenu, comptes (1 compris), établissements, factures, caisses, total en direct ; dès quand. ','Choisir ses fonctions'),
 E('C02','La même, plafond de 79 € atteint','C01','Total « 79,00 € HT, plafond atteint » ; les autres fonctions cochables ne coûtent rien de plus (Q10).','Choisir ses fonctions'),
 E('C03','La même, « Charges » ajoutée d’elle-même','C01, clic sur « TVA en temps réel » ou « Comptabilité »','« Charges » cochée et verrouillée avec sa raison et son prix (geste d’affichage : aucun appel au serveur) ; décochée toutes deux, « Charges » repart sauf si cochée avant.','Choisir ses fonctions'),
 E('C04','La même, « Comptabilité » grisée au micro','C01 (EI au régime micro)','Ligne grisée avec sa raison (« au régime micro, la loi vous en dispense ») ; non grisée si un régime réel est enregistré.','Choisir ses fonctions'),
 E('C04b','Premières étapes d’un micro-entrepreneur','images-module-24/N24.11-premieres-etapes-votre-formule.html','Les fonctions à l’inscription avec « Comptabilité » grisée.','Premières étapes (inscription)'),
 E('C13','Premières étapes : choisir ses fonctions','images-module-24/N24.11-premieres-etapes-votre-formule.html','Forfait d’office, fonctions à cocher, plafond, paiement, factures, établissements, comptes, caisses, total.','Premières étapes (inscription)'),
 E('C14','Invitation du cabinet : choisir ses fonctions','images-module-13/N13.5-invitation-du-cabinet.html','« Votre comptable » cochée d’office, les autres proposées avec ce qu’elles apportent au cabinet ; sans « Votre comptable », l’invitation attend.','Invitation d’un cabinet'),
 E('C19','Validation : caisse proposée avec son prix','images-module-24/N24.15-validation-ouvrir-la-caisse-de-vos-etablissements.html (prévu par W27)','Prévu par W27, pas dessiné au moment du relevé : 20 € HT par mois et par établissement, hors du plafond.','Inscription : validation'),
 E('C20','« Charges » en lecture seule après son retrait','Page « Charges » de la société','Charges, notes de frais et indemnités lisibles et téléchargeables, sans ajout ; bandeau et « Ajouter cette fonction ».','Après un retrait'),
 E('C21','CA3 notées lisibles après le retrait de « TVA en temps réel »','Page « TVA » de la société','Déclarations déjà notées seules, sans TVA en temps réel.','Après un retrait'),
 E('C22','« Comptabilité » en lecture seule après son retrait','Page « Comptabilité » de la société','Exercices et mois tenus lisibles et téléchargeables, exercice en cours « Tenue hors de PILIQI ».','Après un retrait'),
 E('C06','Confirmation du retrait d’une fonction','C01, fonction décochée','Effet au 1er du mois suivant (à l’année : fin de l’année payée), ce qui reste lisible ; « Votre comptable » : date de fin du lien ; double authentification.','Retirer une fonction'),
 E('C08','Page d’une fonction non prise, propriétaire','Adresse d’une page hors abonnement','« Cette fonction n’est pas dans votre abonnement. » et « Ajouter cette fonction » (Q7).','Refus'),
 E('C08b','La même, autre compte','Adresse d’une page hors abonnement','Même message, sans bouton.','Refus'),
 E('C28','Fenêtre « Ajouter [fonction] »','C08, « Ajouter cette fonction »','Prix en plus, total nouveau, effet tout de suite, payé au jour près, double authentification.','Choisir ses fonctions'),
 E('C10','Fiche d’un devis sans « Devis en ligne »','Fiche d’un devis émis','Ni « Envoyer par e-mail » ni lien ; imprimer, remis en main propre.','Sans la fonction'),
 E('C10b','Fiche d’une facture sans « Paiement par lien »','Fiche d’une facture à encaisser','Aucun lien de paiement.','Sans la fonction'),
 E('C11','Menu et tableau de bord de la société au forfait seul','images-module-24/E24.4-menu-societe-abonnement.html','Menu sans TVA, Charges, Trésorerie, Cabinet comptable ni comptabilité, ni stock (inventaire, commandes, état du stock) ; tableau de bord sans chiffres ni graphiques. Les objets d’occasion et le livre de police restent (Q17).','Menus'),
 E('C11b','Menu d’un établissement au forfait seul','Tableau de bord d’un établissement','Menu sans « Charges », « Paiement en ligne », inventaire ni commandes ; tableau de bord sans chiffres clés ni stock bas. Les objets d’occasion et le livre de police restent (Q17).','Menus'),
 E('C12','Autorisations d’une fonction non prise','Fenêtre des autorisations d’un compte','Autorisations grisées « Hors de votre abonnement », gardées sans effet.','Menus'),
 E('C15','Désigner un cabinet sans « Votre comptable »','« Cabinet comptable » d’une société sans la fonction (adresse ou demande)','« Le lien avec un cabinet est dans « Votre comptable ». » et « Ajouter « Votre comptable » ».','Invitation d’un cabinet'),
 E('C15b','Demande de rattachement reçue sans « Votre comptable »','« À faire » de la société','« Ajouter « Votre comptable » et accepter » en un geste.','Invitation d’un cabinet'),
 E('C16','Dossier du cabinet : client sans « Charges »','Dossier d’un client lié, onglets « Charges » et « TVA »','Ce que le cabinet ne peut pas faire (valider les charges, déposer la CA3), sans rien dire du prix (Q12) ; avec W28. Sans « Comptabilité » : écran existant R16.1-synthese-tenue-hors-de-piliqi (Q14).','Cabinet et fonctions du client'),
 E('C17','Page « Abonnement » au forfait seul','images-module-24/N24.1-abonnement-actif.html','13 € HT, aucune fonction, « Ajouter des fonctions ».','Page « Abonnement »'),
 E('C18','Page « Abonnement » : fonction ajoutée en cours de mois','images-module-24/N24.1-abonnement-actif.html','Ligne de la fonction au jour près et plafond au prorata (Q6).','Page « Abonnement »'),
 E('C23','Produits et factures d’achat sans la case « Stock »','Pages « Produits » et « Factures d’achat » d’un établissement « Revente d’articles »','Aucune quantité en stock, ni commande, inventaire, casse ou état du stock ; « Ajouter cette fonction » pour le propriétaire.','Sans la fonction'),
 E('C24','Stock en lecture seule après le retrait de la case','Page « Produits » et état du stock','Ce qui a été fait reste lisible et téléchargeable, sans geste nouveau.','Après un retrait'),
 E('C25','« Trésorerie » sans « TVA en temps réel »','Page « Trésorerie »','Banque, espèces, factures à encaisser, sans TVA estimée.','Sans la fonction'),
]
REMPLACE={'C01':'images-module-24/N24.10-changer-votre-formule-fenetre.html','C06':'images-module-24/N24.10-changer-votre-formule-sous-la-complete.html','C13':'images-module-24/N24.11-premieres-etapes-votre-formule.html','C14':'images-module-13/N13.5-invitation-du-cabinet.html','C19':'écran prévu par W27'}
for n in NOUVEAUX:
    if n['id'] in REMPLACE: n['remplace']=REMPLACE[n['id']]
NOUVEAUX.sort(key=lambda n:(int(re.sub(r'\D','',n['id'])),n['id']))

QUESTIONS=[
 {'id':'Q1','question':'Quel nom remplace « formule » dans les écrans (bouton « Changer votre formule et vos options ») ?','option_recommandee':'« Changer vos fonctions et vos options » ; « votre abonnement », « votre forfait et vos fonctions ».','ecrans':'toute la page « Abonnement », N11, EM24.15, N24.10'},
 {'id':'Q2','question':'Le compte compris dans le forfait est-il en plus de celui du propriétaire ?','option_recommandee':'Oui, comme aujourd’hui (la v8 calcule ainsi : contenu de l’Essentielle 26 €).','ecrans':'N24.1, SP8'},
 {'id':'Q3','question':'À l’année, la v8 dit que l’arrêt prend effet à la fin de l’année payée ; les règles permettent aussi un arrêt plus tôt, sans remboursement. Que garder ?','option_recommandee':'Les règles (arrêt plus tôt permis, comme SP8).','ecrans':'N24.4, E24.9, SP8'},
 {'id':'Q4','question':'Invitation d’un cabinet : quelles fonctions cochées d’office, à la place de « la Complète d’office » ?','option_recommandee':'« Votre comptable » seule ; « Charges », « TVA en temps réel » et « Comptabilité » proposées avec ce qu’elles apportent au cabinet.','ecrans':'N13.5, N24.11, R24.1, N24.14'},
 {'id':'Q5','question':'Sur la facture de PILIQI, comment montrer le plafond de 79 € ?','option_recommandee':'Une ligne par fonction à son prix, puis une ligne « Plafond : −X € ».','ecrans':'N24.6, N25.16, N24.1'},
 {'id':'Q6','question':'Une fonction ajoutée en cours de mois : comment compter le plafond ?','option_recommandee':'Au jour près : chaque jour, le forfait et les fonctions de ce jour, au plus 79 € ÷ les jours du mois.','ecrans':'N24.1, N24.6'},
 {'id':'Q7','question':'Quel message pour une fonction non prise (aujourd’hui « Cette fonction est dans la formule [nom]. ») ?','option_recommandee':'« Cette fonction n’est pas dans votre abonnement. » avec « Ajouter cette fonction » pour le propriétaire.','ecrans':'C08, C08b'},
 {'id':'Q8','question':'Que devient la « formule propre » au-delà de 500 factures ?','option_recommandee':'Un tarif propre : prix du forfait, des fonctions, du plafond et des factures écrits pour la société par deux opérateurs.','ecrans':'N25.21, N24.1 et N24.10 formule propre'},
 {'id':'Q9','question':'La maquette annonce un prix fictif (Complète 79 → 84 €). Sur quoi le reporter ?','option_recommandee':'Sur le plafond, 79 → 84 €, toujours marqué « Prix fictif ».','ecrans':'EM24.11, N24.8, E24.6, N24.9, N24.1 prix annoncé'},
 {'id':'Q10','question':'Plafond atteint, les fonctions non cochées sont-elles ajoutées d’elles-mêmes ?','option_recommandee':'Non : la société les coche si elle les veut, l’écran dit « 0 € de plus ».','ecrans':'C02'},
 {'id':'Q11','question':'La « Banque » (relevés importés) sert à la « Trésorerie » et à la « Comptabilité » : avec laquelle ?','option_recommandee':'Import et solde avec l’une ou l’autre ; lettrage et rapprochement avec « Comptabilité » seule.','ecrans':'pages « Banque » de la société'},
 {'id':'Q12','question':'La CA3 déposée par le cabinet demande-t-elle aussi « TVA en temps réel » chez le client ? La v8 la liste sous cette fonction, sa note du 19/12 ne demande que « Votre comptable » et « Charges ».','option_recommandee':'Non : « Votre comptable » et « Charges » suffisent au cabinet.','ecrans':'C16, dossier du cabinet, SP8'},
 {'id':'Q13','question':'Grise-t-on aussi d’autres fonctions qui ne servent à rien, comme la « TVA en temps réel » d’une société en franchise en base ? La décision du 22/12 ne cite que « Comptabilité » au micro ; W27 (QW27-6) recommande de griser chaque ligne inutile.','option_recommandee':'Oui : griser avec sa raison une fonction qui ne sert pas ce jour-là (franchise en base sans sortie à venir pour « TVA en temps réel »), sans la bloquer pour le reste (QW27-6).','ecrans':'C01, C04, C04b, C13'},
 {'id':'Q14','question':'Client lié à un cabinet sans la fonction « Comptabilité » : que fait le cabinet dans le dossier ?','option_recommandee':'Comme un exercice « Tenue hors de PILIQI » aujourd’hui (écran R16.1-synthese-tenue-hors-de-piliqi).','ecrans':'dossier du cabinet, C16'},
 {'id':'Q15','question':'La case « Stock » coûte-t-elle 5 € HT par mois, le prix de la case « Stock et fidélité » qu’elle remplace ?','option_recommandee':'Oui, 5 € HT par mois, jusqu’à la réponse de l’éditeur.','ecrans':'C01, C13, SP8, N24.11'},
 {'id':'Q16','question':'Case « Stock » ajoutée par une société qui achète déjà : comment part le stock ?','option_recommandee':'Par un inventaire d’ouverture, ouvert à l’ajout de la case (aujourd’hui fermé dès la première vente d’un produit suivi).','ecrans':'C23, « Inventaire d’ouverture »'},
 {'id':'Q17','question':'Sans la case « Stock », que deviennent les objets d’occasion et le livre de police ?','option_recommandee':'Ils restent dans le forfait avec leur suivi objet par objet : la loi l’impose.','ecrans':'C23, « Livre de police », « Stock et occasions »'},
 {'id':'Q18','question':'Sans la case « Stock », que font « Comptabilité » (stock de clôture, N11.9) et « Chiffres clés » (marge brute au coût de sortie du grand livre du stock) ?','option_recommandee':'La valeur du stock de clôture se saisit à la main, comme pour les matières premières ; le graphique de marge brute des articles suivis ne s’affiche pas (les objets d’occasion gardent leur marge).','ecrans':'N11.9-valider-le-stock, « Clôture de l’exercice », tableaux de bord'},
]

ECARTS=[
 'La maquette dit « de 30 à 490 », « au plus 490 », « plus de 510 » et « 500 ou plus / 500 factures ou plus » : les règles disent de 30 à 480 et « plus de 500 » (N13.5, N24.10, N24.11, N24.14, N24.1 formule propre et cabinet, N25.21, SP8).',
 'La v8 garde « Caisse sécurisée » et « Autant de caisses que vous voulez » dans le forfait et « 500 factures ou plus » : à corriger (décision du 22/12).',
 'Les factures d’acompte ne comptent pas (décision de l’éditeur du 19/12, écrite dans la v8 retenue) : à changer dans `abonnements-formules.md` (« Factures comptées », qui les compte) et dans SP8 (« Ce qui compte »).',
 'Montant de l’exemple Mobile Express : 245,00 € HT aujourd’hui ; à la carte avec toutes les fonctions, 1 compte compris : 79 + 4 × 20 + 12 × 5 + 36 = 255,00 € HT, et 355,00 € HT avec 5 caisses ouvertes (W27). La différence vient des comptes compris (1 au lieu de 3). TVA et TTC à recalculer, et tout ce qui reprend la facture (charges, TVA, CA3, écritures, e-mails, espace de l’éditeur).',
 'La consigne « Stock » (ajoutée au fichier de décision pendant le relevé) : la fonction « Stock et fidélité » devient « Stock », la remise de fidélité passe dans le forfait (`proposition-stock/abonnements-a-la-carte-v9-stock.html`) ; tous les écrans de choix, la page publique et la case « Le stock bas et la fidélité » de N24.11 suivent.',
 'Les états « hors abonnement » (refus d’une page, autorisations grisées, désignation d’un cabinet) n’ont jamais été dessinés : aucune page de la maquette ne les montre.',
]
