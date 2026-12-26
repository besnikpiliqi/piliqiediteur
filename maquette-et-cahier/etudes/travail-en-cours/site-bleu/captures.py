import os,glob,shutil,sys
from multiprocessing import Pool
from PIL import Image
E='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/';C='/dev/shm/cap-site/';V='/dev/shm/retires/site-public-avant/'
def un(f):
    d,n=os.path.basename(f)[:-4].split('@'); a=Image.open(f).convert('RGB'); w,h=a.size; H=15900
    if h<=H: a.save(f'{E}{d}/{n}.webp',quality=70,method=4); r=[n+'.webp']
    else:
        r=[]
        for i in range(-(-h//H)): a.crop((0,i*H,w,min(h,(i+1)*H))).save(f'{E}{d}/{n}-{i+1}.webp',quality=70,method=4); r.append(f'{n}-{i+1}.webp')
    if d=='images-module-2b':
        for x in r:
            if os.path.exists(E+'images-module-1d/images-module-2b-'+x): shutil.copy(E+d+'/'+x,E+'images-module-1d/images-module-2b-'+x)
    return [d+'/'+x for x in r]
if __name__=='__main__':
    os.makedirs(V+'captures',exist_ok=True)
    for f in glob.glob(E+'site-public/SP*.webp'):
        if 'SP12' not in f: shutil.move(f,V+'captures/'+os.path.basename(f))
    with Pool() as p: r=[x for y in p.map(un,glob.glob(C+'*.png')) for x in y]
    print(len(r),round(sum(os.path.getsize(E+x) for x in r)/1e6,1),'Mo')
