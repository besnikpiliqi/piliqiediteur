#!/bin/bash
# Essai du SQL du correcteur (etablissement/factures) sur une grappe PostgreSQL 18 jetable, en mémoire seulement.
# Usage : lancer.sh <script.sql> <sortie.txt> ; grappe /dev/shm/pg-factures-verif2-55122, port 55122, effacée à la fin.
set -u
V=/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/factures-verif-2
D=/dev/shm/pg-factures-verif2-55122
if [ -e "$D" ]; then echo "dossier $D déjà présent : rien n'est lancé"; exit 1; fi
mkdir -m 0755 "$D" && chown postgres:postgres "$D" || { echo 'création du dossier en échec'; exit 1; }
mknod -m 666 "$D/null" c 1 3 || { echo 'mknod en échec'; rm -rf "$D"; exit 1; }
unshare --mount --propagation private bash "$V/dans-l-espace.sh" "$1" "$2"
code=$?
rm -rf "$D"
efface=$?
[ -e "$D" ] && reste=oui || reste=non
echo "code de l'essai=$code ; effacement du dossier=$efface ; dossier encore présent=$reste"
exit $code
