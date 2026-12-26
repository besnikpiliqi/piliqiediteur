import json,re,sys
R='/tmp/claude-0/s/776445562285/scratchpad/'; E=R+'maquette/maquette-et-cahier/en-cours/'; P=R+'plan-parties/'
D='images-module-1d/images-module-'
TIT={'images-module-24/N24.11-premieres-etapes-votre-formule':'Premières étapes pendant l’essai gratuit','images-module-24/N24.11-premieres-etapes-micro-entrepreneur':'Premières étapes d’un micro-entrepreneur',
 D+'24-N24.11-paiement-en-cours':'Premières étapes : paiement en cours',D+'13-R13.1-accueil-essai':'Accueil du cabinet · essai gratuit',D+'13-R13.1-demander-le-courrier':'Accueil du cabinet · demander le courrier',
 D+'2-X2-essai-termine-proprietaire':'Votre essai gratuit est terminé · propriétaire',D+'2-X2-essai-termine-administrateur':'Votre essai gratuit est terminé · autre compte',D+'2-X2-quitter-piliqi':'Votre essai gratuit est terminé · quitter PILIQI',
 D+'2-X1-inscription-close-apres-l-essai':'Inscription close après l’essai gratuit',D+'25-N25.4-fiche-societe-essai':'Fiche d’une société : Essai gratuit'}
for c,t in TIT.items():
    s=open(E+c+'.html',encoding='utf-8').read(); s,n=re.subn(r'<title>.*?</title>',f'<title>{t} · PILIQI</title>',s,count=1,flags=re.S); assert n,c; open(E+c+'.html','w',encoding='utf-8').write(s)
f=P+'decoupage/ecrans-choisis.json'; txt=open(f,encoding='utf-8').read(); d=json.loads(txt)
for n in ('s-abonner','s-abonner-paiement-refuse','s-abonner-siren-deja-pris','s-abonner-adresse-introuvable'): d[D+'24-N24.11-'+n]='societe/abonnement'
d[D+'24-N24.11-paiement-en-cours']='societe/tableau-de-bord'
for n in ('EM-abonnement-courrier-parti','EM-essai-finit-dans-trois-jours','EM-essai-termine','EM-inscription-close-dans-sept-jours','X1-inscription-close-apres-l-essai','X2-essai-termine-proprietaire','X2-essai-termine-administrateur','X2-quitter-piliqi'): d[D+'2-'+n]='acces/inscription'
d[D+'13-R13.1-accueil-essai']='cabinet/accueil'; d[D+'13-R13.1-demander-le-courrier']='cabinet/verification'; d[D+'25-N25.4-fiche-societe-essai']='editeur/societes'
ind=re.search(r'\n( +)"',txt); open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=len(ind[1]) if ind else None)+('\n' if txt.endswith('\n') else ''))
f=P+'decoupage/autres.json'; txt=open(f,encoding='utf-8').read(); a=json.loads(txt)
assert json.dumps(a,ensure_ascii=False,indent=1)==txt.rstrip('\n'),'forme'
for x in a['parties']:
    if x['id']=='acces/inscription':
        x['boutons'].append({'libelle':'Votre essai gratuit est terminé (page seule d’un compte d’une société dont l’essai est fini sans abonnement)','sorte':'page hors menu','comptes':'chaque compte de la société ; « S’abonner » et « Quitter PILIQI » au propriétaire seul'})
        x['description']=x['description'].replace('création de la société et de son propriétaire, accusé de réception, clôture de l’inscription','« Commencer l’essai gratuit », qui crée la société et son propriétaire sans courrier ni moyen de paiement, accusé de réception, essai gratuit de quatorze jours, ses e-mails, l’espace bloqué à sa fin, « Quitter PILIQI », clôture de l’inscription').replace('le premier code du courrier naît par l’action de societe/verification, qui tient codes_confirmation ; crée','le courrier et son premier code partent au paiement de l’abonnement (societe/abonnement) ou à « Demander le courrier » d’un cabinet (cabinet/verification) ; crée').replace('EM07 (clôture)','EM07 (clôture), et ceux de l’essai (trois jours avant sa fin, le jour où l’espace se bloque, sept jours avant la clôture)')
        assert 'Commencer l’essai' in x['description'] and '« Demander le courrier »' in x['description'] and 'ceux de l’essai' in x['description']
    if x['id']=='site-public/commencer':
        x['description']=x['description'].replace(' et à la démonstration',''); x['lots']=['L110']
    if x['id']=='site-public/demonstration':
        x.update(id='acces/demonstration',titre='Démonstration',espace='acces',description='La maquette, réservée aux comptes connectés d’une société inscrite, pendant l’essai gratuit comme après, chacune celle de son type (« Entreprise » ou « Cabinet d’expertise comptable ») : fichiers statiques d’un stockage privé, sur leur propre domaine, ouverts par une adresse signée de deux heures ; données fictives fixes, rien envoyé ni gardé, sans l’espace de l’éditeur ; aucune page du site public n’y mène ; L01 retire l’ancien site de démonstration (demonstration.md:19).',
          boutons=[{'libelle':'Voir la démonstration (premières étapes et accueil du cabinet)','sorte':'page hors menu','comptes':'chaque compte connecté d’une société inscrite dont l’espace n’est ni bloqué, ni fermé, ni suspendu'}],
          paths=['**/*{Demonstration,Demo}*','**/*{Demonstration,Demo}*/**','tests/Feature/Demonstration/**','tests/Browser/Demonstration/**'],communs=['commun/isolation','commun/developpement-et-securite','commun/organisation','commun/outillage','commun/ecrans-et-gestes'],lots=['L88','L80','L01','L84'])
open(f,'w',encoding='utf-8').write(json.dumps(a,ensure_ascii=False,indent=1)+('\n' if txt.endswith('\n') else ''))
def part(g,i,fn):
    f=P+f'decoupage/{g}.json'; txt=open(f,encoding='utf-8').read(); a=json.loads(txt)
    k=next((k for k in (1,2,None) if json.dumps(a,ensure_ascii=False,indent=k)==txt.rstrip('\n')),0); assert k!=0,('forme',g)
    x=next(x for x in a['parties'] if x['id']==i); fn(x); open(f,'w',encoding='utf-8').write(json.dumps(a,ensure_ascii=False,indent=k)+('\n' if txt.endswith('\n') else ''))
def v(x):
    b=x['description']; x['description']=b.replace('le premier code naît à la création de la société par acces/inscription,','le premier code naît au paiement de l’abonnement par societe/abonnement, ou à « Demander le courrier » d’un cabinet par cabinet/verification,'); assert b!=x['description']
    x['boutons'][1]['comptes']='Propriétaire, une fois l’abonnement payé et le courrier reçu : validation de la société par le code du courrier recommandé'
def ab(x):
    b=x['description']; x['description']=b.replace('Abonnement de la société : forfait','Abonnement de la société : « S’abonner », qui paie le premier mois ou l’année, prend le SIREN et fait partir le courrier ; forfait'); assert b!=x['description']
    x['boutons'].append({'libelle':'S’abonner (premières étapes et page « Votre essai gratuit est terminé »)','sorte':'page hors menu','comptes':'Propriétaire'})
def cv(x):
    b=x['description']; x['description']=b.replace('Vérification du cabinet : code','Vérification du cabinet : « Demander le courrier », qui prend le SIREN et fait partir le courrier, sans prix ; code'); assert b!=x['description']
    x['boutons'].append({'libelle':'Demander le courrier (accueil du cabinet pendant son essai et page « Votre essai gratuit est terminé »)','sorte':'page hors menu','comptes':'Propriétaire du cabinet'})
part('societe','societe/verification',v); part('societe','societe/abonnement',ab); part('cabinet','cabinet/verification',cv)
print('fait')
