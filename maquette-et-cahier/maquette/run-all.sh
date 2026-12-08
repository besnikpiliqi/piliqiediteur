#!/bin/bash
# Reconstruit la page, passe ses vérifications (build.py appelle outils/verifier.py : C0 à C15), puis les tests de la
# base (Node), puis les tests en navigateur. Le code de sortie vaut 0 seulement si la reconstruction, les tests de la
# base, le test des routes, les tests du module 1 (établissements, comptes, « Qui regarde », autorisations) et les tests de marquage, de construction publique et de contraste réussissent ; les autres tests en navigateur s'affichent
# comme avant (leurs dernières lignes).
cd "$(dirname "$0")"
F=$PWD/piliqi-demo.html; P=$PWD/piliqi-demo-publique.html; O=$PWD/out; mkdir -p $O
ECHECS=0
echo "== reconstruction (vérifications C0 à C15)"
python3 demo/build.py 2>&1 | tail -8
[ "${PIPESTATUS[0]}" = "0" ] || ECHECS=1
echo "== reconstruction publique"
python3 demo/build.py --publique 2>&1 | tail -3
[ "${PIPESTATUS[0]}" = "0" ] || ECHECS=1
echo "== base de la maquette (node --test)"
node --test 'tests/base/*.test.js' 2>&1 | grep -E "^# (tests|pass|fail|cancelled|skipped)|^not ok"
[ "${PIPESTATUS[0]}" = "0" ] || ECHECS=1
echo "== routes"; node tests/routes.js $F $O 2>&1 | tail -8
[ "${PIPESTATUS[0]}" = "0" ] || ECHECS=1
for t in charges-v7 charges-validee clients etab-flows largeurs; do echo "== $t"; node tests/$t.js $F $O 2>&1 | tail -4; done
echo "== soc-mobile"; node tests/soc-mobile.js $F $O 2>&1 | tail -3
echo "== soc-flows"; node tests/soc-flows.js $F 2>&1 | tail -3
echo "== cab-routes"; node tests/cab-routes.js $F 2>&1 | tail -3
echo "== cab-flows"; node tests/cab-flows.js $F 2>&1 | tail -3
echo "== cab-graph"; node tests/cab-graph.js $F 2>&1 | tail -3
echo "== totaux"; node tests/totaux.js $F 2>&1 | tail -3
echo "== livre"; node tests/livre.js $F 2>&1 | tail -3
echo "== dash"; node tests/dash.js $F 2>&1 | tail -3
echo "== etab-routes"; node tests/etab-routes.js $F $O 2>&1 | tail -2
echo "== etab-mobile"; node tests/etab-mobile.js $F $O 2>&1 | tail -2
echo "== cab-liens"; node tests/cab-liens.js $F $O 2>&1 | tail -1
echo "== cab-compta"; node tests/cab-compta.js $F 2>&1 | tail -3
echo "== retour"; node tests/retour.js $F 2>&1 | tail -3
echo "== bulle"; node tests/bulle.js $F 2>&1 | tail -3
echo "== listes"; node tests/listes.js $F 2>&1 | tail -3
echo "== vente-form"; node tests/vente-form.js $F $O 2>&1 | tail -2
echo "== flows"; node tests/flows.js $F 2>&1 | tail -4
echo "== hidden-actions 800"; node tests/hidden-actions.js $F 800 2>&1 | tail -3
echo "== hidden-actions 1280"; node tests/hidden-actions.js $F 1280 2>&1 | tail -3
echo "== debord"; node debord.js $F 2>&1 | tail -6
echo "== occasion"; node tests/occasion.js $F 2>&1 | tail -3
echo "== marques"; node tests/marques.js $F 2>&1 | tail -3
[ "${PIPESTATUS[0]}" = "0" ] || ECHECS=1
for t in etablissements comptes qui-regarde auts; do
  echo "== $t"; SORTIE=$(node tests/$t.js $F 2>&1); echo "$SORTIE" | tail -3
  echo "$SORTIE" | grep -q "^aucune erreur" || ECHECS=1
done
echo "== publique"; node tests/publique.js $P $F 2>&1 | tail -3
[ "${PIPESTATUS[0]}" = "0" ] || ECHECS=1
echo "== contraste"; node tests/contraste.js $F 2>&1 | tail -3
[ "${PIPESTATUS[0]}" = "0" ] || ECHECS=1
if [ "$ECHECS" = "0" ]; then echo "== TOUT EST VERT"; else echo "== ÉCHEC : la reconstruction, la base, le marquage, la construction publique ou le contraste est en échec"; fi
exit $ECHECS
