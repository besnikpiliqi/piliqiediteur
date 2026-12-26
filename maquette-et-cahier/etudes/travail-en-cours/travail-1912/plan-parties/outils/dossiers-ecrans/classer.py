"""Range chaque écran dans un dossier (qui le voit), une section et un numéro qui ne change jamais.
Lit lus.tsv, sections.json, titres.json ; tient plan-parties/donnees/dossiers-ecrans.tsv (registre) ; écrit ecartes.tsv."""
import collections,csv,json,os,re
R='/tmp/claude-0/s/776445562285/scratchpad/'; ICI=R+'dossiers-ecrans/'; REG=R+'plan-parties/donnees/dossiers-ecrans.tsv'
DOS={'Espace comptable':'comptable','Administration de la société':'societe','Établissement':'etablissement','Espace de l’éditeur':'editeur','Espace de l’éditeur · lecture seule':'editeur'}
PART={'cabinet':'comptable','acces':'connexion','commun':'connexion','societe':'societe','etablissement':'etablissement','editeur':'editeur','site-public':'site-public'}
P=json.load(open(R+'plan-parties/donnees/parties.json',encoding='utf-8'))['parties']
NOMS=json.load(open(ICI+'noms.json',encoding='utf-8'))
S=json.load(open(ICI+'sections.json',encoding='utf-8')); T=json.load(open(ICI+'titres.json',encoding='utf-8'))
ECART={'E21.5-n13-aide-et-contact-exercer-mes-droits':'page du site refaite : SP10','E25.5-aide-et-contact-demande':'page du site refaite : SP10','N13-aide-et-contact-recuperation':'page du site refaite : SP10','E21.6-n10-politique-de-confidentialite-donnees-personnelles':'page du site refaite : N10','N2b-apercu-pdf-version-conditions-generales':'même fenêtre que N24.9-apercu-pdf-conditions-generales-version-03-12-20','N13-aide-et-contact':'page du site refaite : SP10','F21b.2-F15.7-089-administrateur-bande':'même image que F15.7-089-administrateur','F17.12-N13.4-comptabilite-tenue-par-le-cabinet-ecritures':'même image que N13.4-comptabilite-tenue-par-le-cabinet-ecritures','F17.12-F16.16-comptabilite-tenue-dans-piliqi':'même image que F16.16-comptabilite-tenue-dans-piliqi','F17.12-N13.4-comptabilite-tenue-dans-piliqi':'même image que N13.4-comptabilite-tenue-dans-piliqi','images-module-20-F20.5-N9.4-facture-recue-a-traiter-document-lu':'même image que N9.4-facture-recue-a-traiter',
'Q16.1-tenue-hors-de-piliqi-d-un-client-lie':'question ouverte Q16.1',
 'N25.8-annuler-une-cession':'question ouverte Q25.10','N25.8-annuler-une-cession-refus':'question ouverte Q25.10','N25.8-annulation-cession':'question ouverte Q25.10',
 'N18.2-dsn-teletransmise-piliqi-option-question-q18-2':'question ouverte Q18.2','Q18.2-dsn-qui-depose-option-a':'question ouverte Q18.2'}
VIEUX=json.load(open(ICI+'anciennes.json',encoding='utf-8')); PAREIL=json.load(open(ICI+'pareilles.json',encoding='utf-8')) if os.path.isfile(ICI+'pareilles.json') else {}
def dossier(x):
    e=DOS.get(x['espace']); p=PART[x['partie'].split('/')[0]]
    if x['partie']=='commun/aide-du-logiciel': return 'societe' if '-aide-societe' in x['chemin'] else 'etablissement'
    if p=='site-public': return e if e=='societe' else p
    if p=='connexion': return e if e in('comptable','editeur') else p
    return e or p
def propre(t):
    t=re.sub(r'^[A-Z]{1,3}\d+[a-z]?(?:\.\d+[a-z]?)?\s*·\s*','',t); t=re.sub(r'^Partie \d+\s*·\s*','',t); t=re.sub(r'\s*·\s*correction$','',t); t=re.sub(r'\s*\((?:0\d\d|N\d+\.\d+)\)','',t); t=re.sub(r'\s*:\s*accès corrigé','',t); t=re.sub(r'\s*\(Q?[A-Z]*\d+\.\d+\)','',t)
    t=re.sub(r'\s*·\s*PILIQI$','',t); t=re.sub(r'\s*\(v\d\)','',t); t=re.sub(r' : [^ :]*bandeau (cabinet|societe|etablissement (?:metropole|outre mer))','',t)
    for a,b in (('en cours de enregistrées','enregistrées'),(' : societe',' : espace de la société'),(' : etablissement',' : établissement'),(' : cabinet',' : espace du comptable')): t=t.replace(a,b)
    return t[:1].upper()+t[1:]
CODE=re.compile(r'\b[A-Z]{1,3}\d+[a-z]?\.\d+|\.md\b|\bl\. ?\d|\bcahier|\bQ[A-Z]*\d+|maquette|\blot [A-Z]|\bpage d’origine|\b(?:G|W|WC|ED|EF|LG)\d+\b|[a-z]+-[a-z]+-[a-z]+-[a-z]+|désormais|\bjumel|même page que|corrig[ée]+ ici|au lieu d|option [a-d]\b|\bF\d+\b',0)
def phrase(p,t):
    p=re.sub(r'^Écran nouveau \(état « [^»]* »\)\s*:\s*','',p); p=re.sub(r'\s*;\s*état “[^”]*”.*$','',p); p=re.sub(r'\s*\((?:\d{3}|page dessinée[^)]*|état de V\d+)\)','',p); p=re.sub(r'^Fenêtre nouvelle, ouverte','Fenêtre ouverte',p); p=re.sub(r'[“”]',lambda m:'« ' if m.group()=='“' else ' »',p)
    if re.search(r'nouveau de la partie|ne sont plus que|reprend V\d|[Ll]es \d+ autres pages|ne (?:montre|porte|dit|propose|demande)(?:nt)? plus|remplace l’ancien|(?:Écran|Page|Fenêtre) nou',p): return ''
    p=re.sub(r'\s*\((?:[^()]*?(?:\.md|\bl\. ?\d|BOI|CGI|art\.|cahier|décision)[^()]*)\)','',p).strip()
    if re.search(r'^Correction|[Cc]orrig(?:é|ée|és|ées|e) (?:de|du|dans|par|la page|le menu)|REF-\d|\bbande\b|\bcapture|\bW\d+|\bécran d’origine|\bannot',p): return ''
    if not p or p.rstrip('.').lower()==t.rstrip('.').lower() or CODE.search(p): return ''
    p=p[:1].upper()+p[1:]
    return p if p[-1] in '.!?»' else p+'.'
def lire():
    L=[]; hors=[]
    for x in csv.DictReader(open(ICI+'lus.tsv',encoding='utf-8'),delimiter='\t'):
        n=os.path.basename(x['chemin'])[:-5]
        if n in ECART: hors.append((x['chemin'],x['titre'],ECART[n])); continue
        if x['chemin'] in VIEUX: hors.append((x['chemin'],x['titre'],'version à jour : '+VIEUX[x['chemin']])); continue
        if x['chemin'] in PAREIL: hors.append((x['chemin'],x['titre'],'même image que '+PAREIL[x['chemin']])); continue
        d=dossier(x); s=S[d]['ou'].get(x['partie'],x['partie'])
        t=T.get(n) or propre(x['titre']); L.append(dict(dossier=d,section=s,chemin=x['chemin'],code=x['code'],nom=n,titre=t,phrase=phrase(x['phrase'],t),largeur=390 if 'telephone' in n else 1280))
    return L,hors
if __name__=='__main__':
    L,hors=lire()
    for d in S:
        o=S[d]['ordre']; vues={x['section'] for x in L if x['dossier']==d}
        manque=vues-set(o); trop=set(o)-vues
        if manque or trop: print(d,'sections sans ordre',manque,'sans écran',trop)
    m=collections.Counter((x['dossier'],x['section'],x['titre']) for x in L)
    for x in L:
        if m[(x['dossier'],x['section'],x['titre'])]>1:
            e=re.search(r'-(vide|vendeur|refus|suspendu|apres|erreur)(?:-|$)',x['nom']); x['titre']+={'vide':' · vide','vendeur':' · vendeur','refus':' · refus','suspendu':' · suspendu','apres':' · après','erreur':' · erreur'}[e.group(1)] if e else ''
    rang={d:{s:i for i,s in enumerate(S[d]['ordre'])} for d in S}
    deja={r['chemin']:r for r in csv.DictReader(open(REG,encoding='utf-8'),delimiter='\t')} if os.path.isfile(REG) else {}
    pris=collections.defaultdict(int)
    for r in deja.values(): pris[r['dossier']]=max(pris[r['dossier']],int(r['numero']))
    import glob,hashlib,unicodedata
    FEN={e['id']:e['f'] for f in glob.glob('/dev/shm/saisies[01]/faits.json') for e in json.load(open(f))}
    nu=lambda s: re.sub(r'[^a-z0-9 ]','',unicodedata.normalize('NFD',s.lower())).strip()
    ETAT=re.compile(r'refus|vide|introuvable|erreur|echec|apres|sans-|lecture-seule|suspendu|annul|telephone')
    for i,x in enumerate(L): x['i']=i; x['etat']=(bool(FEN.get(hashlib.md5(x['chemin'].encode()).hexdigest()[:12])),bool(ETAT.search(x['nom'])),i)
    grp=collections.defaultdict(list)
    for x in L: grp[(x['dossier'],x['section'],x['code'])].append(x)
    for (d,s,c),l in grp.items():
        l.sort(key=lambda x:(x['etat'][0],x['etat'][1],'propriétaire' not in x['titre'],x['i'])); nom=nu(NOMS.get(d+' '+s) or P[s]['titre']); m=l[0]
        k=(0 if nu(m['titre'])==nom and not m['etat'][0] else 1 if nu(m['titre']).startswith(nom) and not m['etat'][0] else 2 if not m['etat'][0] else 3, 'propriétaire' not in m['titre'], min(x['i'] for x in l))
        for j,x in enumerate(l): x['cle']=(list(S).index(d),rang[d].get(s,999))+k+(c,j)
    L.sort(key=lambda x:x['cle'])
    for x in L:
        v=deja.get(x['chemin'])
        if v and v['dossier']==x['dossier']: x['numero']=int(v['numero'])
        else: pris[x['dossier']]+=1; x['numero']=pris[x['dossier']]
    w=csv.writer(open(REG,'w',encoding='utf-8',newline=''),delimiter='\t',lineterminator='\n'); C=['dossier','numero','section','code','titre','phrase','largeur','chemin']
    w.writerow(C); w.writerows([[x[c] for c in C] for x in L])
    w=csv.writer(open(ICI+'ecartes.tsv','w',encoding='utf-8',newline=''),delimiter='\t',lineterminator='\n'); w.writerow(['chemin','titre','raison']); w.writerows(hors)
    print(collections.Counter(x['dossier'] for x in L),'écartés',len(hors),'sans phrase',sum(not x['phrase'] for x in L))
    c=collections.defaultdict(list)
    for x in L: c[(x['dossier'],x['section'],x['titre'],x['phrase'])].append(x)
    dou=[v for v in c.values() if len(v)>1]; print('à distinguer',sum(map(len,dou)))
    import sys
    if '--doubles' in sys.argv:
        for v in dou:
            print('#',v[0]['dossier'],v[0]['section'].split('/')[-1],'|',v[0]['titre'])
            for x in v: print('  ',x['nom'])
