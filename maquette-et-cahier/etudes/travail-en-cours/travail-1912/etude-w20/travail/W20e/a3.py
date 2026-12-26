import sys,re
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20e')
from lib import *
from decimal import Decimal as Dc
D='images-module-11'
MIN='<main class="main" id="main">'
def inner(m): 
    assert m.startswith(MIN) and m.endswith('</main>')
    return m[len(MIN):-7]
def get_main(p):
    s=load(p); return s[s.index('<main'):s.index('</main>')+7]
def fnum(x):
    return '<span class="gris">–</span>' if x==0 else '<span class="nombre-fixe">%s</span>' % num(float(x))

# ------------------------------------------------------------- E057 balance lue par L. Fontaine
def e057():
    m=get_main(D+'/N11.5-balance.html')
    notice='<div class="alerte alerte--info" role="status"><svg class="i" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m11.25 11.25.041-.02a.75.75 0 0 1 1.063.852l-.708 2.836a.75.75 0 0 0 1.063.853l.041-.021M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0Zm-9-3.75h.008v.008H12V8.25Z"/></svg><div class="alerte__texte"><p>Vous lisez la comptabilité de la société : seuls le propriétaire et l’expert-comptable de la société la tiennent.</p></div></div>'
    m=rep(m,'<div class="pile-m5">','<div class="pile-m5">'+notice)
    accts=re.findall(r'<a class="lien-action nombre-fixe" href="#">([^<]*)</a>',m)
    s=load(D+'/N11.12-fec-administrateur.html')
    s=set_title(s,'Balance · lue par un administrateur · PILIQI')
    s=swap_main(s,inner(m)); s=menu_on(s,'Balance'); s=strip_marks(s); s=ensure_marque(s)
    s=set_band(s,[nouveau('Balance lue par un administrateur','la balance de SAS Mobile Express au 03/12/2027, lue et téléchargée par L. Fontaine, administratrice de tous les établissements : mêmes colonnes et mêmes totaux que pour le propriétaire','comptabilite.md l. 19'),
      ajout('« Vous lisez la comptabilité de la société : seuls le propriétaire et l’expert-comptable de la société la tiennent. » ; l’administrateur de tous les établissements lit la comptabilité, sans aucun bouton de saisie','comptabilite.md l. 19'),
      ajout('la balance se lit dans les soldes des comptes par jour, jamais dans les écritures une à une ; chaque compte mène à son grand livre','comptabilite.md l. 67')])
    n='N11.12-balance-lue-administrateur-fontaine-sas-mobile-e'
    write(D,n,s)
    for a in accts: lien(n,a,'11:N11.4-grand-livre-administrateur')
    for l in ('Télécharger (PDF)','CSV','XLSX','Du','Au','Établissement','Comptes','Comptes auxiliaires'): lien(n,l,'affichage')

# ------------------------------------------------------------- grand livre de Marchal : un seul calcul
OPEN={'108':(0,7850.40),'2183':(600.00,0),'28183':(0,100.00),'512':(7350.40,0)}
MOV={ # compte : (débit, crédit) de l'exercice jusqu'au 03/12/2027
 '108':(6000.00,0),'2183':(1899.00,0),'401':(4600.00,4870.66),'411':(21600.00,19800.00),
 '44562':(379.80,0),'44566':(351.98,0),'44571120':(0,3760.00),
 '512':(19800.00,10600.00),'530':(960.00,0),'6064':(1040.00,0),'616':(480.00,0),'651':(719.88,0),'706':(0,18800.00)}
LIB={'108':'Compte de l’exploitant','2183':'Matériel de bureau et matériel informatique','28183':'Amortissements du matériel de bureau et du matériel informatique',
 '401':'Fournisseurs','411':'Clients','44562':'TVA déductible sur immobilisations','44566':'TVA déductible sur autres biens et services',
 '44571120':'TVA collectée, métropole continentale, taux 20 %','512':'Banque','530':'Caisse','6064':'Fournitures administratives','616':'Primes d’assurance',
 '651':'Redevances pour concessions, brevets, licences','706':'Prestations de services'}
def balance_rows():
    comptes=sorted(set(OPEN)|set(MOV),key=lambda c:(c.ljust(9,'0'),c))
    rows=[];T=[Dc(0)]*6
    for c in comptes:
        od,oc=[Dc(str(x)) for x in OPEN.get(c,(0,0))]
        md,mc=[Dc(str(x)) for x in MOV.get(c,(0,0))]
        net=od-oc+md-mc
        sd,sc=(net,Dc(0)) if net>0 else (Dc(0),-net)
        vals=[od,oc,md,mc,sd,sc]
        T=[a+b for a,b in zip(T,vals)]
        rows.append((c,vals))
    return rows,T
def e271():
    rows,T=balance_rows()
    assert T[0]==T[1] and T[2]==T[3] and T[4]==T[5], T
    m=get_main(D+'/N11.5-balance.html')
    i=m.index('<tbody>')+7; j=m.index('</tbody>')
    body=''
    for c,v in rows:
        body+='<tr><td><span class="nombre-fixe">%s</span></td><td class="lib">%s</td>%s</tr>' % (c,LIB[c],''.join('<td class="num">%s</td>'%fnum(x) for x in v))
    body+='<tr class="ligne-total"><td colspan="2"><b>Totaux</b></td>%s</tr>' % ''.join('<td class="num"><b><span class="nombre-fixe">%s</span></b></td>'%num(float(x)) for x in T)
    m=m[:i]+body+m[j:]
    m=re.sub(r'43 comptes · ','%d comptes · '%len(rows),m)
    m=rep(m,'Balance au 03/12/2027','Balance au 03/12/2027')
    # un seul établissement : pas de filtre par établissement
    m,n=re.subn(r'<div class="champ"><label class="champ__libelle" for="etab">.*?</select></div>','',m,count=1,flags=re.S); assert n==1
    # accord de la barre d'en-tête
    s=load(D+'/N11.17-registre-des-immobilisations-et-des-amortissements.html')
    s=set_title(s,'Balance · entrepreneur individuel au BNC · PILIQI')
    s=swap_main(s,inner(m)); s=menu_on(s,'Balance'); s=strip_marks(s); s=ensure_marque(s)
    s=set_band(s,[nouveau('Balance','la balance d’EI Studio Marchal au 03/12/2027, vue par A. Marchal, propriétaire : ouverture, mouvements et soldes de chaque compte, totaux égaux colonne à colonne','comptabilite.md l. 19'),
      ajout('le propriétaire tient la comptabilité de l’exercice « Tenue dans PILIQI » et lit sa balance ; le bilan d’ouverture de l’entreprise individuelle met l’écart au compte de l’exploitant (108) et les amortissements reconstitués en 28183','comptabilite-cloture-banque-et-tresorerie.md l. 28'),
      ajout('la balance se lit dans les soldes des comptes par jour, jamais dans les écritures une à une ; un seul établissement, donc aucun filtre par établissement','comptabilite.md l. 67')])
    n='N11.17-page-balance-menu-entrepreneur-individuel-bnc-ma'
    write(D,n,s)
    for l in ('Télécharger (PDF)','CSV','XLSX','Du','Au','Comptes','Comptes auxiliaires'): lien(n,l,'affichage')

# ------------------------------------------------------------- E269 écritures de Marchal
def e269():
    CH=re.search(r'<span class="chev" aria-hidden="true">(<svg.*?</svg>)</span>',get_main(D+'/N11.2-ecritures.html'),re.S).group(1)
    m=get_main(D+'/N11.2-ecritures.html')
    pas='<span class="pastille pastille--ok pastille--petite"><span class="pastille__point"></span>Validée</span>'
    def ligne(numero,date,piece,lib,raison,mt,ouverte=False,detail=None):
        r='<tr class="ec-ligne%s"><td><span class="chev%s" aria-hidden="true">%s</span><b>%s</b></td><td>%s</td><td>%s</td><td>%s<span class="apercu__raison">%s</span></td><td class="num"><span class="nombre-fixe">%s</span></td><td class="num"><span class="nombre-fixe">%s</span></td><td>%s</td></tr>' % (' ec-ligne--ouverte' if ouverte else '',' chev--ouvert' if ouverte else '',CH,numero,date,piece,lib,raison,mt,mt,pas)
        if ouverte:
            r+='<tr class="ec-detail"><td colspan="7"><div class="ecriture-lignes"><table class="apercu__table apercu__table--lignes"><thead><tr><th>Compte</th><th>Intitulé</th><th class="num">Débit</th><th class="num">Crédit</th><th>Lettre</th></tr></thead><tbody>'
            for c,i,d,cr,l in detail:
                r+='<tr><td><span class="nombre-fixe">%s</span></td><td>%s</td><td class="num">%s</td><td class="num">%s</td><td>%s</td></tr>'%(c,i,('<span class="nombre-fixe">%s</span>'%d) if d else '<span class="gris">–</span>',('<span class="nombre-fixe">%s</span>'%cr) if cr else '<span class="gris">–</span>',('<span class="nombre-fixe">%s</span>'%l) if l else '<span class="gris">–</span>')
            tot=detail[0][2] if detail[0][2] else detail[0][3]
            r+='<tr class="ligne-total"><td colspan="2"><b>Total de l’écriture</b></td><td class="num"><b><span class="nombre-fixe">%s</span></b></td><td class="num"><b><span class="nombre-fixe">%s</span></b></td><td></td></tr></tbody></table></div></td></tr>'%(mt,mt)
        return r
    L=[ligne('BQ01 000044','28/11/2027','PRLV-00011','Règlement de CHG-2027-00013 · Adobe Systems','Banque 1','71,99',True,[('401','Fournisseurs · Adobe Systems','71,99','','AB'),('512','Banque','','71,99','')]),
       ligne('CH 000013','28/11/2027','CHG-2027-00013','Abonnement au logiciel de novembre · Adobe Systems','Charges','71,99'),
       ligne('CA-ESP-STU 000007','20/11/2027','TZ-STU-2027-000019','Clôture du jour du 20/11/2027 · 3 ventes en espèces','Caisse · espèces','120,00'),
       ligne('BQ01 000043','15/11/2027','CHQ-00004','Remise du chèque de Mme Caradec · FAC-STU-2027-000030','Banque 1','450,00'),
       ligne('BQ01 000042','08/11/2027','CB-00007','Règlement de CHG-2027-00012 · Imprimerie Lenoir','Banque 1','86,40'),
       ligne('CH 000012','08/11/2027','CHG-2027-00012','Épreuves couleur · Imprimerie Lenoir','Charges','86,40'),
       ligne('BQ01 000041','03/11/2027','VIR-00031','Règlement de FAC-STU-2027-000029 · Éditions du Phare','Banque 1','1 200,00')]
    i=m.index('<tbody>')+7; j=m.rindex('</tbody>')
    m=m[:i]+''.join(L)+m[j:]
    m=rep(m,'Lignes 1 à 8 sur 411','Lignes 1 à 7 sur 7')
    m=re.sub(r'<a class="lien-action" href="#">([^<]*)</a>',r'\1',m)
    m=rep(m,'<span class="pastille pastille--neutre pastille--petite">VT-MTR</span><span class="pastille pastille--neutre pastille--petite">CA-ESP-MTR</span>','<span class="pastille pastille--neutre pastille--petite">VT-STU</span><span class="pastille pastille--neutre pastille--petite">CA-ESP-STU</span>')
    m=rep(m,'Établissement : Toute la société · Mois : Décembre 2027','Mois : Novembre 2027')
    m=rep(m,'Figer novembre','Figer novembre')
    s=load(D+'/N11.17-registre-des-immobilisations-et-des-amortissements.html')
    s=set_title(s,'Écritures · entrepreneur individuel au BNC · PILIQI')
    s=swap_main(s,inner(m)); s=menu_on(s,'Écritures'); s=strip_marks(s); s=ensure_marque(s)
    s=set_band(s,[nouveau('Écritures','les écritures validées de novembre 2027 d’EI Studio Marchal, vues par A. Marchal, propriétaire : le bandeau des mois, les filtres, la liste dont la première écriture est dépliée sur ses lignes','comptabilite.md l. 19'),
      ajout('une écriture enregistrée n’est jamais modifiée ni supprimée, numérotée sans trou par journal et par exercice ; chaque mois se fige d’un geste ou de lui-même au plus tard le dernier jour du mois qui suit','comptabilite.md l. 32'),
      ajout('les écritures générées : une par charge, une par affectation bancaire, une par clôture du jour pour les ventes en espèces ; ce sont celles dont le livre-journal des recettes et des dépenses tire ses lignes','comptabilite.md l. 98'),
      ajout('le livre-journal s’édite en PDF, centralisé par journal','comptabilite.md l. 35')])
    n='N11.17-page-ecritures-menu-entrepreneur-individuel-bnc'
    write(D,n,s)
    lien(n,'Saisir une écriture','11:N11.3-saisie-vide'); lien(n,'Figer novembre','11:N11.2-figer-un-mois'); lien(n,'Télécharger le livre-journal','affichage')
    for l in ('Tous les journaux','VT-STU','CA-ESP-STU','CH','BQ01','OD','Toutes','Brouillards','Validées','Extournées'): lien(n,l,'affichage')

# ------------------------------------------------------------- E273 clôture de Marchal
def e273():
    m=get_main(D+'/N11.10-mois-non-figes.html')
    m=re.sub(r'<a class="lien-action" href="#">([^<]*)</a>',r'\1',m)
    m=rep(m,' · page dessinée au 20/01/2028','')
    s=load(D+'/N11.17-registre-des-immobilisations-et-des-amortissements.html')
    s=set_title(s,'Clôture de l’exercice · entrepreneur individuel au BNC · PILIQI')
    s=swap_main(s,inner(m)); s=menu_on(s,'Clôture de l’exercice'); s=strip_marks(s); s=ensure_marque(s)
    s=set_band(s,[nouveau('Clôture de l’exercice','les six étapes de la clôture de 2027 d’EI Studio Marchal, vues par A. Marchal, propriétaire : la première est bloquée, car décembre n’est pas figé','comptabilite.md l. 19'),
      ajout('qui tient la comptabilité (le propriétaire, avec la double authentification) clôture l’exercice ; la clôture génère au journal AN de l’exercice suivant les à-nouveaux des comptes des classes 1 à 5','comptabilite-cloture-banque-et-tresorerie.md l. 29'),
      ajout('la clôture est refusée tant que le compte 4711 n’est pas soldé','comptabilite-cloture-banque-et-tresorerie.md l. 40')])
    n='N11.17-page-cloture-exercice-menu-entrepreneur-individu'
    write(D,n,s)
    lien(n,'Étape suivante','affichage'); lien(n,'Voir les écritures','11:N11.17-page-ecritures-menu-entrepreneur-individuel-bnc')

def build():
    e057(); e271(); e269(); e273()
