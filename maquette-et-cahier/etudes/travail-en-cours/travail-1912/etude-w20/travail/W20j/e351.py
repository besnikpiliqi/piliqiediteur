import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20j')
from lib import *
DEP = 'images-module-24/N24.14-refuser-l-invitation-fenetre.html'
NOM = 'N24.14-faire-apres-refus-sans-entree-avec-invitation-ca'
s = retire_voile(lire(DEP))
s = s.replace(' inert=""', '')
s = nettoie(s)
s = bande(s, [
 NOUV + '« À faire » après le refus de l’invitation : l’entrée « Cabinet Exemple attend votre lien » s’arrête et le bandeau dit « Invitation de Cabinet Exemple refusée. » (cabinets.md l. 52 ; tableau-de-bord.md l. 59).',
 '<b>Ajout</b> · le refus porte son jeton et s’inscrit au journal d’audit de la société et à celui du cabinet, qui voit l’invitation « Refusée » (cabinets.md l. 52).',
 '<b>Ajout</b> · sans entrée à lire, la section « À faire » ne se montre plus (tableau-de-bord.md l. 44).',
])
m = re.search(r'<section class="fi-sec pg-sec-ic"><div class="sh2"><div class="tt"><h3>(?:<svg.*?</svg>)? À faire</h3></div></div><div class="liste-cartes">.*?</section></div></section>', s, re.S)
assert m, 'section À faire'
s = s[:m.start()] + s[m.end():]
s = flash(s, 'Invitation de Cabinet Exemple refusée.', None)
s = titre(s, 'À faire après le refus de l’invitation')
s = marques_css(s)
ecrire('images-module-24', NOM, s)
liens('E351', [])
