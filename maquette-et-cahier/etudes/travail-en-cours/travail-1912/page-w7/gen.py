import html, json, os, shutil
ICI = os.path.dirname(os.path.abspath(__file__))
EC = os.path.join(ICI, '..', 'maquette', 'maquette-et-cahier', 'en-cours')
ns = {}
exec(compile(open(os.path.join(ICI, 'ecrans.py'), encoding='utf-8').read(), 'ecrans.py', 'exec'), ns)
Q = json.load(open(os.path.join(ICI, 'questions.json'), encoding='utf-8'))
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
            '<span class="badge">Recommandée, appliquée sans réponse</span>' if o['l'] == 'a' else '', e(o['texte']))
        for o in q['opts'])
    return ('<article class="q" id="q-%s"><header class="q__tete"><span class="q__id">%s</span><h3>%s</h3>'
            '<span class="q__etat" data-etat="%s"></span></header><div class="q__corps"><p>%s</p></div>'
            '<div class="opts" role="group" aria-label="Options de %s">%s</div>'
            '<label class="rq"><span>Remarque (facultative)</span><textarea id="rq-%s" data-rq="%s" rows="2" placeholder="Ce que vous voulez changer"></textarea></label></article>') % (
        e(q['id']), e(q['id']), e(q['titre']), e(q['id']), e(q['contexte']), e(q['id']), boutons, e(q['id']), e(q['id']))

ecr = ns['STRIPE'] + ns['MICRO'] + ns['PROPRE']
plan = {'ecrans': [x[0] for x in ecr], 'questions': [{'id': q['id'], 'opts': [o['l'] for o in q['opts']]} for q in Q]}
g = open(os.path.join(ICI, 'gabarit.html'), encoding='utf-8').read()
out = (g.replace('@@STRIPE@@', ''.join(carte(x) for x in ns['STRIPE']))
        .replace('@@MICRO@@', ''.join(carte(x) for x in ns['MICRO']))
        .replace('@@PROPRE@@', ''.join(carte(x) for x in ns['PROPRE']))
        .replace('@@QUESTIONS@@', ''.join(question(q) for q in Q))
        .replace('@@NNOUV@@', str(sum(1 for x in ecr if x[2])))
        .replace('@@NECR@@', str(len(ecr)))
        .replace('@@NQ@@', str(len(Q)))
        .replace('@@PLAN@@', json.dumps(plan, ensure_ascii=False).replace('<', '\\u003c')))
assert '@@' not in out
open(os.path.join(ICI, 'ecrans-stripe-micro.html'), 'w', encoding='utf-8').write(out)
json.dump(fichiers, open(os.path.join(ICI, 'fichiers.json'), 'w'), indent=0)
print('ok', len(out), len(fichiers))
