# Découpe d'une feuille de style en règles (les @media gardés autour des règles retenues), sans retour arrière coûteux
import re

def blocs(css):
    i, n = 0, len(css)
    while i < n:
        a = css.find('{', i)
        if a < 0:
            return
        tete = css[i:a].strip()
        d, j = 1, a + 1
        while d and j < n:
            if css[j] == '{':
                d += 1
            elif css[j] == '}':
                d -= 1
            j += 1
        yield tete.split(';')[-1].strip() if not tete.startswith('@media') else tete[tete.index('@media'):], css[a + 1:j - 1]
        i = j

def feuille(doc):
    return re.sub(r'/\*.*?\*/', '', ''.join(re.findall(r'<style[^>]*>(.*?)</style>', doc, re.S)), flags=re.S)

def regles(css, classes):
    motif = re.compile(r'\.(?:' + '|'.join(map(re.escape, classes)) + r')(?![\w-])')
    out = []
    for tete, corps in blocs(css):
        if tete.startswith(('@media', '@supports')):
            dedans = regles(corps, classes)
            if dedans:
                out.append('%s{%s}' % (tete, dedans))
        elif not tete.startswith('@') and motif.search(tete):
            out.append('%s{%s}' % (tete, corps))
    return ''.join(out)
