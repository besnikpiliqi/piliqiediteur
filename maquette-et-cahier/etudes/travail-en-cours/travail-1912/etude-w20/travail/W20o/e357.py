import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20o')
from lib import *

D = 'images-module-25/N25.20-opposition-cabinet.html'
M = 'images-module-25/N25.20-opposition-opposee.html'
m = Page(M)
m.nettoyer()
i = re.search(r'<main class="main" id="main">(.*?)</main>', m.s, re.S).group(1)
a = '<p class="p21-sous">SAS Mobile Express · propriétaire et administrateurs de tous les établissements</p>'
assert a in i
i = i.replace(a, '<p class="p21-sous">Cabinet Exemple · propriétaire et administrateurs du cabinet</p>')
a = '<p>Vous vous êtes opposé le 05/12/2027. La procédure est arrêtée.</p>'
assert a in i
i = i.replace(a, '<p>Vous avez fait opposition le 03/12/2027. La procédure est arrêtée.</p>')
p = Page(D)
p.titre('Opposition faite par le cabinet')
p.nettoyer().css_marque()
remplacer_main(p, i)
p.bande([
    li_nouveau('Opposition : opposée, vue par Claire D.', 'l’écran après « Je m’oppose » : la récupération de l’accès du propriétaire du cabinet est arrêtée, avec la date de l’opposition', 'administration-de-l-editeur.md l. 50'),
    li_ajout('une opposition arrête la procédure ; l’écran ne dit ni le nom du demandeur ni ses pièces', 'administration-de-l-editeur.md l. 50'),
])
print(p.ecrire('images-module-25', 'N25.20-opposition-opposee-vue-proprietaire-cabinet-clai'))
