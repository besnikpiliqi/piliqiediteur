import sys, os, re
H = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24h'
sys.path.insert(0, H)
from lib import *            # EC, coupe, edite_bande, tiles, steps, carte_de helpers…
import pages as ph          # pages de W24h : carte_de, corps, grid2, etc.
T = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24i/'
AV = T + 'avant/'
LISTE = json.load(open(T + 'liste.json'))

def li_fond(page):
    return ('<li><b>Corrigé le 21/12/2026</b> · le fond suit la disposition de l’écran du modèle, comme la page %s refaite dans le lot W24h ; '
            'la fenêtre, le menu ou le bandeau ouvert dessus ne change pas (nouveau-piliqi.md l. 19).</li>' % page)

TROC = 'N18.2-dsn-teletransmise-piliqi-option-question-q18-2'
FERR = 'R18.2-paie-et-dsn-dsn-a-deposer'
MOBI = 'R18.2-paie-et-dsn-etablissements-employeurs'

def fond_dsn(tail):
    """tuiles + carte DSN (frise « à déposer »), comme la page refaite du lot W24h."""
    sp = soup_of(tail)
    out = tiles(chiffres(tail))
    dsn = section_by_title(sp, 'DSN de novembre')
    st = [('done', 'Pièces de paie déposées'), ('cur', 'À déposer avant le 15/12'), ('', 'Déposée (notée)')]
    return out + ph.carte_de(dsn, st)

def fond_employeurs(tail):
    """À faire, établissements employeurs, une carte DSN par établissement ouvert, Vincennes, Pièces d'un salarié."""
    sp = soup_of(tail)
    af, emp, paris, mont, vinc = sp.find_all('section', class_='carte')[:5]
    out = ph.carte_de(af) + ph.carte_de(emp)
    st = [('done', 'Pièces de paie déposées'), ('cur', 'À déposer avant le 15/12'), ('', 'Déposée (notée)')]
    for sec in (paris, mont):
        ls = [li_of(l) for l in lignes(sec)]
        btns = acts([str(a) for a in sec.find_all('a', class_='bouton')])
        out += '<h3 class="etab-t">%s</h3>' % title_html(sec)
        out += '<section class="card"><div class="ch"><h3>DSN de novembre · échéance le 15/12</h3></div>%s%s%s</section>' % (steps(st), kv(ls), btns)
    out += ph.carte_de(vinc)
    aj = sp.find('div', class_='ajout')
    sec = aj.find('section', class_='carte')
    body = ''.join(str(p) for p in sec.find_all('p', class_='note17')) + acts([str(a) for a in sec.find_all('a', class_='bouton')])
    out += '<section class="card"><div class="ch"><h3>Pièces d’un salarié</h3></div>%s</section>' % body
    return out

def construit(p):
    s = open(AV + p, encoding='utf-8').read()
    nom = os.path.basename(p)[:-5]
    tete, tail, queue = coupe(s)
    if nom.startswith('R21.2') or nom.startswith('N21.11'):
        v = fond_employeurs(tail); ref = MOBI
    else:
        v = fond_dsn(tail); ref = TROC
    nouveau = tete + CSS + '<div class="tabp">' + v + '</div>' + queue
    return edite_bande(nouveau, li_fond(ref))

if __name__ == '__main__':
    cibles = sys.argv[1:]
    for p in LISTE:
        nom = os.path.basename(p)[:-5]
        if nom.startswith('F26.22'): continue
        if cibles and nom not in cibles: continue
        t = construit(p)
        open(EC + p, 'w', encoding='utf-8').write(t)
        print('écrit', p, len(t))
