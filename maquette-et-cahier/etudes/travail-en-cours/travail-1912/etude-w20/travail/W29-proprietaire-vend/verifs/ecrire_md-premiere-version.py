# Écrit proposition.md depuis proposition.json et les parties rédigées ci-dessous.
import json
from pathlib import Path

DOSSIER = Path("/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W29-proprietaire-vend")
entrees = json.loads((DOSSIER / "proposition.json").read_text(encoding="utf-8"))

remplacees = [e for e in entrees if e["ligne"] != "fin"]
ajoutees = [e for e in entrees if e["ligne"] == "fin"]

TETE = """# W29 · Le propriétaire vend par défaut : nouveau texte des règles

Décision de l'éditeur (22/12), mot pour mot : « Nouveaux noms : « Je facture moi-même ici », ca il faut enlever car c est n importe quoi meme pour les autres societes, donc tu enleve pour tout le monde, donc le proprietaire doit pouvoir vendre par defaut et apres lui coche les autorisation pour les autres membres. et un cabinet doit facturer selon comme font tout expert comptable. »

Proposition lue au commit `{commit}` ; chaque « avant » de `proposition.json` est la ligne lue mot pour mot, chaque « après » la ligne entière, au même numéro. Rien n'est appliqué : Claude applique.

## En bref

- **{n_r} lignes remplacées** et **{n_a} lignes ajoutées à la fin** de leur fichier, dans {n_f} fichiers : {fichiers}.
- Plus aucune « moi-même ici » dans les règles, `CLAUDE.md` et la feuille de route (contrôlé sur la copie en mémoire) ; les autres tournures relues (« s'il y vend », « ne vend que », « ne vend pas », « sans vendre », « Votre vente », « Votre facturation », « étape de vente »…) ne restent que pour un administrateur ou dans le texte nouveau.
- Aucune ligne ajoutée ni retirée au milieu d'un fichier ; indentation et puce gardées ; chaque fichier de règles sous 40 000 caractères ({tailles}).
- Hors de ce lot (W30) : aucun prix, ni l'abonnement du cabinet, ni « Paiement par lien » ni ses frais ; dans `integrations-et-paiement-en-ligne.md` l. 34, seule la clause du propriétaire change (contrôlé : le reste de la ligne est identique).
- `.claude/feuille-de-route.md` (l. 15 et 16) n'est pas dans `.claude/rules/` : ses deux lignes sont dans le JSON parce qu'elles décrivent un propriétaire « qui supervise sans vendre » et une campagne de tests avec un propriétaire « qui ne vend pas ». Les deux étapes ne sont pas cochées (« [ ] ») : les changer ne marque rien de fait. À écarter si Claude ne veut toucher que les règles.
- Ordre des ajouts « fin » : chacun s'ajoute à la fin de son fichier, dans l'ordre du JSON (un seul par fichier).
- Marques : une décision de l'éditeur sans marque ; ce que Claude tranche porte sa marque à la fin de la ligne, bornée à ce qu'elle vise quand la ligne mêle les deux (« (« Facturer » : décision de Claude, option recommandée) », « (caisse gardée et verrous : … ) »), comme le font déjà les règles ; une ligne déjà marquée en tête (« Honoraires du cabinet (décision de Claude, option recommandée) : ») n'en reçoit pas d'autre.
- À voir de près : `comptes-et-equipe.md` l. 93 restreint une phrase de l'éditeur, sans marque (« n'encaisse que dans un établissement à la fois »), à la caisse personnelle et aux espèces, un virement ou un chèque noté depuis une fiche se notant dans tout établissement où le compte encaisse (« Hors des caisses », caisse-et-clotures l. 119) ; la restriction porte sa marque bornée « (paiements hors des caisses : décision de Claude, option recommandée) ». Sans elle, le propriétaire qui vend partout ne pourrait noter un virement d'un autre établissement qu'après avoir fermé sa caisse.
- Outil : `proposition-outils/generer.py` relit chaque ligne et refait les contrôles ; à relancer juste avant d'appliquer, d'autres lots changeant les mêmes fichiers.
"""

SENS = """## Sens retenu, conséquence par conséquence

| Conséquence | Ce qui est retenu | Où |
|---|---|---|
| Vente du propriétaire | D'office, sans case ni geste, dans chaque établissement : ticket, facture, encaissement, bon d'avoir, vente sans stock, remises et prix d'un service, lien de paiement, facture rectificative | comptes-et-equipe 32, 33, 35, 54 ; achats-et-stock 68 ; prix-et-tva 69 ; paiements-et-avoirs 31 ; integrations 34 ; societe-et-etablissements 103 |
| Cabinet | Le propriétaire a d'office « Facturer » (créer et émettre une facture, enregistrer un encaissement, sans ticket, bon d'avoir, vente sans stock ni caisse personnelle) ; les membres l'ont quand il la leur coche | comptes-et-equipe 34 ; cabinets 25 ; equipe-du-cabinet 15, 65 |
| Autorisations des autres | Le propriétaire coche celles des autres comptes ; rien ne change aux délégations (responsable pour ses vendeurs et observateurs, administrateur autorisé) : voir Q1 | comptes-et-equipe 32, 54 |
| Caisse personnelle | Une dans chaque établissement d'une entreprise, ouverte dans un seul à la fois ; « une caisse à la fois » vise la caisse (ventes à la caisse, espèces), pas un virement ou un chèque noté depuis une fiche (« Hors des caisses ») ; aucune clôture ni aucun ticket Z n'est propre à une caisse personnelle ; « Fermer ma caisse » grisé là où il n'a rien vendu (règle existante) | caisse-et-clotures 18 ; comptes-et-equipe 93 |
| « À faire » et « Vendeurs » | Comme un responsable : ses propres ventes et encaissements « À faire », ceux de l'équipe « À surveiller » ; ses ventes comptent dans « Vendeurs » comme celles de tout vendeur | tableau-de-bord 13, 33 |
| Garde de la base | Le propriétaire vend tant qu'il l'est ; un ancien propriétaire n'a la vente que cochée | comptes-et-equipe 92 |
| Transmission | Plus de décochage : le nouveau propriétaire vend d'office et garde la caisse qu'il avait ouverte ; l'attente des caisses fermées reste pour une entreprise, sans objet dans un cabinet ; vente et transmission se sérialisent (verrou de la ligne de la société), testées en `concurrence` ; l'ancien propriétaire d'un cabinet perd « Facturer » | comptes-et-equipe 103, 107 ; equipe-du-cabinet 58 |
| Transfert forcé | Les caisses encore ouvertes de l'ancien propriétaire se ferment d'office (« fermée automatiquement »), le transfert ne pouvant attendre un propriétaire absent | administration-de-l-editeur 51 |
| Inscription et établissements | Plus d'étape « Votre vente » (entreprise) ni « Votre facturation » (cabinet) sur la page du lien d'inscription ; la case n'est plus une modification d'un établissement ; la création garde son mot de passe (societe-et-etablissements l. 45, inchangée) | inscription-et-verification 71 ; societe-et-etablissements 21 |
| Journal d'audit | Le geste de la case disparaît ; les entrées déjà écrites restent (ajout seul) | emails-audit-fichiers 38 |
| Démonstration | Chaque propriétaire vend (facture, dans un cabinet) | demonstration 26 (l. 25, « une personne seule qui vend elle-même », reste juste) |
| Compte des comptes | Inchangé : le compte du propriétaire ne compte jamais (abonnements-formules l. 37), la caisse personnelle de chaque vendeur est au forfait (l. 20) | aucune ligne |
| Facturer comme les experts-comptables | Mensualités au montant et à la date fixés par la lettre, sans partage par PILIQI ; mandat de débours explicite et préalable ; frais refacturés avec TVA ; mentions après une radiation, d'une association de gestion et de comptabilité, désignation de chaque ligne ; lettre et honoraires du foyer fiscal ; provisions déjà réglées (documents-de-vente 109, paiements-et-avoirs 48) | equipe-du-cabinet 67 ; production-comptable-du-cabinet 28, 29, fin ; missions-du-cabinet 47 ; lois-a-relire fin |
"""


def bloc(e):
    lignes = [f"### `{e['fichier']}` · ligne {e['ligne']}", "", f"Raison : {e['raison']}", ""]
    if e["ligne"] != "fin":
        lignes += ["Avant :", "", "> " + e["avant"].strip(), ""]
    lignes += ["Après :" if e["ligne"] != "fin" else "Ajout à la fin du fichier :", "", "> " + e["apres"].strip(), ""]
    return "\n".join(lignes)


APRES = """## Changements de la maquette, du cahier et du plan qui en découlent (à faire après)

Les pages, une par une, sont dans les relevés ; seules les familles sont reprises ici.

### Maquette (`releve-maquette.md`, `releve-maquette.tsv` : 289 pages, 207 écrans ; 12 à retirer)

1. **Équipe de l'établissement** (B-equipe, B-autorisations-*, N1-*, N1.3-*) : la carte du propriétaire garde « Tous les droits » sans interrupteur, sans bulle, sans mot de passe ni « Vous ne vendez pas ici » (décision de Claude) ; « Caisse » en tête de « Ventes ».
2. **Écrans à retirer** : B-cocher-je-vends, C1-refus-caisse-ouverte, C2-refus-mot-de-passe, A-creation-etape-3, L2-lien-vente et L2-lien-vente-mot-de-passe, leurs copies de `images-module-1d`, et N22.3 (API refusée) ; leurs fiches ôtées des index.
3. **Création et fiche d'un établissement** (A-creation*, A-modification*, C3, C4, N9.12, E8.8, F8.2, E12.6, E24.5) : le bloc « Votre vente » s'ôte ; la création passe de 4 à 3 étapes ; le mot de passe de la création reste (societe-et-etablissements l. 45), placé à l'étape du récapitulatif là où il n'était que dans le bloc « Votre vente ».
4. **Page du lien d'inscription** (A1 à A3, L1 à L3, v2 de `images-module-2b`) : l'étape « Votre vente » s'ôte, 6 étapes deviennent 5 ; pour un cabinet, aucune étape « Votre facturation ».
5. **Panneau du propriétaire d'une entreprise** (149 pages) : « Caisse » en tête de « Ventes » ; au tableau de bord, « Caisse » et « Nouvelle facture » ; « Nouveau paiement » aux paiements ; « Avoir » au ticket (F6.10 à récrire pour les membres ou à retirer) ; bandes « Retiré · « Caisse » » supprimées.
6. **Transmission** (T1 à T7 et copies) : ôter « sauf celui de vendre » et « se décoche » ; T3 sans la carte « Cochez « Je vends moi-même ici » » ; l'attente des caisses fermées reste ; ajouter, si un écran le montre, le transfert forcé qui ferme d'office les caisses de l'ancien propriétaire.
7. **Cabinet** : le propriétaire facture d'office (N17.5, REF-13, N26.1 avec « Nouvelle facture ») ; « Caisse » ôtée des pages du cabinet (lot W28).
8. **Nouveaux écrans ou états, venus des règles du cabinet** (à dessiner, image acceptée par l'éditeur avant le code) :
   - lettre de mission : montant HT de chaque période du forfait (mois, trimestre ou année), facture au début ou à la fin de chaque période, rubrique « Mandat de débours » ; pour le foyer fiscal, lettre au dirigeant, client particulier, signée hors de PILIQI ;
   - « Honoraires à facturer » : lignes datées par période (« Tenue comptable · forfait de mars 2027 »), avec la date de la version de la lettre ; dossier du foyer fiscal compris ;
   - facture d'honoraires : sans titre ni mention de l'Ordre avant la vérification et après une radiation constatée ; mention d'une association de gestion et de comptabilité (art. 153) ; aide de la ligne « Débours » dans un établissement d'un cabinet ;
   - transfert forcé : relevé « fermée automatiquement » d'une caisse de l'ancien propriétaire.
9. **Hors des pages** : `donnees-fixes-des-images.md` (Claire D., case cochée), `MODULE-1.md`, les `LISEZMOI` des modules 06, 07, 1, 2, 22, 1d, `images-module-2/TEXTES.md`, `remise.json`, la page publique `SP2-ce-que-fait-piliqi.html` ; chaque page changée recapturée (quatre images). La maquette cliquable et la maquette jouable ne sont pas relevées : à relever avec elles.

### Cahier (`releve-cahier-et-plan.md`, parties 2 à 4 : 70 mentions)

- Cahier 5 : 27 lignes (vente du propriétaire, colonne `proprietaire_vend` jamais créée, gardes et tests, démonstration, couverture des règles, étude close Q1 « choix B » remplacé par la décision du 22/12) ; proposition du relevé reprise : lever en un seul lot (L04) le refus du propriétaire dans les droits et en base, avec ses tests.
- Cahier 2 : `etablissements.md` (colonne et exception de la garde retirées), `factures.md:90` (la garde ne refuse plus que l'expert-comptable déclaré et un compte d'un cabinet chez un client ; dans l'établissement d'un cabinet, son propriétaire et ses membres avec « Facturer » passent), `liens_paiement.md:67`, `referentiel_autorisations_etablissement.md:89` (le propriétaire a d'office les quatre clés de vente ; dans un cabinet, celles de « Facturer »), `0-controle-verifier-isolation.md:362`.
- Cahier 8 : code existant qui refuse la vente au propriétaire (`PermissionRegistry::duProprietaire()`, `User`, `GardesDeLaVente`, transmission qui doit écrire « tout sauf `deVente()` » pour l'ancien propriétaire, `ClotureCaissePersonnellePolicy`) et 47 tests à inverser, relire ou garder ; tri méthode par méthode de `ProprietaireSansVente*` (relevé, partie 4).
- Cahier 9 : `idees-des-pages.md:216-217` et `.json:521-522`.
- Cahier 4 : l. 9810 et 10257.
- En plus de ce relevé : les règles nouvelles du cabinet (mensualités, débours, mentions, foyer fiscal) et du transfert forcé entrent au cahier 5 dans les lots qui les codent (L46, L47, L69 pour la facturation du cabinet ; L84 pour le transfert forcé ; L04 et L12 pour la transmission et ses verrous), avec leurs tests : mensualité au début et à la fin de période, facture sans mention avant la vérification et après une radiation, ligne « Débours » et son aide, foyer fiscal facturé à un particulier sans SIREN, transfert forcé avec une caisse ouverte, paire vente contre transmission et vente contre transfert forcé (groupe `concurrence`).

### Plan (`plan-parties`, relevé partie 5)

- 39 mentions du découpage et des parties d'essai (`decoupage/etablissement.json`, `sortie/etablissement/factures*`, `tableau-de-bord*`) : « propriétaire (d'office) » ; colonne P unique (P+ et P− disparaissent) ; point ouvert 21 clos ; écran `B-cocher-je-vends` retiré.
- 111 lignes de données dérivées : corriger la source puis régénérer (`lignes.py`, `appliquer_decoupage.py`, `tables.py`, `donnees_ecrans.py`) ; aucune ligne de règle n'étant ajoutée ni retirée au milieu d'un fichier, les ids `fichier.md:ligne` ne bougent pas ; seuls changent les textes copiés des 33 lignes, et les deux lignes ajoutées à la fin de `production-comptable-du-cabinet.md` et de `lois-a-relire.md` sont à ranger.
- Tableaux de couverture du cahier 5 (§ 4.1) : titres de `CLAUDE.md` § 20 et de `caisse-et-clotures.md` § 3 à reprendre.

## Écarts trouvés et laissés (hors de ce lot)

- `comptes-et-equipe.md` l. 38 : la liste des autorisations de vente d'un administrateur ne compte pas « utiliser un bon d'avoir », que compte celle du propriétaire (l. 33) ; écart déjà présent.
- « la caisse » d'un établissement d'un cabinet, qui n'en a pas : `equipe-du-cabinet.md` l. 44 et 63, `isolation-cabinets.md` l. 40 ; « il fait les avoirs et les devis » (`comptes-et-equipe.md` l. 35) dans un cabinet, qui n'a pas de devis : vocabulaire du lot W28.
- Honoraires du prédécesseur quand un cabinet reprend un client (décret n° 2012-432, art. 163, al. 3 et 4) : la lettre porte déjà la case de l'information du confrère ; la justification du paiement du prédécesseur n'est pas suivie ; mis dans `lois-a-relire.md` (W29-1) pour être relu au lot, sans règle nouvelle.
- Conciliation des honoraires contestés (décret, art. 159 et 160) : hors de PILIQI, comme la rétention (cabinets.md l. 71) ; aucune règle à écrire.
- Code de la consommation, R. 111-2 (assureur, couverture géographique, numéro de TVA donnés à un client particulier avant le contrat) et L. 221-5 et L. 221-18 (rétractation d'une lettre signée à distance) : connus par extrait seulement ; non écrits dans les règles ; W29-1 de `lois-a-relire.md` les fait relire avant le lot de la lettre de mission, qui soumettra le cas à l'éditeur s'il s'ajoute.

## Questions qui restent à l'éditeur (option a appliquée en attendant)

**QW29-1 · Le responsable d'un établissement.** Votre décision dit que le propriétaire coche les autorisations des autres membres. Aujourd'hui, un responsable vend aussi sans case dans son établissement et coche des autorisations à ses vendeurs et observateurs, jamais au-delà des siennes.
- a) (appliquée, rien ne change) Le responsable garde tout cela ; le propriétaire coche celles des administrateurs et peut cocher celles de tout membre.
- b) Seul le propriétaire coche les autorisations des membres ; le responsable ne coche plus rien.

**QW29-2 · Envoyer en une fois les factures d'honoraires du mois.** « Honoraires à facturer » émet plusieurs factures d'un geste, mais chaque facture s'envoie ensuite de sa fiche (`emails-audit-fichiers.md` l. 30, « Aucun envoi groupé »). Les logiciels de cabinets envoient en série.
- a) (appliquée, rien ne change) Chaque facture s'envoie de sa fiche ; une facture à une entreprise passe par la plateforme agréée à sa date d'obligation.
- b) Dans l'espace du cabinet, « Envoyer les [n] factures émises » : un e-mail par facture, dans les plafonds, avec le jeton de chacune.

**QW29-3 · Révision annuelle du forfait.** Beaucoup de lettres de mission prévoient une révision chaque année (souvent indexée).
- a) (appliquée, rien ne change) Un forfait changé est une nouvelle version de la lettre, signée des deux côtés, qui vaut pour les périodes suivantes.
- b) La lettre porte une clause de révision et son calcul ; à sa date, PILIQI propose le montant révisé sans nouvelle signature, avec un rappel dans l'« À faire » du signataire.

**QW29-4 · Facture d'honoraires avant la vérification à l'Ordre.** Un cabinet validé travaille et facture avant que son inscription soit vérifiée.
- a) (appliquée, règle actuelle) La facture sort sans titre ni mention de l'Ordre jusqu'à la vérification (et de même après une radiation constatée).
- b) Elle imprime la circonscription déclarée par le cabinet, non contrôlée.
- c) Le cabinet attend la vérification pour facturer.

**QW29-5 · Qui paie les honoraires du foyer fiscal d'un dirigeant.** Le dossier du foyer reçoit sa lettre de mission et ses honoraires (décret n° 2012-432, art. 151).
- a) (appliquée) La lettre est passée avec le dirigeant, client particulier, et la facture va à sa fiche de particulier, sans SIREN.
- b) La facture va aussi, au choix du cabinet, à la société du dirigeant, à sa fiche de client professionnel.
"""


def main():
    fichiers = []
    for e in entrees:
        if e["fichier"] not in fichiers:
            fichiers.append(e["fichier"])
    import subprocess
    depot = Path("/home/user/piliqiediteur")
    commit = subprocess.run(["git", "-C", str(depot), "rev-parse", "--short=8", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
    tailles = []
    for f in fichiers:
        if not f.startswith(".claude/rules/"):
            continue
        lignes = (depot / f).read_text(encoding="utf-8").split("\n")
        avant_n = len("\n".join(lignes))
        fins = []
        for e in entrees:
            if e["fichier"] != f:
                continue
            if e["ligne"] == "fin":
                fins.append(e["apres"])
            else:
                lignes[e["ligne"] - 1] = e["apres"]
        if fins:
            lignes = lignes[:-1] + fins + [""] if lignes[-1] == "" else lignes + fins
        apres_n = len("\n".join(lignes))
        if apres_n > 38000:
            tailles.append(f"`{f.replace('.claude/rules/', '')}` passe de {avant_n:,} à {apres_n:,}".replace(",", " "))
    tete = TETE.format(
        commit=commit,
        tailles=" ; ".join(tailles),
        n_r=len(remplacees),
        n_a=len(ajoutees),
        n_f=len(fichiers),
        fichiers=", ".join(f"`{f.replace('.claude/rules/', '')}`" for f in fichiers),
    )
    corps = ["## Les lignes, une par une", ""]
    for e in entrees:
        corps.append(bloc(e))
    texte = tete + "\n" + SENS + "\n" + "\n".join(corps) + "\n" + APRES
    (DOSSIER / "proposition.md").write_text(texte, encoding="utf-8")
    print(len(texte.split("\n")), "lignes écrites")


main()
