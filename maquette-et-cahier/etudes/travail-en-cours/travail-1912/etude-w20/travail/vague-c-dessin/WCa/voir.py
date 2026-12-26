import re,sys
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
s=open(EC+sys.argv[1],encoding='utf8').read()
s=re.sub(r'<style\b.*?</style>','',s,flags=re.S)
s=re.sub(r'<script\b.*?</script>','',s,flags=re.S)
s=re.sub(r'<svg.*?</svg>','',s,flags=re.S)
if len(sys.argv)>2:
    s=re.sub(r'<nav\b[^>]*id="side".*?</nav>','<NAV/>',s,flags=re.S)
s=re.sub(r'(</div>|</section>|</aside>|</nav>|</header>|</tr>|</li>|</p>|</h\d>|</button>)',r'\1\n',s)
s=re.sub(r'\n\s*\n+','\n',s)
print(s)
