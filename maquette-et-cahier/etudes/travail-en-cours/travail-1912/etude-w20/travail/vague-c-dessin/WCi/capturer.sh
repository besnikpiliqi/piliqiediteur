#!/bin/bash
# Capture les 20 pages du lot, série par série ; s'arrête sous 1,5 Go libres sur /tmp.
SC=/tmp/claude-0/s/776445562285/scratchpad
cd $SC/maquette/maquette-et-cahier/en-cours
libre() { [ $(df --output=avail -k /tmp | tail -1) -gt 1572864 ] || { echo "ARRÊT : moins de 1,5 Go libres sur /tmp"; exit 1; }; }
serie() { libre; bash $SC/dessin-1d/outils/cap-lot.sh ECH-WCi "$@"; }
serie images-module-1d images-module-24-N24.1-abonnement-cabinet-espace-du-cabinet images-module-24-E24.9-conditions-generales-abonnement images-module-24-E24.9-conditions-changent-prix WC10-email-depart-du-cabinet WC11-avis-du-depart-chez-le-client WC12-date-du-depart-la-ou-un-lien-naitrait WC13-reactivation-refusee-depart-en-cours
serie images-module-24 N24.1-abonnement-cabinet-espace-du-cabinet N24.1-onglet-factures-piliqi-cabinet-exemple N24.9-apercu-pdf-version-conditions-generales N24.1-fenetre-resilier-abonnement-cabinet-exemple N24.1-fenetre-resilier-abonnement-cabinet-exemple-apres
serie images-module-2b N24.9-apercu-pdf-conditions-generales-version-03-12-20 N24.9-apercu-pdf-version-acceptee-conditions-generales
serie images-module-2 A1-inscription-type A1-inscription-type-choisi A1-inscription-type-refus A2-cabinet-code A2-inscription-cabinet A3-inscription-proprietaire
