import re,glob,os
base='/tmp/claude-0/s/776445562285/scratchpad/verif7/etat-complet'
files=sorted(glob.glob(base+'/.claude/rules/*.md'))+[base+'/CLAUDE.md']
pat=re.compile(r"Tenue par (mon|le) cabinet|Tenue dans PILIQI|Tenue hors|[Tt]enue de (chaque|l’|l')|mode de tenue|la tenue|copie de travail|comptabilité (du|d’un|d'un|des) (dossier|cabinet)|[Cc]omptabilité d'un dossier|écritures (du|d’un|d'un|de son) (dossier|cabinet)|FEC (d’un|d'un|du|de son) dossier|plan (du dossier|standard)|dans le dossier la comptabilité|tient dans le dossier|soldes du dossier|soldes_comptes_dossier|propositions? d['’]écriture|[Pp]ropositions? (prêtes|se bâtissent)|se bâtissent les propositions|exercices? (du|d’un|d'un) dossier|comptabilité du client|sa comptabilité|FEC (remis|de l'exercice)|importe (un|le) relevé|relevé importé dans le dossier|dossier importe|mois se fige|Mois figé|établissement de facturation du dossier y déplace|comptabilité est tenue|dont le cabinet tient la comptabilité|cabinet tient la comptabilité|tient(nent)? la comptabilité d'un")
out=[]
for f in files:
    for i,l in enumerate(open(f,encoding='utf-8'),1):
        ms=list(pat.finditer(l))
        if ms:
            out.append((os.path.basename(f),i,len(ms),[l[max(0,m.start()-60):m.end()+80].strip() for m in ms]))
import sys
for f,i,n,ex in out:
    print(f"== {f}:{i} ({n})")
    last=-1
    for e in ex[:4]:
        print('   ·',e)
print(len(out))
