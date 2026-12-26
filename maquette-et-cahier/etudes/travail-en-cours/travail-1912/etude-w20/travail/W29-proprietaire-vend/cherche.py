import os,re,sys,json,unicodedata
B='/tmp/claude-0/s/776445562285/scratchpad'
C=B+'/maquette/maquette-et-cahier/cahier'
P=B+'/plan-parties'
def norm(s):
    s=unicodedata.normalize('NFC',s)
    s=re.sub(r'\\u([0-9a-fA-F]{4})',lambda m:chr(int(m.group(1),16)),s)
    for a,b in (('\u00a0',' '),('\u202f',' '),('\u2011','-'),('\u2019',"'")): s=s.replace(a,b)
    return s
PATS={
 'case':r"proprietaire_vend|proprietaire\.vend|moi[- ]m[êe]me ici|je[-_ ](vends|facture)[-_ ]moi|je vends|je facture|je-vends|ProprietaireSansVente|Proprietaire.?Vend",
 'sansvente':r"propri[ée]taire[^.|;\n]{0,140}(ne vend|ne factur|ne vendent|n'encaisse|n'ouvre (pas )?(de |la )?caisse|sans (la )?vente|sans vendre|ne peut (pas )?(vendre|facturer|encaisser)|ne (se )?vend)|(ne vend(ent)? (que|pas|jamais))[^.|;\n]{0,80}propri[ée]taire|supervise et contr[ôo]le|supervise (et )?sans vendre|sauf (celui|ceux|celles?|la|les|de) [^.\n]{0,50}(vente|vendre)|vente du propri|vend pour son propri|propri[ée]taire (qui|s'il) (ne )?(vend|factur|encaisse)|propri[ée]taire[^.\n]{0,120}(là|lorsqu'|quand|seulement|où)[^.\n]{0,60}(coch|vend|factur|encaiss)|(vend|factur|encaiss)[^.\n]{0,40}(là|établissement)[^.\n]{0,40}où il (a |l'a )?coch|où il (a coché|coche|vend|facture)\b|chacun la cochant|la cochant lui-même",
 'autoris':r"autorisations? de vente|hors (la )?vente|garde_vente|caisse (personnelle )?du propri|propri[ée]taire[^.\n]{0,100}(caisse personnelle|autorisations? de (vente|vendre)|\bfacturer\b)|(caisse personnelle|autorisation « Facturer »)[^.\n]{0,100}propri[ée]taire|vend[^.\n]{0,30}propri[ée]taire|propri[ée]taire[^.\n]{0,60}\bvend(s|ent|re|u|eur)?\b",
}
R={k:re.compile(v,re.I) for k,v in PATS.items()}
def files(root):
    for d,_,fs in os.walk(root):
        for f in sorted(fs): yield os.path.join(d,f)
def scan(path):
    try: t=open(path,encoding='utf-8').read()
    except Exception as e: return []
    out=[]
    for i,l in enumerate(t.split('\n'),1):
        n=norm(l); ks=[k for k,r in R.items() if r.search(n)]
        if ks:
            m=min((r.search(n) for k,r in R.items() if k in ks),key=lambda m:m.start())
            out.append((i,ks,n,m.start(),m.end()))
    return out
