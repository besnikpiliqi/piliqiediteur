import pathlib, sys
S = pathlib.Path('/tmp/claude-0/s/776445562285/scratchpad/plan-parties/sortie/etablissement')

def rep(nom, old, new, n=1):
    p = S / nom
    t = p.read_text(encoding='utf-8')
    c = t.count(old)
    if c != n:
        sys.exit(f'{nom}: {c} occurrence(s) au lieu de {n} pour : {old[:90]!r}')
    p.write_text(t.replace(old, new), encoding='utf-8')

F = 'factures.md'
rep(F, "- Accès aux gestes de vente : le responsable, le vendeur, le propriétaire seulement là où il a coché « Je vends moi-même ici » (« Je facture moi-même ici » dans un cabinet), l'administrateur ou l'observateur seulement avec les autorisations de vente cochées (`comptes-et-equipe.md`:33, :38, :54 ; `tableau-de-bord.md`:13). Un vendeur ne voit que ses factures, sauf avec « voir celles de toute l'équipe » (`tableau-de-bord.md`:14).",
       "- Accès aux gestes de vente, propriétaire avec « Je vends moi-même ici » (« Je facture moi-même ici » dans un cabinet), vendeur limité à ses factures sans « voir celles de toute l'équipe » : section 5 et `factures.ecrans.md`, « Droits » (`comptes-et-equipe.md`:33, :38, :54 ; `tableau-de-bord.md`:13, :14).")
rep(F, "Liste, « Créer Facture », fiche, transformation, modèles répétés, « À émettre », bon de livraison, preuves, détaxe, régularisation, transmission et tâche de préparation des modèles : ce que chacun montre, ses codes d'écran, ses tuiles et ses index, `factures.ecrans.md`, « Écrans de la partie en bref ».",
       "Ce que montre chaque écran (liste, « Créer Facture », fiche, modèles, preuves, détaxe, transmission, tâche des modèles), ses codes, tuiles et index : `factures.ecrans.md`, « Écrans de la partie en bref ».")
rep(F, "- cahier/5 L83 (« quatre formules ») ne s'applique plus : le forfait et les fonctions de `abonnements-formules.md`:19 le remplacent ; aucune page de la partie ne nomme de formule (la « formule à prix unique » de E8.3 est une offre d'hébergement).",
       "- cahier/5 L83 (« quatre formules ») ne s'applique plus : `factures.ecrans.md`, « Fonctions et forfait ».")
print('principal 2 : fait')
