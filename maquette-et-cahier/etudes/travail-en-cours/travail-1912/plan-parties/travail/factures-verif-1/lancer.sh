#!/bin/bash
set -u
V=/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/factures-verif-1
D=/dev/shm/pg-factures-verif-55122
if [ -e "$D" ]; then echo "dossier $D déjà présent : rien n'est lancé"; exit 1; fi
mkdir -m 0755 "$D" && chown postgres:postgres "$D" || { echo 'création du dossier en échec'; exit 1; }
mknod -m 666 "$D/null" c 1 3 || { echo 'mknod en échec'; rm -rf "$D"; exit 1; }
unshare --mount --propagation private bash "$V/dans-l-espace.sh"
code=$?
rm -rf "$D"
efface=$?
[ -e "$D" ] && reste=oui || reste=non
echo "code de l'essai=$code ; effacement du dossier=$efface ; dossier encore présent=$reste"
exit $code
