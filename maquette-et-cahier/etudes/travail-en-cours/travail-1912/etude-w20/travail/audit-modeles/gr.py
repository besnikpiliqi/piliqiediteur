import json,re,glob,os
P={}
for f in glob.glob('pages-?.json'): P.update(json.load(open(f)))
GR=[
 ('accueil-c-209',r'(?:__|-)R13\.(1|2)-accueil'),
 ('accueil-portefeuille-110',None),
 ('collaborateurs-210',r'(?:__|-)R13\.4-(membres|nouveau-membre)'),
 ('equipe-droits-219',r'(?:__|-)R13\.4-(equipes|designer)'),
 ('verification-211',r'VC7'),
 ('identite-212',r'(?:__|-)R13\.5'),
 ('clients-213',r'(?:__|-)R13\.3-(dossiers|inviter|nouveau|mettre)'),
 ('telecharger-214',r'(?:__|-)R14\.4'),
 ('journal-audit-215',r'(?:__|-)R13\.6'),
 ('a-traiter-216',r'(?:__|-)R15\.2'),
 ('echeancier-217',r'(?:__|-)R17\.5'),
 ('messagerie-218',r'(?:__|-)R15\.3'),
 ('journal-dossiers-221',r'(?:__|-)R16\.7'),
 ('juridique-229',r'(?:__|-)R18\.4'),
 ('dos-synthese',r'(?:__|-)R16\.1'),
 ('dos-fiche',r'(?:__|-)(?:R16\.2|R13\.3-dossier-)'),
 ('dos-pieces',r'(?:__|-)R16\.3'),
 ('dos-banque',r'(?:__|-)(R16\.4|N13\.4-comptabilite-tenue-par-le-cabinet-banque)'),
 ('dos-ecritures',r'(?:__|-)(R16\.5|N13\.4-comptabilite-tenue-par-le-cabinet-ecritures)'),
 ('dos-comptes',r'(?:__|-)(R16\.6|N13\.4-comptabilite-tenue-par-le-cabinet-comptes)'),
 ('dos-tva',r'(?:__|-)R17\.1'),
 ('dos-controles',r'(?:__|-)(R17\.2|N13\.4-comptabilite-tenue-par-le-cabinet-controles)'),
 ('dos-declaration-2035',r'(?:__|-)R17\.3'),
 ('dos-mission',r'(?:__|-)R17\.4'),
 ('dos-echanges',r'(?:__|-)R15\.1|F16\.10-echanges'),
 ('dos-conseil',r'(?:__|-)R18\.1'),
 ('dos-paie',r'(?:__|-)R18\.2|R18\.2-paie'),
 ('dos-juridique',r'(?:__|-)R18\.3'),
 ('dos-charges',r'(?:__|-)R14\.2'),
]
if __name__=='__main__':
    used=set()
    for g,rx in GR:
        if not rx: continue
        ks=sorted(k for k in P if re.search(rx,k)); used|=set(ks)
        print(g,len(ks))
    print('SANS', [k for k in sorted(P) if k not in used])
