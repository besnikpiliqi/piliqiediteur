import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24e')
from gen24e import *

def b_nonlie(old, d):      # pages 1 et 2 (fond)
    return full(old, d, fige='10/12/2027')

def b_apres(old, d):       # page 3
    return full(old, d, fige='10/12/2027')

def b_partiel(old, d):
    p = re.search(r'</div><p>(.*?)</p><p class="note17 note17--inf">(.*?)</p>', old, re.S)
    t1, t2 = p.group(1), re.sub(r' \((?:[\w-]+\.md l\. \d+)\)', '', p.group(2))
    h = ph2_simple('TVA de novembre 2027')
    h += '<section class="card ">' + g.callout('info', '<p class="coq">%s</p>' % t1) + g.callout('info', '<p class="coq">%s</p>' % t2) + '</section>'
    return h

def b_lecture(phrase_re):
    def f(old, d):
        p = re.search(phrase_re, old, re.S).group(1)
        h = ph2_simple('TVA de novembre 2027')
        h += '<section class="card ">' + g.callout('info', '<p class="coq">%s</p>' % p) + '</section>'
        h += g.annee_card(old)
        return h
    return f
b_termine = b_lecture(r'</div><p>(Votre production.*?)</p></section>')
b_suspendue = b_lecture(r'</div><p>(La société.*?)</p></section>')

def b_trim(old, d):
    tl = g.tiles_from(old)
    secs = sections(old)
    h = CREDIT_HAUT + ph2_old(old, tl) + g.tiles_html(tl) + steps_old(old)
    n = re.search(r'(\d+) charges? à valider', tl[1][3]).group(1)
    h += g.callout('warn', '<b>%s&nbsp;charges de la période sont à valider.</b><p class="coq">Leur TVA n’entre dans la déclaration qu’une fois validées.</p>' % n)
    rg = regles_card().replace('CA3 mensuelle, sur option.', 'CA3 trimestrielle.')
    h += rg + CREDIT_CARD
    for s in secs[1:4]:
        h += kv_card(s)
    return h

def b_cartes(old, d):
    secs = sections(old)
    h = ''
    # phrase grise éventuelle avant les cartes
    m = re.match(r'<p class="ligne-grise"[^>]*><svg.*?</svg>(.*?)</p>', old, re.S)
    if m: h += g.callout('info', '<p class="coq">%s</p>' % m.group(1))
    for s in secs:
        h += card_from_carte(s)
    return h

PAGES = [
  ('images-module-17', 'R17.1-tva-dossier-non-lie', b_nonlie, BANDE_P),
  ('images-module-17', 'R17.1-tva-noter-le-depot', b_nonlie, BANDE_F),
  ('images-module-17', 'N17.1-tva-dossier-non-lie-apres-note-depot-ca3-etat-de', b_apres, BANDE_P),
  ('images-module-17', 'R17.1-tva-lien-partiel', b_partiel, BANDE_P),
  ('images-module-17', 'R17.1-tva-lien-termine', b_termine, BANDE_P),
  ('images-module-17', 'R17.1-tva-societe-suspendue', b_suspendue, BANDE_P),
  ('images-module-17', 'R17.1-tva-trimestrielle-marge-et-ventes-dans-l-union', b_trim, BANDE_P),
  ('images-module-14', 'N14.4-tva-sur-la-marge-cabinet', b_cartes, BANDE_P),
  ('images-module-14', 'N14.4-ventes-dans-l-union-et-e-reporting-cabinet', b_cartes, BANDE_P),
  ('images-module-14', 'N14.4-lien-sans-tous-les-etablissements', b_cartes, BANDE_P),
  ('images-module-14', 'N14.5-guichet-unique-oss-cabinet', b_cartes, BANDE_P),
]
EDITS = {
 'R17.1-tva-trimestrielle-marge-et-ventes-dans-l-union': [('de N14.4 sous la déclaration, tels qu’ils sont dessinés (tva-exigible', 'de N14.4 sous la déclaration, chacun dans une carte (tva-exigible')],
 'N14.5-guichet-unique-oss-cabinet': [('les deux cartes et leur forme de N14.4-ventes-dans-l-union-et-e-reporting-cabinet.', 'les cartes « Ventes dans l’Union européenne » et « E-reporting du mois » de N14.4-ventes-dans-l-union-et-e-reporting-cabinet, dessinées comme les autres cartes de l’onglet.')],
}
if __name__ == '__main__':
    noms = sys.argv[1:]
    for dos, n, b, bande in PAGES:
        if noms and n not in noms: continue
        print(n, ecrire_page(dos, n, b, bande, EDITS.get(n, ())))
