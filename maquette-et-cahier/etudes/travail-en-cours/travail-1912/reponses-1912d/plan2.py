import sys
from pathlib import Path
P = Path('/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/5-plan-de-construction.md')
t = P.read_text(encoding='utf-8')
def bloc(lot):
    i = t.index(f"#### {lot} ")
    j = t.index("\n#### ", i + 5)
    return i, j
# L82 Écrans
i, j = bloc("L82")
b = t[i:j]
deb = b.index("- **Écrans** : ")
fin = b.index("\n", deb)
ecrans82 = ("- **Écrans** : N23.1 « Paiement en ligne » d'un établissement, qui ne lit que l'état du compte (non branché, en attente de vérification, branché, à reconnecter, en erreur, coupé, coupé d'office, débranché, vue du responsable ; l'écran dit « Connecté ») ; "
            "N23.3 (page publique du lien, avec le choix des traceurs de Stripe avant « Payer » et la page après « Refuser » ou « Accepter », et page du prestataire) ; N23.4 (retour) ; "
            "N23.5 « Intégrations » de l'espace de la société (propriétaire, administrateur), où le compte se connecte, se coupe et se reconnecte ; N23.7 ; "
            "N23.8 (compte de la société, connecté, non connecté et depuis un poste reconnu, et ses fenêtres : connecter, couper, double authentification) ; N23.9 ; N23.10 ; "
            "N23.11 (retour de Stripe Connect : confirmer le compte, nom différent, compte refusé, connexion qui n'a pas abouti) ; N23.12 (compte d'un établissement) ; N23.13 (contre-passer un paiement en ligne) ; "
            "E23.1 à E23.11 ; EM23.1 à EM23.3 ; F23.1 ; R23.1 ; R23.2 (`images-module-23/`, et les pages à part que disent `images-module-1d/LISEZMOI-ECH-W7.md`, `LISEZMOI-ECH-W8.md` et `LISEZMOI-ECH-W9.md`). "
            "Les lots W7, W8 et W9 de l'étude ont repris ces écrans pour Stripe Connect et pour stripe.js (S257, S257-Q2) : N23.2 « Notifications », les fenêtres de N23.6 et trois pages de N23.1 (poste reconnu, société suspendue, versements) sont retirés et ne se codent pas ; des noms de fichiers gardent « branche », l'écran dit « connecté », et le code suit les règles.")
b = b[:deb] + ecrans82 + b[fin:]
a = " « Attend l'écran de la maquette : connexion du compte Stripe par Stripe Connect (à dessiner) ». « Attend l'écran de la maquette : choix des traceurs de Stripe sur la page du lien (à dessiner, S257-Q2) »."
assert b.count(a) == 1
b = b.replace(a, "")
t = t[:i] + b + t[j:]
# L10 Écrans
a = "  - la partie fiscale de 100 « Identité et paramètres fiscaux ».\n- **Ce que le lot écrit** : régime, parmi les cinq de TA"
assert t.count(a) == 1
t = t.replace(a, "  - la partie fiscale de 100 « Identité et paramètres fiscaux » ;\n  - N3.12, fenêtre « Régime d'imposition des bénéfices » (`images-module-03/`), et les paramètres fiscaux d'une entreprise individuelle au régime micro (`images-module-1d/images-module-03-E3.1-parametres-fiscaux-micro-entrepreneur.html`), dessinés par le lot W8 de l'étude (S067).\n- **Ce que le lot écrit** : régime, parmi les cinq de TA")
# L105
E = [
 ("N11.14 « Bilan d'ouverture » (`images-module-11/`) ; à dessiner : la sortie du micro (lot W7 de l'étude, en cours).",
  "N11.14 « Bilan d'ouverture » et sa page après le micro, N11.1 (tenue, sortie du micro), N11.15 (« À faire » du plafond du micro), N11.16 « Livre-journal des recettes et des dépenses » et N11.17 « Registre des immobilisations et des amortissements » (BNC au réel) (`images-module-11/`), repris ou dessinés par le lot W8 de l'étude (`images-module-1d/LISEZMOI-ECH-W8.md`)."),
 ("navigateur : chaque geste de N11.13, N11.14 et de la sortie du micro.",
  "navigateur : chaque geste de N11.1 (sortie du micro), C11.6 et N11.13 à N11.17."),
 ("- **Marques** : « Attend l'écran de la maquette : sortie du micro (lot W7, en cours d'étude) ».",
  "- **Marques** : aucune (la sortie du micro est dessinée par le lot W8 de l'étude)."),
 ("Restent à dessiner : la connexion du compte Stripe par Stripe Connect et le choix des traceurs de Stripe sur la page du lien (L82), la sortie du micro (L105, lot W7 de l'étude, en cours) et les pages légales (L110).",
  "Reste à dessiner : les pages légales (L110) ; la connexion du compte Stripe par Stripe Connect et le choix des traceurs de Stripe (L82), et la sortie du micro (L105), sont dessinés par les lots W7, W8 et W9 de l'étude."),
 ("Relevé des lots : L81, retiré, n'attend plus rien ; L82 attend aussi la connexion du compte Stripe par Stripe Connect, L105 la sortie du micro (lot W7 de l'étude, en cours), L110 les pages légales.",
  "Relevé des lots : L81, retiré, n'attend plus rien ; L82 et L105 n'attendent plus rien, leurs écrans dessinés par les lots W7, W8 et W9 de l'étude ; L110 attend les pages légales."),
]
for a, b2 in E:
    n = t.count(a)
    if n != 1:
        sys.exit(f"ECHEC {n} : {a[:100]}")
    t = t.replace(a, b2)
P.write_text(t, encoding='utf-8')
print('ok')
