#!/bin/bash
cd "$(dirname "$0")"
F=$PWD/piliqi-demo.html; O=$PWD/out; mkdir -p $O
for t in routes charges-v7 charges-validee clients etab-flows largeurs; do echo "== $t"; node tests/$t.js $F $O 2>&1 | tail -4; done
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
echo "== auts"; node tests/auts.js $F 2>&1 | tail -3
echo "== retour"; node tests/retour.js $F 2>&1 | tail -3
echo "== bulle"; node tests/bulle.js $F 2>&1 | tail -3
echo "== listes"; node tests/listes.js $F 2>&1 | tail -3
echo "== vente-form"; node tests/vente-form.js $F $O 2>&1 | tail -2
echo "== flows"; node tests/flows.js $F 2>&1 | tail -4
echo "== hidden-actions 800"; node tests/hidden-actions.js $F 800 2>&1 | tail -3
echo "== hidden-actions 1280"; node tests/hidden-actions.js $F 1280 2>&1 | tail -3
echo "== debord"; node debord.js $F 2>&1 | tail -6
echo "== occasion"; node tests/occasion.js $F 2>&1 | tail -3
