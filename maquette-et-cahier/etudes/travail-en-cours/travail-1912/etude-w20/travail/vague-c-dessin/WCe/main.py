import re,sys
def main(p):
    s=open(p,encoding='utf8').read()
    i=s.index('<main'); j=s.index('</main>')
    return re.sub(r'<svg.*?</svg>','<svg/>',s[i:j],flags=re.S)
