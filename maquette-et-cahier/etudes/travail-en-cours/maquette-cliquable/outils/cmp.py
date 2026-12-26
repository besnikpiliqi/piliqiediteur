import sys,os,glob
from PIL import Image, ImageChops
import numpy as np
SH='/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/outils/shots/'
bad=0;tot=0
for o in sorted(glob.glob(SH+'*__orig.png')):
    nw=o.replace('__orig.png','__new.png')
    if not os.path.exists(nw): continue
    a=Image.open(o).convert('RGB'); b=Image.open(nw).convert('RGB')
    tot+=1
    if a.size!=b.size:
        bad+=1; print('TAILLE',os.path.basename(o),a.size,b.size); continue
    d=np.asarray(ImageChops.difference(a,b)).sum(axis=2)
    n=int((d>0).sum())
    if n:
        bad+=1
        ys,xs=np.nonzero(d)
        print('DIFF',os.path.basename(o).replace('__orig.png',''),n,'px  bbox',xs.min(),ys.min(),xs.max(),ys.max())
print('comparés',tot,'différents',bad)
