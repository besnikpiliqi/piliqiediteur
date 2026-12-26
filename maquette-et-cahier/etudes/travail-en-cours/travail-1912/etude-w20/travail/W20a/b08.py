import sys
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20a')
from lib import *
DOS='images-module-15'
LF_DEP='images-module-1d/images-module-15-E15.7-075-administrateur.html'
RL_DEP='images-module-1d/images-module-15-F15.7-098-administrateur.html'
MIR=lire(RL_DEP)
def note_lecture():
    d=lire('images-module-15/F15.7-090-administrateur.html')
    m=re.findall(r'<p class="sf15-info[^>]*>.*?</p>',d)[0]
    m=m.replace(' correction','').replace(' data-etiquette="Correction proposée"','')
    return m
def build(dep,titre,entree,main,bl):
    s=nouvelle(dep,titre)
    s=remplace_main(s,main)
    s=nettoie(s); s=marques(s)
    s=menu_on(s,entree)
    return bande(s,bl)
EYEBROW=lambda: re.search(r'<div class="eyebrow">.*?</div>',lire('images-module-15/F15.7-090-administrateur.html'),re.S).group(0)
# ---------- Documents (modèle : E15.4-091-copie-des-echanges)
DOCS=main_de(lire('images-module-1d/images-module-15-E15.4-091-copie-des-echanges.html'))
def docs_main(paie,copies,depots_mobile=False):
    m=DOCS
    # carte d'écriture retirée : un compte en lecture n'a aucun bouton d'écriture
    i=m.find('<section class="card"><div class="ch"><h3>Une facture, un ticket de dépense ?</h3>'); j=m.find('</section>',i)+10
    m=m[:i]+m[j:]
    m=re.sub(r'<div class="ajout"[^>]*><div class="acts" style="margin:6px 0 0">.*?</div></div>','',m,flags=re.S)
    if depots_mobile:
        a=m.find('<div class="erl-list">'); b=m.find('</div></div><p class="muted small">',a)
        lst=m[a:b]
        d1=lst[lst.find('<details class="er dr" open="">'):]
        d1=d1[:d1.find('</details>')+10]
        d2=lst[lst.find('<details class="er dr"><summary><span class="erd">22/11'):]
        d2=d2[:d2.find('</details>')+10]
        d1=d1.replace('23/11','30/11').replace('photo-note-restaurant.jpg','tickets-de-la-semaine.pdf').replace("Restaurant L'Établi · 104,00\xa0€",'Tickets du 24 au 30/11')
        d2=d2.replace('22/11','29/11').replace('photo-ticket-carburant.jpg','facture-casque-audio.pdf').replace('Station du Pont · 126,00\xa0€','Boutique en ligne · 129,90\xa0€')
        m=m[:a]+'<div class="erl-list">'+d1+d2+'</div>'+m[b+12:]
        m=re.sub(r'<p class="muted small">(?:(?!</p>).)*factures fournisseur reçues(?:(?!</p>).)*</p>','',m,flags=re.S)
    if not copies:
        for k in ['Échanges avec Cabinet Exemple du','Échanges « Paie » avec Cabinet Exemple']:
            i=m.find(k); 
            if i<0: continue
            s0=m.rfind('<span class="ajout"',0,i); e0=m.find('</li></span>',i)+12
            m=m[:s0]+m[e0:]
    if not paie:
        for k in ['Bulletins de paie de novembre 2027 (7)','Échanges « Paie » avec Cabinet Exemple']:
            i=m.find(k)
            if i<0: continue
            s0=m.rfind('<li>',0,i); e0=m.find('</li>',i)+5
            # un <span class="ajout"> peut entourer le li
            pre=m[:s0]; post=m[e0:]
            if pre.endswith('>') and pre[pre.rfind('<'):].startswith('<span class="ajout"') and post.startswith('</span>'):
                pre=pre[:pre.rfind('<')]; post=post[7:]
            m=pre+post
    return m
CL66='comptes-et-equipe.md l. 66'
def bande_menu(titre,compte,txt,extra):
    return [nouveau(titre,txt)+'.']+extra
# ---- E133 / E286 : Documents
N133='N15.7-documents-mon-cabinet-vus-administrateur-fontain'
N286='N15.7-documents-mon-cabinet-vus-r-lambert-administrate'
def e133():
    return build(LF_DEP,'Documents de Mon cabinet · administrateur','Documents',docs_main(False,False,True),[
      nouveau('Documents de Mon cabinet','l’entrée « Documents » du groupe « Mon cabinet » ouverte par L. Fontaine, administrateur de tous les établissements de SAS Mobile Express, en lecture (comptes-et-equipe.md l. 66 ; ecrans.md l. 105)')+'.',
      '<b>Ajout</b> · l’administrateur de tous les établissements lit ce que voit le propriétaire, sans rien écrire : ni « Ajouter une charge » ni « Retirer » ne lui sont offerts (comptes-et-equipe.md l. 66).',
      '<b>Ajout</b> · aucun bulletin de paie, ni échange « Paie » : ce compte n’a pas l’autorisation « Paie » (comptes-et-equipe.md l. 66 ; echanges-cabinet-client.md l. 21).'])
def e286():
    return build(RL_DEP,'Documents de Mon cabinet · administrateur','Documents',docs_main(True,True,False),[
      nouveau('Documents de Mon cabinet','l’entrée « Documents » du groupe « Mon cabinet » ouverte par R. Lambert, administrateur de tous les établissements de SAS Atelier Morel, en lecture (comptes-et-equipe.md l. 66 ; ecrans.md l. 105)')+'.',
      '<b>Ajout</b> · l’administrateur de tous les établissements lit ce que voit le propriétaire, sans rien écrire : ni « Ajouter une charge » ni « Retirer » ne lui sont offerts (comptes-et-equipe.md l. 66).',
      '<b>Ajout</b> · les bulletins de paie et la copie des échanges « Paie » se lisent parce que R. Lambert a l’autorisation « Paie » (comptes-et-equipe.md l. 66 ; echanges-cabinet-client.md l. 21 et l. 29).'])
# ---- E285 : Messages
N285='N15.7-messages-mon-cabinet-vus-r-lambert-administrateu'
def e285():
    m=main_de(lire('images-module-1d/images-module-15-E15.3-090-messages.html'))
    # pas de « Nouveau fil »
    m=une(m,'<div class="cx"><button class="b p s" type="button">Nouveau fil</button></div>','')
    # pas de zone d'écriture ni de pièces jointes : la note du propriétaire seul
    i=m.find('<form class="cmp"'); j=m.find('</form>',i)+7
    m=m[:i]+note_lecture().replace('Seul le propriétaire écrit au cabinet.','Seul le propriétaire écrit au cabinet.')+m[j:]
    k=m.find('<div class="ajout ajout-m" data-etiquette="Ajout"><div class="attrow">'); l=m.find('</div></div>',k)+12
    m=m[:k]+m[l:]
    return build(RL_DEP,'Messages de Mon cabinet · administrateur','Messages',m,[
      nouveau('Messages de Mon cabinet','l’entrée « Messages » du groupe « Mon cabinet » ouverte par R. Lambert, administrateur de tous les établissements de SAS Atelier Morel : les fils du dossier en lecture (comptes-et-equipe.md l. 66)')+'.',
      '<b>Ajout</b> · « Seul le propriétaire écrit au cabinet. » remplace « Nouveau fil », la zone d’écriture et « Joindre des fichiers » : l’administrateur lit les fils de messages, il n’écrit pas (comptes-et-equipe.md l. 66).',
      '<b>Ajout</b> · le fil « Paie » se lit parce que R. Lambert a l’autorisation « Paie » ; le propriétaire seul y écrit (echanges-cabinet-client.md l. 21).'])
# ---- E284 : Vue d'ensemble
N284='N15.7-vue-ensemble-mon-cabinet-vue-r-lambert-administr'
def e284():
    m=main_de(lire('images-module-1d/images-module-15-E15.1-088-vue-d-ensemble.html'))
    m=re.sub(r'<button class="b p s"( data-a="go" data-r=\'\{"v":"mc","t":"todo"\}\')? type="button">Répondre</button>',lambda x:'<button class="b q s" type="button">Voir</button>',m)
    i=m.find('<div class="acts"><button class="b q s" data-a="go" data-r=\'{"v":"mc","t":"msg"}\''); j=m.find('</div>',i)+6
    assert i>0
    m=m[:i]+note_lecture()+m[j:]
    return build(RL_DEP,'Vue d’ensemble de Mon cabinet · administrateur','Vue d’ensemble',m,[
      nouveau('Vue d’ensemble de Mon cabinet','l’entrée « Vue d’ensemble » du groupe « Mon cabinet » ouverte par R. Lambert, administrateur de tous les établissements de SAS Atelier Morel, en lecture (comptes-et-equipe.md l. 66 ; ecrans.md l. 105)')+'.',
      '<b>Ajout</b> · « Voir » remplace « Répondre » et « Seul le propriétaire écrit au cabinet. » remplace « Écrire un message » : l’administrateur lit ce que voit le propriétaire, il ne répond pas (comptes-et-equipe.md l. 66).'])
# ---- E134 : miroir Fontaine
N134='N15.7-dossier-vu-cabinet-vu-fontaine-administrateur'
def e134():
    f88=lire('images-module-15/F15.7-088-administrateur.html')
    def carte(titre):
        i=f88.find('<h3>%s</h3>'%titre); a=f88.rfind('<section class="card">',0,i); b=f88.find('</section>',i)+10
        return f88[a:b]
    dh=re.search(r'<div class="dhead mirh">.*?</nav>\s*</div>',MIR,re.S).group(0)
    dh=dh.replace('<span class="dcode c-a">0427</span>','<span class="dcode c-e">0641</span>').replace('<h1>SAS Atelier Morel</h1>','<h1>SAS Mobile Express</h1>')
    dh=re.sub(r'<div class="pha correction"[^>]*>','<div class="pha">',dh)
    dh=dh.replace('<button class="tab" data-a="go" data-r=\'{"v":"mir","t":"paie"}\'>Paie et DSN</button>','')
    dh=re.sub(r'<span class="tn( bad)?">\d+</span>','',dh)
    assert 'Paie et DSN' not in dh
    tiles='<div class="tiles s3"><div class="tile"><div class="tl">Chiffre d’affaires 2027</div><div class="tv">1 324 268 €</div><div class="ts">De janvier à novembre</div></div><div class="tile"><div class="tl">Résultat provisoire</div><div class="tv">171 462 €</div><div class="ts">Avant amortissements et impôt</div></div><div class="tile"><div class="tl">Trésorerie</div><div class="tv">171 324 €</div><div class="ts">Banque et caisse au 30/11</div></div></div>'
    cartes_g=carte('Où en est votre comptabilité').replace('Où en est votre comptabilité','Avancement de novembre')
    ech=carte('Prochaines échéances')
    equipe=carte('Votre équipe au cabinet').replace('Votre équipe au cabinet','Équipe du dossier')
    equipe=re.sub(r'<p class="sf15-info[^>]*>.*?</p>','',equipe,flags=re.S)
    act=carte('Fil d’activité du dossier').replace('Fil d’activité du dossier','Activité sur le dossier')
    ech=re.sub(r'<div class="cx"><button class="lnk"[^>]*>Mes déclarations</button></div>','<div class="cx"></div>',ech)
    body='<div class="tabp mir">'+tiles+'<div class="grid g2"><div class="col">'+cartes_g+ech+'</div><div class="col">'+equipe+'</div></div>'+act+'</div>'
    m='<main class="main" id="main">'+dh+body+'</main>'
    m=m.replace('au même instant que Paul R. et Inès B..','au même instant que Paul R. et Inès B.')
    return build(LF_DEP,'Le dossier vu par le cabinet · administrateur','Le dossier vu par le cabinet',m,[
      nouveau('Le dossier vu par le cabinet','l’entrée « Le dossier vu par le cabinet » ouverte par L. Fontaine, administrateur de tous les établissements de SAS Mobile Express : la vue miroir du dossier 0641, en lecture seule, onglet « Synthèse » (cabinet-hors-des-etablissements.md l. 39 ; comptes-et-equipe.md l. 66)')+'.',
      '<b>Ajout</b> · la barre des onglets n’a pas « Paie et DSN » : ce compte n’a pas l’autorisation « Paie » (cabinet-hors-des-etablissements.md l. 39 ; comptes-et-equipe.md l. 66).',
      '<b>Ajout</b> · « Seul le propriétaire écrit au cabinet. » : l’administrateur lit, aucun bouton de dépôt ni de réponse (comptes-et-equipe.md l. 66).'])
if __name__=='__main__':
    for n,f in [(N133,e133),(N286,e286),(N285,e285),(N284,e284),(N134,e134)]:
        print(ecrire(DOS,n,f()))
    DV='15:N15.4-visionneuse-document-remis-cabinet-pdf-bulletins'; CP='15:N15.4-visionneuse-copie-figee-echanges-pdf-remise-fin'
    liens(N133,('Ouvrir',DV))
    liens(N286,('Ouvrir',CP),('Ouvrir',DV))
    liens(N284,('Voir','15:F15.7-089-administrateur'),('Voir les 5 en attente','15:F15.7-089-administrateur'),('Mes déclarations','03:E3.12-declarations-cabinet-exercice-2026'))
    liens(N285)
    liens(N134,('Synthèse','affichage'),('Fiche','16:R16.2-fiche-chef-de-mission'),('Pièces','16:R16.3-pieces-tenue-par-mon-cabinet'),('Charges','14:R14.2-charges-sans-report-du-credit'),('Banque','16:R16.4-banque-tenue-par-mon-cabinet'),('Écritures','16:R16.5-ecritures-brouillards'),('Comptes','16:R16.6-comptes-balance'),('TVA','17:R17.1-tva-a-preparer'),('Contrôles','17:R17.2-controles'),('Juridique','18:R18.3-juridique-comptes-approuves'),('Échanges','15:F15.7-098-echanges-lecture-seule'))
