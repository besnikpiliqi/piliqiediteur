#!/bin/bash
# Essai du SQL de etablissement/factures sur une grappe PostgreSQL 18 jetable, en mémoire seulement.
# Dossier de la grappe : /dev/shm/pg-factures-55112 (créé ici, effacé à la fin) ; port 55112 ; sortie dans ce dossier.
set -u
W=/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/factures-correction-2/tour-4
D=/dev/shm/pg-factures-55112
if [ -e "$D" ]; then echo "dossier $D déjà présent : rien n'est lancé"; exit 1; fi
mkdir -m 0755 "$D" && chown postgres:postgres "$D" || { echo 'création du dossier en échec'; exit 1; }
# /dev/null n'est pas inscriptible par postgres dans ce conteneur : un /dev/null propre à l'essai, monté dans un
# espace de montage privé (unshare), ne touche pas celui des autres programmes.
mknod -m 666 "$D/null" c 1 3 || { echo 'mknod en échec'; rm -rf "$D"; exit 1; }
unshare --mount --propagation private bash "$W/dans-l-espace.sh"
code=$?
rm -rf "$D"
efface=$?
[ -e "$D" ] && reste=oui || reste=non
echo "code de l'essai=$code ; effacement du dossier=$efface ; dossier encore présent=$reste"
exit $code
