#!/bin/bash
# Relance, par le vérificateur, de l'essai du correcteur (essai.sql copié tel quel) sur une grappe PostgreSQL 18
# jetable dans /dev/shm, port 55123, sous postgres par runuser ; /dev/null privé dans un espace de noms de montage
# (même méthode que le correcteur) ; la grappe s'arrête et son dossier s'efface à la fin.
set -u
T=/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/tableau-de-bord-verif-1
B=/usr/lib/postgresql/18/bin
D=/dev/shm/pg-tableau-de-bord-verif-55123
P=55123
rm -rf "$D"; mkdir -p "$D"; chown postgres:postgres "$D"; chmod 700 "$D"
mknod -m 666 "$D/null" c 1 3
cd /dev/shm
unshare --mount --propagation private bash -s <<INTERNE
set -u
mount --bind $D/null /dev/null || { echo "montage=échec"; exit 1; }
runuser -u postgres -- $B/initdb -D $D/data -U postgres --auth=trust -E UTF8 --locale=C.UTF-8 > $T/initdb.log 2>&1 || { echo "initdb=échec"; tail -5 $T/initdb.log; exit 1; }
runuser -u postgres -- $B/pg_ctl -D $D/data -o "-p $P -k $D -c listen_addresses='' -c shared_buffers=512MB -c work_mem=32MB -c maintenance_work_mem=256MB -c fsync=off -c synchronous_commit=off -c full_page_writes=off -c max_wal_size=4GB" -l $D/serveur.log -w start > $T/pg_ctl.log 2>&1 || { echo "demarrage=échec"; tail -5 $D/serveur.log; exit 1; }
runuser -u postgres -- $B/psql -X -h $D -p $P -U postgres -d postgres -v ON_ERROR_STOP=1 < $T/essai.sql > $T/essai.sortie.txt 2>&1
echo "psql=\$?"
runuser -u postgres -- $B/pg_ctl -D $D/data -m fast -w stop >> $T/pg_ctl.log 2>&1
echo "arret=\$?"
INTERNE
echo "espace=$?"
rm -rf "$D"
echo "efface=$? ; reste=$(ls -d $D 2>/dev/null | wc -l)"
