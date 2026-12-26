"""Fin du tour 1 de corrections de etablissement/factures, sur les fichiers installés dans sortie/.

Copies d'avant : travail/factures-correction-2/avant-tour/. Chaque remplacement doit trouver son ancre une seule fois.
"""
import re

S = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/sortie/etablissement'


def lire(nom):
    t = open(f'{S}/{nom}', encoding='utf-8').read()
    if t.startswith('---\n'):
        k = t.find('\n---\n', 4)
        if k >= 0:
            t = t[k + 5:].lstrip('\n')
    return t


def ecrire(nom, t):
    t = re.sub(r'\n{3,}', '\n\n', t).rstrip('\n') + '\n'
    open(f'{S}/{nom}', 'w', encoding='utf-8').write(t)
    print(f'{nom} : {len(t)} caractères')


class Texte:
    def __init__(self, t):
        self.t = t

    def r(self, a, b):
        n = self.t.count(a)
        assert n == 1, f'{n} fois : {a[:100]!r}'
        self.t = self.t.replace(a, b)

    def couper(self, debut, fin):
        assert self.t.count(debut) == 1, debut
        i = self.t.index(debut)
        j = self.t.index(fin, i)
        bloc = self.t[i:j]
        self.t = self.t[:i] + self.t[j:]
        return bloc


# ------------------------------------------------------------------ fichier principal
m = Texte(lire('factures.md'))

# section 1 : partie de l'étude précédente remplacée par les parties du découpage
m.r("- Elle s'ouvre aussi depuis etablissement/hebergement (réservation non honorée, séjour), et chacune",
    "- Elle s'ouvre aussi depuis etablissement/sejours-en-cours (« facturer le séjour ») ; la facture d'une réservation non honorée se fait ici (E8.3) ; chacune")

# section 3 : le détail des écrans va dans factures.ecrans.md
liste_creer = m.couper('### Liste des factures', '### Émission')
autres = m.couper('### Autres écrans\n', '## 4. Données')
TOTAUX = ("- Tables de totaux : écrites seulement dans la transaction du geste, par `AjouterAuxTotauxDesVentes` (un avoir et un paiement l'appellent), "
          "jamais recalculées ; contrôle de chaque nuit (`app:verifier-totaux`, L91) : `factures.donnees-2.md`.\n")
assert autres.count(TOTAUX) == 1, 'ligne des tables de totaux'
autres = autres.replace(TOTAUX, '')
EN_BREF = (
    "### Écrans en bref\n\n"
    "Liste (E6.2, E9.3, F6.12, N26.20, N7.5 ; E26.5 au téléphone), « Créer Facture » (E4.4 et ses variantes), fiche (E6.3), transformation (N6.1), "
    "modèles répétés (N6.13, N6.14, N26.5), « À émettre » (N6.15), bon de livraison (N7.12, N7.13), preuves (N7.4), détaxe (N7.6), régularisation (N7.7), "
    "transmission (E9.3, C9.1, N9.7) et tâche de préparation des modèles : ce que chacun montre, ses tuiles et ses index, `factures.ecrans.md`, « Écrans de la partie en bref ». "
    "« Créer » n'enregistre qu'un brouillon (`CreerFactureAction`), sans numéro, ni montant de ligne, ni total, ni compte, calculé une seule fois à son émission "
    "(`documents-de-vente.md`:25, :121) par « Émettre » ou « Émettre et encaisser » (`ViewFacture`), que la maquette ne dessine pas : écart à E4.10 de `factures.ecrans-2.md`.\n\n")
m.r("### Émission (", EN_BREF + "### Émission (")
m.r("la vente à distance avertit à 8 000 € (`territoires-et-ventes-hors-de-france.md`:73, `isolation-espace-de-la-societe.md`:29).\n",
    "la vente à distance avertit à 8 000 € (`territoires-et-ventes-hors-de-france.md`:73, `isolation-espace-de-la-societe.md`:29).\n\n" + TOTAUX)

# garde de « Paiement par lien » : renvoi à la décision relayée de l'éditeur
m.r("seule lecture des fonctions depuis un établissement (`abonnements-formules.md`:31, :55).",
    "seule lecture des fonctions depuis un établissement (`abonnements-formules.md`:31, :55) ; décision de l'éditeur à écrire dans les règles : section 9, point 21.")

# section 4 : noms partagés que d'autres parties appellent ici
m.r("- `LireLesTotauxDesVentes` · lecteur · fourni\n",
    "- `LireLesTotauxDesVentes` · lecture · fourni\n"
    "- `totaux_ventes_jour` · table de totaux · fourni\n"
    "- `totaux_ventes_taux_jour` · table de totaux · fourni\n"
    "- `totaux_produits_jour` · table de totaux · fourni\n"
    "- `totaux_clients_jour` · table de totaux · fourni\n"
    "- `DernieresVentes` · lecture · fourni\n"
    "- `FacturesAEncaisser` · lecture · fourni\n"
    "- `PreuvesEtVisasASuivre` · lecture · fourni\n")
m.r("Tables qui manquent : section 9 et `factures.tables-proposees.json`.",
    "Tables qui manquent : section 9 et `factures.tables-proposees.json`. Lectures fournies à etablissement/tableau-de-bord et leurs index : `factures.donnees-3.md`.")

# section 9
m.r("2. Trou : état de preuve « dans une ligne à part » (`territoires-et-ventes-hors-de-france.md`:97), « Régularisée » comprise. Proposition : `etats_preuve_facture`, une ligne par facture exonérée, écrite par `NoterUnePreuve` de cette partie.",
    "2. Trou : état de preuve « dans une ligne à part » (`territoires-et-ventes-hors-de-france.md`:97), « Régularisée » comprise. Proposition : `etats_preuve_facture` (`a_fournir`, `incomplete`, `prouvee`, `regularisee` ; `echeance`), une ligne par facture exonérée, unique (etablissement_id, facture_id), à cette partie, écrite par `NoterUnePreuve`, lue par `PreuvesEtVisasASuivre` ; déjà proposée par etablissement/tableau-de-bord (`tableau-de-bord.tables-proposees.json`), reprise telle quelle.")
m.r("8. Trou : attestations d'assurance de la société et établissements couverts (`hebergement-chantiers-location.md`:92, `isolation-et-lectures.md`:39). Proposition : `attestations_assurance`, `attestations_assurance_etablissements` (niveau société) à etablissement/attestations-d-assurance.",
    "8. Trou : attestations d'assurance de la société et établissements couverts (`hebergement-chantiers-location.md`:92, `isolation-et-lectures.md`:39). Proposition : `attestations_assurance`, `attestations_assurance_etablissements` (niveau société) à societe/identite, qui les dépose ; etablissement/attestations-d-assurance les lit.")
m.r("Proposition : `reprises_totaux` à etablissement/tableau-de-bord (L91), comme son point 24.",
    "Proposition : `reprises_totaux` à etablissement/tableau-de-bord (L91), déjà proposée par elle (`tableau-de-bord.tables-proposees.json`).")
m.r("les droits de la relance (`facture-electronique.md`:119).", "les droits de la relance (`facture-electronique.md`:111).")
m.t = m.t.rstrip('\n') + (
    "\n21. Trou : décision de l'éditeur relayée dans la demande de ce tour, pas encore écrite dans les règles : le paiement d'une facture par un lien Stripe "
    "sort des fonctions payantes et entre dans le forfait, chaque transaction coûtant 0,20 € HT, pour tous (dont les clients d'un cabinet hors de PILIQI), "
    "commissions montrées dans l'espace de l'éditeur. `abonnements-formules.md`:26 et :31 font encore de « Paiement par lien » une fonction. "
    "Proposition : le plan suit les règles en vigueur jusqu'à ce qu'elles changent ; alors « Lien de paiement » (K1) perd sa garde `GardeDesFonctions` "
    "et son message, l'établissement ne montrant aucun montant de commission, compté par etablissement/lien-de-paiement ou etablissement/paiement-en-ligne.\n")
ecrire('factures.md', m.t)

# ------------------------------------------------------------------ annexe des écrans
e = Texte(lire('factures.ecrans.md'))
e.r("qui les voit, leurs états et chacun de leurs boutons : ici les droits et les familles de boutons,",
    "qui les voit, leurs états et chacun de leurs boutons : ici les écrans en bref (venus du fichier principal), les droits et les familles de boutons,")
bref = liste_creer.replace('### Liste des factures', '### Liste des factures', 1)
bref = re.sub(r'(?m)^### ', '### ', bref)
autres_bref = autres.replace('### Autres écrans\n', '### Autres écrans et tâche des modèles\n', 1)
e.r("## Familles de boutons\n",
    "## Écrans de la partie en bref\n\n" + bref.rstrip('\n') + "\n\n" + autres_bref.rstrip('\n') + "\n\n## Familles de boutons\n")
e.r("Ouvre la fenêtre « Séjour » N8.2 de etablissement/hebergement ;", "Ouvre la fenêtre « Séjour » N8.2 de etablissement/caisse ;")
e.r("Prépare l'avis au maire (etablissement/hebergement) ; unique par séjour. | vente | par etablissement/hebergement |",
    "Prépare l'avis au maire (etablissement/taxe-de-sejour, `hebergement-chantiers-location.md`:49) ; unique par séjour. | vente | par etablissement/taxe-de-sejour |")
ecrire('factures.ecrans.md', e.t)

e2 = Texte(lire('factures.ecrans-2.md'))
e2.r("le code suit `paiements-et-avoirs.md:28` (« Encaisser » d'un document l'encaisse)",
     "le code suit `paiements-et-avoirs.md:28` et `:31` (« Encaisser » d'un document encaisse ce document, par un compte autorisé à vendre)")
ecrire('factures.ecrans-2.md', e2.t)

# ------------------------------------------------------------------ annexes des données
d1 = Texte(lire('factures.donnees.md'))
d1.r("  - tris d'un vendeur sans `facture.view_toutes`",
     "  - `factures_a_encaisser_vendeur_idx (etablissement_id, cree_par, date_echeance, id) WHERE restant_du > 0 AND numero IS NOT NULL` (`tables-de-la-base.md:102`) : "
     "factures dues d'un vendeur sans `facture.view_toutes`, lues par `FacturesAEncaisser` (essayé : sans tri) ;\n"
     "  - tris d'un vendeur sans `facture.view_toutes`")
ecrire('factures.donnees.md', d1.t)

d2 = Texte(lire('factures.donnees-2.md'))
d2.r("Index : `bordereaux_detaxe_a_viser_idx (etablissement_id, visa_au_plus_tard_le, id)` : « À faire » des visas qui approchent ;",
     "Index : `bordereaux_detaxe_a_viser_idx (etablissement_id, visa_au_plus_tard_le, id)` : « À faire » des visas qui approchent, lu par `PreuvesEtVisasASuivre` "
     "(essayé sur 2 000 bordereaux : sans tri, visa et annulation écartés par leurs uniques) ;")
ecrire('factures.donnees-2.md', d2.t)

d3 = Texte(lire('factures.donnees-3.md'))
d3.r("## Tables d'autres parties\n",
     "## Lectures fournies à d'autres parties\n\n"
     "etablissement/tableau-de-bord lit ici, dans la portée de la session, par ces noms (`factures.md`, « Noms partagés ») ; plans relevés par l'essai, sans tri :\n\n"
     "| Nom | Ce qu'il rend | Index |\n|---|---|---|\n"
     "| `totaux_ventes_jour`, `totaux_ventes_taux_jour`, `totaux_produits_jour`, `totaux_clients_jour` | une période, par `LireLesTotauxDesVentes` (`TableDeTotaux::lirePeriode`) | leur unique (établissement, jour, …) |\n"
     "| `DernieresVentes` | six derniers documents émis de l'établissement, ou d'un vendeur sans `facture.view_toutes`, jamais un brouillon (`date_emission IS NOT NULL`) | `factures_liste_idx`, `factures_vendeur_idx` |\n"
     "| `FacturesAEncaisser` | cinq premières factures dues par échéance, de l'établissement ou du vendeur | `factures_a_encaisser_idx`, `factures_a_encaisser_vendeur_idx` |\n"
     "| `PreuvesEtVisasASuivre` | états de preuve « À fournir » ou « Incomplète » (`etats_preuve_facture`, proposée : section 9, point 2) et bordereaux dont le visa approche, sans visa ni annulation | index partiel des états proposé ; `bordereaux_detaxe_a_viser_idx` |\n\n"
     "## Tables d'autres parties\n")
ecrire('factures.donnees-3.md', d3.t)

d4 = Texte(lire('factures.donnees-4.md'))
d4.r("Résultat : « Essais : tous passés » ; 81 refus attendus, chacun par la contrainte, le déclencheur ou la politique que nomme sa fiche ; "
     "95 vérifications réussies, dont les requêtes d'`app:verifier-isolation` (zéro ligne sur une base propre, chaque défaut glissé exprès trouvé) et 12 plans relevés sous la sécurité "
     "des lignes,",
     "Résultat du dernier passage (grappe neuve, `psql` 0, grappe arrêtée et dossier effacé) : « Essais : tous passés » ; 81 refus attendus, chacun par la contrainte, le déclencheur ou la politique que nomme sa fiche ; "
     "104 vérifications réussies, dont les requêtes d'`app:verifier-isolation` (zéro ligne sur une base propre, chaque défaut glissé exprès trouvé) et 17 plans relevés sous la sécurité "
     "des lignes,")
d4.r("- `lignes_facture` : montants vides dans un brouillon",
     "- lectures fournies à etablissement/tableau-de-bord : `factures_a_encaisser_vendeur_idx` ajouté (`FacturesAEncaisser` d'un vendeur, 300 dues sur 3 000 émises) ; "
     "`DernieresVentes` sur `factures_liste_idx` et `factures_vendeur_idx`, brouillons sautés par l'index ; `PreuvesEtVisasASuivre` sur `bordereaux_detaxe_a_viser_idx` ; "
     "rien d'un autre établissement sous la portée de A ;\n"
     "- `lignes_facture` : montants vides dans un brouillon")
ecrire('factures.donnees-4.md', d4.t)
