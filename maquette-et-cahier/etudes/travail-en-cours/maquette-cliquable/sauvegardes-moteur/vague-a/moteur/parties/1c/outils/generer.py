"""Écrit parties/1c/decisions.json (menus par table, contenus repris des parties d'origine + décisions à la main)."""
import json, re, sys, collections
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur')
from commun import norm
R = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/1c/'
inv = json.load(open(R + 'inventaire.json'))
pages = {p['page']: p for p in inv['pages']}
rep = json.load(open(R + 'outils/reprise.json'))
P = lambda mm, n: 'images-module-%s-%s' % (mm, n)

regles, elements = [], []

# ------------------------------------------------------------------ MENUS (règle 7 : même compte, sinon « hors »)
E246 = P('24', 'E24.6-a-faire-vue-de-l-administrateur')
HORS_ADMIN = {  # libellé de menu -> écran dessiné pour un autre compte administrateur (autre partie ou autre compte)
    'tableau de bord': ('24:E24.6-a-faire-vue-de-l-administrateur', 'tableau de bord (« À faire ») d\'un administrateur de Mobile Express'),
    'abonnement': ('24:N24.1-abonnement-vue-de-l-administrateur', 'page « Abonnement » en lecture seule d\'un administrateur'),
    'banque': ('11:N11.7-banque-lecture-seule', 'banque de la société en lecture seule (administrateur)'),
    'clôture de l’exercice': ('11:N11.10-lecture-seule', 'clôture de l\'exercice lue par un administrateur'),
    'facture électronique': ('09:N9.1-plateforme-lecture-seule', 'facture électronique en lecture seule (administrateur)'),
    'grand livre': ('11:N11.4-grand-livre-administrateur', 'grand livre lu par un administrateur'),
    'immobilisations': ('11:N11.8-immobilisations-administrateur', 'immobilisations lues par un administrateur'),
    'intégrations': ('23:N23.5-integrations-administrateur', 'intégrations vues par un administrateur'),
    'lettrage': ('11:N11.6-lettrage-lecture-seule', 'lettrage en lecture seule (administrateur)'),
    'messages': ('15:F15.7-090-administrateur', 'messages du cabinet vus par un administrateur'),
    'recettes': ('10:N10.6-recettes-sans-banque', 'recettes d\'un administrateur à portée limitée'),
    'rémunérations': ('21:E21.3-084-remunerations-administrateur-d-une-selection', 'rémunérations vues par un administrateur'),
    'tenue de l’exercice': ('11:N11.1-lecture-seule', 'tenue de l\'exercice lue par un administrateur'),
    'ventes': ('10:N10.6-ventes-portee-limitee', 'ventes d\'un administrateur à portée limitée'),
    'vérification': ('2c:VS1-verification-administrateur-valide', 'vérification de la société, vue d\'un administrateur'),
    'écritures': ('11:N11.2-lecture-seule', 'écritures en lecture seule (administrateur)'),
    'balance': ('11:N11.5-balance', 'balance de la société (dessinée pour le propriétaire)'),
    'fournisseurs': ('04:N4.1-fournisseurs-de-la-societe-administrateur', 'fournisseurs de la société vus par un administrateur'),
    'le dossier vu par le cabinet': ('15:F15.7-098-administrateur', 'le dossier vu par le cabinet, côté administrateur'),
}
CARTE = ('24:E24.6-a-faire-vue-de-l-administrateur', 'carte de la société : son tableau de bord')
# même compte, page de la partie
PAGE_MEME = {
    'LF': {'tableau de bord': E246, 'mo mobile express siren': E246,
           'écritures': P('11', 'N11.2-lecture-seule'), 'grand livre': P('11', 'N11.4-grand-livre-administrateur'),
           'lettrage': P('11', 'N11.6-lettrage-lecture-seule'), 'immobilisations': P('11', 'N11.8-immobilisations-administrateur'),
           'tenue de l’exercice': P('11', 'N11.1-lecture-seule'), 'clôture de l’exercice': P('11', 'N11.10-lecture-seule')},
}
SPECIAL = {  # (initiales, libellé) -> ('page', cible) ou ('hors', cible_hors, raison)
    ('AM', 'mo mobile express siren'): ('page', P('11', 'F11.4-graphiques-et-tva-d-un-administrateur'), 'la carte de la société ouvre son tableau de bord : la page de A. Morel (même compte)'),
    ('CL', 'mo mobile express siren'): ('page', P('21', 'N21.1-donnees-personnelles-compte-sans-acces'), 'la carte de la société ouvre son tableau de bord : la page de C. Lemoine (même compte)'),
    ('NB', 'at atelier morel siren'): ('page', P('24', 'E24.2-societe-suspendue-pour-impaye-administrateur'), 'la carte de la société ouvre son tableau de bord : la page de N. Bernard (même compte)'),
    ('AB', 'tableau de bord'): ('hors', '20:N20.4-carte-comptes-bancaires-a-verifier-administrateur', 'tableau de bord de A. Bernard (même compte), dessiné en partie 20'),
    ('AB', 'mo mobile express siren'): ('hors', '20:N20.4-carte-comptes-bancaires-a-verifier-administrateur', 'carte de la société : tableau de bord de A. Bernard (même compte), dessiné en partie 20'),
    ('LF', 'intégrations'): ('hors', '23:N23.5-integrations-administrateur', 'intégrations vues par un administrateur : écran de A. Bernard (autre compte, règle 7), dessiné en partie 23'),
    ('LF', 'messages'): ('hors', '15:F15.7-090-administrateur', 'messages du cabinet vus par L. Fontaine (même compte), dessinés en partie 15'),
    ('SM', 'banque'): ('hors', '14:E14.4-banque-lecture-seule', 'banque en lecture seule d\'un expert-comptable déclaré (autre compte), partie 14'),
    ('SM', 'justificatifs'): ('hors', '16:N16.1-pieces-expert-comptable-declare', 'pièces (justificatifs) d\'un expert-comptable déclaré (autre compte), partie 16 : candidat à relire'),
    ('SM', 'ma maison ferrand siren'): ('hors', '14:N14.3-bonjour-expert-comptable', 'carte de la société : « Bonjour » de l\'expert-comptable déclaré (autre compte), partie 14'),
    ('SM', 'rémunérations'): ('hors', '18:N18.5-expert-comptable-remunerations', 'rémunérations vues par un expert-comptable déclaré (autre compte), partie 18'),
    ('PR', 'ca cabinet exemple siren'): ('hors', '13:R13.2-accueil-chef-de-mission', 'carte du cabinet : l\'accueil de Paul R. (même compte), dessiné en partie 13'),
    ('PR', 'portefeuille'): ('hors', '13:R13.3-dossiers-membre', 'portefeuille : la liste des dossiers vue par un membre du cabinet (autre membre), partie 13 : candidat à relire'),
    ('PR', 'règles fiscales veille et mises à jour'): ('hors', '03:E3.4-veille-du-cabinet-versions', 'veille et mises à jour du cabinet, dessinée en partie 03 (propriétaire du cabinet)'),
}
cles = collections.OrderedDict()
for p in inv['pages']:
    for e in p['elements']:
        if e['zone'] == 'menu' and e['decision']['etat'] != 'decide':
            cles.setdefault(e['cle'], []).append((p['page'], e))
n_menu = 0
for cle, lst in cles.items():
    _, compte, lib = cle.split('|')
    ini = compte.split()[0]
    if (ini, lib) in SPECIAL:
        s = SPECIAL[(ini, lib)]
        if s[0] == 'page':
            regles.append({'cle': cle, 'decision': 'page', 'cible': s[1], 'raison': s[2]})
        else:
            regles.append({'cle': cle, 'decision': 'hors', 'cible_hors': s[1], 'raison': s[2]})
        continue
    if ini in PAGE_MEME and lib in PAGE_MEME[ini]:
        regles.append({'cle': cle, 'decision': 'page', 'cible': PAGE_MEME[ini][lib],
                       'raison': 'menu : page de la partie du même compte (L. Fontaine) qui montre « %s »' % lib})
        continue
    if lib.endswith(' siren'):
        t, r = CARTE
        regles.append({'cle': cle, 'decision': 'hors', 'cible_hors': t,
                       'raison': 'carte de la société : son tableau de bord ; aucune page de la partie ne le montre pour ce compte (règle 7 : pas la page d\'un autre compte) ; même écran dessiné en partie 24 pour un autre administrateur'})
        continue
    if lib in HORS_ADMIN:
        t, r = HORS_ADMIN[lib]
        regles.append({'cle': cle, 'decision': 'hors', 'cible_hors': t,
                       'raison': 'menu : %s ; aucune page de la partie ne le montre pour ce compte (règle 7 : même compte exigé), écran dessiné ailleurs pour un autre compte du même côté' % r})
        continue
    print('MENU NON TRAITÉ', cle, file=sys.stderr)

# ------------------------------------------------------------------ CONTENU repris des parties d'origine
def cible_de(mm, t, f):
    n = P(mm, t)
    return n if n in pages else None

MAIN = {  # décisions à la main, par (page, index) : (decision, ...) 
}
def el(page, i, lib, dec, raison, **kw):
    d = {'page': page, 'index': i, 'libelle': lib, 'decision': dec, 'raison': raison}
    d.update(kw); elements.append(d)

# 2 / 2b : fenêtres du profil de l'expert-comptable déclaré : la même fenêtre est dessinée pour le propriétaire (même côté)
PROFIL = {
    'Changer le mot de passe': ('2:P4-profil-mot-de-passe', 'fenêtre « Changer le mot de passe », dessinée pour le propriétaire (autre compte du même côté)'),
    'Mettre en service': ('2:P5-profil-2fa-activer', 'fenêtre « Mettre en service la double authentification », dessinée pour le propriétaire (autre compte du même côté)'),
    'Télécharger mes données': ('2b:P16-profil-telecharger-mes-donnees', 'fenêtre « Télécharger mes données », dessinée pour le propriétaire (autre compte du même côté)'),
}
hand = {}
for k, v in rep.items():
    page, i = k.rsplit('|', 1); i = int(i)
    f = v['f']; lib = v['lib']; mm = v['mm']
    if page.endswith('P10-profil-expert-comptable') or page.endswith('P10-profil-expert-comptable-v2'):
        if lib in PROFIL:
            t, r = PROFIL[lib]
            el(page, i, lib, 'hors', r, cible_hors=t); continue
    a = f['action']
    if a == 'page':
        t = cible_de(mm, f['cible'], f)
        raison = 'repris de la partie %s : %s' % (mm, f['motif'])
        if t:
            kw = {'au_plus_proche': True} if f.get('au_plus_proche') else {}
            el(page, i, lib, 'page', raison, cible=t, **kw)
        else:
            el(page, i, lib, 'hors', raison + ' (écran de la partie %s, hors des pages de 1c)' % mm, cible_hors='%s:%s' % (mm, f['cible']))
    elif a == 'hors':
        el(page, i, lib, 'hors', 'repris de la partie %s : %s' % (mm, f['motif']), cible_hors=f['cible_hors'])
    elif a == 'affichage':
        el(page, i, lib, 'affichage', 'repris de la partie %s : %s' % (mm, f['motif']))
    elif a == 'a_dessiner':
        ecran = f['ecran']
        if 'Modifier le fournisseur' in ecran:
            ecran = 'Modification d’un fournisseur de la société (formulaire rempli)'
        el(page, i, lib, 'a_dessiner', 'repris de la partie %s : %s' % (mm, f['motif']), ecran=ecran)
    else:
        hand[(page, i)] = (lib, mm)  # à décider à la main

json.dump({'hand': ['%s|%d|%s' % (k[0], k[1], v[0]) for k, v in hand.items()]}, open(R + 'outils/a-la-main.json', 'w'), ensure_ascii=False, indent=1)
dec = {'partie': '1c', 'commencer': 'images-module-24-E24.6-a-faire-vue-de-l-administrateur', 'regles': regles, 'elements': elements}
exec(open(R + 'outils/manuel.py').read())
json.dump(dec, open(R + 'decisions.json', 'w'), ensure_ascii=False, indent=1)
print(len(regles), 'règles,', len(dec['elements']), 'éléments ; à la main :', len(hand))
