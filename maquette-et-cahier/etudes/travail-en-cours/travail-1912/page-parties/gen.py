import html, json, os
ICI = os.path.dirname(os.path.abspath(__file__)) + '/'
ns = {}
exec(compile(open(ICI + 'questions.py', encoding='utf-8').read(), 'questions.py', 'exec'), ns)
e = lambda t: html.escape(t, quote=True)
meta = json.load(open(ICI + 'meta.json', encoding='utf-8'))

def question(q):
    boutons = ''.join(
        '<button type="button" class="opt" data-q="%s" data-l="%s" aria-pressed="false"><span class="lettre">%s</span>'
        '<span class="otexte">%s%s</span></button>' % (
            e(q['id']), l, l, '<span class="badge">Recommandée, appliquée sans réponse</span>' if l == 'a' else '', e(t))
        for l, t in q['opts'])
    return ('<article class="q" id="q-%s"><header class="q__tete"><span class="q__id">%s</span><h3>%s</h3>'
            '<span class="q__etat" data-etat="%s"></span></header><div class="q__corps"><p>%s</p></div>'
            '<div class="opts" role="group" aria-label="Options de %s">%s</div>'
            '<label class="rq"><span>Remarque (facultative)</span><textarea id="rq-%s" data-rq="%s" rows="2" placeholder="Ce que vous voulez changer"></textarea></label></article>') % (
        e(q['id']), e(q['id']), e(q['titre']), e(q['id']), e(q['contexte']), e(q['id']), boutons, e(q['id']), e(q['id']))

def nb(n):
    return '{:,}'.format(n).replace(',', '\u202f')

plan = {'questions': [q['id'] for q in ns['QUESTIONS'] + ns['FABRICATION']]}
g = open(ICI + 'gabarit.html', encoding='utf-8').read()
out = (g.replace('@@QUESTIONS@@', ''.join(question(q) for q in ns['QUESTIONS']))
        .replace('@@FABRICATION@@', ''.join(question(q) for q in ns['FABRICATION']))
        .replace('@@NPARTIES@@', str(len(meta['parties'])))
        .replace('@@NBOUTONS@@', nb(sum(p['nb'] for p in meta['parties'])))
        .replace('@@META@@', json.dumps(meta, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c'))
        .replace('@@PLAN@@', json.dumps(plan, ensure_ascii=False).replace('<', '\\u003c')))
assert '@@' not in out
open(ICI + 'regles-par-partie.html', 'w', encoding='utf-8').write(out)
print('page', len(out), 'caractères')
