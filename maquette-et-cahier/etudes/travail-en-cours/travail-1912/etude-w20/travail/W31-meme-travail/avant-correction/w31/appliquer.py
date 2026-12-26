import os, re, sys, shutil, difflib, collections
ICI = os.path.dirname(os.path.abspath(__file__))
SRC = '/tmp/claude-0/s/776445562285/scratchpad/regles-w30-fusion'
DST = os.path.join(ICI, 'regles-copie')
sys.path.insert(0, ICI)
from modifs import E

def chemin(base, f):
    return os.path.join(base, f) if f == 'CLAUDE.md' else os.path.join(base, '.claude', 'rules', f)

if os.path.isdir(DST):
    shutil.rmtree(DST)
os.makedirs(os.path.join(DST, '.claude', 'rules'))
shutil.copy(os.path.join(SRC, 'CLAUDE.md'), os.path.join(DST, 'CLAUDE.md'))
for n in os.listdir(os.path.join(SRC, '.claude', 'rules')):
    if n.endswith('.md'):
        shutil.copy(os.path.join(SRC, '.claude', 'rules', n), os.path.join(DST, '.claude', 'rules', n))

erreurs = []
par_fichier = collections.OrderedDict()
for e in E:
    par_fichier.setdefault(e[0], []).append(e)

rapport = []  # (fichier, ligne, avant_ligne, apres_ligne, marques, raisons, morceaux)
for f, edits in par_fichier.items():
    p = chemin(SRC, f)
    lignes = open(p, encoding='utf-8').read().split('\n')
    orig = list(lignes)
    groupes = collections.OrderedDict()
    ajouts = []
    for (ff, l, av, ap, mq, r) in edits:
        if l == 'fin':
            ajouts.append((ap, mq, r))
        else:
            groupes.setdefault(l, []).append((av, ap, mq, r))
    for l, lst in groupes.items():
        i = l - 1
        if i < 0 or i >= len(lignes) or not lignes[i].strip():
            erreurs.append(f'{f}:{l} ligne absente ou vide'); continue
        cur = lignes[i]
        morceaux = []
        for av, ap, mq, r in lst:
            if av is None:
                pref = re.match(r'^(\s*(?:- )?)', cur).group(1)
                morceaux.append(('LIGNE ENTIÈRE', ap))
                cur = pref + ap
            else:
                tous = av.startswith('TOUS:')
                a = av[5:] if tous else av
                n = cur.count(a)
                if n == 0:
                    erreurs.append(f'{f}:{l} avant introuvable : {a[:90]}')
                    continue
                if n > 1 and not tous:
                    erreurs.append(f'{f}:{l} avant trouvé {n} fois : {a[:90]}')
                    continue
                cur = cur.replace(a, ap)
                morceaux.append((a, ap))
        claude = [(av, ap, mq) for av, ap, mq, r in lst if mq in ('décision de Claude', 'précisée par Claude') and ap]
        if claude and 'décision de Claude' not in cur and 'précisée par Claude' not in cur:
            av, ap, mq = claude[-1]
            fin = ''
            while ap and ap[-1] in '.;' :
                fin = ap[-1] + fin; ap = ap[:-1]
            k = cur.rfind(ap)
            cur = cur[:k + len(ap)] + f' ({mq})' + cur[k + len(ap):]
            morceaux.append(('MARQUE', f'({mq})'))
        lignes[i] = cur
        rapport.append((f, l, orig[i], cur, sorted({x[2] for x in lst}), [x[3] for x in lst], morceaux))
    texte = '\n'.join(lignes)
    if ajouts:
        if not texte.endswith('\n'):
            texte += '\n'
        base_n = texte.rstrip('\n').count('\n') + 1
        for k, (ap, mq, r) in enumerate(ajouts):
            texte = texte.rstrip('\n') + '\n' + ap + '\n'
            rapport.append((f, base_n + k + 1, '', ap, [mq], [r], [('AJOUT EN FIN', ap)]))
    open(chemin(DST, f), 'w', encoding='utf-8').write(texte)

# contrôles
termes = ["Tenue par mon cabinet", "copie des échanges", "copie figée", "vue miroir", "Repris par", "hors de PILIQI par mon expert-comptable",
          "tables de sa déclaration", "soldes_comptes_dossier_jour", "Mon cabinet", "notée ou copiée", "notées ou copiées", "déposée, notée ou copiée",
          "remis par le cabinet", "remise par [cabinet]", "Le dossier vu par le cabinet", "Avant votre lien", "propositions de la « Tenue",
          "comptabilité d'un dossier", "soldes du dossier", "copie à la fin du lien", "copiée à l'accusé", "échéances du dossier", "échéance du dossier",
          "copie de fin de lien", "copies de fin de lien", "par leur ligne d'envoi", "par sa ligne d'envoi", "ligne d'envoi gardée", "Copie du JJ/MM/AAAA",
          "« Cabinet comptable »", "Échéances d'un dossier", "FEC d'un dossier"]
restes = []
tailles = []
for racine, _, fs in os.walk(DST):
    for n in fs:
        if not n.endswith('.md'): continue
        p = os.path.join(racine, n)
        t = open(p, encoding='utf-8').read()
        if '.claude' in p:
            tailles.append((len(t), n))
        for num, ligne in enumerate(t.split('\n'), 1):
            for term in termes:
                if term in ligne and not (term == 'soldes_comptes_dossier_jour' and 'Retirées :' in ligne):
                    restes.append(f'{n}:{num} reste « {term} »')
trop = [x for x in tailles if x[0] >= 40000]
cles = collections.Counter((r[0], r[1]) for r in rapport)
doubles = [k for k, v in cles.items() if v > 1]

# diff
with open(os.path.join(ICI, 'modifs.diff'), 'w', encoding='utf-8') as out:
    for f in par_fichier:
        a = open(chemin(SRC, f), encoding='utf-8').read().split('\n')
        b = open(chemin(DST, f), encoding='utf-8').read().split('\n')
        out.writelines(x + '\n' for x in difflib.unified_diff(a, b, 'avant/' + f, 'apres/' + f, n=0, lineterm=''))
import json
json.dump([dict(fichier=r[0], ligne=r[1], avant=r[2], apres=r[3], marques=r[4], raisons=r[5], morceaux=r[6]) for r in rapport],
          open(os.path.join(ICI, 'rapport.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('modifs', len(E), 'lignes touchées', len(rapport), 'fichiers', len(par_fichier))
print('erreurs', len(erreurs)); [print(' ', x) for x in erreurs]
print('restes', len(restes)); [print(' ', x) for x in restes]
print('doubles', doubles)
print('trop longs', trop)
print('plus longs', sorted(tailles, reverse=True)[:6])
