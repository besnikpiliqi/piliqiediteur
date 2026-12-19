"""Données du plan W (étude du 15/12/2026) : pages à changer, écrans nouveaux, lots, questions.
Lu par faire_plan_w.py (qui écrit plan.json et plan.md) et par verifier_plan_w.py."""

M1D = 'images-module-1d/images-module-'

FACON_TEXTE = {
    'claude': 'à sa place (page de Claude), quatre images recapturées',
    'cabinet': 'écran de l’espace du cabinet, modernisé à sa place ; quatre images recapturées',
    'part': 'page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine ({o}) ne change pas ; quatre images recapturées',
    'part-a-creer': 'page à part à créer dans images-module-1d/ depuis {o} : bande qui commence par « Correction proposée », puis les lignes de la page d’origine telles quelles, puis les nouvelles ; l’original ne change pas ; quatre images',
    'part-passe-c': 'page à part que la passe C du plan V crée dans images-module-1d/ depuis {o} : elle se corrige à sa place une fois créée, ses lignes de la passe C gardées telles quelles, les nouvelles à la fin ; l’original ne change pas ; quatre images recapturées',
    'copie': 'copie identique de {o}, recopiée après elle par script (comme etude-v/scripts/copies_bande_propre_v.py) ; quatre images recapturées',
}

K_MARQUE = 'à revérifier après les lots K'

# ---------------------------------------------------------------------------------------------------------------
# Comptes
HP = 'H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express)'
KB = 'K. Benali · Responsable de l’établissement · Paris 11e · Oberkampf (SAS Mobile Express)'
SH = 'S. Haddad · Propriétaire · SAS Mobile Express'
LF = 'L. Fontaine · Administrateur de tous les établissements · SAS Mobile Express'
NR = 'N. Roux · Vendeur · Montreuil · Croix-de-Chavaux (SAS Mobile Express)'
CD = 'Claire D. · Propriétaire · Cabinet Exemple'
EG = 'É. Garnier · Propriétaire · SAS Brasserie du Quai'
MB = 'M. Bailly · Administrateur de tous les établissements · SAS Brasserie du Quai'
CF = 'C. Ferrand · Propriétaire · SAS Maison Ferrand'
JM = 'J. Morel · Propriétaire · SAS Atelier Morel'
SR = 'S. Renaud · Propriétaire · SARL Hôtel des Tilleuls'
OA = 'Opérateur A · Administrateur de l’éditeur'
VIS = 'visiteur du site public, sans compte'

# ---------------------------------------------------------------------------------------------------------------
# Pages existantes à changer : (page, compte, façon, origine ou source, points, [(texte, règles)], lot)
# « texte » suit la forme des plans U et V : « Changé · « avant » → « après » » ou « Ajout · … ».

PAGES = []


def page(pg, compte, facon, o, points, changements, lot, k=False, note=''):
    PAGES.append({'page': pg, 'compte': compte, 'facon': facon, 'o': o, 'points': points,
                  'changements': changements, 'lot': lot, 'k': k, 'note': note})


# ===== QL, partie 19 et partie 5 (W1)
page(M1D + '19-E19.1-produits.html', HP, 'part', 'images-module-19/E19.1-produits.html', ['QL2'], [
    ('Ajout · bascule « Grouper par modèle » au-dessus de la liste, à gauche de « Colonnes » ; Montreuil n’a aucun modèle : la '
     'liste, ses 11 produits, ses tuiles et « Affichage de 1 à 11 sur 11 » ne changent pas', 'catalogue.md l. 52 ; donnees-fixes-des-images.md l. 177 (le modèle est à Paris 11e)'),
    ('Ajout · bouton « Nouveau modèle » à côté de « Nouveau produit »', 'catalogue.md l. 52 (le modèle se gère par qui crée et modifie les fiches)'),
], 'W1')
page(M1D + '05-E5.2-fiche-produit-prix.html', HP, 'part', 'images-module-05/E5.2-fiche-produit-prix.html', ['QL2'], [
    ('Ajout · sous « Couleur — », la ligne « Modèle — » et le lien « Rattacher à un modèle » (Carte microSD 128 Go n’a ni taille, ni couleur, ni modèle)',
     'catalogue.md l. 52 (une fiche existante se rattache à un modèle ou s’en détache sans rien changer de ses documents ni de son stock)'),
], 'W1')
page('images-module-19/N19.8-etiquettes-de-prix.html', HP, 'claude', None, ['QL2'], [
    ('Ajout · sous « Étiquettes de prix », le champ « Ajouter les déclinaisons d’un modèle », vide, avec la bulle « Aucun modèle dans cet établissement » : '
     'Montreuil n’a aucun modèle, la liste de ses quatre produits ne change pas', 'catalogue.md l. 52 (le modèle sert à imprimer les étiquettes) ; ecrans.md l. 64 et l. 65 (contraste du champ vide)'),
], 'W1')
page(M1D + '05-E5.4-liste-achats.html', HP, 'part', 'images-module-05/E5.4-liste-achats.html', ['QL4'], [
    ('Ajout · bouton « Commandes » à gauche de « Nouvelle facture d’achat » (QM149 : pas de colonne des échéances, voir les questions)',
     'achats-et-stock.md l. 117 ; abonnements.md l. 33 (le bon de commande est dans chaque formule)'),
], 'W1')
page(M1D + '05-E5.5-totaux-par-taux.html', HP, 'part', 'images-module-05/E5.5-totaux-par-taux.html', ['QL3', 'QL4'], [
    ('Ajout · après « Date de la facture du fournisseur * », le champ facultatif « Échéance » et son aide « La date d’échéance écrite sur la facture du fournisseur, s’il en a une. »',
     'prix-et-tva-des-achats.md l. 22 (échéance facultative, celle qu’écrit la facture du fournisseur)'),
    ('Ajout · après « N° de facture du fournisseur * », le champ facultatif « N° du bon de commande »',
     'achats-et-stock.md l. 117 (« Reprendre une commande » recopie son numéro dans le champ du bon de commande)'),
    ('Ajout · bouton « Reprendre une commande » en tête du formulaire, à côté du fournisseur', 'achats-et-stock.md l. 117'),
], 'W1')
page(M1D + '05-E5.6-fiche-achat.html', HP, 'part', 'images-module-05/E5.6-fiche-achat.html', ['QL3'], [
    ('Ajout · après « Date de la facture du fournisseur 13/11/2027 », la ligne « Échéance 13/12/2027 »',
     'prix-et-tva-des-achats.md l. 22 ; donnees-fixes-des-images.md l. 179'),
    ('Ajout · après « Total après avoirs fournisseur 1 037,71 € », la ligne « Restant à payer 864,76 € » et sa bulle « Ce que demande la facture du fournisseur : son HT, la TVA étant autoliquidée, net de ses avoirs fournisseur (926,62 € − 61,86 €). »',
     'prix-et-tva-des-achats.md l. 22 (le restant à payer part du HT quand la TVA est autoliquidée, net des avoirs) ; donnees-fixes-des-images.md l. 179 ; calcul en centimes : 92 662 − 6 186 = 86 476'),
    ('Ajout · bouton « Noter le paiement » à côté de « Créer un avoir fournisseur »',
     'comptabilite.md l. 94 ; prix-et-tva-des-achats.md l. 22'),
], 'W1')
page(M1D + '05-E5.9-prix-de-vente.html', HP, 'part', 'images-module-05/E5.9-prix-de-vente.html', ['QL8'], [
    ('Ajout · avant « Enregistrer », le bloc « Remise de fidélité » : « Seuil 500,00 € HT », « Remise 5 % », « En vigueur depuis le 01/11/2027 » et la phrase « Le cumul HT des ventes d’un client identifié, net des avoirs, se compte depuis sa dernière remise de fidélité ; rien ne s’écrit sur sa fiche. »',
     'catalogue.md l. 83 ; abonnements.md l. 33 (Étendue et Complète ; SAS Mobile Express est dans la Complète, donnees-fixes-des-images.md l. 188) ; donnees-fixes-des-images.md l. 185'),
], 'W1')

# ===== QL, parties 7, 6 (factures répétées) (W2)
page(M1D + '07-E7.4-factures-et-devis-validite-et-conditions.html', HP, 'part', 'images-module-07/E7.4-factures-et-devis-validite-et-conditions.html', ['QL5'], [
    ('Ajout · avant « Enregistrer », le bloc « Logo » : « Aucun logo », le bouton « Déposer un logo » et l’aide « PNG ou JPEG, 1 Mo au plus. Il s’imprime en tête de vos factures, devis et avoirs en PDF, à gauche du nom de l’établissement. »',
     'documents-de-vente.md l. 62 ; emails-audit-fichiers.md l. 86 ; donnees-fixes-des-images.md l. 181 (le logo se dépose à 17:50, après l’heure de cette image)'),
], 'W2')
page(M1D + '07-E7.6-fiche-facture-envois.html', HP, 'part', 'images-module-07/E7.6-fiche-facture-envois.html', ['QL7'], [
    ('Ajout · bouton « Imprimer un bon de livraison » après « Envoyer par e-mail »', 'documents-de-vente.md l. 129 ; donnees-fixes-des-images.md l. 184'),
], 'W2')
page(M1D + '07-E7.2-fiche-devis-accepte-envois.html', HP, 'part', 'images-module-07/E7.2-fiche-devis-accepte-envois.html', ['QL7'], [
    ('Ajout · bouton « Imprimer un bon de livraison » après « Transformer en facture » (le devis accepté porte deux produits, ECO-BT et SD-128)', 'documents-de-vente.md l. 129'),
], 'W2')

# ===== QL, partie 10 (frais), profil, aide, menus (W3)
page('images-module-10/N10.4-mes-notes-de-frais.html', NR, 'claude', None, ['QL6'], [
    ('Ajout · bouton « Ajouter un trajet » à côté de « Déposer une note de frais »', 'charges-et-tva.md l. 50'),
], 'W3')
page('images-module-10/N10.4-deposer-une-note.html', NR, 'claude', None, ['QL6'], [
    ('Ajout · sous le titre « Déposer une note de frais », le lien « C’est un trajet avec mon véhicule ? Ajouter un trajet »', 'charges-et-tva.md l. 50'),
], 'W3')
page(M1D + '2b-P15-profil-appareils-connexions.html', CF, 'part', 'images-module-2b/P15-profil-appareils-connexions.html', ['QL6'], [
    ('Ajout · après « Vos appareils et connexions », la carte « Mes véhicules » : « Aucun véhicule » et le bouton « Ajouter un véhicule » (C. Ferrand, propriétaire de SAS Maison Ferrand, n’en a pas)',
     'charges-et-tva.md l. 51 ; connexion-et-securite.md l. 61'),
], 'W3')
page('site-public/SP10-aide-et-contact.html', VIS, 'claude', None, ['QL9'], [
    ('Ajout · sous « Une question ? Écrivez à l’éditeur. », le lien « L’aide, geste par geste » vers SP14', 'ecrans.md l. 42 et l. 43'),
], 'W3')
page(M1D + '06-E6.11-paiement-titres-restaurant-et-bulle.html', HP, 'part', 'images-module-06/E6.11-paiement-titres-restaurant-et-bulle.html', ['QL9'], [
    ('Changé · « Chèque : le jour où il vous est remis, ou celui où il arrive par la poste. » → « Chèque : le jour où il vous est remis, ou celui où il arrive par la poste. En savoir plus » (le lien ouvre la page d’aide publique du geste)',
     'ecrans.md l. 43'),
], 'W3')
MENU_REG = 'ecrans.md l. 76 (« Écrire à l’éditeur » suit « Aide et contact » dans les trois espaces) ; abonnements.md l. 33 ; donnees-fixes-des-images.md l. 187'
for nom in ('E26.1-menu-du-compte-etablissement-ouvert', 'E26.1-menu-du-compte-etablissement-informations-legales'):
    page(M1D + '26-' + nom + '.html', HP, 'part', 'images-module-26/' + nom + '.html', ['QL10'], [
        ('Changé · « Aide et contact Informations légales » → « Aide et contact Écrire à l’éditeur Informations légales » (sujet du message : « Question de SAS Mobile Express »)', MENU_REG),
    ], 'W3')
for nom in ('E26.2-menu-du-compte-societe-ouvert', 'E26.2-menu-du-compte-societe-informations-legales'):
    page(M1D + '26-' + nom + '.html', SH, 'part', 'images-module-26/' + nom + '.html', ['QL10'], [
        ('Changé · « Aide et contact Informations légales » → « Aide et contact Écrire à l’éditeur Informations légales » (sujet du message : « Question de SAS Mobile Express »)', MENU_REG),
    ], 'W3')
for nom in ('R26.1-menu-du-compte-du-cabinet-ouvert', 'R26.1-menu-du-compte-du-cabinet-informations-legales'):
    page('images-module-26/' + nom + '.html', CD, 'cabinet', None, ['QL10'], [
        ('Changé · « Aide et contact Informations légales » → « Aide et contact Écrire à l’éditeur Informations légales » (sujet du message : « Question de Cabinet Exemple »)', MENU_REG),
    ], 'W3')
    page(M1D + '26-' + nom + '.html', CD, 'copie', 'images-module-26/' + nom + '.html', ['QL10'], [
        ('Changé · comme sa source : « Aide et contact Informations légales » → « Aide et contact Écrire à l’éditeur Informations légales »', MENU_REG),
    ], 'W3')
page('images-module-1d/NC1-menu-du-compte-administration-du-cabinet.html', CD, 'claude', None, ['QL10'], [
    ('Changé · « Aide et contact Informations légales » → « Aide et contact Écrire à l’éditeur Informations légales » (sujet du message : « Question de Cabinet Exemple »)', MENU_REG),
], 'W3')
for nom, cpt in (('F26.20-menu-du-compte-panneau-proprietaire', SH), ('F26.20-menu-du-compte-panneau-administrateur', LF)):
    page('images-module-26/' + nom + '.html', cpt, 'claude', None, ['QL10'], [
        ('Ajout · ligne de bande seule : « Écran touché · “Écrire à l’éditeur”, après “Aide et contact”, s’ajoute aussi à ce menu, non redessiné ici : les quatre entrées de E26.1 s’y ajoutent » ; l’écran ne change pas',
         'ecrans.md l. 76'),
    ], 'W3', note='bande seule : l’écran ne change pas')

# ===== Formules : N24.1, N24.4 (W4) puis N24.3, N24.5 et le reste (W5)
F_A = 'Un seul prix, sans limite : caisses, comptes, documents, plateforme agréée et export au départ.'
F_A2 = 'Formule Complète : sans limite de factures, avec toutes les fonctions de PILIQI.'
F_B = '49,00 € HT par établissement ouvert et par mois, tout compris, au jour près.'
F_B2 = '49,00 € HT par établissement et par mois, au jour près.'
REG_ENTETE = ('abonnements.md l. 24 à l. 26 (trois formules ; la Complète : 49 €, sans limite, avec toutes les fonctions ; « tout compris » ne se dit plus quand '
              'les autres formules en ont moins) et l. 35 (aucune API) ; abonnements.md l. 15 (prix fictifs jusqu’à l’accord écrit de l’éditeur : « Prix fictif » reste) ; '
              'données fixes proposées W1 (formule de chaque société)')
BOUTON = ('Ajout · bouton « Changer de formule » sous le prix, pour le propriétaire seul, comme « Résilier l’abonnement »',
          'abonnements.md l. 31 (il en change seul, comme il résilie) et l. 47 ; abonnements.md l. 73 (double authentification, jamais depuis un poste reconnu)')
ENTETE = [('Changé · « %s » → « %s »' % (F_A, F_A2), REG_ENTETE), ('Changé · « %s » → « %s »' % (F_B, F_B2), REG_ENTETE)]
# pages de l'en-tête (relevé du 15/12/2026, o-avants-formules.txt) : leur compte, lot, et le bouton (là où « Résilier l’abonnement » est un bouton du propriétaire)
N241 = [
    ('N24.1-abonnement-actif', SH, True), ('N24.1-abonnement-carte-expire', SH, True), ('N24.1-abonnement-en-retard', SH, True),
    ('N24.1-abonnement-mandat-revoque', SH, True), ('N24.1-abonnement-paiement-echoue', SH, True), ('N24.1-abonnement-poste-reconnu', SH, False),
    ('N24.1-abonnement-prix-annonce', SH, True), ('N24.1-abonnement-resiliation-a-venir', SH, False), ('N24.1-abonnement-resiliee', JM, False),
    ('N24.1-abonnement-suspendue-par-l-editeur', JM, False), ('N24.1-abonnement-suspendue-pour-impaye', JM, False),
    ('N24.1-abonnement-suspension-annoncee', SH, True), ('N24.1-abonnement-vue-de-l-administrateur', LF, False),
    ('N24.1-abonnement-cabinet', CD, True), ('N24.1-abonnement-cabinet-espace-du-cabinet', CD, True),
]
COPIES_N241 = {
    'N24.1-abonnement-vue-de-l-administrateur': [M1D + '24-N24.1-abonnement-vue-de-l-administrateur.html',
                                                 'images-module-1c/images-module-24-N24.1-abonnement-vue-de-l-administrateur.html'],
    'N24.1-abonnement-cabinet': [M1D + '24-N24.1-abonnement-cabinet.html'],
    'N24.1-abonnement-cabinet-espace-du-cabinet': [M1D + '24-N24.1-abonnement-cabinet-espace-du-cabinet.html'],
}
for nom, cpt, bouton in N241:
    ch = list(ENTETE)
    if bouton:
        ch.append(BOUTON)
    if nom == 'N24.1-abonnement-poste-reconnu':
        ch.append(('Ajout · bouton « Changer de formule » sous le prix ; depuis ce poste reconnu, il ouvre le refus de N24.10 (« L’abonnement ne se gère pas depuis un poste reconnu. »)',
                   'abonnements.md l. 73'))
    if nom.startswith('N24.1-abonnement-cabinet'):
        ch.append(('Ajout · ligne de bande : « Données fixes · Cabinet Exemple est dans la formule Complète ; sa ligne “Espace du cabinet” est au prix d’un établissement de sa formule, sans supplément »',
                   'abonnements.md l. 41 et l. 42'))
    page('images-module-24/' + nom + '.html', cpt, 'claude', None, ['F'], ch, 'W4')
    for c in COPIES_N241.get(nom, []):
        page(c, cpt, 'copie', 'images-module-24/' + nom + '.html', ['F'],
             [('Changé · comme sa source : « %s » → « %s » ; « %s » → « %s »%s' % (F_A, F_A2, F_B, F_B2, ' ; bouton « Changer de formule »' if bouton else ''), REG_ENTETE)], 'W4')
for nom in ('N24.4-resilier-date-future', 'N24.4-resilier-fenetre', 'N24.4-resilier-refus-code', 'N24.4-resilier-refus-nom', 'N24.4-resilier-refus-poste-reconnu'):
    page('images-module-24/' + nom + '.html', SH, 'claude', None, ['F'], ENTETE + [BOUTON], 'W4',
         note='la page « Abonnement » derrière la fenêtre suit N24.1-abonnement-actif ; la fenêtre ne change pas')
for nom in ('N24.3-fenetre-carte', 'N24.3-fenetre-code-incorrect', 'N24.3-fenetre-prelevement-sepa', 'N24.3-regler-maintenant-choix',
            'N24.3-regler-maintenant-rien-a-payer', 'N24.3-regler-maintenant-virement'):
    page('images-module-24/' + nom + '.html', SH, 'claude', None, ['F'], ENTETE + [BOUTON], 'W5',
         note='la page « Abonnement » derrière la fenêtre suit N24.1-abonnement-actif ; la fenêtre ne change pas')
for nom, bouton in (('N24.5-reactiver-fenetre', True), ('N24.5-reactiver-refus-societe-effacee', False), ('N24.5-reactiver-refus-societe-revoquee', False)):
    ch = list(ENTETE)
    if bouton:
        ch.append(('Changé · « Votre abonnement reprend aujourd’hui : vos établissements ouverts sont comptés dès ce jour. » → « Votre abonnement reprend aujourd’hui dans la formule Complète, votre dernière formule : vos établissements ouverts sont comptés dès ce jour. Vous en changerez ensuite depuis la page Abonnement. »',
                   'abonnements.md l. 31, l. 47 et l. 90 ; QM145 (décision de Claude, option recommandée)'))
    page('images-module-24/' + nom + '.html', JM, 'claude', None, ['F'], ch, 'W5')

E241_A = 'Depuis le 06/12/2027, PILIQI compte vos établissements ouverts : 49,00 € HT (58,80 € TTC) par établissement et par mois, au jour près.'
E241_B = 'Depuis le 06/12/2027, PILIQI compte vos établissements ouverts dans la formule Complète, sans limite de factures : 49,00 € HT (58,80 € TTC) par établissement et par mois, au jour près.'
page(M1D + '24-E24.1-verification-validee-abonnement-administrateur.html', MB, 'part', 'images-module-24/E24.1-verification-validee-abonnement-administrateur.html', ['F'], [
    ('Changé · « %s » → « %s »' % (E241_A, E241_B), 'abonnements.md l. 44 (« Votre abonnement commence » montre la formule) et l. 26 ; données fixes proposées W1 (SAS Brasserie du Quai dans la Complète, choisie avant sa validation du 06/12/2027)'),
], 'W5')
page('images-module-1c/images-module-24-E24.1-verification-validee-abonnement-administrateur.html', MB, 'copie',
     M1D + '24-E24.1-verification-validee-abonnement-administrateur.html', ['F'], [
    ('Changé · comme sa source : « %s » → « %s »' % (E241_A, E241_B), 'abonnements.md l. 44'),
], 'W5')
page(M1D + '24-E24.1-verification-validee-abonnement-proprietaire.html', EG, 'part', 'images-module-24/E24.1-verification-validee-abonnement-proprietaire.html', ['F'], [
    ('Changé · « %s » → « %s »' % (E241_A, E241_B), 'abonnements.md l. 44 et l. 26 ; données fixes proposées W1'),
], 'W5')
page(M1D + '24-E24.5-creation-derniere-etape-apres-la-validation.html', CF, 'part', 'images-module-24/E24.5-creation-derniere-etape-apres-la-validation.html', ['F'], [
    ('Changé · « Dès son ouverture, cet établissement est compté dans votre abonnement : 49,00 € HT par mois » → « Dès son ouverture, cet établissement est compté dans votre formule Complète : 49,00 € HT par mois, sans limite de factures »',
     'abonnements.md l. 26 ; données fixes proposées W1 (SAS Maison Ferrand dans la Complète)'),
], 'W5')
page(M1D + '24-E24.6-a-faire-changement-de-prix.html', SH, 'part', 'images-module-24/E24.6-a-faire-changement-de-prix.html', ['F'], [
    ('Changé · « Le prix de l’abonnement change le 01/04/2028. Il passe à 54,00 € HT par établissement et par mois ; » → « Le prix de la formule Complète change le 01/04/2028. Il passe à 54,00 € HT par établissement et par mois ; »',
     'abonnements.md l. 24 (un nouveau prix est une nouvelle formule datée) ; donnees-fixes-des-images.md l. 188 (SAS Mobile Express dans la Complète)'),
], 'W5')
page(M1D + '24-E24.8-premieres-etapes-rien-n-est-facture.html', EG, 'part', 'images-module-24/E24.8-premieres-etapes-rien-n-est-facture.html', ['F'], [
    ('Ajout · après l’étape « Choisir le régime de TVA de la société », l’étape « Choisir votre formule », sa phrase « La Légère s’applique tant que vous n’en choisissez pas une autre ; vous en changez jusqu’à la validation. » et « À faire »',
     'abonnements.md l. 31 (choix pendant les premières étapes, la Légère sans choix)'),
    ('Changé · « Ensuite, 49,00 € HT par établissement ouvert et par mois. » → « Ensuite, le prix de votre formule : 15,00 €, 29,00 € ou 49,00 € HT par établissement et par mois. »',
     'abonnements.md l. 26 ; abonnements.md l. 15 (« Prix fictif » reste)'),
], 'W5')
page(M1D + '24-E24.9-conditions-generales-abonnement.html', VIS, 'part-a-creer', 'images-module-24/E24.9-conditions-generales-abonnement.html', ['F'], [
    ('Changé · « L’abonnement coûte 49,00 € HT par établissement ouvert et par mois, tout compris : caisses, comptes, documents, plateforme agréée de facturation électronique, courrier recommandé de la vérification, export de vos données au départ. » → « L’abonnement se prend dans l’une de trois formules, chacune à un prix HT par établissement compté et par mois : Légère, 15,00 € HT, jusqu’à 50 factures par mois ; Étendue, 29,00 € HT, jusqu’à 300 factures par mois, avec les chiffres clés, les graphiques et la trésorerie ; Complète, 49,00 € HT, sans limite, avec toutes les fonctions. Chaque formule comprend les caisses, les comptes, les documents, la plateforme agréée de facturation électronique, le courrier recommandé de la vérification et l’export de vos données au départ. »',
     'abonnements.md l. 26 et l. 44 (les conditions ont une partie « Abonnement »)'),
    ('Ajout · à la fin du paragraphe 1 : « Seules les factures comptent, une fois, le jour de leur émission. Au-delà de la limite, rien ne s’arrête : chaque facture en plus coûte 0,20 € HT, sans que le mois coûte jamais plus que dans une formule plus haute. Vous changez de formule quand vous voulez : monter prend effet le jour même, descendre à la fin du jour que vous choisissez, et le jour du changement compte à la plus haute des deux. »',
     'abonnements.md l. 27, l. 28 et l. 31'),
    ('Changé · « Le prix ne change pas pendant les douze mois qui suivent la validation de votre société. » → « Pendant les douze mois qui suivent la validation de votre société, chaque formule garde pour vous le prix, la limite et le supplément du jour de la validation, même si vous changez de formule. »',
     'abonnements.md l. 36'),
], 'W5')
page(M1D + '24-E24.9-conditions-changent-prix.html', CF, 'part-a-creer', 'images-module-24/E24.9-conditions-changent-prix.html', ['F'], [
    ('Changé · « Le prix de l’abonnement passe à 54,00 € HT par établissement et par mois le 01/04/2028 » → « Le prix de la formule Complète passe à 54,00 € HT par établissement et par mois le 01/04/2028 »',
     'abonnements.md l. 24 ; données fixes proposées W1 (SAS Maison Ferrand dans la Complète)'),
], 'W5')
page('images-module-24/EM24.11-email-le-prix-change.html', SH, 'claude', None, ['F'], [
    ('Changé · « Le prix de votre abonnement PILIQI change le 01/04/2028 » → « Le prix de votre formule Complète change le 01/04/2028 » (objet de l’e-mail)', 'abonnements.md l. 24 ; donnees-fixes-des-images.md l. 188'),
    ('Changé · « Le prix de votre abonnement change le 01/04/2028 » → « Le prix de la formule Complète, la vôtre, change le 01/04/2028 »', 'abonnements.md l. 24'),
], 'W5')
page('images-module-24/N24.6-facture-de-piliqi-deux-territoires.html', SH, 'claude', None, ['F'], [
    ('Changé · « Abonnement PILIQI du 01/11/2027 au 30/11/2027 » → « Abonnement PILIQI, formule Complète, du 01/11/2027 au 30/11/2027 » ; montants et lignes inchangés',
     'abonnements.md l. 54 (prix mensuel HT de la formule) et l. 26'),
], 'W5')
page('images-module-24/N24.6-avoir-de-piliqi.html', SH, 'claude', None, ['F'], [
    ('Changé · « Correction de l’abonnement PILIQI du 01/10/2027 au 31/10/2027 » → « Correction de l’abonnement PILIQI, formule Complète, du 01/10/2027 au 31/10/2027 » ; montants inchangés',
     'abonnements.md l. 54'),
], 'W5')
page('images-module-24/N24.8-changement-de-prix.html', SH, 'claude', None, ['F'], [
    ('Changé · « Le prix de l’abonnement passe à 54,00 € HT le 01/04/2028. » → « Le prix de la formule Complète passe à 54,00 € HT le 01/04/2028. »', 'abonnements.md l. 24'),
], 'W5')
page('images-module-25/N25.16-avoir-de-piliqi.html', OA, 'claude', None, ['F'], [
    ('Changé · « Abonnement d’octobre 2027 · un établissement en moins : −49,00 € HT » → « Abonnement d’octobre 2027, formule Complète · un établissement en moins : −49,00 € HT »', 'abonnements.md l. 54'),
], 'W5')
page('images-module-25/N25.16-facture-de-piliqi.html', OA, 'claude', None, ['F'], [
    ('Ajout · après « Société SAS Mobile Express », la ligne « Formule Complète »', 'abonnements.md l. 54 ; donnees-fixes-des-images.md l. 188'),
], 'W5')
page('images-module-25/N25.4-fiche-societe-validee-abonnement.html', OA, 'claude', None, ['F'], [
    ('Ajout · après « État Actif », la ligne « Formule Complète », sans prix : la fiche d’une société ne montre aucun montant', 'abonnements.md l. 24 et l. 26 ; administration-de-l-editeur.md l. 44 (jamais un montant sur la fiche) ; donnees-fixes-des-images.md l. 188'),
], 'W5')
page('site-public/SP8-abonnements.html', VIS, 'claude', None, ['F', 'QL3', 'QL4', 'QL8'], [
    ('Changé · « Vos chiffres clés, vos graphiques et votre trésorerie » → « Vos chiffres clés, vos graphiques et votre trésorerie, avec ses semaines à venir » (carte Étendue)',
     'abonnements.md l. 26 et l. 33'),
    ('Ajout · dans la carte Étendue, sous la ligne de ses chiffres clés, la ligne cochée « Les commandes proposées depuis le stock bas et la remise de fidélité »', 'abonnements.md l. 33'),
    ('Ajout · dans le tableau « Les formules, ligne par ligne », après la ligne des chiffres clés, la ligne « Semaines à venir de la trésorerie, commandes proposées depuis le stock bas, remise de fidélité » : « Non », « Oui », « Oui »',
     'abonnements.md l. 33'),
    ('Ajout · dans « Ce qui est compris dans chaque formule », après « Export complet au départ » : « Factures répétées, déclinaisons, commandes aux fournisseurs, logo, indemnités kilométriques et bons de livraison » et « Écrire à l’éditeur, et l’aide, geste par geste »',
     'abonnements.md l. 33 (dans chaque formule ; l’aide publique pour tous) ; abonnements.md l. 35 (aucune API n’est écrite)'),
], 'W5')

# ===== Pages partagées avec les lots K (W6, le dernier)
page(M1D + '06-E6.2-factures-nature-et-recherche.html', HP, 'part', 'images-module-06/E6.2-factures-nature-et-recherche.html', ['QL1'], [
    ('Ajout · bouton « Modèles répétés » à gauche de « Nouvelle facture » ; Montreuil n’a aucun modèle répété : la tuile « À émettre 2 », la liste et ses compteurs ne changent pas (QM150)',
     'documents-de-vente.md l. 115 à l. 120 ; abonnements.md l. 33 ; hebergement-chantiers-location.md l. 114 (« À émettre (n) » est un bouton de la liste des modèles, comme celui des contrats de location, N8.7)'),
], 'W6', k=True)
page(M1D + '10-E10.4-tresorerie.html', SH, 'part', 'images-module-10/E10.4-tresorerie.html', ['QL3'], [
    ('Ajout · sous le titre « Trésorerie », deux onglets : « Aujourd’hui » (ouvert, l’écran d’aujourd’hui) et « Semaines à venir » (N10.7)', 'comptabilite.md l. 106 ; abonnements.md l. 33'),
    ('Ajout · sous « Fournisseurs à payer 17 566,80 € », la ligne « Restant à payer des achats validés, net de leurs avoirs fournisseur »',
     'prix-et-tva-des-achats.md l. 22 ; comptabilite.md l. 105 ; donnees-fixes-des-images.md l. 178 (les 17 566,80 € sont le restant à payer)'),
], 'W6', k=True)
page(M1D + '10-E10.4-tresorerie-sans-releve.html', SH, 'part', 'images-module-10/E10.4-tresorerie-sans-releve.html', ['QL3'], [
    ('Ajout · sous le titre « Trésorerie », deux onglets : « Aujourd’hui » (ouvert) et « Semaines à venir » (N10.7-tresorerie-semaines-a-venir-sans-releve)', 'comptabilite.md l. 106'),
    ('Ajout · sous « Fournisseurs à payer », la ligne « Restant à payer des achats validés, net de leurs avoirs fournisseur »', 'prix-et-tva-des-achats.md l. 22'),
], 'W6', k=True)

# Pages relues, qui ne changent pas (relevé du 15/12/2026)
RELUES = [
    ('site-public/SP1-accueil.html', 'dit déjà « Trois formules : 15 €, 29 € ou 49 € HT par établissement et par mois, sans engagement. »'),
    ('site-public/SP2-ce-que-fait-piliqi.html', 'dit déjà « Ce paiement est dans la formule Complète. » (abonnements.md l. 35)'),
    (M1D + '24-E24.3-societe-resiliee-factures-et-reactivation.html', '« 58,80 € TTC restent dus » : novembre de SAS Atelier Morel dans la Complète (W1)'),
    (M1D + '25-E25.3-societe-revoquee.html', '« 58,80 € TTC restent dus » : même facture, même formule (W1)'),
    ('images-module-24/EM24.2-email-paiement-refuse.html', 'montants de la Complète (l. 188)'),
    ('images-module-24/EM24.3-email-facture-en-retard.html', 'montants de la Complète (l. 188)'),
    ('images-module-24/EM24.4-email-rappel-facture-carte.html', 'montants de la Complète (l. 188)'),
    ('images-module-24/EM24.6-email-societe-suspendue-pour-impaye.html', 'montants de la Complète (l. 188)'),
    ('images-module-24/EM24.1-email-votre-facture-prelevement.html', 'montre seulement le TTC de la Complète'),
    ('images-module-24/EM24.1-email-votre-facture-carte.html', 'montre seulement le TTC de la Complète'),
    ('images-module-24/N24.2-factures-de-piliqi-avec-factures-avoir-et-reste-du.html', 'liste des factures de SAS Mobile Express, Complète, sans supplément : rien à ajouter'),
    (M1D + '24-E24.10-apres-votre-depart-factures-de-piliqi.html', '29,40 € TTC dus = 24,50 € HT, la moitié d’un mois de la Complète (4 900 ÷ 2 = 2 450 centimes) : juste avec SARL Troc Multimédia dans la Complète (W1)'),
    ('images-module-25/N25.16-vue-du-mois.html', 'factures de sociétés dans la Complète (W1), sans supplément'),
    (M1D + '24-E24.5-etablissements-compte-ce-mois.html', 'aucun prix à l’écran'),
    ('images-module-26/E26.1-menu-du-compte-etablissement-ferme.html', 'menu fermé (QL10, ecrans.md B)'),
    ('images-module-07/N7.1-lien-devis-professionnel.html', 'le devis montré est envoyé avant tout logo (QL5)'),
    ('images-module-11/F11.2-a-faire-et-a-surveiller-montreuil.html', 'aucun modèle répété à Montreuil (QL1)'),
    ('images-module-04/E4.3-fiche-client-professionnel.html', 'la remise de fidélité ne met rien sur la fiche (QL8)'),
    ('images-module-10/N10.5-banque-comptes-et-operations.html', 'retirée du plan QL3 (QM148) : aucune opération des relevés montrés ne paie un achat des données fixes'),
]

# ---------------------------------------------------------------------------------------------------------------
# Écrans nouveaux : un écran a une page par état (vide, rempli, refus) ; « téléphone » est la capture à 390 px de chaque
# page d'état (quatre images par page : clair et sombre, 1 280 et 390 px), dont la mise en page se dit ici.
# (écran, nom, dossier, départ, compte, lot, k, ce qui se montre, règles, données, [(suffixe, état, textes exacts)], téléphone)

ECRANS = []


def ecran(num, nom, dossier, depart, compte, lot, quoi, regles, donnees, etats, telephone, k=False, points=()):
    ECRANS.append({'num': num, 'nom': nom, 'dossier': dossier, 'depart': depart, 'compte': compte, 'lot': lot, 'k': k,
                   'quoi': quoi, 'regles': regles, 'donnees': donnees, 'etats': etats, 'telephone': telephone, 'points': list(points)})


# ----- QL2, déclinaisons (W1 ; N19.14 en W6)
ecran('N19.11', 'produits-groupes-par-modele', 'images-module-19', M1D + '19-E19.1-produits.html', KB, 'W1',
      '« Produits » de Paris 11e · Oberkampf, bascule « Grouper par modèle » ouverte',
      'catalogue.md l. 51 et l. 52 ; demandes-repetees.md l. 34', 'donnees-fixes-des-images.md l. 177', [
          ('-vide', 'vide', ['Grouper par modèle', 'Aucun modèle dans cet établissement : la liste reste celle des fiches.', 'Nouveau modèle']),
          ('', 'rempli', ['Grouper par modèle', 'Coque cuir iPhone 15', 'CCU-IP15', '3 déclinaisons', '13 en stock', 'Noir', 'CCU-IP15-NOI', '6', 'Marron', 'CCU-IP15-MAR', '4', 'Bleu', 'CCU-IP15-BLE', '3', '29,90 €']),
          ('-refus-deja-dans-le-modele', 'refus', ['Rattacher à un modèle', 'Ce modèle a déjà une déclinaison Noir.']),
      ], 'le modèle en carte (nom, nombre de déclinaisons, stock), ses déclinaisons dessous', points=['QL2'])
ecran('N19.12', 'fiche-modele', 'images-module-19', 'images-module-19/N19.2-fiche-comptage-brouillon.html', KB, 'W1',
      'fiche du modèle « Coque cuir iPhone 15 » et sa grille taille × couleur',
      'catalogue.md l. 52 ; CLAUDE.md, « Rappels » (un produit suivi naît d’un achat, d’un inventaire d’ouverture ou du livre de police) ; demandes-repetees.md l. 34',
      'donnees-fixes-des-images.md l. 177', [
          ('-vide', 'vide', ['Nouveau modèle', 'Les déclinaisons naissent d’un achat, d’un inventaire d’ouverture ou du livre de police.']),
          ('', 'rempli', ['Coque cuir iPhone 15', 'Protection', 'Sans taille', 'Noir 6', 'Marron 4', 'Bleu 3', 'Seuil d’alerte 1', 'Détacher', 'Archiver le modèle']),
          ('-detacher', 'refus', ['Détacher CCU-IP15-BLE de ce modèle ?', 'La fiche, ses documents et son stock ne changent pas.', 'Annuler', 'Détacher']),
      ], 'la grille devient une liste, une ligne par case', points=['QL2'])
ecran('N19.13', 'saisie-en-grille-achat', 'images-module-19', M1D + '05-E5.5-totaux-par-taux.html', KB, 'W1',
      'saisie en grille dans « Nouvelle facture d’achat » de Paris 11e, pas encore enregistrée',
      'catalogue.md l. 52 ; achats-et-stock.md l. 117 (rien) ; CLAUDE.md, « Rappels »', 'donnees-fixes-des-images.md l. 177', [
          ('-vide', 'vide', ['Saisir en grille', 'Coque cuir iPhone 15', 'Noir', 'Marron', 'Bleu']),
          ('', 'rempli', ['Accessoires Pro Distribution', 'Noir 4', 'Marron 2', 'Bleu 6', 'PU HT 11,20 €', '3 lignes']),
          ('-refus-quantite', 'refus', ['La quantité est un nombre entier.']),
      ], 'une ligne par case remplie', points=['QL2'])
ecran('N19.14', 'choix-de-la-declinaison-a-la-caisse', 'images-module-19', M1D + '06-E6.1-caisse-remise-et-attente.html', KB, 'W6',
      'choix de la déclinaison à la caisse de Paris 11e · Oberkampf, panier pas encore encaissé',
      'catalogue.md l. 52', 'donnees-fixes-des-images.md l. 177', [
          ('-recherche', 'vide', ['coque cuir', 'Coque cuir iPhone 15', '3 déclinaisons']),
          ('', 'rempli', ['Coque cuir iPhone 15', 'Noir · 6', 'Marron · 4', 'Bleu · 3', 'Marron', '29,90 €']),
          ('-refus-sans-stock', 'refus', ['Plus de stock pour cette déclinaison dans l’établissement.']),
      ], 'la fenêtre prend tout l’écran', k=True, points=['QL2'])

# ----- QL3 et QL4, achats (W1, W2 ; N10.7 en W6)
ecran('N5.10', 'noter-le-paiement', 'images-module-05', M1D + '05-E5.6-fiche-achat.html', HP, 'W1',
      'fenêtre « Noter le paiement » de la fiche de ACH-MTR-2027-000088',
      'comptabilite.md l. 94 ; prix-et-tva-des-achats.md l. 22 (« Noter le paiement » : date, puis virement, prélèvement, chèque ou carte, jamais espèces) ; caisse-et-clotures.md l. 27 (le comptage ne sort aucune espèce pour un achat)',
      'donnees-fixes-des-images.md l. 179', [
          ('-vide', 'vide', ['Noter le paiement', 'Restant à payer 864,76 €', 'Date du paiement', 'Mode', 'Virement', 'Prélèvement', 'Chèque', 'Carte']),
          ('', 'rempli', ['03/12/2027', 'Virement', 'Une fois noté, l’achat est payé le 03/12/2027, sort des achats à payer et reste proposé à la banque, qui confirmera le paiement. Vous pouvez le retirer tant qu’aucune opération ne l’a confirmé.', 'Annuler', 'Noter le paiement']),
          ('-refus-date', 'refus', ['La date du paiement ne peut pas être après aujourd’hui.']),
      ], 'la fenêtre prend tout l’écran', points=['QL3'])
ecran('N5.11', 'commandes', 'images-module-05', M1D + '05-E5.4-liste-achats.html', HP, 'W1',
      'liste « Commandes » de Montreuil, ouverte depuis « Factures d’achat »',
      'achats-et-stock.md l. 117 ; abonnements.md l. 33 ; ecrans.md l. 71 (refus : R. Diallo, vendeur, sans « Factures d’achat : voir »)', 'donnees-fixes-des-images.md l. 180', [
          ('-vide', 'vide', ['Commandes', 'Aucune commande', 'Nouvelle commande']),
          ('', 'rempli', ['BC-MTR-2027-000001', 'Caisse Pro Solutions', '03/12/2027', 'Envoyée', 'Affichage de 1 à 1 sur 1']),
          ('-refus-vendeur', 'refus', ['Cette page n’est pas ouverte à votre compte.']),
      ], 'chaque commande en carte', points=['QL4'])
ecran('N5.12', 'nouvelle-commande', 'images-module-05', M1D + '05-E5.5-totaux-par-taux.html', HP, 'W1',
      '« Nouvelle commande » de Montreuil, brouillon sans numéro',
      'achats-et-stock.md l. 117 ; demandes-repetees.md l. 34', 'donnees-fixes-des-images.md l. 180', [
          ('-vide', 'vide', ['Nouvelle commande', 'Fournisseur *', 'Proposer depuis le stock bas']),
          ('', 'rempli', ['Caisse Pro Solutions', 'Carte microSD 128 Go', 'SD-128', '28', 'PU HT indicatif', 'Enregistrer le brouillon', 'Envoyer la commande']),
          ('-refus-sans-fournisseur', 'refus', ['Choisissez le fournisseur de la commande.']),
      ], 'une colonne', points=['QL4'])
ecran('N5.13', 'proposer-depuis-le-stock-bas', 'images-module-05', M1D + '05-E5.5-totaux-par-taux.html', HP, 'W2',
      'fenêtre « Proposer depuis le stock bas » de la commande à Caisse Pro Solutions',
      'achats-et-stock.md l. 117 ; abonnements.md l. 33 et l. 48 (QM140)', 'donnees-fixes-des-images.md l. 180 et l. 188', [
          ('-vide', 'vide', ['Aucun produit de ce fournisseur n’est sous son seuil.']),
          ('', 'rempli', ['SD-128', 'Ventes des 28 jours 26', 'Seuil 3', 'Stock 1', 'Commandé 0', 'Proposé 28', 'Ajouter à la commande']),
          ('-formule-legere', 'refus', ['Nouvelle commande', 'Caisse Pro Solutions']),
      ], 'une ligne par produit', points=['QL4'])
ecran('N5.14', 'commande', 'images-module-05', M1D + '05-E5.6-fiche-achat.html', HP, 'W2',
      'fiche de la commande BC-MTR-2027-000001, son envoi et son PDF',
      'achats-et-stock.md l. 117', 'donnees-fixes-des-images.md l. 180', [
          ('-brouillon', 'vide', ['Brouillon', 'Envoyer la commande']),
          ('', 'rempli', ['BC-MTR-2027-000001', 'Envoyée', 'Envoyée le 03/12/2027 à 16:05', 'factures@caisseprosolut.example', 'Télécharger le PDF', 'Annuler la commande', 'Reçu 0 sur 28']),
          ('-refus-annuler', 'refus', ['Une commande reçue en partie ne s’annule plus.']),
      ], 'une colonne', points=['QL4'])
ecran('N5.15', 'reprendre-une-commande', 'images-module-05', M1D + '05-E5.5-totaux-par-taux.html', HP, 'W2',
      '« Reprendre une commande » dans une nouvelle facture d’achat de Caisse Pro Solutions, pas encore enregistrée',
      'achats-et-stock.md l. 117', 'donnees-fixes-des-images.md l. 180', [
          ('-vide', 'vide', ['Aucune commande envoyée de ce fournisseur.']),
          ('', 'rempli', ['Reprendre une commande', 'BC-MTR-2027-000001', 'N° du bon de commande', 'SD-128', '28']),
          ('-quantite-au-dessus', 'refus', ['Plus que la quantité commandée (28) : vérifiez la livraison.']),
      ], 'une ligne par produit', points=['QL4'])
ecran('N10.7', 'tresorerie-semaines-a-venir', 'images-module-10', M1D + '10-E10.4-tresorerie.html', SH, 'W6',
      'onglet « Semaines à venir » de la « Trésorerie » de SAS Mobile Express',
      'comptabilite.md l. 105 et l. 106 ; abonnements.md l. 33 ; developpement.md l. 37 ; isolation-espace-de-la-societe.md l. 51 ; ecrans.md l. 71',
      'donnees-fixes-des-images.md l. 178, précisée par la ligne proposée W3 (QM147)', [
          ('-sans-releve', 'vide', ['Semaines à venir', 'Importez un relevé pour voir les semaines à venir.', 'Importer un relevé']),
          ('', 'rempli', ['Semaines à venir', 'Départ 201 774,13 €', 'du 29/11 au 05/12/2027', '2 310,00 €', 'dont 1 353,20 € en retard', '4 212,60 €', 'dont 1 160,40 € en retard', '199 871,53 €',
                          'du 06/12 au 12/12/2027', '3 450,00 €', '6 480,00 €', '196 841,53 €', 'du 13/12 au 19/12/2027', '1 980,00 €', '6 854,20 €', '191 967,33 €',
                          'du 20/12 au 26/12/2027', '10 922,73 €', '181 044,60 €', 'du 27/12/2027 au 02/01/2028', '1 953,00 €', '2 960,00 €', '180 037,60 €', 'du 21/02 au 27/02/2028',
                          'Aucun montant saisi à la main : seulement ce que PILIQI tient.']),
          ('-refus-compte', 'refus', ['Cette page n’est pas ouverte à votre compte.']),
      ], 'une carte par semaine', k=True, points=['QL3'])

# ----- QL1, factures répétées (W2)
ecran('N6.13', 'modeles-repetes', 'images-module-06', 'images-module-08/N8.7-contrats-de-location.html', KB, 'W2',
      'liste « Modèles répétés » de Paris 11e · Oberkampf, ouverte depuis « Factures »',
      'documents-de-vente.md l. 115 à l. 120 ; tableau-de-bord.md l. 22 ; hebergement-chantiers-location.md l. 114 ; outillage.md l. 64',
      'donnees-fixes-des-images.md l. 175 et l. 176', [
          ('-vide', 'vide', ['Modèles répétés', 'Aucun modèle répété', 'Nouveau modèle']),
          ('', 'rempli', ['SAS Nettoyage Pro Est', 'Actif', 'Mensuel, le 3', 'Prochaine date 03/01/2028', '94,80 €', 'SARL Café Oberkampf', 'À revoir : le client est archivé', 'À émettre (1)', 'Affichage de 1 à 2 sur 2']),
          ('-vendeur', 'refus', ['Aucun modèle répété']),
      ], 'chaque modèle en carte', points=['QL1'])
ecran('N6.14', 'modele-repete', 'images-module-06', 'images-module-08/N8.8-contrat-de-location.html', KB, 'W2',
      'création et fiche du modèle répété de SAS Nettoyage Pro Est',
      'documents-de-vente.md l. 115 à l. 120, l. 25 et l. 39 ; prix-et-tva.md l. 65 ; demandes-repetees.md l. 34', 'donnees-fixes-des-images.md l. 175', [
          ('-nouveau', 'vide', ['Nouveau modèle', 'Client *', 'Le client comptoir ne peut pas avoir de modèle répété.']),
          ('', 'rempli', ['SAS Nettoyage Pro Est', 'Actif', 'Entretien de la flotte de téléphones (forfait mensuel)', '94,80 €', 'Mensuel', 'Le 3', 'À échoir', 'Depuis le 03/11/2027', 'Sans fin', 'FAC-PAR-2027-000303', 'du 03/11/2027 au 02/12/2027', 'Suspendre', 'Arrêter']),
          ('-refus-prix', 'refus', ['Seul un compte autorisé à accorder des remises peut fixer ce prix.']),
      ], 'formulaire en une colonne', points=['QL1'])
ecran('N6.15', 'a-emettre', 'images-module-06', 'images-module-08/N8.7-contrats-de-location.html', KB, 'W2',
      'liste « À émettre » des brouillons préparés par les modèles de Paris 11e',
      'documents-de-vente.md l. 120 et l. 25 ; tableau-de-bord.md l. 20 ; demandes-repetees.md l. 34', 'donnees-fixes-des-images.md l. 175', [
          ('-vide', 'vide', ['Aucun brouillon à émettre']),
          ('', 'rempli', ['SAS Nettoyage Pro Est', 'du 03/12/2027 au 02/01/2028', '94,80 €', 'Préparé le 03/12/2027', 'Émettre la sélection']),
          ('-refus-prix-fixe', 'refus', ['À émettre par un compte autorisé à accorder des remises']),
      ], 'cartes, bouton en bas', points=['QL1'])

# ----- QL5 et QL7, logo et bon de livraison (W2)
ecran('N7.10', 'logo', 'images-module-07', M1D + '07-E7.4-factures-et-devis-validite-et-conditions.html', HP, 'W2',
      'fenêtre « Logo » des paramètres « Factures et devis » de Montreuil',
      'documents-de-vente.md l. 61 et l. 62 ; emails-audit-fichiers.md l. 86 ; demandes-repetees.md l. 34', 'donnees-fixes-des-images.md l. 181', [
          ('-vide', 'vide', ['Aucun logo', 'Déposer un logo', 'PNG ou JPEG, 1 Mo au plus']),
          ('', 'rempli', ['logo-mobile-express.png', '600 × 180 px', '24 Ko', 'Remplacer', 'Retirer', 'Vaut pour les documents émis à partir de maintenant.']),
          ('-refus-svg', 'refus', ['logo-mobile-express.svg', 'Ce fichier n’est pas un PNG ou un JPEG : il n’a pas été envoyé.']),
      ], 'la fenêtre prend tout l’écran', points=['QL5'])
ecran('N7.11', 'apercu-du-pdf-avec-le-logo', 'images-module-07', 'images-module-26/N26.6-impression-fiche-d-une-facture.html', HP, 'W2',
      'aperçu d’un document d’exemple avec le logo de Montreuil',
      'documents-de-vente.md l. 61 et l. 62 ; devis.md l. 39', 'donnees-fixes-des-images.md l. 181', [
          ('-sans-logo', 'vide', ['Exemple', 'Montreuil · Croix-de-Chavaux']),
          ('', 'rempli', ['Exemple', 'logo-mobile-express.png', 'Montreuil · Croix-de-Chavaux']),
      ], 'aperçu réduit', points=['QL5'])
ecran('N7.12', 'imprimer-un-bon-de-livraison', 'images-module-07', 'images-module-19/N19.8-etiquettes-de-prix.html', HP, 'W2',
      'fenêtre « Imprimer un bon de livraison » de FAC-MTR-2027-000394',
      'documents-de-vente.md l. 129 et l. 19 ; ecrans.md l. 71 (point 8 du protocole : sans appel au serveur)', 'donnees-fixes-des-images.md l. 184', [
          ('-sans-bien', 'vide', ['Ce document ne porte aucun bien : pas de bon de livraison.']),
          ('', 'rempli', ['FAC-MTR-2027-000394', 'Câble USB-C 1 m', '10', 'Coque silicone iPhone 15', '8', 'Imprimer']),
          ('-refus-quantite', 'refus', ['Au plus 10, la quantité de la facture']),
      ], 'liste', points=['QL7'])
ecran('N7.13', 'bon-de-livraison-imprime', 'images-module-07', 'images-module-26/N26.6-impression-fiche-d-une-facture.html', HP, 'W2',
      'bon de livraison imprimé (aperçu du navigateur)', 'documents-de-vente.md l. 129 et l. 19', 'donnees-fixes-des-images.md l. 184', [
          ('', 'rempli', ['Bon de livraison', 'SAS Nettoyage Pro Est', '34 rue du Commerce, 93100 Montreuil', 'Facture FAC-MTR-2027-000394 du 19/11/2027', 'Câble USB-C 1 m', 'Coque silicone iPhone 15', 'Reçu le', 'Nom', 'Signature']),
      ], 'aperçu réduit', points=['QL7'])

# ----- QL6, indemnités kilométriques (W3 ; N10.11 en W6)
ecran('N10.8', 'ajouter-un-trajet', 'images-module-10', 'images-module-10/N10.4-deposer-une-note.html', NR, 'W3',
      '« Ajouter un trajet » de N. Roux', 'charges-et-tva.md l. 50 à l. 54 ; outillage.md l. 61', 'donnees-fixes-des-images.md l. 182, l. 183 et l. 189', [
          ('-premier-trajet', 'vide', ['Ajouter un trajet', 'Kilomètres déjà indemnisés cette année hors de PILIQI']),
          ('', 'rempli', ['02/12/2027', 'Montreuil', 'Reims', 'Aller et retour', '320 km', 'Peugeot 208 · 5 CV · GE-418-KT', 'Estimation 170,04 €', 'calculée à la validation']),
          ('-refus-kilometres', 'refus', ['Les kilomètres sont un nombre entier, au moins 1.']),
      ], 'une colonne', points=['QL6'])
ecran('N10.9', 'mes-vehicules', 'images-module-10', 'images-module-2/P9-profil-membre.html', NR, 'W3',
      '« Mes véhicules » dans le profil de N. Roux', 'charges-et-tva.md l. 51 ; connexion-et-securite.md l. 61 ; emails-audit-fichiers.md l. 87 et l. 98', 'donnees-fixes-des-images.md l. 182', [
          ('-vide', 'vide', ['Mes véhicules', 'Aucun véhicule', 'Ajouter un véhicule']),
          ('', 'rempli', ['Peugeot 208', 'Automobile', '5 CV', 'Non électrique', 'GE-418-KT', 'carte-grise-208.pdf', 'Remplacer']),
          ('-refus-format', 'refus', ['carte-grise-208.docx', 'Ce fichier n’est pas un PDF, un JPEG, un PNG ou une photo d’iPhone : il n’a pas été envoyé.']),
      ], 'carte', points=['QL6'])
ecran('N10.10', 'etat-annuel-des-trajets', 'images-module-10', 'images-module-10/N10.4-mes-notes-de-frais.html', NR, 'W3',
      '« État annuel des trajets » 2027 de N. Roux pour GE-418-KT', 'charges-et-tva.md l. 53 et l. 54', 'donnees-fixes-des-images.md l. 182 et l. 183', [
          ('-sans-trajet', 'vide', ['2027', 'GE-418-KT', '4 800 km indemnisés hors de PILIQI', 'Aucun trajet dans PILIQI']),
          ('', 'rempli', ['2027', 'GE-418-KT', '4 800 km indemnisés hors de PILIQI', '320 km', '170,04 €', '5 120 km', '3 222,84 €', 'Écart 0,00 €',
                          'Le barème des kilomètres de 2027 se publie au printemps 2028 ; d’ici là, l’écart se lit au dernier barème publié.']),
      ], 'tableau en cartes', points=['QL6'])
ecran('N10.11', 'trajet-dans-les-charges', 'images-module-10', M1D + '10-E10.1-charges-entete-et-tva-du-mois.html', SH, 'W6',
      'le trajet de N. Roux dans « Charges » de la société', 'charges-et-tva.md l. 22, l. 46 et l. 50 à l. 53 ; comptabilite.md l. 48 ; isolation-et-lectures.md l. 51',
      'donnees-fixes-des-images.md l. 182', [
          ('-sans-trajet', 'vide', ['Indemnités kilométriques', 'Aucun trajet']),
          ('', 'rempli', ['Indemnités kilométriques', 'N. Roux', '170,04 €', 'À valider', 'État du trajet', 'carte-grise-208.pdf']),
          ('-refus-carte-grise', 'refus', ['Ce trajet ne se validera qu’avec la carte grise du véhicule.']),
      ], 'une colonne', k=True, points=['QL6'])

# ----- QL8, remise de fidélité (W6)
ecran('N6.16', 'remise-de-fidelite-proposee', 'images-module-06', M1D + '06-E6.1-caisse-remise-et-attente.html', HP, 'W6',
      'remise de fidélité proposée à la caisse de Montreuil',
      'catalogue.md l. 26, l. 60 et l. 83 ; prix-et-tva.md l. 36, l. 65 et l. 74 ; abonnements.md l. 33', 'donnees-fixes-des-images.md l. 185 et l. 188', [
          ('-sous-le-seuil', 'vide', ['Inès Garnier', 'Fidélité : encore 17,50 € HT']),
          ('', 'rempli', ['Lucas Bernard', '512,50 € HT depuis le 01/11/2027', 'Seuil 500,00 €', 'Appliquer 5 %', '59,80 €', '−2,99 €', 'Fidélité', '56,81 €']),
          ('-vendeur', 'refus', ['Remise de fidélité possible (5 %) : un compte autorisé à accorder des remises peut l’appliquer.']),
      ], 'bandeau au-dessus du total', k=True, points=['QL8'])

# ----- QL9, aide publique (W3)
ecran('SP14', 'aide', 'site-public', 'site-public/SP10-aide-et-contact.html', VIS, 'W3',
      'page publique « Aide » : sommaire rangé comme les menus et recherche dans le navigateur',
      'ecrans.md l. 40, l. 42 et l. 43 ; nouveau-piliqi.md l. 27 et l. 36', 'donnees-fixes-des-images.md l. 186', [
          ('-recherche-sans-reponse', 'vide', ['Aide', 'xyz', 'Aucune page ne répond à “xyz”.']),
          ('', 'rempli', ['Aide', 'Ventes', 'Achats', 'Catalogue', 'Charges', 'Paramètres', 'Émettre les factures répétées']),
          ('-page-introuvable', 'refus', ['Page introuvable.']),
      ], 'rubriques en accordéon', points=['QL9'])
ecran('SP15', 'aide-emettre-les-factures-repetees', 'site-public', 'site-public/SP13-avec-votre-comptable.html', VIS, 'W3',
      'page d’aide type « Émettre les factures répétées »', 'ecrans.md l. 43 ; documents-de-vente.md l. 115 à l. 120 ; nouveau-piliqi.md l. 36', 'donnees-fixes-des-images.md l. 186', [
          ('', 'rempli', ['Émettre les factures répétées', 'Écrire à l’éditeur', 'Texte à jour au 03/12/2027.']),
      ], 'une colonne', points=['QL9'])

# ----- Formules (W4, W5)
ecran('N24.1', 'abonnement-changement-de-formule-a-venir', 'images-module-24', 'images-module-24/N24.1-abonnement-actif.html', SH, 'W4',
      'page « Abonnement » de SAS Mobile Express le 03/12/2027, la descente vers l’Étendue programmée pour la fin du 31/12/2027 (état illustratif, W5) ; '
      'page de départ prise après son propre changement de W4 ; le bandeau prend la place et la forme de celui de N24.1-abonnement-resiliation-a-venir',
      'abonnements.md l. 31, l. 32 et l. 35', 'données fixes proposées W5', [
          ('', 'rempli', ['Votre formule passe à l’Étendue à la fin du 31/12/2027 : 29,00 € HT par établissement et par mois à partir du 01/01/2028.',
                          'Annuler le changement', 'Formule Complète : sans limite de factures, avec toutes les fonctions de PILIQI.', 'Actif',
                          'Prochaine facture 01/01/2028', 'Montant prévu 278,57 € TTC']),
      ], 'bandeau en haut, pleine largeur', points=['F'])
LEGERE_TETE = 'Formule Légère : jusqu’à 50 factures par mois et par établissement ; au-delà, 0,20 € HT la facture.'
ecran('N24.1', 'abonnement-limite-proche', 'images-module-24', 'images-module-24/N24.1-abonnement-actif.html', SR, 'W4',
      'page « Abonnement » de SARL Hôtel des Tilleuls le 19/11/2027, à 40 des 50 factures de la Légère (état illustratif, W4) ; '
      'un seul établissement, une colonne « Factures du mois » de plus dans le tableau (QM144)',
      'abonnements.md l. 26, l. 27, l. 28, l. 30, l. 47 et l. 54', 'données fixes proposées W2 et W4', [
          ('', 'rempli', ['Hôtel des Tilleuls a émis 40 des 50 factures de la formule Légère ce mois-ci.', 'Abonnement SARL Hôtel des Tilleuls', LEGERE_TETE, 'Actif',
                          '15,00 € HT par établissement et par mois, au jour près.', 'Changer de formule',
                          'Novembre 2027 · Montant prévu au 19/11/2027 : la facture du 01/12/2027 le fixe.', 'Factures du mois',
                          'Hôtel des Tilleuls', 'HTL · Métropole', '30 jours sur 30', '40 sur 50', '15,00 €', '20 %',
                          'Total HT prévu 15,00 €', 'TVA 3,00 €', 'Total TTC prévu 18,00 €', 'IBAN ••••2718', 'PLQ-HT-000436', 'Signé le 06/02/2027',
                          'Dernière facture P8T3LQ6V2HZD9K4W-000009 · 18,00 € TTC · payée le 15/11/2027', 'Prochaine facture 01/12/2027', 'Montant prévu 18,00 € TTC',
                          'Prélèvement prévu 15/12/2027', 'Début 06/02/2027, à la validation de la société', 'Résilier l’abonnement']),
      ], 'bandeau en haut ; le tableau en cartes', points=['F'])
ecran('N24.1', 'abonnement-au-dela-de-la-limite', 'images-module-24', 'images-module-24/N24.1-abonnement-actif.html', SR, 'W4',
      'page « Abonnement » de SARL Hôtel des Tilleuls le 25/11/2027, à la 51e facture (état illustratif, W4) ; même page que l’état « limite proche », '
      'sauf ce qui suit',
      'abonnements.md l. 28, l. 30 et l. 55', 'données fixes proposées W2 et W4', [
          ('', 'rempli', ['Hôtel des Tilleuls a dépassé la limite : 51 factures ce mois-ci, pour 50 dans la formule Légère.', LEGERE_TETE, 'Actif',
                          'Novembre 2027 · Montant prévu au 25/11/2027 : la facture du 01/12/2027 le fixe.', 'Factures du mois', '51 sur 50',
                          'Factures au-delà de la limite : 1 × 0,20 € = 0,20 € HT', 'Novembre ne coûtera pas plus que 29,00 € HT, le prix de l’Étendue.',
                          'Total HT prévu 15,20 €', 'TVA 3,04 €', 'Total TTC prévu 18,24 €', 'Montant prévu 18,24 € TTC', 'Changer de formule']),
      ], 'bandeau en haut ; le tableau en cartes', points=['F'])
ecran('N24.10', 'fenetre-changer-de-formule-monter', 'images-module-24', 'images-module-24/N24.4-resilier-fenetre.html', SR, 'W4',
      'fenêtre « Changer de formule » de SARL Hôtel des Tilleuls, Légère vers Étendue, le 03/12/2027, pas encore validée',
      'abonnements.md l. 26, l. 31, l. 36, l. 55 et l. 73', 'données fixes proposées W4', [
          ('', 'rempli', ['Changer de formule', 'Légère', 'Étendue', 'Complète', 'Dès aujourd’hui, 03/12/2027', '29,00 € HT (34,80 € TTC) par établissement et par mois, jusqu’à 300 factures',
                          'Aujourd’hui compte déjà à l’Étendue : décembre se facturera 28,10 € HT, 2 jours à la Légère et 29 jours à l’Étendue.', 'Code de votre application d’authentification', 'Annuler', 'Passer à l’Étendue']),
      ], 'la fenêtre prend tout l’écran', points=['F'])
ecran('N24.10', 'fenetre-changer-de-formule-descendre', 'images-module-24', 'images-module-24/N24.4-resilier-fenetre.html', SH, 'W4',
      'fenêtre « Changer de formule » de SAS Mobile Express, Complète vers Étendue, à la fin du 31/12/2027, pas encore validée (état illustratif, W5)',
      'abonnements.md l. 31, l. 32, l. 33, l. 35 et l. 73', 'données fixes proposées W5', [
          ('', 'rempli', ['Changer de formule', 'À la fin du jour que vous choisissez', '31/12/2027', 'À partir du 01/01/2028 : 29,00 € HT par établissement et par mois, jusqu’à 300 factures.',
                          'Décembre reste à la Complète.', 'Se coupe le 01/01/2028 : le paiement de vos factures par un lien, avec Stripe ; les liens déjà envoyés restent payables.',
                          'Rien ne s’efface.', 'Vous pourrez annuler jusqu’au 31/12/2027.', 'Code de votre application d’authentification', 'Annuler', 'Programmer le changement']),
      ], 'la fenêtre prend tout l’écran', points=['F'])
ecran('N24.10', 'refus-poste-reconnu', 'images-module-24', 'images-module-24/N24.4-resilier-refus-poste-reconnu.html', SH, 'W4',
      'refus de « Changer de formule » depuis un poste reconnu',
      'abonnements.md l. 73', 'donnees-fixes-des-images.md l. 188', [
          ('', 'refus', ['Changer de formule', 'L’abonnement ne se gère pas depuis un poste reconnu.', 'Ouvrez PILIQI depuis un autre appareil pour changer de formule.', 'Fermer']),
      ], 'la fenêtre prend tout l’écran', points=['F'])
ecran('N24.10', 'fenetre-choisir-la-formule-avant-la-validation', 'images-module-24', M1D + '24-E24.8-premieres-etapes-rien-n-est-facture.html', EG, 'W5',
      'fenêtre du choix de la formule pendant les premières étapes de SAS Brasserie du Quai, le 03/12/2027, Complète cliquée, pas encore validée',
      'abonnements.md l. 26 et l. 31', 'données fixes proposées W1', [
          ('', 'rempli', ['Choisir la formule Complète', '49,00 € HT (58,80 € TTC) par établissement et par mois, sans limite de factures, avec toutes les fonctions.',
                          'Rien n’est facturé avant la validation ; vous pouvez changer de formule jusque-là.', 'Annuler', 'Choisir la Complète']),
      ], 'la fenêtre prend tout l’écran', points=['F'])
ecran('N24.11', 'premieres-etapes-choisir-votre-formule', 'images-module-24', M1D + '24-E24.8-premieres-etapes-rien-n-est-facture.html', EG, 'W5',
      'premières étapes de SAS Brasserie du Quai, étape « Choisir votre formule » ouverte, le 03/12/2027',
      'abonnements.md l. 26, l. 27, l. 28 et l. 31 ; abonnements.md l. 15 (« Prix fictif »)', 'données fixes proposées W1', [
          ('', 'rempli', ['Choisir votre formule', 'La Légère s’applique tant que vous n’en choisissez pas une autre.', 'Légère', '15,00 € HT (18,00 € TTC)', 'Jusqu’à 50 factures par mois',
                          'Étendue', '29,00 € HT (34,80 € TTC)', 'Jusqu’à 300 factures par mois', 'Complète', '49,00 € HT (58,80 € TTC)', 'Sans limite de factures',
                          'Au-delà de la limite, 0,20 € HT par facture, sans dépasser le prix d’une formule plus haute.', 'Prix fictif']),
      ], 'les trois formules l’une sous l’autre', points=['F'])
ecran('N24.12', 'a-faire-limite-de-factures', 'images-module-24', M1D + '24-E24.6-a-faire-changement-de-prix.html', SR, 'W5',
      '« À faire » de l’espace de SARL Hôtel des Tilleuls le 25/11/2027 : les trois alertes de novembre (état illustratif, W4)',
      'abonnements.md l. 28 et l. 30 ; tableau-de-bord.md l. 43 (une carte de l’« À faire » de l’espace de la société, pour le propriétaire et l’administrateur de tous les établissements)', 'données fixes proposées W4', [
          ('', 'rempli', ['Pour information', 'Hôtel des Tilleuls a émis 40 des 50 factures de la formule Légère ce mois-ci.', '19/11/2027',
                          'Hôtel des Tilleuls a atteint la limite de 50 factures de la formule Légère.', '24/11/2027',
                          'Hôtel des Tilleuls a dépassé la limite : chaque facture en plus coûte 0,20 € HT, sans que novembre coûte plus que 29,00 € HT.', '25/11/2027', 'Voir mon abonnement']),
      ], 'une carte par ligne', points=['F'])
ecran('N24.6', 'facture-de-piliqi-avec-supplement', 'images-module-24', 'images-module-24/N24.6-facture-de-piliqi-deux-territoires.html', SR, 'W5',
      'facture P8T3LQ6V2HZD9K4W-000010 du 01/12/2027 de SARL Hôtel des Tilleuls (novembre, 80 factures)',
      'abonnements.md l. 27, l. 28, l. 54 et l. 55', 'données fixes proposées W4', [
          ('', 'rempli', ['P8T3LQ6V2HZD9K4W-000010', 'Novembre 2027', '01/12/2027', '21,00 €', '25,20 € TTC', 'Prélèvement prévu le 15/12/2027',
                          'P8T3LQ6V2HZD9K4W-000009', 'Octobre 2027', '15,00 €', '18,00 € TTC', 'Payée le 15/11/2027',
                          'Facturé à SARL Hôtel des Tilleuls · SIREN 002 233 443 · N° de TVA FR66 002 233 443', '3 place des Tilleuls, 21200 Beaune', 'Échéance : 15/12/2027',
                          'Abonnement PILIQI, formule Légère, du 01/11/2027 au 30/11/2027', 'Hôtel des Tilleuls', 'HTL · Métropole', 'du 01/11 au 30/11/2027', '30 sur 30', '15,00 €',
                          'Factures au-delà de la limite : 30 × 0,20 € = 6,00 € HT', 'Plafond : 29,00 € HT, le prix de l’Étendue, non atteint', 'Total HT 21,00 €', 'TVA à 20 % 4,20 €', 'Total TTC 25,20 €']),
      ], 'tableau en cartes', points=['F'])
ecran('N24.6', 'facture-de-piliqi-deux-formules-dans-le-mois', 'images-module-24', 'images-module-24/N24.6-facture-de-piliqi-deux-territoires.html', SR, 'W5',
      'facture P8T3LQ6V2HZD9K4W-000011 du 01/01/2028 de SARL Hôtel des Tilleuls (décembre, deux formules ; état illustratif, W4)',
      'abonnements.md l. 31, l. 54 et l. 55', 'données fixes proposées W4', [
          ('', 'rempli', ['P8T3LQ6V2HZD9K4W-000011', 'Décembre 2027', '01/01/2028', '28,10 €', '33,72 € TTC', 'Prélèvement prévu le 15/01/2028',
                          'Facturé à SARL Hôtel des Tilleuls · SIREN 002 233 443 · N° de TVA FR66 002 233 443', 'Échéance : 15/01/2028',
                          'Abonnement PILIQI, formules Légère et Étendue, du 01/12/2027 au 31/12/2027', 'Légère du 01/12 au 02/12, Étendue du 03/12 au 31/12', '31 sur 31', '15,00 € puis 29,00 €', '28,10 €',
                          'Total HT 28,10 €', 'TVA à 20 % 5,62 €', 'Total TTC 33,72 €']),
      ], 'tableau en cartes', points=['F'])
ecran('EM24.13', 'email-limite-proche', 'images-module-24', 'images-module-24/EM24.11-email-le-prix-change.html', SR, 'W5',
      'e-mail du 19/11/2027 à S. Renaud : 40 des 50 factures (état illustratif, W4)', 'abonnements.md l. 28 et l. 30', 'données fixes proposées W4', [
          ('', 'rempli', ['s.renaud@hotel-des-tilleuls.example', 'Hôtel des Tilleuls a émis 40 des 50 factures de sa formule ce mois-ci',
                          'Rien ne s’arrête : au-delà de 50, chaque facture coûte 0,20 € HT de plus, sans que novembre coûte plus que 29,00 € HT, le prix de l’Étendue.', 'Voir mon abonnement']),
      ], 'une colonne', points=['F'])
ecran('EM24.14', 'email-limite-depassee', 'images-module-24', 'images-module-24/EM24.11-email-le-prix-change.html', SR, 'W5',
      'e-mail du 25/11/2027 à S. Renaud : première facture au-delà (état illustratif, W4)', 'abonnements.md l. 28 et l. 30', 'données fixes proposées W4', [
          ('', 'rempli', ['Hôtel des Tilleuls a dépassé la limite de 50 factures de sa formule', '51 factures en novembre 2027',
                          'Chaque facture en plus coûte 0,20 € HT, sans que novembre coûte plus que 29,00 € HT, le prix de l’Étendue.', 'Changer de formule']),
      ], 'une colonne', points=['F'])
ecran('EM24.15', 'email-formule-changee', 'images-module-24', 'images-module-24/EM24.11-email-le-prix-change.html', SR, 'W5',
      'e-mail du 03/12/2027 à S. Renaud : passage à l’Étendue (état illustratif, W4)', 'abonnements.md l. 31 et l. 36', 'données fixes proposées W4', [
          ('', 'rempli', ['Votre formule passe à l’Étendue dès aujourd’hui', '03/12/2027', '29,00 € HT (34,80 € TTC) par établissement et par mois, jusqu’à 300 factures',
                          'Décembre se facturera 28,10 € HT : 2 jours à la Légère et 29 jours à l’Étendue.', 'Voir mon abonnement']),
      ], 'une colonne', points=['F'])

# ---------------------------------------------------------------------------------------------------------------
# En-tête d'un écran nouveau dont la page de départ montre un autre compte (relevé du 15/12/2026)
ENTETES = {
    KB: ('en-tête du panneau de Paris 11e · Oberkampf : avatar « KB », « K. Benali », « Responsable de l’établissement », sélecteur « PA » '
         '« Paris 11e · Oberkampf », « MOBILE EXPRESS · PAR » (m01.js l. 127 ; donnees-fixes-des-images.md l. 156) ; menu du responsable d’un '
         'établissement de SAS Mobile Express, celui de images-module-1d/images-module-06-E6.2-factures-nature-et-recherche.html'),
    SR: ('en-tête de l’espace de SARL Hôtel des Tilleuls : avatar « SR », « S. Renaud », « Propriétaire · SARL Hôtel des Tilleuls », sélecteur « HO » '
         '« HOTEL DES TILLEULS », « SIREN 002 233 443 » (m01.js l. 57 et l. 118 ; donnees-fixes-des-images.md l. 156) ; menu de la page de départ, tel quel'),
    NR: ('en-tête et menu de N. Roux, vendeur de Montreuil · Croix-de-Chavaux, ceux de images-module-10/N10.4-mes-notes-de-frais.html '
         '(donnees-fixes-des-images.md l. 189)'),
}
ENTETE_EMAIL_SR = ('en-tête de l’e-mail : « À : S. Renaud <s.renaud@hotel-des-tilleuls.example> » (m01.js l. 118), le reste comme EM24.11 ; '
                   'le pied « Cet e-mail est envoyé par PILIQI aux comptes de la société qui lisent son abonnement ; il ne contient aucun lien de suivi. » reste')

# Couleur de chaque mot d'état des écrans nouveaux (etude-u/etats-et-couleurs.md, QM94 option a)
COULEURS = {
    'N5.11': [('Envoyée', 'bleu')],
    'N5.14': [('Brouillon', 'neutre'), ('Envoyée', 'bleu')],
    'N6.13': [('Actif', 'vert'), ('À revoir', 'orange')],
    'N6.14': [('Actif', 'vert')],
    'N10.11': [('À valider', 'orange')],
    'N24.1': [('Actif', 'vert')],
}


# ---------------------------------------------------------------------------------------------------------------
# Ce qui part de la page de départ ou y change, pour chaque écran nouveau (pages de départ relues le 15/12/2026 :
# o-departs.txt). Clé « num-nom » : vaut pour les états nommés en troisième place (tous s'il n'y en a pas) ;
# clé « num-nom-suffixe » : cet état seul. Les textes d'avant entre « » sont à l'écran de la page de départ, ou sont
# le texte d'après d'un changement de cette page dans un lot qui ne vient pas après celui de l'écran.
RG = 'nouveau-piliqi.md l. 35 (zéro erreur, données d’exemple comprises)'
LIGNES_E55 = ('« CHG-USBC20 · Chargeur USB-C 20 W », « CAB-USBC1 · Câble USB-C 1 m », leurs quantités, PU HT et totaux, '
              '« Total de la facture d’achat (à payer au fournisseur) : 1 035,24 € (862,70 € HT, 172,54 € de TVA) » et la ligne 20 % du tableau « TVA par taux »')
PANIER_E61 = ('« Référence : SMS-RN13 », « Total HT 954,17 € · TVA 190,83 € · Total TTC 1 145,00 € », '
              '« Soit 57,25 € TTC, répartis sur les lignes ; le total à payer devient 1 087,75 €. », « Total à payer 1 145,00 € »')
MOBILE_ABO = ('les six lignes des établissements de SAS Mobile Express (« Mobile Express · Montreuil · Croix-de-Chavaux » … « Mobile Express · Cayenne · Centre ») et leurs montants, '
              '« Total HT prévu 245,00 € », « TVA 33,57 € », « Total TTC prévu 278,57 € », « IBAN ••••1234 », « PLQ-ME-000417 », « Signé le 08/01/2027 », '
              '« K7Q2XD9M4PTH8WRC-000012 · 316,24 € TTC · prélèvement prévu le 15/12/2027 », « Montant prévu 278,57 € TTC », « Prélèvement prévu 15/01/2028 », '
              '« Début 08/01/2027, à la validation de la société »')
EM_AVANT = '« E-mail envoyé le 01/12/2027, trois mois au moins avant, au propriétaire »'
EM_RETIRE = ('Retiré · le texte du changement de prix de EM24.11 : « Le prix de votre abonnement PILIQI change le 01/04/2028 », le prix qui passe de 49,00 € à 54,00 € HT '
             'et la résiliation sans frais jusqu’au 31/03/2028')
RETOUCHES = {
    'N19.11-produits-groupes-par-modele-vide': [
        ('Changé · l’état vide se voit à Montreuil · Croix-de-Chavaux, sur la page de départ telle quelle, en-tête de H. Perrin compris : Montreuil n’a aucun modèle ; '
         'seule la bascule “Grouper par modèle” est ouverte', 'catalogue.md l. 52 ; donnees-fixes-des-images.md l. 177'),
    ],
    'N19.11-produits-groupes-par-modele': [
        ('Changé · « Affichage de 1 à 11 sur 11 » → « Affichage de 1 à 3 sur 3 » : la recherche “coque cuir” est saisie, la liste groupée ne montre que '
         'le modèle Coque cuir iPhone 15 et ses trois déclinaisons', 'donnees-fixes-des-images.md l. 177', ('rempli', 'refus')),
        ('Retiré · les 11 produits de Montreuil, dont CHG-USBC20 et SMS-RN13, et sa rangée de tuiles (« Valeur du stock 7 696,74 € HT, au coût moyen pondéré » et les suivantes) : '
         'aucune image ne détaille le stock de Paris 11e produit par produit', RG + ' ; donnees-fixes-des-images.md l. 177', ('rempli', 'refus')),
    ],
    'N19.12-fiche-modele': [
        ('Retiré · la fiche de comptage de la page de départ (« Comptage partiel · Accessoires », son état, ses champs et ses lignes comptées, dont CHG-USBC20) ; '
         'la page garde son gabarit de fiche', RG),
    ],
    'N19.13-saisie-en-grille-achat': [
        ('Retiré · ' + LIGNES_E55 + ' : la facture d’achat de Paris 11e n’a encore aucune ligne ; la grille s’ouvre par-dessus le formulaire', RG),
        ('Changé · la liste « Ajouter un produit » ne propose que les produits de Paris 11e que les images connaissent, les trois déclinaisons de la l. 177 ; ceux de Montreuil, '
         'de COQ-IP15 à SD-128 (dont SMS-RN13), en partent ; '
         '« Fournisseur * » : Accessoires Pro Distribution choisi (rempli)', 'donnees-fixes-des-images.md l. 177'),
    ],
    'N19.14-choix-de-la-declinaison-a-la-caisse': [
        ('Retiré · le panier de la page de départ : ' + PANIER_E61, RG),
        ('Changé · « En attente (2) » → « En attente (0) » : les deux ventes en attente sont celles de Montreuil (données fixes proposées W6)', RG + ' ; données fixes proposées W6'),
        ('Ajout · dans l’état rempli, la ligne choisie : Coque cuir iPhone 15 Marron, CCU-IP15-MAR, 1, 29,90 € TTC ; Total HT 24,92 € · TVA 4,98 € · Total TTC 29,90 € ; Total à payer 29,90 €',
         'prix-et-tva.md l. 79 (TVA 2 990 × 20 ÷ 120 = 498,33, arrondie à 498 centimes ; HT 2 492) ; donnees-fixes-des-images.md l. 177', ('rempli',)),
    ],
    'N6.16-remise-de-fidelite-proposee': [
        ('Retiré · le panier de la page de départ : ' + PANIER_E61, RG),
        ('Changé · « Client comptoir » → « Lucas Bernard » (rempli et refus) ou « Inès Garnier » (vide) ; panier de Lucas Bernard : Écouteurs Bluetooth 39,90 € et '
         'Coque silicone iPhone 15 19,90 € ; panier d’Inès Garnier vide', 'donnees-fixes-des-images.md l. 185'),
    ],
    'N5.10-noter-le-paiement': [
        ('Ajout · la fenêtre s’ouvre par-dessus la fiche de ACH-MTR-2027-000088 telle que le lot W1 la change', 'prix-et-tva-des-achats.md l. 22'),
    ],
    'N5.11-commandes': [
        ('Changé · « Factures d’achat » (titre) → « Commandes » ; « Nouvelle facture d’achat » → « Nouvelle commande »', 'achats-et-stock.md l. 117'),
        ('Retiré · les tuiles des factures d’achat (« 9 548,43 € validés », « 1 276,91 € en brouillon », « Pièce manquante 1 » et les suivantes), leurs filtres '
         'et la liste de ACH-MTR-2027-000086 à 000093 avec « Affichage de 1 à 9 sur 9 résultats » et « Total TTC : 9 825,34 € »', RG),
    ],
    'N5.12-nouvelle-commande': [
        ('Changé · « Nouvelle facture d’achat » → « Nouvelle commande »', 'achats-et-stock.md l. 117'),
        ('Retiré · les champs de la facture d’achat (« N° de facture du fournisseur * », « Date de la facture du fournisseur * », « Escompte obtenu », '
         '« Pièce du fournisseur », « Lot d’occasion à inscrire au livre de police ») et ' + LIGNES_E55,
         'achats-et-stock.md l. 117 (une commande n’est pas un achat) ; ' + RG),
    ],
    'N5.13-proposer-depuis-le-stock-bas': [
        ('Changé · fond : la page de départ prise comme N5.12-nouvelle-commande la montre (titre “Nouvelle commande”, Caisse Pro Solutions choisi, sans les champs '
         'ni les lignes de la facture d’achat)', 'achats-et-stock.md l. 117 ; ' + RG),
    ],
    'N5.13-proposer-depuis-le-stock-bas-formule-legere': [
        ('Changé · sans fenêtre : la nouvelle commande de N5.12 seule, sans le lien “Proposer depuis le stock bas”, qu’aucune phrase ne remplace (QM140)',
         'abonnements.md l. 33 et l. 48 ; données fixes proposées W6'),
    ],
    'N5.14-commande': [
        ('Changé · « ACH-MTR-2027-000088 » → « BC-MTR-2027-000001 », dans le titre et le fil', 'achats-et-stock.md l. 117 ; donnees-fixes-des-images.md l. 180'),
        ('Retiré · les blocs de la facture d’achat (Mobilteile Großhandel GmbH, nature, monnaie, TVA, pièce, avoirs fournisseur, paiements) et ses boutons, '
         'dont « Créer un avoir fournisseur »', RG),
    ],
    'N5.15-reprendre-une-commande': [
        ('Retiré · ' + LIGNES_E55 + ' : la facture n’a encore aucune ligne ; la fenêtre « Reprendre une commande » s’ouvre par-dessus le formulaire tel que le lot W1 le change',
         RG + ' ; achats-et-stock.md l. 117'),
        ('Changé · « Fournisseur * » : Caisse Pro Solutions choisi', 'donnees-fixes-des-images.md l. 180'),
    ],
    'N10.7-tresorerie-semaines-a-venir': [
        ('Changé · l’onglet “Semaines à venir”, que le lot W6 ajoute à la page de départ, est ouvert', 'comptabilite.md l. 106'),
        ('Retiré · le contenu de l’onglet “Aujourd’hui” : « Banque 198 490 € », « Caisses 3 284 € », « Cartes en cours 0 € », « Sorties connues sous 45 jours 13 863 € », '
         '« À encaisser et à payer » et « Les échéances que PILIQI connaît »', RG),
    ],
    'N6.13-modeles-repetes': [
        ('Changé · « Contrats de location » (titre) → « Modèles répétés » ; « Nouveau contrat » → « Nouveau modèle »', 'documents-de-vente.md l. 115 et l. 120'),
        ('Retiré · « Exporter la liste », les filtres des contrats, les contrats CTR-LOR-2027-000011 à 000014 de Lorient · Location et le brouillon de Mme Anne Le Roux', RG),
        ('Retiré · « À émettre (1) » : aucun brouillon préparé à montrer', 'documents-de-vente.md l. 117 et l. 120', ('vide', 'refus')),
    ],
    'N6.14-modele-repete': [
        ('Retiré · le contrat CTR-LOR-2027-000014 de la page de départ (« Atelier Menuiserie Le Gall », la mini-pelle, son prix, le dépôt de garantie et ses mouvements) '
         'et ses boutons', RG),
    ],
    'N6.15-a-emettre': [
        ('Changé · « Contrats de location » (titre) → « À émettre »', 'documents-de-vente.md l. 120'),
        ('Retiré · « Nouveau contrat », « Exporter la liste », les filtres et les contrats CTR-LOR-2027-000011 à 000014 et le brouillon de Mme Anne Le Roux', RG),
    ],
    'N7.10-logo': [
        ('Ajout · la fenêtre s’ouvre par-dessus « Factures et devis » telle que le lot W2 la change', 'documents-de-vente.md l. 62'),
    ],
    'N7.11-apercu-du-pdf-avec-le-logo': [
        ('Retiré · la facture de la page de départ : « FAC-MTR-2027-000391 », « Opérateur Mobile Exemple », ses lignes, ses totaux et « Imprimé le 03/12/2027 à 09:12 » ; '
         'l’aperçu montre un document d’exemple sans numéro, marqué “Exemple”', RG + ' ; documents-de-vente.md l. 62'),
    ],
    'N7.12-imprimer-un-bon-de-livraison': [
        ('Changé · « Étiquettes de prix » (titre) → « Imprimer un bon de livraison » ; Retiré · les produits de la page de départ, leurs prix, le format et l’aperçu des étiquettes',
         'documents-de-vente.md l. 129'),
    ],
    'N7.13-bon-de-livraison-imprime': [
        ('Changé · « Facture FAC-MTR-2027-000391 » → « Bon de livraison » ; Retiré · le reste de la facture FAC-MTR-2027-000391 (« Opérateur Mobile Exemple », statut, '
         'échéance, prix, TVA, totaux, règlement) : le bon de FAC-MTR-2027-000394 ne porte que les biens et leurs quantités', 'documents-de-vente.md l. 129 ; donnees-fixes-des-images.md l. 184'),
    ],
    'N10.8-ajouter-un-trajet': [
        ('Changé · « Déposer une note de frais » → « Ajouter un trajet » ; Retiré · les champs de la note de frais', 'charges-et-tva.md l. 50 et l. 52'),
    ],
    'N10.9-mes-vehicules': [
        ('Changé · « Responsable · Lyon · Les Halles » → « Vendeur · Montreuil · Croix-de-Chavaux » ; « 73 019 482 » → « 61 847 302 » ; '
         '« Dernière connexion 02/12/2027 à 17:40 » → « Dernière connexion 03/12/2027 à 18:05 »', 'donnees-fixes-des-images.md l. 189 ; données fixes proposées W6'),
        ('Retiré · M. Joseph, son avatar « MJ » et SAS Maison Ferrand ; Ajout · après la carte des appareils et connexions, la carte “Mes véhicules”', 'charges-et-tva.md l. 51 ; ' + RG),
    ],
    'N10.10-etat-annuel-des-trajets': [
        ('Changé · « Mes notes de frais » (titre) → « État annuel des trajets » ; Retiré · la liste des notes de frais et le bouton de dépôt', 'charges-et-tva.md l. 54'),
    ],
    'N10.11-trajet-dans-les-charges': [
        ('Changé · « À valider par le cabinet 5 » → « À valider par le cabinet 6 » : le trajet de N. Roux, déposé le 03/12/2027 à 18:10, s’y ajoute',
         'donnees-fixes-des-images.md l. 182', ('rempli', 'refus')),
        ('Retiré · la grille de ce qui est déjà saisi et les charges des autres types : la vue montre le type “Indemnités kilométriques”', 'charges-et-tva.md l. 50 ; ' + RG),
    ],
    'SP14-aide': [
        ('Changé · « Aide et contact » (titre) → « Aide » ; Retiré · le texte de la page de départ ; la date “Texte à jour au 03/12/2027” reste', 'ecrans.md l. 43'),
    ],
    'SP15-aide-emettre-les-factures-repetees': [
        ('Changé · « Avec votre comptable » (titre) → « Émettre les factures répétées » ; Retiré · le texte de la page de départ', 'ecrans.md l. 43'),
    ],
    'N24.1-abonnement-changement-de-formule-a-venir': [
        ('Ajout · le bandeau, à la place et dans la forme de celui de N24.1-abonnement-resiliation-a-venir, au-dessus de “Votre abonnement” ; le reste de la page reste celui '
         'de N24.1-abonnement-actif après le lot W4', 'abonnements.md l. 31'),
    ],
    'N24.1-abonnement-limite-proche': [
        ('Retiré · ' + MOBILE_ABO, RG),
        ('Changé · « Abonnement SAS Mobile Express » → « Abonnement SARL Hôtel des Tilleuls » ; « Formule Complète : sans limite de factures, avec toutes les fonctions de PILIQI. » → '
         '« ' + LEGERE_TETE + ' » ; « 49,00 € HT par établissement et par mois, au jour près. » → « 15,00 € HT par établissement et par mois, au jour près. »',
         'abonnements.md l. 26 et l. 28'),
    ],
    'N24.1-abonnement-au-dela-de-la-limite': [
        ('Retiré · ' + MOBILE_ABO, RG),
        ('Changé · « Abonnement SAS Mobile Express » → « Abonnement SARL Hôtel des Tilleuls » ; le reste comme l’état “limite proche”, hors les textes de cet état-ci',
         'abonnements.md l. 26 et l. 28'),
    ],
    'N24.10-fenetre-changer-de-formule-monter': [
        ('Retiré · la fenêtre « Résilier l’abonnement SAS Mobile Express » et ses champs ; ' + MOBILE_ABO, RG),
        ('Changé · fond de la fenêtre : la page « Abonnement » de SARL Hôtel des Tilleuls le 03/12/2027, comme N24.1-abonnement-limite-proche sauf “Décembre 2027 · Montant prévu au '
         '03/12/2027 : la facture du 01/01/2028 le fixe.”, “31 jours sur 31”, “5 sur 50”, “Total TTC prévu 18,00 €”, “Dernière facture P8T3LQ6V2HZD9K4W-000010 · 25,20 € TTC · '
         'prélèvement prévu le 15/12/2027”, sans bandeau', 'données fixes proposées W2 et W4'),
    ],
    'N24.10-fenetre-changer-de-formule-descendre': [
        ('Retiré · la fenêtre « Résilier l’abonnement SAS Mobile Express » et ses champs ; fond : la page “Abonnement” de N24.1-abonnement-actif après le lot W4', RG),
    ],
    'N24.10-refus-poste-reconnu': [
        ('Changé · « Ouvrez PILIQI depuis un autre appareil pour résilier. » → « Ouvrez PILIQI depuis un autre appareil pour changer de formule. » ; le titre de la fenêtre devient “Changer de formule”',
         'abonnements.md l. 73'),
    ],
    'N24.10-fenetre-choisir-la-formule-avant-la-validation': [
        ('Ajout · la fenêtre s’ouvre par-dessus les premières étapes telles que le lot W5 les change (étape “Choisir votre formule”)', 'abonnements.md l. 31'),
    ],
    'N24.11-premieres-etapes-choisir-votre-formule': [
        ('Ajout · l’étape “Choisir votre formule”, que le lot W5 ajoute à la page de départ, est ouverte ; le reste de la page ne change pas', 'abonnements.md l. 31'),
    ],
    'N24.12-a-faire-limite-de-factures': [
        ('Changé · « Bonjour S. Haddad » → « Bonjour S. Renaud » ; « Propriétaire de MOBILE EXPRESS » → « Propriétaire de HOTEL DES TILLEULS »',
         'donnees-fixes-des-images.md l. 156 ; données fixes proposées W2'),
        ('Retiré · toutes les cartes de SAS Mobile Express, dont « Comptes bancaires à vérifier » et « DM-2027-118452 » : l’« À faire » du 25/11/2027 ne montre que les trois '
         'cartes de la limite (état illustratif ; les autres entrées de SARL Hôtel des Tilleuls ne sont pas connues)', RG + ' ; données fixes proposées W4'),
    ],
    'N24.6-facture-de-piliqi-avec-supplement': [
        ('Changé · « Facture de PILIQI : deux territoires » → « Facture de PILIQI : supplément au-delà de la limite » ; '
         '« Prélèvement SEPA de 316,24 € · RUM PLQ-ME-000417 · identifiant créancier (ICS) FR00ZZZ000000 · compte ••••1234. » → '
         '« Prélèvement SEPA de 25,20 € · RUM PLQ-HT-000436 · identifiant créancier (ICS) FR00ZZZ000000 · compte ••••2718. » ; '
         '« en indiquant K7Q2XD9M4PTH8WRC-000012. » → « en indiquant P8T3LQ6V2HZD9K4W-000010. » ; « 7f3a…c91e » → « 4c1e…a08b » (empreinte fictive, propre à cette facture)',
         'abonnements.md l. 54 ; données fixes proposées W2'),
        ('Retiré · « Régler maintenant », la liste K7Q2XD9M4PTH8WRC-000006 à -000012 et l’aperçu de K7Q2XD9M4PTH8WRC-000012 (six établissements, « Saint-Denis · Centre » à 8,5 %, '
         '« Cayenne · Centre » sans TVA) ; le bandeau du reste dû de SAS Mobile Express', RG),
        ('Changé · « Factures de PILIQI SAS Mobile Express » → « Factures de PILIQI SARL Hôtel des Tilleuls » ; liste P8T3LQ6V2HZD9K4W-000010 à -000005, de novembre à juin, '
         'chacune payée le 15 de son mois d’émission sauf -000010 ; aperçu de -000010', 'données fixes proposées W2'),
    ],
    'N24.6-facture-de-piliqi-deux-formules-dans-le-mois': [
        ('Changé · « Facture de PILIQI : deux territoires » → « Facture de PILIQI : deux formules dans le mois » ; '
         '« Prélèvement SEPA de 316,24 € · RUM PLQ-ME-000417 · identifiant créancier (ICS) FR00ZZZ000000 · compte ••••1234. » → '
         '« Prélèvement SEPA de 33,72 € · RUM PLQ-HT-000436 · identifiant créancier (ICS) FR00ZZZ000000 · compte ••••2718. » ; '
         '« en indiquant K7Q2XD9M4PTH8WRC-000012. » → « en indiquant P8T3LQ6V2HZD9K4W-000011. » ; « Facture déposée sur la plateforme agréée de l’éditeur le 01/12/2027 » → '
         '« Facture déposée sur la plateforme agréée de l’éditeur le 01/01/2028 » ; « 7f3a…c91e » → « 9d52…37f6 » (empreinte fictive, propre à cette facture)',
         'abonnements.md l. 54 ; données fixes proposées W2 et W4'),
        ('Retiré · « Régler maintenant », la liste K7Q2XD9M4PTH8WRC-000006 à -000012 et l’aperçu de K7Q2XD9M4PTH8WRC-000012 ; le bandeau du reste dû de SAS Mobile Express', RG),
        ('Changé · « Factures de PILIQI SAS Mobile Express » → « Factures de PILIQI SARL Hôtel des Tilleuls » ; liste P8T3LQ6V2HZD9K4W-000011 à -000006, -000010 payée le 15/12/2027 ; '
         'aperçu de -000011', 'données fixes proposées W2 et W4'),
    ],
    'EM24.13-email-limite-proche': [
        ('Changé · ' + EM_AVANT + ' → « E-mail envoyé le 19/11/2027 au propriétaire, à 80 % de la limite » ; « Bonjour S. Haddad, » → « Bonjour S. Renaud, »', 'abonnements.md l. 30'),
        (EM_RETIRE, RG),
    ],
    'EM24.14-email-limite-depassee': [
        ('Changé · ' + EM_AVANT + ' → « E-mail envoyé le 25/11/2027 au propriétaire, à la première facture au-delà de la limite » ; « Bonjour S. Haddad, » → « Bonjour S. Renaud, »',
         'abonnements.md l. 30'),
        (EM_RETIRE, RG),
    ],
    'EM24.15-email-formule-changee': [
        ('Changé · ' + EM_AVANT + ' → « E-mail envoyé le 03/12/2027 au propriétaire, après le changement de formule » ; « Bonjour S. Haddad, » → « Bonjour S. Renaud, »',
         'abonnements.md l. 31'),
        (EM_RETIRE, RG),
    ],
}
# Identifiants d'un autre compte ou d'une autre société que la page de départ porte : chaque écran nouveau qui ne les garde pas
# les nomme dans une ligne « Retiré » ou « Changé » (contrôle 9 de verifier_plan_w.py).
MARQUES_DE_DEPART = ['S. Haddad', 'PLQ-ME-', 'K7Q2XD9M4PTH8WRC', 'SMS-RN13', '73 019 482', 'M. Joseph', 'CTR-LOR-2027', 'FAC-MTR-2027-000391',
                     'ACH-MTR-2027-000088', 'CHG-USBC20', 'Valeur du stock 7 696,74', 'Comptage partiel', 'MOBILE EXPRESS']
# Ce qui se montre, pour un état qui ne se voit pas où l'écran se voit
QUOI_ETAT = {
    'N19.11-produits-groupes-par-modele-vide': '« Produits » de Montreuil · Croix-de-Chavaux, bascule « Grouper par modèle » ouverte, sans modèle à grouper',
}

# ---------------------------------------------------------------------------------------------------------------
# Pages sœurs « même ajout » (freres_w.py, freres.json) : la même ligne « Ajout · » que leur page du plan, avec sa règle, dans le
# lot de leur écran ; celles de E5.5 (22 pages) forment le lot W1b, juste après W1. Les pages « exclues par la règle » restent
# hors du plan ; les pages « à trancher » se tranchent plus bas (soeurs_tranchees.py, § 13).
import json as _json
import os as _os
_FRERES = '/tmp/claude-0/s/776445562285/scratchpad/etude-w/scripts/freres.json'
LOT_SOEUR = {'E5.5': 'W1b'}
if _os.path.exists(_FRERES):
    for _s in _json.load(open(_FRERES, encoding='utf-8'))['pages']:
        if _s['classe'] != 'même ajout' or _s.get('attente'):
            continue
        _rep = next(_p for _p in PAGES if _p['page'] == _s['page_du_plan'])
        _chs = [(_a['texte'], next(_c[1] for _c in _rep['changements'] if _c[0] == _a['texte'])) for _a in _s['ajouts'] if _a['classe'] == 'même ajout']
        _o = _s['o']
        if _s['facon'] == 'part' and not _o:
            _o = 'images-module-%s/%s' % (_s['page'].split('/images-module-', 1)[1].split('-', 1)[0], _s['page'].split('/images-module-', 1)[1].split('-', 1)[1])
        page(_s['page'], _rep['compte'], _s['facon'], _o, _rep['points'], _chs, LOT_SOEUR.get(_s['ecran'], _rep['lot']), k=_s['k'],
             note='page sœur de %s : même ajout (freres_w.py)' % _rep['page'])
        PAGES[-1]['soeur'] = True

# Pages sœurs « à trancher », tranchées une par une (soeurs_tranchees.py) : celles qui changent entrent dans le lot de leur écran ;
# W1 ayant ses 35 pages, celles de E5.4, E5.6 et E5.9 vont dans W1b, le lot ajouté juste après lui ; E6.2 (liste K) dans W6.
import soeurs_tranchees as _T
if _os.path.exists(_FRERES):
    _fr = {_s['page']: _s for _s in _json.load(open(_FRERES, encoding='utf-8'))['pages']}
    for _pg, _d in _T.CHANGE.items():
        _s = _fr[_pg]
        _rep = next(_p for _p in PAGES if _p['page'] == _s['page_du_plan'])
        _fa = _d.get('facon', _s['facon'])
        _o = _d.get('o', _s['o'])
        if _fa == 'part' and not _o:
            _o = 'images-module-%s/%s' % (_pg.split('/images-module-', 1)[1].split('-', 1)[0], _pg.split('/images-module-', 1)[1].split('-', 1)[1])
        page(_pg, _d['compte'], _fa, _o, _rep['points'], list(_d['changements']), _d['lot'], k=_s['k'],
             note='page sœur de %s, tranchée page par page (soeurs_tranchees.py)%s' % (_rep['page'], ' : ' + _d['note'] if _d['note'] else ''))
        PAGES[-1]['soeur'] = True
        PAGES[-1]['tranchee'] = True
