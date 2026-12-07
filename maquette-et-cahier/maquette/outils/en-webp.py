# Convertit les captures PNG en WebP (même taille en pixels) : node outils/ecrans.js … écrit des PNG, ce script les range en .webp.
#   python3 outils/en-webp.py <dossier-png> <dossier-maquette-et-cahier> [qualité=80]
import sys, pathlib
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
src, dst = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
q = int(sys.argv[3]) if len(sys.argv) > 3 else 80
n = tot = 0
for p in sorted(src.rglob('*.png')):
    out = dst / p.relative_to(src).with_suffix('.webp')
    if out.exists() and out.stat().st_mtime >= p.stat().st_mtime:
        n += 1; tot += out.stat().st_size; continue  # déjà converti
    out.parent.mkdir(parents=True, exist_ok=True)
    im = Image.open(p).convert('RGB')
    if im.height > 16383:  # limite du format WebP : on réduit l'image entière, sans rien couper
        im = im.resize((round(im.width * 16383 / im.height), 16383), Image.LANCZOS)
    im.save(out, 'WEBP', quality=q, method=4)
    n += 1; tot += out.stat().st_size
print(n, 'images,', round(tot / 1e6, 1), 'Mo')
