import subprocess,os
R='/tmp/claude-0/s/776445562285/scratchpad/maquette'
d='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W29-proprietaire-vend/avant/W29e'
bad=0
for f in sorted(os.listdir(d)):
    p='maquette-et-cahier/en-cours/'+f.replace('__','/')
    a=open(os.path.join(d,f),'rb').read()
    g=subprocess.run(['git','-C',R,'show','9e5a6807:'+p],capture_output=True).stdout
    if a!=g: bad+=1; print('DIFF',p)
print('copies',len(os.listdir(d)),'differentes',bad)
