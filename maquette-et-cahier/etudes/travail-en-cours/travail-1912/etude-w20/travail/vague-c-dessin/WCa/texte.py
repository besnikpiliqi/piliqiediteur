# texte.py <page relative à en-cours> <motif> : texte visible au commit 406e1970 autour du motif
import subprocess,re,html,sys
x=subprocess.run(['git','show','406e1970:maquette-et-cahier/en-cours/'+sys.argv[1]],capture_output=True,check=True).stdout.decode()
s=' '.join(html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<(svg|style|script|nav)\b.*?</\1>','',x,flags=re.S))).split())
n=0
for m in re.finditer(sys.argv[2],s):
    print('…',s[max(0,m.start()-int(sys.argv[3])):m.end()+int(sys.argv[4])]); n+=1
    if n>5: break
