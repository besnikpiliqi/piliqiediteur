import re
P = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/images-module-03/index.html'
s = open(P, encoding='utf-8').read()
assert 'R3.5-menu-du-cabinet-version-des-regles' not in s
i = s.index('<section class="ecran" id="E3.5-menu-du-cabinet-version-des-regles">')
b = s.index('</section>', i) + len('</section>')
n = 'R3.5-menu-du-cabinet-version-des-regles'
titre = 'Menu de l’espace du cabinet · version des règles'
fig = lambda v, lib, tel='': f'      <figure><div class="cadre"><img src="{n}-{v}.webp" alt="{titre}, mode {"clair" if "clair" in v else "sombre"}, {v.split("-")[1]} px"></div><figcaption>{lib}</figcaption></figure>\n'
bloc = (f'\n  <section class="ecran" id="{n}">\n'
 f'    <div class="ecran__tete"><h3>{titre} · correction de E3.5 : le fond montre l’accueil d’aujourd’hui</h3><span class="etiquette">Correction proposée</span><span class="fichier">{n}</span></div>\n'
 f'    <p>Le menu de E3.5 devant l’accueil d’aujourd’hui, sans « Bonjour Claire D. » ni « Déconnexion » hors du menu du compte ; E3.5 reste l’écran d’origine. <a href="{n}.html">Ouvrir la page</a></p>\n'
 '    <div class="grille">\n' + fig('clair-1280', 'Clair · 1280 px') + fig('sombre-1280', 'Sombre · 1280 px') + '    </div>\n'
 '    <div class="grille grille--telephone">\n' + fig('clair-390', 'Clair · 390 px') + fig('sombre-390', 'Sombre · 390 px') + '    </div>\n  </section>')
s = s[:b] + bloc + s[b:]
open(P, 'w', encoding='utf-8').write(s)
print('ok', len(s))
