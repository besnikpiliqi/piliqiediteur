#!/bin/bash
# Lance la grappe jetable, passe le script d'essai, garde la sortie, arrête la grappe.
# /tmp/claude-0 repasse en 700 entre deux appels (et d'autres essais peuvent le refermer
# pendant celui-ci) : on rouvre le passage juste avant chaque geste sur la grappe.
set -u
T=/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail
D=$T/pg-charges
B=/usr/lib/postgresql/18/bin
chmod o+x /tmp/claude-0
runuser -u postgres -- $B/pg_ctl -D $D/data -o "-p 55471 -k $D -c listen_addresses=''" -l $D/serveur.log -w start >/dev/null
chmod o+x /tmp/claude-0
$B/psql -h $D -p 55471 -U postgres -d postgres -X -v ON_ERROR_STOP=1 -f "$1" > "$2" 2>&1
echo "code de sortie de psql : $?" >> "$2"
chmod o+x /tmp/claude-0
runuser -u postgres -- $B/pg_ctl -D $D/data -m fast -w stop >/dev/null
chmod o-x /tmp/claude-0
