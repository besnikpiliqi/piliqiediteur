# Dessin du lot W29f : remplacements précis, chacun compté ; rien d'écrit si un compte diffère.
import json, re

W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20'
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours'
d = json.load(open(W + '/lots/W29f.json', encoding='utf-8'))
AVANT = W + '/' + d['copies_avant'].rstrip('/') + '/'
BANDE = re.compile(r'<aside\b[^>]*\bclass="annotation"[^>]*>.*?</aside>', re.S)


def une(s, ancien, nouveau, fois=1):
    k = s.count(ancien)
    assert k == fois, (ancien[:90], k, fois)
    return s.replace(ancien, nouveau)


def motif(s, expr, nouveau, fois=1):
    s2, k = re.subn(expr, lambda m: nouveau, s, flags=re.S)
    assert k == fois, (expr[:90], k, fois)
    return s2


def li_contenant(s, debut):
    """L'unique <li> (sans <li> imbriqué) dont le contenu commence le texte donné."""
    trouves = [m for m in re.finditer(r'<li\b[^>]*>(?:(?!<li\b|</li>).)*</li>', s, re.S) if debut in m.group(0)]
    assert len(trouves) == 1, (debut[:90], len(trouves))
    return trouves[0].group(0)


def bande_ajouter(s, lignes):
    m = BANDE.search(s)
    b = m.group(0)
    assert b.endswith('</ul></aside>')
    ajout = ''
    for t in lignes:
        assert t.startswith('Changé · ')
        ajout += '<li><b>Changé</b> · ' + t[len('Changé · '):] + '</li>'
    b2 = b[:-len('</ul></aside>')] + ajout + '</ul></aside>'
    return s[:m.start()] + b2 + s[m.end():]


REGLE32 = ('<li><b>Règle</b> · comptes-et-equipe.md l. 32 et l. 33 : « il y a tous les droits sans qu\'aucune '
           'autorisation ne lui soit demandée, vente comprise » ; « dans chaque établissement de sa société, hors '
           'd\'un établissement d\'un cabinet, il a d\'office, sans case ni geste, les autorisations de vente … '
           'et une caisse personnelle »</li>')


def regle32(s):
    return une(s, li_contenant(s, '<b>Règle</b> · comptes-et-equipe.md l. 32 : «'), REGLE32)


def c1(s):
    s = une(s, 'La proposition attend que toutes vos caisses personnelles soient fermées ; chaque « Je vends moi-même ici » se décoche alors.',
            'La proposition attend que toutes vos caisses personnelles soient fermées ; une caisse vide se ferme d’elle-même.')
    return une(s, li_contenant(s, 'se décochant au passage'),
               '<li><b>Ajout</b> · la proposition attend que les caisses personnelles du propriétaire qui portent une vente, '
               'un encaissement ou un mouvement d’espèces soient fermées, une caisse vide se fermant d’elle-même avec la '
               'mention « fermée automatiquement » (comptes-et-equipe.md l. 103 ; caisse-et-clotures.md l. 40).</li>')


def c2(s):
    s = regle32(s)
    s = une(s, 'comptabilite.md l. 101', 'comptabilite-cloture-banque-et-tresorerie.md l. 47')
    s = une(s, 'comptabilite.md l. 103', 'comptabilite-cloture-banque-et-tresorerie.md l. 49', 2)
    s = une(s, 'comptabilite.md l. 104', 'comptabilite-cloture-banque-et-tresorerie.md l. 51')
    return une(s, 'api-et-webhooks.md l. 21', 'api-et-webhooks.md l. 16')


def c3(s):
    return regle32(s)


def c4(s):
    s = une(s, 'S. Haddad n’a coché « Je vends moi-même ici » dans aucun établissement de SAS Mobile Express : le menu n’a donc jamais « Caisse ».',
            'S. Haddad vend d’office dans chaque établissement de SAS Mobile Express : le menu a « Caisse » en tête de « Ventes ».')
    s = regle32(s)
    s = une(s, li_contenant(s, '<b>Règle</b> · comptes-et-equipe.md l. 34 : « Dans un établissement'), '')
    s = une(s, ' ; S. Haddad n’a « Je vends moi-même ici » dans aucun établissement de la base.', '.')
    return une(s, 'api-et-webhooks.md l. 21', 'api-et-webhooks.md l. 16')


def transmission(s):
    s = une(s, 'dans chacun de ses établissements, sauf celui de vendre, et votre adresse',
            'dans chacun de ses établissements, vente comprise, et votre adresse')
    return une(s, li_contenant(s, '<span>Chaque « Je vends moi-même ici » se décoche : vous la cochez vous-même là où vous vendez.</span>'), '')


def t3(s):
    return une(s, li_contenant(s, '>Cochez « Je vends moi-même ici »</span>'), '')


def t7(s):
    s = transmission(s)
    return une(s, 'une caisse personnelle de S. Haddad est encore ouverte',
               'une caisse personnelle de S. Haddad, avec des ventes du jour, est encore ouverte')


FAIRE = {'C1': c1, 'C2': c2, 'C3': c3, 'C4': c4, 'C9': t3, 'C18': t7, 'C19': t7}
for k in ('C5', 'C6', 'C7', 'C8', 'C10', 'C11', 'C12', 'C13', 'C14', 'C15', 'C16', 'C17'):
    FAIRE[k] = transmission

sorties = []
for e in d['pages_a_corriger']:
    k = e['id'].split('-')[1]
    chemin = EC + '/' + e['chemin']
    s = open(chemin, 'rb').read().decode('utf-8')
    avant = open(AVANT + e['chemin'].replace('/', '__'), 'rb').read().decode('utf-8')
    if k != 'C4':  # C4 porte déjà le menu écrit par l'outil
        assert s == avant, ('page différente de sa copie avant', e['id'])
    s = FAIRE[k](s)
    s = bande_ajouter(s, e['ligne_changee_proposee'])
    assert 'moi-même ici' not in re.sub(r'&nbsp;|\u00a0', ' ', s), ('case restante', e['id'])
    sorties.append((chemin, s))
assert len(sorties) == 19
for chemin, s in sorties:
    open(chemin, 'wb').write(s.encode('utf-8'))
print('écrites', len(sorties))
