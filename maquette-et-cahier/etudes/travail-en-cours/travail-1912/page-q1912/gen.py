import html
import json
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
espace = {}
exec(compile(open(os.path.join(ICI, "questions.py"), encoding="utf-8").read(), "questions.py", "exec"), espace)
GROUPES = espace["GROUPES"]
Q = espace["Q"]
NOMS = dict(GROUPES)


def e(t):
    return html.escape(t, quote=True)


def ancre(i):
    return "q-" + "".join(c if c.isalnum() else "-" for c in i)


def tuile(q):
    i, g, court, _t, _c, _o, app, imp = q
    cls = "t t--" + g + (" t--imp" if imp else "")
    return (
        f'<li><a class="{cls}" href="#{ancre(i)}" data-tuile="{e(i)}">'
        f'<span class="t__id">{e(i)}</span><span class="t__nom">{e(court)}</span>'
        f'<span class="t__etat" data-tetat="{e(i)}">{"Votre décision reste" if app != "a" else "a appliquée"}</span></a></li>'
    )


def article(q):
    i, g, _court, titre, ctx, opts, app, imp = q
    corps = f'<div class="q__corps"><p>{e(ctx)}</p></div>' if ctx else ""
    boutons = []
    for l, texte in opts:
        badges = []
        if l == "a":
            badges.append("Recommandée")
        if l == app:
            badges.append("appliquée sans réponse" if app == "a" else "appliquée aujourd’hui : votre décision")
        badge = f'<span class="badge">{e(", ".join(badges).capitalize())}</span>' if badges else ""
        boutons.append(
            f'<button type="button" class="opt" data-q="{e(i)}" data-l="{l}" aria-pressed="false">'
            f'<span class="lettre">{l}</span><span class="otexte">{badge}{e(texte)}</span></button>'
        )
    etiquette = f'<span class="q__groupe g--{g}">{e(NOMS[g])}</span>'
    imp_t = '<span class="q__imp">Importante</span>' if imp else ""
    return (
        f'<article class="q" id="{ancre(i)}"><header class="q__tete"><span class="q__id">{e(i)}</span>'
        f'<h3>{e(titre)}</h3>{imp_t}{etiquette}<span class="q__etat" data-etat="{e(i)}"></span></header>{corps}'
        f'<div class="opts" role="group" aria-label="Options de {e(i)}">{"".join(boutons)}</div>'
        f'<label class="rq"><span>Remarque (facultative)</span><textarea id="rq-{ancre(i)}" data-rq="{e(i)}" rows="2" '
        f'placeholder="Écrivez ici ce que vous voulez changer"></textarea></label></article>'
    )


importantes = [q for q in Q if q[7]]
sections = ['<section aria-labelledby="t-imp"><h2 id="t-imp">Les cinq qui comptent le plus</h2>'
            '<p class="chapo">Elles changent un prix, un remboursement, la sécurité ou le lot du paiement en ligne.</p>'
            + "".join(article(q) for q in importantes) + "</section>"]
for g, nom in GROUPES:
    qs = [q for q in Q if q[1] == g and not q[7]]
    if not qs:
        continue
    sections.append(f'<section aria-labelledby="t-{g}"><h2 id="t-{g}">{e(nom)}</h2>' + "".join(article(q) for q in qs) + "</section>")

legende = "".join(f'<span class="lg g--{g}"><i></i>{e(n)}</span>' for g, n in GROUPES)
tuiles = "".join(tuile(q) for q in importantes) + "".join(tuile(q) for g, _n in GROUPES for q in Q if q[1] == g and not q[7])
plan = {"questions": [{"id": q[0], "titre": q[3], "opts": [o[0] for o in q[5]], "applique": q[6]} for q in Q]}
plan_json = json.dumps(plan, ensure_ascii=False).replace("<", "\\u003c")

gabarit = open(os.path.join(ICI, "gabarit.html"), encoding="utf-8").read()
sortie = (gabarit
          .replace("@@NB@@", str(len(Q)))
          .replace("@@IMP@@", str(len(importantes)))
          .replace("@@RESTE@@", str(sum(1 for q in Q if q[6] != "a")))
          .replace("@@LEGENDE@@", legende)
          .replace("@@TUILES@@", tuiles)
          .replace("@@SECTIONS@@", "".join(sections))
          .replace("@@PLAN@@", plan_json))
assert "@@" not in sortie
open(os.path.join(ICI, "questions-19-12.html"), "w", encoding="utf-8").write(sortie)
print("ok", len(sortie))
