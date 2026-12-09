#!/bin/bash
# Tous les tests de la maquette (plan, 1.17), sur la machine :
# 1. la reconstruction de la page de travail et de la page publique (build.py appelle outils/verifier.py : C0 à C18) ;
# 2. les tests de la base (node --test tests/base/), qui doivent passer ;
# 3. les tests en navigateur, quatre à la fois (xargs -P 4), chacun avec toute sa sortie dans out/<test>.log et son code
#    de sortie dans out/<test>.code ; chaque test sort avec 1 au moindre échec.
# Chaque étape se lance même après l'échec d'une autre, pour que tout s'affiche ; une reconstruction en échec n'écrit
# rien, et les tests en navigateur, qui liraient alors une page ancienne, ne se lancent pas et comptent comme des échecs.
# Le script imprime la fin de chaque sortie, puis la liste des échecs ; son code de sortie vaut 0 seulement quand
# toutes les étapes et tous les tests ont réussi.
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
F=$PWD/piliqi-demo.html
P=$PWD/piliqi-demo-publique.html
O=$PWD/out
mkdir -p "$O"
export F P O

TESTS_EN_NAVIGATEUR=(
  routes charges-v7 charges-validee clients etab-flows largeurs soc-mobile soc-flows cab-routes cab-flows cab-graph totaux
  livre dash etab-routes etab-mobile cab-liens cab-compta retour bulle listes vente-form flows hidden-actions-800
  hidden-actions-1280 debord occasion marques etablissements comptes gestes-montres qui-regarde auts isolation-des-panneaux
  publique contraste fenetres-fixes choix-en-lignes pages-de-refus administrateur m1-mobile dec-visible
  fenetres-clavier affichage-zero-appel deux-onglets persistance nomination palette devis-dates
)
ECHECS=()

# Une étape qui se lance seule : sa sortie dans out/<fichier>.log, sa fin à l'écran ; un échec s'ajoute à la liste ;
# son code de sortie reste dans CODE_DE_L_ETAPE.
CODE_DE_L_ETAPE=0
etape() {
  local nom=$1 fichier=$2
  shift 2
  CODE_DE_L_ETAPE=0
  echo "== $nom"
  "$@" > "$O/$fichier.log" 2>&1 || CODE_DE_L_ETAPE=$?
  tail -n 8 "$O/$fichier.log" | sed 's/^/   /'
  if [ "$CODE_DE_L_ETAPE" -ne 0 ]; then
    echo "   ÉCHEC (code de sortie $CODE_DE_L_ETAPE)"
    ECHECS+=("$nom")
  fi
}

# La commande d'un test en navigateur, d'après son nom (les chemins restent dans F, P et O).
commande_du_test() {
  case "$1" in
    routes | charges-v7 | charges-validee | clients | etab-flows | largeurs | soc-mobile | etab-routes | etab-mobile | cab-liens | vente-form | m1-mobile | dec-visible)
      node "tests/$1.js" "$F" "$O" ;;
    hidden-actions-800) node tests/hidden-actions.js "$F" 800 ;;
    hidden-actions-1280) node tests/hidden-actions.js "$F" 1280 ;;
    debord) node debord.js "$F" ;;
    publique) node tests/publique.js "$P" "$F" ;;
    *) node "tests/$1.js" "$F" ;;
  esac
}
# Lance un test en navigateur : sa sortie dans out/<nom>.log, son code de sortie dans out/<nom>.code.
lancer_le_test() {
  local nom=$1 code=0
  commande_du_test "$nom" > "$O/$nom.log" 2>&1 || code=$?
  echo "$code" > "$O/$nom.code"
}
export -f commande_du_test lancer_le_test

etape "reconstruction (C0 à C18)" reconstruction python3 -B demo/build.py
CONSTRUITE=$([ "$CODE_DE_L_ETAPE" -eq 0 ] && echo oui || echo non)
etape "reconstruction publique" reconstruction-publique python3 -B demo/build.py --publique
PUBLIQUE_CONSTRUITE=$([ "$CODE_DE_L_ETAPE" -eq 0 ] && echo oui || echo non)
etape "base de la maquette (node --test)" base node --test 'tests/base/*.test.js'

for nom in "${TESTS_EN_NAVIGATEUR[@]}"; do
  rm -f "$O/$nom.log" "$O/$nom.code"
done
if [ "$CONSTRUITE" = "oui" ]; then
  echo "== tests en navigateur, quatre à la fois (${#TESTS_EN_NAVIGATEUR[@]} tests ; sorties dans out/<test>.log)"
  A_LANCER=()
  for nom in "${TESTS_EN_NAVIGATEUR[@]}"; do
    if [ "$nom" = "publique" ] && [ "$PUBLIQUE_CONSTRUITE" = "non" ]; then
      echo "la reconstruction publique a échoué : test non lancé" > "$O/$nom.log"
      echo 1 > "$O/$nom.code"
    else
      A_LANCER+=("$nom")
    fi
  done
  printf '%s\n' "${A_LANCER[@]}" | xargs -P 4 -I{} bash -c 'lancer_le_test "$1"' _ {} || true
else
  for nom in "${TESTS_EN_NAVIGATEUR[@]}"; do
    echo "la reconstruction a échoué : la page n'a pas été écrite, test non lancé" > "$O/$nom.log"
    echo 1 > "$O/$nom.code"
  done
fi
for nom in "${TESTS_EN_NAVIGATEUR[@]}"; do
  code=$(cat "$O/$nom.code" 2> /dev/null || echo "absent")
  echo "== $nom"
  tail -n 4 "$O/$nom.log" 2> /dev/null | sed 's/^/   /' || true
  if [ "$code" != "0" ]; then
    echo "   ÉCHEC (code de sortie $code)"
    ECHECS+=("$nom")
  fi
done

if [ "${#ECHECS[@]}" -eq 0 ]; then
  echo "== TOUT EST VERT : reconstruction, base et ${#TESTS_EN_NAVIGATEUR[@]} tests en navigateur"
  exit 0
fi
echo "== ÉCHEC : ${#ECHECS[@]} en échec (détail dans out/<test>.log) :"
printf '   - %s\n' "${ECHECS[@]}"
exit 1
