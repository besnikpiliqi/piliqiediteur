import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24o')
from equipe import *

def av(d, n): return rd(T + 'avant/%s/%s.html' % (d, n))

# ---- page 1 : principale
D, N = 'images-module-13', 'R13.4-equipes-des-dossiers'
s = av(D, N)
i = s.index('<div class="tab13" '); j = s.rindex('</div></main>')
assert s.count('<div class="tab13" ') == 1
s = s[:i] + carte(True) + s[j:]
s = avec_style(s)
s = bande(s, LIGNE_PRINC, [
 ('deviennent « Signataire / Chef de mission / Autres rôles » (collaborateur comptable, assistant, consultation, gestionnaire de paie, juriste).',
  'deviennent une colonne par rôle : « Signataire / Chef de mission / Collaborateur comptable / Assistant / Consultation / Gestionnaire de paie / Juriste » ; « Comptable au quotidien » devient « Collaborateur comptable » et « Accès au dossier » devient « Consultation » (equipe-du-cabinet.md l. 25).'),
 ('rien d’autre : les sept lignes de 219 sont reprises',
  'la matrice « Droits par personne » de 219 : les droits suivent le rôle de la personne dans chaque dossier et le menu est le même pour chaque membre (equipe-du-cabinet.md l. 25 et l. 36 à l. 41 ; ecrans.md l. 100) ; le reste est repris : les sept lignes de 219 sont reprises'),
 ('« Gestionnaire de paie · Sarah V. » s’ajoute aux « Autres rôles » des dossiers', 'Sarah V. s’ajoute dans la colonne « Gestionnaire de paie » des dossiers'),
])
wr(EC + D + '/' + N + '.html', s)

# ---- pages 3, 4, 5 : fonds
for n in ['N13.2-equipe-du-dossier', 'N13.2-equipe-du-dossier-deja-un-signataire', 'N13.2-equipe-du-dossier-qualite-perdue']:
    s = av(D, n)
    assert s.count('<div class="tab13" ') == 1
    i = s.index('<div class="tab13" '); j = s.index('</div></main></div><div class="voile')
    s = s[:i] + carte(False) + s[j:]
    s = avec_style(s)
    s = bande(s, LIGNE_FOND)
    wr(EC + D + '/' + n + '.html', s)
print('ok')
