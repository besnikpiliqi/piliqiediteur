#!/bin/bash
set -u
V=/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/factures-verif-1
SQL=/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/factures-verif-1/essai-factures-avec-plans.sql
D=/dev/shm/pg-factures-verif-55122
B=/usr/lib/postgresql/18/bin
PORT=55122
mount --bind "$D/null" /dev/null || { echo 'montage de /dev/null en échec'; exit 90; }
runuser -u postgres -- "$B/initdb" -D "$D/data" -U postgres --auth=trust -E UTF8 --locale=C.UTF-8 > "$D/initdb.log" 2>&1 \
  || { echo 'initdb en échec'; tail -20 "$D/initdb.log"; exit 91; }
runuser -u postgres -- "$B/pg_ctl" -D "$D/data" -o "-p $PORT -k $D -c listen_addresses=''" -l "$D/serveur.log" -w start > /dev/null \
  || { echo 'démarrage en échec'; tail -20 "$D/serveur.log"; exit 92; }
arreter() {
  runuser -u postgres -- "$B/pg_ctl" -D "$D/data" -m fast -w stop > /dev/null 2>&1
  echo "arrêt de la grappe=$?"
  # plans de auto_explain : copie du journal du serveur (petit) avant l'effacement
  grep -E "Query Text:|Index Scan|Index Only Scan|Bitmap Index Scan|Seq Scan on (factures|lignes_facture)|  Sort" "$D/serveur.log" | grep -B1 -A0 -E "factures_jour_idx|factures_client_idx|lignes_facture_ordre_unique|factures_recherche_trgm_idx|Seq Scan on (factures|lignes_facture)" | cut -c1-260 | tail -400 > "$V/auto-explain-extrait.txt" 2>/dev/null
}
trap arreter EXIT
runuser -u postgres -- "$B/psql" -X -h "$D" -p "$PORT" -U postgres -d postgres -v ON_ERROR_STOP=1 -v sock="$D" -v port="$PORT" \
  < "$SQL" > "$V/essai-factures.sortie-plans.txt" 2>&1
rc=$?
echo "psql=$rc"
exit $rc
