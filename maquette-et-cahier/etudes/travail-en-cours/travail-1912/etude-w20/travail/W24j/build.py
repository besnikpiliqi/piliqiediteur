import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *

SIEGE = {
    'R18.3-juridique-comptes-approuves': 'ZA des Grands Champs, lot 12, 69800 Saint-Priest',
    'R18.3-juridique-comptes-a-approuver': '112 rue Oberkampf, 75011 Paris',
    'R18.3-juridique-associe-unique-dirigeant': '7 rue Talensac, 44000 Nantes',
    'N18.3-apercu-document-juridique-depose-recepisse-depot': '112 rue Oberkampf, 75011 Paris',
}
CHIP = {'pastille--ok': 'chip ok', 'pastille--attention': 'chip warn', 'pastille--danger': 'chip bad', 'pastille--info': 'chip info', 'pastille--neutre': 'chip'}
GESTES = ['Programmer l’approbation des comptes 2027', 'Déposer une décision signée', 'Noter une distribution', 'Noter une formalité']


def chip(past):
    cl = [CHIP[c] for c in past.get('class', []) if c in CHIP][0]
    return '<span class="%s">%s</span>' % (cl, e(tx(past)))


def ligne(ev, date, cls_chip, etat, detail='', action=''):
    return ('<tr><td data-l="Événement"><b>%s</b>%s</td><td data-l="Date">%s</td><td data-l="État"><span class="%s">%s</span></td><td data-l="" class="jur-a">%s</td></tr>'
            % (e(ev), '<small class="muted">%s</small>' % e(detail) if detail else '', e(date), cls_chip, e(etat), action))


def table(rows):
    return ('<div class="tw"><table class="t jur"><thead><tr><th>Événement</th><th>Date</th><th>État</th><th></th></tr></thead><tbody>'
            + ''.join(rows) + '</tbody></table></div>')


def parse_table(tab):
    rows = []
    for r in tab.find_all('div', class_='tab13__ligne', recursive=False):
        c = r.find_all('div', recursive=False)
        b = c[0].find('b')
        petit = c[0].find('span', class_='petit13')
        past = c[2].find('span', class_='pastille')
        a = c[3].find('a')
        rows.append({'ev': tx(b), 'detail': tx(petit), 'date': tx(c[1]), 'past': past, 'action': str(a) if a else ''})
    return rows


def refuse(texte):
    return '<span class="geste-refuse13">%s%s</span>' % (LOCK, e(texte))


def carte_vie(sec, nom):
    out = '<section class="card"><div class="ch"><h3>Vie sociale</h3></div>'
    for ch in sec.find_all(recursive=False):
        cl = ch.get('class', [])
        if 'carte__tete' in cl:
            continue
        if ch.name == 'p' and 'note17' in cl:
            out += str(ch)
        elif 'tab13' in cl:
            rows = parse_table(ch)
            html_rows = []
            for i, r in enumerate(rows):
                detail = r['detail']
                if nom == 'R18.3-juridique-comptes-approuves' and i == 0:
                    detail = 'Procès-verbal d’assemblée déposé par Marc L. le 25/06/2027'
                html_rows.append(ligne(r['ev'], r['date'], chip(r['past']).split('"')[1], tx(r['past']), detail, r['action']))
                if nom == 'R18.3-juridique-comptes-approuves' and i == 0:
                    html_rows.append(ligne('Affectation du résultat 2026', r['date'], 'chip ok', 'Fait', 'Bénéfice 2026 de 58 640,00 € affecté en autres réserves'))
                if nom == 'R18.3-juridique-associe-unique-dirigeant' and i == 0:
                    html_rows.append(ligne('Affectation du résultat 2026', r['date'], 'chip ok', 'Fait', 'Bénéfice 2026 de 22 900 € affecté en réserves'))
            out += table(html_rows)
            if nom == 'R18.3-juridique-delai-passe':
                out += '<div class="acts">' + ''.join(refuse(g) for g in GESTES) + '</div>'
        elif 'barre17' in cl:
            out += '<div class="acts">' + ''.join(str(a) for a in ch.find_all('a')) + '</div>'
        else:
            raise AssertionError(str(ch)[:100])
    return out + '</section>'


def cle(c):
    return '<li><span>%s</span><span>%s</span></li>' % (e(c[0]), e(c[1]))


def carte_assoc(sec, nom):
    out = '<section class="card"><div class="ch"><h3>Associés et réglages juridiques</h3></div><ul class="kv">'
    for d in sec.find('dl').find_all('div', recursive=False):
        if tx(d.find('dt')) == 'Clôture':
            out += cle(('Siège', SIEGE[nom]))
        out += cle((tx(d.find('dt')), tx(d.find('dd'))))
    out += '</ul>'
    for ch in sec.find_all(recursive=False):
        cl = ch.get('class', [])
        if ch.name == 'div' and ('cond18' in cl or 'champ' in cl):
            out += str(ch)
        elif 'barre17' in cl:
            out += '<div class="acts">' + ''.join(str(a) for a in ch.find_all('a')) + '</div>'
    return out + '</section>'


def refait(s, nom):
    tete, vue, queue = coupe(s)
    soup = BeautifulSoup('<div id="w">' + vue + '</div>', 'html.parser')
    secs = soup.find('div', id='w').find_all('section', recursive=False)
    assert 1 <= len(secs) <= 2
    gauche = carte_vie(secs[0], nom)
    corps = '<div class="grid g2"><div class="col">' + gauche + '</div>'
    if len(secs) == 2:
        corps += '<div class="col">' + carte_assoc(secs[1], nom) + '</div>'
    corps += '</div>'
    return tete + CSS + '<div class="tabp">' + corps + '</div>' + queue


LIGNES = {
    'R18.3-juridique-comptes-approuves': ' La ligne « Affectation du résultat 2026 » du modèle a sa place dans le tableau (le bénéfice 2026 de 58 640,00 €, que la page portait dans la ligne de l’approbation) ; « Résultat 2027 provisoire » du modèle n’est pas repris : le cabinet n’a ni chiffre clé ni résultat de son client (cabinet-hors-des-etablissements.md l. 22) ; la ligne « Siège » est reprise, avec l’adresse du dossier telle que la donne la maquette (m01.js l. 54).',
    'R18.3-juridique-comptes-a-approuver': ' « Résultat 2027 provisoire » du modèle n’est pas repris : le cabinet n’a ni chiffre clé ni résultat de son client (cabinet-hors-des-etablissements.md l. 22) ; la ligne « Siège » est reprise, avec l’adresse du dossier telle que la donne la maquette (m01.js l. 70).',
    'R18.3-juridique-associe-unique-dirigeant': ' La ligne « Affectation du résultat 2026 » du modèle a sa place dans le tableau, avec le bénéfice 2026 de 22 900 € affecté en réserves que montre l’espace de J. Masson sur le même dossier (N18.3-juridique-espace-jm-j-masson-proprietaire-sarl-t, E18.4) ; « Résultat 2027 provisoire » du modèle n’est pas repris : le cabinet n’a ni chiffre clé ni résultat de son client (cabinet-hors-des-etablissements.md l. 22) ; la ligne « Siège » est reprise, avec l’adresse du dossier telle que la donne la maquette (m01.js l. 74).',
    'R18.3-juridique-delai-passe': ' Le dossier n’ayant pas de signataire valable, les quatre gestes du modèle y sont montrés refusés (cadenas) : rien ne se dépose, ne se note ni ne se remet (equipe-du-cabinet.md l. 27 et l. 31) ; la colonne de la fiche juridique n’y est pas : la page n’a pas de fiche.',
}


def construit(p):
    s = open(AVANT + p, encoding='utf-8').read()
    nom = os.path.basename(p)[:-5]
    t = refait(s, nom)
    if PAGES[p] == 'F':
        li = L_FOND % FOND_DE[nom]
        if nom in SIEGE:
            li = li[:-len('</li>')] + ' La fiche y a aussi sa ligne « Siège », comme sur la page refaite.</li>'
    else:
        li = L_PAGE
        if nom in LIGNES:
            li = li[:-len('</li>')] + LIGNES[nom] + '</li>'
    return edite_bande(t, li)


if __name__ == '__main__':
    cibles = sys.argv[1:]
    for p in LISTE:
        nom = os.path.basename(p)[:-5]
        if cibles and nom not in cibles: continue
        t = construit(p)
        open(EC + p, 'w', encoding='utf-8').write(t)
        print('écrit', p, len(t))
