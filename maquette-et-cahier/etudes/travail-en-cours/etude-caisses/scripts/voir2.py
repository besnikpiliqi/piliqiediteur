import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from voir_ecran import ecran
deb, fin = sys.argv[1], sys.argv[2]
for a in sys.argv[3:]:
    s = ecran(a)
    i = s.find(deb); j = s.find(fin, i if i >= 0 else 0)
    print('=====', a.split('/')[-1]); print(s[i if i>=0 else 0:(j+len(fin)) if j>=0 else i+2500]); print()
