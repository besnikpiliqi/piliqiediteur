"""Vague A : range chaque écart de ecarts-liens.json sous sa cause ; « INEXPLIQUÉ » doit rester vide.
Usage : python3 -I classer_w29.py"""
import collections
import json

E = json.load(open('ecarts-liens.json', encoding='utf-8'))
liens = json.load(open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/lots/W29-liens.json', encoding='utf-8'))
seize = {('%s:%s' % (x['partie'], x['page']), x['libelle']) for x in liens}
F610 = 'F6.10-fiche-ticket-sans-bouton-avoir'
RENNES = '09-exemples:N9.8-ecran-rr-rennes-renovation-mobile-express-rrn-me'
c = collections.Counter()
reste = []
for e in E:
    s, pg, lib = e['sorte'], e['page'], e.get('libelle', '')
    av = (e.get('avant') or [''])[0] or ''
    ap = (e.get('apres') or [''])[0] or ''
    if s == 'page retirée':
        k = 'page retirée par la vague A'
    elif s == 'élément retiré':
        k = 'F6.10 vue par un vendeur' if pg == '06:' + F610 else 'bouton ôté par le redessin (W29)'
    elif s == 'élément nouveau':
        if pg == '06:' + F610:
            k = 'F6.10 vue par un vendeur'
        elif lib == 'Caisse' or lib in ('Nouvelle facture', 'Fermer ma caisse') or lib.startswith('Nouveau paiement'):
            k = 'menu « Caisse » ou raccourci nouveau (W29)'
        else:
            k = 'INEXPLIQUÉ'
    elif (pg, lib) in seize:
        k = 'les 16 liens de W29-liens.json'
    elif pg == RENNES:
        k = 'tableau de bord de Rennes (cibles MTR)'
    elif pg == '06:' + F610 or F610 in av or F610 in ap:
        k = 'F6.10 vue par un vendeur'
    elif pg.startswith('2b:') and e['zone'] == 'entete' and 'N26.8-menu-compte-ouvert-vu-m-joseph' in ap:
        k = 'suggestions relancées : le menu du compte de M. Joseph mène à son propre menu'
    else:
        k = 'INEXPLIQUÉ'
    c[(s, k)] += 1
    if k == 'INEXPLIQUÉ':
        reste.append(e)
for k, v in sorted(c.items()):
    print(v, k)
print('INEXPLIQUÉS', len(reste))
for e in reste[:30]:
    print(e['page'][:60], e.get('libelle', '')[:30], e.get('avant'), e.get('apres'))
