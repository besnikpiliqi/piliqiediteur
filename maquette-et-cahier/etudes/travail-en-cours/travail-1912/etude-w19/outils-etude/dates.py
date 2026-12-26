"""Dates visibles à l'écran (hors bande) : dates.py page.html [motif]."""
import sys, re
t = open(sys.argv[1], encoding='utf-8').read()
t = re.sub(r'<aside\b[^>]*class="annotation[^"]*"[^>]*>.*?</aside>', '', t, flags=re.S)
t = re.sub(r'<svg.*?</svg>', '', t, flags=re.S)
t = re.sub(r'<script.*?</script>', '', t, flags=re.S)
t = re.sub(r'<style.*?</style>', '', t, flags=re.S)
x = re.sub(r'<[^>]+>', ' ', t)
x = re.sub(r'\s+', ' ', x)
motif = sys.argv[2] if len(sys.argv) > 2 else r'\d\d/\d\d/20\d\d'
for m in re.finditer(motif, x):
    print('  ', x[max(0, m.start() - 80):m.end() + 30])
