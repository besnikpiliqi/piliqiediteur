# Capture les pages WCg (et variantes) dont les images manquent ou sont plus anciennes que la page, 12 noms au plus par série
import csv, os, shutil, subprocess, sys

SC = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = SC + 'maquette/maquette-et-cahier/en-cours/'
pages = []
for r in csv.DictReader(open(SC + 'etude-w20/travail/ecrans-vagues/vague-c-table.tsv', encoding='utf8'), delimiter='\t'):
    if r['lot'] == 'WCg' and r['sorte'] == 'corriger':
        pages += [r['page_vivante']] + r['variantes_a_corriger'].split()


def perimee(p):
    t = os.path.getmtime(EC + p)
    imgs = [EC + p[:-5] + '-%s-%s.webp' % (c, l) for c in ('clair', 'sombre') for l in (1280, 390)]
    return any(not os.path.exists(i) or os.path.getmtime(i) < t for i in imgs)


par_dossier = {}
for p in pages:
    if perimee(p) or '--tout' in sys.argv:
        d, n = p.split('/')
        par_dossier.setdefault(d, []).append(n[:-5])
for d, noms in par_dossier.items():
    for i in range(0, len(noms), 12):
        if shutil.disk_usage('/tmp').free < 1536 * 1024 * 1024:
            sys.exit('ARRÊT : moins de 1,5 Go libre')
        print(d, noms[i:i + 12], flush=True)
        r = subprocess.run(['bash', SC + 'dessin-1d/outils/cap-lot.sh', 'ECH-WCg', d] + noms[i:i + 12], cwd=EC)
        if r.returncode:
            sys.exit(r.returncode)
print('restent périmées :', [p for p in pages if perimee(p)])
