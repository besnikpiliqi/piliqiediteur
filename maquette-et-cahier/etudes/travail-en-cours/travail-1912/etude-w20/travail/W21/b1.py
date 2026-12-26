import sys; sys.path.insert(0,"/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W21")
from h import *
p='images-module-11/N11.5-balance-ecart'
s=lire(p)
m=re.search(r'<div class="alerte alerte--danger" role="alert">.*?Écart de 12,00.*?</div></div>',s,re.S)
old=m.group(0); print(repr(old[-160:]))
new='<div class="alerte alerte--info" role="status">'+INFO+'<div class="alerte__texte"><p>Les totaux de cette page ont été refaits cette nuit depuis vos documents et vos écritures : un écart de 12,00 € a été corrigé. Vos documents et vos écritures n’ont pas changé. Un fichier téléchargé avant le 03/12/2027 peut porter l’ancien total.</p></div></div>'
s=rep(s,old,new)
s=rep(s,'<span class="pastille pastille--danger pastille--petite"><span class="pastille__point"></span>Contrôle échoué</span>','<span class="pastille pastille--ok pastille--petite"><span class="pastille__point"></span>Équilibrée</span>')
s=sans_marques(s)
s=repl_li(s,'La vérification de la nuit trouve un écart','<li><b class="marque marque--nouveau">Nouveau</b> · <b>N11.5</b> · Les totaux de la balance ont été refaits la nuit depuis les documents et les écritures enregistrés : un bandeau d’information dit l’écart de 12,00 € corrigé, que rien d’enregistré n’a changé et qu’un fichier téléchargé avant le 03/12/2027 peut porter l’ancien total ; la puce reprend « Équilibrée » (vitesse-et-tables-de-totaux.md l. 19 ; ecrans.md l. 24).</li>')
s=li_en_tete(s,'<li><b>Corrigé le 20/12/2026</b> · le bandeau d’erreur « l’éditeur est prévenu » devient un bandeau d’information sur les totaux refaits la nuit, la puce « Contrôle échoué » reprend « Équilibrée », et le liseré « Ajout » du menu part (vitesse-et-tables-de-totaux.md l. 19 ; ecrans.md l. 24).</li>')
ecrire(p,s)
