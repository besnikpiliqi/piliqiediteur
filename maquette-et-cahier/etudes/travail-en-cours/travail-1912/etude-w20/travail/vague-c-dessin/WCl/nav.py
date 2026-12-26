import sys,re,html
for f in sys.argv[1:]:
    s=open(f).read()
    n=re.search(r'<nav\b[^>]*id="side".*?</nav>',s,re.S)[0]
    items=[]
    for m in re.finditer(r'<(button|a|div|p|span)\b[^>]*class="(ni|ni on|ng|ni ni--on|ni--on)[^"]*"[^>]*>(.*?)</\1>',n,re.S):
        t=' '.join(html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<svg.*?</svg>','',m[3],flags=re.S))).split())
        items.append(('['+t+']') if ' on' in m[2] else t)
    print(f.split('/')[-1][:60], '|', ' · '.join(items))
    print('   title:',re.search(r'<title>(.*?)</title>',s,re.S)[1],'| style ids:',re.findall(r'<style id="([^"]+)"',s), '| scripts:',len(re.findall(r'<script',s)))
