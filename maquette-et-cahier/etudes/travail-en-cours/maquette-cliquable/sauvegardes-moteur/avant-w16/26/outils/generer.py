import sys, json, re, collections
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur')
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/26/outils')
import commun
from ctx import src
from bs4 import BeautifulSoup

BASE = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/26/'
inv = json.load(open(BASE + 'inventaire.json'))
G = json.load(open(BASE + '../_global.json'))
P = {v['page']: v for v in inv['pages']}

# ----------------------------------------------------------- contextes
CTX = {}
def ctx_page(page):
    if page in CTX:
        return CTX[page]
    soup = BeautifulSoup(commun.corps_seul(commun.lire_fichier(src[page][1])), 'html.parser')
    el = commun.extraire(soup)
    res = {}
    for d in el:
        e = d['el']; node = e
        for _ in range(4):
            if node.parent is None or node.parent.name in ('body', 'main'):
                break
            node = node.parent
            t = commun.norm(node.get_text(' '))
            if len(t) > 40 and node is not e:
                break
        res[d['index']] = commun.norm(node.get_text(' '))
    CTX[page] = res
    return res

# ----------------------------------------------------------- constructeurs
def page(c, raison, ap=False): return dict(decision='page', cible=c, raison=raison, **({'au_plus_proche': True} if ap else {}))
def hors(c, raison): return dict(decision='hors', cible_hors=c, raison=raison)
def ad(ecran, raison, cat): return dict(decision='a_dessiner', ecran=ecran, raison=raison, _cat=cat)
def aff(raison): return dict(decision='affichage', raison=raison)

def famille(compte):
    return commun.famille_du_compte(compte)

def initiales(compte):
    return compte.split()[0] if compte else ''

def role_court(compte):
    m = {'HP': 'H. Perrin, responsable de l’établissement', 'SH': 'S. Haddad, propriétaire', 'CD': 'Claire D., propriétaire du cabinet',
         'OA': 'l’opérateur A de l’éditeur', 'LF': 'L. Fontaine, administrateur', 'MJ': 'M. Joseph, responsable (Lyon)',
         'TG': 'T. Girard, vendeur (Vincennes)', 'PL': 'P. Lucien, responsable (Fort-de-France)', 'PR': 'Paul R., membre du cabinet',
         'IB': 'Inès B., membre du cabinet'}
    return m.get(initiales(compte), compte[:30])

def norm_l(s):
    return commun.cle_label(s)

def menu_global(compte, label):
    """Page d'une autre partie, du même compte, dont une entrée de menu active est `label`."""
    ini = initiales(compte)
    lab = norm_l(label)
    cands = []
    for k, v in G.items():
        if k.startswith('26') or not v['compte'].startswith(ini + ' '):
            continue
        if any(norm_l(m) == lab for m in v['menu_actif']):
            cands.append(k)
    return cands

LIST = {'factures': 'E26.5-liste-factures-telephone', 'devis': 'E26.5-liste-devis-telephone', 'achats': 'E26.5-liste-achats-telephone',
        'produits': 'E26.5-liste-produits-telephone', 'avoirs': 'E26.5-liste-avoirs-telephone', 'avf': 'E26.5-liste-avf-telephone',
        'clients': 'E26.5-liste-clients-telephone', 'fournisseurs': 'E26.5-liste-fournisseurs-telephone',
        'services': 'E26.5-liste-services-telephone', 'paiements': 'E26.5-liste-paiements-telephone',
        'releves': 'E26.5-liste-releves-telephone', 'clotures': 'E26.5-liste-clotures-telephone',
        'ereporting': 'E26.5-liste-ereporting-telephone', 'registre': 'E26.5-liste-registre-telephone',
        'inventaire': 'E26.5-liste-inventaire-telephone', 'police': 'E26.5-liste-police-telephone',
        'postes': 'E26.5-liste-postes-telephone', 'ventes': 'E26.5-liste-factures-telephone',
        'dash': 'E26.1-menu-du-compte-etablissement-ferme', 'caisse': 'N26.2-maintenance-caisse-15-minutes'}
NOUVEAU = {'factures': ('04:E4.10-creer-facture-adresse-et-reference', 'création d’une facture, partie 04'),
           'devis': ('07:E7.3-creer-devis-particulier-execution-et-validite', 'création d’un devis, partie 07'),
           'achats': ('04:E4.11-nouvelle-facture-d-achat-fournisseur', 'création d’une facture d’achat, partie 04'),
           'avoirs': ('06:E6.10-avoir-apercu-de-l-imputation', 'création d’un avoir, partie 06'),
           'clients': ('04:E4.2-creer-client-particulier', 'création d’un client, partie 04'),
           'produits': ('03:E3.6-taux-a-une-date', 'création d’un produit, partie 03'),
           'services': ('04:E4.6-nouveau-service-ou-taxe', 'création d’un service, partie 04'),
           'fournisseurs': ('04:E4.8-nouveau-fournisseur-siren-et-pays', 'création d’un fournisseur, partie 04'),
           'paiements': ('06:E6.11-paiement-titres-restaurant-et-bulle', 'enregistrement d’un paiement, partie 06')}
FICHE = {'factures': ('06:E6.3-fiche-ticket-transformer-et-reimprimer', 'fiche d’un ticket, partie 06'),
         'devis': ('07:E7.2-fiche-devis-envoye-envois', 'fiche d’un devis, partie 07'),
         'achats': ('05:E5.6-fiche-achat', 'fiche d’une facture d’achat, partie 05'),
         'avf': ('05:E5.7-fiche-avoir-a-recevoir', 'fiche d’un avoir fournisseur, partie 05'),
         'avoirs': ('06:E6.4-fiche-avoir-rembourser', 'fiche d’un avoir, partie 06'),
         'clotures': ('06:E6.7-fiche-cloture-contenu', 'fiche d’une clôture de caisse, partie 06'),
         'paiements': ('06:E6.5-fiche-paiement-recu', 'fiche d’un paiement, partie 06'),
         'ereporting': ('09:E9.2-fiche-d-une-journee', 'fiche d’une journée d’e-reporting, partie 09'),
         'fournisseurs': ('04:E4.8-fiche-fournisseur-de-l-etablissement', 'fiche d’un fournisseur, partie 04'),
         'services': ('04:E4.6-nouveau-service-ou-taxe', 'modification d’un service, partie 04 (page du formulaire de service, candidat)'),
         'inventaire': ('05:E5.8-fiche-inventaire', 'fiche d’un inventaire, partie 05'),
         'registre': ('06:E6.8-registre-nouveaux-evenements', 'événements de la caisse sécurisée, partie 06')}

def decide_route(p, e, dr):
    """Bouton de contenu qui porte une route d'écran {"v":"m","g":…,"t":…}."""
    lab = e['libelle']; t = dr.get('t'); x = dr.get('x'); f = dr.get('f'); mod = dr.get('e')
    own = p['compte'][:2]
    if dr.get('v') == 'c' and t == 'clients':
        return hors('13:R13.3-dossiers-proprietaire', 'fil d’Ariane « Dossiers » : la liste des dossiers du cabinet, partie 13')
    if dr.get('v') == 'soc' and t == 'audit':
        return hors('1b:E1.1-journal-d-audit-periode-et-export', 'ligne du journal d’audit : le journal, partie 1b (page de la ligne non dessinée à part)')
    if dr.get('v') != 'm':
        return None
    if x is None:
        if t == 'ventes':
            return page(LIST['ventes'], 'compteur de ventes d’un établissement : la liste des ventes (Factures), dessinée pour Montreuil par un autre compte d’exemple')
        if t == 'dash':
            return page(LIST['dash'], 'carte d’établissement : son tableau de bord, dessiné pour Montreuil')
        if t in LIST:
            return page(LIST[t], 'liste « %s »%s : la page de liste dessinée en carte sur téléphone (le filtre n’est pas dessiné)' % (t, ' filtrée' if f else ''))
        return None
    if x == 'new':
        c, r = NOUVEAU[t]
        return hors(c, r)
    if t == 'factures':
        if lab.startswith('Voir le brouillon') or 'brouillon' in lab.lower():
            return hors('04:E4.10-creer-facture-adresse-et-reference', 'brouillon de facture : écran de la facture en préparation, partie 04')
        if 'FAC-' in lab:
            return hors('06:E6.3-fiche-facture-acomptes-deduits', 'fiche d’une facture, partie 06')
        return hors(*FICHE['factures'])
    if t == 'devis' and 'brouillon' in lab.lower():
        return hors('07:E7.2-fiche-devis-brouillon', 'fiche d’un devis brouillon, partie 07')
    if t == 'achats' and 'brouillon' in lab.lower():
        return hors('04:E4.11-nouvelle-facture-d-achat-fournisseur', 'brouillon d’achat : écran de saisie, partie 04')
    if t == 'clients':
        pro = x in ('cl2', 'cl3', 'clue')
        if mod:
            return hors('07:E7.3-fiche-client-cinq-salaries' if pro else '07:E7.9-fiche-client-prefere-le-papier',
                        'modification d’un client %s, partie 07 (candidat)' % ('professionnel' if pro else 'particulier'))
        return hors('04:E4.3-fiche-client-professionnel' if pro else '04:E4.3-fiche-client-particulier-menu',
                    'fiche d’un client %s, partie 04' % ('professionnel' if pro else 'particulier'))
    if t == 'produits':
        if mod:
            return hors('05:E5.3-modification-produit', 'modification d’un produit, partie 05')
        return hors('05:E5.2-fiche-produit-prix', 'fiche d’un produit, partie 05')
    if t in FICHE:
        return hors(*FICHE[t])
    return None

TEXTES_HORS = {
    'votre profil': ('2:P1-profil-du-compte', 'profil du compte, partie 2 (page P1)'),
}
def search_global(pat, compte_ini=None, partie=None):
    for k, v in G.items():
        if k.startswith('26'): continue
        if compte_ini and not v['compte'].startswith(compte_ini + ' '): continue
        if partie and not k.startswith(partie + ':'): continue
        if re.search(pat, k + ' ' + v['titre'], re.I): return k
    return None

PROFIL = '2b:P1-profil-proprietaire-v2'
AIDE = '21:E21.5-n13-aide-et-contact-exercer-mes-droits'
CGU = '2b:N11-conditions-generales'
MENTIONS = search_global(r'mentions légales') 
CONFID = search_global(r'confidentialit')
LOGIN = '2b:C1-connexion-v2'

def ctxdoss(c):
    c = c.lower()
    return c

def decide_cabinet_ouvrir(p, e, c):
    lab = e['libelle']
    if lab == 'Ouvrir les échanges':
        return hors('15:R15.1-echanges-du-dossier', 'échanges du dossier (réponse, retard, dépôt, fil non lu) : partie 15')
    if 'DSN' in c: return hors('18:R18.2-paie-et-dsn-dsn-deposee', 'DSN de novembre : écran « Paie et DSN », partie 18')
    if 'Inviter le Dr' in c: return hors('13:R13.3-inviter-sur-piliqi', 'inviter un client à relier son espace : partie 13')
    if 'Crédit de TVA de départ' in c: return hors('14:R14.2-charges-sans-report-du-credit', 'crédit de TVA de départ : charges du dossier, partie 14 (candidat)')
    if 'pièces à traiter' in c: return hors('16:R16.3-pieces-tenue-par-mon-cabinet', 'pièces d’un dossier à traiter : partie 16')
    if 'opérations bancaires' in c: return hors('16:F16.17-banque-etat-de-rapprochement', 'banque du dossier, opérations à affecter : partie 16')
    if 'charges à valider' in c: return hors('14:R14.2-charges-collaboratrice', 'charges d’un dossier à valider : partie 14')
    if 'Préparer la TVA' in c: return hors('17:R17.1-tva-trimestrielle-marge-et-ventes-dans-l-union', 'TVA du dossier : partie 17 (candidat)')
    if 'partage de la banque' in c: return hors('16:R16.4-banque-non-partagee', 'proposer le partage de la banque : partie 16')
    if 'approbation des comptes' in c: return hors('18:R18.3-juridique-fenetre-programmer', 'programmer l’approbation des comptes : fenêtre du Juridique, partie 18')
    if 'Invitation non activée' in c or 'expire dans' in c: return hors('24:R24.1-dossiers-invitations-envoyees-qui-paie', 'invitation envoyée à un client : partie 13/24')
    if 'qualité déclarée' in c: return hors('13:N13.1-declarer-la-qualite', 'qualité déclarée d’un membre : partie 13')
    if 'Café Rivoli' in c: return hors('13:N13.4-comptabilite-lien-termine', 'lien terminé : partie 13')
    if 'inventaire de fin d’exercice' in c: return hors('17:N17.1-cloture-etape-3-inventaire-et-extournes', 'inventaire de fin d’exercice : partie 17')
    if 'lettres de mission' in c: return hors('17:N17.6-lettre-de-mission-signer-pour-le-cabinet', 'lettres de mission à signer : partie 17')
    if 'clôture définitive' in c: return hors('17:N17.1-cloture-etape-6-cloture-definitive', 'clôture définitive : partie 17')
    if 'vigilance' in c: return ad('Revue annuelle de la vigilance d’un dossier du cabinet', 'aucune page ne montre la revue de la vigilance ; la règle est dans equipe-du-cabinet.md', 'maquette')
    # lignes de la liste des dossiers
    if 'SIREN' in c and ('établissement' in c or 'Invitation envoyée' in c or 'Lien terminé' in c or 'Demande de lien' in c):
        if 'Maison Ferrand' in c:
            return page('F26.2-dossier-fiche-echeance-maison-ferrand', 'ligne du dossier 0702 Maison Ferrand : sa fiche, même compte (Claire D.)')
        if 'Atelier Morel' in c:
            return page('F26.2-fiche-chef-de-mission-atelier-morel', 'ligne du dossier 0427 Atelier Morel : la fiche du dossier vue par un autre membre du cabinet (autre exemple)')
        if 'Troc Multimédia' in c:
            return page('F26.2-fiche-collaboratrice-troc-multimedia', 'ligne du dossier 0655 Troc Multimédia : la fiche du dossier vue par un autre membre du cabinet (autre exemple)')
        if 'Dr A. K.' in c: return hors('13:R13.3-dossier-equipe-proposee', 'demande de lien du Dr A. K. : le dossier, partie 13')
        if 'Boulangerie' in c: return hors('13:R13.3-inviter-limite-du-jour', 'invitation envoyée : partie 13')
        if 'Rivoli' in c: return hors('13:R13.3-dossier-lien-termine', 'lien terminé : le dossier, partie 13')
        if 'Hôtel des Tilleuls' in c: return hors('16:R16.1-synthese-lien-insuffisant', 'synthèse du dossier : partie 16 (candidat)')
        return hors('16:R16.1-synthese-societe-suspendue', 'synthèse d’un dossier lié : partie 16 (candidat)')
    return None

def lien_menu_cabinet(compte, label):
    pass

def decide(p, e):
    z = e['zone']; lab = e['libelle']; cle = e['cle']; da = e.get('data_a'); dr = json.loads(e['data_r']) if e.get('data_r') else {}
    comp = p['compte']; ini = initiales(comp); n = p['page']
    L = norm_l(lab)
    fam = famille(comp) if comp else None
    # ---------------------------------------------------------- en-tête
    if z == 'entete':
        if da == 'palette' or lab.startswith('Rechercher'):
            if ini == 'HP':
                if n.startswith('E26.11'): return aff('la palette est déjà ouverte')
                return page('E26.11-palette-ouverte', 'recherche : la palette Ctrl K ouverte, même compte (H. Perrin)')
            return ad('Palette Ctrl K ouverte, vue par %s' % role_court(comp), 'la palette n’est dessinée que pour H. Perrin ; même écran pour ce compte', 'maquette')
        if da == 'notifs' or lab == 'Notifications' or (lab.isdigit() and e['classes'] and 'bell' in ' '.join(e['classes'])) or (lab.isdigit() and da != 'umenu' and 'umenu' not in cle and not 'perrin' in cle):
            if ini == 'HP':
                if n.startswith('N26.5'): return aff('la cloche est déjà ouverte : le geste referme la carte')
                return page('N26.5-carte-de-notification-etablissement-une-carte', 'cloche : la carte de notification, même compte (H. Perrin)')
            if ini == 'SH':
                if n.startswith('N26.5'): return aff('la cloche est déjà ouverte : le geste referme la carte')
                return page('N26.5-carte-de-notification-societe-une-carte', 'cloche : la carte de notification de la société, même compte (S. Haddad)')
            if ini == 'CD':
                if n.startswith('R26.2'): return aff('la cloche est déjà ouverte : le geste referme la carte')
                return page('R26.2-carte-de-notification-cabinet-une-carte', 'cloche : la carte de notification du cabinet, même compte (Claire D.)')
            return ad('Cloche ouverte avec sa carte, vue par %s' % role_court(comp), 'la carte de la cloche n’est dessinée que pour H. Perrin, S. Haddad et Claire D. ; même écran pour ce compte', 'maquette')
        # menu du compte
        if ini == 'HP':
            if n in ('E26.1-menu-du-compte-etablissement-ouvert', 'E26.1-menu-du-compte-etablissement-informations-legales'):
                return page('E26.1-menu-du-compte-etablissement-ferme', 'menu du compte déjà ouvert : l’état fermé, même compte', True)
            return page('E26.1-menu-du-compte-etablissement-ouvert', 'menu du compte : l’état ouvert, même compte (H. Perrin)')
        if ini == 'SH':
            if n.startswith('F26.20'): return aff('le menu du compte est déjà ouvert sur cette page')
            if n in ('E26.2-menu-du-compte-societe-ouvert', 'E26.2-menu-du-compte-societe-informations-legales'):
                return page('F26.17-tableau-de-bord-societe-ma-demonstration', 'menu du compte déjà ouvert : l’état fermé (tableau de bord de la société), même compte', True)
            return page('E26.2-menu-du-compte-societe-ouvert', 'menu du compte : l’état ouvert de l’espace de la société, même compte (S. Haddad)')
        if ini == 'CD':
            if n.startswith('R26.1'): return aff('le menu du compte est déjà ouvert sur cette page')
            return page('R26.1-menu-du-compte-du-cabinet-ouvert', 'menu du compte : l’état ouvert du cabinet, même compte (Claire D.)')
        if ini == 'LF' and n.startswith('F26.20'): return aff('le menu du compte est déjà ouvert sur cette page')
        return ad('Menu du compte ouvert, vu par %s' % role_court(comp), 'le menu du compte ouvert n’est dessiné que pour H. Perrin, S. Haddad et Claire D. ; mêmes trois entrées pour ce compte', 'maquette')
    # ---------------------------------------------------------- menu
    if z == 'menu':
        if ini == 'HP':
            if dr.get('t') == 'caisse': return page('N26.2-maintenance-caisse-15-minutes', 'menu « Caisse » : l’écran de la caisse, même compte')
            if dr.get('t') == 'dash': return page('E26.1-menu-du-compte-etablissement-ferme', 'tableau de bord de Montreuil, même compte')
        if ini == 'OA':
            if cle.endswith('|déconnexion') or L == 'déconnexion':
                return hors('25:N25.1-connexion-session-expiree', 'Déconnexion de l’espace de l’éditeur : la page de connexion de l’opérateur, partie 25')
            return page('F26.21-deconnexion-espace-de-l-editeur', 'tableau de bord de l’espace de l’éditeur, même compte (Opérateur A)')
        if ini == 'SH':
            if n.startswith('F26.20'):
                if dr.get('t') in ('dash',) or L == 'tableau de bord':
                    return page(n, 'tableau de bord de l’établissement : la page elle-même, même compte')
                c = menu_global(comp, lab)
                if c: return hors(c[0], 'entrée « %s » du panneau de l’établissement, même compte : écran de la partie %s' % (lab, c[0].split(':')[0]))
                return ad('« %s » du panneau de l’établissement, vue par %s' % (lab, role_court(comp)), 'écran de liste dessiné pour H. Perrin ; aucune page de ce compte', 'maquette')
            if dr.get('t') == 'roles': return hors('09:E9.10-comptes-autorisations-facture-electronique', 'entrée « Comptes » : écran de la partie 09, même compte (S. Haddad)')
            if dr.get('t') == 'etabs': return hors('09:E9.12-etablissements-adresse-de-reception', 'entrée « Établissements » : écran de la partie 09, même compte (S. Haddad)')
            if dr.get('v') == 'acc': return page('F26.17-tableau-de-bord-societe-ma-demonstration', 'tuile « MOBILE EXPRESS » du menu : le tableau de bord de la société, même compte')
        if ini == 'LF':
            if dr.get('t') == 'dash': return page(n, 'tuile de l’établissement : le tableau de bord (la page elle-même), même compte')
            c = menu_global(comp, lab)
            if c: return hors(c[0], 'entrée « %s » du panneau, même compte : partie %s' % (lab, c[0].split(':')[0]))
            return ad('« %s » du panneau de l’établissement, vue par %s' % (lab, role_court(comp)), 'écran de liste dessiné pour H. Perrin ; aucune page de ce compte', 'maquette')
        if ini in ('CD', 'PR', 'IB'):
            cs = {'assistance de piliqi': ('25:R25.2-menu-du-cabinet-assistance-de-piliqi', 'Assistance de PILIQI : le menu du cabinet avec l’assistance, partie 25'),
                  'ca cabinet exemple siren': ('13:R13.1-accueil-proprietaire' if ini == 'CD' else '13:R13.2-accueil-chef-de-mission', 'tuile du cabinet : l’accueil du cabinet, partie 13'),
                  'accueil': ('13:R13.1-accueil-proprietaire' if ini == 'CD' else '13:R13.2-accueil-chef-de-mission', 'Accueil du cabinet, partie 13'),
                  'portefeuille': ('13:R13.3-dossiers-proprietaire' if ini == 'CD' else '13:R13.3-dossiers-membre', 'Portefeuille : la liste des dossiers, partie 13'),
                  'nouveau dossier': ('13:R13.3-nouveau-dossier', 'Nouveau dossier, partie 13'),
                  'règles fiscales veille et mises à jour': ('03:E3.4-veille-du-cabinet-versions', 'Règles fiscales : veille et mises à jour du cabinet, partie 03')}
            if L in cs:
                c, r = cs[L]; return hors(c, r)
            if ini == 'CD' and L == 'maison ferrand' :
                return page('F26.2-dossier-fiche-echeance-maison-ferrand', 'entrée du dossier 0702 Maison Ferrand : sa fiche, même compte (Claire D.)')
            if ini == 'PR' and L == 'maison ferrand':
                return hors('13:N13.2-dossier-sans-signataire-membre', 'dossier 0702 Maison Ferrand vu par Paul R. : partie 13')
            c = menu_global(comp, lab)
            if not c:
                for k2, v2 in G.items():
                    if not k2.startswith('26') and famille(v2['compte']) == 'cabinet' and any(norm_l(m) == L for m in v2['menu_actif']):
                        c = [k2]; break
            if c: return hors(c[0], 'dossier « %s » : écran de la partie %s' % (lab, c[0].split(':')[0]))
            return hors(None, 'entrée « %s » : écran non repéré' % lab)
    # ---------------------------------------------------------- contenu / fenêtre
    if dr:
        r = decide_route(p, e, dr)
        if r: return r
    # menu du compte (fenêtre déroulante classée contenu)
    if cle.endswith('|umout') or L == 'déconnexion':
        if ini == 'OA': return hors('25:N25.1-connexion-session-expiree', 'Déconnexion : la page de connexion de l’opérateur, partie 25')
        return hors('2b:C1-connexion-session-terminee', 'Déconnexion : la page de connexion (session terminée), partie 2b')
    if da == 'theme': return aff('bascule du thème : change l’affichage seulement')
    if da == 'legal':
        pairs = {'E26.1-menu-du-compte-etablissement-ouvert': 'E26.1-menu-du-compte-etablissement-informations-legales',
                 'E26.1-menu-du-compte-etablissement-informations-legales': 'E26.1-menu-du-compte-etablissement-ouvert',
                 'E26.2-menu-du-compte-societe-ouvert': 'E26.2-menu-du-compte-societe-informations-legales',
                 'E26.2-menu-du-compte-societe-informations-legales': 'E26.2-menu-du-compte-societe-ouvert',
                 'R26.1-menu-du-compte-du-cabinet-ouvert': 'R26.1-menu-du-compte-du-cabinet-informations-legales',
                 'R26.1-menu-du-compte-du-cabinet-informations-legales': 'R26.1-menu-du-compte-du-cabinet-ouvert'}
        if n in pairs: return page(pairs[n], 'déplier ou replier « Informations légales » : l’autre état du menu, même compte')
        return aff('déplie ou replie « Informations légales » dans le menu')
    if L == 'votre profil': return hors(PROFIL, 'profil du compte, partie 2 (page P1)')
    if L == 'aide et contact' or L == 'aide': return hors(AIDE, 'page publique « Aide et contact », partie 2b/21')
    if da == 'ecrire': return hors('25:E25.5-aide-et-contact-formulaire', 'écrire à l’éditeur : formulaire d’aide et contact, partie 25')
    if L == 'mentions légales': return hors(MENTIONS, 'page publique « Mentions légales »')
    if L == 'politique de confidentialité': return hors(CONFID, 'page publique « Politique de confidentialité »')
    if L == 'conditions générales d’utilisation': return hors(CGU, 'page publique des conditions générales, partie 2b')
    # cartes de la cloche
    if L == 'fermer la notification':
        if ini == 'HP': return page('E26.1-menu-du-compte-etablissement-ferme', 'fermer la carte : le tableau de bord sous la cloche, même compte', True)
        if ini == 'SH': return page('F26.17-tableau-de-bord-societe-ma-demonstration', 'fermer la carte : le tableau de bord de la société sous la cloche, même compte', True)
        return page('R26.1-menu-du-compte-du-cabinet-ouvert', 'fermer la carte : l’accueil du cabinet sous la cloche (état fermé non dessiné), même compte', True)
    if lab == 'Voir' and n.startswith(('N26.5', 'R26.2')):
        c = ctx_page(n)[e['i']]
        if 'Facture échue' in c: return page(LIST['factures'], 'carte « Facture échue » : la liste des factures, même compte')
        if 'Devis à transformer' in c: return page(LIST['devis'], 'carte « Devis à transformer » : la liste des devis, même compte')
        if 'Stock bas' in c: return page(LIST['produits'], 'carte « Stock bas » : la liste des produits, même compte')
        if '3 notifications' in c: return page('N26.5-carte-de-notification-etablissement-trois-cartes', 'carte « 3 notifications non lues » : la cloche avec ses trois cartes, même compte')
        if '5 notifications' in c: return page('R26.2-carte-de-notification-cabinet-trois-cartes', 'carte « 5 notifications non lues » : la cloche avec ses cartes, même compte')
        if 'Récupération' in c: return hors('25:R25.2-menu-du-cabinet-assistance-de-piliqi', 'carte « Récupération de l’accès en cours » : opposition, partie 25')
        if 'consulte votre cabinet' in c: return hors('25:R25.2-menu-du-cabinet-assistance-de-piliqi', 'carte « L’éditeur consulte votre cabinet » : Assistance de PILIQI, partie 25')
        if 'Pièces à traiter' in c: return hors('16:R16.3-pieces-tenue-par-mon-cabinet', 'carte « Pièces à traiter » : partie 16')
        if 'renvoyé une pièce' in c: return hors('09:E9.7-charges-a-valider-d-une-facture-recue', 'carte « pièce renvoyée » : la charge à corriger, partie 09 (même cible que « Corriger »)')
    if n.startswith('E26.6') and L == 'afficher': return hors('1b:E1.1-journal-d-audit-periode-et-export', 'ligne du journal d’audit : détail de l’événement, partie 1b (page non dessinée à part)')
    # connexion et hors session
    if L in ('revenir à la page de connexion', 'p piliqi', 'inscrire ma société', 'se connecter', 'mot de passe oublié ?'):
        m = {'revenir à la page de connexion': (LOGIN, 'page de connexion, partie 2b'),
             'p piliqi': (LOGIN, 'logo : la page de connexion, partie 2b'),
             'inscrire ma société': ('2:A1-inscription-type', 'inscription d’une société, partie 2'),
             'se connecter': (None, 'connexion : l’écran d’arrivée dépend du compte, écran non fixé'),
             'mot de passe oublié ?': ('2:M1-mot-de-passe-oublie', 'mot de passe oublié, partie 2')}
        c, r = m[L]; return hors(c, r)
    if L == 'afficher le mot de passe': return aff('affiche ou masque le mot de passe saisi')
    if L == 'revenir au tableau de bord':
        m = {'CD': ('R26.1-menu-du-compte-du-cabinet-ouvert', 'accueil du cabinet (état fermé non dessiné), même compte', True),
             'OA': ('F26.21-deconnexion-espace-de-l-editeur', 'tableau de bord de l’espace de l’éditeur, même compte', False),
             'HP': ('E26.1-menu-du-compte-etablissement-ferme', 'tableau de bord de l’établissement, même compte', False),
             'SH': ('F26.17-tableau-de-bord-societe-ma-demonstration', 'tableau de bord de la société, même compte', False)}
        c, r, ap = m[ini]; return page(c, r, ap)
    # caisse
    if n.startswith('N26.2-maintenance-caisse'):
        m = {'retour d’un ticket': hors('06:E6.1-caisse-retrouver-un-ticket', 'retour d’un ticket : « Retrouver un ticket », partie 06'),
             'client comptoir': aff('choisit le client comptoir : change l’écran de la vente seulement'),
             'chercher un client': aff('ouvre la recherche d’un client dans la vente en cours'),
             'nouveau client': hors('04:E4.2-creer-client-particulier', 'création d’un client, partie 04'),
             'déplacer': aff('déplace une ligne dans la vente en cours : change l’écran seulement'),
             'supprimer': aff('retire une ligne de la vente en cours : change l’écran seulement'),
             'ajouter un produit': aff('ajoute une ligne produit à la vente en cours'),
             'ajouter un service': aff('ajoute une ligne service à la vente en cours'),
             'ajouter un mode de paiement': aff('ajoute une ligne de mode de paiement'),
             'encaisser': hors('06:N6.3-ticket', 'encaisser : le ticket remis, partie 06'),
             'abandonner la vente': ad('Caisse après l’abandon d’une vente', 'aucune règle ni page ne montre l’état après abandon', 'code')}
        if L in m: return m[L]
        if cle.startswith('contenu||') and False: pass
    # listes téléphone
    if da == 'clnew': return hors('04:E4.2-creer-client-particulier', 'nouveau client, partie 04')
    if da in ('lpnew','lppres','lpdeclvoir','lpfiche','lpbon','lpbonadd','lpfilt') and n.startswith('E26.10'):
        if da == 'lpfilt': return aff('filtre de la liste : change l’affichage seulement')
    if n.startswith('E26.5') or n.startswith('E26.10'):
        if '↕' in lab: return aff('tri de la liste : change l’affichage seulement')
        if da in ('clf', 'lxf', 'lpfilt'): return aff('filtre de la liste : change l’affichage seulement')
        if da == 'clcols': return aff('choix des colonnes : change l’affichage seulement')
        if da == 'clmenu': return aff('menu « ⋯ » de la carte : s’ouvre sans appel au serveur')
        if da == 'zclot': return hors('06:F6.15-cloturer-la-journee-confirmation', 'clôturer la journée : confirmation, partie 06')
        if da in ('relfermer', 'relfermerv'): return hors('06:E6.6-releves-compter-et-ecart', 'fermer une caisse : « Compter », partie 06')
        if da == 'regverif': return hors('06:E6.8-registre-chaine-rompue', 'vérifier l’intégrité : partie 06')
        if da == 'regexp': return ad('Téléchargement du CSV du journal de la caisse sécurisée', 'aucune page ne montre ce que fait l’export (message, nom du fichier)', 'code')
        if da == 'poret': return hors('2c:PR1-postes-reconnus-administrateur', 'retirer un poste reconnu : partie 2c')
        if da == 'lpnew': return hors('12:E12.1-nouveau-rachat-achat', 'nouveau rachat, partie 12')
        if da == 'lppres': return hors('12:E12.1-presenter-le-livre', 'présenter le livre, partie 12')
        if da == 'lpdeclvoir': return hors('12:E12.2-avant-recepisse', 'récépissé de la déclaration préalable, partie 12')
        if da == 'lpfiche': return hors('12:E12.1-fiche-rachat', 'fiche d’un rachat, partie 12')
        if da in ('lpbon', 'lpbonadd'): return hors('12:E12.1-bon-de-rachat', 'bon de rachat, partie 12')
        if L.startswith('modèles répétés'): return ad('Modèles de factures répétées', 'aucune page ne montre la liste des modèles répétés', 'code')
        if lab.startswith('Afficher') and dr == {}: pass
    if n.startswith('E26.10'):
        if da == 'mclose': return page('E26.5-liste-police-telephone', 'fenêtre du système : la liste du livre de police sous la fenêtre, même compte', True)
        if da == 'lpobjadd': return aff('ajoute un objet au lot dans la fenêtre')
        if da == 'lpbonvoir': return hors('12:E12.1-bon-de-rachat', 'voir et imprimer le bon : partie 12')
        if L == 'inscrire le rachat': return hors('12:E12.1-fiche-rachat', 'inscrire le rachat : la fiche du rachat, partie 12')
    # société (E26.2 …)
    if ini in ('SH', 'LF') or (n.startswith('F26.17')):
        if da in ('grvoir', 'grmvoir'): return hors('11:F11.3-chiffres-lus-des-totaux-du-jour', 'voir les chiffres d’un graphique : tableau des chiffres, partie 11 (candidat)')
        if da == 'm1nomannuler': return ad('Annulation de la nomination d’un responsable par un administrateur', 'aucune page ne montre l’état après l’annulation (même description qu’en parties 23 et 24)', 'code')
        if da == 'm1nomgarder': return ad('Nomination d’un responsable gardée par le propriétaire', 'aucune page ne montre l’état après « Garder »', 'code')
        if da == 'demcree': return page('F26.17-tableau-de-bord-societe-ma-demonstration', 'la carte « Ma démonstration » se retire du tableau de bord : la page qui la montre retirée', True)
        if da == 'chcredgo': return hors('10:N10.2-aucune-demande', 'crédit de TVA : écran « Crédit de TVA », partie 10 (candidat)')
        if lab.startswith('Paris') or lab.startswith('Montreuil') or lab.startswith('Vincennes'):
            return page('F26.20-menu-du-compte-panneau-proprietaire', 'établissement de « Mes établissements » : le panneau de l’établissement ouvert par S. Haddad (dessiné pour Montreuil)')
        if lab.startswith('Cabinet comptable'): pass
    # cabinet
    if ini in ('CD', 'PR', 'IB'):
        if lab in ('Ouvrir', 'Ouvrir les échanges'):
            r = decide_cabinet_ouvrir(p, e, ctx_page(n)[e['i']])
            if r: return r
        c = ctx_page(n)[e['i']]
        m = {'nouveau dossier': hors('13:R13.3-nouveau-dossier', 'nouveau dossier, partie 13'),
             'accepter': hors('13:R13.3-dossier-equipe-proposee', 'accepter la demande de lien : le dossier avec l’équipe proposée, partie 13'),
             'refuser': hors('13:R13.3-dossiers-proprietaire', 'refuser la demande de lien : retour à la liste des dossiers, partie 13'),
             'composer l’équipe': hors('13:R13.3-dossier-equipe-proposee', 'composer l’équipe d’un dossier, partie 13'),
             'noter la date': hors('13:N13.4-comptabilite-lien-termine', 'noter la date de fin d’un lien : partie 13'),
             'voir la fiche': hors('13:N13.1-declarer-la-qualite', 'qualité déclarée d’un membre : partie 13'),
             'échéancier': hors('03:F3.15-echeancier-vers-le', 'échéancier du cabinet, partie 03'),
             'dossiers': hors('13:R13.3-dossiers-proprietaire', 'fil d’Ariane « Dossiers » : liste des dossiers, partie 13'),
             'gérer l’équipe': hors('13:N13.2-equipe-du-dossier', 'équipe du dossier, partie 13'),
             'mettre fin au lien': hors('13:R13.3-mettre-fin-au-lien', 'mettre fin au lien, partie 13'),
             'je m’oppose': hors('25:E25.4-plus-de-code-proprietaire-les-etapes', 'opposition à la récupération de l’accès : partie 25 (candidat)'),
             'fermer l’accès': hors('25:R25.2-menu-du-cabinet-assistance-de-piliqi', 'fermer l’accès de l’éditeur : Assistance de PILIQI, partie 25'),
             'ajouter un moyen de paiement': hors('24:N24.1-abonnement-cabinet', 'moyen de paiement de l’abonnement du cabinet, partie 24'),
             'ouvrir l’administration de la société': ad('Administration de la société du cabinet, vue par la propriétaire du cabinet', 'même écran que l’administration d’une société, dessiné pour S. Haddad', 'maquette'),
             'administration de la société': ad('Administration de la société du cabinet, vue par la propriétaire du cabinet', 'même écran que l’administration d’une société, dessiné pour S. Haddad', 'maquette'),
             }
        if L in m: return m[L]
        if lab.startswith('Cabinet Exemple ·'): return ad('Panneau d’un établissement du cabinet (où il facture ses honoraires), vu par la propriétaire du cabinet', 'même écran que le panneau d’un établissement de société, dessiné pour H. Perrin', 'maquette')
    # éditeur
    if ini == 'OA':
        m = {'ouvrir « à traiter »': hors('25:N25.8-liste-des-procedures', 'À traiter : la liste des procédures, partie 25'),
             'ouvrir la société': hors('25:N25.3-societes-aucun-resultat', 'fiche d’une société dans l’espace de l’éditeur, partie 25 (candidat)'),
             'ouvrir le journal': hors('25:N25.12-journal-liste', 'journal de l’éditeur, partie 25'),
             'ouvrir les statistiques': hors('25:N25.18-statistiques-jour', 'statistiques, partie 25'),
             'annoncer une maintenance': page('N26.8-annoncer-une-maintenance', 'le formulaire d’annonce, même compte')}
        if L in m: return m[L]
        if L == 'annoncer':
            if n == 'N26.8-annoncer-une-maintenance': return page('N26.8-maintenances-annoncee', 'annoncer : la maintenance apparaît annoncée dans la liste, même compte')
            return page(n, 'le refus se répète tant que la date ne change pas : la même page')
        if L == 'annuler':
            if n == 'N26.8-annulation-confirmation': return page(n, 'ouvre la confirmation d’annulation : la page elle-même')
            if n == 'N26.8-maintenances-annoncee': return page('N26.8-annulation-confirmation', 'annuler une maintenance annoncée : la fenêtre de confirmation')
            return page('N26.8-maintenances-liste-vide', 'abandon du formulaire : la liste d’où l’on vient (aucune maintenance annoncée)', True)
        if L == 'garder la maintenance': return page('N26.8-maintenances-annoncee', 'garder la maintenance : la liste sous la fenêtre')
        if L == 'annuler la maintenance': return page('N26.8-maintenances-liste-vide', 'maintenance annulée : la liste sans maintenance annoncée (état « annulée » non dessiné)', True)
    # retirer ref
    if da == 'crefx': return aff('retire la ligne de référence fournisseur dans le formulaire')
    if da == 'poret': return hors('2c:PR1-postes-reconnus-administrateur', 'retirer un poste reconnu : partie 2c')
    return None

res = {}
non = []
for pg in inv['pages']:
    for e in pg['elements']:
        if e['decision']['etat'] != 'a_decider':
            continue
        d = decide(pg, e)
        if d is None:
            non.append((pg['page'], e['i'], e['libelle'], e['cle']))
        else:
            res[(pg['page'], e['i'])] = (e, d)

if __name__ == '__main__':
    print('décidés', len(res), 'non décidés', len(non))
    c = collections.Counter(x[3] for x in non)
    for k, v in c.most_common(80): print(v, k)

    for k in list(res): pass

def ecrire():
    # regroupement : une règle par clé quand tous les éléments de la clé ont la même décision
    par_cle = collections.defaultdict(list)
    for (n, i), (e, d) in res.items():
        par_cle[e['cle']].append((n, i, e, d))
    regles, elements, cats = [], [], {}
    def sig(d):
        return json.dumps({k: v for k, v in d.items() if k != '_cat'}, sort_keys=True, ensure_ascii=False)
    for cle, lst in sorted(par_cle.items()):
        sigs = {sig(d) for _, _, _, d in lst}
        if len(sigs) == 1 and len(lst) > 1:
            d = dict(lst[0][3]); cat = d.pop('_cat', None); d['cle'] = cle
            regles.append(d)
            if cat: cats[d['ecran']] = cat
        else:
            for n, i, e, d in lst:
                d = dict(d); cat = d.pop('_cat', None)
                d.update(page=n, index=i, libelle=e['libelle'])
                elements.append(d)
                if cat: cats[d['ecran']] = cat
    out = {'partie': '26', 'commencer': 'E26.1-menu-du-compte-etablissement-ferme', 'regles': regles, 'elements': elements}
    json.dump(out, open(BASE + 'decisions.json', 'w'), ensure_ascii=False, indent=1)
    json.dump(cats, open(BASE + 'outils/categories-a-dessiner.json', 'w'), ensure_ascii=False, indent=1)
    print('regles', len(regles), 'elements', len(elements))

if not non:
    ecrire()
