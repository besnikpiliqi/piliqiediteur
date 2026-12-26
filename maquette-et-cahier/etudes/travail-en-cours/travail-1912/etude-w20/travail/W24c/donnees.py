import re, html as H, sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24c')
from lib24 import *
from parse_old import parse, T as TT

def lignes(old):
    """lignes de la liste du mois d'une ancienne page : dicts"""
    d = parse(old)
    out = []
    for r in d['rows_raw']:
        etat = 'validee' if 'Validée' in TT(r['État']) else 'a_valider'
        tyd = TT(r['Type et date']); m = re.match(r'(.*?) Pièce du (\d\d/\d\d/\d{4})$', tyd)
        f = r['Fournisseur et n°']
        nom = TT(re.search(r'<b[^>]*>(.*?)</b>', f).group(1))
        smalls = [TT(x) for x in re.findall(r'<span class="petit13">(.*?)</span>', f)]
        num = smalls[0]; assert num.startswith('N° '); num = num[3:]
        g = re.findall(r'<a class="bouton[^>]*>(?:<svg.*?</svg>)?(.*?)</a>', r['Gestes'], re.S)
        out.append(dict(etat=etat, type=m.group(1), date=m.group(2), four=nom, num=num, smalls=smalls[1:],
                        ttc=TT(r['TTC']), tva=TT(r['TVA déductible']), gestes_old=[TT(x) for x in g]))
    return out

def tot(old):
    d = parse(old)
    m = re.match(r'Total du mois TTC (.*? €) TVA déductible (.*? €)$', d['total'])
    return m.group(1), m.group(2)

def tuiles_old(old):
    return parse(old)['tuiles']
