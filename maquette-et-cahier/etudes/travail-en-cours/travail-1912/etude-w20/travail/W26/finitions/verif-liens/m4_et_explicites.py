"""Finitions W26 : (1) M4 : onglet « TVA » des 8 pages de Paul R. du constat ; (2) les 96 entrées de liens-explicites.json
(M2 27, B4 21, B11 8, en-tête administrateur 40) : la destination effective est-elle la cible posée ? Lecture seule."""
import collections, json, sys
R = '/tmp/claude-0/s/776445562285/scratchpad/'
F = R + 'etude-w20/travail/W26/finitions/'
sys.path.insert(0, F)
import liens_finitions as L  # noqa: E402
import commun  # noqa: E402
parts, pages, finals, servies, ordre, rel = L.charger()
M4 = ['13:N13.4-comptabilite-sans-signataire', '14:R14.1-journal-ventes', '14:R14.1-societe-suspendue',
      '14:R14.2-charges-sans-signataire', '14:R14.2-fenetre-ajouter-une-charge-sans-signataire-apres',
      '16:R16.1-synthese-sans-signataire', '16:R16.3-pieces-sans-signataire', '16:F16.16-comptabilite-sans-signataire']
for k in M4:
    p = pages[k]
    nn, n = k.split(':', 1)
    for e in p['elements']:
        if e['zone'] == 'contenu' and commun.norm(e['libelle']) == 'TVA':
            t = L.effectif(finals, rel, nn, n, e)
            df = L.defauts(pages, p, t, L.dossier(p), 'TVA')
            print('M4', k, L.dossier(p), p['compte'][:12], '#%d' % e['i'], '→', t, '| fenêtre ouverte (fond)' if p['a_fenetre'] else '', '| défauts', df)
ex = json.load(open(F + 'liens-explicites.json'))
cpt = collections.Counter()
for raison, nn, n, i, lib, cible in ex:
    e = pages[nn + ':' + n]['elements'][i]
    assert commun.norm(e["libelle"]).startswith(commun.norm(lib)), (nn, n, i)
    t = L.effectif(finals, rel, nn, n, e)
    cpt[(raison, t == cible)] += 1
    if t != cible:
        print('ÉCART', raison, nn, n, i, lib, cible, '→', t)
print(sorted(cpt.items()))
