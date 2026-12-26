import re,sys
def blocs(css):
    # liste (media, selecteur, corps) des regles
    css=re.sub(r'/\*.*?\*/','',css,flags=re.S)
    out=[];i=0;n=len(css)
    def parse(i,media):
        while i<n:
            j=i
            while j<n and css[j] not in '{};': j+=1
            if j>=n: return n
            if css[j]=='}': return j+1
            if css[j]==';': i=j+1; continue
            sel=css[i:j].strip()
            if sel.startswith('@media') or sel.startswith('@supports') or sel.startswith('@container') or sel.startswith('@layer'):
                i=parse(j+1,media+(sel,)); continue
            d=1;k=j+1
            while k<n and d:
                if css[k]=='{': d+=1
                elif css[k]=='}': d-=1
                k+=1
            out.append((media,sel,css[j+1:k-1].strip()))
            i=k
        return n
    parse(0,())
    return out
def styles(html):
    return '\n'.join(re.findall(r'<style[^>]*>(.*?)</style>',html,re.S))
def norm(r):
    return (tuple(re.sub(r'\s+','',m) for m in r[0]), re.sub(r'\s+',' ',r[1]), re.sub(r'\s+','',r[2]).rstrip(';'))
