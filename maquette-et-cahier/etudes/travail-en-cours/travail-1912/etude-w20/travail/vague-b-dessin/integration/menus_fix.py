"""Vague B : entrées de menu qui, sans décision dans la partie, menaient à la page d'une autre société (« Autre exemple ») ou
nulle part alors que la même société a la page dans la même partie (relier.py ne relie qu'entre parties). (décision de Claude,
option recommandée). Idempotent. Usage : python3 -I menus_fix.py [--ecrire]"""
import contextlib
import io
import re
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'
I = R + 'etude-w20/travail/vague-b-dessin/integration/'
sys.path.insert(0, I)
sys.path.insert(0, R + 'maquette-cliquable/moteur/')
ECRIRE = '--ecrire' in sys.argv
sys.argv = sys.argv[:1]
with contextlib.redirect_stdout(io.StringIO()):
    import liens_wb as LW
decisions = LW.decisions

FAJ = '24:N24.1-abonnement-fonction-ajoutee'
A80 = '24:N24.1-abonnement-place-a-80'
PLE = '24:N24.1-abonnement-place-au-dela'
EC_PLEINE = {'C23-depot-refuse-place-pleine', 'C23b-depot-refuse-place-pleine-espace-de-la-societe',
             'W30-alerte-place-pleine-envoi-du-comptable'}
RETIRE = {'C20-charges-apres-retrait', 'C21-tva-apres-retrait', 'C22-comptabilite-apres-retrait'}
AFAIRE = '24:N24.14-a-faire-cabinet-attend-votre-lien'
# écrans nouveaux dont le menu reprend, entrée par entrée, les décisions de leur page modèle (même compte, même partie)
MODELES = {'25:N25.16-avoir-d-une-commission-remboursee': '25:N25.16-avoir-de-piliqi',
           '25:N25.16-commissions-totaux-du-mois': '25:N25.2-tableau-de-bord-operateur',
           '25:N25.16-commissions-liste-du-mois': '25:N25.2-tableau-de-bord-operateur',
           '25:N25.7-a-traiter-commissions': '25:N25.2-tableau-de-bord-operateur',
           '23:N23.1-compte-branche-cayenne': '23:N23.1-compte-branche',
           '23:N23.6-fenetre-brancher-case-cochee': '23:N23.1-compte-branche'}
T = []


def sans_compteur(lib):
    return re.sub(r' \d+$', '', lib)


for page, modele in MODELES.items():
    nn, pg = page.split(':')
    mn, mp = modele.split(':')
    pages, fin, _ = LW.partie(nn)
    mpages, mfin, _ = LW.partie(mn)
    par_lib = {}
    for e in mpages[mp]['elements']:
        if e['zone'] == 'menu':
            par_lib.setdefault(sans_compteur(e['libelle']), mfin[mp][e['i']])
    actifs = {sans_compteur(x) for x in pages[pg]['menu_actif']}
    for e in pages[pg]['elements']:
        if e['zone'] != 'menu' or (page, e['i']) in {(a, b) for a, b, _, _, _ in LW.T}:
            continue
        lib = sans_compteur(e['libelle'])
        d = par_lib.get(lib)
        if lib in actifs:
            cible = 'affichage'
        elif page == '25:N25.7-a-traiter-commissions' and lib == 'Abonnements':
            cible = '25:N25.16-commissions-totaux-du-mois'
        elif d and d['action'] == 'hors' and d.get('cible_hors'):
            cible = d['cible_hors']
        elif not d or d['action'] not in ('page', 'affichage'):
            continue
        elif d['action'] == 'affichage':
            cible = modele if lib in {sans_compteur(x) for x in mpages[mp]['menu_actif']} else 'affichage'
        elif d['action'] == 'page':
            cible = '%s:%s' % (mn, d['cible'])
        if cible == page:
            cible = 'affichage'
        if cible != 'affichage':
            cn, cp = cible.split(':', 1)
            if not LW.meme_compte(LW.partie(cn)[0][cp]['compte'], pages[pg]['compte']) and lib != 'Déconnexion':
                continue
        T.append((page, e['i'], e['libelle'], cible, 'entrée de menu, comme sur la page %s' % mp))

# société EI Atelier Lemoine et SARL Boulangerie des Quais : pages de la même société, même espace
NEUVES = sorted(LW.NEUVES) + [AFAIRE, '24:N24.14-refuser-l-invitation-fenetre', '24:N24.14-changer-votre-formule-prendre-la-complete']
for page in NEUVES:
    nn, pg = page.split(':')
    if nn != '24':
        continue
    pages, fin, _ = LW.partie(nn)
    compte, sp = (pages[pg]['compte'] or ''), pages[pg]['sp']
    for e in pages[pg]['elements']:
        if e['zone'] != 'menu':
            continue
        lib, cible, proche = e['libelle'], None, True
        if page not in LW.NEUVES and lib != 'Abonnement':
            continue  # page d'avant : seule l'entrée « Abonnement », nouvelle sur ces pages
        if compte.startswith('RL '):
            if lib == 'Abonnement' and 'Abonnement' not in pages[pg]['menu_actif']:
                cible = LW.FORFAIT
            elif lib == 'Devis' and pg.startswith('C11b'):
                cible = '24:C10-devis-sans-devis-en-ligne'
            elif lib == 'Tableau de bord' and pg.startswith('C10'):
                cible = '24:C11b-etablissement-au-forfait-seul'
        elif compte.startswith('EC ') and sp != 'etab':
            if lib == 'Abonnement' and 'Abonnement' not in pages[pg]['menu_actif']:
                cible = PLE if pg in EC_PLEINE else A80 if pg.startswith('C24') else FAJ
            elif lib == 'Charges' and 'Charges' not in pages[pg]['menu_actif']:
                cible = '24:C20-charges-apres-retrait' if pg in RETIRE else '24:C27-charge-en-attente-de-sa-piece'
            elif lib == 'TVA' and pg in RETIRE and 'TVA' not in pages[pg]['menu_actif']:
                cible = '24:C21-tva-apres-retrait'
            elif lib == 'Tableau de bord' and 'Tableau de bord' not in pages[pg]['menu_actif']:
                cible = (AFAIRE if pg.startswith('N24.14') else
                         '24:W30-alerte-place-pleine-envoi-du-comptable' if pg in EC_PLEINE else '24:C24-a-faire-place-a-80')
        elif compte.startswith('SH ') and lib == 'Abonnement' and 'Abonnement' not in pages[pg]['menu_actif']:
            cible = LW.ACTIF
        if cible:
            T.append((page, e['i'], lib, LW.X(cible) if proche else cible, 'entrée de menu : page de la même société'))


# la carte de la société ou de l'établissement, en tête du menu, mène où mène l'entrée « Tableau de bord » qui la suit
# (relier.py ne le fait que pour une entrée qu'il relie lui-même)
CARTES = []
for page, i, libelle, cible, raison in T + [x for x in LW.T]:
    if libelle != 'Tableau de bord' or cible == 'affichage' or cible == LW.AFF:
        continue
    nn, pg = page.split(':', 1)
    pages = LW.partie(nn)[0]
    for e in pages[pg]['elements'][max(0, i - 2):i]:
        if e['zone'] == 'menu' and 'SIREN' in e['libelle']:
            CARTES.append((page, e['i'], e['libelle'], cible, 'carte de la société : comme l’entrée « Tableau de bord »'))
T += CARTES
# page qui montre le tableau de bord : sa carte le montre aussi
for page in sorted(LW.NEUVES):
    nn, pg = page.split(':', 1)
    pages = LW.partie(nn)[0]
    if 'Tableau de bord' not in pages[pg]['menu_actif']:
        continue
    for e in pages[pg]['elements']:
        if e['zone'] == 'menu' and 'SIREN' in e['libelle']:
            T.append((page, e['i'], e['libelle'], LW.AFF, 'carte de la société : on est sur son tableau de bord'))


# entrée de menu d'un écran nouveau restée « à dessiner » alors que la page modèle la relie : reliée par relier.py
for page in sorted(LW.NEUVES):
    nn, pg = page.split(':', 1)
    pages, fin, _ = LW.partie(nn)
    for e in pages[pg]['elements']:
        if e['zone'] == 'menu' and fin[pg][e['i']]['action'] == 'a_dessiner' and e['libelle'] == 'Paiements':
            T.append((page, e['i'], e['libelle'], ('menu', None), 'entrée de menu : reliée par relier.py'))


def main():
    par = {}
    for page, i, libelle, cible, raison in T:
        if libelle == 'Déconnexion' and cible != 'affichage':  # la page de connexion n'a pas de compte
            nn, pg = page.split(':', 1)
            cn, cp = cible.split(':', 1)
            assert cn == nn
            d = {'decision': 'page', 'cible': cp, 'raison': 'Vague B : ' + raison, 'w20': 'vagueB', 'page': pg, 'index': i,
                 'libelle': libelle, 'w16': 'nouveau'}
        else:
            nn, d = LW.entree(page, i, libelle, cible, raison)
        par.setdefault(nn, {})[(d['page'], d['index'])] = d
    print('entrées de menu posées :', sum(map(len, par.values())), {k: len(v) for k, v in par.items()})
    if ECRIRE:
        for nn, neuves in par.items():
            fd = LW.MOT + 'parties/%s/decisions.json' % nn
            d = LW.lire(fd)
            d['elements'] = [x for x in d.get('elements', []) if (x.get('page'), x.get('index')) not in neuves] + list(neuves.values())
            LW.reecrire(fd, d)
            fw = LW.MOT + 'parties/%s/w20.json' % nn
            w = LW.lire(fw)
            w['entrees'] = [x for x in w['entrees'] if (x['page'], x['index']) not in neuves] + list(neuves.values())
            LW.reecrire(fw, w)
            inv, dec = decisions.charger(nn)
            err = decisions.fusionner(inv, dec)[1]
            assert not err, (nn, err[:5])
        print('écrit :', sorted(par))


main()
