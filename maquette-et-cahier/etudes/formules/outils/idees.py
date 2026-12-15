"""Écrit idees-site.json et idees-site.md (idées 400 et suivantes de la page « Abonnements » et de l'accueil).
Usage : python3 -I idees.py ../idees-site.json ../idees-site.md"""
import json, sys
out_json, out_md = sys.argv[1], sys.argv[2]
SRC_REG = "`comparaison/formules/regles-proposees.md`"
COND = "QA1 de l'étude des formules (Q24.1)"
I = [
 {"n": 400, "page": "Abonnements", "section": "Questions", "type": "Question",
  "texte": "Prix et formules. Cette idée remplace l'option a de l'idée 114 (« Un seul prix par établissement ouvert et par mois, toutes les fonctions comprises »), que la décision de l'éditeur du 14/12/2026 (plusieurs formules, `abonnements.md` l. 25) ne permet plus.",
  "source": "`abonnements.md` (« de la formule de base à la formule complète, qui a toutes les fonctions de PILIQI ») ; `comparaison/formules/questions.txt`, QA1.",
  "conditionnelle": None,
  "options": [
   {"lettre": "a", "texte": "Trois formules, un prix HT par établissement compté et par mois : Légère 15 € (50 factures par mois), Étendue 29 € (300 factures, chiffres clés, graphiques, « Trésorerie »), Complète 49 € (sans limite, toutes les fonctions) ; au-delà de la limite, 0,20 € HT par facture, plafonné ; aucune formule mise en avant.", "recommandee": True},
   {"lettre": "b", "texte": "Deux formules : Légère 15 € (50 factures) et Complète 49 € (sans limite, toutes les fonctions).", "recommandee": False},
   {"lettre": "c", "texte": "Les trois formules de a, sans aucune fonction réservée : seule la limite de factures change.", "recommandee": False}]},
 {"n": 401, "page": "Abonnements", "section": "Les formules", "type": "Contenu",
  "texte": "Trois formules, un prix par établissement et par mois. Légère : 15 € HT, jusqu'à 50 factures par mois. Étendue : 29 € HT, jusqu'à 300 factures, avec vos chiffres clés, vos graphiques et votre trésorerie. Complète : 49 € HT, sans limite, avec toutes les fonctions.",
  "source": SRC_REG + " (« Les trois formules, prix HT par établissement compté et par mois ») ; `abonnements.md` (« chacune avec son prix mensuel HT par établissement compté, ses limites et ses fonctionnalités, datées »).",
  "conditionnelle": COND + " ; si l'éditeur retient aussi QL3, QL4 et QL8 de l'étude des logiciels, l'Étendue nomme en plus « vos semaines à venir, vos commandes proposées depuis le stock bas, votre remise de fidélité »", "options": []},
 {"n": 402, "page": "Abonnements", "section": "Les formules", "type": "Contenu",
  "texte": "Seules vos factures comptent. Vos tickets, vos avoirs et vos factures d'acompte ne comptent jamais, ni la facture qui remplace une facture annulée par un avoir : corriger une facture ne vous coûte rien.",
  "source": SRC_REG + " (« ne comptent jamais les tickets, les avoirs, les devis, les reçus, les factures d'acompte ni la facture qui remplace une facture de la série « FAC » annulée par un avoir »).",
  "conditionnelle": "QA2 de l'étude des formules", "options": []},
 {"n": 403, "page": "Abonnements", "section": "Au-delà de la limite", "type": "Contenu",
  "texte": "Au-delà de la limite, rien ne s'arrête : vos factures partent et votre caisse vend. Chaque facture en plus coûte 0,20 € HT, et votre mois ne coûte jamais plus que la formule du dessus. Vous êtes prévenu à 80 % de la limite.",
  "source": SRC_REG + " (« Une limite de formule ne bloque jamais rien, ni une facture, ni une vente à la caisse ») et (« À 80 % de la limite, à la limite et à la première facture au-delà ») ; `abonnements.md` (« Ni un impayé, ni une suspension, ni une limite de formule ne bloque jamais »).",
  "conditionnelle": "QA3 et QA4 de l'étude des formules", "options": []},
 {"n": 404, "page": "Abonnements", "section": "Les formules", "type": "Forme",
  "texte": "« Quelle formule pour vous ? » : deux champs, le nombre d'établissements et les factures d'un mois ; la page montre le prix de chaque formule, supplément compris, et la moins chère pour ce nombre, sans appel au serveur et sans badge « populaire » ; elle remplace le calculateur à un seul prix de l'idée 113.",
  "source": "`ecrans.md` (« Un geste qui ne change que l'affichage n'appelle jamais le serveur ») ; " + SRC_REG + ".",
  "conditionnelle": COND, "options": []},
 {"n": 405, "page": "Abonnements", "section": "Questions", "type": "Question",
  "texte": "Ce qui est compris dans chaque formule. Cette idée remplace l'option a de l'idée 117 (« Tout compris, dit en clair sous les prix ») : avec plusieurs formules, « tout compris » ne vaut plus que pour la Complète.",
  "source": "`abonnements.md` (« Ni un impayé, ni une suspension, ni une limite de formule ne bloque jamais ») ; `societe-et-etablissements.md` (« Ce qu'a tout établissement, sans case ») ; `comparaison/formules/etude-formules.md`, § 5.",
  "conditionnelle": None,
  "options": [
   {"lettre": "a", "texte": "Un bloc « Dans chaque formule » sous le tableau : caisse sécurisée et clôtures, facture électronique par plateforme agréée, comptabilité et FEC, courrier recommandé de la vérification, comptes et caisses sans limite, export complet au départ ; « Aucun frais d'installation, aucun frais de départ ».", "recommandee": True},
   {"lettre": "b", "texte": "« Tout compris » sous la seule formule Complète, et la liste des fonctions sous chacune des deux autres.", "recommandee": False}]},
 {"n": 406, "page": "Abonnements", "section": "Changer de formule", "type": "Contenu",
  "texte": "Changez de formule quand vous voulez. Pour monter, c'est dès aujourd'hui ; pour descendre, à la date que vous choisissez. Le jour du changement compte à la plus haute des deux, et rien de vos données ne s'efface.",
  "source": SRC_REG + " (« monter prend effet le jour même, descendre à la fin du jour qu'il choisit ») et (« Descendre n'efface rien »).",
  "conditionnelle": "QA7 de l'étude des formules", "options": []},
 {"n": 407, "page": "Abonnements", "section": "Nouveau prix", "type": "Contenu",
  "texte": "Pendant vos douze premiers mois, chaque formule garde le prix, la limite et le supplément du jour de votre validation, même si vous en changez.",
  "source": SRC_REG + " (« la société garde, pour chaque formule, le prix, la limite et le supplément en vigueur à sa validation ») ; `abonnements.md` (« aucune hausse dans les douze mois qui suivent la validation de la société »).",
  "conditionnelle": "QA7 de l'étude des formules", "options": []},
 {"n": 408, "page": "Abonnements", "section": "Cabinets d'expertise comptable", "type": "Contenu",
  "texte": "Cabinets : vous choisissez votre formule comme toute société, et chacune a toutes vos fonctions de cabinet, sans prix par dossier. Vos clients paient leur propre abonnement ; leur formule ne change rien à ce que vous voyez.",
  "source": SRC_REG + " (« Un cabinet choisit sa formule comme toute société ») et (« la formule d'une société ne change jamais ce que lisent ou font son cabinet lié et son expert-comptable déclaré ») ; `abonnements.md` (« Chaque société paie son propre abonnement »).",
  "conditionnelle": "QA6 de l'étude des formules", "options": []},
 {"n": 409, "page": "Abonnements", "section": "La page", "type": "Forme",
  "texte": "Les trois prix s'écrivent toujours ensemble, HT d'abord, puis TTC à 20 %, à 8,5 % et sans TVA ; jamais « dès », « à partir de », prix barré ni badge « populaire » ; c'est la phrase de prix de l'idée 113, devenue celle des trois formules.",
  "source": "`comparaison/formules/etude-formules.md`, § 3 (« dès », prix barrés et badges relevés chez Dougs, Sage, Sellsy et Axonaut).",
  "conditionnelle": COND, "options": []},
 {"n": 410, "page": "Accueil", "section": "Prix", "type": "Contenu",
  "texte": "Trois formules : 15 €, 29 € ou 49 € HT par établissement et par mois, sans engagement.",
  "source": SRC_REG + " (« Les trois formules ») ; `abonnements.md` (« La société résilie à tout moment, en ligne, sans frais ni préavis »).",
  "conditionnelle": COND, "options": []},
]
for x in I:
    assert set(x) == {"n", "page", "section", "type", "texte", "source", "conditionnelle", "options"}
    assert x["type"] in ("Contenu", "Forme", "Question")
    if x["type"] == "Question":
        assert sum(o["recommandee"] for o in x["options"]) == 1
json.dump(I, open(out_json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
with open(out_md, "w", encoding="utf-8") as m:
    m.write("## Ajout du 14/12/2026 : les formules d'abonnement (idées 400 à 410)\n\n")
    m.write("Étude des formules du 14/12/2026 (`comparaison/formules/etude-formules.md`), après la décision de l'éditeur du 14/12/2026 : plusieurs formules, de la base à la complète (`abonnements.md` l. 25). ")
    m.write("Les idées partent de 400. Elles remplacent l'option a de l'idée 114 (un seul prix, tout compris : idée 400) et l'option a de l'idée 117 (« Tout compris » : idée 405) ; ")
    m.write("l'idée 404 remplace le calculateur à un seul prix de l'idée 113, et l'idée 409 sa phrase de prix. Chaque idée « Contenu » ou « Forme » ne vaut que si l'éditeur retient l'option a de la question qu'elle nomme ; les prix restent soumis à son accord écrit (Q24.1).\n\n")
    page = None
    for x in I:
        if x["page"] != page:
            page = x["page"]
            m.write(f"### {page}\n\n")
        m.write(f"**{x['n']}. {x['type']}.** {x['texte']}\n")
        for o in x["options"]:
            m.write(f"- **{o['lettre']}{' (décision de Claude, option recommandée)' if o['recommandee'] else ''}** : {o['texte']}\n")
        if x["source"]:
            m.write(f"- Source : {x['source']}\n")
        if x["conditionnelle"]:
            m.write(f"- Vaut si : {x['conditionnelle']}.\n")
        m.write("\n")
print(len(I), "idées", I[0]["n"], "à", I[-1]["n"])
