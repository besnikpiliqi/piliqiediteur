"""Aides communes aux générateurs des parties 20 et 20b (décisions de l'agent)."""
import json
import os

RACINE = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/'
G = json.load(open(RACINE + 'parties/_global.json'))


def global_cle(nom):
    """Clé « NN:page » de la page `nom` dans l'index global (None si absente)."""
    for k in G:
        if k.split(':', 1)[1] == nom:
            return k
    return None


def charge(partie):
    return json.load(open(RACINE + f'parties/{partie}/inventaire.json'))


class Decisions:
    def __init__(self, partie, commencer):
        self.partie = partie
        self.commencer = commencer
        self.elements = []
        self.vus = set()

    def _ajoute(self, pg, e, d):
        d.update({'page': pg['page'], 'index': e['i'], 'libelle': e['libelle']})
        self.elements.append(d)
        self.vus.add((pg['page'], e['i']))

    def page(self, pg, e, cible, raison, proche=False):
        d = {'decision': 'page', 'cible': cible, 'raison': raison}
        if proche:
            d['au_plus_proche'] = True
        self._ajoute(pg, e, d)

    def hors(self, pg, e, cible, raison):
        if cible is not None and cible not in G:
            raise SystemExit(f'cible_hors inconnue : {cible} ({pg["page"]} #{e["i"]})')
        self._ajoute(pg, e, {'decision': 'hors', 'cible_hors': cible, 'raison': raison})

    def dessiner(self, pg, e, ecran, raison):
        self._ajoute(pg, e, {'decision': 'a_dessiner', 'ecran': ecran, 'raison': raison})

    def affichage(self, pg, e, raison):
        self._ajoute(pg, e, {'decision': 'affichage', 'raison': raison})

    def ecrire(self, chemin):
        json.dump({'partie': self.partie, 'commencer': self.commencer, 'regles': [], 'elements': self.elements},
                  open(chemin, 'w'), ensure_ascii=False, indent=1)
