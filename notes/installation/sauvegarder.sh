#!/usr/bin/env bash
# sauvegarder.sh : rien ne reste seulement sur la machine (décision de l'éditeur du 05/12/2026).
#
# 1. Les notes : tout le dossier de la copie de la branche claude/pilotage-reprise (sans liste),
#    sauf les fichiers de plus de 5 Mo, est commité et poussé.
# 2. Le travail en cours : chaque copie de travail du dépôt sur une branche « lot/<nom> » est
#    poussée sur « claude/sauvegarde-<nom> » : ses commits, plus un commit de sauvegarde de tout
#    ce qui n'est pas commité (fichiers nouveaux compris, .gitignore respecté), fait sans toucher
#    ni sa copie ni son index. Message « [skip ci] » : la CI ne tourne pas.
#
# 3. La maquette et le cahier en cours : la copie de la branche claude/sauvegarde-maquette-cahier
#    (par défaut le dossier « maquette » voisin de la copie des notes), ses commits et tout ce
#    qui n'y est pas commité, est poussée sur « claude/sauvegarde-maquette-en-cours », sans
#    toucher ni sa copie ni son index (décision du 08/12/2026 : au moins toutes les heures
#    pendant qu'un module de la maquette tourne).
#
# Usage : sauvegarder.sh ["message"]
# Variables : PILIQI_NOTES (copie de la branche des notes, par défaut le dossier qui contient ce
#             script, remonté de deux niveaux), PILIQI_DEPOT (par défaut /home/user/piliqiediteur),
#             PILIQI_MAQUETTE (copie de la maquette, par défaut $PILIQI_NOTES/../maquette).
# Code de sortie : 0 tout est poussé ; 1 au moins une poussée a échoué (le détail est affiché).
set -uo pipefail

ICI="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
NOTES="${PILIQI_NOTES:-$(cd "$ICI/../.." && pwd)}"
DEPOT="${PILIQI_DEPOT:-/home/user/piliqiediteur}"
MAQUETTE="${PILIQI_MAQUETTE:-$NOTES/../maquette}"
MESSAGE="${1:-Sauvegarde des notes et du travail en cours}"
LIMITE=$((5 * 1024 * 1024))
PIED=$'\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01K3593fBCSfG8EcbWrZryb6'
ECHECS=0

pousser() {
  local dossier="$1" source="$2" cible="$3" options="$4" essai
  for essai in 1 2 3 4; do
    # shellcheck disable=SC2086
    if git -C "$dossier" push -q $options origin "$source:refs/heads/$cible" 2>/dev/null; then
      echo "  [ok]     $cible"
      return 0
    fi
    sleep $((2 ** essai))
  done
  echo "  [ÉCHEC]  $cible : la poussée a échoué quatre fois"
  ECHECS=$((ECHECS + 1))
  return 1
}

echo ">> Notes ($NOTES)"
if [ "$(git -C "$NOTES" rev-parse --abbrev-ref HEAD 2>/dev/null)" != "claude/pilotage-reprise" ]; then
  echo "  [ÉCHEC]  $NOTES n'est pas une copie de la branche claude/pilotage-reprise"
  ECHECS=$((ECHECS + 1))
else
  git -C "$NOTES" add -A
  while IFS= read -r gros; do
    git -C "$NOTES" reset -q -- "$gros"
    echo "  [laissé] ${gros} (plus de 5 Mo)"
  done < <(git -C "$NOTES" diff --cached --name-only --diff-filter=AM | while IFS= read -r f; do
    [ -f "$NOTES/$f" ] && [ "$(stat -c %s "$NOTES/$f")" -gt "$LIMITE" ] && echo "$f"
  done)
  if git -C "$NOTES" diff --cached --quiet; then
    echo "  [rien]   aucune note nouvelle"
  else
    git -C "$NOTES" commit -q -m "$MESSAGE$PIED"
  fi
  pousser "$NOTES" HEAD claude/pilotage-reprise ""
fi

echo ">> Travail en cours des lots"
while read -r copie lot; do
  index=$(mktemp)
  (cd "$copie" && cp "$(git rev-parse --git-path index)" "$index") 2>/dev/null || true
  GIT_INDEX_FILE="$index" git -C "$copie" add -A
  arbre=$(GIT_INDEX_FILE="$index" git -C "$copie" write-tree)
  rm -f "$index"
  tete=$(git -C "$copie" rev-parse HEAD)
  if [ "$arbre" = "$(git -C "$copie" rev-parse 'HEAD^{tree}')" ]; then
    commit="$tete"
  else
    commit=$(git -C "$copie" commit-tree "$arbre" -p "$tete" -m "Sauvegarde du lot $lot ($(date -u '+%d/%m/%Y %H:%M') UTC) [skip ci]$PIED")
  fi
  pousser "$copie" "$commit" "claude/sauvegarde-$lot" "--force"
done < <(git -C "$DEPOT" worktree list --porcelain | awk '/^worktree /{w=$2} /^branch refs\/heads\/lot\//{sub("refs/heads/lot/","",$2); print w" "$2}')

echo ">> Maquette et cahier en cours"
if [ "$(git -C "$MAQUETTE" rev-parse --abbrev-ref HEAD 2>/dev/null)" != "claude/sauvegarde-maquette-cahier" ]; then
  echo "  [rien]   pas de copie de la maquette ($MAQUETTE)"
else
  index=$(mktemp)
  (cd "$MAQUETTE" && cp "$(git rev-parse --git-path index)" "$index") 2>/dev/null || true
  GIT_INDEX_FILE="$index" git -C "$MAQUETTE" add -A
  arbre=$(GIT_INDEX_FILE="$index" git -C "$MAQUETTE" write-tree)
  rm -f "$index"
  tete=$(git -C "$MAQUETTE" rev-parse HEAD)
  if [ "$arbre" = "$(git -C "$MAQUETTE" rev-parse 'HEAD^{tree}')" ]; then
    commit="$tete"
  else
    commit=$(git -C "$MAQUETTE" commit-tree "$arbre" -p "$tete" -m "Sauvegarde de la maquette en cours ($(date -u '+%d/%m/%Y %H:%M') UTC) [skip ci]$PIED")
  fi
  pousser "$MAQUETTE" "$commit" "claude/sauvegarde-maquette-en-cours" "--force"
fi

exit $((ECHECS > 0 ? 1 : 0))
