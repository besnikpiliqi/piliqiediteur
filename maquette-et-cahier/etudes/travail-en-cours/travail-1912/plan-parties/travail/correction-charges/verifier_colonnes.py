# Vérifie que chaque nom entre accents graves de la colonne « Enregistre » des gestes
# est une table, une colonne ou une valeur connue du catalogue de l'essai rejoué.
import json, re, sys
cat = json.load(open('catalogue.json', encoding='utf-8'))
cols = cat['colonnes']
toutes = set(cols)
for t in cols.values():
    toutes.update(t)
autres = {'commun/ecritures-comptables', 'societe/identite', 'charges.donnees-4.md', 'societes.types_de_charge_habituels',
          'charge', 'extourne', 'validee', 'a_valider', 'piece_sans_chiffres', 'client', 'comptable', 'trajet', 'renvoyee',
          'carte_grise', 'sans_tva', 'conservation-et-effacements.md:46'}
L = open(sys.argv[1] if len(sys.argv) > 1 else '../../sortie/societe/charges.ecrans.md', encoding='utf-8').read().split('\n')
mauvais = 0
for l in L:
    m = re.match(r'\| ([EOH]\d+) ', l)
    if not m:
        continue
    cells = l.split(' | ')
    if len(cells) < 5:
        continue
    for nom in re.findall(r'`([^`]+)`', cells[4]):
        if nom in toutes or nom in autres:
            continue
        if nom.endswith('_par_*') and any(c.startswith(nom[:-1]) for c in toutes):
            continue
        print(m.group(1), 'inconnu :', nom)
        mauvais += 1
    for mot in re.findall(r'\b[a-z]+(?:_[a-z]+)+\b', cells[4]):
        if mot not in toutes and mot not in autres and not any(mot in a for a in autres):
            print(m.group(1), 'nom hors accents inconnu :', mot)
            mauvais += 1
print('noms inconnus :', mauvais)
sys.exit(1 if mauvais else 0)
