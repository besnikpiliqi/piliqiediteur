cd /tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur
for p in $(cat ../parties-finies.txt); do
  if [ -f parties/$p/outils/refaire.sh ]; then
    r=$(bash parties/$p/outils/refaire.sh 2>&1 | grep "RÉSULTAT" | tail -1)
  else
    python3 -I construire.py $p >/dev/null 2>&1
    r=$(python3 -I verifier.py $p 2>&1 | grep "RÉSULTAT" | tail -1)
  fi
  echo "$p $r"
done
python3 -I stabilite.py ../sauvegardes-moteur/avant-passe-0350 2>&1 | tail -5
