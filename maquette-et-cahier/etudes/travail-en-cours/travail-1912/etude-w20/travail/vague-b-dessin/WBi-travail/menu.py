import sys,re,html
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
for f in sys.argv[1:]:
    s=open(EC+f).read()
    for c in re.findall(r'<nav\b[^>]*(?:class="side|id="side"|aria-label="Menu principal")[^>]*>(.*?)</nav>',s,re.S):
        m=[('#'+b) if b else a for a,b in re.findall(r'class="nl"[^>]*>(.*?)</span>|class="ng"[^>]*>(.*?)</div>',c,re.S)]
        print(f.split('/')[-1],' | '.join(m))
    w=re.search(r'class="who-t"><b>(.*?)</b><small>(.*?)</small>',s)
    print('  who',w.groups() if w else None, re.findall(r'class="fi-ten"[^>]*>.{0,200}?<b>(.*?)</b><small>(.*?)</small>',s,re.S)[:1])
