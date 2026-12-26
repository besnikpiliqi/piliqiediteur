import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20o')
from lib import *

D = 'images-module-1d/images-module-09-exemples-X9.8-facture-recue-sous-traitance.html'
M = 'images-module-1d/images-module-08-E8.10-tableau-de-bord-chantiers.html'
modele = Page(M)
modele.nettoyer()
mm = re.search(r'<main class="main" id="main">(.*?)</main>', modele.s, re.S)
interne = mm.group(1)
for a, b in [('title="H. Perrin · Responsable de l’établissement Rennes · Rénovation">HP<', 'title="S. Haddad · Propriétaire · SAS Mobile Express">SH<'),
             ('<h2>Bonjour H. Perrin</h2>', '<h2>Bonjour S. Haddad</h2>'),
             ('<p class="db-role">Responsable de l’établissement Rennes · Rénovation</p>', '<p class="db-role">Propriétaire · SAS Mobile Express · Rennes · Rénovation</p>')]:
    assert a in interne, a
    interne = interne.replace(a, b)
# pas de caisse pour le propriétaire qui ne vend pas dans cet établissement
interne, n = re.subn(r'<button class="fi-btn" data-a="go" data-r=\'\{"v":"m","g":"MTR","t":"caisse"\}\' type="button">.*?</button>', '', interne, count=1, flags=re.S)
assert n == 1

p = Page(D)
p.titre('Rennes · Rénovation · tableau de bord')
p.nettoyer().css_marque()
p.rem_re(r'<button class="ni on"( data-a="go" data-r=\'\{"v":"m","g":"RRN","t":"achats"\}\')>', '', n=1) if False else None
s = p.s
s = s.replace('<button class="ni on" data-a="go" data-r=\'{"v":"m","g":"RRN","t":"achats"}\'>', '<button class="ni" data-a="go" data-r=\'{"v":"m","g":"RRN","t":"achats"}\'>', 1)
assert '<button class="ni" data-a="go" data-r=\'{"v":"m","g":"RRN","t":"dash"}\'>' in s
s = s.replace('<button class="ni" data-a="go" data-r=\'{"v":"m","g":"RRN","t":"dash"}\'>', '<button class="ni on" data-a="go" data-r=\'{"v":"m","g":"RRN","t":"dash"}\'>', 1)
p.s = s
remplacer_main(p, interne)
# le modèle porte sa propre feuille de style (tableau de bord) : on la recopie si elle manque
copier_css(p, M, ['.db-', '.db ', '.pg-chs', '.pg-ch', '.pg-stats', '.fi-badge', '.fi-lk'], 'w20-db')
p.bande([
    li_nouveau('Tableau de bord de Rennes · Rénovation vu par S. Haddad', 'l’écran qu’ouvre l’établissement choisi en tête du menu : le tableau de bord de l’établissement, pour le propriétaire de SAS Mobile Express', 'tableau-de-bord.md l. 16 ; ecrans.md l. 78'),
    li_ajout('le propriétaire ne voit pas « Caisse » : il ne vend que dans les établissements où il a coché « Je vends moi-même ici »', 'comptes-et-equipe.md l. 33 et l. 54 ; tableau-de-bord.md l. 12'),
])
print(p.ecrire('images-module-09-exemples', 'N9.8-ecran-rr-rennes-renovation-mobile-express-rrn-me'))
