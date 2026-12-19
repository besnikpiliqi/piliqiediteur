# Étape 4, suite : un seul « et » dans l'énumération des exceptions de « Chaque table de totaux est une table d'établissement ».
AV = '/tmp/claude-0/s/776445562285/scratchpad/consolidation/reponses-19-12/travail/avant6/nouveau/'
f = 'vitesse-et-tables-de-totaux.md'
t = open(AV + f, encoding='utf-8').read().split('\n')[17]
assert t.startswith("  - Chaque table de totaux est une table d'établissement")
a = "« `totaux_temps_jour` (table du cabinet »), et `lignes_a_lettrer`, table de la société"
assert t.count(a) == 1
E = [{'f': f, 'old': a, 'new': a.replace('»), et `lignes', '»), `lignes'), 'S': ['S109'], 'sorte': 'S', 'disparait': ''}]
