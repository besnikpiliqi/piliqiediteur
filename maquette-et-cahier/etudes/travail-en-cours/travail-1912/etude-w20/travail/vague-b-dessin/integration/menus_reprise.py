"""Reprise de la vague B : entrées de menu des écrans nouveaux restées sans destination alors que les pages d'avant du même
compte les relient. Les trois pages des commissions d'Opérateur B reprennent, entrée par entrée, les décisions de la page
d'avant de même compte et de même partie (la file « Gestes à approuver » ou son tableau de bord) ; « Déconnexion » mène à la
connexion ; la carte de la société d'une page qui montre son tableau de bord reste sur place (décision de Claude, option
recommandée). Idempotent. Usage : python3 -I menus_reprise.py [--ecrire]"""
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

OPERATEUR = {'N25.7-a-traiter-commissions': 'N25.7-a-traiter-gestes-a-approuver',
             'N25.16-commissions-totaux-du-mois': 'N25.2-tableau-de-bord-operateur',
             'N25.16-commissions-liste-du-mois': 'N25.2-tableau-de-bord-operateur'}
ENTREES = ('Sociétés', 'Récupérations', 'Ouvertures', 'Attestations', 'Violations et demandes', 'Journal de l’éditeur')


def sans_compteur(lib):
    return re.sub(r' \d+$', '', lib)


def poser(par, pg, nn, e, d, raison):
    d.update(raison='Vague B : ' + raison, w20='vagueB', page=pg, index=e['i'], libelle=e['libelle'], w16='nouveau')
    par.setdefault(nn, {})[(pg, e['i'])] = d


def main():
    par = {}
    pages, fin, dec = LW.partie('25')
    brut = {(x.get('page'), x.get('index')): x for x in dec.get('elements', [])}
    for pg, modele in OPERATEUR.items():
        assert pages[pg]['compte'] == pages[modele]['compte'], (pg, modele)
        par_lib = {sans_compteur(e['libelle']): brut.get((modele, e['i'])) for e in pages[modele]['elements'] if e['zone'] == 'menu'}
        for e in pages[pg]['elements']:
            lib = sans_compteur(e['libelle'])
            if e['zone'] != 'menu' or lib not in ENTREES:
                continue
            m = par_lib[lib]
            assert m and m['decision'] == 'page', (pg, lib, m)
            d = {'decision': 'page', 'cible': m['cible']}
            poser(par, pg, '25', e, d, 'entrée de menu, comme sur la page %s du même compte' % modele)
    pg = 'N25.16-commissions-refus-approbation'
    for e in pages[pg]['elements']:
        if e['zone'] == 'menu' and e['libelle'] == 'Déconnexion':
            poser(par, pg, '25', e, {'decision': 'page', 'cible': 'N25.1-connexion-formulaire'}, 'la déconnexion mène à la connexion')
    pages = LW.partie('24')[0]
    for pg in ('C08-fonction-non-prise-proprietaire', 'C08b-fonction-non-prise-autre-compte'):
        for e in pages[pg]['elements']:
            if e['zone'] == 'menu' and 'SIREN' in e['libelle']:
                poser(par, pg, '24', e, {'decision': 'affichage'}, 'carte de la société : comme l’entrée « Tableau de bord » de la page')
    # « Revenir au modèle » de C12 : lien caché tant qu'aucune case n'a changé ; il remet les cases sans quitter la page. Relié
    # « comme sur la page de départ », il menait à la page d'une autre société et le clic expirait dans l'essai du voile
    pg = 'C12-autorisations-hors-abonnement'
    e = pages[pg]['elements'][45]
    assert e['libelle'] == 'Revenir au modèle', e
    poser(par, pg, '24', e, {'decision': 'affichage'}, 'remet les cases au modèle sans quitter la page')
    print('entrées posées :', {k: len(v) for k, v in par.items()})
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
            inv, dc = decisions.charger(nn)
            err = decisions.fusionner(inv, dc)[1]
            assert not err, (nn, err[:5])
        print('écrit :', sorted(par))


main()
