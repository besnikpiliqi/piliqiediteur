#!/bin/bash
set -u
W=/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/factures-correction-2/tour-4
D=/dev/shm/pg-factures-55112
B=/usr/lib/postgresql/18/bin
PORT=55112
mount --bind "$D/null" /dev/null || { echo 'montage de /dev/null en échec'; exit 90; }
runuser -u postgres -- "$B/initdb" -D "$D/data" -U postgres --auth=trust -E UTF8 --locale=C.UTF-8 > "$D/initdb.log" 2>&1 \
  || { echo 'initdb en échec'; tail -20 "$D/initdb.log"; exit 91; }
runuser -u postgres -- "$B/pg_ctl" -D "$D/data" -o "-p $PORT -k $D -c listen_addresses=''" -l "$D/serveur.log" -w start > /dev/null \
  || { echo 'démarrage en échec'; tail -20 "$D/serveur.log"; exit 92; }
arreter() {
  runuser -u postgres -- "$B/pg_ctl" -D "$D/data" -m fast -w stop > /dev/null 2>&1
  echo "arrêt de la grappe=$?"
}
trap arreter EXIT
runuser -u postgres -- "$B/psql" -X -h "$D" -p "$PORT" -U postgres -d postgres -v ON_ERROR_STOP=1 -v sock="$D" -v port="$PORT" \
  < "$W/essai-factures.sql" > "$W/essai-factures.sortie.txt" 2>&1
rc=$?
echo "psql=$rc"
exit $rc
