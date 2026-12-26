"""Version 27 : porte les décisions de la version 26 (v27/avant) sur les pages changées, par zone et libellé. Puis relier.py --ecrit."""
import json,os,sys,difflib
A='/dev/shm/v27-avant/'; B='/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/'
REMPL={'06:N6.11-ecran-page-retiree-sp16-aide-enregistrer-paiemen':'26:N26.23-aide-etablissement-reponse-date-d-un-paiement'}
NOMS={'Retour d’un ticket':'Retrouver un ticket'}
J=lambda f:json.load(open(f,encoding='utf-8'))
s=lambda e:(e['zone'],NOMS.get(str(e['libelle']).strip(),e['libelle']))
porte=perdu=0; partie={}
for nn in sorted(os.listdir(A)):
    if not os.path.isdir(A+nn): continue
    a={p['page']:p for p in J(A+nn+'/inventaire.json')['pages']}; b={p['page']:p for p in J(B+nn+'/inventaire.json')['pages']}
    d=J(A+nn+'/decisions.json'); el=[]
    cartes={}
    for x in d.get('elements',[]):
        p=x['page']
        if p not in b: perdu+=1; partie[nn+':'+p]=partie.get(nn+':'+p,0)+1; continue
        if p not in cartes:
            u,v=a[p]['elements'],b[p]['elements']
            m={}
            for t,i1,i2,j1,j2 in difflib.SequenceMatcher(None,[s(e) for e in u],[s(e) for e in v],autojunk=False).get_opcodes():
                if t=='equal':
                    for k in range(i2-i1): m[u[i1+k]['i']]=v[j1+k]['i']
            cartes[p]=m
        i=cartes[p].get(x['index'])
        if i is None: perdu+=1; print('perdu',nn,p,x['index'],x.get('libelle'),x['decision'],x.get('cible') or x.get('cible_hors') or ''); continue
        y=dict(x); y['index']=i
        if y.get('libelle') in NOMS or b[p]['elements'][i]['libelle'] in NOMS.values():
            y['libelle']=b[p]['elements'][i]['libelle']
            if y.get('cible_hors') or y.get('cible'): y.pop('cible',None); y.pop('cible_hors',None); y.update({'decision':'page','cible':'N6.2-retrouver-un-ticket'} if nn=='06' else {'decision':'hors','cible_hors':'06:N6.2-retrouver-un-ticket'})
        porte+=i!=x['index']; el.append(y)
    d['elements']=el
    # règles par libellé : le bouton renommé garde la sienne, celle d'un bouton parti s'efface
    vus={e.get('cle') for p in b.values() for e in p['elements']}; ancien={e.get('cle') for p in a.values() for e in p['elements']}; rg=[]
    for r in d.get('regles',[]):
        k=r.get('cle')
        if k=='contenu|retour d’un ticket|go': r=dict(r,cle='contenu|retrouver un ticket|go'); r.update({'decision':'page','cible':'N6.2-retrouver-un-ticket'} if nn=='06' else {'decision':'hors','cible_hors':'06:N6.2-retrouver-un-ticket'}); r['raison']='« Retrouver un ticket » : la fenêtre de recherche (N6.2)'; k=r['cle']
        if k and k not in vus and k in ancien: print('règle retirée',nn,k); continue
        rg.append(r)
    if 'regles' in d: d['regles']=rg
    n=0
    for x in el+d.get('regles',[]):
        c=x.get('cible_hors') or (f"{nn}:{x['cible']}" if x.get('cible') else None)
        if c in REMPL:
            n+=1; t=REMPL[c]; x.pop('cible',None); x.pop('cible_hors',None)
            if t.split(':')[0]==nn: x.update(decision='page',cible=t.split(':')[1])
            else: x.update(decision='hors',cible_hors=t)
    if n: print('cible remplacée',nn,n)
    if d.get('commencer') and d['commencer'] not in b: print('COMMENCER',nn,d['commencer'])
    json.dump(d,open(B+nn+'/decisions.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('portés',porte,'perdus',perdu)
print('pages parties',partie)
