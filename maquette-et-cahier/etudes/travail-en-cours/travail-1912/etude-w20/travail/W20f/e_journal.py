# Journal des dossiers lu par Inès B. et par Sarah V. : mêmes lignes que celui de Paul R., filtrées selon les dossiers et les rôles du lecteur.
import re, sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20f')
from lib import *
D16 = 'images-module-16'

def lignes_modele():
    m = Page(D16 + '/R16.7-journal-des-dossiers-membre.html').main_html()
    rows = re.findall(r'<div class="tab13__ligne" role="row">.*?</a></div></div>', m, re.S)
    assert len(rows) == 14, len(rows)
    return m, rows

def champs(r):
    quand = re.search(r'<span class="mono16">(\d\d)/(\d\d) à (\d\d):(\d\d)</span>', r)
    code = re.search(r'<span class="code13">(\d{4})</span>', r).group(1)
    qui = re.search(r'<b>([^<]*)</b></span></div><div data-l="Dossier"', r).group(1)
    action = re.search(r'data-l="Action" role="cell">(.*?) <a class="lien-discret"', r, re.S).group(1)
    nature = re.search(r'<span class="pastille__point"></span>([^<]*)</span></div><div data-l="Action"', r).group(1)
    cle = (int(quand.group(2)), int(quand.group(1)), int(quand.group(3)), int(quand.group(4)))
    return cle, code, qui, nature, action

def cible(code, nature, action):
    a = action
    if 'lettre de mission' in a: return '17:R17.4-mission-chef-de-mission'
    if 'propositions d’écriture' in a or 'écritures de clôture de caisse' in a or 'écritures des clôtures de caisse' in a: return '16:R16.3-pieces-tenue-par-mon-cabinet'
    if 'opérations bancaires' in a: return '16:R16.4-banque-tenue-par-mon-cabinet'
    if 'figé' in a: return '16:R16.5-ecritures-validees-et-extourne'
    if 'DSN' in a and 'TVA' not in a: return '18:R18.2-paie-et-dsn-dsn-a-deposer'
    if 'question' in a: return '15:R15.1-echanges-du-dossier'
    if 'lettré' in a: return '16:N16.3-lettrage-total'
    if 'TVA' in a: return '17:R17.1-tva-teletransmise'
    raise AssertionError(a)

def construire(nom, depart, menu_eteint, garde, titre_page, bande, sous):
    p = Page(depart)
    m, rows = lignes_modele()
    garde_rows = []
    for r in rows:
        cle, code, qui, nature, action = champs(r)
        if garde(code, nature, action):
            garde_rows.append((cle, r, code, nature, action))
    garde_rows.sort(key=lambda t: t[0], reverse=True)
    n = len(garde_rows)
    deb = m.index('<div class="tab13__ligne" role="row">')
    fin = m.rindex('</a></div></div>') + len('</a></div></div>')
    m2 = m[:deb] + ''.join(t[1] for t in garde_rows) + m[fin:]
    # pied de pagination : une seule page
    m2, k = re.subn(r'<div class="barre-outils" style="justify-content:space-between">.*?</div></section>', '</section>', m2, flags=re.S)
    assert k == 1
    assert 'Affichage de 1 à 14 sur 52 actions' in m2
    m2 = m2.replace('Affichage de 1 à 14 sur 52 actions', 'Affichage de 1 à %d sur %d actions' % (n, n), 1)
    p.main(m2).menu(menu_eteint, 'Journal des dossiers').titre(titre_page)
    p.bande(bande(n)).nettoie()
    p.ecrire(D16, nom)
    for t in garde_rows:
        lien(nom, 'Ouvrir', cible(t[2], t[3], t[4]))
    for libelle in ('Du 03/09/2027', 'au 03/12/2027', 'Dossier : tous mes dossiers', 'Membre : tous', 'Nature : toutes'):
        lien(nom, libelle, 'affichage')
    return nom, p

def E018():
    def garde(code, nature, action):
        if code == '0388': return False          # Inès B. n'a aucun rôle dans 0388
        if 'DSN' in action and 'TVA' not in action: return False  # la paie n'est pas ouverte à une collaboratrice comptable
        return True
    def bande(n):
        return [
            li(None, 'Journal des dossiers lu par Inès B., collaboratrice comptable : l’historique des seuls dossiers où elle a un rôle (0427, 0512, 0633, 0641, 0655, 0702, 0731), selon ce que son rôle ouvre ; %d actions sur la période, 50 lignes par page (equipe-du-cabinet.md l. 53).' % n, True),
            '<b>Ajout</b> · aucune ligne du dossier 0388, où Inès B. n’a pas de rôle (equipe-du-cabinet.md l. 44 et l. 53).',
            '<b>Ajout</b> · aucune ligne de paie ni de DSN : son rôle de collaboratrice comptable ne les ouvre pas (equipe-du-cabinet.md l. 45).',
            '<b>Ajout</b> · la période (trois mois au plus par lecture), les filtres « Dossier », « Membre » et « Nature » (equipe-du-cabinet.md l. 53).',
        ]
    return construire('N16.1-journal-dossiers-vu-ib-ines-b', D16 + '/R16.1-synthese-tenue-dans-piliqi.html', '0655', garde,
                      'Journal des dossiers · Inès B. · PILIQI', bande, '')

def E202():
    def garde(code, nature, action):
        if code != '0427': return False          # son menu ne compte que le dossier 0427
        if 'TVA' in action: return False         # la TVA n'est préparée que par le signataire, le chef de mission et le collaborateur comptable
        return True
    def bande(n):
        return [
            li(None, 'Journal des dossiers lu par Sarah V., membre du cabinet : l’historique du seul dossier où elle a un rôle, 0427 Atelier Morel, selon ce que ses rôles d’assistante et de gestionnaire de paie ouvrent ; %d actions sur la période (equipe-du-cabinet.md l. 53).' % n, True),
            '<b>Ajout</b> · aucune ligne des autres dossiers, où elle n’a pas de rôle, ni de la TVA, que seuls le signataire, le chef de mission et le collaborateur comptable préparent ; la préparation de la DSN, que lit le gestionnaire de paie, y est (equipe-du-cabinet.md l. 45 et l. 53).',
            '<b>Ajout</b> · la période (trois mois au plus par lecture), les filtres « Dossier », « Membre » et « Nature » (equipe-du-cabinet.md l. 53).',
        ]
    return construire('N16.3-journal-dossiers-vu-sv-sarah-v', D16 + '/R16.3-pieces-assistante.html', '0427', garde,
                      'Journal des dossiers · Sarah V. · PILIQI', bande, '')
REG = [E018, E202]
