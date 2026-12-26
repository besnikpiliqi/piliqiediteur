import os, json, sys
base='/tmp/claude-0/s/776445562285/scratchpad/bases-revue'
ids=[l.strip() for l in open(base+'/2012d/ids.txt') if l.strip()]
errs={'Mrtd':None}
err_pages={'MrtdZxd5VufoxgSTAMd2iA','2mEiEx8HXawQ97bqWtxRy5','TUzwGPiXSom8KqpvVTV6ye','QB4Ew4Rron4w9cC8zYrnvQ','XF2fJ21VGsN3y8ruGosRK3'}
msg='erreur : the version of this artifact served to this session does not declare the database capability'
cols=['reponses','questions','remarques','ecrans']
old={}
for l in open(base+'/2012c/progress.tsv'):
    p=l.rstrip('\n').split('\t'); old[(p[0],p[1])]=p[2]
CUT='2026-12-20T21:45:00'
out=[]; nouv=[]; summary=[]
for i in ids:
    for c in cols:
        d=f'{base}/2012d/{i}/{c}'
        if i in err_pages:
            out.append(f'{i}\t{c}\t{msg}'); 
            if old.get((i,c))!=msg: summary.append((i,c,'-','ETAT: ancien='+str(old.get((i,c)))+' nouveau=erreur'))
            continue
        files=sorted(os.listdir(d)) if os.path.isdir(d) else []
        n=len(files)
        out.append(f'{i}\t{c}\t{n}')
        oc=old.get((i,c))
        if oc!=str(n): summary.append((i,c,'-',f'COUNT ancien={oc} nouveau={n}'))
        for f in files:
            doc=json.load(open(f'{d}/{f}'))
            did=f[:-5]
            oldf=f'{base}/2012c/{i}/{c}/{f}'
            reasons=[]
            if os.path.exists(oldf):
                o=json.load(open(oldf))
                if o!=doc: reasons.append('contenu différent de 2012c')
            le=doc.get('le') if isinstance(doc,dict) else None
            if le and le>CUT: reasons.append('écrit après 21h45 le '+le)
            if reasons:
                nouv.append((i,c,did,reasons,doc))
        # missing old copies
        od=f'{base}/2012c/{i}/{c}'
        if os.path.isdir(od):
            for f in os.listdir(od):
                if f not in files: nouv.append((i,c,f[:-5],['supprimé depuis 2012c'],None))
open(base+'/2012d/progress.tsv','w').write('\n'.join(out)+'\n')
print(len(out),'lignes')
for s in summary: print(s)
print('--- docs flagged:',len(nouv))
for i,c,did,r,doc in nouv: print(i,c,did,r,json.dumps(doc,ensure_ascii=False))
