import re,sys
s=open(sys.argv[1],encoding='utf8').read()
css=''.join(re.findall(r'<style[^>]*>(.*?)</style>',s,re.S))
rules=[(a.strip(),b) for a,b in (x.split('{',1) for x in css.split('}') if x.count('{')>=1) ]
for c in sys.argv[2:]:
    r=[(a[-70:],b[:140]) for a,b in rules if re.search(r'\.'+re.escape(c)+r'(?![\w-])',a)]
    print(c,r[:4])
