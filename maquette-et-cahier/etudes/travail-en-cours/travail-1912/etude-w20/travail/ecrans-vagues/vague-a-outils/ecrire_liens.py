"""Écrit lots/W29-liens.json : où vont, dans la maquette cliquable, les liens qui menaient aux pages que W29 retire.

Format de lots/W26a-liens.json (liste de {page, libelle, cible "<partie>:<page>"}), avec en plus la partie, l'index de
l'élément avant le dessin, l'ancienne cible, l'endroit de la décision (règle de la partie, élément, reliure) et la raison.
Chaque entrée est vérifiée sur le moteur (lecture seule) : l'élément existe avec ce libellé et mène aujourd'hui à une page
retirée. Lancer : python3 -I ecrire_liens.py
"""
import json
import sys

M = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/'
SORTIE = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/lots/W29-liens.json'
RETIREES = {'1:A-creation-etape-3', '1:B-cocher-je-vends', '1:C1-refus-caisse-ouverte', '1:C2-refus-mot-de-passe',
            '2:L2-lien-vente', '2:L2-lien-vente-mot-de-passe'}

R_CRE = "l'étape « Votre vente » de la création s'ôte : « Continuer » de l'étape 2 mène au récapitulatif, qui devient l'étape 3 (comptes-et-equipe.md l. 33)"
R_RET_CRE = "le récapitulatif devient l'étape 3 : « Retour » mène à l'étape 2, « Activités » (comptes-et-equipe.md l. 33)"
R_LIEN = "l'étape « Votre vente » de la page du lien s'ôte : « Continuer » de l'étape 4 mène à la confirmation, qui devient l'étape 5 (comptes-et-equipe.md l. 31 et l. 33)"
R_RET_LIEN = "la confirmation devient l'étape 5 : « Retour » mène à l'étape 4, les établissements (comptes-et-equipe.md l. 31 et l. 33)"

LIENS = [
    ('1', 'A-creation', 31, 'Continuer', '1:A-creation-etape-4', 'decisions.json, élément', R_CRE),
    ('1', 'A-creation-etape-4', 30, 'Retour', '1:A-creation', 'decisions.json, élément', R_RET_CRE),
    ('08', 'E8.8-creation-limites-connues', 22, 'Continuer', '1:A-creation-etape-4', 'decisions.json, règle « contenu|continuer| » (cible_hors) et _reliure.json', R_CRE),
    ('08', 'E8.8-creation-premier-hebergement', 22, 'Continuer', '1:A-creation-etape-4', 'decisions.json, règle « contenu|continuer| » (cible_hors) et _reliure.json', R_CRE),
    ('08', 'E8.8-creation-code-68-20-logements', 22, 'Continuer', '1:A-creation-etape-4', 'decisions.json, règle « contenu|continuer| » (cible_hors) et _reliure.json', R_CRE),
    ('08', 'F8.2-creation-code-55-restauration', 22, 'Continuer', '1:A-creation-etape-4', 'decisions.json, règle « contenu|continuer| » (cible_hors) et _reliure.json', R_CRE),
    ('12', 'E12.6-limites-occasion', 32, 'Continuer', '1:A-creation-etape-4', 'decisions.json, élément (cible_hors) et _reliure.json', R_CRE),
    ('2', 'L1-lien-diffusion-partielle', 1, 'Continuer', '2:L3-lien-confirmation', 'decisions.json, règle « contenu|continuer| »', R_LIEN),
    ('2', 'L1-lien-etablissements', 2, 'Continuer', '2:L3-lien-confirmation', 'decisions.json, règle « contenu|continuer| »', R_LIEN),
    ('2', 'L1-lien-avertissement', 1, 'Continuer', '2:L3-lien-confirmation', 'decisions.json, règle « contenu|continuer| »', R_LIEN),
    ('2', 'L3-lien-confirmation', 5, 'Retour', '2:L1-lien-etablissements', 'decisions.json, élément', R_RET_LIEN),
    ('2', 'L3-lien-case-non-cochee', 5, 'Retour', '2:L1-lien-etablissements', 'decisions.json, élément', R_RET_LIEN),
    ('2', 'L3-lien-trop-de-courriers', 5, 'Retour', '2:L1-lien-etablissements', 'decisions.json, élément', R_RET_LIEN),
    ('2b', 'L1-lien-avertissement-v2', 1, 'Continuer', '2:L3-lien-confirmation', 'decisions.json, élément (cible_hors) et _reliure.json', R_LIEN),
    ('2b', 'L1-lien-diffusion-partielle-v2', 1, 'Continuer', '2:L3-lien-confirmation', 'decisions.json, élément (cible_hors) et _reliure.json', R_LIEN),
    ('2b', 'L3-lien-adresse-introuvable', 5, 'Retour', '2:L1-lien-etablissements', 'decisions.json, élément (cible_hors) et _reliure.json', R_RET_LIEN),
]


def charger(p, f):
    return json.load(open(M + 'parties/%s/%s' % (p, f), encoding='utf-8'))


def cible_actuelle(p, page, i):
    """Cible d'aujourd'hui : élément de decisions.json, sinon règle de la partie par clé, sinon reliure."""
    d = charger(p, 'decisions.json')
    for x in d.get('elements', []):
        if x.get('page') == page and x.get('index') == i:
            c = x.get('cible_hors') or x.get('cible')
            return c if ':' in (c or '') else '%s:%s' % (p, c)
    inv = charger(p, 'inventaire.json')
    cle = None
    for pg in inv['pages']:
        if pg['page'] == page:
            for e in pg['elements']:
                if e['i'] == i:
                    cle = e['cle']
    for x in d.get('regles', []):
        if x.get('cle') == cle and (not x.get('pages') or page in x['pages']):
            c = x.get('cible_hors') or x.get('cible')
            return c if ':' in (c or '') else '%s:%s' % (p, c)
    return None


def libelle(p, page, i):
    inv = charger(p, 'inventaire.json')
    for pg in inv['pages']:
        if pg['page'] == page:
            for e in pg['elements']:
                if e['i'] == i:
                    return e['libelle']
    return None


erreurs = []
sortie = []
for p, page, i, lib, cible, ou, raison in LIENS:
    l = libelle(p, page, i)
    if l != lib:
        erreurs.append('%s:%s #%d : libellé « %s » au lieu de « %s »' % (p, page, i, l, lib))
    avant = cible_actuelle(p, page, i)
    if avant not in RETIREES:
        erreurs.append('%s:%s #%d : cible actuelle %s, qui n’est pas une page retirée' % (p, page, i, avant))
    p2, pg2 = cible.split(':')
    if not any(x['page'] == pg2 for x in charger(p2, 'inventaire.json')['pages']):
        erreurs.append('%s : cible absente de la partie %s' % (cible, p2))
    sortie.append({'page': page, 'libelle': lib, 'cible': cible, 'partie': p, 'index_avant_dessin': i, 'ancienne_cible': avant,
                   'decision_a_changer': ou, 'raison': raison,
                   'note': "l'index de l'élément se relit après le dessin (un bouton ôté avant lui le décale) ; le libellé et la page le désignent"})
if erreurs:
    print('\n'.join(erreurs))
    sys.exit(1)
json.dump(sortie, open(SORTIE, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('%d liens écrits dans %s' % (len(sortie), SORTIE))
