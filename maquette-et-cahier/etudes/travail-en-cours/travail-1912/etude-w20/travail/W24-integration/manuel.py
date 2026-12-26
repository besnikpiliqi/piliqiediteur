"""Lot W24 : liens posés à la main pour les éléments qu'aucun outil ne tranche (journal : jumeaux.py, fond13.py).
Écrit dans parties/NN/w20.json, marquées "w20": "W24-manuel" ; une entrée remplace toute autre entrée du même (page, index)."""
import json
import os
import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/outils')
import integrer as I  # noqa: E402
from commun import famille_du_compte  # noqa: E402

LOT = 'W24-manuel'
E = {}


def pose(nn, page, libelle, d, index=None):
    pg = I.P(nn).pages[page]
    idx = [e['i'] for e in pg['elements'] if e['libelle'] == libelle]
    if index is not None:
        idx = [i for i in idx if i in index]
    assert idx, (nn, page, libelle)
    for i in idx:
        x = dict(d, page=page, index=i, libelle=libelle, w20=LOT, w16='nouveau')
        E.setdefault(nn, []).append(x)


# révision visée au niveau 3 (Claire D.) : chaque feuille est visée ; la feuille dessinée la plus proche est celle visée au niveau 2
pose('17', 'N17.15-revision-de-l-exercice-visee-niveau-3', 'Ouvrir la feuille',
     {'decision': 'page', 'cible': 'N17.13-feuille-maitresse-d-un-cycle-visee-niveau-2', 'au_plus_proche': True,
      'raison': 'W24 : révision visée au niveau 3, chaque feuille maîtresse est visée : la feuille « visée niveau 2 », dessinée pour Paul R. (autre compte du cabinet)'},
     index=range(45, 54))
# « Poser une question » d'une ligne de feuille maîtresse, côté cabinet : la question au client (fenêtre du suivi des pièces)
p17 = I.P('17')
fin17 = I.decisions.fusionner(p17.inv, p17.dec)[0]
for page, pg in p17.pages.items():
    if famille_du_compte(pg['compte']) != 'cabinet':
        continue
    for e in pg['elements']:
        f = fin17.get(page, {}).get(e['i']) or {}
        if e['libelle'] == 'Poser une question' and (f.get('cible') or '').startswith('F17.22-F15.6-098'):
            E.setdefault('17', []).append({'decision': 'hors', 'cible_hors': '14:R14.1-fenetre-poser-une-question', 'candidats_hors': [],
                                           'raison': 'W24 : « Poser une question » sur une ligne de la feuille maîtresse, côté cabinet : la fenêtre « Poser une question » au client, dessinée dans le suivi des pièces (partie 14) ; la fenêtre de la règle de la partie est celle d’une société',
                                           'page': page, 'index': e['i'], 'libelle': e['libelle'], 'w20': LOT, 'w16': 'nouveau'})
# échange « Paie » vu par la gestionnaire de paie (Sarah V.) : comme sur « DSN à déposer »
for nn, page in (('18', 'R18.2-paie-et-dsn-etablissements-employeurs'), ('21', 'R21.2-222-paie-et-dsn-pieces-d-un-salarie')):
    pose(nn, page, 'Ouvrir l’échange « Paie »',
         {'decision': 'hors', 'cible_hors': '15:R15.1-echanges-gestionnaire-de-paie', 'candidats_hors': [],
          'raison': 'W24 : l’échange « Paie » du dossier vu par la gestionnaire de paie, partie 15 (comme sur R18.2-paie-et-dsn-dsn-a-deposer)'})
# nouvelle estimation de l'IS après la remise : l'estimation préparée
pose('18', 'R18.1-conseil-et-is-estimation-remise', 'Préparer une nouvelle estimation',
     {'decision': 'page', 'cible': 'R18.1-conseil-et-is-estimation-preparee', 'au_plus_proche': True,
      'raison': 'W24 : « Préparer une nouvelle estimation » : l’estimation préparée (dessinée pour Paul R., autre compte du cabinet)'})
# fenêtres des pièces d'un salarié (partie 21) : « Fermer » rend la page « Paie et DSN · pièces d'un salarié » d'où elles s'ouvrent
for page in ('R21.2-222-paie-et-dsn-pieces-d-un-salarie-pret', 'N21.11-pieces-d-un-salarie-expire-cabinet', 'N21.11-pieces-d-un-salarie-inconnu-cabinet',
             'N21.11-pieces-d-un-salarie-preparation-cabinet', 'N21.11-pieces-d-un-salarie-saisie-cabinet'):
    pose('21', page, 'Fermer', {'decision': 'page', 'cible': 'R21.2-222-paie-et-dsn-pieces-d-un-salarie',
                                'raison': 'W24 : fermer la fenêtre des pièces d’un salarié : la page « Paie et DSN » d’où elle s’ouvre (même compte)'})

for nn, neuves in E.items():
    fw = os.path.join(I.MOTEUR, 'parties', nn, 'w20.json')
    old = I.lire_json(fw)['entrees'] if os.path.isfile(fw) else []
    cles = {(x['page'], x['index']) for x in neuves}
    garde = [x for x in old if x.get('w20') != LOT and (x['page'], x['index']) not in cles]
    I.ecrire_json(fw, {'partie': nn, 'entrees': neuves + garde})
    print(nn, len(neuves), 'entrées')
