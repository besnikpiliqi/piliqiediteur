set -u
# Espace de noms de montage privé : rien n'est visible hors de lui.
mount -t tmpfs -o size=3g,mode=0755 tmpfs /tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/pg-relecture-factures || { echo 'montage en échec'; exit 1; }
chown postgres:postgres /tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/pg-relecture-factures
mount -t tmpfs -o size=1m,mode=0755 tmpfs /mnt || { echo 'montage mnt en échec'; exit 1; }
mkdir /mnt/pg && mount --bind /tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/pg-relecture-factures /mnt/pg
P=/mnt/pg
mknod -m 666 /mnt/null c 1 3 && mount --bind /mnt/null /dev/null || { echo 'null en échec'; exit 1; }
runuser -u postgres -- /usr/lib/postgresql/18/bin/initdb -D $P/data -U postgres --auth=trust -E UTF8 --locale=C.UTF-8 > $P/initdb.log 2>&1 || { echo initdb-echec; tail -5 $P/initdb.log; exit 1; }
runuser -u postgres -- /usr/lib/postgresql/18/bin/pg_ctl -D $P/data -o "-p 55473 -k $P -c listen_addresses=''" -l $P/serveur.log -w start > /dev/null || { echo demarrage-echec; tail -5 $P/serveur.log; exit 1; }
runuser -u postgres -- /usr/lib/postgresql/18/bin/psql -X -h $P -p 55473 -U postgres -d postgres -v ON_ERROR_STOP=1 < /tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/relecture-factures/essai-rejoue.sql > /tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/relecture-factures/essai-rejoue.sortie.txt 2>&1; echo "psql=$?"
if [ -f /tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/relecture-factures/complements.sql ]; then runuser -u postgres -- /usr/lib/postgresql/18/bin/psql -X -h $P -p 55473 -U postgres -d postgres < /tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/relecture-factures/complements.sql > /tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/relecture-factures/complements.sortie.txt 2>&1; echo "complements=$?"; fi
runuser -u postgres -- /usr/lib/postgresql/18/bin/pg_ctl -D $P/data -m fast -w stop > /dev/null; echo "arret=$?"
