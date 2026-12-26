# Génère parties/16/decisions.json à partir de inventaire.json (python3 -I generer.py)
import json, re, sys, collections
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur')
from commun import norm, meme_compte
B = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/16/'
inv = json.load(open(B + 'inventaire.json'))
P = {p['page']: p for p in inv['pages']}

def nl(s):
    return norm(s).lower()

def dossier(p):
    m = re.match(r'\d{4} (.+)', p['menu_actif'][0]) if p['menu_actif'] else None
    return m.group(1) if m and p['sp'] == 'cab' else None

# ---- répertoire des onglets du dossier (côté cabinet) : (onglet, page, dossier) ; premier = canonique
ONGLETS = {
 'Synthèse': ['R16.1-synthese-tenue-par-mon-cabinet', 'R16.1-synthese-tenue-dans-piliqi', 'R16.1-synthese-tenue-hors-de-piliqi',
              'R16.1-synthese-client-non-lie', 'R16.1-synthese-lien-termine', 'R16.1-synthese-societe-suspendue',
              'R16.1-synthese-sans-signataire', 'R16.1-synthese-lien-insuffisant'],
 'Fiche': ['R16.2-fiche-chef-de-mission', 'R16.2-fiche-collaboratrice'],
 'Pièces': ['R16.3-pieces-tenue-par-mon-cabinet', 'R16.3-pieces-assistante', 'R16.3-pieces-tenue-dans-piliqi', 'R16.3-pieces-sans-signataire'],
 'Banque': ['R16.4-banque-tenue-par-mon-cabinet', 'R16.4-banque-non-partagee', 'R16.4-banque-tenue-dans-piliqi', 'F16.17-banque-etat-de-rapprochement'],
 'Écritures': ['R16.5-ecritures-brouillards', 'R16.5-ecritures-exercice-clos', 'R16.5-ecritures-copie-au-rattachement',
               'F16.16-comptabilite-tenue-dans-piliqi', 'F16.16-comptabilite-sans-signataire', 'F16.16-comptabilite-assistant'],
 'Comptes': ['R16.6-comptes-balance'],
 'Contrôles': ['F16.17-controles-ecart-du-rapprochement'],
}
SOUS_ONGLETS = {'grand livre': 'R16.6-comptes-grand-livre', 'clients': 'R16.6-comptes-clients', 'fournisseurs': 'R16.6-comptes-fournisseurs',
                'lettrage': 'N16.3-lettrage-partiel', 'éditions': 'N16.5-editions-du-dossier', 'balance': 'R16.6-comptes-balance'}

def resoudre_onglet(p, onglet):
    """(cible, au_plus_proche, raison) pour l'onglet `onglet` du dossier de la page p."""
    d = dossier(p)
    cands = [c for c in ONGLETS.get(onglet, []) if not P[c]['a_fenetre']]
    meme_d = [c for c in cands if dossier(P[c]) == d]
    for c in meme_d:
        if meme_compte(P[c]['compte'], p['compte']):
            return c, False, "onglet « %s » du même dossier (%s), même compte" % (onglet, d)
    if meme_d:
        return meme_d[0], False, "onglet « %s » du même dossier (%s), dessiné pour un autre compte du cabinet (« Autre exemple »)" % (onglet, d)
    for c in cands:
        if meme_compte(P[c]['compte'], p['compte']):
            return c, True, "onglet « %s » : même compte, autre dossier (%s) : l'écran le plus proche" % (onglet, dossier(P[c]))
    if cands:
        return cands[0], True, "onglet « %s » : dessiné pour un autre dossier et un autre compte du cabinet (%s) : l'écran le plus proche" % (onglet, dossier(P[cands[0]]))
    return None, False, ''

def decision_de(page, label, zone):
    for e in P[page]['elements']:
        if e['zone'] == zone and nl(e['libelle']) == nl(label):
            return e['decision']
    return None

D = {}   # (page, i) -> dict décision (sans page/index/libelle)

def pose(page, e, decision, raison, **kw):
    D[(page, e['i'])] = dict(decision=decision, raison=raison, **kw)

def page_(page, e, cible, raison, ap=False):
    d = dict(cible=cible)
    if ap:
        d['au_plus_proche'] = True
    pose(page, e, 'page', raison, **d)

def hors(page, e, cible_hors, raison):
    pose(page, e, 'hors', raison, cible_hors=cible_hors)

def adess(page, e, ecran, raison):
    pose(page, e, 'a_dessiner', raison, ecran=ecran)

def affich(page, e, raison):
    pose(page, e, 'affichage', raison)

def copie(page, e, label, zone, raison):
    """Reprend la décision (hors / page) d'un autre élément de la même page."""
    x = decision_de(page, label, zone)
    if x is None:
        return False
    if x.get('action') == 'hors':
        hors(page, e, x.get('cible_hors'), raison)
        return True
    if x.get('action') == 'page':
        page_(page, e, x['cible'], raison, x.get('au_plus_proche', False))
        return True
    if x.get('action') == 'affichage':
        affich(page, e, raison + ' (cet onglet est un geste d\'affichage dans la page)')
        return True
    return False

PAR_COMPTE = lambda p: nl(p['compte'])
def personne(p):
    c = p['compte']
    if c.startswith('PR '): return 'PR'
    if c.startswith('IB '): return 'IB'
    if c.startswith('CD '): return 'CD'
    if c.startswith('SV '): return 'SV'
    if c.startswith('SH '): return 'SH'
    if c.startswith('JM J. Morel'): return 'JMmorel'
    if c.startswith('JM J. Masson'): return 'JMmasson'
    if c.startswith('JP '): return 'JP'
    return '?'

G = json.load(open('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/_global.json'))
def page_ailleurs(compte_p, d):
    cands = []
    for k, v in G.items():
        if k.startswith('16:') or v['sp'] != 'cab' or not v['menu_actif']:
            continue
        m = re.match(r'\d{4} (.+)', v['menu_actif'][0])
        if m and m.group(1) == d and meme_compte(v['compte'], compte_p) and not v['a_fenetre']:
            cands.append((k, v))
    for pat in ('R13.3-dossier', 'N13.2-dossier', 'N13.4-comptabilite-', 'R14.1-', 'R17.1-tva', ''):
        for k, v in cands:
            if pat in k:
                return k, v['titre']
    return None, None

DOSSIERS = ['Atelier Morel', 'Hôtel des Tilleuls', 'Dr A. K.', 'Lebrun Mobile', 'Mobile Express', 'Troc Multimédia', 'Maison Ferrand', 'Café Rivoli']
PRIO = ['Synthèse', 'Fiche', 'Pièces', 'Banque', 'Écritures', 'Comptes', 'Contrôles']
def page_du_dossier_pour(compte_p, d):
    """Page sans fenêtre du même compte pour le dossier d (entrée de menu, règle 7) : Synthèse d'abord."""
    best = None
    for t in PRIO:
        for c in ONGLETS[t]:
            if P[c]['a_fenetre']:
                continue
            if dossier(P[c]) == d and meme_compte(P[c]['compte'], compte_p):
                return c, t
    for n, q in P.items():       # autres pages du même compte (R16.x hors fenêtre), ex. recettes et dépenses, comptes, éditions
        if q['sp'] == 'cab' and not q['a_fenetre'] and dossier(q) == d and meme_compte(q['compte'], compte_p) and not n.startswith('Q16'):
            return n, 'autre'
    return None, None

MENU_SOC = {
 'JMmorel': {'tenue de l’exercice': ('11:N11.1-tenue-par-mon-cabinet', "tenue de l'exercice de la société (tenue par le cabinet), partie 11"),
             'lettrage': ('11:N11.6-lettrage', 'lettrage de la société, partie 11'),
             'contrôles': ('17:N17.9-controles-de-la-comptabilite-proprietaire', 'contrôles de la comptabilité du propriétaire, partie 17'),
             'clôture de l’exercice': ('11:N11.9-travaux-d-inventaire', "clôture : travaux d'inventaire, partie 11")},
 'SH': {'tenue de l’exercice': ('11:N11.1-tenue-dans-piliqi', "tenue de l'exercice de la société, partie 11"),
        'écritures': ('11:N11.2-ecritures', 'liste des écritures de la société, partie 11'),
        'grand livre': ('11:N11.4-grand-livre', 'grand livre de la société, partie 11'),
        'balance': ('11:N11.5-balance', 'balance de la société, partie 11'),
        'immobilisations': ('11:N11.8-immobilisations', 'immobilisations de la société, partie 11'),
        'fichier des écritures': ('11:N11.12-fec-exercice-en-cours', 'fichier des écritures (FEC), partie 11')},
}

# ------------------------------------------------------------------ boucle sur les éléments à décider
for p in inv['pages']:
    n = p['page']
    pers = personne(p)
    for e in p['elements']:
        if e['decision']['etat'] != 'a_decider':
            continue
        lab = nl(e['libelle'])
        cle = e['cle']
        z = e['zone']
        # ---------------- MENU
        if z == 'menu':
            if p['sp'] == 'cab':
                if lab.startswith('ca cabinet'):
                    if copie(n, e, 'Accueil', 'menu', "carte du cabinet : l'accueil du cabinet pour ce compte (comme l'entrée « Accueil »), partie 13"): continue
                if lab.startswith('règles fiscales'):
                    if copie(n, e, 'Veille et mises à jour', 'menu', "pied du menu : « Veille et mises à jour » du cabinet (comme l'entrée du menu), partie 3"): continue
                if lab == 'portefeuille':
                    adess(n, e, 'Portefeuille du cabinet (entrée de menu)', "aucune page d'aucune partie ne montre l'écran « Portefeuille » du cabinet")
                    continue
                if lab == 'nouveau dossier':
                    hors(n, e, '13:R13.3-nouveau-dossier', 'création d’un dossier du cabinet : écran dessiné en partie 13 pour le même compte (propriétaire)')
                    continue
                if lab == 'journal des dossiers':
                    if pers == 'PR':
                        page_(n, e, 'R16.7-journal-des-dossiers-membre', 'même compte (membre PR) : journal des dossiers')
                    elif pers == 'CD':
                        page_(n, e, 'R16.7-journal-des-dossiers-proprietaire', 'même compte (propriétaire) : journal des dossiers')
                    else:
                        adess(n, e, 'Journal des dossiers vu par %s' % p['compte'].split(' Membre')[0], "journal dessiné pour un autre compte seulement (règle 7 : entrée de menu = même compte)")
                    continue
                m = re.match(r'\d{4} (.+)', norm(e['libelle']))
                if m:
                    d = m.group(1)
                    c, t = page_du_dossier_pour(p['compte'], d)
                    if c:
                        page_(n, e, c, "dossier %s : sa page pour ce compte (%s ; les autres onglets de ce dossier ne sont pas dessinés pour lui)" % (d, t))
                    elif page_ailleurs(p['compte'], d)[0]:
                        k, ti = page_ailleurs(p['compte'], d)
                        hors(n, e, k, "dossier %s : son écran pour ce compte est dessiné dans une autre partie (« %s »), la synthèse n'existe pas pour lui" % (d, ti))
                    else:
                        adess(n, e, 'Dossier %s vu par %s' % (d, re.sub(r' (Membre|Propriétaire) du cabinet', '', p['compte'])),
                              "règle 7 : le dossier %s n'est dessiné pour aucune page de ce compte (autres comptes seulement)" % d)
                    continue
            else:
                if pers in MENU_SOC and lab in MENU_SOC[pers]:
                    cb, r = MENU_SOC[pers][lab]
                    hors(n, e, cb, 'entrée de menu : ' + r)
                    continue
                if pers == 'SH' and lab == 'lettrage':
                    page_(n, e, 'F16.23-lettrage-partiel', 'même compte (SH) : lettrage de la société')
                    continue
                if pers == 'SH' and lab == 'clôture de l’exercice':
                    page_(n, e, 'F16.17-cloture-compte-4711-et-etats', 'même compte (SH) : clôture de l’exercice')
                    continue
                if pers == 'JP':
                    if lab.startswith('tr troc'):
                        if copie(n, e, 'Bonjour', 'menu', 'carte de la société : le « Bonjour » de l’expert-comptable déclaré, partie 14'): continue
                    if lab == 'comptabilité':
                        hors(n, e, '14:E14.4-comptabilite-lecture-seule', 'comptabilité en lecture seule de l’expert-comptable déclaré, partie 14 (même compte)')
                        continue
                    if lab == 'justificatifs':
                        adess(n, e, 'Justificatifs (entrée de menu de l’expert-comptable déclaré)', 'aucune page ne montre cet écran')
                        continue
            continue
        # ---------------- CONTENU / FENÊTRE
        t = cle.split('|')[1]
        # onglets du dossier
        if z == 'contenu' and t in ('synthèse', 'fiche', 'pièces', 'banque', 'écritures', 'comptes', 'contrôles'):
            onglet = {'synthèse': 'Synthèse', 'fiche': 'Fiche', 'pièces': 'Pièces', 'banque': 'Banque', 'écritures': 'Écritures', 'comptes': 'Comptes', 'contrôles': 'Contrôles'}[t]
            c, ap, r = resoudre_onglet(p, onglet)
            if c:
                page_(n, e, c, r, ap)
                continue
        if z == 'contenu' and t in SOUS_ONGLETS:
            c = SOUS_ONGLETS[t]
            ap = not (dossier(P[c]) == dossier(p))
            page_(n, e, c, 'sous-onglet « %s » des comptes du dossier : même dossier (Atelier Morel), compte de la collaboratrice' % e['libelle'], ap)
            continue
        if t == 'dossiers':
            if copie(n, e, 'Dossiers', 'menu', 'fil d’Ariane « Dossiers » : même écran que l’entrée « Dossiers » du menu (partie 13)'): continue
            hors(n, e, '13:R13.3-dossiers-proprietaire' if pers == 'CD' else '13:R13.3-dossiers-membre', 'liste des dossiers du cabinet, partie 13')
            continue
        if t == 'tout voir':
            if copie(n, e, 'Échéancier', 'menu', 'toutes les échéances : « Échéancier » du cabinet pour ce compte, partie 17'): continue
        if t == 'voir tous les contrôles':
            if copie(n, e, 'Contrôles', 'contenu', 'tous les contrôles : onglet « Contrôles » du dossier, partie 17'): continue
            page_(n, e, 'F16.17-controles-ecart-du-rapprochement', 'tous les contrôles : l’écran « Contrôles » du dossier (même compte IB, autre dossier : Lebrun Mobile)', True); continue
        if t == 'ventes et achats':
            if copie(n, e, 'Ventes et achats', 'contenu', "lien vers « Ventes et achats » : même écran que l'onglet / l'entrée « Ventes et achats » de cette page, partie 14") or \
               copie(n, e, 'Ventes et achats', 'menu', "lien vers « Ventes et achats » : même écran que l'entrée du menu, partie 14"):
                continue
        # ---- liens de la demande de lien
        if t == 'accepter':
            hors(n, e, '13:R13.3-dossier-equipe-proposee', "accepter la demande de lien du Dr A. K. : le dossier avec l'équipe proposée, partie 13 (même compte, propriétaire)"); continue
        if t == 'refuser':
            adess(n, e, 'Demande de lien du Dr A. K. refusée', 'aucune page ne montre le dossier après refus de la demande'); continue
        if t == 'mettre fin au lien':
            hors(n, e, '13:R13.3-mettre-fin-au-lien', 'fenêtre « Mettre fin au lien » du dossier, partie 13'); continue
        # ---- pièces
        if t == 'poser une question':
            hors(n, e, '15:N15.2-nouvelle-demande', 'question au client : « Nouvelle demande au client », partie 15'); continue
        if t == 'demander au client':
            hors(n, e, '15:N15.2-nouvelle-demande', 'demande de pièce au client : « Nouvelle demande au client », partie 15'); continue
        if t == 'proposer le partage':
            hors(n, e, '15:N15.2-nouvelle-demande', 'proposer au client de partager sa banque : demande au client, partie 15'); continue
        if t == 'rapprocher aussi l’opération bancaire':
            page_(n, e, 'R16.4-banque-tenue-par-mon-cabinet', "rapprochement avec l'opération bancaire : la banque du dossier (même dossier, compte de la collaboratrice)", ap=(dossier(p) != 'Atelier Morel')); continue
        if t == 'rejeter':
            adess(n, e, 'Pièce rejetée avec son motif (onglet « Rejetées »)', 'aucune page ne montre le rejet d’une pièce'); continue
        if t == 'joindre à une écriture':
            adess(n, e, 'Choix de l’écriture à laquelle joindre la pièce', 'aucune page ne montre ce choix'); continue
        if t == 'joindre à une opération bancaire':
            adess(n, e, 'Choix de l’opération bancaire à laquelle joindre la pièce', 'aucune page ne montre ce choix'); continue
        if t == 'classer sans écriture':
            adess(n, e, 'Pièce classée sans écriture (motif demandé)', 'aucune page ne montre ce classement'); continue
        if t == 'importer en charge':
            adess(n, e, 'Frais importés en charge depuis une pièce (côté cabinet)', 'dessiné seulement côté société (partie 9) : un lien de contenu ne passe pas du cabinet à la société'); continue
        if t == 'valider l’écriture':
            page_(n, e, 'N16.6-fiche-ecriture-validee', "écriture validée : sa fiche « validée et lettrée » (même dossier, autre écriture)", True); continue
        if t == 'valider les propositions prêtes':
            adess(n, e, 'Liste après validation en lot des propositions prêtes', 'aucune page ne montre la liste une fois les propositions validées'); continue
        if t == 'ouvrir ma comptabilité':
            hors(n, e, '11:N11.1-tenue-dans-piliqi' if n == 'E16.1-comptabilite-tenue-dans-piliqi' else '11:N11.1-tenue-hors-de-piliqi',
                 "tenue de l'exercice de la société, partie 11 (même rôle de propriétaire)"); continue
        if t == 'télécharger le fec':
            hors(n, e, '11:N11.12-fec-tenue-par-mon-cabinet', 'FEC remis par le cabinet : écran du fichier des écritures, partie 11'); continue
        if t == 'ouvrir la pièce':
            page_(n, e, 'R16.3-pieces-tenue-par-mon-cabinet', 'pièce déposée par le client : les pièces du dossier (même dossier et compte), autre pièce', True); continue
        if t == 'voir la pièce':
            page_(n, e, 'R16.3-pieces-tenue-par-mon-cabinet', 'pièce reçue à comptabiliser : les pièces du dossier (même compte et dossier), autre pièce', True); continue
        # ---- banque
        if t == 'valider' and z == 'contenu':
            adess(n, e, 'Banque après validation d’une proposition d’affectation (ligne passée en « Affectées »)', 'aucune page ne montre la liste après la validation'); continue
        if t == 'affecter' and z == 'contenu':
            if p['sp'] == 'soc':
                page_(n, e, 'F16.12-affecter-mettre-en-attente', 'même écran (SH) : la fenêtre « Affecter une opération »'); continue
            adess(n, e, 'Fenêtre « Affecter une opération » côté cabinet', 'dessinée seulement côté société (F16.12) : un lien de contenu ne passe pas du cabinet à la société'); continue
        if t == 'classer':
            adess(n, e, 'Opération classée en attente (compte 4711) côté cabinet', 'aucune page ne montre ce classement côté cabinet'); continue
        if t == 'arrêter l’état au':
            page_(n, e, 'F16.17-banque-etat-de-rapprochement', 'état de rapprochement arrêté : la page « état de rapprochement » (autre dossier : Lebrun Mobile)', dossier(p) != 'Lebrun Mobile'); continue
        if t == 'importer un relevé':
            if p['sp'] == 'soc':
                hors(n, e, '10:N10.5-importer-un-releve', 'import d’un relevé de la société : écran dessiné en partie 10 (même compte SH)'); continue
            page_(n, e, 'N16.4-importer-un-releve', 'import d’un relevé : fenêtre « Importer un relevé » du dossier Hôtel des Tilleuls', dossier(p) != 'Hôtel des Tilleuls'); continue
        if t == 'importer le relevé':
            page_(n, e, 'N16.4-releves-et-continuite', 'relevé importé : la liste des relevés et la continuité (même compte, même dossier)'); continue
        if t == 'télécharger' and p['sp'] == 'soc':
            hors(n, e, '10:N10.5-banque-comptes-et-operations', 'téléchargement des relevés de la société : écran de la banque, partie 10'); continue
        if t == 'contre-passer l’affectation':
            hors(n, e, '11:N11.7-contre-passer-l-affectation', 'contre-passer une affectation : écran dessiné en partie 11 (même compte SH)'); continue
        if cle == 'fenetre|affecter|':
            hors(n, e, '11:N11.7-banque-operations-a-affecter', "opération affectée : la banque de la société (partie 11, même compte SH)"); continue
        if cle == 'fenetre|mettre en attente|':
            hors(n, e, '11:N11.7-affecter-a-classer', "opération mise en attente : « sans document, à classer », partie 11 (même compte SH)"); continue
        if t == 'voir la banque':
            hors(n, e, '11:N11.7-banque-operations-a-affecter', 'la banque de la société (partie 11, même compte SH)'); continue
        if re.match(r'ach-', t):
            hors(n, e, '05:E5.6-fiche-achat', "facture d'achat : sa fiche, partie 5 (autre compte de la société d'exemple)"); continue
        if re.match(r'av-', t):
            hors(n, e, '06:E6.4-fiche-avoir-rembourser', 'avoir à rembourser : sa fiche, partie 6'); continue
        if re.match(r'chg-', t):
            hors(n, e, '09:E9.7-charges-a-valider-d-une-facture-recue', 'charge : écran des charges, partie 9 (même compte SH)'); continue
        if re.match(r'rel-bq', t) or re.match(r'vir-', t):
            hors(n, e, '10:N10.5-banque-comptes-et-operations', 'relevé / virement : la banque de la société, partie 10 (même compte SH)'); continue
        # ---- écritures
        if t == 'nouvelle écriture':
            page_(n, e, 'N16.2-saisie-ecriture-prete', 'nouvelle écriture : la fenêtre « Saisir une écriture » du dossier (état « prête à valider », seul état sans erreur)', n != 'N16.2-saisie-ecriture-prete'); continue
        if t == 'saisir une écriture' or t == 'saisir au brouillard':
            if p['sp'] == 'soc':
                page_(n, e, 'F16.8-saisie-desequilibree', 'même écran (SH) : la fenêtre « Saisir une écriture »'); continue
            page_(n, e, 'N16.2-saisie-ecriture-prete', 'saisie d’une écriture : la fenêtre « Saisir une écriture » du dossier', True); continue
        if t == 'figer novembre':
            if p['sp'] == 'soc':
                hors(n, e, '11:N11.2-figer-un-mois', 'fenêtre « Figer novembre » : écran dessiné en partie 11 (même compte SH)'); continue
            adess(n, e, 'Fenêtre « Figer novembre » du dossier (côté cabinet)', 'dessinée seulement côté société (partie 11) : un lien de contenu ne passe pas du cabinet à la société'); continue
        if t == 'afficher de plus':
            affich(n, e, 'pagination de la liste : n’affiche que les lignes suivantes'); continue
        if t == 'page suivante':
            affich(n, e, 'pagination du journal : page suivante de la même liste'); continue
        if t in ('à traiter ·', 'classées ·', 'toutes ·'):
            affich(n, e, 'filtre de la liste des pièces : ne change que l’affichage'); continue
        if t in ('produire le fec de', 'produire le fec'):
            hors(n, e, '13:N13.4-comptabilite-double-authentification', 'produire le FEC : code de double authentification, partie 13 (même compte PR)'); continue
        if t == 'extourner':
            page_(n, e, 'R16.5-ecritures-validees-et-extourne', 'écriture extournée : la liste « validées et extournées » (même dossier)', n != 'R16.5-ecritures-validees-et-extourne'); continue
        if t == 'saisir la correction':
            page_(n, e, 'N16.2-saisie-ecriture-prete', 'correction d’une écriture extournée : la fenêtre « Saisir une écriture »', True); continue
        if t == 'télécharger le livre-journal':
            if p['sp'] == 'soc':
                hors(n, e, '11:N11.4-grand-livre-telecharger', 'téléchargement : fenêtre « Télécharger » des journaux de la société, partie 11 (même compte SH)'); continue
            page_(n, e, 'N16.5-edition-livre-journal', 'téléchargement du livre-journal : la fenêtre d’édition de novembre (même dossier)', n.startswith('F16.16-comptabilite-sans') or True); continue
        if t == 'exporter les écritures de gestion':
            adess(n, e, 'Export des écritures de gestion (fichier téléchargé)', 'un fichier téléchargé n’est dessiné par aucune page'); continue
        # ---- lettrage, comptes
        if t == 'lettrer':
            if p['sp'] == 'soc':
                hors(n, e, '11:N11.6-lettrage-tout-lettre', 'lettrage fait : « tout est lettré », partie 11 (même compte SH)'); continue
            page_(n, e, 'N16.3-lettrage-total', 'lettrage fait : « lettrage total » (même compte, même dossier)', n == 'R16.6-comptes-fournisseurs'); continue
        if t == 'proposer':
            if p['sp'] == 'soc':
                hors(n, e, '11:N11.6-lettrage', 'propositions de lettrage de la société, partie 11 (même compte SH)'); continue
            page_(n, e, 'N16.3-lettrage-total', 'propositions de lettrage : état « lettrage total » (même compte, même dossier)'); continue
        if t == 'délettrer':
            page_(n, e, 'N16.3-lettrage-partiel', 'groupe délettré : les lignes redeviennent « non lettrées » (même compte, même dossier)', True); continue
        if t == 'demander à la société de relancer':
            page_(n, e, 'N16.3-balance-agee-et-relance', 'fenêtre « Demander à la société de relancer » (même compte, même dossier)'); continue
        if cle == 'fenetre|envoyer la question à la société|':
            hors(n, e, '15:R15.1-echanges-du-dossier', 'question envoyée : les échanges du dossier, partie 15 (autre compte du cabinet)'); continue
        # ---- éditions
        # ---- plan standard
        if t in ('désigner un autre compte', 'désigner un compte'):
            adess(n, e, 'Fenêtre « Désigner un compte » du plan standard', 'aucune page ne montre cette fenêtre'); continue
        if t == 'ajouter une subdivision':
            adess(n, e, 'Fenêtre « Ajouter une subdivision » du plan standard', 'aucune page ne montre cette fenêtre'); continue

# ------------------------------------------------------------------ 2e passe : par contexte (ctx.json)
CTX = {(c[1], c[2]): c[4] for c in json.load(open(B + 'outils/ctx.json'))}
SOUS_FENETRE = {   # page sous la fenêtre (règle 4) ou état le plus proche
 'F16.8-saisie-desequilibree': ('hors', '11:N11.2-ecritures', "la liste des écritures de la société sous la fenêtre (partie 11, même compte SH)"),
 'F16.8-saisie-piece-a-indiquer': ('hors', '11:N11.2-ecritures', "la liste des écritures de la société sous la fenêtre (partie 11, même compte SH)"),
 'F16.8-saisie-mois-fige': ('hors', '11:N11.2-ecritures', "la liste des écritures de la société sous la fenêtre (partie 11, même compte SH)"),
 'F16.12-affecter-mettre-en-attente': ('hors', '11:N11.7-banque-operations-a-affecter', "la banque de la société sous la fenêtre (partie 11, même compte SH)"),
 'N16.2-saisie-ecriture-desequilibree': ('page', 'R16.5-ecritures-brouillards', "la liste des écritures du dossier sous la fenêtre (dessinée pour le compte PR : état le plus proche)"),
 'N16.2-saisie-ecriture-sans-piece': ('page', 'R16.5-ecritures-brouillards', "la liste des écritures du dossier sous la fenêtre (dessinée pour le compte PR : état le plus proche)"),
 'N16.2-saisie-ecriture-mois-fige': ('page', 'R16.5-ecritures-brouillards', "la liste des écritures du dossier sous la fenêtre (dessinée pour le compte PR : état le plus proche)"),
 'N16.2-saisie-ecriture-prete': ('page', 'R16.5-ecritures-brouillards', "la liste des écritures du dossier sous la fenêtre (dessinée pour le compte PR : état le plus proche)"),
 'N16.3-balance-agee-et-relance': ('page', 'R16.6-comptes-clients', "la balance âgée des clients sous la fenêtre"),
 'N16.4-importer-un-releve': ('page', 'R16.4-banque-non-partagee', "la banque non partagée sous la fenêtre"),
 'N16.4-importer-un-releve-deja-importe': ('page', 'R16.4-banque-non-partagee', "la banque non partagée sous la fenêtre"),
 'N16.5-edition-livre-journal': ('page', 'N16.5-editions-du-dossier', "les éditions du dossier sous la fenêtre"),
}
EDITIONS = {'livre-journal': 'N16.5-edition-livre-journal'}

for p in inv['pages']:
    n = p['page']
    for e in p['elements']:
        if e['decision']['etat'] != 'a_decider' or (n, e['i']) in D:
            continue
        lab = e['cle'].split('|')[1]; cle = e['cle']; z = e['zone']; ctx = CTX.get((n, e['i']), '')
        cl = ctx.lower()
        if z == 'fenetre' and lab in ('fermer', 'annuler'):
            k, c, r = SOUS_FENETRE[n]
            if k == 'hors':
                hors(n, e, c, '« %s » : %s' % (e['libelle'], r))
            else:
                page_(n, e, c, '« %s » : %s' % (e['libelle'], r), ap=(c == 'R16.5-ecritures-brouillards'))
            continue
        if cle == 'fenetre|enregistrer au brouillard|':
            if p['sp'] == 'soc':
                hors(n, e, '11:N11.2-brouillards-a-valider', 'écriture enregistrée au brouillard : « brouillards à valider », partie 11 (même compte SH)')
            else:
                page_(n, e, 'N16.6-fiche-ecriture-brouillard', 'écriture enregistrée au brouillard : sa fiche « brouillard et historique » (autre compte du cabinet, même dossier)', True)
            continue
        if cle == 'fenetre|valider|':
            if p['sp'] == 'soc':
                hors(n, e, '11:N11.2-ecritures', 'écriture validée : la liste des écritures de la société, partie 11 (même compte SH)')
            else:
                page_(n, e, 'N16.6-fiche-ecriture-validee', 'écriture validée : sa fiche « validée et lettrée » (même dossier et compte, autre écriture)', True)
            continue
        if cle == 'fenetre|tableur|' or cle == 'fenetre|télécharger le pdf|':
            adess(n, e, 'Fichier %s du livre-journal de novembre (téléchargement)' % ('tableur' if 'tableur' in cle else 'PDF'), 'un fichier téléchargé n’est dessiné par aucune page')
            continue
        if lab in ('pdf', 'tableur'):
            if ctx.startswith('Livre-journal'):
                page_(n, e, 'N16.5-edition-livre-journal', "édition du livre-journal : sa fenêtre (aperçu, choix PDF ou tableur)")
            else:
                nom = re.match(r'([^A-Z]*[A-ZÉ][^ ]*( âgée| mensuel)?)', ctx).group(1) if ctx else 'édition'
                nom = ctx.split(' ')[0] + (' ' + ctx.split(' ')[1] if ctx.split(' ')[0] in ('Centralisateur', 'Grand', 'Balance') and len(ctx.split(' ')) > 1 and ctx.split(' ')[1] in ('mensuel', 'livre', 'âgée') else '')
                adess(n, e, 'Fenêtre d’édition « %s » (même modèle que celle du livre-journal)' % nom, 'seule l’édition du livre-journal a sa fenêtre dessinée')
            continue
        if lab == 'ouvrir':
            if n.startswith('R16.4-banque') or n == 'N16.4-releves-et-continuite':
                page_(n, e, 'F16.17-banque-etat-de-rapprochement', 'état de rapprochement arrêté : la page « état de rapprochement » (autre dossier : Lebrun Mobile)', True)
                continue
            who = P[n]['compte']
            if 'lettre de mission' in cl:
                hors(n, e, '17:R17.4-mission-signataire-lettre-a-signer' if who.startswith('CD') else '17:R17.4-mission-chef-de-mission', 'lettre de mission : onglet « Mission » du dossier, partie 17')
            elif 'propositions d’écriture' in cl:
                page_(n, e, 'R16.3-pieces-tenue-par-mon-cabinet', 'propositions d’écriture validées : les pièces du dossier Atelier Morel', True)
            elif 'opérations bancaires' in cl:
                page_(n, e, 'R16.4-banque-tenue-par-mon-cabinet', 'opérations bancaires affectées : la banque du dossier Atelier Morel', True)
            elif 'clôture de caisse' in cl or 'clôtures de caisse' in cl or 'écritures de novembre' in cl or 'figé le mois' in cl:
                page_(n, e, 'R16.5-ecritures-validees-et-extourne', 'écritures validées / mois figé : les écritures du dossier Atelier Morel', True)
            elif 'dsn' in cl:
                hors(n, e, '18:R18.2-paie-et-dsn-dsn-a-deposer', 'DSN de novembre préparée : « Paie et DSN » du dossier, partie 18')
            elif 'ouvert le dossier' in cl:
                hors(n, e, '13:R13.3-inviter-sur-piliqi', 'invitation à relier l’espace PILIQI : « Inviter sur PILIQI », partie 13')
            elif 'question' in cl:
                hors(n, e, '15:R15.1-echanges-du-dossier', 'question au client : les échanges du dossier, partie 15')
            elif 'lettré le compte' in cl:
                page_(n, e, 'N16.3-lettrage-total', 'lettrage total du compte 411000 : l’écran de lettrage (même dossier)', True)
            elif 'télétransmis la tva' in cl:
                hors(n, e, '17:R17.1-tva-teletransmise', 'TVA télétransmise : onglet « TVA » du dossier, partie 17')
            elif 'mis fin au lien' in cl:
                page_(n, e, 'R16.1-synthese-lien-termine', 'lien terminé (Café Rivoli) : la synthèse « lien terminé », même compte')
            elif 'remis le fec' in cl:
                hors(n, e, '13:N13.4-comptabilite-remise-du-fec', 'FEC remis à la société : « Remise du FEC », partie 13')
            else:
                raise SystemExit('ouvrir non traité : %s %s %s' % (n, e['i'], cl))
            continue
        if lab == 'corriger':
            if 'pièces reçues' in cl:
                page_(n, e, 'R16.3-pieces-tenue-par-mon-cabinet', 'pièces reçues non comptabilisées : les pièces du dossier (autre dossier : Atelier Morel)', True)
            elif 'rapprochement' in cl:
                page_(n, e, 'F16.17-banque-etat-de-rapprochement', 'rapprochement bancaire : l’état de rapprochement du même dossier (Lebrun Mobile)')
            else:
                hors(n, e, '12:E12.1-fiche-rachat', 'rachat du livre de police : fiche du rachat, partie 12')
            continue

# ------------------------------------------------------------------ restes
reste = [(n, e['i'], e['libelle'], e['cle']) for p in inv['pages'] for e in p['elements'] if e['decision']['etat'] == 'a_decider' and (p['page'], e['i']) not in D for n in [p['page']]]
print('non traités :', len(reste))
cles = collections.Counter(r[3] for r in reste)
for c, k in cles.most_common(): print(' ', k, c)

# ------------------------------------------------------------------ corrections des onglets posés mécaniquement vers un autre dossier
TABS = {'synthèse': 'Synthèse', 'fiche': 'Fiche', 'pièces': 'Pièces', 'banque': 'Banque', 'écritures': 'Écritures', 'comptes': 'Comptes', 'contrôles': 'Contrôles'}
corriges = []
for p in inv['pages']:
    if p['sp'] != 'cab' or not dossier(p):
        continue
    for e in p['elements']:
        dd = e['decision']
        if e['zone'] != 'contenu' or dd['etat'] != 'decide' or dd.get('action') != 'page' or e['cle'].split('|')[1] not in TABS:
            continue
        cible = dd['cible']
        if cible == p['page'] or dossier(P[cible]) == dossier(p):
            continue
        c, ap, r = resoudre_onglet(p, TABS[e['cle'].split('|')[1]])
        if c and c != cible and dossier(P[c]) == dossier(p):
            D[(p['page'], e['i'])] = dict(decision='page', raison='correction du lien posé par la règle 2 (autre dossier : %s) : %s' % (dossier(P[cible]), r), cible=c, **({'au_plus_proche': True} if ap else {}))
            corriges.append((p['page'], e['libelle'], cible, c))
print('onglets corrigés :', len(corriges))
for x in corriges: print('  ', x)

# ------------------------------------------------------------------ écriture : règles par clé quand tout est identique, sinon éléments
par_cle = collections.defaultdict(list)
for p in inv['pages']:
    for e in p['elements']:
        if (p['page'], e['i']) in D:
            par_cle[e['cle']].append((p['page'], e['i'], e['libelle']))
regles, elements = [], []
nb_a_decider = sum(1 for p in inv['pages'] for e in p['elements'] if e['decision']['etat'] == 'a_decider')
for cle, lst in par_cle.items():
    tous = sum(1 for p in inv['pages'] for e in p['elements'] if e['cle'] == cle and e['decision']['etat'] == 'a_decider')
    sig = {json.dumps(D[(a, b)], sort_keys=True, ensure_ascii=False) for a, b, _ in lst}
    if len(sig) == 1 and len(lst) == tous and len(lst) > 1:
        d = dict(D[(lst[0][0], lst[0][1])]); d['cle'] = cle
        regles.append(d)
    else:
        for a, b, l in lst:
            d = dict(D[(a, b)]); d.update(page=a, index=b, libelle=l)
            elements.append(d)
out = {'partie': '16', 'commencer': 'R16.1-synthese-tenue-par-mon-cabinet', 'regles': regles, 'elements': elements}
json.dump(out, open(B + 'decisions.json', 'w'), ensure_ascii=False, indent=1)
print('regles', len(regles), 'elements', len(elements), 'decides', len(D), '/', nb_a_decider)
