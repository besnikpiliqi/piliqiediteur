import re,glob
exec(open('/dev/shm/ed/refs2.py').read().split("def f(p)")[0])
RX=re.compile(r'(jeton unique|\((?:EM|N|E|R|F|C|X)\d+(?:\.\d+)+[^)]{0,30}\)|\.md\b|\(QW?\d)')
class K(H):
    def handle_data(s,d):
        if any(x[0] in('style','script') or 'annotation' in x[1] for x in s.st): return
        if RX.search(d): s.o.append((' > '.join(x[1].split(' ')[0] or x[0] for x in s.st[-3:]),d.strip()))
def f(p):
    t=open(p,encoding='utf8',errors='replace').read(); h=K(); h.feed(t[t.find('<body'):]); return p[len(E):],h.o
if __name__=='__main__':
    P=[p for p in glob.glob(E+'images-module-*/*.html') if '/depart-' not in p and not p.endswith('index.html') and '/page-de' not in p]
    with Pool(8) as q: R=[x for x in q.map(f,P,chunksize=40) if x[1]]
    v={}
    for p,o in R:
        for k,d in o: v.setdefault((k,RX.search(d).group(1),d[-150:]),[]).append(p)
    print(len(R),len(v))
    for (k,m,d),ps in sorted(v.items(),key=lambda x:-len(x[1]))[:45]: print(len(ps),ps[0].split('/')[1][:60],'|',k,'|',d)
