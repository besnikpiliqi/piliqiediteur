import re,sys,html,csv
M='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/'
H='/tmp/claude-0/s/776445562285/scratchpad/historique/parties'
E=[e['chemin'] for e in csv.DictReader(open(H+'/ecrans-par-partie.tsv'),delimiter='\t')]
n=int(sys.argv[1])
for pat in sys.argv[2:]:
  for ch in E:
    if pat in ch:
      t=open(M+ch,encoding='utf-8').read()
      t2=re.sub(r'<style.*?</style>','',t,flags=re.S)
      t2=re.sub(r'<script.*?</script>','',t2,flags=re.S)
      t2=re.sub(r'<svg.*?</svg>','',t2,flags=re.S)
      txt=html.unescape(re.sub(r'<[^>]+>',' | ',t2))
      txt=re.sub(r'(\s*\|\s*)+',' | ',txt)
      print('=====',ch); print(txt[:n]); print()
