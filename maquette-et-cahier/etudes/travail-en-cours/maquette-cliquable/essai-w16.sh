cd /tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur
for p in $(cat ../parties-finies.txt); do
  python3 -I inventaire.py $p >/dev/null 2>&1
  python3 -I construire.py $p > /tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/w16-c-$p.txt 2>&1
  r=$(python3 -I verifier.py $p 2>&1 | grep -E "RÉSULTAT|à décider|erreur" | tr '\n' ' ' | cut -c1-300)
  ad=$(grep -c '^### \|^- ' parties/$p/a-decider.md 2>/dev/null)
  echo "$p | $r"
done
python3 -I stabilite.py ../sauvegardes-moteur/avant-w16 2>&1 | tail -80
