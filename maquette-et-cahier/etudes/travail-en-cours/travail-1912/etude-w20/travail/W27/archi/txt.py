import html,re,sys
def texte(src):
    t=open(src,encoding='utf-8',errors='replace').read()
    t=re.sub(r'<aside class="annotation".*?</aside>','',t,flags=re.S)
    t=re.sub(r'<script.*?</script>','',t,flags=re.S)
    t=re.sub(r'<style.*?</style>','',t,flags=re.S)
    t=re.sub(r'<head.*?</head>','',t,flags=re.S)
    t=re.sub(r'<(br|p|div|h[1-6]|li|tr|section|header|nav|button|label|dt|dd)[^>]*>','\n',t)
    t=re.sub(r'<[^>]+>',' ',t)
    t=html.unescape(t)
    t=re.sub(r'[ \t\u00a0\u202f]+',' ',t)
    t=re.sub(r'\n\s*\n+','\n',t)
    return t
if __name__=='__main__':
    EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
    for a in sys.argv[1:]:
        print('=====',a); print(texte(EC+a))
