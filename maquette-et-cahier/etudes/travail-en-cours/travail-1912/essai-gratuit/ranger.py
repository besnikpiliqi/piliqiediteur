"""Range les écrans acceptés de l'essai gratuit dans la maquette et ajoute « Premier mois payé » au suivi du courrier."""
import os,re,shutil,glob,sys
R='/tmp/claude-0/s/776445562285/scratchpad/'; E=R+'maquette/maquette-et-cahier/en-cours/'; P=R+'essai-gratuit/pages/'
A={'images-module-2-L3-lien-confirmation':'images-module-2/L3-lien-confirmation','images-module-2b-EM02-accuse-de-reception':'images-module-2b/EM02-accuse-de-reception',
 'images-module-24-N24.11-premieres-etapes-essai':'images-module-24/N24.11-premieres-etapes-votre-formule','images-module-24-N24.11-premieres-etapes-micro-entrepreneur':'images-module-24/N24.11-premieres-etapes-micro-entrepreneur'}
def nom(s):
    # le texte seul : jamais les styles, les scripts ni les polices
    b=re.split(r'(<style\b.*?</style>|<script\b.*?</script>)',s,flags=re.S)
    t=lambda x:re.sub(r'>[^<]+',lambda m:re.sub(r'\bPQU\b','CAV',m[0].replace('Le Petit Quai','Cave du Quai').replace('le Petit Quai','Cave du Quai')),x)
    return ''.join(x if i%2 else t(x) for i,x in enumerate(b))
cap=[]
for f in sorted(glob.glob(P+'*.html')):
    n=os.path.basename(f)[:-5]; s=nom(open(f,encoding='utf-8').read())
    s=s.replace('ouvre la démonstration publique','ouvre la démonstration de son type, après la connexion')
    if 'publique' in re.sub(r'<style.*?</style>','',s,flags=re.S) and 'démonstration publique' in s: sys.exit(n)
    c=A.get(n,'images-module-1d/'+n)+'.html'; open(E+c,'w',encoding='utf-8').write(s); cap.append(c)
c='images-module-1d/images-module-24-E24.1-verification-validee-abonnement-administrateur.html'; s=open(E+c,encoding='utf-8').read(); open(E+c,'w',encoding='utf-8').write(nom(s)); cap.append(c)
V=R+'retires/L3-lien-adresse-introuvable/'; os.makedirs(V,exist_ok=True)
for f in glob.glob(E+'images-module-2b/L3-lien-adresse-introuvable*'): shutil.move(f,V)
ICO='<svg class="i" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2.25 8.25h19.5M2.25 9h19.5m-16.5 5.25h6m-6 2.25h3m-3.75 3h15a2.25 2.25 0 0 0 2.25-2.25V6.75A2.25 2.25 0 0 0 19.5 4.5h-15a2.25 2.25 0 0 0-2.25 2.25v10.5A2.25 2.25 0 0 0 4.5 19.5Z"/></svg>'
def etape(date): return f'<li class="chronologie__point chronologie__point--fait"><span class="chronologie__rond">{ICO}</span><span class="chronologie__texte"><span class="chronologie__nom">Premier mois payé</span><span class="chronologie__date">{date}</span></span></li>'
rows=[l.rstrip('\n').split('\t') for l in open(R+'plan-parties/donnees/dossiers-ecrans.tsv',encoding='utf-8')][1:]
for r in rows:
    if not (r[0]=='societe' and r[2]=='societe/verification') or not os.path.exists(E+r[7]): continue
    s=open(E+r[7],encoding='utf-8').read()
    if 'class="chronologie"' not in s or 'Invitation de' in s or 'Premier mois payé' in s: continue
    L=re.findall(r'<li class="chronologie__point.*?</li>',s,re.S); T=[re.sub(r'<[^>]+>','|',re.sub(r'<svg.*?</svg>','',x,flags=re.S)) for x in L]
    valide='Validée le' in s; admin='administrateur' in r[7]
    fin='' if valide else ' · il commence à la saisie du code'
    i=next((k for k,t in enumerate(T) if 'Inscription confirmée' in t),None)
    if i is not None:
        d=re.search(r'\d\d/\d\d/\d{4}',T[i])[0]; s=s.replace(L[i],L[i]+etape(d+fin),1)
    else:
        i=0; d='30/10/2027'; assert 'courrier envoyé' in T[0],(r[7],T[0]); s=s.replace(L[0],etape(d+fin)+L[0],1)
    open(E+r[7],'w',encoding='utf-8').write(s); cap.append(r[7]); print(r[1],r[7].split('/')[-1],d,'|'.join(x.strip('|') for x in T)[:120])
os.makedirs('/dev/shm/ed',exist_ok=True); open('/dev/shm/ed/captures.txt','w').write('\n'.join(dict.fromkeys(cap))+'\n'); open(R+'essai-gratuit/captures.txt','w').write('\n'.join(dict.fromkeys(cap))+'\n'); print(len(cap),'pages à prendre en image')
