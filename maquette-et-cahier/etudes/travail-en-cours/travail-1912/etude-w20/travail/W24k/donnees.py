# Lecture des lignes de la liste « Vos dossiers » d'une page de l'accueil, avant redessin.
import re
from bs4 import BeautifulSoup

EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'

def section_dossiers(s):
    """(debut, fin) de la carte « Vos dossiers » dans le texte de la page."""
    i = s.index('Vos dossiers</h2>')
    a = s.rfind('<section class="carte">', 0, i)
    b = s.index('</section>', i) + len('</section>')
    assert '<section' not in s[a + 10:b - 10], 'section imbriquée'
    return a, b

def lignes(sec_html):
    soup = BeautifulSoup(sec_html, 'html.parser')
    rows = []
    for l in soup.select('div.tab13__ligne'):
        d = {}
        d['code'] = l.select_one('.code13').get_text(strip=True)
        d['nom'] = l.select_one('.tab13__nom b').get_text(strip=True)
        d['dsq'] = ' '.join(l.select_one('.dsq')['class'])
        sm = l.select_one('.tab13__nom small')
        siren = sm.select_one('.nombre-fixe').get_text(strip=True)
        d['siren'] = siren
        for br in sm.find_all('br'):
            br.replace_with(' | ')
        sm_txt = sm.get_text(' ', strip=False)
        sm_txt = re.sub(r'\s+', ' ', sm_txt).strip()
        d['small'] = sm_txt
        cells = {c.get('data-l'): c for c in l.select('div[role=cell]')}
        etat = [c for k, c in cells.items() if k in ('État de la société', 'État')][0]
        d['etat'] = str(etat.select_one('.pastille'))
        d['etat_txt'] = etat.get_text(' ', strip=True)
        d['role'] = str(cells['Mon rôle'].select_one('.role13'))
        d['role_txt'] = cells['Mon rôle'].get_text(strip=True)
        d['fact'] = cells['Factures à encaisser'].get_text(' ', strip=True) if 'Factures à encaisser' in cells else None
        d['charges'] = cells['Charges'].get_text(' ', strip=True) if 'Charges' in cells else None
        rows.append(d)
    return rows

if __name__ == '__main__':
    import sys
    for p in sys.argv[1:]:
        s = open(EC + p, encoding='utf-8').read()
        a, b = section_dossiers(s)
        print('==', p)
        for r in lignes(s[a:b]):
            print({k: v for k, v in r.items() if k not in ('etat', 'role', 'dsq')})
