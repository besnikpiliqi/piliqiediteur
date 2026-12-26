import re,sys,html
def strip(s):
    s=re.sub(r'data:[^;"\')]+;base64,[A-Za-z0-9+/=]+','DATA',s)
    s=re.sub(r'<style.*?</style>','',s,flags=re.S)
    s=re.sub(r'<script.*?</script>','',s,flags=re.S)
    return s
for f in sys.argv[1:]:
    s=strip(open(f).read())
    i=s.find('<main')
    print('=====',f.split('/')[-1],len(s))
    print(s[i:] if i>=0 else s)
