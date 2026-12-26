import re, sys, pathlib
cahier = pathlib.Path('/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/2-base-de-donnees')
sortie = pathlib.Path('/tmp/claude-0/s/776445562285/scratchpad/plan-parties/sortie/societe')
texte = ''.join(p.read_text() for p in sortie.glob('charges*.md') if 'corrections' not in p.name and 'relecture' not in p.name)
tables = ['charges','lignes_de_charge','pieces_de_charge','fichiers_en_controle_societe','types_de_charge_de_la_societe','vehicules_personnels','kilometres_hors_piliqi','trajets']
for t in tables:
    f = cahier / f'{t}.md'
    if not f.exists():
        print(t, ': pas de fichier cahier/2'); continue
    c = f.read_text()
    noms = sorted(set(re.findall(r'`([a-z_]+)`', c)))
    noms = [n for n in noms if n.startswith(t) or n.startswith(t.split('_')[0] + '_')]
    manquants = [n for n in noms if n not in texte]
    print(t, len(noms), 'noms ; absents des fiches :', manquants)
    # unicités sans nom
    for m in re.finditer(r'^\s*-\s*\(([^)]+)\)\s*$', c, re.M):
        print('   unicité/clé', m.group(1))
