set -u
B=/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail
D=$B/pg-factures-correction
mount -t tmpfs -o size=3g,mode=0755 tmpfs $D || { echo 'montage en échec'; exit 1; }
chown postgres:postgres $D
mount -t tmpfs -o size=1m,mode=0755 tmpfs /mnt || { echo 'montage mnt en échec'; exit 1; }
mkdir /mnt/pg && mount --bind $D /mnt/pg
P=/mnt/pg
mknod -m 666 /mnt/null c 1 3 && mount --bind /mnt/null /dev/null || { echo 'null en échec'; exit 1; }
runuser -u postgres -- /usr/lib/postgresql/18/bin/initdb -D $P/data -U postgres --auth=trust -E UTF8 --locale=C.UTF-8 > $P/initdb.log 2>&1 || { echo initdb-echec; tail -5 $P/initdb.log; exit 1; }
runuser -u postgres -- /usr/lib/postgresql/18/bin/pg_ctl -D $P/data -o "-p 55481 -k $P -c listen_addresses=''" -l $P/serveur.log -w start > /dev/null || { echo demarrage-echec; tail -5 $P/serveur.log; exit 1; }
runuser -u postgres -- /usr/lib/postgresql/18/bin/psql -X -h $P -p 55481 -U postgres -d postgres -v ON_ERROR_STOP=1 < $B/essai-factures.sql > $B/correction-factures/essai-factures.sortie.txt 2>&1; echo "psql=$?"
runuser -u postgres -- /usr/lib/postgresql/18/bin/pg_ctl -D $P/data -m fast -w stop > /dev/null; echo "arret=$?"
