"""Cas complémentaires de la vérification du tour 4 : liens de fenêtre qui visent leur propre page (198, 202, 206),
voile de ces pages, et « Échanges » de Jean P. depuis la copie F17.4. Écrit cas4b.json."""
import json
import sys

NAV = 'nav.side a, nav.side button'
FEN = '[role=dialog] a[href], [role=dialog] button'
X = '[role=dialog] a[aria-label=Fermer]'
cas = [['ECH-JP', '17', 'F17.4-E14.2-tva-credit-a-verifier', [['clic', NAV, 'Échanges', 0]], '15:N15.1-echanges-expert-comptable']]
for p in ('F21.1-198-livre-de-police-completer-la-piece-d-identite', 'F21.1-202-livre-de-police-completer-la-piece-d-identite',
          'F21.1-206-livre-de-police-completer-la-piece-d-identite'):
    cas.append(['SOI-X', '21', p, [['clic', X, None, 0]], 'la page elle-même (décision d’avant le lot)'])
    cas.append(['SOI-ANNULER', '21', p, [['clic', FEN, 'Annuler', 0]], 'la page elle-même (décision d’avant le lot)'])
    cas.append(['SOI-ENREGISTRER', '21', p, [['clic', FEN, 'Enregistrer', 0]], 'la page elle-même (décision d’avant le lot)'])
    cas.append(['VOILE-SEUL', '21', p, [['voile']], 'fenêtre fermée, même adresse'])
json.dump(cas, open(sys.argv[1], 'w', encoding='utf8'), ensure_ascii=False, indent=0)
print(len(cas), 'cas')
