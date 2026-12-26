"""Lit un article dans une copie locale d'un code consolidé (base LEGI de Légifrance, exports XML).
Usage : python3 -I article.py <code> <num> [<num>...]   code : civ, com, conso, cgi, ann2, cibs, cmf"""
import html as H
import re
import sys
R = '/tmp/claude-0/s/776445562285/scratchpad/'
CODES = {'civ': R + 'etude-p7/dl/civil.xml', 'com': R + 'p15-sources/ccom.xml', 'conso': R + 'etude-p7/dl/conso.xml',
         'cgi': R + 'etude-p9/dl-cgi/cgi.xml', 'ann2': R + 'etude-p9/dl-ann2/ann2.xml', 'cibs': R + 'etude-p9/dl-cibs/cibs.xml',
         'cmf': R + 'sources-cmf/cmf.xml'}
code = sys.argv[1]
t = open(CODES[code], encoding='utf-8').read()
tete = re.search(r'<code [^>]*>', t).group(0)
print(tete)
for num in sys.argv[2:]:
    for m in re.finditer(r'<article ([^>]*?)num="%s"([^>]*)>(.*?)</article>' % re.escape(num), t, re.S):
        attrs = m.group(1) + m.group(2)
        etat = re.search(r'etat="([^"]*)"', attrs).group(1)
        if etat != 'VIGUEUR':
            continue
        corps = re.sub(r'<br\s*/>', '\n', m.group(3))
        corps = re.sub(r'<[^>]+>', '', corps)
        corps = re.sub(r'[ \t]+', ' ', H.unescape(corps))
        corps = re.sub(r'\n\s*\n+', '\n', corps).strip()
        print('===== %s art. %s  [%s ; %s ; %s]' % (code, num, re.search(r'id="([^"]*)"', attrs).group(1),
              (re.search(r'modTitle="([^"]*)"', attrs) or [None, ''])[1], (re.search(r'date="([^"]*)"', attrs) or [None, ''])[1]))
        print(corps)
