#!/bin/bash
# Lance l'essai sur une grappe PostgreSQL 18 jetable, puis l'arrête.
# La grappe vit dans un tmpfs monté sur pg-factures-ram, dans un espace de noms de montage privé : elle n'occupe pas
# le disque (plein), seule la sortie de l'essai s'y écrit, et le tmpfs disparaît avec l'espace de noms.
# Le serveur tourne sous l'uid 1000 d'un espace de noms d'utilisateur imbriqué : PostgreSQL refuse de tourner en root.
set -u
T=/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail; R=$T/pg-factures-ram; B=/usr/lib/postgresql/18/bin
mkdir -p $R
cat > $T/pg-factures-ram.interne.sh <<INTERNE
set -u
$B/initdb -D $R/data -U postgres --auth=trust -E UTF8 --locale=C.UTF-8 > $R/initdb.log 2>&1 || { echo 'initdb en échec'; tail -3 $R/initdb.log; exit 1; }
$B/pg_ctl -D $R/data -o "-p 55441 -k $R -c listen_addresses=''" -l $R/serveur.log -w start > /dev/null || { echo 'démarrage en échec'; tail -3 $R/serveur.log; exit 1; }
$B/psql -X -h $R -p 55441 -U postgres -d postgres -v ON_ERROR_STOP=1 -f $T/essai-factures.sql > $T/essai-factures.sortie.txt 2>&1; echo "psql=\$?"
$B/pg_ctl -D $R/data -m fast -w stop > /dev/null; echo "arret=\$?"
INTERNE
unshare --user --map-root-user --mount bash -c "mount -t tmpfs -o size=3g,mode=0700 tmpfs $R || { echo 'montage en échec'; exit 1; }; unshare --user --map-user=1000 --map-group=1000 bash $T/pg-factures-ram.interne.sh"
