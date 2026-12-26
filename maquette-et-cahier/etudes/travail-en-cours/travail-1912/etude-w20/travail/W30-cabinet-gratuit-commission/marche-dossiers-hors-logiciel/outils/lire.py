# Lit une page et affiche son texte sur la sortie standard, sans rien enregistrer.
# usage : python3 -I lire.py URL [motif]   (adresses e-mail et telephones masques)
import sys, re, subprocess
from html.parser import HTMLParser

class Texte(HTMLParser):
    def __init__(self):
        super().__init__()
        self.sortie = []
        self.saut = 0
    def handle_starttag(self, balise, attributs):
        if balise in ('script', 'style', 'svg', 'noscript'):
            self.saut += 1
        if balise in ('p', 'div', 'li', 'h1', 'h2', 'h3', 'h4', 'br', 'tr', 'section'):
            self.sortie.append('\n')
        if balise == 'meta':
            d = dict(attributs)
            if d.get('property') == 'article:modified_time':
                self.sortie.append('\n[modifie le ' + (d.get('content') or '') + ']\n')
    def handle_endtag(self, balise):
        if balise in ('script', 'style', 'svg', 'noscript') and self.saut:
            self.saut -= 1
    def handle_data(self, donnee):
        if not self.saut:
            self.sortie.append(donnee)

def lire(url):
    r = subprocess.run(['curl', '-sSL', '-m', '45', '-A', 'Mozilla/5.0 (X11; Linux x86_64)',
                        '-w', '\n@@CODE %{http_code} %{url_effective}', url], capture_output=True)
    brut = r.stdout.decode('utf-8', 'replace')
    corps, _, code = brut.rpartition('\n@@CODE ')
    if url.lower().split('?')[0].endswith('.pdf') or corps.startswith('%PDF'):
        p = subprocess.run(['pdftotext', '-layout', '-', '-'], input=r.stdout.rpartition(b'\n@@CODE ')[0], capture_output=True)
        texte = p.stdout.decode('utf-8', 'replace') or p.stderr.decode('utf-8', 'replace')
        modif = None
    else:
        analyse = Texte()
        analyse.feed(corps)
        texte = ''.join(analyse.sortie)
        m = re.search(r'"dateModified"\s*:\s*"([0-9T:+\-]+)"', corps)
        modif = m.group(1) if m else None
    texte = re.sub(r'[ \t\xa0]+', ' ', texte)
    lignes = []
    for l in texte.split('\n'):
        l = l.strip()
        if l and (not lignes or lignes[-1] != l):
            lignes.append(l)
    texte = '\n'.join(lignes)
    texte = re.sub(r'[\w.+-]+@[\w-]+\.[\w.]+', '[adresse masquee]', texte)
    texte = re.sub(r'\b0[1-9](?:[ .]?\d\d){4}\b', '[tel masque]', texte)
    return code.strip() or r.stderr.decode()[:200], modif, texte

if __name__ == '__main__':
    code, modif, texte = lire(sys.argv[1])
    print('##', code, '| dateModified:', modif, '|', len(texte), 'car.')
    if len(sys.argv) > 2:
        lignes = texte.split('\n')
        montrer = set()
        for i, l in enumerate(lignes):
            if re.search(sys.argv[2], l, re.I):
                montrer.update(range(max(0, i - 2), min(len(lignes), i + 3)))
        print('\n'.join(lignes[i] for i in sorted(montrer))[:9000])
    else:
        print(texte[:9000])
