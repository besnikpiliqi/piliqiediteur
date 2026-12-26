import sys; sys.path.insert(0,"/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W21")
from h import *
# W21-1
src='images-module-11/N11.5-balance-ecart'
nom='N11.5-balance-correction-en-cours'
s=lire(src)
m=re.search(r'<div class="alerte alerte--info" role="status">.*?</div></div>',s,re.S)
DANGER='<svg class="i" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7.5v5.25M12 16.25h.01" stroke-width="2"/></svg>'
s=rep(s,m.group(0),'<div class="alerte alerte--danger" role="alert">'+DANGER+'<div class="alerte__texte"><p>Contrôle échoué : ces totaux sont en cours de correction. Vos documents et vos écritures ne sont pas touchés.</p></div></div><p class="phrase-grise">Ce fichier se télécharge après la correction de ses totaux.</p>')
s=rep(s,'<span class="pastille pastille--ok pastille--petite"><span class="pastille__point"></span>Équilibrée</span>','<span class="pastille pastille--danger pastille--petite"><span class="pastille__point"></span>Contrôle échoué</span>')
# boutons du haut désactivés
a=s.index('<div class="acts">',s.rfind('</style>')); b=s.index('</div>',a)
acts=s[a:b]
for lib in ['Télécharger (PDF)','CSV','XLSX']:
    pat=re.compile(r'<a class="bouton bouton--secondaire" href="#">(<svg.*?</svg>)'+re.escape(lib)+r'</a>',re.S)
    mm=pat.search(acts); assert mm,lib
    acts=acts.replace(mm.group(0),'<button type="button" class="bouton bouton--secondaire" disabled aria-disabled="true">'+mm.group(1)+lib+'</button>')
s=s[:a]+acts+s[b:]
s=titre(s,'Balance en cours de correction · PILIQI')
s=sans_marques(s)
lis=[nouveau_li('Balance en cours de correction','la balance quand la reprise de la nuit a échoué : le bandeau d’alerte dit « Contrôle échoué : ces totaux sont en cours de correction. Vos documents et vos écritures ne sont pas touchés. », la pastille de l’état de la balance est « Contrôle échoué » et les trois fichiers sont fermés','vitesse-et-tables-de-totaux.md l. 19 ; ecrans.md l. 24'),
ajout_li('boutons « Télécharger (PDF) », « CSV » et « XLSX » visibles mais désactivés, avec dessous, une fois, « Ce fichier se télécharge après la correction de ses totaux. » ; la reprise se refait chaque nuit','vitesse-et-tables-de-totaux.md l. 19'),
ajout_li('aucun texte de la page ne nomme l’éditeur : il l’apprend par les journaux du système, jamais par un écran de la société ; le propriétaire et qui tient la comptabilité reçoivent aussi l’alerte dans leur « À faire »','vitesse-et-tables-de-totaux.md l. 19 ; ecrans.md l. 24'),
'<li><b>Données fixes</b> · le tableau est celui de la balance équilibrée du 03/12/2027 : aucun montant ne change ; la pastille « Équilibrée » devient « Contrôle échoué ».</li>']
s=vide_liste(s,''.join(lis))
ecrire('%s/%s'%('images-module-11',nom),s) if False else open(EC+'images-module-11/'+nom+'.html','w',encoding='utf-8').write(s)
liens_ajoute('W21',[{"page":nom,"libelle":"Télécharger (PDF)","cible":"affichage"},{"page":nom,"libelle":"CSV","cible":"affichage"},{"page":nom,"libelle":"XLSX","cible":"affichage"}])
print('ok')
