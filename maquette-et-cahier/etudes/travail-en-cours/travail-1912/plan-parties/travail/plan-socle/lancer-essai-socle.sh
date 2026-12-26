#!/bin/bash
# Lance l'essai du socle de la base (commun/tables-de-la-base) sur une grappe PostgreSQL 18 jetable dans /dev/shm,
# sous l'utilisateur postgres (runuser), puis l'arrête et efface son dossier. Rend les codes de sortie.
set -u
T=/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/plan-socle
B=/usr/lib/postgresql/18/bin
PORT=${PORT:-55237}
R=$(mktemp -d /dev/shm/pg-socle-XXXXXX)
chown postgres:postgres "$R"
chmod 700 "$R"
cp "$T/essai-socle.sql" "$R/essai-socle.sql"
chown postgres:postgres "$R/essai-socle.sql"
runuser -u postgres -- $B/initdb -D "$R/data" -U postgres --auth=trust -E UTF8 --locale-provider=builtin --builtin-locale=C.UTF-8 > "$R/initdb.log" 2>&1
echo "initdb=$?"
runuser -u postgres -- $B/pg_ctl -D "$R/data" -o "-p $PORT -k $R -c listen_addresses=''" -l "$R/serveur.log" -w start > /dev/null
echo "demarrage=$?"
runuser -u postgres -- $B/psql -X -h "$R" -p "$PORT" -U postgres -d postgres -v ON_ERROR_STOP=1 \
  -v conn="host=$R port=$PORT dbname=essai_socle" -f "$R/essai-socle.sql" > "$T/essai-socle.sortie.txt" 2>&1
echo "psql=$?"
runuser -u postgres -- $B/pg_ctl -D "$R/data" -m fast -w stop > /dev/null
echo "arret=$?"
grep -c "will be truncated" "$R/serveur.log" | sed 's/^/noms_tronques_journal_serveur=/'
rm -rf "$R"
echo "effacement=$? ($R)"
