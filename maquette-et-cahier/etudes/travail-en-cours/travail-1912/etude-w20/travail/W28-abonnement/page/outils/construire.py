# Assemble SP17 à partir de SP8 (style, pictogrammes, en-tête, pied de page) et des trois morceaux de ce dossier.
import base64, pathlib, re, urllib.parse

ici = pathlib.Path(__file__).resolve().parent
M = pathlib.Path("/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/site-public")
sp8 = (M / "SP8-abonnements.html").read_text(encoding="utf-8")

def un(motif):
    r = re.search(motif, sp8, re.S)
    assert r, motif
    return r.group(0)

style = re.search(r"<style>(.*?)</style>", sp8, re.S).group(1)
police = base64.b64encode((M / "polices" / "inter-latin-wght-normal.woff2").read_bytes()).decode()
ancien = 'url("polices/inter-latin-wght-normal.woff2")'
assert ancien in style
style = style.replace(ancien, 'url(data:font/woff2;base64,' + police + ')')
icone = "data:image/svg+xml," + urllib.parse.quote((M / "favicon.svg").read_text(encoding="utf-8").strip())
sprite = un(r'<svg class="sprite".*?</svg>(?=\s*<a class="evitement")')
evitement = un(r'<a class="evitement"[^>]*>[^<]*</a>')
utile = un(r'<div class="utile">.*?</div></div>')
entete = un(r'<header class="entete">.*?</header>')
# La page est une sous-page d'« Abonnements » : la rubrique reste marquée, sans se dire « la page ».
entete = entete.replace('aria-current="page"', 'aria-current="true"')
pied = un(r'<footer class="pied">.*?</footer>')

page = (
    '<!DOCTYPE html>\n<html lang="fr"><head><meta charset="utf-8">'
    '<meta name="viewport" content="width=device-width, initial-scale=1">'
    '<title>PILIQI · Abonnement des cabinets</title>'
    '<meta name="description" content="Site public de PILIQI : l’Offre cabinet, à 0 € HT par mois pour tout cabinet inscrit au tableau de l’Ordre, et ce qui se paie en plus">'
    '<link rel="icon" href="' + icone + '" type="image/svg+xml">'
    '<style>' + style + '\n' + (ici / "style.css").read_text(encoding="utf-8") + '</style></head><body>'
    + sprite + '\n' + evitement + '\n' + (ici / "note.html").read_text(encoding="utf-8") + utile + entete + '\n'
    + (ici / "corps.html").read_text(encoding="utf-8") + pied
    + '\n<script>\n' + (ici / "script.js").read_text(encoding="utf-8") + '</script></body></html>\n'
)
sortie = ici.parent / "SP17-abonnement-des-cabinets.html"
sortie.write_text(page, encoding="utf-8")
print(sortie, len(page.encode()), "octets")
