#!/bin/bash
# Crée la base de $TABLES_OUT/base.sql sur une grappe PostgreSQL 18 jetable, la contrôle, puis l'efface.
set -u
O=${TABLES_OUT:-/dev/shm/tables}
B=/usr/lib/postgresql/18/bin
D=$(mktemp -d /dev/shm/pg-tables-XXXXXX)
cp $O/base.sql $O/controles.sql "$D/"; chown -R postgres:postgres "$D"; chmod 700 "$D"
pg() { runuser -u postgres -- "$@"; }
pg $B/initdb -D "$D/data" -U postgres --auth=trust -E UTF8 --locale-provider=builtin --builtin-locale=C.UTF-8 > /dev/null 2>&1
pg $B/pg_ctl -D "$D/data" -o "-k $D -c listen_addresses='' -c fsync=off" -l "$D/serveur.log" -w start > /dev/null
pg $B/psql -X -q -h "$D" -U postgres -d postgres -f "$D/base.sql" > $O/creation.txt 2>&1
pg $B/psql -X -q -At -h "$D" -U postgres -d postgres -f "$D/controles.sql" > $O/controles.txt 2>&1
pg $B/pg_ctl -D "$D/data" -m immediate -w stop > /dev/null
rm -rf "$D"
echo "erreurs de création : $(grep -c 'ERROR' $O/creation.txt)"
grep 'ERROR' $O/creation.txt | sed 's/^psql:[^:]*://' | head -60
head -40 $O/controles.txt
