#!/bin/bash
# Vérificateur 3 : relance l'essai du correcteur sur une grappe jetable en mémoire, port 55121,
# puis chaque complement*.sql de ce dossier sur la base laissée par l'essai.
set -u
B=/usr/lib/postgresql/18/bin
G=/dev/shm/charges-verif-3-pg
S=/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/charges-correction-2/essai-charges-2.sql
T=/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/charges-verif-3
PORT=55121
if [ -e "$G" ]; then echo "dossier $G déjà présent : arrêt"; exit 2; fi
if grep -qi ":D7B1 " /proc/net/tcp /proc/net/tcp6 2>/dev/null; then echo "port $PORT occupé : arrêt"; exit 2; fi
md5sum "$S" > "$T/essai.md5"
mkdir -p "$G" && chown postgres:postgres "$G" && chmod 700 "$G"
runuser -u postgres -- $B/initdb -D "$G/data" -A trust -U postgres --locale=C.UTF-8 -E UTF8 > "$T/initdb.log" 2>&1; INIT=$?
runuser -u postgres -- $B/pg_ctl -D "$G/data" -o "-p $PORT -k $G -c listen_addresses=''" -l "$G/serveur.log" -w start > /dev/null 2>&1; START=$?
runuser -u postgres -- $B/psql -X -h "$G" -p $PORT -U postgres -d postgres < "$S" > "$T/essai.sortie.txt" 2>&1
CODE=$?
COMP=""
for CF in "$T"/complement*.sql; do
  B2=$(basename "$CF" .sql)
  runuser -u postgres -- $B/psql -X -h "$G" -p $PORT -U postgres -d essai_charges < "$CF" > "$T/$B2.sortie.txt" 2>&1
  COMP="$COMP $B2=$?"
done
runuser -u postgres -- $B/pg_ctl -D "$G/data" -m immediate -w stop > /dev/null 2>&1; ARRET=$?
rm -rf "$G"; EFFACE=$?
echo "initdb=$INIT demarrage=$START psql=$CODE$COMP arret=$ARRET efface=$EFFACE" | tee "$T/codes.txt"
test ! -e "$G" && echo "dossier $G absent" | tee -a "$T/codes.txt"
