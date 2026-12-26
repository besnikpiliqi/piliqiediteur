"""Écrit parties/17/decisions.json à partir de inventaire.json (python3 -I generer.py).
Chaque décision porte sa raison ; les décisions identiques d'une clé sont regroupées en règle."""
import json
import re
import sys
from collections import OrderedDict, defaultdict

sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur')
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/17/outils')
from commun import norm, meme_compte, famille_du_compte, cle_label, autre_exemple  # noqa: E402
import ctx  # noqa: E402

P17 = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/'
inv = json.load(open(P17 + '17/inventaire.json'))
glob = json.load(open(P17 + '_global.json'))
PAGES = {p['page']: p for p in inv['pages']}
ORDER = [p['page'] for p in inv['pages']]

# ------------------------------------------------------------------ outils
def dossier_de(p):
    ma = p['menu_actif'][0] if p['menu_actif'] else ''
    return ma if ma[:1].isdigit() else None


def tab_actif(p):
    TABS = {'dossiers', 'synthèse', 'fiche', 'pièces', 'ventes et achats', 'charges', 'banque', 'écritures', 'comptes', 'tva',
            'contrôles', 'conseil et is', 'mission', 'échanges', 'déclaration 2035', 'recettes et dépenses', 'juridique'}
    for e in p['elements']:
        if e['zone'] == 'contenu' and norm(e['libelle']).lower() in TABS and e['decision'].get('action') == 'affichage' \
                and 'courant' in e['decision'].get('motif', ''):
            return norm(e['libelle']).lower()
    return None


for n, p in PAGES.items():
    p['_dos'] = dossier_de(p)
    p['_tab'] = tab_actif(p) if p['_dos'] else None

COPIES = ('18:', '22:', '26b:', '20b:', '20:', '21:')


def code_dossier(lab):
    m = re.match(r'(\d{4})', lab or '')
    return m.group(1) if m else None


def own_pages(compte, label_key, fen=False):
    res = []
    for n in ORDER:
        p = PAGES[n]
        if not meme_compte(p['compte'], compte):
            continue
        if any(cle_label(m) == label_key for m in p['menu_actif']):
            if p['a_fenetre'] and not fen:
                continue
            res.append(n)
    return res


PENALITE = re.compile(r'avant votre lien|sans accès|sans-acces|refus|retir|vide|suspendu|terminé|termine|non vérifi|non-verifi|introuvable|consultation|sans signataire', re.I)


def hors_candidats(compte, label_key, meme=True, role=True):
    """Pages d'autres parties, sans fenêtre, dont l'entrée active est label_key."""
    res = []
    for k, w in glob.items():
        if w['partie'] == '17' or w['a_fenetre']:
            continue
        if not any(cle_label(m) == label_key for m in w['menu_actif']):
            continue
        if meme:
            if not meme_compte(w['compte'], compte):
                continue
        else:
            if famille_du_compte(w['compte']) != famille_du_compte(compte):
                continue
        res.append(k)

    def cle(k):
        w = glob[k]
        t = w['titre'].lower()
        return (k.startswith(COPIES), 1 if PENALITE.search(t) or PENALITE.search(k) else 0, 0 if 'synthèse' in t else 1,
                0 if 'correction' not in t else 1)
    res.sort(key=cle)
    return res


DEFAUT_DOSSIER = {  # (compte, dossier) -> page d'arrivée du dossier pour ce compte
    ('PR', '0427'): 'R17.1-tva-a-preparer',
    ('PR', '0633'): 'R17.1-tva-lien-partiel',
    ('PR', '0702'): 'R17.1-tva-sans-signataire',
    ('PR', '0388'): 'R17.3-declaration-2035-a-preparer',
    ('PR', '0512'): 'R17.1-tva-societe-suspendue',
    ('PR', '0731'): 'R17.1-tva-lien-termine',
    ('CD', '0427'): 'R17.1-tva-sans-chef-de-mission',
    ('CD', '0388'): 'F17.20-R16.1-synthese-client-non-lie',
    ('CD', '0655'): 'R17.1-tva-trimestrielle-marge-et-ventes-dans-l-union',
    ('CD', '0719'): 'R17.1-tva-dossier-non-lie',
    ('CD', '0641'): 'R17.4-mission-lettre-non-signee',
    ('CD', '0512'): 'N17.1-cloture-societe-suspendue',
    ('CD', '0731'): 'N17.1-cloture-lien-termine',
    ('IB', '0427'): 'R17.1-tva-collaboratrice-prepare-sans-valider',
    ('IB', '0633'): 'F17.12-R14.2-charges-collaboratrice',
    ('SV', '0427'): 'R17.2-controles-assistante-lecture',
}
SURCHARGE_SOCIETE = {
    'charges': '10:E10.1-charges-entete-et-tva-du-mois',
    'paramètres fiscaux': '03:N3.7-historique-des-reglages-fiscaux',
    'tva': '03:F3.15-tva-de-la-societe-echeance-vers-le',
    'vue d’ensemble': {'admin': '15:F15.7-088-administrateur', 'prop': '15:E15.1-088-vue-d-ensemble'},
}
DEFAUT_MENU = {  # (compte, libellé de menu) -> page d'arrivée
    ('PR', 'échéancier'): 'R17.5-echeancier-chef-de-mission',
    ('JM Morel', 'déclarations'): 'E17.1-declarations-en-attente-de-votre-accord',
    ('JM Morel', 'mission et honoraires'): 'E17.2-mission-et-honoraires-mandat-temps-passe-et-ordre',
    ('JM Morel', 'tva'): 'E17.1-tva-de-la-societe-en-attente-de-votre-accord',
    ('JM Morel', 'vue d’ensemble'): 'F17.22-E15.1-088-vue-d-ensemble',
    ('JP', 'charges'): 'F17.12-E14.1-charges-expert-comptable',
    ('SV', 'échéancier'): 'R17.5-echeancier-gestionnaire-de-paie',
    ('ML', 'échéancier'): 'R17.5-echeancier-juriste',
}


def court(compte):
    c = norm(compte)
    if c.startswith('JM J. Morel'):
        return 'JM Morel'
    return c.split(' ')[0]


# ------------------------------------------------------------------ décisions
D = {}   # (page, index) -> dict de décision
RAISON_MENU = {}


def set_(page, i, **kw):
    D[(page, i)] = kw


def page_(cible, raison, plus_proche=False):
    d = {'decision': 'page', 'cible': cible, 'raison': raison}
    if plus_proche:
        d['au_plus_proche'] = True
    return d


def hors_(cible, raison):
    return {'decision': 'hors', 'cible_hors': cible, 'raison': raison}


def dessiner_(ecran, raison):
    return {'decision': 'a_dessiner', 'ecran': ecran, 'raison': raison}


def aff_(raison):
    return {'decision': 'affichage', 'raison': raison}


MAUVAIS = re.compile(r'retir|non vérifi|vide|refus|erreur|introuvable|suspendu|terminé|fin du lien', re.I)


def meilleur_hors(d):
    c = [d.get('cible_hors')] + list(d.get('candidats_hors') or [])
    c = [x for x in c if x]
    for x in c:
        w = glob.get(x)
        if w and not MAUVAIS.search(w['titre']):
            return x
    return c[0] if c else None


# ---- A. menus
menu_final = {}   # (page, libellé normalisé) -> décision (pour les liens de contenu qui suivent le menu)


def decider_menu(p, e):
    compte = p['compte']
    lab = e['libelle']
    lk = cle_label(lab)
    cc = court(compte)
    # entrées fixes du menu du cabinet
    if famille_du_compte(compte) == 'cabinet' and compte.split()[0] != 'JP':
        sib = {x['libelle']: x for x in p['elements'] if x['zone'] == 'menu'}
        if lk.startswith('ca cabinet exemple siren'):
            s = sib['Accueil']['decision']
            cands = [s.get('cible_hors')] + list(s.get('candidats_hors') or [])
            tous = [k for k, w in glob.items() if w['partie'] == '13' and w['titre'].startswith('Accueil du cabinet')
                    and not re.search(r'actif|suspendu|aucun dossier|sans rôle', w['titre'])]
            bons = [x for x in tous if meme_compte(glob[x]['compte'], compte)] or \
                   [x for x in tous if ('propriétaire' if 'Propriétaire' in compte else 'chef de mission') in glob[x]['titre']]
            s = dict(s, cible_hors=(bons[0] if bons else meilleur_hors(s)))
            return hors_(s.get('cible_hors'), "la carte du cabinet ouvre son accueil : écran dessiné dans une autre partie (même cible que l'entrée « Accueil » de la page)")
        if lk.startswith('règles fiscales'):
            s = sib['Veille et mises à jour']['decision']
            return hors_(s.get('cible_hors'), "l'entrée de pied de menu ouvre « Veille et mises à jour » : écran dessiné dans une autre partie (même cible que l'entrée de la page)")
        if lk == 'portefeuille':
            return hors_(None, "« Portefeuille » : aucune page dessinée ne porte ce nom (seul « Juridique du portefeuille » existe, en partie 18) ; cible à relier à la passe sur toute la maquette")
        if lk == 'nouveau dossier':
            return hors_('13:R13.3-nouveau-dossier', "« Nouveau dossier » du cabinet : fenêtre dessinée en partie 13")
        if lk == 'assistance de piliqi':
            return hors_('25:R25.2-menu-du-cabinet-assistance-de-piliqi', "assistance du cabinet : écran dessiné en partie 25")
        if lk == 'mon temps':
            return hors_('17:N17.4-mon-temps-saisie-et-semaine', "règle 7 : « Mon temps » est dessiné dans cette partie pour Inès B. (N17.4), un autre compte du cabinet ; le lien d'une entrée de menu vers la page d'un autre compte est refusé ; cible enregistrée pour la reliure")
    if compte.split()[0] == 'JP' and lk.startswith('tr troc'):
        return hors_('14:N14.3-bonjour-expert-comptable', "la carte de la société ouvre « Bonjour » de l'expert-comptable déclaré : écran dessiné en partie 14")
    if compte.split()[0] == 'JP' and lk == 'justificatifs':
        return dessiner_('Justificatifs de la société vus par l’expert-comptable déclaré',
                         "aucune page dessinée dans la maquette ne montre cette entrée de menu")
    code = code_dossier(lab)
    if code:
        own = own_pages(compte, lk)
        pref = DEFAUT_DOSSIER.get((cc, code))
        if pref and pref in own:
            return page_(pref, "le dossier %s s'ouvre sur sa page d'arrivée pour ce compte (même compte, même dossier)" % code)
        if own:
            return page_(own[0], "page du dossier %s pour ce compte (première des états dessinés)" % code)
        h = hors_candidats(compte, lk, meme=True)
        if h:
            return hors_(h[0], "dossier %s pour ce compte : aucune page de la partie 17, écran dessiné dans une autre partie" % code)
        h = hors_candidats(compte, lk, meme=False)
        if h:
            return hors_(h[0], "dossier %s : aucune page de ce compte ; même écran dessiné dans une autre partie pour un autre compte du cabinet" % code)
        return dessiner_('Dossier %s vu par ce compte' % code, 'aucune page dessinée ne montre ce dossier')
    # entrées de menu de la société, d'un administrateur, de l'expert-comptable déclaré, échéancier du cabinet
    own = own_pages(compte, lk)
    pref = DEFAUT_MENU.get((cc, lk))
    if pref and pref in own:
        return page_(pref, "page de la partie qui montre cette entrée pour ce compte (première des états dessinés)")
    if own:
        return page_(own[0], "page de la partie qui montre cette entrée pour ce compte (première des états dessinés)")
    h = hors_candidats(compte, lk, meme=True)
    if h:
        return hors_(h[0], "règle 7 : aucune page de la partie ne montre cette entrée pour ce compte ; écran du même compte dessiné dans une autre partie")
    h = hors_candidats(compte, lk, meme=False)
    if lk in SURCHARGE_SOCIETE and famille_du_compte(compte) == 'societe':
        s = SURCHARGE_SOCIETE[lk]
        if isinstance(s, dict):
            s = s.get('admin') if 'Administrateur' in compte else s.get('prop')
        h = [s] + h
    if h:
        return hors_(h[0], "règle 7 : aucune page de la partie ne montre cette entrée pour ce compte ; même écran dessiné dans une autre partie pour un autre compte du même côté")
    autres = [n for n in ORDER if any(cle_label(m) == lk for m in PAGES[n]['menu_actif']) and not PAGES[n]['a_fenetre']
              and famille_du_compte(PAGES[n]['compte']) == famille_du_compte(compte)]
    if autres:
        pref = DEFAUT_MENU.get(('JM Morel', lk)) if famille_du_compte(compte) == 'societe' else None
        t0 = pref if pref in autres else autres[0]
        return hors_('17:' + t0, "règle 7 : le même écran est dessiné dans cette partie pour un autre compte du même côté (%s) mais le lien d'une entrée de menu vers la page d'un autre compte est refusé ; cible enregistrée pour la reliure" % t0)
    return dessiner_('Écran « %s » du menu' % e['libelle'], 'aucune page dessinée ne montre cette entrée de menu')


for n in ORDER:
    p = PAGES[n]
    for e in p['elements']:
        if e['zone'] == 'menu':
            d = e['decision']
            if d['etat'] == 'decide':
                menu_final[(n, cle_label(e['libelle']))] = {'decision': d.get('action'), 'cible': d.get('cible'), 'cible_hors': d.get('cible_hors')}
            else:
                dd = decider_menu(p, e)
                set_(n, e['i'], **dd)
                menu_final[(n, cle_label(e['libelle']))] = dd


# ---- B. onglets du dossier
def dossier_landing(p, code, libelle_ctx):
    """Résultat d'un lien de contenu vers le dossier `code`, depuis la page p : suit l'entrée de menu du dossier de la même page."""
    for x in p['elements']:
        if x['zone'] == 'menu' and code_dossier(x['libelle']) == code:
            m = menu_final.get((p['page'], cle_label(x['libelle'])))
            return m
    return None


def tab_group(compte, dos, tab):
    return [n for n in ORDER if PAGES[n]['_dos'] == dos and PAGES[n]['_tab'] == tab and meme_compte(PAGES[n]['compte'], compte)
            and not PAGES[n]['a_fenetre']]


PREF_TAB = {
    ('PR', '0427', 'tva'): 'R17.1-tva-a-preparer',
    ('PR', '0427', 'contrôles'): 'R17.2-controles',
    ('PR', '0427', 'mission'): 'R17.4-mission-chef-de-mission',
    ('PR', '0427', 'conseil et is'): 'N17.2-liasse-preparee',
    ('CD', '0427', 'contrôles'): 'N17.1-cloture-etape-1-controles-bloquants',
    ('CD', '0427', 'mission'): 'R17.4-mission-signataire-lettre-a-signer',
    ('CD', '0427', 'conseil et is'): 'N17.2-liasse-deposee-et-notee',
    ('IB', '0633', 'charges'): 'F17.12-R14.2-charges-collaboratrice',
    ('IB', '0633', 'contrôles'): 'F17.7-N13.4-comptabilite-tenue-par-le-cabinet-controles',
    ('PR', '0633', 'écritures'): 'F17.12-N13.4-comptabilite-tenue-par-le-cabinet-ecritures',
    ('PR', '0388', 'déclaration 2035'): 'R17.3-declaration-2035-a-preparer',
    ('PR', '0702', 'écritures'): 'F17.12-N13.4-comptabilite-sans-signataire',
}
# même onglet dessiné pour un autre compte ou un autre dossier (même côté) quand le compte n'a pas le sien
AUTRE_TAB = {
    ('tva', 'cabinet'): 'R17.1-tva-a-preparer',
    ('contrôles', 'cabinet'): 'R17.2-controles',
    ('mission', 'cabinet'): 'R17.4-mission-chef-de-mission',
    ('conseil et is', 'cabinet'): 'N17.2-liasse-preparee',
    ('écritures', 'cabinet'): 'F17.12-N13.4-comptabilite-tenue-par-le-cabinet-ecritures',
    ('charges', 'cabinet'): 'F17.12-R14.2-charges-collaboratrice',
    ('déclaration 2035', 'cabinet'): 'R17.3-declaration-2035-a-preparer',
}


def decider_onglet(p, tab):
    compte = p['compte']
    dos = p['_dos']
    cc = court(compte)
    code = code_dossier(dos)
    g = tab_group(compte, dos, tab)
    if g:
        pref = PREF_TAB.get((cc, code, tab))
        t = pref if pref in g else g[0]
        return page_(t, "onglet « %s » du dossier %s pour ce compte (même compte, même dossier)" % (tab.capitalize() if tab != 'conseil et is' else 'Conseil et IS', code))
    # même dossier, autre compte du même côté
    autre = [] if tab == 'écritures' else [n for n in ORDER if PAGES[n]['_dos'] == dos and PAGES[n]['_tab'] == tab and not PAGES[n]['a_fenetre']
             and autre_exemple(compte, PAGES[n]['compte']) is True]
    if autre:
        pref = AUTRE_TAB.get((tab, 'cabinet'))
        t = pref if pref in autre else autre[0]
        return page_(t, "onglet « %s » : ce compte n'a pas sa page ; même écran du même dossier pour un autre compte du cabinet (%s)" % (tab, PAGES[t]['compte'].split(' ·')[0][:40]))
    autre = [n for n in ORDER if PAGES[n]['_tab'] == tab and not PAGES[n]['a_fenetre'] and autre_exemple(compte, PAGES[n]['compte']) is not None
             and PAGES[n]['_dos']]
    # même compte avant tout, puis autre compte
    mm = [n for n in autre if meme_compte(PAGES[n]['compte'], compte)]
    if mm or autre:
        pref = AUTRE_TAB.get((tab, 'cabinet'))
        pool = mm or autre
        t = pref if pref in pool else pool[0]
        return page_(t, "onglet « %s » : même écran dessiné pour un autre dossier (%s)" % (tab, PAGES[t]['_dos'] or ''))
    return None


# ---- C. liens de contenu
def sib(p, libelle):
    for x in p['elements']:
        if x['libelle'] == libelle:
            return x
    return None


def etape(n):
    m = re.search(r'etape-(\d)', n)
    return int(m.group(1)) if m else None


ETAPES = {etape(n): n for n in ORDER if n.startswith('N17.1-cloture-etape-')}
DL = 'fichier téléchargé par ce geste : le téléchargement n\'est pas un écran'

TABKEY = {'tva': 'tva', 'contrôles': 'contrôles', 'écritures': 'écritures', 'mission': 'mission', 'conseil et is': 'conseil et is',
          'charges': 'charges', 'déclaration': 'déclaration 2035'}


def contenu(p, e):
    n = p['page']
    k = e['cle']
    lib = e['libelle']
    comp = p['compte']
    cc = court(comp)
    pre = k.split('|')[1]
    data_a = e['data_a']
    # onglets du dossier
    if k.startswith('contenu|') and pre in TABKEY and p['_dos'] and e['zone'] == 'contenu' and data_a is None:
        t = decider_onglet(p, TABKEY[pre])
        if t:
            return t
    if pre == 'dossiers' and p['_dos']:
        s = sib(p, 'Dossiers')
        for x in p['elements']:
            if x['zone'] == 'menu' and x['libelle'] == 'Dossiers':
                d = x['decision']
                return hors_(meilleur_hors(d), "fil d'Ariane « Dossiers » : liste des dossiers du cabinet, écran dessiné en partie 13 (même cible que l'entrée « Dossiers » du menu)")
    if pre == 'ouvrir le dossier':
        code = None
        for up in (2, 3, 4, 5, 6):
            txt = ctx.ctx(n, e['i'], up, 400)
            m = re.search(r'\b(0\d{3})\b', txt)
            if m:
                code = m.group(1)
                break
        for x in p['elements']:
            if x['zone'] == 'menu' and code_dossier(x['libelle']) == code:
                m = menu_final.get((n, cle_label(x['libelle'])))
                if m['decision'] == 'page':
                    return page_(m['cible'], "ouvre le dossier %s : sa page d'arrivée pour ce compte (même cible que l'entrée du menu)" % code)
                if m['decision'] == 'hors':
                    return hors_(m['cible_hors'], "ouvre le dossier %s : écran dessiné dans une autre partie (même cible que l'entrée du menu)" % code)
                if m['decision'] == 'a_dessiner':
                    return dessiner_(m['ecran'], m['raison'])
                if m['decision'] == 'affichage':
                    return aff_("dossier déjà ouvert")
        return None
    # --- TVA du cabinet (R17.1)
    if pre == 'préparer la déclaration':
        return page_('R17.1-tva-preparee', 'la déclaration préparée : état suivant de la CA3 du même dossier')
    if pre == 'voir les charges à valider':
        if n.startswith('F17.12-E14.1'):
            return page_(n, "les charges à valider sont déjà listées dans cette page : le geste y ramène")
        return page_('F17.12-R14.2-charges-collaboratrice', "onglet Charges avec les charges à valider : même écran dessiné pour un autre compte du cabinet (autre dossier)")
    if pre == 'indiquer le crédit de tva':
        return page_('F17.4-E14.2-tva-credit-a-verifier', "saisie / confirmation du crédit de TVA de départ : seul écran dessiné (expert-comptable déclaré, correction F17.4), même écran pour un autre compte du cabinet")
    if pre == 'recalculer':
        return page_(n, "le recalcul réécrit la même page avec l'estimation à jour (même état)", False)
    if pre == 'valider et envoyer au client':
        return page_('R17.1-tva-envoyee-pour-accord', "la CA3 validée part pour accord du client : état « envoyée pour accord » du même écran")
    if pre == 'répondre à la question':
        for x in p['elements']:
            if x['zone'] == 'contenu' and x['libelle'] == 'Échanges':
                d = x['decision']
                return hors_(meilleur_hors(d), "réponse à la question du client : échanges du dossier, dessinés en partie 15 (même cible que l'onglet Échanges de la page)")
    if pre == 'relancer le client':
        return dessiner_('Relance envoyée au client pour l’accord sur la CA3 (confirmation)', "aucune page dessinée ne montre le résultat d'une relance du client")
    if pre == 'télétransmettre':
        return page_('R17.1-tva-teletransmise', "la CA3 accordée est télétransmise : état « télétransmise » du même écran")
    if pre == 'reprendre la déclaration':
        return page_('R17.1-tva-a-preparer', "la déclaration rejetée se reprend : retour à la CA3 à préparer du même dossier")
    if pre in ('télécharger le compte rendu du partenaire edi', 'télécharger les deux dépôts', 'télécharger la ca', 'télécharger le pdf',
               'télécharger (pdf et tableur)', 'télécharger le livre-journal') or (pre == 'télécharger' and data_a in (None, 'chetat')):
        nom = lib.rstrip(' ')
        if pre == 'télécharger':
            nom = 'livrable du client non lié' if n.startswith('N17.3') else 'état des charges de la société'
        else:
            nom = nom[0].lower() + nom[1:]
        return dessiner_('Fichier téléchargé : %s' % nom, DL)
    # --- noter un dépôt (quatre contextes)
    if pre in ('noter le dépôt', 'noter un dépôt'):
        if n.startswith('R17.3'):
            return page_('R17.3-declaration-2035-noter-le-depot', "ouvre la fenêtre « Noter le dépôt » de la 2035 du même dossier")
        if n.startswith('N17.2'):
            return page_('N17.2-noter-le-depot-de-la-liasse', "ouvre la fenêtre « Noter le dépôt » de la liasse du même dossier")
        if n.startswith('R17.1'):
            return page_('R17.1-tva-noter-le-depot', "ouvre la fenêtre « Noter le dépôt de la CA3 » du même dossier")
        if n.startswith('N17.10'):
            if 'expert-comptable' in n:
                return page_('N17.10-noter-un-depot-fenetre-expert-comptable-declare', "ouvre la fenêtre « Noter un dépôt » du même compte")
            return page_('N17.10-noter-un-depot-fenetre-proprietaire', "ouvre la fenêtre « Noter un dépôt » du même compte")
    if k == 'fenetre|enregistrer le dépôt|':
        if n.startswith('R17.3'):
            return page_('R17.3-declaration-2035-deposee-et-notee', "le dépôt enregistré : état « déposée et notée » de la 2035 du même dossier")
        if n.startswith('N17.2'):
            return page_('N17.2-liasse-deposee-et-notee', "le dépôt enregistré : état « déposée et notée » de la liasse du même dossier")
        if 'proprietaire' in n:
            return page_('N17.10-impots-et-taxes-depot-note', "le dépôt enregistré : « Impôts et taxes » après la note du dépôt, même compte")
        return hors_('17:N17.10-impots-et-taxes-depot-note', "« Impôts et taxes · dépôt noté » est dessiné dans cette partie pour le propriétaire de la société (N17.10) ; le lien d'un compte de cabinet vers un compte de société est refusé ; cible enregistrée pour la reliure")
    if k == 'fenetre|enregistrer la note|':
        return dessiner_('TVA d’un dossier non lié après la note du dépôt de la CA3 (état « déposée et notée »)',
                         "aucune page ne montre la CA3 notée d'un dossier non lié")
    # --- contrôles
    if pre == 'relancer les contrôles':
        return page_(n, "les contrôles relancés se recalculent et réécrivent la même page (même état, date mise à jour)")
    if pre == 'ouvrir la clôture':
        return page_('N17.1-cloture-etape-1-controles-bloquants', "ouvre la clôture de l'exercice, à son étape 1 (même dossier ; page dessinée pour la signataire)")
    if pre == 'viser au niveau':
        return page_(n, "le visa posé réécrit la même page de révision (état suivant non dessiné) : au plus proche", True)
    if pre == 'ouvrir la feuille maîtresse':
        return dessiner_('Feuille maîtresse d’un cycle de révision', "aucune page dessinée ne montre la feuille maîtresse")
    if pre in ('voir la question', 'poser la question au client'):
        for x in p['elements']:
            if x['zone'] == 'contenu' and x['libelle'] == 'Échanges':
                d = x['decision']
                return hors_(meilleur_hors(d), "question du dossier posée au client : échanges dessinés en partie 15 (même cible que l'onglet Échanges)")
    if pre == 'déclaration':
        t = decider_onglet(p, 'déclaration 2035')
        if t:
            return t
    return contenu2(p, e)


def rang_corriger(n, i):
    """Texte de la ligne (contrôle) qui porte le bouton : monte tant que le parent n'a qu'un seul « Corriger »."""
    from bs4 import BeautifulSoup
    from commun import corps_seul, lire_fichier, extraire
    soup = BeautifulSoup(corps_seul(lire_fichier(ctx.src[n][1])), 'html.parser')
    el = extraire(soup)[i]['el']
    cur = el
    while cur.parent is not None and cur.parent.name not in ('body', 'main'):
        par = cur.parent
        nb = sum(1 for b in par.find_all(['button', 'a']) if norm(b.get_text()) == 'Corriger')
        if nb > 1:
            break
        cur = par
    return re.sub(r'\s+', ' ', cur.get_text(' ', strip=True))


def onglet_ou_menu(p, tab, menu_label):
    """Résultat « va à l'onglet <tab> du dossier » ou, pour une société, à l'entrée de menu <menu_label>."""
    if p['_dos']:
        # onglet jamais dessiné ici : reprendre la décision de l'onglet de la même page
        if tab in ('charges', 'écritures', 'contrôles', 'tva', 'mission', 'conseil et is', 'déclaration 2035'):
            t = decider_onglet(p, tab)
            if t:
                return t
        for x in p['elements']:
            if x['zone'] == 'contenu' and norm(x['libelle']).lower() == tab:
                d = x['decision']
                if d.get('action') == 'hors':
                    return hors_(meilleur_hors(d), "ouvre l'onglet « %s » du dossier : écran dessiné dans une autre partie (même cible que l'onglet de la page)" % x['libelle'])
        return None
    m = menu_final.get((p['page'], cle_label(menu_label)))
    if not m:
        return None
    if m['decision'] == 'page':
        return page_(m['cible'], "ouvre « %s » : même cible que l'entrée de menu de la page" % menu_label)
    if m['decision'] == 'hors':
        return hors_(m['cible_hors'], "ouvre « %s » : écran dessiné dans une autre partie (même cible que l'entrée de menu de la page)" % menu_label)
    if m['decision'] == 'a_dessiner':
        return dessiner_(m['ecran'], m['raison'])
    return None


def contenu2(p, e):
    n = p['page']
    k = e['cle']
    lib = e['libelle']
    comp = p['compte']
    pre = k.split('|')[1]
    data_a = e['data_a']
    zone = e['zone']
    # ---- « Corriger »
    if k == 'contenu|corriger|':
        if n.startswith('N17.4'):
            return dessiner_('Correction d’une saisie de temps (ligne de la semaine en édition)', "aucune page ne montre la saisie d'une ligne de temps en correction")
        if n.startswith('F17.4'):
            return dessiner_('Correction du crédit de TVA de départ (champ en édition)', "aucune page ne montre la correction du crédit de départ")
        if n.startswith('F17.12-R14') or n.startswith('F17.12-E14'):
            return dessiner_('Correction d’une charge validée (formulaire d’une charge en édition)', "aucune page de la partie ne montre le formulaire d'une charge à corriger")
        txt = rang_corriger(n, e['i'])
        if p['_dos'] and code_dossier(p['_dos']) == '0388':
            for x in p['elements']:
                if x['zone'] == 'contenu' and norm(x['libelle']).lower() == 'recettes et dépenses':
                    return hors_(meilleur_hors(x['decision']), "les recettes et dépenses se corrigent dans leur onglet : écran dessiné dans une autre partie (même cible que l'onglet)")
        if re.search(r'Pièces reçues|Factures en double|Fournisseurs en solde|Achats et fournisseurs', txt):
            return onglet_ou_menu(p, 'charges', 'Charges')
        if re.search(r'Rapprochement bancaire|Compte d.attente', txt):
            tb = 'banque'
            if p['_dos']:
                for x in p['elements']:
                    if x['zone'] == 'contenu' and norm(x['libelle']).lower() == 'banque':
                        d = x['decision']
                        return hors_(meilleur_hors(d), "le rapprochement se corrige dans l'onglet Banque : écran dessiné dans une autre partie (même cible que l'onglet de la page)")
            if not p['_dos']:
                return hors_('11:N11.7-banque-operations-a-affecter', "le rapprochement se corrige dans « Banque » : écran dessiné en partie 11 (autre compte de société)")
            return onglet_ou_menu(p, 'banque', 'Banque')
        if re.search(r'Créances échues', txt):
            for x in p['elements']:
                if x['zone'] == 'contenu' and norm(x['libelle']).lower() == 'ventes et achats':
                    d = x['decision']
                    return hors_(meilleur_hors(d), "les créances échues se lisent dans « Ventes et achats » : écran dessiné dans une autre partie (même cible que l'onglet)")
        if re.search(r'Livre de police', txt):
            for x in p['elements']:
                if x['zone'] == 'contenu' and norm(x['libelle']).lower() == 'pièces':
                    d = x['decision']
                    return hors_(meilleur_hors(d) or '16:R16.3-pieces-tenue-par-mon-cabinet', "la pièce d'identité d'un rachat s'ajoute depuis les pièces du dossier : écran dessiné dans une autre partie (même cible que l'onglet Pièces)")
        if re.search(r'Achats de plus de 500|Cohérence|brouillard', txt) and not re.match(r'Recettes classées', txt):
            return onglet_ou_menu(p, 'écritures', 'Écritures')
        if re.search(r'Recettes classées|Dépenses classées|Recettes sans pièce', txt):
            for x in p['elements']:
                if x['zone'] == 'contenu' and norm(x['libelle']).lower() == 'recettes et dépenses':
                    d = x['decision']
                    return hors_(meilleur_hors(d), "les recettes et dépenses se corrigent dans leur onglet : écran dessiné dans une autre partie (même cible que l'onglet)")
        return ('?', txt)
    # ---- le reste, par libellé
    if pre == 'afficher de plus':
        return aff_("« Afficher 110 de plus » déplie la liste dans la même page (pagination, aucun appel au serveur)")
    if pre in ('vingt jours précédents', 'vingt jours suivants'):
        suiv = pre.endswith('suivants')
        CH, D8, ET = 'R17.5-echeancier-chef-de-mission', 'R17.5-echeancier-dates-2028-a-confirmer', 'R17.5-echeancier-etats-et-natures'
        carte = {(CH, True): D8, (CH, False): ET, (D8, False): CH, (ET, True): CH}
        t = carte.get((n, suiv))
        if t:
            return page_(t, "décale la fenêtre de l'échéancier : la fenêtre %s est dessinée pour le même compte (%s) ; c'est l'état le plus proche, les fenêtres de vingt jours exactes ne sont pas toutes dessinées" % (
                'suivante' if suiv else 'précédente', 'dates 2028 à confirmer' if t == D8 else ('états et natures' if t == ET else 'fenêtre du 01/12')), True)
        return aff_("décale la fenêtre de vingt jours de l'échéancier : geste d'affichage, la fenêtre voisine n'est pas dessinée pour ce compte")
    if pre == 'inviter le dr a. k. à relier son espace':
        return hors_('13:R13.3-inviter-sur-piliqi', "invitation du client à relier son espace : fenêtre « Inviter sur PILIQI » dessinée en partie 13")
    if pre == 'préparer la':
        return page_('R17.3-declaration-2035-preparee', "la 2035 préparée : état suivant de la déclaration du même dossier")
    if pre == 'rédiger':
        return page_('N17.6-lettre-de-mission-modele-et-rubriques', "rédaction de la lettre : écran du modèle et des rubriques, même dossier et même compte")
    if pre == 'signer pour le cabinet' and zone == 'contenu':
        return page_('N17.6-lettre-de-mission-signer-pour-le-cabinet', "ouvre la fenêtre « Signer la lettre » pour le cabinet, même dossier et même compte")
    if pre == 'saisir mon temps':
        return page_('N17.4-mon-temps-saisie-et-semaine', "« Mon temps » : saisie du temps et semaine de la même personne (Inès B.)")
    if pre == 'donner mon accord' and zone == 'contenu':
        return page_('N17.8-accord-sur-la-ca3-compte-et-montant', "fenêtre d'accord sur la CA3 (compte et montant), même compte")
    if pre == 'poser une question' and zone == 'contenu':
        return page_('F17.22-F15.6-098-poser-une-question', "fenêtre « Poser une question » au cabinet, même compte (écran dessiné sous le nom « Poser une question sur cet écran »)")
    if pre == 'indiquer mon crédit de tva' or (pre == 'modifier' and data_a in ('chcredgo', 'crmod')):
        if famille_du_compte(comp) == 'cabinet':
            return dessiner_('Modification du crédit de TVA de départ par l’expert-comptable déclaré (champ en édition)',
                             "aucune page ne montre la modification du crédit de départ (le crédit à confirmer est dessiné, F17.4)")
        return dessiner_('Saisie ou modification du crédit de TVA de la société par son propriétaire (champ en édition)',
                         "aucune page ne montre la saisie du crédit de TVA côté société (seul le côté expert-comptable déclaré est dessiné, F17.4)")
    if pre == 'confirmer le crédit':
        return page_('F17.4-E14.2-noter-une-ca3', "crédit confirmé : on peut noter la CA3 (même écran, état suivant)")
    if pre == 'noter une ca':
        return page_('F17.4-E14.2-noter-une-ca3', "ouvre la fenêtre « Noter la CA3 », même compte")
    if k == 'fenetre|noter la ca|':
        return hors_('17:E17.1-tva-de-la-societe-ca3-notee-par-l-expert-comptable-declare', "la CA3 notée est dessinée dans cette partie pour le propriétaire de la société (E17.1) ; le lien d'un compte de cabinet vers un compte de société est refusé ; cible enregistrée pour la reliure")
    # comptabilité du dossier
    if pre == 'saisir au brouillard':
        return page_('F17.12-N13.4-comptabilite-assistant-brouillard', "saisie au brouillard de l'assistante : écran dessiné pour ce compte")
    if pre in ('saisir une écriture', 'nouvelle écriture'):
        return dessiner_('Saisie d’une écriture (formulaire de nouvelle écriture)', "aucune page de la partie ne montre le formulaire d'une écriture")
    if pre == 'figer novembre':
        return dessiner_('Mois de novembre figé (confirmation, état « figé »)', "aucune page ne montre le résultat du gel d'un mois")
    if pre == 'produire le fec' and zone == 'contenu':
        return page_('F17.12-N13.4-comptabilite-double-authentification', "ouvre la fenêtre « Produire le FEC » avec la double authentification, même dossier et même compte")
    if pre == 'produire et remettre le fec' and zone == 'contenu':
        return page_('F17.12-N13.4-comptabilite-remise-du-fec', "ouvre la fenêtre « Produire et remettre le FEC », même dossier et même compte")
    if k == 'fenetre|produire le fec|':
        return dessiner_('FEC produit pour le dossier (téléchargement et état « FEC produit »)', "aucune page ne montre le FEC produit après la double authentification")
    if k == 'fenetre|produire et remettre le fec|':
        return dessiner_('FEC produit et remis à la société (état « FEC remis »)', "aucune page de ce compte ne montre le FEC remis")
    # charges des comptables
    if data_a == 'chcase':
        return aff_("case du tableau « Ce qui est déjà saisi » : ouvre les charges de ce mois dans la même page (liste « Charges de novembre 2027 » sous le tableau)")
    if data_a == 'chadd':
        return hors_('04:E4.12-charges-fournisseur-de-la-societe', "case vide ou bouton « Ajouter une charge » : fenêtre « Ajouter une charge » dessinée en partie 04")
    if pre == 'ajouter une charge':
        return hors_('04:E4.12-charges-fournisseur-de-la-societe', "fenêtre « Ajouter une charge » dessinée en partie 04")
    if data_a in ('chtypes', 'chtyadd'):
        return page_('F17.12-F14.9-types-de-charge-montres-au-comptable', "« Types de charge » : écran des types montrés au comptable, même compte")
    if data_a == 'chsc':
        return dessiner_('Saisie des chiffres d’une pièce déposée sans chiffres (formulaire)', "aucune page ne montre la saisie des chiffres d'une pièce sans chiffres")
    if data_a == 'chdel':
        return dessiner_('Suppression d’une charge (confirmation)', "aucune page ne montre la confirmation de suppression")
    if data_a == 'chview' or pre == 'pièce':
        return dessiner_('Aperçu de la pièce d’une charge', "aucune page ne montre l'aperçu de la pièce")
    if pre == 'supprimer':
        return dessiner_('Suppression d’une charge (confirmation)', "aucune page ne montre la confirmation de suppression")
    if pre == 'modifier' and (n.startswith('F17.12')):
        return dessiner_('Modification d’une charge (formulaire en édition)', "aucune page de la partie ne montre le formulaire d'une charge en modification")
    if pre == 'valider' and zone == 'contenu':
        return page_(n, "la charge validée réécrit la même page (ligne passée en « Validée », état suivant non dessiné) : au plus proche", True)
    if pre == 'valider les charges':
        return page_(n, "les charges validées réécrivent la même page (état suivant non dessiné) : au plus proche", True)
    if pre == 'renvoyer' and zone == 'contenu':
        return page_('F17.12-R14.2-renvoyer-une-charge', "ouvre la fenêtre « Renvoyer au client » (mot au client), compte du cabinet")
    if k == 'fenetre|renvoyer au client|':
        return page_('F17.12-R14.2-charges-collaboratrice', "la charge renvoyée : retour à la liste des charges du même compte, même dossier")
    # clôture
    if pre == 'étape suivante':
        s = etape(n) + 1
        return page_(ETAPES[s], "étape suivante de la clôture du même dossier")
    if pre == 'étape précédente':
        s = etape(n) - 1
        return page_(ETAPES[s], "étape précédente de la clôture du même dossier")
    if pre == 'arrêter les comptes':
        return page_('N17.1-cloture-etape-6-cloture-definitive', "comptes arrêtés : étape suivante de la clôture, même dossier et même compte")
    if k == 'contenu|clôturer l’exercice|':
        return page_(n, "ouvre la fenêtre de clôture de l'exercice : la page est dessinée avec cette fenêtre ouverte")
    if k == 'fenetre|clôturer l’exercice|':
        return page_('N17.1-cloture-exercice-clos', "exercice clôturé : état « exercice clos » de la clôture, même dossier et même compte")
    if k == 'fenetre|enregistrer l’arrêté|':
        return dessiner_('Comptes arrêtés après l’enregistrement de l’arrêté par le propriétaire (Q17.7 option a)',
                         "écran de résultat non dessiné : l'option a est une question ouverte")
    # livrables
    if pre == 'signer l’attestation':
        return page_('N17.3-attestation-refusee', "l'attestation est refusée avant les comptes arrêtés : état dessiné pour le même dossier")
    if pre == 'remettre au client':
        return page_('N17.3-remettre-au-client', "ouvre la fenêtre de remise des livrables : écran dessiné pour le même dossier (compte voisin du cabinet)")
    if pre == 'composer':
        return page_('N17.3-livrables-composer-et-attestation', "composition des livrables : la même page, livrables recomposés")
    if k == 'fenetre|remettre livrables|':
        return page_('N17.3-livrables-remis-et-remplaces', "livrables remis : état « remis et remplacés » du même dossier")
    # temps
    if pre == 'ajouter le temps':
        if n == 'N17.4-mon-temps-duree-refusee':
            return page_('N17.4-mon-temps-saisie-et-semaine', "durée corrigée puis ajoutée : la semaine mise à jour, même compte")
        return page_(n, "le temps ajouté réécrit la semaine de la même page (même écran)")
    if pre == 'retirer':
        if n.startswith('N17.4'):
            return dessiner_('Retrait d’une saisie de temps (confirmation)', "aucune page ne montre le retrait d'une saisie")
        return dessiner_('Retrait d’un compte de paiement des impôts (confirmation)', "aucune page ne montre le retrait d'un compte de paiement")
    # honoraires
    if pre == 'émettre' and zone == 'contenu':
        return page_('N17.5-honoraires-emettre-une-facture', "ouvre la fenêtre « Émettre la facture » d'honoraires, même compte")
    if pre == 'mettre de côté' and zone == 'contenu':
        return page_('N17.5-honoraires-mettre-de-cote', "ouvre la fenêtre « Mettre de côté » d'honoraires, même compte")
    if pre == 'émettre les factures prêtes':
        return dessiner_('Honoraires à facturer après l’émission des cinq factures prêtes (liste mise à jour)', "aucune page ne montre la liste après une émission en lot")
    if k in ('fenetre|émettre la facture|', 'fenetre|mettre de côté|'):
        return page_('N17.5-honoraires-a-facturer-liste', "la ligne traitée quitte la liste : retour à la liste des honoraires à facturer, même compte (au plus proche)", True)
    # lettre de mission
    if pre == 'enregistrer le brouillon':
        return page_(n, "le brouillon enregistré réécrit la même page (même écran)")
    if pre == 'envoyer au client':
        return page_(n, "la lettre envoyée apparaît dans les versions de la même page (même écran)")
    if pre == 'déposer la lettre signée hors de piliqi':
        return page_(n, "ouvre la fenêtre « Déposer la lettre » : la page est dessinée avec cette fenêtre ouverte")
    if k == 'fenetre|déposer la lettre|':
        return page_('R17.4-mission-signee-hors-de-piliqi', "lettre déposée : état « signée hors de PILIQI » du même dossier et du même compte")
    if k == 'fenetre|signer la lettre|':
        if n.startswith('N17.7'):
            return page_('E17.2-mission-et-honoraires-lettre-signee-par-les-deux-cotes', "lettre signée par le client : état « signée des deux côtés », même compte")
        return page_('N17.6-lettre-de-mission-envoyer-au-client-et-versions', "lettre signée pour le cabinet : étape suivante (envoi au client), même dossier et même compte")
    if k == 'fenetre|lire la lettre (pdf, version )|':
        return dessiner_('Lecture du PDF de la lettre de mission (version 2)', DL)
    if k == 'fenetre|poser une question au cabinet|':
        return page_('F17.22-F15.6-098-poser-une-question', "fenêtre « Poser une question » au cabinet, même compte")
    # réglages fiscaux
    if pre == 'enregistrer' and n.startswith('N17.8'):
        return page_(n, "les comptes enregistrés réécrivent la même page (même écran)")
    if pre == 'ajouter un compte' and zone == 'contenu':
        return page_('N17.8-ajouter-un-compte-de-paiement-des-impots', "ouvre la fenêtre d'ajout d'un compte de paiement, même compte")
    if pre == 'modifier' and n.startswith('N17.8'):
        return page_('N17.8-ajouter-un-compte-de-paiement-des-impots', "même fenêtre que l'ajout, en modification (au plus proche)", True)
    if k == 'fenetre|enregistrer le compte|':
        return page_('N17.8-reglages-fiscaux-comptes-de-paiement-des-impots', "compte enregistré : la liste des comptes de paiement, même compte")
    if k == 'fenetre|ajouter un compte|':
        return page_('N17.8-ajouter-un-compte-de-paiement-des-impots', "ouvre la fenêtre d'ajout d'un compte de paiement, même compte")
    if k == 'fenetre|poser une question|':
        return page_('F17.22-F15.6-098-poser-une-question', "fenêtre « Poser une question » au cabinet, même compte")
    if k == 'fenetre|donner mon accord|':
        return page_('E17.1-declarations-accord-donne-et-prelevement-prevu', "accord donné : « Déclarations · accord donné, prélèvement prévu », même compte")
    # F17.20 / F17.22
    if pre == 'accepter':
        return dessiner_('Dossier du Dr A. K. après l’acceptation de sa demande de lien', "aucune page ne montre l'état après acceptation de la demande de lien")
    if pre == 'refuser':
        return dessiner_('Dossier du Dr A. K. après le refus de sa demande de lien', "aucune page ne montre l'état après refus de la demande de lien")
    if pre == 'tout voir':
        return page_('R17.5-echeancier-chef-de-mission', "toutes les prochaines échéances : l'échéancier, même écran dessiné pour un autre compte du cabinet")
    if pre == 'répondre':
        return hors_('15:N15.3-repondre', "réponse à une demande du comptable : fenêtre « Répondre » dessinée en partie 15, même compte")
    if pre == 'voir les en attente':
        return page_(n, "les cinq demandes en attente sont déjà listées dans la page : le geste y ramène")
    if k == 'contenu|voir tous les contrôles|go':
        return page_('N17.9-controles-de-la-comptabilite-proprietaire', "contrôles de la comptabilité de la société : même écran dessiné pour un autre compte de société (Masson)")
    if pre == 'poser une question sur cet écran':
        return page_('F17.22-F15.6-098-poser-une-question', "ouvre la fenêtre « Poser une question sur cet écran », même compte")
    if k == 'fenetre|envoyer|':
        return page_('F17.22-F15.7-098-echanges-lecture-seule', None) if False else hors_('15:F15.7-098-echanges-lecture-seule', "question envoyée : le miroir avec les échanges en lecture seule, dessiné en partie 15 (même compte)")
    if pre in ('charges',) and zone == 'contenu':
        t = onglet_ou_menu(p, 'charges', 'Charges')
        if t:
            return t
    return None


FERMER = {
    'N17.1-cloture-etape-6-cloture-definitive': ('N17.1-cloture-etape-5-comptes-arretes', "la fenêtre se ferme sur l'étape 6 sans fenêtre, non dessinée : l'étape d'où l'on vient est l'état le plus proche (même dossier et même compte)"),
    'N17.2-noter-le-depot-de-la-liasse': ('N17.2-liasse-preparee', "la liasse sous la fenêtre, avant le dépôt, est dessinée à l'état « préparée » (page d'où l'on vient)"),
    'N17.3-remettre-au-client': ('N17.3-livrables-composer-et-attestation', "les livrables sous la fenêtre sont dessinés à l'état « composer » (page d'où l'on vient)"),
    'N17.5-honoraires-emettre-une-facture': ('N17.5-honoraires-a-facturer-liste', "la liste des honoraires sous la fenêtre (même compte)"),
    'N17.5-honoraires-mettre-de-cote': ('N17.5-honoraires-a-facturer-liste', "la liste des honoraires sous la fenêtre (même compte)"),
    'N17.6-lettre-de-mission-deposer-hors-de-piliqi': ('F17.20-R16.1-synthese-client-non-lie', "la mission du client non lié avant le dépôt n'est pas dessinée ; l'état dessiné le plus proche, sans le dépôt fait, est la synthèse du même dossier et du même compte"),
    'Q17.7-arreter-les-comptes-option-a': ('N17.9-controles-de-la-comptabilite-proprietaire', "la page sous la fenêtre n'est pas dessinée ; les contrôles de la comptabilité du même propriétaire (où l'on arrête les comptes) en sont le plus proche"),
}


# ------------------------------------------------------------------ boucle principale
def principal():
    non = []
    for n in ORDER:
        p = PAGES[n]
        for e in p['elements']:
            d = e['decision']
            if d['etat'] == 'decide' or e['zone'] == 'note' or (n, e['i']) in D:
                continue
            k = e['cle']
            if k in ('fenetre|fermer|', 'fenetre|annuler|'):
                prop = d.get('proposition')
                if prop:
                    set_(n, e['i'], decision='proposition', raison="la page proche proposée par l'inventaire : la page sous la fenêtre ou l'état dessiné le plus proche (règle 4)")
                elif n in FERMER:
                    set_(n, e['i'], decision='page', cible=FERMER[n][0], au_plus_proche=True, raison=FERMER[n][1])
                else:
                    non.append((n, e['i'], e['libelle'], k, 'sans proposition'))
                continue
            r = contenu(p, e)
            if isinstance(r, tuple):
                non.append((n, e['i'], e['libelle'], k, r[1][:150]))
            elif r is None:
                non.append((n, e['i'], e['libelle'], k, ''))
            else:
                set_(n, e['i'], **r)
    return non


def ecrire(non):
    # regroupe en règles les clés dont tous les éléments restants ont la même décision
    par_cle = defaultdict(list)
    for n in ORDER:
        for e in PAGES[n]['elements']:
            if (n, e['i']) in D:
                par_cle[e['cle']].append((n, e))
    regles, elements = [], []
    a_decider_cle = defaultdict(int)
    for n in ORDER:
        for e in PAGES[n]['elements']:
            if e['decision']['etat'] != 'decide' and e['zone'] != 'note':
                a_decider_cle[e['cle']] += 1
    for cle, lst in par_cle.items():
        sig = {json.dumps({x: y for x, y in D[(n, e['i'])].items() if x != 'raison'}, sort_keys=True) for n, e in lst}
        # une règle ne couvre que les éléments à décider ; la clé doit n'avoir que des éléments décidés par nous
        tous = len(lst) == a_decider_cle[cle]
        if len(sig) == 1 and tous:
            d = dict(D[(lst[0][0], lst[0][1]['i'])])
            d['cle'] = cle
            regles.append(d)
        else:
            for n, e in lst:
                d = dict(D[(n, e['i'])])
                d.update({'page': n, 'index': e['i'], 'libelle': e['libelle']})
                elements.append(d)
    out = OrderedDict()
    out['partie'] = '17'
    out['commencer'] = 'R17.1-tva-a-preparer'
    out['regles'] = regles
    out['elements'] = elements
    json.dump(out, open(P17 + '17/decisions.json', 'w'), ensure_ascii=False, indent=1)
    print('règles', len(regles), 'éléments', len(elements), 'non résolus', len(non))
    for x in non[:80]:
        print('  NON', x)


if __name__ == '__main__':
    non = principal()
    ecrire(non)
