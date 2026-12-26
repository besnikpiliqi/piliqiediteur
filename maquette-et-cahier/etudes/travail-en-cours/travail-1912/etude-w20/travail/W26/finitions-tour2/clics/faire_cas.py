"""Tour 2 des finitions W26 : cas des clics réels (clics.js) : l'entrée de menu « Échanges » de chaque page de Jean P.,
les trois « Banque » de 0633 et des onglets « Synthèse » repliés en « Autre exemple ». Écrit cas.json ici."""
import json, sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W26/finitions')
import liens_finitions as L  # noqa: E402
import commun  # noqa: E402

ICI = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W26/finitions-tour2/clics/'
parts, pages, finals, servies, ordre, rel = L.charger()
cas = []
for k in ordre:
    p = pages[k]
    if commun.role_et_personne(p['compte'])[1] != 'jp jean p.':
        continue
    nn, n = k.split(':', 1)
    rang = 0
    for e in p['elements']:
        if e['zone'] != 'menu' or commun.norm(e['libelle']) != 'Échanges':
            continue
        attendu = 'AUCUN CHANGEMENT' if k == '15:N15.1-echanges-expert-comptable' else '15:N15.1-echanges-expert-comptable'
        cas.append(['Échanges Jean P.', nn, n, 'a.ni, button.ni', 'Échanges', rang, attendu])
        rang += 1
for nn, n in [('16', 'F16.17-controles-ecart-du-rapprochement'), ('18', 'R18.1-onglets-role-sans-acces-paie-0633-ines-b'),
              ('18', 'R18.1-onglets-role-sans-acces-juridique-0633-ines-b')]:
    cas.append(['Banque 0633', nn, n, 'a.filtre, button.filtre', 'Banque', 0, '16:F16.17-banque-etat-de-rapprochement'])
for nn, n, cible in [('14', 'R14.1-journal-clotures', '16:N16.1-dossier-mobile-express-vu-ib-ines-b'),
                     ('18', 'R18.2-paie-et-dsn-proprietaire-sans-role', '16:N16.1-dossier-mobile-express-vu-ib-ines-b'),
                     ('16', 'N16.4-banque-apres-validation-proposition-affectation', '16:R16.1-synthese-tenue-par-mon-cabinet')]:
    cas.append(['Synthèse repli', nn, n, 'a.filtre, button.filtre', 'Synthèse', 0, cible])
json.dump(cas, open(ICI + 'cas.json', 'w'), ensure_ascii=False, indent=0)
print(len(cas), 'cas')
