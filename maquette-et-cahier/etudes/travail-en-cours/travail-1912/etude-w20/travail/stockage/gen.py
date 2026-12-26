import re, sys
R = '/home/user/piliqiediteur/.claude/rules/'
D = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/stockage/'
F = dict(em='emails-audit-fichiers.md', co='conservation-et-effacements.md', se='securite-du-code.md',
 ac='achats-et-stock.md', ch='charges-et-tva.md', lp='livre-de-police-et-occasion.md', cg='catalogue.md',
 dv='devis.md', heb='hebergement-chantiers-location.md', te='territoires-et-ventes-hors-de-france.md',
 doc='documents-de-vente.md', ec='echanges-cabinet-client.md', fe='facture-electronique.md',
 cl='comptabilite-cloture-banque-et-tresorerie.md', cp='comptabilite.md', dt='declaration-de-tva.md',
 oss='guichet-unique-oss.md', tx='tva-exigible-et-regimes.md', ins='inscription-et-verification.md',
 ad='administration-de-l-editeur.md', ms='missions-du-cabinet.md', me='methodes-du-cabinet.md',
 eq='equipe-du-cabinet.md', ca='cabinets.md', iso='isolation-cabinets.md', pr='production-comptable-du-cabinet.md',
 ot='outillage.md', ecr='ecrans.md', it='integrations-et-paiement-en-ligne.md', cpt='comptes-et-equipe.md',
 dp='donnees-personnelles.md', cx='connexion-et-securite.md', ab='abonnements.md', cs='caisse-et-clotures.md', vi='vitesse-et-tables-de-totaux.md')
cache = {}
errors = []
def lines(f):
    if f not in cache: cache[f] = open(R+F[f]).read().split('\n')
    return cache[f]
def q(f, start, end=None, line=None):
    """exact quote: from start to end (inclusive) on one line of the rules file"""
    L = lines(f)
    idx = [line-1] if line else range(len(L))
    hits = []
    for i in idx:
        t = L[i]
        a = t.find(start)
        if a < 0: continue
        if end:
            b = t.find(end, a)
            if b < 0: continue
            hits.append((i+1, t[a:b+len(end)]))
        else:
            hits.append((i+1, start))
    if not hits:
        errors.append((F[f], line, start, end)); return '??'
    if len(hits) > 1 and not line:
        errors.append((F[f], 'ambigu %s' % [h[0] for h in hits], start, end))
    n, s = hits[0]
    assert '|' not in s, (f, n, s)
    return f'`{F[f]}:{n}` « {s} »'
def cell(x): return x if isinstance(x, str) else '<br>'.join(x)
def table(head, rows, prefix):
    out = ['| n° | ' + ' | '.join(head) + ' |', '|' + '---|'*(len(head)+1)]
    for k, r in enumerate(rows, 1):
        assert len(r) == len(head), (prefix, k, len(r))
        out.append(f'| {prefix}{k} | ' + ' | '.join(cell(c) for c in r) + ' |')
    return '\n'.join(out)
exec(open(D+'rows.py').read())
open(D+'releve-fichiers.md','w').write(MD)
print('errors', len(errors))
for e in errors: print(e)
print(len(MD), MD.count('\n'))
