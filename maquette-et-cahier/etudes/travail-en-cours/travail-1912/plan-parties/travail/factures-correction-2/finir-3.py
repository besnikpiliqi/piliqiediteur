"""Troisième passe sur sortie/etablissement/factures.md : taille du principal assemblé sous 36 000 caractères.
Les codes des écrans restent dans factures.ecrans.md (« Écrans de la partie en bref ») ; le rôle de chaque annexe des écrans
reste dit dans la ligne « Annexes »."""
S = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/sortie/etablissement/factures.md'
t = open(S, encoding='utf-8').read()


def r(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a[:90])
    t = t.replace(a, b)


r("Annexes : `factures.ecrans.md` (droits, 59 familles de boutons),",
  "Annexes : `factures.ecrans.md` (écrans en bref, droits, 59 familles de boutons : effet, droit, écriture, jeton, journal d'audit),")
r(" : `factures.ecrans.md` (droits, 59 familles : effet, droit, écriture, jeton, journal d'audit) et `factures.ecrans-2.md` (écrans, chaque écart de la maquette à côté de son écran).",
  " : `factures.ecrans.md` et `factures.ecrans-2.md`.")
r("Liste (E6.2, E9.3, F6.12, N26.20, N7.5 ; E26.5 au téléphone), « Créer Facture » (E4.4 et ses variantes), fiche (E6.3), transformation (N6.1), modèles répétés (N6.13, N6.14, N26.5), « À émettre » (N6.15), bon de livraison (N7.12, N7.13), preuves (N7.4), détaxe (N7.6), régularisation (N7.7), transmission (E9.3, C9.1, N9.7) et tâche de préparation des modèles : ce que chacun montre, ses tuiles et ses index, `factures.ecrans.md`, « Écrans de la partie en bref ».",
  "Liste, « Créer Facture », fiche, transformation, modèles répétés, « À émettre », bon de livraison, preuves, détaxe, régularisation, transmission et tâche de préparation des modèles : ce que chacun montre, ses codes d'écran, ses tuiles et ses index, `factures.ecrans.md`, « Écrans de la partie en bref ».")
r("21. Trou : décision de l'éditeur relayée dans la demande de ce tour, pas encore écrite dans les règles :",
  "21. Trou : décision de l'éditeur, pas encore dans les règles :")
open(S, 'w', encoding='utf-8').write(t)
print(len(t))
# Fait ensuite à la main (même session) : ligne « - » vide ôtée après le modèle TicketBordereauDetaxe (factures.donnees-2.md,
# reste de restructurer.py, rien de perdu) ; colonne proposée preparation_modele_repete_id ajoutée à la fiche factures.
