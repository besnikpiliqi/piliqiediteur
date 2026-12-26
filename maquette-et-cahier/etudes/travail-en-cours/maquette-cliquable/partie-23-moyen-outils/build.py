import sys,re,os,json,html
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/partie-23-moyen-outils')
from extract import current
OUT='/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/partie-23-moyen/'
RETIRED={ 'N23.1-compte-poste-reconnu','N23.1-compte-societe-suspendue','N23.1-versements','N23.2-notifications','N23.2-notifications-vide',
 'N23.6-fenetre-brancher-le-compte','N23.6-fenetre-brancher-titulaire-refuse','N23.6-fenetre-changer-le-secret','N23.6-fenetre-couper-le-compte','N23.6-fenetre-double-authentification'}
# raccourcis de cibles
FATT='E23.1-fiche-facture-paiement-en-attente'; FNEW='E23.1-fiche-facture-fenetre-nouveau-lien'; FCREE='E23.1-fiche-facture-fenetre-lien-cree'
FREC='E23.1-fiche-facture-paiement-en-ligne-recu'; FCONT='E23.1-fiche-facture-contestation'; FREMB='E23.1-fiche-facture-remboursement-a-noter'
MENV='E23.2-modele-envoi-payer-en-ligne'; MREL='E23.2-modele-relance-payer-en-ligne'
ENV='E23.3-facture-envoyer-par-e-mail-lien'; REL='E23.3-facture-relancer-lien'
BANQ='E23.7-banque-versements-du-prestataire'; CHOIX='E23.7-affecter-versement-du-prestataire-choix'
CHARGE='E23.7-affecter-versement-du-prestataire-charge'; ATT='E23.7-affecter-versement-du-prestataire-attente'
PREREMB='E23.8-rembourser-prerempli-depuis-la-facture'
AFP='E23.9-a-faire-etablissement-proprietaire'; AFR='E23.9-a-faire-etablissement-responsable'; AFS='E23.9-a-faire-societe'
JOUR='E23.11-journal-d-audit-paiement-en-ligne'
LIST='F23.1-paiements-liste-filtre-paiement-en-ligne'; CLOT='F23.1-cloture-du-jour-paiement-en-ligne'
N1B='N23.1-compte-branche'
INTP='N23.5-integrations-proprietaire'; INTA='N23.5-integrations-administrateur'
S8B='N23.8-compte-de-la-societe-branche'; S8N='N23.8-compte-de-la-societe-non-branche'
S8FB='N23.8-fenetre-brancher-le-compte-de-la-societe'; S8FC='N23.8-fenetre-couper-le-compte-de-la-societe'; S8FD='N23.8-fenetre-double-authentification'
N10='N23.10-banque-versement-du-compte-de-la-societe'; N11C='N23.11-confirmer-le-compte-stripe'; N12='N23.12-compte-d-un-etablissement'
N13='N23.13-contre-passer-un-paiement-en-ligne'; N13F='N23.13-contre-passer-un-paiement-en-ligne-fenetre'
PAY='N23.3-page-publique-a-payer'; PREST='N23.3-page-du-prestataire'
R1E='R23.1-ventes-et-achats-encaissements-paiement-en-ligne'; R2A='R23.2-banque-versement-du-prestataire-a-affecter'; R2F='R23.2-banque-versement-du-prestataire-affecte'

def L(t): return ('L',t)
def M23(w): return ('M','p23',w)
def MO(w=''): return ('M','autre',w)
HORS=('H',); LOC=('X',)

SHELL_CLS={'ib','srch','fi-ten','who','ham'}
LOCAL_CLS={'filtre','db-pill','fi-bulle','cx-tile'}

def menu_kind(items):
    labs=[x for t,x,a,cx in items if a.get('class','').split()[:1]==['ni']]
    if 'La société' in labs: return 'etab'
    if 'Intégrations' in labs or 'Cabinet comptable' in labs: return 'soc'
    if labs: return 'autre'
    return 'cab'

def role(items):
    for t,x,a,cx in items:
        if a.get('class','').split()[:1]==['who']: return x
    return ''

def decide(page,items,i,self_target):
    """retourne l'action pour l'élément i de la page"""
    t,x,a,cx=items[i]
    cls=(a.get('class','') or '').split()
    c0=cls[0] if cls else ''
    on='on' in cls
    mk=menu_kind(items); rl=role(items)
    ctx=cx
    occ=sum(1 for j in range(i) if items[j][0]==t and items[j][1]==x)  # rang parmi les identiques
    lab=x
    # --- coque
    if c0 in SHELL_CLS or a.get('aria-label') in('Ouvrir le menu','Notifications','Menu du compte'): return HORS
    if c0=='ni':
        if on: return LOC
        if mk=='etab':
            owner='Propriétaire' in rl
            m={'Paiements':LIST,'Clôtures de caisse':CLOT,'Relances':MREL}
            if owner: m.update({'Tableau de bord':AFP,'La société':AFS,'Paiement en ligne':N1B})
            elif 'Responsable' in rl: m.update({'Tableau de bord':AFR})
            if lab in m: return L(m[lab])
        if mk=='soc':
            owner='Propriétaire' in rl
            if owner:
                m={'Tableau de bord':AFS,'Intégrations':INTP,'Journal d’audit':JOUR,'Banque':BANQ}
            else: m={'Intégrations':INTA}
            if lab in m: return L(m[lab])
        return HORS
    if lab=='Déconnexion': return HORS
    if lab in('Mentions légales','Politique de confidentialité','Conditions générales d’utilisation','Aide') : return HORS
    if page.startswith('R23') and c0=='filtre':
        if lab=='Banque': return L(R2A) if page.startswith('R23.1') else LOC
        if lab=='Ventes et achats': return L(R1E) if page.startswith('R23.2') else LOC
        if lab in('Synthèse','Fiche','Pièces','Charges','Écritures','Comptes','TVA','Contrôles','Paie et DSN','Conseil et IS','Mission','Échanges'): return HORS
        return LOC
    if c0 in LOCAL_CLS: return LOC
    if c0=='cx-ib': # voir le paiement
        if 'du 02/12/2027' in lab and occ==0 and page==LIST: return L(FREC)
        return MO('fiche d’un ticket')
    if lab in('Afficher','Suivant','1','2') and c0 in('fi-lk','on','') and not a.get('href'): return LOC
    if re.match(r'.*↕|.*↓',lab): return LOC
    if lab in('Colonnes',): return LOC
    if c0=='bouton-fermer' : lab='Fermer'
    # --- onglets compte (partie société)
    if lab in('Compte','Notifications','Versements') and c0 in('','on'):
        if on: return LOC
        if page.startswith(('N23.8','N23.11','N23.12')):
            if lab=='Versements': return L(N10 if page.startswith(('N23.8','N23.11')) else BANQ)
            if lab=='Notifications': return M23('Notifications du compte Stripe de la société')
            if lab=='Compte': return L(S8B)
        return LOC
    # --- fiches de facture et fenêtres liées
    fact_pages=page.startswith(('E23.1-','E23.2-modele-envoi','E23.3-','E23.6-','N23.13'))
    if page.startswith('E23.1-lien-de-paiement-refus') or page==('E23.1-fiche-facture-lien-devis-signe-hors-etablissement'):
        if lab=='Créer le lien': return LOC
        if lab=='Fermer':
            if page.endswith('rien-a-payer'): return L(FREC)
            if page.endswith('refus-devis'): return MO('fiche d’un devis, fenêtre fermée')
            if page.endswith('compte-non-branche'): return M23('Fiche d’une facture sans lien, compte non connecté (fenêtre fermée)')
            return M23('Fiche d’une facture issue d’un devis signé hors de l’établissement (fenêtre fermée)')
    if lab=='Voir le message envoyé' and fact_pages:
        return MO('e-mail « Reçu de paiement »') if occ==0 else L(MENV)
    if lab=='Contre-passer' and c0=='fi-lk' and page.startswith(('E23.1-','E23.2','E23.3','E23.6','N23.13')):
        if page.startswith('N23.13') and occ==1: return L(N13F)
        return MO('fenêtre « Contre-passer » d’un paiement par virement') if not page.startswith('N23.13') or occ==0 else LOC
    if lab=='Contre-passer' and c0=='bouton' and page==N13F: return M23('Fiche de la facture après contre-passation d’un paiement en ligne')
    if page==N13F and lab in('Annuler','Fermer'): return L(N13)
    if lab in('Encaisser','Télécharger le PDF','Avoir') and fact_pages: return MO('fenêtre/écran de '+lab)
    if lab=='Factures' and c0=='' and fact_pages: return HORS
    if lab in('Avoirs','Devis') and c0=='' : return HORS
    if lab=='Envoyer par e-mail' and c0=='fi-btn':
        if page in(ENV,): return LOC
        if page in(FREC,FREMB,N13,N13F) or page.startswith('E23.1-lien-de-paiement-refus') or page.endswith('lien-devis-signe-hors-etablissement'): return MO('fenêtre « Envoyer par e-mail » d’une facture payée')
        return L(ENV)
    if lab=='Lien de paiement' and c0=='fi-btn':
        if page==FCONT: return L(FCREE)
        if page==FATT or page in(FNEW,FCREE): return L(FNEW)
    if lab=='Nouveau lien' and c0=='fi-btn': return L(FNEW)
    if lab=='Retirer le lien': return M23('Fenêtre de confirmation « Retirer le lien »')
    if lab=='Créer un nouveau lien': return L(FCREE)
    if lab=='Copier le lien': return LOC
    if page==FNEW and lab=='Annuler': return L(FATT)
    if page==FCREE and lab=='Fermer': return L(FATT)
    if lab=='Noter le remboursement' and page==FREMB: return L(PREREMB)
    if page==PREREMB and lab in('Annuler','Fermer'): return L(FREMB)
    if page==PREREMB and lab=='Noter le remboursement': return M23('Fiche d’un avoir avec le remboursement noté')
    if page=='E23.8-rembourser-paiement-en-ligne':
        if lab in('Annuler','Fermer'): return M23('Fiche d’un avoir (fenêtre « Rembourser » fermée)')
        if lab=='Noter le remboursement': return M23('Fiche d’un avoir avec le remboursement noté')
    if page==MENV:
        if lab=='Fermer': return L(FATT)
        if lab.startswith('Payer'): return L(PAY)
    if page==MREL:
        if lab=='Fermer': return M23('Réglages « Relances » (fenêtre du modèle fermée)')
        if lab.startswith('Payer'): return L(PAY)
        if lab in('Ajouter','Enregistrer'): return MO('réglages « Relances »')
    if page==ENV:
        if lab=='Aperçu': return L(MENV)
        if lab=='Envoyer': return L(FATT)
        if lab=='Annuler': return M23('Fiche d’une facture sans lien (fenêtre « Envoyer par e-mail » fermée)')
    if page==REL:
        if lab=='Relancer': return LOC if occ==0 else L(FATT)
        if lab=='Annuler': return M23('Fiche d’une facture (fenêtre « Relancer » fermée)')
    # --- banque
    if page.startswith(('E23.7','N23.10')):
        if lab=='Affecter' and c0=='bouton' and cx and 'VERS-' in cx:
            if 'VERS-7Q2F' in cx: return L(CHOIX)
            return M23('Affecter une opération : versement '+re.search(r'VERS-\w+-\d+',cx).group(0))
        if lab=='Mettre en attente': return L(BANQ)
        if lab=='Ajouter une part': return LOC
        if page.startswith('E23.7-affecter') and lab in('Annuler','Fermer'): return L(BANQ)
        if page.startswith('E23.7-affecter') and lab=='Affecter' and c0=='bouton' and ('Annuler' in ctx or True) and items[i-1][1]=='Annuler': return L(BANQ)
        if lab in('Importer un relevé','Télécharger','Affecter','Contre-passer l’affectation') or c0=='lien-action': return MO('banque (autre opération)')
    # --- À faire
    if page.startswith('E23.9') or page=='E23.10-menu-societe-integrations':
        if page in(AFP,AFR):
            if lab=='Voir' and 'contesté' in ctx: return L(FCONT)
            if lab=='Noter': return L(PREREMB)
            if lab=='Voir' and 'Trop-perçu' in ctx: return M23('Fiche de la facture FAC-MTR-2027-000388 avec son trop-perçu')
            if lab=='Reconnecter': return L(INTP)
        else:
            if lab=='Affecter': return L(BANQ)
            if lab=='Ouvrir' and 'Paiement en ligne' in ctx: return L(INTP)
            if lab=='Ouvrir' and a.get('href') not in(None,'','#'): return L(INTP)
            if lab=='Voir' and 'Créteil' in ctx: return M23('Notification de Stripe gardée sans rien enregistrer (Créteil · Soleil)')
        return MO('écran d’une autre partie')
    # --- Intégrations / comptes Stripe
    if page in(INTP,INTA):
        if lab=='Ouvrir':
            if 'Banque' in ctx and 'Plateforme' not in ctx.split('Banque')[-1] and ('Dernier relevé' in ctx or 'Banque' in ctx[-80:]): return L(BANQ) if page==INTP else MO('banque vue d’un administrateur')
            if 'Plateforme' in ctx: return MO('connexion à la plateforme agréée (partie 24)')
            if 'Vincennes' in ctx and page==INTP: return M23('Compte Stripe de Mobile Express · Vincennes (en erreur)')
            if 'Créteil' in ctx and page==INTP: return M23('Compte Stripe de Mobile Express · Créteil · Soleil (coupé)')
            if 'Montreuil' in ctx and page==INTP: return L(N12)
            if 'Compte Stripe de la société' in ctx and page==INTP: return L(S8B)
    if page in(S8B,S8FC,N12):
        if lab=='Couper le compte': return L(S8FC) if page!=N12 else M23('Fenêtre « Couper le compte » d’un établissement')
        if lab=='Connecter un autre compte': return M23('Fenêtre « Connecter le compte Stripe d’un établissement »')
        if lab=='Ouvrir':
            if 'Montreuil' in ctx: return L(N12)
            if 'Vincennes' in ctx: return M23('Compte Stripe de Mobile Express · Vincennes (en erreur)')
            if 'Créteil' in ctx: return M23('Compte Stripe de Mobile Express · Créteil · Soleil (coupé)')
    if page==S8FC:
        if lab in('Annuler','Fermer'): return L(S8B)
        if lab=='Couper': return L(S8N)
    if page in(S8N,S8FB,S8FD) or page in('N23.11-compte-stripe-refuse','N23.11-connexion-n-a-pas-abouti'):
        if lab=='Connecter votre compte Stripe' and page!=S8FB and page!=S8FD: return L(S8FB)
        if lab=='Connecter votre compte Stripe': return LOC
    if page==S8FB:
        if lab in('Annuler','Fermer'): return L(S8N)
        if lab=='Continuer vers Stripe': return L(S8FD)
    if page==S8FD:
        if lab in('Annuler','Fermer'): return L(S8N)
        if lab=='Confirmer': return L(N11C)
    if page in(N11C,'N23.11-confirmer-le-compte-stripe-nom-different'):
        if lab=='Confirmer': return L(S8B)
        if lab=='Ce n’est pas le bon compte': return L(S8N)
    # --- pages publiques
    if page==PAY:
        if lab=='Accepter': return L('N23.3-page-publique-traceurs-acceptes')
        if lab=='Refuser': return L('N23.3-page-publique-traceurs-refuses')
        if lab=='En savoir plus sur ces traceurs': return M23('Explication des traceurs de Stripe')
        if lab.startswith('Payer'): return L(PREST)
    if page.startswith('N23.3-page-publique-traceurs') and lab.startswith('Payer'): return L(PREST)
    if page==PREST and lab.startswith('Payer'): return L('N23.4-retour-reussi')
    # --- e-mails
    if page.startswith('EM23.1') and lab=='Ouvrir la facture': return L(FCONT)
    if page.startswith('EM23.') and lab in('Reconnecter','Ouvrir « Intégrations »'): return L(INTP)
    # --- N23.1 : ouvrir intégrations
    if lab=='Ouvrir Intégrations' : return L(INTP)
    # --- cabinet
    if page.startswith('R23'):
        if c0=='lien-discret' : return HORS
        if c0=='filtre' or c0=='':
            if lab=='Banque': return L(R2A) if page in(R1E,'R23.1-ventes-et-achats-clotures-paiement-en-ligne') else LOC
            if lab=='Ventes et achats': return L(R1E) if page.startswith('R23.2') else LOC
            if lab in('Synthèse','Fiche','Pièces','Charges','Écritures','Comptes','TVA','Contrôles','Paie et DSN','Conseil et IS','Mission','Échanges'): return HORS
        if page==R2A:
            if lab=='Valider' and 'VERS-5N8M' in ctx: return L(R2F)
        if page==R2F and lab=='Contre-passer l’affectation': return L(R2A)
        return MO('écran du dossier du cabinet')
    return MO('écran d’une autre partie')

# ---------------------------------------------------------------- application
TAGRE=re.compile(r'<(/?)(button|a)\b([^>]*)>',re.S)
STRIP=re.compile(r'<style.*?</style>|<script.*?</script>|<svg.*?</svg>|<[^>]+>',re.S)
def vis(seg): return ' '.join(html.unescape(STRIP.sub(' ',seg)).split())
def scan(s):
    """éléments outermost : liste de dict(start,end,open_end,close_start,tag,attrs,label,ctx)"""
    els=[];depth=0;cur=None;last=0
    for m in TAGRE.finditer(s):
        closing=m.group(1)=='/'
        if not closing:
            if depth==0:
                attrs=dict((k,html.unescape(v if v is not None else '')) for k,_,v in re.findall(r'([\w:-]+)(\s*=\s*(?:"([^"]*)"|\'([^\']*)\'))?',m.group(3)) and [(a[0],a[1],a[2] or a[3]) for a in re.findall(r'([\w:-]+)(\s*=\s*(?:"([^"]*)"|\'([^\']*)\'))?',m.group(3))])
                cur={'start':m.start(),'open_end':m.end(),'tag':m.group(2),'attrs':attrs,'ctx':vis(s[last:m.start()])[-600:]}
            depth+=1
        else:
            depth-=1
            if depth==0 and cur is not None:
                cur['close_start']=m.start(); cur['end']=m.end()
                cur['label']=vis(s[cur['open_end']:m.start()])
                if not cur['label']: cur['label']=''
                els.append(cur); cur=None; last=m.end()
    return els

def addclass(starttag,cls):
    m=re.search(r'\bclass="([^"]*)"',starttag)
    if m: return starttag[:m.start()]+'class="'+m.group(1)+' '+cls+'"'+starttag[m.end():]
    return starttag.replace('>',' class="'+cls+'">',1) if not starttag.endswith('/>') else starttag
def setattr_(starttag,name,val):
    v=html.escape(val,quote=True)
    m=re.search(r'\s'+name+r'="[^"]*"',starttag)
    if m: return starttag[:m.start()]+' '+name+'="'+v+'"'+starttag[m.end():]
    return starttag[:-1]+' '+name+'="'+v+'">'
def delattr_(starttag,name): return re.sub(r'\s'+name+r'="[^"]*"','',starttag)

CSS='''<style id="cl-style">
a.cl{display:contents;color:inherit;text-decoration:none}
a.cl>button{cursor:pointer}
.cl-hors{opacity:.45!important;cursor:not-allowed!important}
.cl-manque{outline:1px dashed #b45309!important;outline-offset:2px!important}
details.cl-notes{margin:0;padding:4px 12px;font:12px/1.4 system-ui,sans-serif;background:#f4f4f5;color:#3f3f46;border-bottom:1px dashed #a1a1aa}
details.cl-notes summary{cursor:pointer}
.cl-etiquette{position:fixed;right:8px;bottom:8px;z-index:2147483000;font:11px/1.3 system-ui,sans-serif;background:rgba(24,24,27,.82);color:#fff;padding:4px 8px;border-radius:6px;max-width:70vw}
.cl-etiquette a{color:#fff;text-decoration:underline}
@media (prefers-color-scheme:dark){details.cl-notes{background:#27272a;color:#e4e4e7}}
</style>'''
AUTO={'Fermer','Annuler','Accepter','Refuser','Ouvrir Intégrations','Connecter votre compte Stripe','Continuer vers Stripe','Ce n’est pas le bon compte','Noter le remboursement','Créer un nouveau lien','Reconnecter','Ouvrir « Intégrations »','Ouvrir la facture'}

def build():
    cur=current(); stats=[]; edges={}; missing=[]; hors=[]; info={}
    for name,(path,apart) in cur.items():
        page=name[:-5]
        s=open(path,encoding='utf8').read()
        els=scan(s)
        items=[(e['tag'],e['label'],e['attrs'],e['ctx']) for e in els]
        retired=page in RETIRED
        # notes
        out=[];pos=0
        counts={'L_auto':0,'L_jug':0,'H':0,'M23':0,'MO':0,'X':0,'ret':0}
        edges[page]=[]
        for i,e in enumerate(els):
            if retired:
                counts['ret']+=1; continue
            act=decide(page,items,i,None)
            st=s[e['start']:e['open_end']]; 
            lab=e['label'] or e['attrs'].get('aria-label','')
            cls=(e['attrs'].get('class','') or '').split()
            if act[0]=='X': counts['X']+=1; continue
            if act[0]=='L':
                tgt=act[1]+'.html'
                if act[1]==page: counts['X']+=1; continue
                if e['tag']=='a':
                    new=setattr_(st,'href',tgt)
                    new=delattr_(new,'target')
                    rep=(e['start'],e['open_end'],new)
                    out.append(rep)
                else:
                    out.append((e['start'],e['start'],'<a class="cl" href="'+tgt+'">'))
                    out.append((e['end'],e['end'],'</a>'))
                edges[page].append((lab,tgt))
                auto = lab in AUTO or (cls[:1]==['ni']) or lab=='' or e['attrs'].get('href','#')!='#' or lab.startswith('Payer') or lab in('Compte','Versements','Notifications')
                counts['L_auto' if auto else 'L_jug']+=1
            elif act[0]=='H':
                new=addclass(st,'cl-hors'); new=setattr_(new,'title','Hors de l’essai'); new=setattr_(new,'aria-disabled','true')
                if e['tag']=='a': new=delattr_(new,'href')
                out.append((e['start'],e['open_end'],new)); counts['H']+=1
                hors.append((page,lab,cls[:1]))
            else:
                kind=act[1]; new=addclass(st,'cl-manque'); new=setattr_(new,'title','Écran à dessiner'); new=setattr_(new,'data-cl',kind)
                if e['tag']=='a' and e['attrs'].get('href','#')!='#': new=setattr_(new,'href','#')
                out.append((e['start'],e['open_end'],new)); counts['M23' if kind=='p23' else 'MO']+=1
                missing.append((page,lab or e['attrs'].get('aria-label','?'),kind,act[2]))
        # appliquer de la fin au début
        res=s
        for a,b,t in sorted(out,key=lambda z:(z[0],z[1]),reverse=True):
            res=res[:a]+t+res[b:]
        # notes de dessin
        res=re.sub(r'(<aside\b[^>]*class="annotation"[^>]*>.*?</aside>)',r'<details class="cl-notes"><summary>Notes du dessin</summary>\1</details>',res,count=1,flags=re.S)
        res=res.replace('</head>',CSS+'</head>',1)
        et='<div class="cl-etiquette"><a href="index.html">↩ Index de l’essai</a> · '+page.split('-')[0]+(' · page retirée (lot W7), ne se suit plus' if retired else '')+'</div>'
        res=res.replace('</body>',et+'</body>',1)
        open(OUT+name,'w',encoding='utf8').write(res)
        tm=re.search(r'<title>(.*?)</title>',s,re.S); title=html.unescape(tm.group(1)).strip() if tm else page
        info[page]={'title':title,'apart':apart,'retired':retired,'n':len(els),**counts}
    json.dump({'edges':edges,'missing':missing,'hors':hors,'info':info},open('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/partie-23-moyen-outils/graph.json','w'),ensure_ascii=False,indent=1)
    return info,missing
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True)
    info,missing=build()
    tot={k:sum(v[k] for v in info.values()) for k in('n','L_auto','L_jug','H','M23','MO','X','ret')}
    print(len(info),tot)
