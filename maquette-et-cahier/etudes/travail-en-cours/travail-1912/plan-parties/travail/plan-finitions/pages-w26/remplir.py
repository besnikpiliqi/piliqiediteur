"""Écrit travail/plan-finitions/pages-w26.md d'après modele-rapport.md et les sorties des outils."""
import csv

ICI = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/plan-finitions/pages-w26'
P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
ONGLETS = {'Synthèse', 'Fiche', 'Pièces', 'Ventes et achats', 'Charges', 'Banque', 'Écritures', 'Comptes', 'TVA',
           'Contrôles', 'Paie et DSN', 'Juridique', 'Conseil et IS', 'Mission', 'Échanges', 'Comptabilité',
           'Stock et occasions'}
gestes = []
for r in csv.DictReader(open(f'{ICI}/gestes-des-pages.tsv', encoding='utf-8'), delimiter='\t'):
    v = [x for x in r['boutons et liens du contenu'].split(' | ') if x and x not in ONGLETS]
    if v:
        nom = r['chemin'].split('/')[-1]
        gestes.append(f"    - `{nom}` ({r['partie']}) : " + ', '.join(f'« {x} »' for x in v) + ' ;')
if gestes:
    gestes[-1] = gestes[-1][:-2] + '.'
t = open(f'{ICI}/modele-rapport.md', encoding='utf-8').read()
remplacements = {
    '@@TABLEAU@@': open(f'{ICI}/tableau-rangement.md', encoding='utf-8').read(),
    '@@HORS@@': open(f'{ICI}/liste-hors.md', encoding='utf-8').read().strip(),
    '@@RANGER@@': open(f'{ICI}/ranger.sortie.txt', encoding='utf-8').read().strip(),
    '@@PORTE@@': ''.join(open(f'{P}/donnees/porte-decoupage.txt', encoding='utf-8').readlines()[:3]).strip(),
    '@@BILAN@@': open(f'{P}/donnees/donnees-par-ecran-bilan.txt', encoding='utf-8').readline().strip(),
    '@@FICHE@@': open(f'{ICI}/fiche-ecrans.sortie.txt', encoding='utf-8').read().strip(),
    '@@GESTES@@': '\n'.join(gestes),
}
for k, v in remplacements.items():
    assert t.count(k) == 1, k
    t = t.replace(k, v)
open(f'{P}/travail/plan-finitions/pages-w26.md', 'w', encoding='utf-8').write(t)
print(len(t), 'caractères ;', len(gestes), 'pages à gestes')
