# lit un ZIP (données non fiables) : liste les fichiers, le sommaire, et le texte de chaque PDF via pdftotext
import sys, zipfile, subprocess, json, os, tempfile
z = zipfile.ZipFile(sys.argv[1])
out = {'fichiers': [], 'sommaire': '', 'textes': {}, 'testzip': z.testzip()}
with tempfile.TemporaryDirectory() as d:
    for i in z.infolist():
        out['fichiers'].append(i.filename)
        b = z.read(i.filename)
        if i.filename == 'sommaire.csv':
            out['sommaire'] = b.decode('utf-8')
        elif i.filename.endswith('.pdf'):
            p = os.path.join(d, 'x.pdf'); open(p, 'wb').write(b)
            r = subprocess.run(['pdftotext', '-layout', p, '-'], capture_output=True, text=True)
            out['textes'][i.filename] = {'texte': r.stdout, 'err': r.stderr[:300], 'pages': b.count(b'/Type /Page ') + b.count(b'/Type/Page ')}
print(json.dumps(out, ensure_ascii=False))
