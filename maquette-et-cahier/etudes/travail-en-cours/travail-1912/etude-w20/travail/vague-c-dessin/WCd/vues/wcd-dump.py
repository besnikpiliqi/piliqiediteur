import re,sys,html
for p in sys.argv[1:]:
    s=open(p,encoding='utf8').read()
    s=re.sub(r'<(script|style|svg)\b.*?</\1>','',s,flags=re.S)
    b=s[s.find('<body'):] if '<body' in s else s
    b=re.sub(r'</(div|p|h\d|li|tr|button|a|label|section|aside|table|ul|nav|header|option)>','\n',b)
    b=re.sub(r'</(td|th|span|b)>',' · ',b)
    b=html.unescape(re.sub('<[^>]*>','',b))
    b=re.sub(r'[ \t]+',' ',b)
    b=re.sub(r'(\n\s*)+','\n',b)
    print('=================',p); print(b)
