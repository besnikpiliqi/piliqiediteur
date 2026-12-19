#!/bin/bash
# Images d'avant et d'après de l'essai de la passe C : dessin-26b/outils/cap.js (même capture et mêmes alertes que les lots,
# 1 280 et 390 px, clair et sombre, page entière) sur passe-c/essai/pages/{avant,apres}/<dossier>/, page par page (une reprise
# si Chromium échoue), images en webp dans passe-c/essai/images/{avant,apres}/<dossier>/, journal des alertes de cap.js dans
# passe-c/essai/capture.log et rapport de chaque page dans <dossier>/rapport-<page>.json.
# usage : capturer_essai.sh [dossier de l'essai, par défaut passe-c/essai]
E=${1:-/tmp/claude-0/s/776445562285/scratchpad/etude-v/passe-c/essai}
CAP=/tmp/claude-0/s/776445562285/scratchpad/dessin-26b/outils/cap.js
for etat in avant apres; do
  for d in "$E/pages/$etat"/*/; do
    d=${d%/}; dn=$(basename "$d")
    out="$E/images/$etat/$dn"
    mkdir -p "$out"
    for f in "$d"/*.html; do
      nom=$(basename "$f" .html)
      if [ -f "$out/rapport-$nom.json" ]; then continue; fi
      echo "== $etat $dn/$nom"
      if [ "$nom" = index ]; then
        # galerie : trop haute pour une capture de page entière ; vue du haut de la page, ses alertes viennent de la mesure
        node /tmp/claude-0/s/776445562285/scratchpad/etude-v/passe-c/outils/galerie_vue.js "$f" "$out" && echo '{"index":[]}' > "$out/rapport-index.json"
      else
        ok=0
        for essai in 1 2; do
        if (cd /tmp/claude-0/s/776445562285/scratchpad/dessin-26b/outils && node "$CAP" "$d" "$out" "$nom" 2>&1); then ok=1; break; fi
        echo "   reprise ($essai) $nom"
      done
      [ $ok = 1 ] && mv "$out/rapport.json" "$out/rapport-$nom.json" || echo "   ÉCHEC DE CAPTURE $etat $dn/$nom"
      fi
      python3 -I -c "
import sys, os
from PIL import Image
d = sys.argv[1]
for f in sorted(os.listdir(d)):
    if f.endswith('.png'):
        im = Image.open(os.path.join(d, f)).convert('RGB')
        im.save(os.path.join(d, f[:-4] + '.webp'), 'WEBP', quality=72, method=4)
        os.remove(os.path.join(d, f))
" "$out"
    done
  done
done
echo fini-capture
