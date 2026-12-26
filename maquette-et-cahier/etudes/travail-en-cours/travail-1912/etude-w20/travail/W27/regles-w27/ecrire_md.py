import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import modifs
ICI = os.path.dirname(os.path.abspath(__file__))
r = json.load(open(os.path.join(ICI, 'resultat.json'), encoding='utf-8'))
L = []
a = L.append

a("# W27 · La caisse en option : étude des règles")
a("")
a("Étude seule : aucun fichier de règles n'est changé. Chaque changement proposé est dans `etude-regles.json` (fichier, ligne, texte actuel entier, texte nouveau entier, raison). Aucune ligne existante ne bouge : les changements se font dans la ligne, et les règles nouvelles s'ajoutent en fin de fichier.")
n_dans = sum(1 for e in r['entrees'] if e['actuel'])
n_fin = sum(1 for e in r['entrees'] if not e['actuel'])
n_releve = sum(1 for _ in open(os.path.join(ICI, 'releve5.txt'), encoding='utf-8'))
import couverture as _c
n_relues = sum(len(l) for g in _c.GROUPES.values() for l, _ in g)
a("")
a(f"Relevé : {n_releve} lignes des règles parlent de caisse, de ticket, d'espèces, de comptoir, de « Sur place », de dépôt de garantie, de détaxe ou de tables. {n_relues} sont relues et gardées telles quelles (section 5, chacune avec sa raison) ; {n_dans} lignes sont changées dans la ligne (section 4, quelques-unes hors du relevé) ; {n_fin} lignes s'ajoutent en fin de fichier (section 3). Contrôle : 0 erreur, chaque morceau changé trouvé une seule fois dans sa ligne, aucune autre ligne déplacée.")
a("")
a("## 1. L'idée en bref")
a("")
a("- « Caisse » veut dire deux choses dans les règles d'aujourd'hui :")
a("  - la **caisse au comptoir** : écran « Caisse », tickets, caisses personnelles, fond de caisse, comptage, ventes en attente, tables et addition, ticket de 80 mm, « Ma caisse » et « Les caisses » ;")
a("  - la **caisse sécurisée** : registre signé et ses six suites, journal des événements, clôture du jour et son ticket Z, clôtures du mois et de l'exercice, grands totaux, archives, attestation, base de l'e-reporting.")
a("- L'option payante est **la caisse au comptoir seule**. Elle est désactivée à la création de chaque établissement, proposée à la validation, et coûte 20 € HT par mois et par établissement où elle est active.")
a("- La **caisse sécurisée reste dans tout établissement**, gratuite, avec ou sans caisse au comptoir, cabinet compris. Sans elle, PILIQI perdrait l'e-reporting, qui part de la clôture du jour, et l'attestation.")
a("- Un **cabinet d'expertise comptable n'a jamais de caisse au comptoir** : rien ne la lui propose, et la base la refuse. Son établissement de facturation garde la caisse sécurisée de ses factures d'honoraires. Le choix de ses écrans revient à W28.")
a("- Pour éviter toute confusion, le mot « activer / désactiver » désigne l'option ; « ouvrir / fermer ma caisse » reste la caisse personnelle.")
a("")
a("## 2. Ce que dit la loi")
a("")
a("Source relue : BOFiP, BOI-TVA-DECLA-30-10-30 (fichier `sources/bofip-10691.txt` de W27).")
a("")
a("- § 1 : l'obligation vise l'assujetti qui vend à des particuliers et enregistre leurs paiements au moyen d'un logiciel ou d'un système de caisse ; elle « ne crée pas d'obligation de s'équiper d'un logiciel ou système de caisse ».")
a("- § 30 : un logiciel ou système de caisse est un système qui mémorise et enregistre, en dehors de la comptabilité, les paiements reçus pour une vente.")
a("- § 40 : un logiciel de gestion ou de facturation qui suit les paiements des particuliers est dans le champ ; dans un logiciel à plusieurs fonctions, seule la fonction d'encaissement doit être sécurisée.")
a("- La loi n'oblige donc personne à avoir une caisse au comptoir ; elle oblige à sécuriser les paiements de particuliers qu'on enregistre, factures comprises.")
a("- § 170 : clôtures du jour, du mois et de l'année obligatoires ; une remarque admet qu'un logiciel de facturation qui a une fonction de caisse s'en passe s'il donne, en cas de contrôle, le chiffre d'affaires d'une période. PILIQI garde quand même la clôture du jour, qui porte l'e-reporting (question Q1).")
a("- Les espèces ont cours légal et ne se refusent pas (code pénal, R. 642-3). Un établissement sans caisse au comptoir doit donc pouvoir noter un paiement en espèces (question Q3).")
a("- Ces textes sont ajoutés à `lois-a-relire.md` (W27-1), à relire avant le lot qui code l'option.")
a("")
a("## 3. Règles nouvelles (ajoutées en fin de fichier)")
a("")
for f, lignes in modifs.AJOUTS.items():
    a(f"### {f}")
    a("")
    a("```")
    for l in lignes:
        a(l)
    a("```")
    a("")
a("Marques : chaque règle porte la sienne. « Décision de l'éditeur » : le cabinet sans caisse. « Décision de l'éditeur, précisée par Claude, option recommandée » : la caisse désactivée à la création et proposée à la validation, son prix de 20 € HT et l'option des formules, sur la page publique comme dans l'espace de la société. « Décision de Claude, option recommandée » : tout le reste (couche légale gardée, table des périodes, « À faire », qui active, dates d'effet, ce que garde la désactivation, fermeture et cession, ventes sans caisse, démonstration, lecture hors portée).")
a("")
a("## 4. Lignes changées dans la ligne")
a("")
a("Chaque ligne garde son numéro. « Avant » et « Après » ne montrent que le morceau qui change ; le texte entier est dans le JSON.")
a("")
par = {}
for f, n, av, ap, rai in modifs.DANS_LA_LIGNE:
    par.setdefault((f, n), []).append((av, ap, rai))
debut = {(e['fichier'], e['ligne']): e['actuel'] for e in r['entrees'] if e['actuel']}
fichier_courant = None
for (f, n) in sorted(par):
    if f != fichier_courant:
        a(f"### {f}")
        a("")
        fichier_courant = f
    d = debut[(f, n)].strip()
    d = d[:110] + ('…' if len(d) > 110 else '')
    a(f"- **Ligne {n}** · début : « {d} »")
    for av, ap, rai in par[(f, n)]:
        a(f"  - Avant : « {av.strip()} »")
        a(f"  - Après : « {ap.strip()} »")
        a(f"  - Raison : {rai}")
    a("")
a("## 5. Lignes relues, laissées telles quelles")
a("")
a("Chaque ligne du relevé qui n'est pas changée est rangée ici avec sa raison ; le contrôle `couverture.py` vérifie qu'aucune ne manque (0 manquante, 0 en double).")
a("")
import couverture
for f in sorted(couverture.GROUPES):
    a(f"### {f}")
    a("")
    for lignes, raison in couverture.GROUPES[f]:
        a(f"- l. {', '.join(str(n) for n in lignes)} : {raison}.")
    a("")
a("## 6. Tailles après le changement (`len(texte)` en Python)")
a("")
a("| Fichier | Avant | Après | Lignes avant | Lignes après |")
a("|---|---:|---:|---:|---:|")
for t in r['tailles']:
    a(f"| {t['fichier']} | {t['avant']} | {t['apres']} | {t['lignes_avant']} | {t['lignes_apres']} |")
a("")
gros = max(r['tailles'], key=lambda x: x['apres'])
a(f"Tous restent sous 40 000 caractères. Le plus chargé est `{gros['fichier']}` ({gros['apres']:,}).".replace(",", " "))
a("")
a("## 7. Écrans touchés (à dessiner dans W27)")
a("")
a("Ces écrans suivent les options recommandées ; les codes sont ceux de la maquette.")
a("")
a("### Espace de la société")
a("")
for t in [
    "**E24.1** « Vérification validée : votre abonnement commence » (propriétaire) : un bloc « Caisse au comptoir » avec une case non cochée par établissement ouvert, « 20 € HT par mois », et le total qui change avec les cases ; la double authentification à la confirmation si une case est cochée. Version de l'administrateur : le même bloc sans case, « Seul le propriétaire active la caisse. »",
    "**N13.5** invitation d'un cabinet, « votre abonnement commence » : le même bloc.",
    "**A** « Créer un établissement », étape 3 « Votre vente » : la case « Caisse au comptoir · 20 € HT par mois » sous « Je vends moi-même ici » (société validée), avec pour « Restauration » la phrase sur les tables et l'addition ; l'étape 4 « Récapitulatif » redit le prix ; version de l'administrateur sans case.",
    "**E24.5** « Rouvrir un établissement » : la même case quand la caisse n'est pas active.",
    "**N24.5 / N1.1** liste des établissements : une pastille « Caisse » ou « Sans caisse » ; fiche de l'établissement : « Caisse au comptoir » avec « Activer » ou « Désactiver ».",
    "Nouvelles fenêtres : « Activer la caisse de [établissement] » (prix, date d'effet aujourd'hui, code de la double authentification) et « Désactiver la caisse » (« à la fin de ce jour, après la clôture de minuit », ce qui reste lisible, « Annuler » jusqu'à minuit).",
    "**N24.10 / N24.14** « Changer votre formule et vos options » : section « Caisses au comptoir », un interrupteur par établissement ouvert, et le total.",
    "**N24.11**, **E24.8** premières étapes et page « Vérification » : la ligne du prix, sans choix.",
    "Tableau de bord, « À faire » : « [Établissement] n'a pas de caisse : activez-la si vous vendez au comptoir. » avec « Activer » et « Pas de caisse ici ».",
    "« Les caisses » de l'espace de la société : seulement les établissements qui ont ou ont eu une caisse.",
    "**N24.6** facture de PILIQI : une ligne « Caisse au comptoir · [établissement] », jours comptés, TVA du territoire de l'établissement ; la facture de l'année et celle d'une hausse en cours d'année.",
]:
    a(f"- {t}")
a("")
a("### Panneau d'un établissement sans caisse")
a("")
for t in [
    "Menu : ni « Caisse », ni « Ma caisse » ni « Les caisses » ; « Clôtures » et « Registre sécurisé » à la place de « Clôtures de caisse » et « Caisse sécurisée » (Q8) ; « Moyens de paiement » à la place de « Réglages de la caisse ».",
    "**E6.2** « Factures » : ni filtre « Tickets » ni « Retrouver un ticket », tant que l'établissement n'a jamais eu de caisse.",
    "Fiche d'une facture, « Encaisser » : les espèces acceptées sans « Ouvrez votre caisse » ; le paiement porte « Hors des caisses ».",
    "« Clôtures » : sans bouton « Clôturer la journée », la clôture se faisant à minuit.",
    "Page d'une route de la caisse : « La caisse au comptoir n'est pas activée dans cet établissement. », avec « Activer la caisse » pour le propriétaire ; dans un établissement d'un cabinet, « Page introuvable. ».",
    "Séjour (Hébergement) : « Ajouter une consommation » ; dépôt de garantie (Location) et rachat (livre de police) en espèces : « Hors des caisses ».",
    "Tableau de bord du vendeur : sans « Ma caisse ».",
]:
    a(f"- {t}")
a("")
a("### Cabinet, éditeur, site public, démonstration")
a("")
for t in [
    "Cabinet : aucune caisse, ni case, ni option, ni écran de comptoir ; le choix des écrans de son établissement de facturation est dans W28.",
    "Éditeur : fiche d'une société (établissements : « caisse active » ou non), fiche de l'abonnement (caisses actives), **N25.16** facture de PILIQI.",
    "Site public **SP8** : dans « Vos options », « Des caisses au comptoir » (0 par défaut) ; ligne du tableau « Caisse au comptoir, par établissement : 20,00 € HT par mois » ; « Autant de caisses que vous voulez » remplacé ; la carte de la Simple dit « vente, devis, factures » au lieu de « vente, devis, caisse » ; « Chaque établissement chez lui : sa caisse » devient « sa caisse s'il en a une » ; la partie « Cabinets » dit qu'un cabinet n'a pas de caisse. **SP4** (caisse sécurisée) : « avec ou sans caisse au comptoir ».",
    "Démonstration : un établissement avec caisse et un établissement sans caisse.",
]:
    a(f"- {t}")
a("")
a("## 8. Questions à l'éditeur")
a("")
Q = [
 ("Q1 · Ce que paie l'option, et le cabinet",
  "la caisse au comptoir seule ; le registre signé, les clôtures faites d'elles-mêmes à minuit, le ticket Z, l'attestation et l'e-reporting restent gratuits dans tout établissement, l'établissement de facturation d'un cabinet compris, qui n'a jamais ni caisse au comptoir, ni caisse personnelle, ni écran de comptoir",
  "sans caisse au comptoir, ni registre ni clôtures, en s'appuyant sur la remarque du BOFiP (§ 170), le cabinet compris",
  "la caisse sécurisée seulement dans les établissements, ou le cabinet, qui déclarent encaisser des particuliers",
  "le BOFiP (§ 30 et 40) range dans les systèmes de caisse tout logiciel, même de facturation, qui enregistre les paiements de particuliers ; un cabinet facture parfois un particulier (le foyer d'un dirigeant) ; la clôture du jour porte l'e-reporting ; b ferait perdre l'attestation et l'e-reporting, c dépend d'une déclaration que PILIQI ne peut pas vérifier ; les écrans du cabinet se choisissent dans W28."),
 ("Q2 · Tickets sans caisse",
  "aucun ticket sans caisse active : les ventes y sont des factures",
  "les tickets faits hors de la caisse restent possibles partout ; seule la caisse au comptoir se paie",
  "des tickets hors de la caisse seulement pour l'hébergement et la restauration",
  "le ticket, le client comptoir, le bon d'avoir et la détaxe sont des outils du comptoir ; a est le plus simple et donne sa valeur à l'option. Conséquence à lire avant de choisir : les tickets ne comptent jamais dans le forfait des factures, une facture compte (20 comprises, puis les factures en plus) ; avec a, chaque vente d'un établissement sans caisse est une facture comptée (voir Q10)."),
 ("Q3 · Espèces sans caisse",
  "elles se notent depuis la fiche, « Hors des caisses », au nom de qui les note, sous les mêmes plafonds",
  "elles sont refusées sans caisse",
  "elles demandent d'activer la caisse",
  "les espèces ont cours légal et ne se refusent pas (code pénal, R. 642-3) ; le registre signe chaque paiement, caisse ou non ; c ferait payer 20 € HT pour un seul paiement en espèces."),
 ("Q4 · Prix",
  "20 € HT par mois et par caisse active, aucune comprise, au même prix dans chaque formule",
  "une caisse comprise dans l'Étendue et la Complète, 20 € HT les suivantes",
  "un autre prix, par exemple 10 € HT dans la Simple",
  "c'est la proposition de l'éditeur, simple à lire. Conséquence : une boutique seule dans la Simple paie 33 € HT par mois au lieu de 13 € avec sa caisse ; sans caisse, elle paie 13 € mais chaque vente devient une facture comptée, au-delà des 20 comprises (voir Q10)."),
 ("Q5 · Quand la désactivation prend effet",
  "à la fin du jour, après la clôture de minuit, le jour étant compté",
  "aussitôt, refusée tant qu'une caisse personnelle est ouverte, qu'un panier ou une table attend, ou que la journée n'est pas clôturée",
  "le 1er du mois suivant, comme une baisse de formule",
  "a n'a besoin d'aucune garde (la clôture de minuit ferme tout) et se compte par jour comme un établissement en plus ; b bloque le propriétaire ; c fait payer des jours sans caisse."),
 ("Q6 · Fermeture et réouverture d'un établissement",
  "la caisse garde son état, aucun jour ne compte pendant la fermeture, et elle reprend à la réouverture ; la cession la désactive pour toujours",
  "la fermeture la désactive et la réouverture la propose de nouveau",
  "la fermeture temporaire la garde, la fermeture pour cessation la désactive",
  "a suit l'établissement en plus, qui reprend à sa réouverture ; b oblige le propriétaire à refaire la double authentification après chaque fermeture."),
 ("Q7 · Qui active la caisse",
  "le propriétaire seul, la double authentification redemandée, comme toute option",
  "aussi l'administrateur autorisé à créer les établissements",
  "aussi le responsable de l'établissement",
  "la caisse change le prix de l'abonnement, que seul le propriétaire change ; c montrerait un prix dans un établissement, ce que les règles refusent."),
 ("Q8 · Noms des pages dans un établissement sans caisse",
  "« Registre sécurisé » et « Clôtures » sans caisse, les noms d'aujourd'hui gardés là où elle est active",
  "les noms d'aujourd'hui partout (« Caisse sécurisée », « Clôtures de caisse »)",
  "les nouveaux noms partout",
  "« Clôtures de caisse » ne veut rien dire pour qui n'a pas de caisse ; la page montre les clôtures du jour, du mois et de l'exercice, d'où « Clôtures » ; a ne change que ses pages, c changerait le menu de milliers de pages de la maquette."),
 ("Q9 · Où proposer la caisse",
  "une case non cochée à la validation et à l'étape « Votre vente » de la création et de la réouverture, puis une ligne de l'« À faire » retirée par « Pas de caisse ici », sans cloche",
  "la même chose, plus une cloche",
  "seulement sur la fiche de l'établissement dans l'espace de la société",
  "la proposition arrive au bon moment, ne bloque rien et ne revient pas sans fin."),
 ("Q10 · Factures comptées sans caisse",
  "rien ne change : toute facture émise compte dans le forfait, celle d'un établissement sans caisse comme les autres",
  "une facture payée sur-le-champ par un particulier dans un établissement sans caisse ne compte pas, comme un ticket",
  "plus de factures comprises dans la Simple (par exemple 50) pour qui n'a aucune caisse",
  "a garde une règle simple et sûre (une facture est une facture) ; b demande de juger chaque facture et ferait de la facture un ticket gratuit ; c change le prix des formules, que seul l'éditeur fixe."),
]
for titre, oa, ob, oc, raison in Q:
    a(f"### {titre}")
    a("")
    a(f"- a (recommandée) : {oa}.")
    a(f"- b : {ob}.")
    a(f"- c : {oc}.")
    a(f"- Pourquoi a : {raison}")
    a("")
open(os.path.join(os.path.dirname(ICI), 'etude-regles.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
json.dump([{'titre': q[0], 'a': q[1], 'b': q[2], 'c': q[3], 'raison': q[4]} for q in Q], open(os.path.join(ICI, 'questions.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('écrit')
