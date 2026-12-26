cd /tmp/claude-0/s/776445562285/scratchpad/is-societe
F=""; for f in images-module-10-N10.12-*.html; do F="$F $PWD/$f@1280 $PWD/$f@390"; done
NODE_PATH=$(npm root -g) timeout 100 node cap.js /dev/shm/is $F
