"""Génère parties/18/decisions.json (décisions élément par élément) depuis inventaire.json, ctx18.json et _global.json."""
import sys, os, json, re
HERE = os.path.dirname(os.path.abspath(__file__))
MOTEUR = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, MOTEUR)
from commun import *  # noqa

inv = json.load(open(os.path.join(HERE, '..', 'inventaire.json')))
CTX = json.load(open('/tmp/claude-0/s/776445562285/scratchpad/ctx18.json'))
GLOB = json.load(open(os.path.join(MOTEUR, 'parties', '_global.json')))
PAGES = {p['page']: p for p in inv['pages']}
ORDRE = [p['page'] for p in inv['pages']]

ERR = {'R18.1-onglets-sans-role-page-introuvable', 'N18.7-foyer-fiscal-hors-equipe'}


def dossier(p):
    for m in p['menu_actif']:
        if re.match(r'^\d{4} ', m):
            return m[:4]
    return None


# onglet montré par chaque page de dossier du cabinet (nom de page -> onglet)
ONGLET = {}
for n in ORDRE:
    if n.startswith('R18.1-conseil-et-is'):
        ONGLET[n] = 'conseil'
    elif n.startswith('R18.2-'):
        ONGLET[n] = 'paie'
    elif n.startswith('R18.3-'):
        ONGLET[n] = 'juridique'
ONGLET.update({
    'R18.1-onglets-lettre-de-mission-sans-conseil': 'conseil',
    'R18.1-onglets-partage-ferme-paie': 'paie', 'R18.1-onglets-lettre-de-mission-sans-paie': 'paie',
    'R18.1-onglets-lettre-de-mission-sans-juridique': 'juridique', 'R18.1-onglets-partage-ferme-juridique': 'juridique',
    'R18.1-onglets-lien-termine': 'autre', 'R18.1-onglets-dossier-sans-signataire': 'autre', 'R18.1-onglets-societe-suspendue': 'autre',
    'F18.2-R16.2-fiche-chef-de-mission': 'fiche', 'F18.2-R16.2-fiche-collaboratrice': 'fiche',
    'F18.9-R16.1-synthese-tenue-par-mon-cabinet': 'synthese',
})
PRIO_DOSSIER = ['synthese', 'fiche', 'conseil', 'paie', 'juridique', 'autre']


def ok_cible(q):
    return not q['a_fenetre'] and q['page'] not in ERR


def pages_cabinet_dossier(code):
    return [PAGES[n] for n in ORDRE if n in ONGLET and dossier(PAGES[n]) == code and ok_cible(PAGES[n])]


def atterrir_dossier(p, code):
    """Page de la partie pour « ouvrir le dossier code » : même compte d'abord, sinon autre compte du cabinet ; None sinon."""
    lst = pages_cabinet_dossier(code)
    for exiger_compte in (True, False):
        c = [q for q in lst if (meme_compte(q['compte'], p['compte']) or not exiger_compte)]
        if c:
            c.sort(key=lambda q: PRIO_DOSSIER.index(ONGLET[q['page']]))
            return c[0]
    return None


def atterrir_onglet(p, onglet, code):
    """Page de l'onglet `onglet` du dossier `code` : (page, au_plus_proche, autre_compte) ou None."""
    base = [PAGES[n] for n in ORDRE if ONGLET.get(n) == onglet and ok_cible(PAGES[n])]
    def score(q):
        return (0 if dossier(q) == code else 1, 0 if meme_compte(q['compte'], p['compte']) else 1, ORDRE.index(q['page']))
    base = [q for q in base if q['page'] != p['page'] or True]
    if not base:
        return None
    base.sort(key=score)
    q = base[0]
    return q


HORS_SYNTHESE = {'0427': '16:R16.1-synthese-tenue-par-mon-cabinet', '0655': '16:R16.1-synthese-tenue-dans-piliqi',
                 '0641': '16:R16.1-synthese-tenue-hors-de-piliqi', '0702': '16:R16.1-synthese-sans-signataire',
                 '0633': '16:R16.1-synthese-societe-suspendue', '0512': '16:R16.1-synthese-lien-insuffisant',
                 '0388': '16:R16.1-synthese-client-non-lie', '0731': '16:R16.1-synthese-lien-termine',
                 '0719': '13:R13.3-inviter-sur-piliqi'}


def lbl(s):
    return norm(s).lower()


def role_cab(compte):
    c = lbl(compte)
    return 'proprietaire' if 'propriétaire du cabinet' in c else 'membre'


def glob_menu(p, label):
    """Page d'une autre partie qui porte `label` en entrée de menu active : même compte, puis même société, puis même côté."""
    cl = lbl(label)
    soc = p['compte'].split('·')[-1].strip() if p['sp'] == 'soc' else ''
    res = []
    for k, v in GLOB.items():
        if v['partie'] == '18' or v['sp'] != p['sp'] or v.get('a_fenetre'):
            continue
        if not any(lbl(m) == cl or cle_label(m) == cle_label(label) for m in v['menu_actif']):
            continue
        t_ = v['titre'].lower()
        sc_c = sum(1 for w_ in ('correction', 'menu', 'version', 'non vérifié', 'vide', 'retiré', 'introuvable', 'sans rôle') if w_ in t_)
        sc = (0 if meme_compte(v['compte'], p['compte']) else (1 if (soc and soc in v['compte']) else (2 if role_cab(v['compte']) == role_cab(p['compte']) or p['sp'] == 'soc' else 3)), sc_c)
        res.append((sc, k))
    res.sort()
    return res[0][1] if res else None


def menu_dec(p, e):
    lab = e['libelle']
    cl = lbl(lab)
    sp = p['sp']
    cab = (sp == 'cab')
    code = lab[:4] if re.match(r'^\d{4} ', lab) else None
    # entrées sans page de la partie
    if cab and cl == 'assistance de piliqi':
        return dict(decision='hors', cible_hors='25:N25.19-assistance-aucune', raison='« Assistance de PILIQI » : écran dessiné en partie 25 pour une société ; la version de l\'espace du cabinet n\'est pas dessinée (même écran)')
    if p['compte'].startswith('JP') and cl == 'justificatifs':
        return dict(decision='hors', cible_hors=None, raison='« Justificatifs » est un intitulé de groupe du menu de l\'expert-comptable déclaré : aucune page dessinée ne porte ce nom (même cas que « Portefeuille »)')
    if p['compte'].startswith('JP') and re.search(r'siren', cl):
        return dict(decision='hors', cible_hors='14:N14.3-bonjour-expert-comptable', raison='la carte de la société ouvre l\'accueil « Bonjour » de l\'expert-comptable déclaré, dessiné en partie 14 (même cible que l\'entrée « Bonjour » de la page)')
    if cab and cl == 'accueil' and not any(meme_compte(q['compte'], p['compte']) and 'Accueil' in q['menu_actif'] for q in pages_ord()):
        return dict(decision='hors', cible_hors='13:R13.2-accueil-chef-de-mission', raison='accueil du cabinet : aucune page de la partie ne le montre pour ce compte (règle 7) ; accueil d\'un membre dessiné en partie 13')
    if cab and cl.startswith('ca cabinet exemple') and not any(meme_compte(q['compte'], p['compte']) and 'Accueil' in q['menu_actif'] for q in pages_ord()):
        return dict(decision='hors', cible_hors='13:R13.2-accueil-chef-de-mission', raison='la carte du cabinet ouvre son accueil : aucune page de la partie ne le montre pour ce compte (règle 7) ; accueil d\'un membre dessiné en partie 13')
    if cab and cl.startswith('portefeuille'):
        return dict(decision='hors', cible_hors=None, raison='« Portefeuille » est l\'intitulé du groupe de dossiers du menu du cabinet : aucune page dessinée ne porte ce nom (même décision qu\'en partie 17)')
    if cab and cl.startswith('règles fiscales'):
        return dict(decision='hors', cible_hors='03:E3.4-veille-du-cabinet-aucune-version-a-venir', raison='pied de menu « Règles fiscales · Veille et mises à jour » : écran dessiné en partie 03')
    if cab and cl == 'nouveau dossier':
        return dict(decision='hors', cible_hors='13:R13.3-nouveau-dossier', raison='« Nouveau dossier » du cabinet : fenêtre dessinée en partie 13')
    if cab and cl == 'dossiers':
        return dict(decision='hors', cible_hors='13:R13.3-dossiers-proprietaire' if role_cab(p['compte']) == 'proprietaire' else '13:R13.3-dossiers-membre',
                    raison='entrée « Dossiers » : la liste des dossiers du cabinet, dessinée en partie 13 ; les pages « Dossiers » de la partie 18 sont des fiches de foyer fiscal, pas la liste')
    # page de la partie pour le même compte
    cand = []
    if cab and cl.startswith('ca cabinet exemple') or cl == 'accueil' and cab:
        cand = [q for q in pages_ord() if meme_compte(q['compte'], p['compte']) and 'Accueil' in q['menu_actif'] and ok_cible(q)]
        if cand:
            # préférer l'accueil principal
            cand.sort(key=lambda q: (0 if 'R13.' in q['page'] else 1, ORDRE.index(q['page'])))
            return dict(decision='page', cible=cand[0]['page'], raison=('la carte du cabinet ouvre son accueil ; ' if cl.startswith('ca ') else '') + 'accueil du cabinet dessiné pour le même compte dans cette partie (règle 7)')
    elif code:
        q = atterrir_dossier(p, code)
        if q is not None and meme_compte(q['compte'], p['compte']):
            return dict(decision='page', cible=q['page'], raison='dossier %s du même compte : page de la partie la plus proche de son premier écran (règle 7)' % code)
        # pas de page de ce compte : écran du dossier dessiné dans une autre partie
        h = HORS_SYNTHESE.get(code)
        if code == '0388':
            h = '13:R13.3-dossier-equipe-proposee'
        return dict(decision='hors', cible_hors=h, raison='dossier %s : aucune page de la partie ne le montre pour ce compte ; sa synthèse est dessinée en partie 16 (cible à relire)' % code)
    elif not cab and (cl.startswith(('as ', 'am ', 'tr ', 'mo ', 'hd ', 'br ')) or re.search(r'siren', cl)):
        pass
    # entrées de la société / du cabinet portées par un libellé de menu actif
    key = lab
    if not cab and re.search(r'siren', cl):
        key = 'Tableau de bord'
    cand = [q for q in pages_ord() if q['page'] != p['page'] and meme_compte(q['compte'], p['compte']) and ok_cible(q)
            and any(cle_label(m) == cle_label(key) for m in q['menu_actif'])]
    if cand:
        cand.sort(key=lambda q: (1 if 'correction' in q['page'].lower() or 'correction' in q['titre'].lower() else 0, ORDRE.index(q['page'])))
        return dict(decision='page', cible=cand[0]['page'], raison='« %s » : page de la partie qui montre cette entrée active pour le même compte (règle 7)' % lab)
    g = glob_menu(p, key)
    if g:
        return dict(decision='hors', cible_hors=g, raison='« %s » : aucune page de la partie ne la montre pour ce compte (règle 7) ; écran dessiné dans la partie %s' % (lab, g.split(':')[0]))
    if cab and (cl == 'accueil' or cl.startswith('ca cabinet exemple')):
        return dict(decision='hors', cible_hors='13:R13.2-accueil-chef-de-mission', raison='accueil du cabinet : aucune page de la partie ne le montre pour ce compte (règle 7) ; accueil d\'un membre dessiné en partie 13')
    compte_court = p['compte']
    return dict(decision='a_dessiner', ecran='« %s » de l\'espace de %s' % (lab, compte_court),
                raison='règle 7 : une entrée de menu mène au même compte ; la page n\'est dessinée que pour un autre compte de la partie 18 et aucune autre partie ne la montre pour celui-ci')


def pages_ord():
    return [PAGES[n] for n in ORDRE]


def ctx(p, e):
    return CTX.get(p['page'], {}).get(str(e['i']), ('', ''))[1]


def sc(page, **kw):
    d = dict(decision='page', cible=page)
    d.update(kw)
    return d


def hors(c, raison):
    return dict(decision='hors', cible_hors=c, raison=raison)


def dess(ecran, raison):
    return dict(decision='a_dessiner', ecran=ecran, raison=raison)


# ------------------------------------------------------------------ fenêtres : page sous la fenêtre
SOUS = {
    'R18.2-paie-et-dsn-depot-remplace': ('R18.2-paie-et-dsn-dsn-a-deposer', 'même dossier, même compte : l\'onglet « Paie et DSN » de l\'Atelier Morel sous la fenêtre'),
    'R18.3-juridique-fenetre-distribution': ('R18.3-juridique-distribution', 'page « Juridique » de l\'Hôtel des Tilleuls sous la fenêtre'),
    'R18.3-juridique-fenetre-programmer': ('R18.3-juridique-comptes-a-approuver', 'page « Juridique » de Mobile Express sous la fenêtre'),
    'R18.3-juridique-fenetre-formalite': ('R18.3-juridique-comptes-approuves', 'page « Juridique » de l\'Atelier Morel sous la fenêtre'),
    'F18.9-F17.22-F15.6-098-poser-une-question': ('F18.9-F17.22-F15.7-098-administrateur', 'même écran « Le dossier vu par le cabinet » sans la fenêtre, vu par l\'administrateur de la même société'),
    'N18.1-cabinet-deposer-les-pieces-de-paie': ('Q18.2-dsn-qui-depose-option-a', 'onglet « Paie et DSN » de Troc Multimédia, même dossier'),
    'N18.1-cabinet-ecart-entre-le-brut-et-le-net': ('Q18.2-dsn-qui-depose-option-a', 'onglet « Paie et DSN » de Troc Multimédia, même dossier'),
    'N18.1-cabinet-le-depot-remplace-le-precedent': ('Q18.2-dsn-qui-depose-option-a', 'onglet « Paie et DSN » de Troc Multimédia (vu par la gestionnaire de paie), même dossier'),
    'N18.1-societe-deposer-les-pieces-de-paie': ('E18.3-remunerations-pieces-et-dsn', 'écran « Rémunérations » de Troc Multimédia, même compte'),
    'N18.1-expert-comptable-deposer-les-pieces-de-paie': ('N18.5-expert-comptable-remunerations', 'écran « Rémunérations » vu par l\'expert-comptable déclaré, même compte'),
    'N18.2-cabinet-noter-le-depot-de-la-dsn': ('Q18.2-dsn-qui-depose-option-a', 'onglet « Paie et DSN » de Troc Multimédia, même dossier'),
    'N18.2-cabinet-dsn-rejetee': ('Q18.2-dsn-qui-depose-option-a', 'onglet « Paie et DSN » de Troc Multimédia, même dossier'),
    'N18.2-cabinet-dossier-sans-signataire': ('R18.1-onglets-dossier-sans-signataire', 'dossier Maison Ferrand sans signataire : la page du dossier sans signataire (autre compte du cabinet)'),
    'N18.2-societe-noter-le-depot-de-la-dsn': ('E18.3-remunerations-pieces-et-dsn', 'écran « Rémunérations » de Troc Multimédia, même compte'),
    'N18.2-expert-comptable-noter-le-depot-de-la-dsn': ('N18.5-expert-comptable-remunerations', 'écran « Rémunérations » vu par l\'expert-comptable déclaré, même compte'),
    'N18.3-cabinet-deposer-une-decision-et-noter-une-distribution': ('R18.3-juridique-associe-unique-dirigeant', 'onglet « Juridique » de Troc Multimédia, même compte et même dossier'),
    'N18.3-cabinet-noter-le-paiement-et-la-2777': ('R18.3-juridique-associe-unique-dirigeant', 'onglet « Juridique » de Troc Multimédia, même compte et même dossier'),
    'N18.3-societe-deposer-une-decision': ('E18.4-associes-et-dividendes-associe-unique', 'écran « Associés et dividendes » de Troc Multimédia, même compte'),
    'N18.3-societe-noter-le-paiement-et-la-2777': ('E18.4-associes-et-dividendes-associe-unique', 'écran « Associés et dividendes » de Troc Multimédia, même compte'),
    'N18.4-cabinet-demander-les-variables-du-mois': ('Q18.2-dsn-qui-depose-option-a', 'onglet « Paie et DSN » de Troc Multimédia, même dossier'),
    'N18.7-foyer-fiscal-deposer-une-piece': ('N18.7-foyer-fiscal-pieces', 'page « Foyer fiscal · pièces » sous la fenêtre'),
    'N18.8-saisie-ecriture-de-paie': ('R18.2-paie-et-dsn-dsn-a-deposer', 'la saisie s\'ouvre depuis l\'onglet « Paie et DSN » de l\'Atelier Morel (même compte, même dossier)'),
    'N18.9-ecriture-d-affectation-et-de-distribution': ('R18.3-juridique-distribution', 'onglet « Juridique » de l\'Hôtel des Tilleuls sous la fenêtre'),
}
SOUS_HORS = {
    'F18.6-N17.6-lettre-de-mission-signer-pour-le-cabinet': ('17:N17.6-lettre-de-mission-envoyer-au-client-et-versions', 'onglet « Mission » de l\'Atelier Morel sous la fenêtre, dessiné en partie 17'),
}

# résultats des boutons d'action d'une fenêtre : (page, libellé minuscule) -> décision
RES_FEN = {}


def res_fenetre(p, e):
    n = p['page']
    l = lbl(e['libelle'])
    c = lbl(ctx(p, e))
    if l in ('fermer', 'annuler') or (l == 'annuler'):
        if n in SOUS:
            t, r = SOUS[n]
            ap = dict(au_plus_proche=True) if n not in ('R18.2-paie-et-dsn-depot-remplace', 'R18.3-juridique-fenetre-distribution', 'R18.3-juridique-fenetre-programmer', 'R18.3-juridique-fenetre-formalite', 'N18.9-ecriture-d-affectation-et-de-distribution', 'N18.1-societe-deposer-les-pieces-de-paie', 'N18.3-societe-deposer-une-decision') else {}
            if n in ('N18.3-cabinet-deposer-une-decision-et-noter-une-distribution', 'N18.3-cabinet-noter-le-paiement-et-la-2777', 'N18.7-foyer-fiscal-deposer-une-piece', 'N18.1-cabinet-deposer-les-pieces-de-paie'):
                ap = {}
            d = sc(t, raison='« %s » : %s' % (e['libelle'], r))
            d.update(ap)
            return d
        if n in SOUS_HORS:
            t, r = SOUS_HORS[n]
            return hors(t, '« %s » : %s' % (e['libelle'], r))
        return None
    return None


# résultats par page de fenêtre et bouton d'action
ACTION = {
    # (page, libellé) : décision
    ('R18.2-paie-et-dsn-depot-remplace', 'déposer en remplaçant le précédent'): sc('R18.2-paie-et-dsn-dsn-deposee', au_plus_proche=True, raison='dépôt qui remplace : retour à l\'onglet « Paie et DSN » avec les pièces déposées (même dossier, autre compte du cabinet) ; l\'état « Remplacé » n\'est pas dessiné'),
    ('N18.1-cabinet-le-depot-remplace-le-precedent', 'déposer en remplaçant le précédent'): sc('R18.2-paie-et-dsn-dsn-deposee', au_plus_proche=True, raison='dépôt qui remplace : l\'onglet « Paie et DSN » avec pièces déposées dessiné pour le même compte (autre dossier)'),
    ('R18.3-juridique-fenetre-distribution', 'noter la distribution'): sc('R18.3-juridique-distribution', raison='distribution notée : la page « Juridique » de l\'Hôtel des Tilleuls montre les dividendes décidés et payés (même dossier, même compte)'),
    ('R18.3-juridique-fenetre-programmer', 'programmer'): sc('R18.3-juridique-comptes-a-approuver', au_plus_proche=True, raison='approbation programmée : la page « Juridique » de Mobile Express (même dossier) ; l\'état « programmée » n\'est pas dessiné à part'),
    ('R18.3-juridique-fenetre-formalite', 'noter la formalité'): sc('R18.3-juridique-comptes-approuves', raison='formalité notée : « Dépôt des comptes au greffe » noté avec son récépissé, page de l\'Atelier Morel (même dossier, même compte)'),
    ('N18.9-ecriture-d-affectation-et-de-distribution', 'saisir au brouillard'): hors('16:N16.2-saisie-ecriture-prete', 'écriture enregistrée au brouillard : écran de saisie d\'écriture, partie 16'),
    ('F18.9-F17.22-F15.6-098-poser-une-question', 'envoyer'): hors('15:E15.3-090-fil-paie', 'question envoyée : le fil s\'ouvre dans « Messages » de Mon cabinet (partie 15)'),
    ('F18.6-N17.6-lettre-de-mission-signer-pour-le-cabinet', 'signer la lettre'): hors('17:N17.6-lettre-de-mission-envoyer-au-client-et-versions', 'lettre signée par le cabinet : « Envoyer au client » et versions, partie 17'),
    ('N18.7-foyer-fiscal-deposer-une-piece', 'déposer la pièce'): sc('N18.7-foyer-fiscal-pieces', au_plus_proche=True, raison='pièce déposée : la liste « Foyer fiscal · pièces » (même compte)'),
    ('N18.8-saisie-ecriture-de-paie', 'enregistrer au brouillard'): hors('16:N16.6-fiche-ecriture-brouillard', 'écriture de paie enregistrée au brouillard : fiche d\'une écriture au brouillard, partie 16'),
}


def fenetre_action(p, e):
    n = p['page']; l = lbl(e['libelle'])
    if (n, l) in ACTION:
        return ACTION[(n, l)]
    soc_masson = n.startswith('N18.') and 'societe' in n
    if l == 'déposer' and n.startswith('N18.1'):
        if 'cabinet' in n:
            return sc('R18.2-paie-et-dsn-dsn-deposee', au_plus_proche=True, raison='pièces déposées : l\'onglet « Paie et DSN » avec les pièces de novembre déposées, dessiné pour l\'Atelier Morel (Troc Multimédia n\'a pas cet état)')
        if 'societe' in n:
            return sc('E18.3-remunerations-pieces-et-dsn', raison='pièces déposées : « Rémunérations » de Troc Multimédia avec les pièces et la DSN')
        return sc('N18.5-expert-comptable-remunerations', raison='pièces déposées : « Rémunérations » vu par l\'expert-comptable déclaré')
    if l == 'noter le dépôt' and n.startswith('N18.2'):
        if 'dossier-sans-signataire' in n:
            return sc(n, raison='dossier sans signataire : la DSN ne se note pas, la fenêtre reste ouverte avec son explication')
        if 'cabinet' in n:
            return sc('R18.2-paie-et-dsn-dsn-deposee', au_plus_proche=True, raison='DSN notée : l\'onglet « Paie et DSN » avec la DSN déposée et notée, dessiné pour l\'Atelier Morel')
        if 'societe' in n:
            return sc('E18.3-remunerations-pieces-et-dsn', raison='DSN notée : « Rémunérations » de Troc Multimédia avec la DSN')
        return sc('N18.5-expert-comptable-dsn-notee', raison='DSN notée par l\'expert-comptable déclaré : page dessinée pour ce cas')
    if l == 'noter le rejet':
        return sc('R18.2-paie-et-dsn-dsn-rejetee', au_plus_proche=True, raison='rejet noté : l\'onglet « Paie et DSN » avec la DSN rejetée, dessiné pour l\'Atelier Morel (même compte)')
    if l == 'envoyer la demande':
        return hors('15:N15.2-nouvelle-demande', 'demande des variables envoyée : l\'échange « Paie » du dossier, parties 15')
    if l in ('déposer la décision',):
        if 'cabinet' in n:
            return sc('R18.3-juridique-comptes-approuves', au_plus_proche=True, raison='décision déposée : la page « Juridique » avec la décision des associés déposée (Atelier Morel), dessinée pour un autre compte et un autre dossier du cabinet')
        return sc('E18.4-associes-et-dividendes-reglages-et-decisions', au_plus_proche=True, raison='décision déposée : « Associés et dividendes » avec la décision déposée (SAS Atelier Morel), même côté société')
    if l == 'saisir l’écriture':
        if 'cabinet' in n:
            return sc('N18.9-ecriture-d-affectation-et-de-distribution', au_plus_proche=True, raison='« Saisir l\'écriture » ouvre l\'écriture d\'affectation et de distribution proposée (fenêtre dessinée pour l\'Hôtel des Tilleuls, même compte)')
        return dess('Écriture d’affectation et de distribution proposée (vue de la société)', 'aucune page de la société ne montre l\'écriture proposée ; la fenêtre n\'existe que dans l\'espace du cabinet')
    if l == 'noter' and n.startswith('N18.3'):
        if 'cabinet' in n:
            return sc('R18.3-juridique-distribution', au_plus_proche=True, raison='paiement et 2777 notés : la page « Juridique » de l\'Hôtel des Tilleuls montre dividendes payés et 2777 déposées (même compte)')
        return sc('E18.4-associes-et-dividendes-distribution-et-2777', au_plus_proche=True, raison='paiement et 2777 notés : « Associés et dividendes · distribution et 2777 » (Hôtel des Tilleuls), même côté société')
    return None


def contenu(p, e):
    n = p['page']; l = lbl(e['libelle']); c = lbl(ctx(p, e)); cab = p['sp'] == 'cab'
    cle = e['cle']
    code_ctx = re.match(r'^(\d{4}) ', ctx(p, e))
    dcode = code_ctx.group(1) if code_ctx else None
    # ---- fermer / annuler d'une fenêtre ou d'un écran
    if cle == 'contenu|annuler|' and n == 'N18.8-saisie-ecriture-de-paie':
        return sc('R18.2-paie-et-dsn-dsn-a-deposer', au_plus_proche=True, raison='« Annuler » la saisie : retour à l\'onglet « Paie et DSN » d\'où elle s\'ouvre (même compte, même dossier)')
    # ---- onglets de dossier
    if cle in ('contenu|paie et dsn|', 'contenu|juridique|', 'contenu|conseil et is|'):
        onglet = {'contenu|paie et dsn|': 'paie', 'contenu|juridique|': 'juridique', 'contenu|conseil et is|': 'conseil'}[cle]
        code = dossier(p)
        q = atterrir_onglet(p, onglet, code)
        if q is None:
            return dess('Onglet « %s » d\'un dossier' % e['libelle'], 'aucune page ne montre cet onglet')
        qs = dossier(q) == code
        raison = 'onglet « %s » du dossier %s : ' % (e['libelle'], code)
        if qs and meme_compte(q['compte'], p['compte']):
            raison += 'page du même compte et du même dossier'
        elif qs:
            raison += 'page du même dossier dessinée pour un autre compte du cabinet (Autre exemple)'
        else:
            raison += 'cet onglet n\'est pas dessiné pour ce dossier : la page de l\'onglet la plus proche (au plus proche)'
        d = sc(q['page'], raison=raison)
        if not (qs and meme_compte(q['compte'], p['compte'])):
            d['au_plus_proche'] = True
        return d
    # ---- fil Dossiers (fil d'Ariane)
    if cle == 'contenu|dossiers|':
        return hors('13:R13.3-dossiers-proprietaire' if role_cab(p['compte']) == 'proprietaire' else '13:R13.3-dossiers-membre',
                    'fil d\'Ariane « Dossiers » : la liste des dossiers du cabinet, dessinée en partie 13')
    return None




def echanges_hors(p, code):
    if role_cab(p['compte']) == 'proprietaire':
        m = {'0427': '15:R15.1-echanges-du-dossier', '0512': '15:R15.1-echanges-consultation', '0633': '15:R15.1-echanges-sans-echange', '0702': '15:R15.1-echanges-proprietaire-en-lecture'}
    else:
        m = {'0427': '15:R15.1-echanges-sans-paie', '0512': '15:R15.1-echanges-consultation', '0633': '15:R15.1-echanges-sans-echange', '0702': '15:R15.1-echanges-proprietaire-en-lecture'}
    if p['compte'].startswith('SV'):
        m['0427'] = '15:R15.1-echanges-gestionnaire-de-paie'
    return m.get(code, '15:R15.1-echanges-du-dossier')


def carte(p, e):
    """« Ouvrir » d'une carte de l'« À faire » ou d'une ligne de dossier de l'accueil du cabinet."""
    c = lbl(ctx(p, e))
    m = re.search(r'\b(0\d{3})\b', ctx(p, e))
    code = m.group(1) if m else None
    R = 'carte « %s » de l\'accueil : ' % ' '.join(ctx(p, e).split()[:6])
    if 'pièces à traiter' in c:
        t = {'0427': '16:R16.3-pieces-tenue-par-mon-cabinet', '0655': '16:R16.3-pieces-tenue-dans-piliqi', '0702': '16:R16.3-pieces-sans-signataire'}.get(code, '16:R16.3-pieces-tenue-par-mon-cabinet')
        if 'assistante' in c:
            t = '16:R16.3-pieces-assistante'
        return hors(t, R + 'l\'onglet « Pièces » du dossier %s, dessiné en partie 16' % code)
    if 'opérations bancaires' in c:
        t = {'0655': '16:R16.4-banque-tenue-dans-piliqi', '0512': '16:R16.4-banque-non-partagee'}.get(code, '16:R16.4-banque-tenue-par-mon-cabinet')
        return hors(t, R + 'l\'onglet « Banque » du dossier %s, dessiné en partie 16' % code)
    if 'charges à valider' in c:
        t = {'0633': '14:R14.2-charges-collaboratrice', '0702': '14:R14.2-charges-sans-signataire', '0641': '14:R14.2-charges-sans-report-du-credit'}.get(code, '14:R14.2-charges-collaboratrice')
        return hors(t, R + 'l\'onglet « Charges » du dossier %s, dessiné en partie 14' % code)
    if 'préparer la tva' in c:
        return hors('17:R17.1-tva-a-preparer', R + 'l\'onglet « TVA » du dossier %s, dessiné en partie 17 (état « à préparer »)' % code)
    if 'crédit de tva' in c:
        return hors('17:R17.1-tva-trimestrielle-marge-et-ventes-dans-l-union', R + 'l\'onglet « TVA » de Troc Multimédia, dessiné en partie 17')
    if 'partage de la banque' in c:
        return hors('16:R16.4-banque-non-partagee', R + 'l\'onglet « Banque » de l\'Hôtel des Tilleuls, banque non partagée (partie 16)')
    if 'programmer l’approbation' in c:
        q = atterrir_onglet(p, 'juridique', code)
        d = sc(q['page'], raison=R + 'l\'onglet « Juridique » du dossier %s : page de la partie la plus proche (%s)' % (code, 'même dossier' if dossier(q) == code else 'autre dossier'))
        if dossier(q) != code or not meme_compte(q['compte'], p['compte']):
            d['au_plus_proche'] = dossier(q) != code
        return d
    if 'dsn de novembre à déposer' in c:
        q = PAGES['R18.2-paie-et-dsn-dsn-a-deposer'] if code == '0427' else (atterrir_onglet(p, 'paie', code))
        d = sc(q['page'], raison=R + 'l\'onglet « Paie et DSN » avec la DSN de novembre à déposer (dossier %s) : %s' % (code, 'même dossier, état « à déposer »' if code == '0427' and dossier(q) == code else 'la page « Paie et DSN » la plus proche'))
        if dossier(q) != code:
            d['au_plus_proche'] = True
        return d
    if 'inviter le dr a. k.' in c:
        return hors('13:R13.3-inviter-sur-piliqi', R + 'inviter le Dr A. K. sur PILIQI, fenêtre dessinée en partie 13')
    if 'invitation' in c and ('expire' in c or 'non activée' in c) and 'siren' in c and 'établissement' not in c and 'invitation envoyée le' not in c.split('siren')[0][:5]:
        return hors('13:R13.3-dossiers-proprietaire', R + 'les invitations envoyées, dans la liste des dossiers (partie 13)')
    if 'lettre' in c and 'mission' in c and 'signer' in c:
        return hors('17:N17.6-lettre-de-mission-signer-pour-le-cabinet', R + 'lettre de mission à signer pour le cabinet, partie 17')
    if 'clôture définitive' in c:
        return hors('17:N17.1-cloture-etape-6-cloture-definitive', R + 'étape 6 de la clôture, partie 17')
    if 'vigilance' in c:
        return dess('Revue annuelle de la vigilance d\'un dossier', 'aucune page ne montre la revue de vigilance d\'un dossier')
    if 'inventaire de fin d’exercice' in c:
        return hors('17:N17.1-cloture-etape-3-inventaire-et-extournes', R + 'étape 3 de la clôture (inventaire et extournes), partie 17')
    if 'siren' in c or 'n’a pas de signataire' in c:
        # ligne de dossier
        if 'n’a pas de signataire' in c:
            return hors('16:R16.1-synthese-sans-signataire', R + 'synthèse du dossier Maison Ferrand sans signataire, partie 16')
        if code == '0388':
            return hors('13:R13.3-dossier-equipe-proposee', R + 'dossier du Dr A. K. (demande de lien reçue), partie 13')
        q = atterrir_dossier(p, code)
        if q is not None and meme_compte(q['compte'], p['compte']):
            return sc(q['page'], raison=R + 'dossier %s : page du même compte la plus proche de son premier écran' % code)
        if code == '0719':
            return hors('13:R13.3-inviter-sur-piliqi', R + 'dossier de la Boulangerie des Quais (invitation envoyée), partie 13')
        t = HORS_SYNTHESE.get(code)
        return hors(t, R + 'dossier %s : synthèse dessinée en partie 16 (aucune page de la partie pour ce compte)' % code)
    return None


def ouvrir(p, e):
    n = p['page']; c = lbl(ctx(p, e))
    if n.startswith('R18.2-') and ('cdi' in c or 'président' in c):
        return hors('21:R21.2-222-paie-et-dsn-pieces-d-un-salarie', 'pièces d\'un salarié (bulletins, ZIP) : écran dessiné en partie 21')
    if n.startswith('R18.4-'):
        m = re.match(r'^(\d{4}) ', ctx(p, e))
        code = m.group(1)
        q = atterrir_onglet(p, 'juridique', code)
        d = sc(q['page'], raison='ligne du dossier %s : son onglet « Juridique » (%s)' % (code, 'page du même dossier' if dossier(q) == code else 'page la plus proche'))
        if dossier(q) != code:
            d['au_plus_proche'] = True
        return d
    if n.startswith('E18.1-') and ('bulletins' in c or 'journal de paie' in c or 'fichier de la dsn' in c):
        return dess('Aperçu d\'une pièce de paie déposée (bulletins, journal de paie, fichier de la DSN)', 'aucune page ne montre l\'aperçu d\'une pièce de paie déposée')
    if n.startswith('E18.2-'):
        return dess('Aperçu d\'un document juridique déposé (récépissé de dépôt, procès-verbal)', 'aucune page ne montre l\'aperçu d\'un document déposé')
    if n.startswith('N18.7-') or n.startswith('Q18.4-'):
        return dess('Aperçu d\'une pièce du foyer fiscal (avis, déclaration, IFU)', 'aucune page ne montre l\'aperçu d\'une pièce du foyer fiscal')
    if n.startswith('F18.2-'):
        return carte(p, e)
    return None


def build(p, e):
    z = e['zone']; cle = e['cle']; l = lbl(e['libelle']); n = p['page']
    if z == 'menu':
        return menu_dec(p, e)
    if z == 'fenetre':
        if l in ('fermer', 'annuler'):
            return res_fenetre(p, e)
        return fenetre_action(p, e)
    if cle == 'contenu|ouvrir|':
        return ouvrir(p, e)
    if cle == 'contenu|ouvrir|docview':
        return dess('Aperçu d\'un document juridique déposé (récépissé de dépôt, procès-verbal)', 'aucune page ne montre l\'aperçu d\'un document déposé')
    if l == 'ouvrir le compte rendu':
        return dess('Aperçu du compte rendu d\'une DSN (PDF)', 'aucune page ne montre l\'aperçu du compte rendu d\'une DSN')
    if l in ('ouvrir la décision', 'ouvrir le récépissé'):
        return dess('Aperçu d\'un document juridique déposé (récépissé de dépôt, procès-verbal)', 'aucune page ne montre l\'aperçu d\'un document déposé')
    if l == 'ouvrir les échanges':
        m = re.search(r'\b(0\d{3})\b', ctx(p, e))
        code = m.group(1) if m else None
        return hors(echanges_hors(p, code), 'carte d\'échange du dossier %s : les échanges du dossier, dessinés en partie 15' % code)
    if l == 'ouvrir l’échange « paie »':
        return hors('15:R15.1-echanges-gestionnaire-de-paie' if p['compte'].startswith('SV') else '15:R15.1-echanges-du-dossier', 'l\'échange « Paie » du dossier, dessiné en partie 15')
    if l == 'demander les variables à j. morel':
        return sc('N18.4-cabinet-demander-les-variables-du-mois', au_plus_proche=True, raison='fenêtre « Demander les variables de décembre » : dessinée pour Troc Multimédia (même compte ou autre compte du cabinet, autre dossier)')
    if l == 'demander les variables à j. masson':
        return dess('Fenêtre « Demander les variables de décembre » vue par l\'expert-comptable déclaré', 'la fenêtre existe seulement dans l\'espace du cabinet (N18.4-cabinet) ; côté société/expert-comptable déclaré elle n\'est pas dessinée')
    if l == 'relancer':
        return dess('Relance de la demande de variables envoyée (échange « Paie »)', 'aucune page ne montre la relance envoyée')
    if l == 'noter le dépôt de la dsn':
        if p['sp'] == 'cab':
            return sc('N18.2-cabinet-noter-le-depot-de-la-dsn', au_plus_proche=(dossier(p) != '0655'), raison='fenêtre « Noter le dépôt de la DSN » dessinée pour Troc Multimédia (Sarah V.)')
        if p['compte'].startswith('JP'):
            return sc('N18.2-expert-comptable-noter-le-depot-de-la-dsn', raison='fenêtre « Noter le dépôt de la DSN » de l\'expert-comptable déclaré')
        return sc('N18.2-societe-noter-le-depot-de-la-dsn', raison='fenêtre « Noter le dépôt de la DSN » côté société (Troc Multimédia)')
    if l == 'déposer les pièces de paie':
        if p['sp'] == 'cab' and dossier(p) == '0427':
            return sc('R18.2-paie-et-dsn-depot-remplace', raison='les pièces de novembre sont déjà déposées (26/11) : la fenêtre « Déposer en remplaçant le précédent » dessinée pour l\'Atelier Morel')
        if p['sp'] == 'cab':
            return sc('N18.1-cabinet-deposer-les-pieces-de-paie', au_plus_proche=(dossier(p) != '0655'), raison='fenêtre « Déposer les pièces de paie » dessinée pour Troc Multimédia (Sarah V.)')
        if p['compte'].startswith('JP'):
            return sc('N18.1-expert-comptable-deposer-les-pieces-de-paie', raison='fenêtre « Déposer les pièces de paie » de l\'expert-comptable déclaré')
        return sc('N18.1-societe-deposer-les-pieces-de-paie', raison='fenêtre « Déposer les pièces de paie » côté société (Troc Multimédia)')
    if l == 'noter une distribution':
        if p['sp'] == 'cab':
            return sc('R18.3-juridique-fenetre-distribution', raison='fenêtre « Noter une distribution » dessinée pour l\'Hôtel des Tilleuls')
        if p['compte'].startswith('JP'):
            return dess('Fenêtre « Noter une distribution » vue par l\'expert-comptable déclaré', 'fenêtre dessinée seulement dans l\'espace du cabinet et pour le propriétaire de la société (décision et distribution)')
        return sc('N18.3-societe-deposer-une-decision', raison='côté société, la distribution se note dans la fenêtre « Déposer une décision signée » (dividende de l\'associé), dessinée pour Troc Multimédia')
    if l == 'déposer une décision signée':
        if p['sp'] == 'cab':
            return sc('N18.3-cabinet-deposer-une-decision-et-noter-une-distribution', raison='fenêtre « Déposer une décision signée » dessinée pour Troc Multimédia')
        if p['compte'].startswith('JP'):
            return dess('Fenêtre « Déposer une décision signée » vue par l\'expert-comptable déclaré', 'fenêtre dessinée seulement dans l\'espace du cabinet et pour le propriétaire de la société')
        return sc('N18.3-societe-deposer-une-decision', raison='fenêtre « Déposer une décision signée » côté société (Troc Multimédia)')
    if l == 'noter une formalité':
        if p['sp'] == 'cab':
            return sc('R18.3-juridique-fenetre-formalite', raison='fenêtre « Noter une formalité » dessinée pour l\'Atelier Morel (juriste Marc L.)')
        return dess('Fenêtre « Noter une formalité » côté société', 'la fenêtre n\'est dessinée que dans l\'espace du cabinet ; côté société « Juridique » (E18.2) elle manque')
    if l.startswith('programmer l’approbation des comptes'):
        return sc('R18.3-juridique-fenetre-programmer', raison='fenêtre « Programmer l\'approbation des comptes » dessinée pour Mobile Express')
    if l == 'noter la':
        pass
    if cle == 'contenu|noter la|':
        if p['sp'] == 'cab':
            return sc('N18.3-cabinet-noter-le-paiement-et-la-2777', raison='fenêtre « Noter le paiement et la 2777 » dessinée pour Troc Multimédia')
        return dess('Fenêtre « Noter le paiement et la 2777 » vue par l\'expert-comptable déclaré', 'fenêtre dessinée seulement pour le propriétaire de la société et dans l\'espace du cabinet')
    if l == 'modifier les réglages':
        return dess('Réglages juridiques de la société en modification (associé unique, délai d\'approbation)', 'aucune page ne montre la modification des réglages juridiques d\'une société')
    if l == 'enregistrer les réglages':
        return sc(n, raison='réglages enregistrés : la même page (l\'état enregistré est celui dessiné)')
    if l == 'enregistrer l’estimation':
        return sc('R18.1-conseil-et-is-estimation-preparee', au_plus_proche=(n != 'R18.1-conseil-et-is-estimation-preparee'), raison='estimation enregistrée : la page « estimation préparée »')
    if l == 'remettre au client':
        return sc('R18.1-conseil-et-is-estimation-remise', au_plus_proche=(dossier(p) != '0427'), raison='estimation remise au client : la page « estimation remise » de l\'Atelier Morel')
    if l == 'télécharger en pdf':
        return dict(decision='affichage', raison='téléchargement du fichier PDF de l\'estimation que la page montre déjà ; aucun autre écran')
    if l == 'modifier les notes':
        return dess('Notes de conseil en cours de modification' if n.startswith('R18.1') else 'Notes du foyer fiscal en cours de modification', 'aucune page ne montre la modification des notes')
    if l == 'ouvrir le dossier':
        return hors('16:R16.1-synthese-sans-signataire', 'dossier Maison Ferrand sans signataire : sa synthèse (même état), partie 16')
    if l == 'composer l’équipe':
        return hors('13:N13.2-equipe-du-dossier', 'composer l\'équipe d\'un dossier : fenêtre dessinée en partie 13')
    if l == 'accepter':
        return hors('13:R13.3-dossier-equipe-proposee', 'accepter la demande de lien du Dr A. K. : le dossier avec l\'équipe proposée, partie 13')
    if l == 'refuser':
        return dess('Demande de lien du Dr A. K. refusée', 'aucune page ne montre l\'état après refus d\'une demande de lien (même décision qu\'en partie 17)')
    if l == 'voir la fiche':
        return hors('13:N13.1-fiche-d-un-membre', 'fiche d\'un membre (qualité déclarée à vérifier), partie 13')
    if l == 'noter la date':
        return hors('13:R13.3-dossier-lien-termine', 'dossier de Café Rivoli, lien terminé : partie 13')
    if l == 'échéancier':
        return hors('17:R17.5-echeancier-chef-de-mission' if p['compte'].startswith('PR') else '03:E3.13-echeancier-sans-jour-de-depot', 'échéancier du cabinet, dessiné dans une autre partie')
    if l == 'ouvrir l’administration de la société':
        return hors('11:E11.5-accueil-de-la-societe', 'administration de la société du cabinet : tableau de bord d\'une société, dessiné en partie 11 (celui de Cabinet Exemple comme société n\'est pas dessiné)')
    if l == 'nouveau dossier':
        return hors('13:R13.3-nouveau-dossier', '« Nouveau dossier » : fenêtre dessinée en partie 13')
    if l == 'ouvrir l’« à faire » de l’accueil':
        return sc('F18.2-R15.2-a-faire-du-cabinet', raison='« À traiter » n\'existe plus : son contenu est dans l\'« À faire » de l\'accueil (même compte)')
    if l == 'donner mon accord':
        return sc('F18.14-E17.1-declarations-accord-donne-et-prelevement-prevu', raison='accord donné : la page « Déclarations · accord donné, prélèvement prévu » (même compte)')
    if l == 'poser une question' and n.startswith('F18.14'):
        return sc('F18.9-F17.22-F15.6-098-poser-une-question', raison='fenêtre « Poser une question sur cet écran » (même compte)')
    if l == 'poser une question sur cet écran':
        return sc(n, raison='ouvre la fenêtre déjà dessinée sur cette page')
    if l == 'saisir l’écriture de paie':
        return sc('N18.8-saisie-ecriture-de-paie', raison='fenêtre « Saisir l\'écriture de paie » (même compte, même dossier)')
    if l == 'tout voir':
        return hors('17:R17.5-echeancier-chef-de-mission', 'prochaines échéances du dossier : échéancier, partie 17')
    if l == 'voir tous les contrôles':
        if p['sp'] == 'cab':
            return hors('17:R17.2-controles', 'contrôles du dossier (onglet « Contrôles »), partie 17')
        return hors('17:N17.9-controles-de-la-comptabilite-proprietaire', 'contrôles de la comptabilité vus par le propriétaire de la société, partie 17')
    if l == 'voir les 5 en attente':
        return hors('15:E15.2-089-a-faire', 'ce que le cabinet attend de la société : « À faire de Mon cabinet », partie 15')
    if l == 'répondre':
        return hors('15:E15.3-090-messages', 'répondre au cabinet : les fils de « Messages de Mon cabinet », partie 15')
    if l in ('envoyer les variables de décembre', 'envoyer les variables de décembre par l’échange « paie »'):
        return sc('N18.4-societe-variables-du-mois', raison='variables envoyées par l\'échange « Paie » : la page « variables de décembre » (Troc Multimédia)')
    if cle == 'contenu|ouvrir la paie|go':
        return sc('E18.1-paie-pieces-deposees-et-dsn-a-deposer', raison='la paie faite par le cabinet : « Mon cabinet › Paie » du même compte')
    if l == 'nouvelle écriture':
        return sc(n, raison='ouvre la fenêtre de saisie déjà dessinée sur cette page')
    if l == 'figer novembre':
        return hors('11:N11.2-figer-un-mois', 'fenêtre « Figer novembre » : dessinée en partie 11 (mêmes écrans pour la comptabilité d\'un dossier tenu par le cabinet)')
    if l == 'enregistrer au brouillard':
        return hors('16:N16.6-fiche-ecriture-brouillard', 'écriture de paie enregistrée au brouillard : fiche d\'une écriture au brouillard, partie 16')
    if l == 'noter une échéance':
        return dess('Fenêtre « Noter une échéance » du foyer fiscal', 'aucune page ne montre la saisie d\'une échéance du foyer fiscal')
    if l == 'déposer une pièce':
        return sc('N18.7-foyer-fiscal-deposer-une-piece', raison='fenêtre « Déposer une pièce » du foyer fiscal (même compte)')
    if l == 'mettre fin au lien':
        return hors('13:R13.3-mettre-fin-au-lien', 'fin du lien avec un client : fenêtre dessinée en partie 13')
    if l == 'voir l’écriture':
        return sc(n, raison='ouvre la fenêtre de l\'écriture proposée déjà dessinée sur cette page')
    if l == 'noter un dépôt':
        return hors('17:N17.10-noter-un-depot-fenetre-expert-comptable-declare', 'fenêtre « Noter un dépôt » de l\'expert-comptable déclaré, partie 17')
    if l == 'noter le nouveau dépôt':
        return sc('N18.2-cabinet-noter-le-depot-de-la-dsn', au_plus_proche=True, raison='fenêtre « Noter le dépôt de la DSN » dessinée pour Troc Multimédia (même compte)')
    if l == 'télétransmettre la dsn':
        return dess('DSN télétransmise par PILIQI (option a de la question Q18.2)', 'option a non appliquée : aucune page ne montre la DSN télétransmise')
    r = contenu(p, e)
    return r


TABS = {'synthèse': 'synthese', 'fiche': 'fiche', 'conseil et is': 'conseil', 'paie et dsn': 'paie', 'juridique': 'juridique'}
TAB_HORS = {'pièces': '16:R16.3-pieces-tenue-par-mon-cabinet', 'ventes et achats': '14:R14.1-journal-ventes', 'charges': '14:R14.2-charges-collaboratrice',
             'banque': '16:R16.4-banque-tenue-par-mon-cabinet', 'écritures': '16:R16.5-ecritures-brouillards', 'comptes': '16:R16.6-comptes-balance',
             'tva': '17:R17.1-tva-a-preparer', 'contrôles': '17:R17.2-controles', 'mission': '17:R17.4-mission-chef-de-mission',
             'échanges': '15:R15.1-echanges-du-dossier'}


def onglet_override(p, e):
    """Onglet de dossier que le moteur a mis en « affichage » faute de page du même compte : un onglet change d'écran, il mène à l'onglet dessiné ailleurs."""
    d = e['decision']
    if e['zone'] != 'contenu' or p['sp'] != 'cab':
        return None
    if d.get('action') == 'hors' and lbl(e['libelle']) in TAB_HORS and d.get('motif', '').startswith('onglet ou filtre dont l\'état est dessiné'):
        return hors(TAB_HORS[lbl(e['libelle'])], 'onglet « %s » du dossier : écran dessiné dans une autre partie (cible unique pour tous les dossiers, à relire)' % e['libelle'])
    if d.get('action') != 'affichage' or not d.get('motif', '').startswith('onglet ou filtre dont aucune page ne montre'):
        return None
    l = lbl(e['libelle'])
    if l in TABS:
        q = atterrir_onglet(p, TABS[l], dossier(p))
        if q is None or q['page'] == p['page']:
            return None
        same = dossier(q) == dossier(p)
        d = sc(q['page'], raison='onglet « %s » du dossier %s : %s' % (e['libelle'], dossier(p), 'page du même dossier' if same else 'cet onglet n\'est pas dessiné pour ce dossier : la page de l\'onglet la plus proche (autre dossier)'))
        if not same:
            d['au_plus_proche'] = True
        return d
    if l in TAB_HORS:
        return hors(TAB_HORS[l], 'onglet « %s » du dossier : écran dessiné dans une autre partie (même cible que les autres pages du dossier)' % e['libelle'])
    return None


def main():
    elements = []
    inconnus = []
    for p in inv['pages']:
        for e in p['elements']:
            if e['zone'] == 'note':
                continue
            if e['decision']['etat'] == 'decide':
                o = onglet_override(p, e)
                if o is not None:
                    x = dict(page=p['page'], index=e['i'], libelle=e['libelle'])
                    x.update(o)
                    elements.append(x)
                continue
            d = build(p, e)
            if d is None:
                inconnus.append((p['page'], e['i'], e['libelle'], e['cle']))
                continue
            # cas particuliers
            if e['cle'] == 'fenetre|noter le dépôt|' and 'dossier-sans-signataire' in p['page']:
                d = sc(p['page'], raison='dossier sans signataire : la DSN ne se note pas, la fenêtre reste ouverte avec son explication')
            x = dict(page=p['page'], index=e['i'], libelle=e['libelle'])
            x.update(d)
            elements.append(x)
    for q in inconnus:
        print('INCONNU', q)
    print(len(elements), 'décisions ;', len(inconnus), 'inconnus')
    out = dict(partie='18', commencer=COMMENCER, regles=[], elements=elements)
    json.dump(out, open(os.path.join(HERE, '..', 'decisions.json'), 'w'), ensure_ascii=False, indent=1)


COMMENCER = 'R18.1-conseil-et-is-estimation-preparee'

if __name__ == '__main__':
    main()
