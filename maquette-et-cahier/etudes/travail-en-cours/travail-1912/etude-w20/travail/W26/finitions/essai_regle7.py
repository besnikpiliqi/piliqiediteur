"""Finitions W26 : preuve que l'exception de la règle 7 (verifier.accueil_d_un_autre_membre) est étroite.
Lit les décisions finales de la partie 16 ; liste les entrées acceptées par l'exception (doivent être exactement les
erreurs règle 7 de o-verifier-16.txt) ; puis, sur chacune, change un seul trait (autre dossier, lien non marqué, décision
mécanique, cible hors de la table, zone d'en-tête, compte de l'autre côté) et vérifie que l'exception la refuse.
Contrôle enfin que chaque lien accepté porte la marque « Autre exemple » dans la page construite. Lecture seule."""
import os, re, sys
M = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur'
F = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W26/finitions/'
sys.path.insert(0, M)
os.chdir(M)
import decisions, verifier
from commun import norm, meme_compte, menu_autre_exemple
from relier import ACCUEILS_DES_DOSSIERS
nn = '16'
inv, dec = decisions.charger(nn)
final = decisions.fusionner(inv, dec)[0]
pages = {p['page']: p for p in inv['pages']}
acceptes = set()
for n, p in pages.items():
    for e in p['elements']:
        x = final[n][e['i']]
        if e['zone'] in ('menu', 'entete') and x['action'] == 'page' and x['cible'] != n \
                and norm(pages[x['cible']]['compte']) and not meme_compte(pages[x['cible']]['compte'], p['compte']) \
                and not menu_autre_exemple(p['compte'], pages[x['cible']]['compte']):
            if verifier.accueil_d_un_autre_membre(nn, p, e, dict(x, compte_cible=pages[x['cible']]['compte'])):
                acceptes.add((n, e['i'], e['libelle'], x['cible']))
erreurs = set()
for l in open(F + 'o-verifier-16.txt', encoding='utf-8'):
    m = re.match(r"\s+(\S+) #(\d+) « (.*) » : entrée de menu ou d'en-tête vers (\S+), qui est la page d'un autre compte \(règle 7\)", l)
    if m:
        erreurs.add((m.group(1), int(m.group(2)), m.group(3), m.group(4)))
print('acceptées par l\'exception :', len(acceptes), '; erreurs règle 7 d\'avant :', len(erreurs), '; identiques :', acceptes == erreurs)
autres_accueils = {c.split(':', 1)[1] for _, d, c in ACCUEILS_DES_DOSSIERS if c.startswith('16:')}
refus = {'autre dossier': 0, 'non marqué': 0, 'mécanique': 0, 'hors table': 0, 'en-tête': 0, 'autre côté': 0}
for n, i, lib, c in sorted(acceptes):
    p = pages[n]; e = p['elements'][i]; x = dict(final[n][i], compte_cible=pages[c]['compte'])
    d = re.match(r'(\d{4}) ', norm(lib)).group(1)
    autre = sorted(a for a in autres_accueils if ('16:' + a) not in {cc for _, dd, cc in ACCUEILS_DES_DOSSIERS if dd == d})[0]
    essais = {'autre dossier': (e, dict(x, cible=autre, compte_cible=pages[autre]['compte'])),
              'non marqué': (e, dict(x, autre_exemple=False)),
              'mécanique': (e, dict(x, source='mecanique')),
              'hors table': (e, dict(x, cible=n)),
              'en-tête': (dict(e, zone='entete'), x),
              'autre côté': (e, dict(x, compte_cible='MA M. Morel Propriétaire'))}
    for k, (ee, xx) in essais.items():
        if not verifier.accueil_d_un_autre_membre(nn, p, ee, xx):
            refus[k] += 1
print('refusées après un seul changement (sur', len(acceptes), ') :', refus)
sortie = M + '/parties/16/sortie/'
marques = 0
for n, i, lib, c in sorted(acceptes):
    h = open(sortie + n + '.html', encoding='utf-8').read()
    ok = [a for a, t in re.findall(r'(<a [^>]*href="%s\.html"[^>]*>)(.*?)</a>' % re.escape(c), h, re.S)
          if norm(re.sub(r'<[^>]+>', ' ', t)).startswith(norm(lib)[:4])]
    if ok and all('essai-exemple' in a for a in ok):
        marques += 1
print('liens marqués « Autre exemple » dans la page construite :', marques, '/', len(acceptes))
