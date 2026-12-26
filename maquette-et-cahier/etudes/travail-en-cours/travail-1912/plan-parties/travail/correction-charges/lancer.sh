#!/bin/bash
# Grappe PostgreSQL 18 jetable dans un tmpfs privé (espace de noms de montage), serveur sous l'uid 1000
# d'un espace de noms d'utilisateur imbriqué ; ne touche pas aux droits de /tmp/claude-0.
# Usage : lancer.sh <script.sql> <sortie.txt>
set -u
T=/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/correction-charges
R=$T/pg-ram; B=/usr/lib/postgresql/18/bin; SQL=$(readlink -f "$1"); OUT=$(readlink -f "$2")
mkdir -p $R
cat > $T/interne.sh <<INTERNE
set -u
$B/initdb -D $R/data -U postgres --auth=trust -E UTF8 --locale=C.UTF-8 > $R/initdb.log 2>&1 || { echo 'initdb en échec'; tail -3 $R/initdb.log; exit 1; }
$B/pg_ctl -D $R/data -o "-p 55487 -k $R -c listen_addresses=''" -l $R/serveur.log -w start > /dev/null || { echo 'démarrage en échec'; tail -3 $R/serveur.log; exit 1; }
$B/psql -X -h $R -p 55487 -U postgres -d postgres -v ON_ERROR_STOP=1 -f $SQL > $R/sortie.txt 2>&1; echo "psql=\$?" >> $R/sortie.txt
$B/pg_ctl -D $R/data -m fast -w stop > /dev/null; echo "arret=\$?" >> $R/sortie.txt
cat $R/sortie.txt > /proc/self/fd/3
INTERNE
unshare --user --map-root-user --mount bash -c "mount -t tmpfs -o size=1g,mode=0777 tmpfs $R || { echo 'montage en échec'; exit 1; }; unshare --user --map-user=1000 --map-group=1000 bash $T/interne.sh 3>&1 >/dev/null" > "$OUT"
tail -3 "$OUT"
