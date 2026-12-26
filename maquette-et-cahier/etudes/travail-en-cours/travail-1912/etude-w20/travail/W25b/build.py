import re
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
dep=open(EC+'images-module-14/E14.1-charges-expert-comptable.html',encoding='utf-8').read()
mod=open(EC+'images-module-03/N3.9-veille-et-mises-a-jour.html',encoding='utf-8').read()
s=dep
def once(s,a,b):
    assert s.count(a)==1,(a,s.count(a))
    return s.replace(a,b)
s=once(s,'<title>Charges · expert-comptable déclaré</title>','<title>Veille et mises à jour · expert-comptable déclaré · PILIQI</title>')
m=re.search(r'<meta name="description" content="[^"]*">',s)
s=s.replace(m.group(0),'<meta name="description" content="PILIQI · module 3 · image proposée de l’écran « Veille et mises à jour » vu par l’expert-comptable déclaré, à accepter par l’éditeur.">',1)
s=once(s,'<button class="ni on" type="button">','<button class="ni" type="button">')
s=once(s,'<button class="ni ni--version" type="button">','<button class="ni ni--version on" type="button">')
# main
a=s.find('<main class="main" id="main">'); b=s.find('</main>')+len('</main>')
ma=mod.find('<main class="main" id="main">'); mb=mod.find('</main>')+len('</main>')
newmain=mod[ma:mb]
assert newmain.count('Ce qui vaut pour votre société')==1
newmain=newmain.replace('Ce qui vaut pour votre société','Ce qui vaut pour la société')
assert 'votre' not in newmain and 'magasin' not in newmain.lower()
s=s[:a]+newmain+s[b:]
# bande
lis='''<li><b class="marque marque--nouveau">Nouvel écran</b> · Veille et mises à jour, vue par l’expert-comptable déclaré : les règles fiscales de PILIQI (version en vigueur, version à venir, ce qui vaut pour la société, journal des versions), lues dans l’espace de la société, sans aucun bouton d’écriture (ecrans.md l. 90 et l. 91 ; cabinets.md l. 79).</li>
<li><b>Ajout</b> · le pied du menu « Règles fiscales 2027.4 · Veille et mises à jour » est l’entrée allumée, celle de la page ouverte (ecrans.md l. 90 ; nouveau-piliqi.md l. 35).</li>
<li><b>Ajout</b> · carte « À venir » : la version programmée avec ses dates de publication et d’effet, l’ancienne et la nouvelle valeur de chaque changement (developpement.md l. 50 et l. 51).</li>
<li><b>Ajout</b> · carte « Ce qui vaut pour la société » : les taux et seuils des territoires des établissements de sa déclaration et les règles du régime de TVA, qu’il lit avec les réglages fiscaux de la société, en lecture seule (ecrans.md l. 91 ; cabinets.md l. 79).</li>
<li><b>Ajout</b> · journal des versions : en vigueur, rétroactive (aucun document déjà émis ne se recalcule) et annulée (developpement.md l. 50, l. 51 et l. 54).</li>'''
s,n=re.subn(r'(<ul class="annotation__liste">).*?(</ul></aside>)',lambda m:m.group(1)+lis+m.group(2),s,count=1,flags=re.S)
assert n==1
open(EC+'images-module-03/N3.9-veille-et-mises-a-jour-vue-expert-comptable-declare.html','w',encoding='utf-8').write(s)
# vérifs
for k in ('.marque{','.marque--nouveau{'):
    print(k, k in s)
print(len(s))
