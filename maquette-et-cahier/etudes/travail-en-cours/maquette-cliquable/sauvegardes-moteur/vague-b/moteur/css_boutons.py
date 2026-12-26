"""Copie des règles CSS « button » pour les liens `a.essai-b` (reprise de l essai « haut » de la partie 23, vérifiée au pixel).
"""
import re

TOK = re.compile(r'(?<![-\w.#\[=:"\'])button(?![-\w])')
REPL = 'a:where(.essai-b)'
TOK_S = re.compile(r'(?<![-\w.#\[=:"\'])span(?![-\w])')
REPL_S = 'a:where(.essai-s)'
# les règles des liens (`a`, `a:hover`, `.carte a`…) ne visent pas les boutons devenus liens : sans cela un bouton
# prendrait la couleur ou le soulignement des liens de la page ; `:where` garde la spécificité d'origine
TOK_A = re.compile(r'(?<![-\w.#\[=:"\'\\])a(?![-\w.#(])')
NOT_B = 'a:not(:where(.essai-b,.essai-s,.essai-dans))'


def split_top(sel):
    parts, depth, cur = [], 0, ''
    for ch in sel:
        if ch in '([':
            depth += 1
        elif ch in ')]':
            depth -= 1
        if ch == ',' and depth == 0:
            parts.append(cur)
            cur = ''
        else:
            cur += ch
    parts.append(cur)
    return parts


def blocks(css):
    """Découpe en (prélude, corps|None) au premier niveau, en respectant guillemets et accolades."""
    res, i, n = [], 0, len(css)
    while i < n:
        j = i
        q = None
        while j < n:
            c = css[j]
            if q:
                if c == '\\':
                    j += 1
                elif c == q:
                    q = None
            elif c in '"\'':
                q = c
            elif c == '{' or c == ';':
                break
            j += 1
        if j >= n:
            res.append((css[i:].strip(), None))
            break
        prelude = css[i:j]
        if css[j] == ';':
            res.append((prelude.strip(), None))
            i = j + 1
            continue
        depth, k, q = 1, j + 1, None
        while k < n and depth:
            c = css[k]
            if q:
                if c == '\\':
                    k += 1
                elif c == q:
                    q = None
            elif c in '"\'':
                q = c
            elif c == '{':
                depth += 1
            elif c == '}':
                depth -= 1
            k += 1
        res.append((prelude.strip(), css[j + 1:k - 1]))
        i = k
    return res


def dup_css(css):
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    out = []
    for prelude, body in blocks(css):
        if body is None:
            out.append(prelude + ';')
            continue
        if prelude.startswith('@'):
            name = prelude.split()[0].lower()
            if name in ('@media', '@supports', '@layer', '@container'):
                out.append(prelude + '{' + dup_css(body) + '}')
            else:
                out.append(prelude + '{' + body + '}')
            continue
        out.append(','.join(TOK_A.sub(NOT_B, p) for p in split_top(prelude)) + '{' + body + '}')
        if TOK.search(prelude):
            parts = [TOK.sub(REPL, p) for p in split_top(prelude) if TOK.search(p)]
            out.append(','.join(parts) + '{' + body + '}')
        if TOK_S.search(prelude):
            parts = [TOK_S.sub(REPL_S, p) for p in split_top(prelude) if TOK_S.search(p)]
            out.append(','.join(parts) + '{' + body + '}')
    return '\n'.join(out)


