import sys; sys.path.insert(0,"/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W22")
import json,os,re
from btns import btns,reg,EC
W='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/'
TABS=[('Plan standard','16:N16.7-plan-standard-du-cabinet'),('Modèle de la plaquette','16:N16.7-modele-de-la-plaquette'),('Modèles d’écritures','16:N16.7-modeles-d-ecritures'),('Règles d’affectation','16:N16.7-regles-d-affectation'),('Cycles de révision','16:N16.7-cycles-de-revision'),('Lettres de mission','16:N16.7-modeles-de-lettres-de-mission')]
lot=json.load(open(W+'lots/W22.json'))['ecrans']
lotpages={}
for e in lot:
    d=EC+e['dossier']+'/'
    lotpages[e['page_nouvelle']]=e['dossier']
    for f in sorted(os.listdir(d)):
        if f.startswith(e['page_nouvelle']+'-apres') and f.endswith('.html'): lotpages[f[:-5]]=e['dossier']
B=[('images-module-16','N16.7-plan-standard-du-cabinet'),('images-module-16','N16.7-modele-de-la-plaquette'),('images-module-16','N16.7-modele-de-la-plaquette-apres'),('images-module-16','N16.7-fenetre-ajouter-subdivision-plan-standard'),('images-module-16','N16.7-fenetre-ajouter-subdivision-plan-standard-apres'),('images-module-16','N16.7-fenetre-designer-compte-plan-standard'),('images-module-16','N16.7-fenetre-designer-compte-plan-standard-apres'),('images-module-16','R16.4-banque-tenue-par-mon-cabinet'),('images-module-17','R17.2-revision-cycles-et-visas'),('images-module-17','N17.1-cloture-etape-4-revision-visee'),('images-module-17','N17.6-lettre-de-mission-modele-et-rubriques')]
def mod(d): return d.split('-')[-1]
def active_tab(dos,n):
    s=open(EC+dos+'/'+n+'.html',encoding='utf-8').read(); j=s.rfind('</style>'); t=s[j:]
    m=re.search(r'class="filtre filtre--actif">([^<]*)<',t); return m.group(1) if m else None
LISTS={'N16.7-modeles-d-ecritures':('Nouveau modèle','N16.7-fenetre-modele-d-ecriture'),'N16.7-regles-d-affectation':('Nouvelle règle','N16.7-fenetre-regle-d-affectation'),'N16.7-cycles-de-revision':('Nouveau cycle','N16.7-fenetre-cycle-de-revision')}
WIN={'N16.7-fenetre-modele-d-ecriture':'Enregistrer le modèle','N16.7-fenetre-regle-d-affectation':'Enregistrer la règle','N16.7-fenetre-cycle-de-revision':'Enregistrer le cycle','N16.7-fenetre-seuils-de-revision':'Enregistrer les seuils'}
def entries(n):
    out=[]
    # listes
    for L,(nv,wn) in LISTS.items():
        if n==L or n.startswith(L+'-'):
            out.append((nv,'16:'+wn+'-vide'))
            out.append(('Changer','16:'+wn))
            out.append(('Désactiver','affichage' if n.endswith('-apres') else '16:'+L+'-apres'))
            out.append(('Réactiver','affichage' if n==L else '16:'+L))
            out+= [('Monter','affichage'),('Descendre','affichage')]
            if L=='N16.7-cycles-de-revision': out.append(('Changer les seuils','16:N16.7-fenetre-seuils-de-revision'))
    L='N16.7-modeles-de-lettres-de-mission'
    if n==L or n.startswith(L+'-'):
        out+= [('Nouveau modèle','16:N16.7-modele-de-lettre-de-mission-vide'),('Ouvrir','16:N16.7-modele-de-lettre-de-mission'),('Désactiver','affichage' if n.endswith('-apres') else '16:'+L+'-apres'),('Réactiver','affichage' if n==L else '16:'+L)]
    # fenêtres N16.7
    for w,lab in WIN.items():
        if n==w or n.startswith(w+'-'):
            ok=not('refus' in n) and not n.endswith('-apres')
            out.append(('Annuler','depart'))
            if ok: out.append((lab,'16:'+w+'-apres'))
            else: out.append((lab,'affichage'))
            out+= [('Retirer','affichage'),('Ajouter une ligne','affichage'),('Ajouter une diligence','affichage'),('Monter','affichage')]
            if n.endswith('-apres'):
                if w!='N16.7-fenetre-seuils-de-revision': 
                    k={'N16.7-fenetre-modele-d-ecriture':'Nouveau modèle','N16.7-fenetre-regle-d-affectation':'Nouvelle règle','N16.7-fenetre-cycle-de-revision':'Nouveau cycle'}[w]
                    out.append((k,'16:'+w+'-vide'))
                out.append(('Changer',('16:'+w) if False else 'affichage'))
    L='N16.7-modele-de-lettre-de-mission'
    if n==L or n.startswith(L+'-'):
        out+= [('Enregistrer le modèle','16:'+L+'-apres' if not('refus' in n or n.endswith('-apres')) else 'affichage'),('Retirer','affichage'),('Ajouter une tâche','affichage')]
    if n.startswith('N16.11-'):
        out+= [('Annuler','depart'),('Créer le brouillard','16:N16.11-fenetre-ecriture-depuis-un-modele-apres' if n=='N16.11-fenetre-ecriture-depuis-un-modele' else 'affichage'),('Depuis un modèle','16:N16.11-fenetre-ecriture-depuis-un-modele')]
    # règles du dossier
    if n.startswith('N16.12-regles-du-dossier'):
        out+= [('Nouvelle règle','16:N16.12-fenetre-regle-du-dossier'),('Changer','16:N16.12-fenetre-regle-du-dossier'),('Désactiver','affichage'),('Monter','affichage'),('Descendre','affichage')]
    if n.startswith('N16.12-fenetre-regle-du-dossier') or n.startswith('N16.12-banque'):
        ok=n in('N16.12-fenetre-regle-du-dossier',)
        out.append(('Annuler','depart'))
        if n=='N16.12-fenetre-regle-du-dossier-depuis-une-operation': out.append(('Enregistrer la règle','16:N16.12-banque-regle-du-dossier-creee'))
        elif ok: out.append(('Enregistrer la règle','16:N16.12-fenetre-regle-du-dossier-apres'))
        else: out.append(('Enregistrer la règle','affichage'))
        out+= [('Règles de ce dossier','16:N16.12-regles-du-dossier'),('Créer une règle','affichage' if n!='N16.12-banque-regle-du-dossier-creee' else 'affichage'),('Valider','affichage'),('Nouvelle règle','16:N16.12-fenetre-regle-du-dossier'),('Changer','affichage')]
    # feuille
    if n.startswith('N17.13-feuille-maitresse'):
        out+= [('Justifier','17:N17.13-fenetre-justifier-une-ligne'),('Viser au niveau 1','17:N17.13-fenetre-viser-la-feuille' if n.endswith('-prete') else 'affichage'),('Viser au niveau 2','17:N17.13-fenetre-viser-la-feuille-niveau-2'),('Rouvrir','17:N17.13-fenetre-rouvrir-la-feuille')]
        out+= [(x,'affichage') for x in ['Poser une question','Voir la question','Expliquer','Faite','Sans objet','Enregistrer la conclusion','Changer la conclusion','Voir cette version']]
    if n.startswith('N17.13-fenetre-justifier-une-ligne'):
        out+= [('Annuler','depart'),('Enregistrer la justification','17:N17.13-fenetre-justifier-une-ligne-apres' if n in('N17.13-fenetre-justifier-une-ligne','N17.13-fenetre-justifier-une-ligne-remplie') else 'affichage')]
    if n.startswith('N17.13-fenetre-viser-la-feuille'):
        out.append(('Annuler','depart'))
        if n=='N17.13-fenetre-viser-la-feuille': out.append(('Viser au niveau 1','17:N17.13-fenetre-viser-la-feuille-apres'))
        if n=='N17.13-fenetre-viser-la-feuille-niveau-2': out.append(('Viser au niveau 2','17:N17.13-feuille-maitresse-d-un-cycle-visee-niveau-2'))
        if n=='N17.13-fenetre-viser-la-feuille-sans-titulaire': out.append(('Viser aux niveaux 1 et 2','17:N17.13-feuille-maitresse-d-un-cycle-visee-niveau-2'))
    if n.startswith('N17.13-fenetre-rouvrir-la-feuille'):
        out.append(('Annuler','depart'))
        out.append(('Rouvrir la feuille','17:N17.13-fenetre-rouvrir-la-feuille-apres' if n in('N17.13-fenetre-rouvrir-la-feuille','N17.13-fenetre-rouvrir-la-feuille-remplie') else 'affichage'))
    if n.startswith('N17.14-') or n=='N17.15-revision-de-l-exercice-visee-niveau-3':
        out.append(('Annuler','depart'))
        out.append(('Fixer le seuil','17:N17.14-fenetre-seuil-de-signification-apres' if n in('N17.14-fenetre-seuil-de-signification','N17.14-fenetre-seuil-de-signification-sans-reglage','N17.14-fenetre-seuil-de-signification-autre-montant') else 'affichage'))
        out+= [('Ouvrir la feuille','17:N17.13-feuille-maitresse-d-un-cycle'),('Voir la question','affichage'),('Poser la question au client','affichage')]
    if n.startswith('N17.15-fenetre-viser-la-revision-niveau-3'):
        out+= [('Annuler','depart'),('Viser la révision au niveau 3','17:N17.15-fenetre-viser-la-revision-niveau-3-apres' if n=='N17.15-fenetre-viser-la-revision-niveau-3' else 'affichage'),('Viser au niveau 3','affichage'),('Étape précédente','affichage'),('Étape suivante','affichage')]
    if n.startswith('N17.16-'):
        out+= [('Annuler','depart'),('Préparer la lettre','17:N17.16-fenetre-preparer-la-lettre-de-mission-apres' if n in('N17.16-fenetre-preparer-la-lettre-de-mission','N17.16-fenetre-preparer-la-lettre-de-mission-premiere-lettre') else 'affichage'),('Repartir du modèle','affichage'),('Signer pour le cabinet','affichage'),('Enregistrer le brouillon','affichage')]
    if n.startswith('N17.17-'): out.append(('Répondre','affichage'))
    # pages B
    if n=='R16.4-banque-tenue-par-mon-cabinet': out.append(('Règles de ce dossier','16:N16.12-regles-du-dossier-vue-par-ines'))
    if n=='R17.2-revision-cycles-et-visas': out+= [('Ouvrir la feuille','17:N17.13-feuille-maitresse-d-un-cycle'),('Fixer le seuil','17:N17.14-fenetre-seuil-de-signification')]
    if n=='N17.1-cloture-etape-4-revision-visee': out.append(('Viser au niveau 3','17:N17.15-fenetre-viser-la-revision-niveau-3'))
    if n=='N17.6-lettre-de-mission-modele-et-rubriques': out.append(('Repartir du modèle','17:N17.16-fenetre-preparer-la-lettre-de-mission'))
    return out
def build():
    lots=[]; etats=[]; manque=[]
    allp=[(v['dossier'],k) for k,v in reg.items()]+B
    for dos,n in allp:
        b=btns(dos,n); bs=set(b)
        ent=list(entries(n))
        if 'Plan standard' in bs:
            act=active_tab(dos,n)
            ent=[(t,('affichage' if t==act else c)) for t,c in TABS]+ent
        seen=set(); res=[]
        for lab,c in ent:
            if lab in seen or lab not in bs: continue
            seen.add(lab)
            if c=='depart': res.append({'page':n,'libelle':lab,'cible':'depart'})
            else: res.append({'page':n,'libelle':lab,'cible':c})
        # cibles depart : n'existe que pour les pages du lot ; sur une page d'état, remplacée par la page de départ du lot
        (lots if (n in lotpages or (dos,n) in B) else etats).extend(res)
    return lots,etats
if __name__=='__main__':
    lots,etats=build()
    # sur les pages d'état, 'depart' devient la page de départ de leur écran
    dep={}
    for e in lot:
        dep[e['page_nouvelle']]=e['depart']['page']
    def depart_de(n):
        best=None
        for p in sorted(dep,key=len,reverse=True):
            if n==p or n.startswith(p+'-'): return dep[p],p
        for k,v in reg.items(): pass
        return None,None
    fix=[]
    for l in etats:
        if l['cible']=='depart':
            d,p=depart_de(l['page'])
            if not d:
                # état N17.13-feuille-… ou N16.12-… : départ de l'écran dont le nom commence pareil
                cand=[x for x in dep if l['page'].startswith(x.split('-')[0]+'-'+x.split('-')[1])]
                d=dep[cand[0]] if cand else None
            if d:
                mod=('17' if d.startswith(('N17','R17','F17')) else '16')
                l['cible']='%s:%s'%(mod,d)
            else: l['cible']='affichage'
    json.dump(lots,open(W+'lots/W22-liens.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    json.dump(etats,open(W+'lots/W22-liens-etats.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print(len(lots),len(etats))
