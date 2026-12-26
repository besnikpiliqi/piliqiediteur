import re, sys
P = sys.argv[1]; A = sys.argv[2]
s = open(P, encoding='utf8').read()
a = open(A, encoding='utf8').read()
blocs = re.findall(r'```\n(.*?)\n```', a, re.S)
assert len(blocs) == 20, len(blocs)
def dec(t):
    t = t.replace("(QW14-7, option a)", "(`cabinets.md` et `conservation-et-effacements.md`, QW14-7, décision de Claude, option recommandée, 20/12/2026)")
    t = re.sub(r"\(QW14-(\d), option a\)", r"(`cabinets.md`, QW14-\1, décision de Claude, option recommandée, 20/12/2026)", t)
    t = re.sub(r"QW14-(\d), option a\)", r"QW14-\1, décision de Claude, option recommandée, 20/12/2026)", t)
    t = t.replace("le lot code leur option a une fois écrite dans la règle", "leur option a est écrite dans `cabinets.md` (décision de Claude, option recommandée, 20/12/2026) et le lot la code")
    assert 'option a)' not in t, t[:200]
    return t
B = [dec(b) for b in blocs]
def borne(debut, fin):
    i = s.index(debut); j = s.index(fin, i); return i, j
def dans(zone, ancre):
    i, j = borne(*zone); k = s.find(ancre, i)
    assert k != -1 and k < j, ancre[:80]
    assert s.find(ancre, k + 1) == -1 or s.find(ancre, k + 1) >= j, 'deux fois : ' + ancre[:80]
    return k
def remplacer(zone, vieux, neuf):
    global s
    k = dans(zone, vieux); s = s[:k] + neuf + s[k + len(vieux):]
def apres(zone, ancre, ajout):
    global s
    k = dans(zone, ancre) + len(ancre); s = s[:k] + ajout + s[k:]
def avant(zone, ancre, ajout):
    global s
    k = dans(zone, ancre); s = s[:k] + ajout + s[k:]
L48 = ('#### L48 · Dossiers, invitations et liens', '#### L49 ·')
L83 = ('#### L83 · Abonnements', '#### L84 ·')
RES = ("étude W13 du 20/12/2026, `etudes/etude-w13/classement.json` et `etudes/etude-w13/consignes-w13.md`). Le lot W13", "\n")
# 1
remplacer(L48, B[0], B[1])
# 2
assert B[2].endswith('(S095), '), repr(B[2][-20:])
apres(L48, "« (a) Entreprise pas encore inscrite », ", B[2])
# 3 et 4
avant(L48, B[4], B[3] + '\n')
remplacer(L48, B[4], B[5])
# 5
remplacer(L48, B[6], B[7])
# 6
apres(L48, "à leur place (`images-module-1d/LISEZMOI-ECH-W13g.md`).", B[8])
# 7
i, j = borne(*L48); k = s.find('- **Questions ouvertes (relevé des lots)**', i); assert i < k < j
e = s.index('\n', k); seg = s[k:e]
assert seg.endswith("une réponse de l'éditeur, quand elle vient, change la règle."), seg[-80:]
s = s[:e] + B[9] + s[e:]
# 8
apres(L83, "N24.13 « Passer à l'année », « Revenir au mois » ; ", B[10].rstrip('\n') + ' ' if not B[10].endswith(' ') else B[10])
# 9
k = dans(L83, "  - « Changer votre formule et vos options » (formule, options, nombre de factures, paiement, annuler une baisse à venir) : ")
e = s.index('\n', k); s = s[:e + 1] + B[11] + '\n' + s[e + 1:]
# 10, 11, 12
remplacer(L83, B[12], B[13]); remplacer(L83, B[14], B[15]); remplacer(L83, B[16], B[17])
# 13
apres(L83, "S138-jour sont tranchées (décision de l'éditeur du 19/12/2026) : le lot code leur décision.", B[18])
# 14
k = s.find("- **Écrans nécessaires que la maquette ne montre pas**"); assert k > 0
e = s.index('\n', k); seg = s[k:e]
anc = "(étude W13 du 20/12/2026, `etudes/etude-w13/classement.json` et `etudes/etude-w13/consignes-w13.md`)."
assert seg.count(anc) == 1, seg.count(anc)
p = k + seg.index(anc) + len(anc); s = s[:p] + B[19] + s[p:]
open(P, 'w', encoding='utf8').write(s)
print('ok', len(s))
