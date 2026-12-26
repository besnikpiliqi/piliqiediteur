#!/bin/bash
# Essai SQL de societe/charges sur une grappe PostgreSQL 18 jetable en mémoire (/dev/shm), port 55111.
set -u
B=/usr/lib/postgresql/18/bin
G=/dev/shm/charges-correction-4-pg
T=/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/charges-correction-2
PORT=55111
if [ -e "$G" ]; then echo "dossier $G déjà présent : arrêt"; exit 2; fi
if ss -ltn 2>/dev/null | grep -q ":$PORT "; then echo "port $PORT occupé : arrêt"; exit 2; fi
mkdir -p "$G" && chown postgres:postgres "$G" && chmod 700 "$G"
runuser -u postgres -- $B/initdb -D "$G/data" -A trust -U postgres --locale=C.UTF-8 -E UTF8 > "$T/tour3/initdb.log" 2>&1; echo "initdb=$?"
runuser -u postgres -- $B/pg_ctl -D "$G/data" -o "-p $PORT -k $G -c listen_addresses=''" -l "$G/serveur.log" -w start > /dev/null 2>&1; echo "demarrage=$?"
runuser -u postgres -- $B/psql -X -h "$G" -p $PORT -U postgres -d postgres < "$T/essai-charges-2.sql" > "$G/sortie.txt" 2>&1
CODE=$?
cp "$G/sortie.txt" "$T/essai-charges-2.sortie.txt"
echo "psql=$CODE" >> "$T/essai-charges-2.sortie.txt"
runuser -u postgres -- $B/pg_ctl -D "$G/data" -m immediate -w stop > /dev/null 2>&1; ARRET=$?
echo "arret=$ARRET" >> "$T/essai-charges-2.sortie.txt"
cp "$G/serveur.log" "$T/tour3/serveur-fin.log" 2>/dev/null
rm -rf "$G"; EFFACE=$?
echo "efface=$EFFACE" >> "$T/essai-charges-2.sortie.txt"
echo "psql=$CODE arret=$ARRET efface=$EFFACE"
test ! -e "$G" && echo "dossier $G absent"
