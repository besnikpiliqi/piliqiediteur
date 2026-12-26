import sys, glob, os, json
from PIL import Image
R = '/tmp/claude-0/s/776445562285/scratchpad/dessin-1d/ECH-WBc'
dst = sys.argv[1]
for p in sorted(glob.glob(R + '/png/*.png')):
    o = os.path.join(dst, os.path.basename(p)[:-4] + '.webp')
    im = Image.open(p).convert('RGB')
    if im.size[1] > 16383:
        print('TROP HAUTE', os.path.basename(p), im.size)
        continue
    im.save(o, 'WEBP', lossless=True, quality=100, method=4)
    del im
    os.remove(p)
new = json.load(open(R + '/png/rapport.json'))
try:
    old = json.load(open(R + '/rapport-cumule.json'))
except Exception:
    old = {}
old.update(new)
json.dump(old, open(R + '/rapport-cumule.json', 'w'), ensure_ascii=False, indent=1)
print('ok', {k: v for k, v in new.items() if v})
