#!/bin/bash
# Copie chaque fichier donné (chemin relatif au plan) dans retires/plan-finitions/, même chemin relatif, s'il n'y est
# pas déjà ; dit pour chacun « copié » ou « déjà là ». Un fichier qui n'existe pas encore (nouveau) est dit « nouveau ».
P=/tmp/claude-0/s/776445562285/scratchpad/plan-parties
R=/tmp/claude-0/s/776445562285/scratchpad/retires/plan-finitions
for f in "$@"; do
  if [ ! -e "$P/$f" ]; then echo "nouveau : $f"; continue; fi
  if [ -e "$R/$f" ]; then echo "déjà là : $f"; continue; fi
  mkdir -p "$(dirname "$R/$f")" && cp -a "$P/$f" "$R/$f" && echo "copié : $f"
done
