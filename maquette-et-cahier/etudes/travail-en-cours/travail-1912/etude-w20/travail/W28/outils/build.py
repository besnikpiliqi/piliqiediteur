"""Écrit etude-ecrans.json et etude-ecrans.md du lot W28 à partir de donnees_etude.py."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import donnees_etude as d  # noqa: E402

SORTIE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def cellule(texte):
    return str(texte).replace("|", "·").replace("\n", " ")


def ecrire_json():
    donnees = {
        "existants": [{"page": e["page"], "compte": e["compte"], "changement": e["changement"]} for e in d.EXISTANTS],
        "menus": [{"compte": x["compte"], "entree": x["entree"], "decision": x["decision"], "remplacement": x["remplacement"]} for x in d.MENUS],
        "nouveaux": [
            {"nom": n["nom"], "depart": n["depart"], "compte": n["compte"], "bouton": n["bouton"], "modele": n["modele"], "regle": n["regle"]}
            for n in d.NOUVEAUX
        ],
    }
    with open(os.path.join(SORTIE, "etude-ecrans.json"), "w", encoding="utf-8") as f:
        json.dump(donnees, f, ensure_ascii=False, indent=2)
        f.write("\n")


INTRO = """# Étude W28 · L'espace du cabinet comme il faut : seuls les écrans qui vont à un cabinet, jamais de caisse

Chemins des pages : relatifs à `{ec}`. Les noms des écrans à dessiner suivent ceux de `images-module-1d/NC1` à `NC3` (écrans nouveaux du cabinet) : NC4 à NC22.

## 1. Ce que l'éditeur a dit, et ce qui en découle

L'éditeur : « un cabinet n'a pas de caisse ; ce dont une société cliente a besoin, le cabinet n'en a pas le même besoin ; fais l'espace du cabinet comme il faut ; si le cabinet n'en a pas besoin, ne lui propose pas les écrans qui ne lui vont pas ».

Un cabinet utilise PILIQI dans trois espaces : l'espace du cabinet (ses dossiers), l'administration de sa propre société (Claire D. seule) et le panneau de ses établissements (Cabinet Exemple · Lyon 2e, où il facture ses honoraires, et Lyon 7e). L'espace du cabinet ne montre déjà rien de caisse pour lui-même (la caisse qu'on y lit est celle des clients, dans leurs dossiers). Tout ce qui ne va pas à un cabinet est dans son administration de société, dans le panneau de ses établissements, à l'inscription, à la création d'un établissement et dans le choix de la formule.

Règles proposées (texte court, à écrire dans le fichier de leur thème) :

{regles}

## 2. Ce que dit la loi

Textes lus sur leur source officielle :

- BOFiP, BOI-TVA-DECLA-30-10-30 (version du 01/10/2025 lue ; une version plus récente existe, à relire avant le lot qui code, selon `lois-a-relire.md`) : § 30, un système de caisse est un système informatique doté d'une fonctionnalité de caisse, qui garde les paiements hors comptabilité ; § 40, un logiciel « de caisse, comptable, de gestion ou de facturation » qui garde les paiements de clients non assujettis entre dans le dispositif ; § 10, la société qui ne travaille qu'avec des professionnels en est exclue. Un cabinet peut avoir des particuliers pour clients (missions pour un foyer fiscal) : sans écran de caisse, ses factures, avoirs et paiements gardent donc leur enregistrement sécurisé et leurs clôtures (RC6, Q1). C'est d'ailleurs déjà la règle de PILIQI, même quand la loi ne l'exige pas (`caisse-et-clotures.md` l. 17).
- Ordonnance n° 45-2138, art. 22 : l'expert-comptable ne peut avoir d'activité commerciale qu'à titre accessoire, dans les limites des normes de l'Ordre. Un établissement de cabinet n'a donc pas, en règle, d'activité de revente, de restauration, d'hébergement, de chantier ou de location (RC3, Q3).

Textes cités, pas relus ici, à relire sur leur source avant le lot qui code :

- Décret n° 2012-432, art. 151 : le professionnel passe avec son client un contrat écrit qui définit sa mission ; c'est la lettre de mission, qui tient lieu de devis (RC8, Q5).
- Code pénal, R. 642-3 (déjà cité par la règle « Espèces ») : les espèces ont cours légal ; d'où Q2 a.

## 3. Ce que voit chaque compte

- **Claire D., propriétaire de Cabinet Exemple** : seule à voir les trois espaces. Espace du cabinet : rien de caisse ; avant la validation, son accueil n'a pas la carte « Votre formule » que demande abonnements-formules.md l. 42 (NC14), et la page « Honoraires à facturer » a quatre manques (NC16 à NC19). Administration de la société : « Les caisses », « Fournisseurs » et « Achats et dépenses » à retirer, tableau de bord N25.2 à corriger, régimes de TVA proposés réduits, création d'un établissement à refaire pour un cabinet (NC8 à NC10). Panneau de Lyon 2e et de Lyon 7e : six entrées à retirer et trois à renommer, tableau de bord sans ticket ni caisse (NC4), équipe de l'établissement à refaire (NC6, NC7), téléchargements, clôtures et registre sans caisse (NC15, NC20, NC21). Formule : fenêtre et pages d'abonnement décrites pour un cabinet, jamais l'option « Caisses ».
- **Paul R., chef de mission** : espace du cabinet sans changement, sauf le message de refus d'émission d'une facture d'honoraires (une autorisation d'établissement, pas un rôle). S'il est autorisé à facturer dans Lyon 2e, « Mes établissements » paraît dans son menu du compte (NC22) et il a le menu NC5, réduit à ses autorisations de facturation.
- **Inès B., collaboratrice comptable ; Sarah V., gestionnaire de paie ; Marc L., juriste** : rien à changer dans leur espace du cabinet. Sans autorisation d'établissement (données fixes), ils n'ouvrent aucun établissement ; s'ils en reçoivent une, ils ont le même menu que NC5.
- **L. Garnier, membre sans rôle** : rien à changer ; seules les pages D5 et D6 le disent par erreur membre de « Cabinet Delmas Expertise ».
- **Futur propriétaire de Cabinet Delmas Expertise (inscription)** : les étapes 4 et 5 de l'inscription sont celles d'une entreprise (activités, « Votre vente », caisse personnelle) ; un cabinet a les siennes (NC11 à NC13).
- **Visiteur du site public** : la page des cabinets (SP6) ne dit rien de l'abonnement ; elle le montre, pour information seulement (le vrai choix se fait dans l'espace du cabinet).
- **Autres cabinets fictifs** : Cabinet Voisin (Jean P.) n'apparaît que comme expert-comptable déclaré chez Troc Multimédia, dans l'espace de cette société ; les autres cabinets des données ne sont que des tiers (fournisseurs, clients). Aucun n'a d'espace dessiné : rien à changer.

## 4. Écrans existants à changer ({n_existants})

| Page | Compte | Changement |
|---|---|---|
{existants}

## 5. Menus : une décision par entrée ({n_menus})

Menu du panneau d'un établissement du cabinet, une fois corrigé : {menu_panneau}.

Menu de l'administration de la société du cabinet, une fois corrigé : {menu_admin}.

| Compte | Entrée | Décision | À la place |
|---|---|---|---|
{menus}

## 6. Écrans à dessiner ({n_nouveaux})

| Nom | Page de départ | Compte | Bouton qui y mène | Modèle à reprendre | Règle |
|---|---|---|---|---|---|
{nouveaux}

## 7. Règles à réécrire (elles disent encore « cabinet compris » pour la caisse)

| Fichier | Ligne | Texte actuel | Texte proposé |
|---|---|---|---|
{reecrire}

## 8. Questions à l'éditeur

{questions}

## 9. Ordre et liens avec les autres lots

- W27 (caisse proposée à la validation, option « Caisses ») : RC1 dit seulement que cette proposition et cette option ne s'affichent jamais pour un cabinet ; RC6 reprend la règle de W27 pour l'établissement sans caisse. Les réécritures de `caisse-et-clotures.md` l. 17 se fondent en une seule avec celle de W27. Les noms « Clôtures du jour » et « Registre sécurisé » sont ceux que W27 propose (sa question 4) ; la réponse de l'éditeur à cette question vaut pour le cabinet. Si W27 dessine des clôtures et un registre d'établissement sans caisse, NC20 et NC21 les reprennent au lieu d'être dessinés à part.
- `etude-besoins.md` (même lot W28, autre agent) : mêmes conclusions sur la caisse, les activités, les devis et l'Essentielle, avec deux écarts à trancher en une fois : « Fournisseurs » (elle dit « adapter » ; ici « retirer », car catalogue.md l. 98 dit qu'une société sans « Revente d'articles » n'a aucune fiche de fournisseur) et le nom de la case du propriétaire (elle dit « J'émets les factures d'honoraires ici », ici « Je facture moi-même ici »). Ses numéros de questions diffèrent : espèces (sa Q1, ici Q2), devis et Essentielle (sa Q2, ici Q5 et Q4), activités (sa Q5, ici Q3).
- W26 (onglets du dossier) : aucun recouvrement ; les ajouts des honoraires (NC16 à NC19) sont sur la page « Honoraires à facturer », pas dans les onglets du dossier.
- Ordre proposé : règles (section 7) après les réponses aux questions ; puis menus de référence REF-13 et REF-14 corrigés (toutes les pages qui les recopient suivent) ; puis NC4 à NC22 ; puis les pages existantes de la section 4.
"""


def ecrire_md():
    regles = "\n".join(f"- **{code}** · {texte}" for code, texte in d.REGLES)
    existants = "\n".join(f"| `{cellule(e['page'])}` | {cellule(e['compte'])} | {cellule(e['changement'])} |" for e in d.EXISTANTS)
    menus = "\n".join(f"| {cellule(x['compte'])} | {cellule(x['entree'])} | {cellule(x['decision'])} | {cellule(x['remplacement'])} |" for x in d.MENUS)
    nouveaux = "\n".join(
        f"| `{cellule(n['nom'])}` | {cellule(n['depart'])} | {cellule(n['compte'])} | {cellule(n['bouton'])} | `{cellule(n['modele'])}` | {cellule(n['regle'])} |"
        for n in d.NOUVEAUX
    )
    reecrire = "\n".join(f"| `{f}` | {l} | {cellule(a)} | {cellule(b)} |" for f, l, a, b in d.REECRIRE)
    questions = "\n".join(f"- **{code} · {titre}** : {texte}" for code, titre, texte in d.QUESTIONS)
    texte = INTRO.format(
        ec=d.EC,
        regles=regles,
        n_existants=len(d.EXISTANTS),
        existants=existants,
        n_menus=len(d.MENUS),
        menu_panneau=d.MENU_PANNEAU_CABINET,
        menu_admin=d.MENU_ADMIN_CABINET,
        menus=menus,
        n_nouveaux=len(d.NOUVEAUX),
        nouveaux=nouveaux,
        reecrire=reecrire,
        questions=questions,
    )
    with open(os.path.join(SORTIE, "etude-ecrans.md"), "w", encoding="utf-8") as f:
        f.write(texte)


if __name__ == "__main__":
    ecrire_json()
    ecrire_md()
    print("écrit :", os.path.join(SORTIE, "etude-ecrans.json"), os.path.join(SORTIE, "etude-ecrans.md"))
