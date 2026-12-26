import re
OUTLINE = re.compile(r'<span style="outline:2px dashed #b45309;outline-offset:2px;border-radius:3px">\s*(.*?)</span>', re.S)
DIV_AJOUT = re.compile(r'<div class="ajout" data-etiquette="Ajout">(<section.*?</section>)</div>', re.S)
def sans_marques(s):
    """Enlève les marques de travail (contour pointillé, liseré « Ajout »), l'élément restant. Hors de la bande."""
    a = s.index('<aside'); b = s.index('</aside>', a)
    def f(t):
        t = OUTLINE.sub(r'\1', t)
        t = DIV_AJOUT.sub(r'\1', t)
        t = t.replace('class="ajout ajout--inline', 'class="ajout--inline')
        t = t.replace(' data-etiquette="Ajout"', '')
        return t
    return f(s[:a]) + s[a:b] + f(s[b:])
