# Éléments à décider · partie 2d

101 éléments à décider en 17 gestes distincts (clé = `zone|libellé|data-a`, ou `menu|compte|libellé`).
Une décision de règle (`regles`) par clé règle tous les éléments de la clé ; une décision d'élément (`elements`) règle un seul élément.

## `menu|CD Claire D. Propriétaire du cabinet|ca cabinet exemple siren` · 22 élément(s) · 22 page(s)
- motif : menu : aucune page ne porte ce libellé comme entrée active (écran peut-être dessiné sous un autre nom)
- premier : `VC1-verification-cabinet-v2` #4 « CA Cabinet Exemple SIREN 009 900 119 »

## `menu|CD Claire D. Propriétaire du cabinet|nouveau dossier` · 22 élément(s) · 22 page(s)
- motif : menu : aucune page ne porte ce libellé comme entrée active (écran peut-être dessiné sous un autre nom)
- premier : `VC1-verification-cabinet-v2` #20 « Nouveau dossier »

## `menu|CD Claire D. Propriétaire du cabinet|règles fiscales veille et mises à jour` · 22 élément(s) · 22 page(s)
- motif : menu : aucune page ne porte ce libellé comme entrée active (écran peut-être dessiné sous un autre nom)
- premier : `VC1-verification-cabinet-v2` #33 « Règles fiscales 2027.4 Veille et mises à jour »

## `contenu|déclarer l’inscription|` · 9 élément(s) · 9 page(s)
- motif : résultat à nommer
- premier : `VC3-courrier-attente` #40 « Déclarer l’inscription »
  - suggestion : `VC4-declarer` (1.0) · Déclarer l’inscription à l’Ordre
  - suggestion : `VC4-ordre-a-declarer` (1.0) · Vérification du cabinet · inscription à déclarer
  - suggestion : `VC7-membre-a-declarer` (1.0) · Vérification du cabinet · membre, inscription à déclarer

## `contenu|valider|` · 6 élément(s) · 6 page(s)
- motif : résultat à nommer
- premier : `VC3-courrier-attente` #36 « Valider »

## `contenu|déposer des pièces pour l’éditeur|` · 3 élément(s) · 3 page(s)
- motif : résultat à nommer
- premier : `VC3-courrier-epuise` #37 « Déposer des pièces pour l’éditeur »
  - suggestion : `VC3-depot-de-pieces` (1.0) · Vérification du cabinet · dépôt de pièces
  - suggestion : `VC4-ordre-introuvable` (0.67) · Vérification du cabinet · inscription introuvable
  - suggestion : `VC3-courrier-attente` (0.33) · Vérification du cabinet · courrier en attente

## `contenu|corriger|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `VC4-ordre-introuvable` #37 « Corriger »
  - suggestion : `VC4-modifier` (1.0) · Vérification du cabinet · modifier la déclaration

## `contenu|demander un nouveau courrier|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `VC3-code-expire-bientot` #37 « Demander un nouveau courrier »
  - suggestion : `VC3-courrier-epuise` (1.0) · Vérification du cabinet · courrier épuisé
  - suggestion : `VC3-nouveau-courrier` (1.0) · Vérification du cabinet · nouveau courrier
  - suggestion : `VC3-courrier-attente` (0.67) · Vérification du cabinet · courrier en attente

## `contenu|déposer l’attestation|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `VC4-ordre-introuvable` #38 « Déposer l’attestation »
  - suggestion : `VC4-attestation` (1.0) · Vérification du cabinet · déposer l’attestation
  - suggestion : `VC2-verification-cabinet-69-20Y-attestation` (0.5) · Vérification du cabinet · 69.20Y et attestation
  - suggestion : `VC3-depot-de-pieces` (0.5) · Vérification du cabinet · dépôt de pièces

## `contenu|modifier|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `VC4-ordre-en-attente` #37 « Modifier »
  - suggestion : `VC4-modifier` (1.0) · Vérification du cabinet · modifier la déclaration

## `menu|PR Paul R. Membre du cabinet|ca cabinet exemple siren` · 2 élément(s) · 2 page(s)
- motif : menu : aucune page ne porte ce libellé comme entrée active (écran peut-être dessiné sous un autre nom)
- premier : `VC7-membre-a-declarer` #4 « CA Cabinet Exemple SIREN 009 900 119 »

## `menu|PR Paul R. Membre du cabinet|règles fiscales veille et mises à jour` · 2 élément(s) · 2 page(s)
- motif : menu : aucune page ne porte ce libellé comme entrée active (écran peut-être dessiné sous un autre nom)
- premier : `VC7-membre-a-declarer` #27 « Règles fiscales 2027.4 Veille et mises à jour »

## `fenetre|déclarer|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `VC4-declarer` #40 « Déclarer »
  - suggestion : `VC4-ordre-a-declarer` (1.0) · Vérification du cabinet · inscription à déclarer
  - suggestion : `VC7-membre-a-declarer` (1.0) · Vérification du cabinet · membre, inscription à déclarer

## `fenetre|déposer la pièce|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `VC3-depot-de-pieces` #42 « Déposer la pièce »
  - suggestion : `VC3-piece-deposee` (0.5) · Vérification du cabinet · pièce déposée
  - suggestion : `VC4-attestation` (0.5) · Vérification du cabinet · déposer l’attestation
  - suggestion : `VC4-ordre-introuvable` (0.5) · Vérification du cabinet · inscription introuvable

## `fenetre|déposer l’attestation|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `VC4-attestation` #41 « Déposer l’attestation »
  - suggestion : `VC4-ordre-introuvable` (1.0) · Vérification du cabinet · inscription introuvable
  - suggestion : `VC2-verification-cabinet-69-20Y-attestation` (0.5) · Vérification du cabinet · 69.20Y et attestation
  - suggestion : `VC3-depot-de-pieces` (0.5) · Vérification du cabinet · dépôt de pièces

## `fenetre|enregistrer|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `VC4-modifier` #40 « Enregistrer »

## `fenetre|envoyer un nouveau courrier|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `VC3-nouveau-courrier` #43 « Envoyer un nouveau courrier »
  - suggestion : `VC3-code-expire-bientot` (0.67) · Vérification du cabinet · code qui expire bientôt
  - suggestion : `VC3-courrier-attente` (0.67) · Vérification du cabinet · courrier en attente
  - suggestion : `VC3-courrier-epuise` (0.67) · Vérification du cabinet · courrier épuisé
