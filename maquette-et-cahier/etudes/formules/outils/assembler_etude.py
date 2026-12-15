"""Assemble etude-formules.md depuis etude-source.md et les fichiers produits par les autres scripts.
Usage : python3 -I assembler_etude.py etude-source.md tableau-logiciels.md exemples.txt classement.md classement-propositions.md ../etude-formules.md"""
import sys
src, tab, ex, cl, prop, out = sys.argv[1:7]
t = open(src, encoding='utf-8').read()
exemples = "```\n" + open(ex, encoding='utf-8').read().rstrip() + "\n```"
for marque, contenu in (('{{TABLEAU_LOGICIELS}}', open(tab, encoding='utf-8').read().rstrip()),
                        ('{{EXEMPLES}}', exemples),
                        ('{{CLASSEMENT}}', open(cl, encoding='utf-8').read().rstrip()),
                        ('{{PROPOSITIONS}}', open(prop, encoding='utf-8').read().rstrip())):
    if t.count(marque) != 1:
        sys.exit('ERREUR : marque ' + marque + ' absente ou en double')
    t = t.replace(marque, contenu)
open(out, 'w', encoding='utf-8').write(t)
print('écrit', out, len(t), 'caractères')
