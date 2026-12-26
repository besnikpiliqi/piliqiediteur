import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
d=json.load(open('parties/22/inventaire.json'))
g=json.load(open('parties/_global.json'))
regles=[]; elements=[]
def R(cle,decision,raison,**kw):
    regles.append(dict(cle=cle,decision=decision,raison=raison,**kw))
def H(cle,cible,raison): R(cle,'hors',raison,cible_hors=cible)
def AFF(cle,raison): R(cle,'affichage',raison)
def P(cle,cible,raison,**kw): R(cle,'page',raison,cible=cible,**kw)
def DESS(cle,ecran,raison): R(cle,'a_dessiner',raison,ecran=ecran)

# ---------- menus : même compte seulement (règle 7), sinon « hors »
M={}
def m(compte,libelle,cible,raison,decision='hors'):
    M[(compte,libelle)]=(decision,cible,raison)
ADM11='11:F11.4-graphiques-et-tva-d-un-administrateur'
# LF · Montreuil (administrateur d'un établissement)
m('LF L. Fontaine Administrateur · Montreuil','mt montreuil · croix-de-chavaux mobile express · mtr','E22.9-tableau-de-bord-d-un-etablissement-a-faire','la carte de l\'établissement ouvre son tableau de bord : la page « À faire » de L. Fontaine, même compte','page')
m('LF L. Fontaine Administrateur · Montreuil','factures d’achat','05:E5.4-liste-achats','liste des factures d\'achat de l\'établissement : dessinée en partie 05 (autre compte de l\'établissement, H. Perrin) ; aucune page de la partie 22 ne la montre pour ce compte (règle 7)')
# HP
m('HP H. Perrin Responsable','mt montreuil · croix-de-chavaux mobile express · mtr','C21b.1-tableau-de-bord-d-un-etablissement-demandes-et-fiches-a-anonymiser','la carte de l\'établissement ouvre son tableau de bord : la page « À faire » de H. Perrin, même compte','page')
m('HP H. Perrin Responsable','factures d’achat','F22.1-liste-d-achats-de-l-etablissement-origine','la liste des factures d\'achat de H. Perrin : la liste vivante (la page E9.6 est la même liste filtrée sur la source)','page')
# CP
for l,c,r in (('tr troc multimédia siren',ADM11,'tableau de bord de l\'administrateur d\'une société : dessiné en partie 11 (autre société) ; rien en partie 22 pour ce compte'),
              ('tableau de bord',ADM11,'tableau de bord de l\'administrateur d\'une société : dessiné en partie 11 (autre société) ; rien en partie 22 pour ce compte'),
              ('vue d’ensemble','15:F15.7-088-administrateur','« Vue d\'ensemble » de Mon cabinet pour un administrateur : dessinée en partie 15 (autre société)'),
              ('le dossier vu par le cabinet','15:F15.7-098-administrateur','miroir « Le dossier vu par le cabinet » d\'un administrateur : dessiné en partie 15 (autre société)')):
    m('CP C. Perrin Administrateur',l,c,r)
# LF tous les établissements
m('LF L. Fontaine Administrateur, tous','établissements','09:E9.12-etablissements-adresse-de-reception','liste des établissements d\'une société : dessinée en partie 09 (autre société) ; rien en partie 22 pour ce compte')
m('LF L. Fontaine Administrateur, tous','le dossier vu par le cabinet','15:F15.7-098-administrateur','miroir « Le dossier vu par le cabinet » d\'un administrateur : dessiné en partie 15 (R. Lambert, autre société) ; la page de la partie 22 est celle d\'un autre compte (règle 7)')
# RL
for l,c,r in (('at atelier morel siren','15:F15.7-089-administrateur','tableau de bord de l\'administrateur d\'une sélection (« À faire » de Mon cabinet) : dessiné en partie 15 (L. Fontaine, autre société)'),
              ('tableau de bord','15:F15.7-089-administrateur','« À faire » de Mon cabinet pour un administrateur : dessiné en partie 15 (L. Fontaine, autre société) ; la page de la partie 22 est celle d\'un autre compte (règle 7)'),
              ('vue d’ensemble','15:F15.7-088-administrateur','« Vue d\'ensemble » de Mon cabinet pour un administrateur : dessinée en partie 15 (L. Fontaine) ; la page de la partie 22 est celle d\'un autre compte (règle 7)'),
              ('messages','15:F15.7-090-administrateur','« Messages » de Mon cabinet pour un administrateur : dessinés en partie 15 (L. Fontaine) ; la page de la partie 22 est celle d\'un autre compte (règle 7)')):
    m('RL R. Lambert',l,c,r)
# JM Morel
for l,c,r in (('at atelier morel siren','11:E11.5-accueil-de-la-societe','tableau de bord d\'une société : dessiné en partie 11 (autre société)'),
              ('tableau de bord','11:E11.5-accueil-de-la-societe','tableau de bord d\'une société : dessiné en partie 11 (autre société)'),
              ('fournisseurs','04:N4.1-fournisseurs-de-la-societe','fournisseurs de la société : dessinés en partie 04 (S. Haddad, autre société)'),
              ('vue d’ensemble','15:E15.1-088-vue-d-ensemble','« Vue d\'ensemble » de Mon cabinet, vue de J. Morel : dessinée en partie 15 (même compte)'),
              ('messages','15:E15.3-090-messages','« Messages » de Mon cabinet, vus de J. Morel : dessinés en partie 15 (même compte)')):
    m('JM J. Morel Propriétaire',l,c,r)
# NL
for l,c,r in (('le lebrun mobile siren','03:E3.8-a-faire-regimes-et-exercice','tableau de bord de N. Lebrun : dessiné en partie 03 (même compte)'),
              ('tableau de bord','03:E3.8-a-faire-regimes-et-exercice','tableau de bord de N. Lebrun : dessiné en partie 03 (même compte)'),
              ('vue d’ensemble','15:E15.1-088-vue-d-ensemble','« Vue d\'ensemble » de Mon cabinet d\'un propriétaire : dessinée en partie 15 (J. Morel, autre société)'),
              ('messages','15:E15.3-090-messages','« Messages » de Mon cabinet d\'un propriétaire : dessinés en partie 15 (J. Morel, autre société)'),
              ('le dossier vu par le cabinet','15:F15.7-098-echanges-lecture-seule','miroir « Le dossier vu par le cabinet » d\'un propriétaire : dessiné en partie 15 (J. Morel, autre société)')):
    m('NL N. Lebrun Propriétaire',l,c,r)
# CF
for l in ('ma maison ferrand siren','tableau de bord'):
    m('CF C. Ferrand Propriétaire',l,'11:E11.5-accueil-de-la-societe','tableau de bord d\'une société : dessiné en partie 11 (autre société) ; aucune page de la partie 22 ne le montre pour ce compte')
# AM
for l in ('mo mobile express siren','tableau de bord'):
    m('AM A. Morel Administrateur',l,ADM11,'tableau de bord d\'un administrateur d\'une sélection : dessiné en partie 11 (A. Morel, même compte)')
# CD (cabinet)
m('CD Claire D. Propriétaire du cabinet','ca cabinet exemple siren','13:R13.5-identite-du-cabinet','carte du cabinet (identité) : dessinée en partie 13 (candidat à relire)')
m('CD Claire D. Propriétaire du cabinet','nouveau dossier','13:R13.3-dossier-equipe-proposee','« Nouveau dossier » du cabinet : écran dessiné en partie 13 (candidat à relire)')
m('CD Claire D. Propriétaire du cabinet','portefeuille','16:R16.7-journal-des-dossiers-proprietaire','« Portefeuille » du cabinet : écran dessiné en partie 16 (candidat à relire)')
m('CD Claire D. Propriétaire du cabinet','règles fiscales veille et mises à jour','03:E3.4-veille-du-cabinet-versions','veille et mises à jour du cabinet : dessinée en partie 03')
# JM Masson
for l,c,r in (('tr troc multimédia siren','15:E15.7-075-mon-expert-comptable','tableau de bord de J. Masson (bloc « Mon expert-comptable ») : dessiné en partie 15 (même compte)'),
              ('tableau de bord','15:E15.7-075-mon-expert-comptable','tableau de bord de J. Masson (bloc « Mon expert-comptable ») : dessiné en partie 15 (même compte)'),
              ('vue d’ensemble','15:E15.1-088-vue-d-ensemble','« Vue d\'ensemble » de Mon cabinet d\'un propriétaire : dessinée en partie 15 (J. Morel, autre société)'),
              ('messages','15:N15.4-mon-expert-comptable-messages','« Messages » de J. Masson avec son expert-comptable : dessinés en partie 15 (même compte)'),
              ('le dossier vu par le cabinet','15:F15.7-098-echanges-lecture-seule','miroir « Le dossier vu par le cabinet » d\'un propriétaire : dessiné en partie 15 (J. Morel, autre société)')):
    m('JM J. Masson Propriétaire',l,c,r)

for p in d['pages']:
    for e in p['elements']:
        if e['decision']['etat']=='decide' or e['zone']=='note' or e['zone']!='menu': continue
        cle=e['cle']; compte=cle.split('|')[1]; l=cle.split('|')[2]
        hit=[v for (c,lab),v in M.items() if compte.startswith(c) and lab==l]
        if not hit: print('MENU NON DÉCIDÉ',cle); continue
        dec,cible,raison=hit[0]
        if dec=='page': P(cle,cible,raison)
        else: H(cle,cible,raison)
# dédoublonne les règles de menu
seen=set(); r2=[]
for r in regles:
    if r['cle'] in seen: continue
    seen.add(r['cle']); r2.append(r)
regles[:]=r2

# ---------- contenu : livre de police (N. Lebrun, F21b.3)
H('contenu|-|lpfiche','12:E12.1-fiche-rachat','fiche d\'un rachat du livre : dessinée en partie 12 (H. Perrin, autre compte de société)')
H('contenu|fiche du rachat n° -|lpfiche','12:E12.1-fiche-rachat','fiche d\'un rachat du livre : dessinée en partie 12')
H('contenu|bon signé|lpbon','12:E12.1-bon-de-rachat','bon de rachat signé : dessiné en partie 12')
H('contenu|compléter|lpid','21:F21.1-077-livre-de-police-completer-la-piece-d-identite','fenêtre « Compléter la pièce d\'identité » du rachat 2027-147 : dessinée en partie 21 pour le même compte (N. Lebrun)')
H('contenu|changer|lpdecl','12:E12.2-avant-recepisse','saisie d\'un nouveau récépissé de déclaration préalable : fenêtre dessinée en partie 12 (S. Haddad, même écran, autre société)')
H('contenu|modifier|lppap','12:E12.2-ouvrir-un-livre','saisie de l\'ancien livre papier (jour de clôture, lieu de rangement) : fenêtre « Ouvrir un livre » dessinée en partie 12')
H('contenu|nouveau rachat|lpnew','12:E12.1-nouveau-rachat-achat','fenêtre « Nouveau rachat » : dessinée en partie 12')
H('contenu|présenter le livre|lppres','12:E12.1-presenter-le-livre','« Présenter le livre » : page de garde dessinée en partie 12')
DESS('contenu|voir le récépissé|lpdeclvoir','Aperçu du récépissé de déclaration préalable (PDF ou photo joint)','aucune page d\'aucune partie ne montre ce fichier ouvert ; la règle dit qu\'il se joint, se revoit et s\'imprime (livre-de-police-et-occasion.md l. 16)')
DESS('contenu|clore|lpclore','Clôture du livre de police d\'un établissement (confirmation)','aucune page ne montre la clôture d\'un livre ; la règle la cite (ouverture, clôture au journal d\'audit, livre clos lisible : livre-de-police-et-occasion.md l. 19 et l. 23)')
AFF('contenu|lyon e · guillotière lignes|lpsel','sélecteur du livre de l\'établissement : un seul livre affiché, aucun autre écran')
for k,lab in (('contenu|tous|lpfilt','Tous'),('contenu|particuliers|lpfilt','Particuliers'),('contenu|professionnels|lpfilt','Professionnels'),('contenu|pièce manquante|lpfilt','Pièce manquante')):
    AFF(k,'filtre de la liste du livre (« %s ») : change seulement l\'affichage'%lab)

# ---------- E22.9 / C21b.1 : tableau de bord d'un établissement
H('contenu|nouveau devis|go','07:F7.1-creer-devis-natures-et-mentions','page « Créer Devis » : dessinée en partie 07 (autre compte de l\'établissement)')
H('contenu|facture d’achat|go','04:E4.11-nouvelle-facture-d-achat-fournisseur','nouvelle facture d\'achat : dessinée en partie 04')
H('contenu|nouvelle facture|go','04:E4.10-creer-facture-adresse-et-reference','page « Créer une facture » : dessinée en partie 04')
H('contenu|déconnexion|umout','2b:C1-connexion-session-terminee','la déconnexion mène à la page de connexion « la session a pris fin » : dessinée en partie 2b')
H('contenu|tk-mtr--|go','06:E6.3-fiche-ticket-transformer-et-reimprimer','fiche d\'un ticket de caisse : dessinée en partie 06')
H('contenu|fac-mtr--|go','23:E23.1-fiche-facture-paiement-en-attente','fiche d\'une facture à encaisser : dessinée en partie 23 et en partie 07 (candidat à relire)')
H('contenu|voir les factures à encaisser|go','06:E6.2-factures-nature-et-recherche','liste des factures : dessinée en partie 06')
H('contenu|produits en stock bas|go','05:E5.1-liste-produits','liste des produits (stock bas) : dessinée en partie 05')
H('contenu|carte microsd go|go','05:E5.2-fiche-produit-prix','fiche d\'un produit : dessinée en partie 05')
AFF('contenu|voir les chiffres|grmvoir','« Voir les chiffres » d\'un graphique : affichage seul (ecrans.md)')
H('contenu|ouvrir la demande|','21:N21.1-donnees-personnelles-responsable-de-l-etablissement','demandes sur des données personnelles vues par le responsable d\'un établissement : dessinées en partie 21')
H('contenu|ouvrir la fiche|','04:N4.6-fiches-a-anonymiser','fiches à anonymiser de l\'« À faire » : fenêtre dessinée en partie 04')
# « Voir » par route
ROUTE={('factures','retard'):('06:E6.2-factures-nature-et-recherche','liste des factures (en retard) : dessinée en partie 06'),
 ('factures','brouillon'):('06:E6.2-factures-nature-et-recherche','liste des factures (brouillons) : dessinée en partie 06'),
 ('devis','expirent'):('07:F7.8-devis-tuile-a-relancer','liste des devis qui expirent sous 7 jours : dessinée en partie 07'),
 ('devis','transformer'):('07:E7.1-devis-colonne-envoi','liste des devis (acceptés) : dessinée en partie 07'),
 ('achats','brouillon'):('05:E5.4-liste-achats','liste des factures d\'achat (brouillons) : dessinée en partie 05'),
 ('achats','piece'):('05:E5.4-liste-achats','liste des factures d\'achat (pièce manquante) : dessinée en partie 05'),
 ('produits','bas'):('05:E5.1-liste-produits','liste des produits (stock bas) : dessinée en partie 05')}
for p in d['pages']:
    for e in p['elements']:
        if e['decision']['etat']!='decide' and e['cle']=='contenu|voir|go' and p['page'].startswith(('E22.9','C21b.1')):
            r=json.loads(e['data_r']); c,raison=ROUTE[(r['t'],r['f'])]
            if r['t']=='achats':
                if p['page'].startswith('C21b.1'):
                    elements.append(dict(page=p['page'],index=e['i'],libelle=e['libelle'],decision='page',cible='F22.1-liste-d-achats-de-l-etablissement-origine',au_plus_proche=True,raison='liste des factures d\'achat du même compte (H. Perrin) : la liste dessinée, sans filtre « '+r['f']+' » (même écran, autres données)'))
                else:
                    elements.append(dict(page=p['page'],index=e['i'],libelle=e['libelle'],decision='page',cible='F22.1-liste-d-achats-de-l-etablissement-origine',raison='même liste des factures d\'achat de l\'établissement pour un autre compte du même côté (H. Perrin, Montreuil), dessinée dans la partie : Autre exemple'))
            else:
                elements.append(dict(page=p['page'],index=e['i'],libelle=e['libelle'],decision='hors',cible_hors=c,raison=raison))

# ---------- F22.1 : achats
FICHE='F22.1-fiche-d-une-facture-d-achat-origine'
for p in d['pages']:
    if not p['page'].startswith('F22.1'): continue
    for e in p['elements']:
        if e['decision']['etat']=='decide' or e['zone']=='note' or not e['cle'].startswith('contenu|voir ach-mtr'): continue
        if e['libelle'].endswith('000087'):
            elements.append(dict(page=p['page'],index=e['i'],libelle=e['libelle'],decision='page',cible=FICHE,raison='fiche de la facture ACH-MTR-2027-000087, celle que dessine la page (même compte, mêmes données)'))
        else:
            elements.append(dict(page=p['page'],index=e['i'],libelle=e['libelle'],decision='page',cible=FICHE,au_plus_proche=True,raison='autre facture d\'achat du même compte : la fiche dessinée est celle de la 000087 (même écran, autres données)'))
H('contenu|voir le brouillon|go','05:E5.6-fiche-achat','fiche d\'une facture d\'achat en brouillon : dessinée en partie 05 (candidat à relire)')
H('contenu|nouvelle facture d’achat n|go','04:E4.11-nouvelle-facture-d-achat-fournisseur','nouvelle facture d\'achat : dessinée en partie 04')
H('contenu|voir la facture reçue|','09:N9.3-factures-recues','facture reçue de la plateforme agréée (brouillon importé, refusée, en litige) : liste « Factures reçues » dessinée en partie 09')
AFF('contenu|reçue par la plateforme agréée|','pastille de la colonne « Source » : filtre de la liste, la page montre déjà la liste filtrable ; affichage seul')
P('contenu|factures d’achat|go','F22.1-liste-d-achats-de-l-etablissement-origine','fil d\'Ariane de la fiche : retour à la liste des factures d\'achat de H. Perrin (la liste vivante, même compte)')
H('contenu|créer un avoir fournisseur|avfnew','05:N5.3-avoir-recherche','fenêtre « Nouvel avoir fournisseur » (choix de la facture) : dessinée en partie 05')
H('contenu|retourner ce produit|avfnew','05:N5.3-avoir-avec-retour','« Nouvel avoir fournisseur » avec retour du produit : dessiné en partie 05')

# ---------- F21b.2 : questions du comptable et miroir
H('contenu|envoyer la réponse|','15:N15.5-questions-de-votre-comptable','réponse à une question du comptable : écran « Questions de votre comptable » dessiné en partie 15 (H. Perrin, autre compte)')
P('contenu|répondre dans « messages »|','F21b.2-F15.7-090-administrateur-bande','« Messages » de Mon cabinet : le même écran pour un autre compte du même côté (L. Fontaine, administrateur), dessiné dans la partie : Autre exemple')
H('contenu|poser une question sur cet écran|mirask','15:F15.6-098-poser-une-question','fenêtre « Poser une question sur cet écran » : dessinée en partie 15 (J. Morel, même compte)')
DESS('contenu|voir tous les contrôles|go','Onglet « Contrôles » du dossier vu par le cabinet, lecture seule, vue de l\'administrateur','le miroir « à l\'identique » n\'a pas son onglet « Contrôles » dessiné ; seul l\'écran du cabinet (17:R17.2-controles) existe, et un lien de contenu ne passe pas du cabinet à la société')

# ---------- F22.2 : profil de C. Ferrand
H('contenu|changer d’adresse|','2:P3-profil-changer-adresse','fenêtre « Changer d\'adresse de connexion » : dessinée en partie 2 (même compte)')
H('contenu|changer le mot de passe|','2b:P4-profil-mot-de-passe-v2','fenêtre « Changer le mot de passe » : dessinée en partie 2b (même compte)')
H('contenu|mettre en service|','2b:P5-profil-2fa-activer-v2','fenêtre « Mettre en service la double authentification » : dessinée en partie 2b (même compte)')
P('contenu|télécharger mes données|','F22.2-P16-telecharger-mes-donnees-phrase','la fenêtre « Télécharger mes données » : la page P16 de la partie, même compte')
H('contenu|lire|','2b:N11-conditions-generales','texte des conditions générales : dessiné en partie 2b')
AFF('contenu|télécharger (pdf)|','télécharge le PDF des conditions acceptées : aucun autre écran')
AFF('contenu|enregistrer|','enregistre le nom du profil : aucun écran de résultat dessiné, l\'affichage reste celui du profil')
AFF('fenetre|afficher le mot de passe|','œil du champ mot de passe : change seulement l\'affichage')
AFF('fenetre|télécharger|','télécharge le fichier JSON ou PDF des données du compte : aucun autre écran')

# ---------- C21b.2 : fournisseurs d'un administrateur de sélection (A. Morel)
AFF('contenu|exporter|','« Exporter » télécharge un fichier de la liste : aucun autre écran')
H('contenu|nouveau fournisseur|','04:N4.1-nouveau-fournisseur','fenêtre « Nouveau fournisseur » : dessinée en partie 04 (S. Haddad, autre compte de la société)')
H('contenu|sans compte bancaire|','20:E20.7-fournisseurs-de-la-societe-filtres-compte','filtre « Sans compte bancaire » : dessiné en partie 20 (S. Haddad, autre compte de la société)')
H('contenu|compte à confirmer|','20:E20.7-fournisseurs-de-la-societe-filtres-compte','filtre « Compte à confirmer » : dessiné en partie 20 (S. Haddad, autre compte de la société)')
for k in ('contenu|fournisseur ↕|','contenu|siren ↕|','contenu|n° de tva ↕|','contenu|créée dans ↕|','contenu|achats de l’année ↕|'):
    AFF(k,'tri de la colonne : change seulement l\'affichage')
H('contenu|voir|','04:N4.2-fiche-fournisseur-administrateur','fiche d\'un fournisseur vue par A. Morel : dessinée en partie 04 (même compte)')
H('contenu|modifier|','04:N4.1-nouveau-fournisseur','fenêtre de modification d\'un fournisseur : même formulaire que « Nouveau fournisseur », dessiné en partie 04 (candidat à relire)')
H('contenu|archiver|','04:N4.2-archiver-un-fournisseur','fenêtre « Archiver un fournisseur » : dessinée en partie 04 (S. Haddad, autre compte de la société)')

# ---------- C21b.4 : après votre départ (J. Masson)
AFF('contenu|télécharger l’export complet|','télécharge l\'export de la société : aucun autre écran')
P('contenu|enregistrer mon choix|','C21b.4-pdf-attestation-de-depart-garder-jusqu-aux-delais-legaux','le choix « Garder jusqu\'aux délais légaux » enregistré : l\'aperçu de l\'attestation que dessine cette page, même compte')
AFF('fenetre|télécharger le pdf|','télécharge le PDF que l\'aperçu montre déjà : aucun autre écran')
H('fenetre|fermer|','21:N21.8-apres-votre-depart-export-pret','fermer l\'aperçu : la page « Après votre départ » de J. Masson, dessinée en partie 21 (même compte) ; non dessinée en partie 22 sans fenêtre')

out=dict(partie='22',commencer='E22.9-tableau-de-bord-d-un-etablissement-a-faire',regles=regles,elements=elements)
# vérifie les cibles hors
for r in regles+elements:
    c=r.get('cible_hors')
    if c and c not in g: print('CIBLE HORS INCONNUE',c)
json.dump(out,open('parties/22/decisions.json','w'),ensure_ascii=False,indent=1)
print(len(regles),len(elements))
