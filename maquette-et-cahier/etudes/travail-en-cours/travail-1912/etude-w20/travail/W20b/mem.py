import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20b')
from lib import *
mod=lire('images-module-26/R26.1-menu-du-compte-du-cabinet-ouvert.html')
pop_cab=re.search(r'<div class="pop wide" id="pop".*?</div></div></div></body>',mod,re.S).group(0)[:-len('</div></body>')]
modet=lire('images-module-26/E26.1-menu-du-compte-etablissement-ouvert.html')
pop_et=re.search(r'<div class="pop wide" id="pop".*?</div></div></div></body>',modet,re.S).group(0)[:-len('</div></body>')]
def pop_de(base,nom,role,sujet=None):
    p=base
    p=re.sub(r'<div class="pop-h">.*?<small([^>]*)>.*?</small></div>',lambda m:'<div class="pop-h">%s<small%s>%s</small></div>'%(nom,m.group(1),role),p,count=1,flags=re.S)
    return p
def retirer(p,motif):
    return re.sub(motif,'',p,flags=re.S)
# --- Paul R.
pc=pop_de(pop_cab,'Paul R.','Membre du cabinet')
pc=retirer(pc,r'<span class="ajout" data-etiquette="Ajout" style="display:block;margin:20px 0 8px"><button data-a="go"><svg(?:(?!</span>).)*Administration de la société</button></span>')
pc=retirer(pc,r'<span class="ajout" data-etiquette="Ajout" style="display:block;margin:20px 0 8px"><div class="fi-ddl" style="padding:0"><div class="hd">Mes établissements</div>(?:(?!</span>).)*</span><div class="sep"></div>')
assert 'Administration de la société' not in pc and 'Mes établissements' not in pc and 'Votre profil' in pc
# --- P. Lucien
pe=pop_de(pop_et,'P. Lucien','Responsable de l’établissement Fort-de-France · Martinique')
ecrire=re.search(r'<button data-a="ecrire".*?</button>',pop_cab,re.S).group(0).replace('Question de Cabinet Exemple','Question de Maison Ferrand')
pe=pe.replace('<button aria-expanded="false" data-a="legal">',ecrire+'<button aria-expanded="false" data-a="legal">',1)
CFG={
 'E369':dict(pop=pc,titre='Menu du compte · Paul R., membre du cabinet',nom='Paul R., membre du cabinet',
   ajouts=['« Votre profil » ouvre le profil du compte ; « Aide et contact » ouvre dans un nouvel onglet la page publique ; « Écrire à l’éditeur » ouvre la messagerie de l’appareil, sujet « Question de Cabinet Exemple » ; « Informations légales » se déplie dans le menu, sans appel au serveur (ecrans.md l. 74 ; ecrans.md l. 76)',
           'le menu d’un membre n’a ni « Administration de la société », réservée au propriétaire du cabinet, ni « Mes établissements » (ecrans.md l. 103)',
           '« Thème clair ou sombre » et « Déconnexion » gardent leur texte et leur ordre (ecrans.md l. 74 ; ecrans.md l. 79)']),
 'E409':dict(pop=pe,titre='Menu du compte · P. Lucien, responsable',nom='P. Lucien, responsable de Fort-de-France · Martinique',
   ajouts=['« Votre profil » ouvre le profil du compte ; « Aide et contact » ouvre dans un nouvel onglet la page publique ; « Écrire à l’éditeur » ouvre la messagerie de l’appareil, sujet « Question de Maison Ferrand » ; « Informations légales » se déplie dans le menu, sans appel au serveur (ecrans.md l. 74 ; ecrans.md l. 76)',
           'dans le panneau d’un établissement, le menu du compte n’a ni « Administration de la société » ni « Changer d’établissement » (ecrans.md l. 73)',
           '« Thème clair ou sombre » et « Déconnexion » gardent leur texte et leur ordre (ecrans.md l. 74 ; ecrans.md l. 79)']),
}
for id_,c in CFG.items():
    e=ecran(id_); d=e['depart']; nomp=e['page_nouvelle']
    p=Page(d['chemin'])
    p.titre(c['titre'])
    p.retirer_pop().nettoyer().css_marque()
    p.css_manquant('images-module-26/R26.1-menu-du-compte-du-cabinet-ouvert.html','w20b-pop-css')
    pop=re.sub(r'<span class="ajout" data-etiquette="Ajout" style="display:block;margin:20px 0 8px">(.*?)</span>(?=<)',lambda m:m.group(1),c['pop'],flags=re.S) if False else c['pop']
    fin=p.s.rfind('</div></body>')
    p.s=p.s[:fin]+pop+p.s[fin:]
    p.nettoyer()
    p.bande([li_nouveau('Menu du compte ouvert, vu par %s'%c['nom'],'le menu du compte s’ouvre sous la barre du haut, avec les entrées que ce compte a',"ecrans.md l. 74")]+[li_ajout(t,'ecrans.md l. 74') if '(ecrans' not in t else '<li><b>Ajout</b> · %s.</li>'%t for t in c['ajouts']])
    p.ecrire(e['dossier'],nomp)
    lien(nomp,'Votre profil','2:P1-profil-proprietaire')
    lien(nomp,'Aide et contact','2b:N13-aide-et-contact-recuperation')
    lien(nomp,'Écrire à l’éditeur','affichage')
    lien(nomp,'Informations légales','affichage')
    lien(nomp,'Thème clair ou sombre','affichage')
    lien(nomp,'Déconnexion','2:C1-connexion')
    print(id_,nomp)
sauver_liens('mem')
