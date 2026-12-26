import re, os, shutil, html as H
R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
T = R + 'etude-w20/travail/W24d/'
TH = '\u202f'
P17 = ['R17.1-tva-preparee','R17.1-tva-collaboratrice-prepare-sans-valider','R17.1-tva-envoyee-pour-accord','R17.1-tva-relance-envoyee','R17.1-tva-accord-donne','R17.1-tva-teletransmise','R17.1-tva-rejetee','R17.1-tva-rejetee-apres-l-echeance','R17.1-tva-remplace-un-depot','R17.1-tva-rectificative-a-la-baisse','R17.1-tva-rectificative-apres-la-date-limite','R17.1-tva-sans-chef-de-mission','R17.1-tva-sans-signataire','R17.1-tva-lettre-de-mission-non-signee']
COPIE = ('images-module-26b','F14.11a-R17.1-tva-preparee','images-module-17','R17.1-tva-preparee')
ASIDE = re.compile(r'<aside class="annotation"[^>]*>.*?</aside>', re.S)

def sub(s, old, new, n=1):
    c = s.count(old)
    assert c == n, 'attendu %d occurrence(s), trouvé %d : %r' % (n, c, old[:90])
    return s.replace(old, new)

def court(s):
    return re.sub(r'data:[^"\')]{200,}', 'DATA', s)

def lire(dos, nom, avant=True):
    p = (T + 'avant/' if avant else EC) + dos + '/' + nom + '.html'
    return open(p, encoding='utf-8').read()

def fin_tete(s):
    i = s.index('<p class="roles-ici13">')
    return s.index('</p>', i) + 4
