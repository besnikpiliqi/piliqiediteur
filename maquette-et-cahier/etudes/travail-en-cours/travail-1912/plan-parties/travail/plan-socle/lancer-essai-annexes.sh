#!/bin/bash
# Lance l'essai des blocs SQL des annexes de commun/tables-de-la-base (essai-annexes.sql, construit par
# outils/essai_annexes.py) sur une grappe PostgreSQL 18 jetable dans /dev/shm, sous l'utilisateur postgres (runuser),
# puis l'arrête et efface son dossier. Rend les codes de sortie et le nombre d'erreurs.
set -u
T=/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/plan-socle
B=/usr/lib/postgresql/18/bin
PORT=${PORT:-55282}
R=$(mktemp -d /dev/shm/pg-annexes-XXXXXX)
chown postgres:postgres "$R"
chmod 700 "$R"
cp "$T/essai-annexes.sql" "$R/essai-annexes.sql"
chown postgres:postgres "$R/essai-annexes.sql"
runuser -u postgres -- $B/initdb -D "$R/data" -U postgres --auth=trust -E UTF8 --locale-provider=builtin --builtin-locale=C.UTF-8 > "$R/initdb.log" 2>&1
echo "initdb=$?"
runuser -u postgres -- $B/pg_ctl -D "$R/data" -o "-p $PORT -k $R -c listen_addresses=''" -l "$R/serveur.log" -w start > /dev/null
echo "demarrage=$?"
runuser -u postgres -- $B/psql -X -h "$R" -p "$PORT" -U postgres -d postgres -v ON_ERROR_STOP=1 \
  -f "$R/essai-annexes.sql" > "$T/essai-annexes.sortie.txt" 2>&1
echo "psql=$?"
runuser -u postgres -- $B/pg_ctl -D "$R/data" -m fast -w stop > /dev/null
echo "arret=$?"
grep -c "ERROR" "$R/serveur.log" | sed 's/^/erreurs_journal_serveur=/'
grep -c "ERROR" "$T/essai-annexes.sortie.txt" | sed 's/^/erreurs_sortie=/'
rm -rf "$R"
echo "effacement=$? ($R)"
