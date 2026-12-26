import sys; sys.path.insert(0,"/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W22")
from lib import *
D='images-module-16/'
pages=[('N16.7-plan-standard-du-cabinet','Plan standard'),('N16.7-modele-de-la-plaquette','Modèle de la plaquette'),('N16.7-modele-de-la-plaquette-apres','Modèle de la plaquette'),
 ('N16.7-fenetre-ajouter-subdivision-plan-standard','Plan standard'),('N16.7-fenetre-ajouter-subdivision-plan-standard-apres','Plan standard'),
 ('N16.7-fenetre-designer-compte-plan-standard','Plan standard'),('N16.7-fenetre-designer-compte-plan-standard-apres','Plan standard')]
VIEUX='La comptabilité d’une société tenue dans PILIQI garde le plan de PILIQI.'
NEUF='La comptabilité d’une société tenue dans PILIQI suit son propre plan : la liste de PILIQI et ses subdivisions.'
for n,actif in pages:
    p=D+n; sauve(p)
    s=lire(p)
    s=rep(s,'<span class="nl">Plan standard</span>','<span class="nl">Méthodes du cabinet</span>')
    s=re.sub(r'<h1 class="titre-nu">[^<]*</h1>','<h1 class="titre-nu">Méthodes du cabinet</h1>',s,count=1)
    assert 'Méthodes du cabinet</h1>' in s
    if 'bloc-onglets13' in s[s.rfind('</style>'):]: s=remplace_onglets(s,actif)
    else: s=ajoute_onglets_apres_entete(s,actif)
    quoi=['l’entrée de menu « Plan standard » devient « Méthodes du cabinet », le titre de la page aussi, et la barre d’onglets compte les six onglets (Plan standard, Modèle de la plaquette, Modèles d’écritures, Règles d’affectation, Cycles de révision, Lettres de mission)']
    if VIEUX in s:
        s=rep(s,VIEUX,NEUF); quoi.append('la phrase sur la comptabilité d’une société dit qu’elle suit son propre plan')
    li='<li><b>Corrigé le 20/12/2026</b> · %s (methodes-du-cabinet.md l. 17 ; equipe-du-cabinet.md l. 52).</li>'%' ; '.join(quoi)
    if n=='N16.7-plan-standard-du-cabinet':
        d,f=li_de(s,'QW13-2'); s=s[:d]+s[f:]
        s=repl_li(s,'entrée « Plan standard » du menu','<li><b>Ajout</b> · entrée « Méthodes du cabinet » du menu du cabinet, pour le propriétaire seul : une seule page pour les six méthodes (equipe-du-cabinet.md l. 52).</li>')
        li=li.replace('(methodes-du-cabinet.md','; l’annotation sur l’attente des autres méthodes se retire (methodes-du-cabinet.md')
        li=li.replace(' ; l’annotation','; l’annotation',1) if False else li
    s=li_en_tete(s,li)
    ecrire(p,s)
    print('ok',n)
