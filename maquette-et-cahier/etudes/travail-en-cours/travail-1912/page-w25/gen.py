import html, json, os, shutil
ICI = os.path.dirname(os.path.abspath(__file__))
EC = os.path.join(ICI, '..', 'maquette', 'maquette-et-cahier', 'en-cours')
ns = {}
exec(compile(open(os.path.join(ICI, 'ecrans.py'), encoding='utf-8').read(), 'ecrans.py', 'exec'), ns)
Q = []
e = lambda t: html.escape(t, quote=True)
os.makedirs(os.path.join(ICI, 'img'), exist_ok=True)
fichiers = {}

def carte(item):
    cle, chemin, nouveau, titre, phrase = item
    for v in ('clair-1280', 'clair-390'):
        src = os.path.join(EC, chemin + '-' + v + '.webp')
        assert os.path.exists(src), src
        dst = 'img/%s-%s.webp' % (cle, v)
        shutil.copyfile(src, os.path.join(ICI, dst))
        fichiers[dst] = dst
    tag = '<span class="tag tag--n">Nouvel écran</span>' if nouveau else '<span class="tag">Écran mis à jour</span>'
    return ('<article class="ecran" id="e-%s"><a class="ecran__img" href="img/%s-clair-1280.webp" target="_blank" rel="noopener">'
            '<picture><source media="(max-width: 640px)" srcset="img/%s-clair-390.webp">'
            '<img src="img/%s-clair-1280.webp" alt="%s" loading="lazy"></picture></a>'
            '<div class="ecran__texte">%s<h3>%s</h3><p>%s</p><p class="ecran__nom">%s</p>'
            '<button type="button" class="refus" data-refus="%s" aria-pressed="false">Je refuse cet écran</button>'
            '<label class="rq"><span>Remarque (facultative)</span><textarea id="rq-e-%s" data-rq="%s" rows="2" placeholder="Ce que vous voulez changer"></textarea></label>'
            '</div></article>') % (e(cle), e(cle), e(cle), e(cle), e(titre), tag, e(titre), e(phrase), e(cle), e(cle), e(cle), e(cle))

def question(q):
    boutons = ''.join(
        '<button type="button" class="opt" data-q="%s" data-l="%s" aria-pressed="false"><span class="lettre">%s</span>'
        '<span class="otexte">%s%s</span></button>' % (
            e(q['id']), o['l'], o['l'],
            ('<span class="badge">Recommandée ; votre décision reste appliquée jusqu’à votre réponse</span>' if q.get('ouverte')
             else '<span class="badge">Recommandée, appliquée sans réponse</span>') if o['l'] == 'a' else '', e(o['texte']))
        for o in q['opts'])
    return ('<article class="q" id="q-%s"><header class="q__tete"><span class="q__id">%s</span><h3>%s</h3>'
            '<span class="q__etat" data-etat="%s"></span></header><div class="q__corps"><p>%s</p>%s</div>'
            '<div class="opts" role="group" aria-label="Options de %s">%s</div>'
            '<label class="rq"><span>Remarque (facultative)</span><textarea id="rq-%s" data-rq="%s" rows="2" placeholder="Ce que vous voulez changer"></textarea></label></article>') % (
        e(q['id']), e(q['id']), e(q['titre']), e(q['id']), e(q['contexte']),
        ('<ol class="points">%s</ol>' % ''.join('<li>%s</li>' % e(x) for x in q['points'])) if q.get('points') else '',
        e(q['id']), boutons, e(q['id']), e(q['id']))

ecr = [x for l in ns['LOTS'] for x in l[3]]
plan = {'ecrans': [x[0] for x in ecr], 'questions': [{'id': q['id']} for q in ns['QUESTIONS']]}
g = open(os.path.join(ICI, 'gabarit.html'), encoding='utf-8').read()
sections = ''.join(
    '  <section class="sec-%s" aria-labelledby="t-%s">\n    <h2 id="t-%s">%s</h2>\n    <p class="chapo">%s</p>\n    <div class="ecrans">%s</div>\n  </section>\n\n'
    % (k, k, k, e(t), e(c), ''.join(carte(x) for x in l)) for k, t, c, l in ns['LOTS'])
out = (g.replace('@@SECTIONS@@', sections)
        .replace('@@QUESTIONS@@', ''.join(question(q) for q in ns['QUESTIONS']))
        .replace('@@NNOUV@@', str(sum(1 for x in ecr if x[2])))
        .replace('@@NCHG@@', str(sum(1 for x in ecr if not x[2])))
        .replace('@@NECR@@', str(len(ecr)))
        .replace('@@H1@@', e(ns['H1']).replace('@@NNOUV@@', str(sum(1 for x in ecr if x[2]))))
        .replace('@@INTRO@@', e(ns['INTRO']))
        .replace('@@NQ@@', str(len(ns['QUESTIONS'])))
        .replace('@@PLAN@@', json.dumps(plan, ensure_ascii=False).replace('<', '\\u003c')))
assert '@@' not in out
open(os.path.join(ICI, 'ecrans-w25.html'), 'w', encoding='utf-8').write(out)
json.dump(fichiers, open(os.path.join(ICI, 'fichiers.json'), 'w'), indent=0)
print('ok', len(out), len(fichiers))
