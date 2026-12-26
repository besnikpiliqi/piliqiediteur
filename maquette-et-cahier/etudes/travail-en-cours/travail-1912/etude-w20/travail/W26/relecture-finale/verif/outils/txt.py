import sys, re, html
for p in sys.argv[1:]:
    s = open(p, encoding='utf-8').read()
    s = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', s)
    s = re.sub(r'(?s)<!--.*?-->', ' ', s)
    s = re.sub(r'<[^>]+>', '\n', s)
    s = html.unescape(s)
    lines = [re.sub(r'[ \t\u00a0]+', ' ', l).strip() for l in s.split('\n')]
    print('\n'.join(l for l in lines if l))
