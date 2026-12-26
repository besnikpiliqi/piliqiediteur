#!/bin/bash
# Lance un script SQL d'essai (copie de l'essai du socle ou des annexes) sur une grappe PostgreSQL 18 jetable dans
# /dev/shm, sous postgres (runuser), puis l'arrête et efface son dossier. N'écrit que la sortie donnée.
# Usage : lancer_sql.sh <script.sql> <sortie.txt> <port> [nom de la base pour -v conn]
set -u
S=$1; O=$2; PORT=$3; BASE=${4:-essai_socle}
B=/usr/lib/postgresql/18/bin
R=$(mktemp -d /dev/shm/pg-corr2-XXXXXX)
chown postgres:postgres "$R"; chmod 700 "$R"
cp "$S" "$R/essai.sql"; chown postgres:postgres "$R/essai.sql"
runuser -u postgres -- $B/initdb -D "$R/data" -U postgres --auth=trust -E UTF8 --locale-provider=builtin --builtin-locale=C.UTF-8 > "$R/initdb.log" 2>&1
echo "initdb=$?"
runuser -u postgres -- $B/pg_ctl -D "$R/data" -o "-p $PORT -k $R -c listen_addresses=''" -l "$R/serveur.log" -w start > /dev/null
echo "demarrage=$?"
runuser -u postgres -- $B/psql -X -h "$R" -p "$PORT" -U postgres -d postgres -v ON_ERROR_STOP=1 \
  -v conn="host=$R port=$PORT dbname=$BASE" -f "$R/essai.sql" > "$O" 2>&1
echo "psql=$?"
runuser -u postgres -- $B/pg_ctl -D "$R/data" -m fast -w stop > /dev/null
echo "arret=$?"
grep -c "ERROR" "$R/serveur.log" | sed 's/^/erreurs_journal_serveur=/'
rm -rf "$R"
echo "effacement=$? ($R)"
