import re

EC = "/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/"


def lire(chemin):
    with open(EC + chemin, encoding="utf-8") as f:
        return f.read()


def ecrire(chemin, texte):
    with open(EC + chemin, "w", encoding="utf-8") as f:
        f.write(texte)


def une_fois(t, avant, apres):
    n = t.count(avant)
    assert n == 1, (n, avant[:120])
    return t.replace(avant, apres)


def bande(t, lignes):
    """Remplace tout le contenu de <ul class="annotation__liste"> par les lignes données."""
    debut = t.index('<ul class="annotation__liste">') + len('<ul class="annotation__liste">')
    fin = t.index("</ul></aside>", debut)
    return t[:debut] + "".join(lignes) + t[fin:]


def titre(t, nouveau):
    n = len(re.findall(r"<title>[^<]*</title>", t))
    assert n == 1
    return re.sub(r"<title>[^<]*</title>", "<title>" + nouveau + "</title>", t)


INPUT_DIS = '<span class="fi-in dis"><input disabled="" type="{typ}" value="{val}"/></span>'


def champ(lb, contenu, span, etoile=False):
    sup = '<sup aria-hidden="true">*</sup>' if etoile else ""
    return (
        '<div class="fi-fld pv-c" style="--span:%s"><span class="lb">%s%s</span>%s</div>'
        % (span, lb, sup, contenu)
    )


def saisie(label, typ, val, aria=None):
    a = aria or label
    return '<span class="fi-in"><input aria-label="%s" type="%s" value="%s"/></span>' % (a, typ, val)


def desactive(typ, val):
    return '<span class="fi-in dis"><input disabled="" type="%s" value="%s"/></span>' % (typ, val)
