import sys; sys.path.insert(0,"/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W21")
from h import *
p='images-module-11/N11.4-grand-livre'
s=lire(p)
ICO='<svg class="i" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8.25 6.75h12M8.25 12h12M8.25 17.25h12M3.75 6.75h.007v.008H3.75V6.75Zm.375 0a.375.375 0 1 1-.75 0 .375.375 0 0 1 .75 0ZM3.75 12h.007v.008H3.75V12Zm.375 0a.375.375 0 1 1-.75 0 .375.375 0 0 1 .75 0ZM3.75 17.25h.007v.008H3.75v-.008Zm.375 0a.375.375 0 1 1-.75 0 .375.375 0 0 1 .75 0Z"/></svg>'
a=s.index('<header class="fi-hd">',s.rfind('</style>')); b=s.index('<div class="acts">',a)+len('<div class="acts">')
print(s[b:b+400])
nouveau='<a class="bouton bouton--secondaire" href="#">'+ICO+'Plan de comptes</a>'
s=s[:b]+nouveau+s[b:]
s=sans_marques(s)
s=li_en_tete(s,'<li><b>Corrigé le 20/12/2026</b> · bouton « Plan de comptes » ajouté près des boutons de téléchargement : il ouvre la page du plan de comptes de la société, la liste de PILIQI et ses subdivisions ; le liseré « Ajout » du menu part (comptabilite-cloture-banque-et-tresorerie.md l. 57).</li>')
ecrire(p,s)
