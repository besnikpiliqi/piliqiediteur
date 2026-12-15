import re, subprocess, sys
REPO='/home/user/piliqiediteur'
def lines(rev, f):
    try:
        return subprocess.run(['git','-C',REPO,'show',f'{rev}:.claude/rules/{f}'],capture_output=True,text=True,check=True).stdout.split('\n')
    except subprocess.CalledProcessError:
        return None
def inserts(f):
    out=subprocess.run(['git','-C',REPO,'diff','-U0','7fa07931','HEAD','--','.claude/rules/'+f],capture_output=True,text=True).stdout
    ins=[]
    for m in re.finditer(r'^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@',out,re.M):
        a=int(m.group(1)); ac=int(m.group(2) or 1); c=int(m.group(4) or 1)
        assert ac==0, (f,m.group(0))
        ins.append((a,c))
    return ins
def mapn(f,n):
    return n+sum(c for a,c in inserts(f) if a<n)
for path in sys.argv[1:]:
    txt=open(path).read()
    for li,line in enumerate(txt.split('\n'),1):
        for seg in re.split(r';|\n', line):
            for fm in re.finditer(r'`([a-z0-9-]+\.md)`((?:[^`]*?))(?=`[a-z0-9-]+\.md`|$)', seg):
                f=fm.group(1); rest=fm.group(2)
                old=lines('7fa07931',f); new=lines('HEAD',f)
                if new is None: continue
                ms=list(re.finditer(r'l\.\s*(\d+)(?:\s*à\s*(\d+))?', rest))
                for k,nm in enumerate(ms):
                    n=int(nm.group(1)); after=rest[nm.end():(ms[k+1].start() if k+1<len(ms) else len(rest))]
                    nouv='nouvelle' in after
                    hn=new[n-1][:90] if n<=len(new) else '??'
                    if nouv:
                        st='NOUV ' + ('ok' if 'QL' in new[n-1] else 'PAS-QL')
                        print(f'{path.split("/")[-1]}:{li} {f} l.{n} {st} | {hn}')
                    else:
                        m=mapn(f,n)
                        if m!=n:
                            print(f'{path.split("/")[-1]}:{li} {f} l.{n} -> l.{m} DECALE | ancien: {old[n-1][:70]} | head: {new[m-1][:70]}')
                        elif 'QL' in new[n-1]:
                            print(f'{path.split("/")[-1]}:{li} {f} l.{n} QL-NON-MARQUE | {hn}')
