import json,sys,os,glob
os.chdir('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur')
sys.path.insert(0,'.')
import decisions
from assembler import lire_index
parts=open('../parties-finies.txt').read().split()
for nn in parts:
    inv=json.load(open('parties/%s/inventaire.json'%nn))
    for p in inv['pages']:
        for e in p['elements']:
            if e['zone']=='menu' and 'Rennes' in e['libelle'] and e['libelle'].startswith('RR '):
                print(nn,p['page'],p['compte'],p['sp'],p['menu_actif'],p['a_fenetre'])
                break
