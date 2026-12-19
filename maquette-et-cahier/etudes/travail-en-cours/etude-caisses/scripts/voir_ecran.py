import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import html as H
import cibles as C
def ecran(rel):
    t = open(C.EC + rel, encoding='utf-8', errors='replace').read()
    t = re.sub(r'<aside\b[^>]*\bclass="[^"]*annotation[^"]*"[^>]*>.*?</aside>', ' ', t, flags=re.S)
    t = re.sub(r'<(script|style|svg|title)\b.*?</\1>', ' ', t, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    t = H.unescape(t).replace('\u202f', ' ').replace('\u00a0', ' ').replace('·', ' ')
    return re.sub(r'\s+', ' ', t).strip()
if __name__ == "__main__":
  for a in sys.argv[1:]:
    s = ecran(a)
    i = s.find('Toutes les dates')
    print('=====', a); print(s[max(0,i-900):i+3000] if i>=0 else s[:3500]); print()
