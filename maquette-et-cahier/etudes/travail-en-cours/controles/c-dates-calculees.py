"""Contrôle venu de l'étude V (branché dans controles/ le 15/12/2026) : date calculée qui ne suit plus sa date de départ (suites-apres-u.md l. 17, N7.4).

Une date ou un nombre de jours calculés à partir d'une date de départ (la date d'une facture, le jour de l'écran) doit
suivre cette date de départ. Le contrôle lit le texte de l'écran (sans la bande, les scripts ni les styles) de chaque page
suivie et compare :

 - « Facture du D : N jours » : N = jour de l'écran − D ;
 - « … du Ne jour (D2) », dans la même phrase qu'une « Facture du D » : D2 = D + N jours de calendrier (le 31e jour d'une
   facture du 12/11/2027 est le 13/12/2027 : territoires-et-ventes-hors-de-france.md l. 85 et l. 86) ;
 - « Facture du D » et « Émise le D1 » sur le même écran : D = D1 (la facture dont parle la phrase est celle de l'écran) ;
 - une preuve de sortie (MRN, certification de sortie, document de transport, lettre de voiture, attestation) datée avant
   l'émission de sa facture (« Émise le D1 ») : une sortie de l'Union prouve la livraison de la facture, elle ne la précède
   pas sur ces écrans (territoires-et-ventes-hors-de-france.md l. 97) ;
 - « D, dans N jours », « D · expire dans N jours », « D · reste N jours » : N = D − jour de l'écran (avec une heure,
   N peut valoir un de moins : la journée de l'écran est entamée) ; une date précédée de « envoyée le », « reçue le »,
   « saisi le » ou « créé le » n'est pas la date d'échéance, et un e-mail (pages EM…) est daté du jour de son envoi, pas
   du jour des images ;
 - le champ « Date du document » d'une preuve, avant l'émission de la facture de l'écran (« Émise le D1 ») ;
 - « D est passée de N jours » et « D : N jours aujourd'hui » : N = jour de l'écran − D.

Le jour de l'écran est celui du registre (« jour_des_images » 03/12/2027, ou le jour illustratif propre à la page :
registre.json « jours_illustratifs »). Source : nouveau-piliqi.md l. 35 (zéro erreur) et donnees-fixes-des-images.md
(jour des images).

Lancer : python3 -I c-dates-calculees.py [--commit <sha>] [--sortie fichier.json]
"""
import html
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import commun as c
import outils_v as o

SRC = 'nouveau-piliqi.md l. 35 ; territoires-et-ventes-hors-de-france.md l. 85, l. 86, l. 97 ; jour des images (registre)'
D = r'(\d{2}/\d{2}/\d{4})'


def texte_ecran(page):
    t = o.sans_bande(o.brut(page))
    t = re.sub(r'<script\b.*?</script>|<style\b.*?</style>|<!--.*?-->', ' ', t, flags=re.S)
    t = re.sub(r'<(td|th|li|p|div|dd|dt|tr|h\d)\b', r' ¶ <\1', t)
    t = re.sub(r'<[^>]+>', ' ', t)
    return c.ns(html.unescape(t))


def lignes_preuves(page):
    """(texte de la ligne, date) des lignes de tableau dont la première cellule nomme une preuve de sortie."""
    t = o.sans_bande(o.brut(page))
    out = []
    for tr in re.findall(r'<tr\b.*?</tr>', t, flags=re.S):
        cel = [c.ns(html.unescape(re.sub(r'<[^>]+>', ' ', x))) for x in re.findall(r'<td\b.*?</td>', tr, flags=re.S)]
        if not cel or not re.search(r'MRN|[Cc]ertification de sortie|[Dd]ocument de transport|[Ll]ettre de voiture|CMR', cel[0]):
            continue
        for x in cel[1:]:
            m = re.fullmatch(D, x.strip())
            if m:
                out.append((' · '.join(cel), o.date(m.group(1))))
    for m in re.finditer(r'Date du document.{0,400}?value="' + D + '"', t, flags=re.S):
        out.append(('champ « Date du document » : ' + m.group(1), o.date(m.group(1))))
    return out


def main():
    commit, suivies, V, reg = c.charger()
    erreurs = []
    lues = 0
    vus = 0
    for page in sorted(x['page'] for x in c.pages_suivies()['suivies']):
        if page.endswith('/index.html'):
            continue
        try:
            t = texte_ecran(page)
        except OSError:
            continue
        lues += 1
        J = o.jour_de_la_page(page, reg)

        def err(genre, ecran, attendu):
            erreurs.append({'page': page, 'genre': genre, 'ecran': ecran, 'attendu': attendu, 'source': SRC})

        emises = [o.date(x) for x in re.findall(r'Émise le\s*¶?\s*' + D, t)]
        for phrase in re.split(r'(?<=\.)\s|¶', t):
            m = re.search(r'Facture du ' + D + r' : (\d+) jours?', phrase)
            if not m:
                continue
            vus += 1
            d0, n = o.date(m.group(1)), int(m.group(2))
            if (J - d0).days != n:
                err('nombre de jours depuis la facture', m.group(0),
                    'Facture du %s : %d jours (jour de l’écran %s)' % (m.group(1), (J - d0).days, o.jj(J)))
            for k in re.finditer(r'(\d+)e jour \(' + D + r'\)', phrase):
                vus += 1
                rang, d2 = int(k.group(1)), o.date(k.group(2))
                attendu = d0 + __import__('datetime').timedelta(days=rang)
                if d2 != attendu:
                    err('rang du jour depuis la facture', k.group(0), '%de jour (%s)' % (rang, o.jj(attendu)))
            for e in set(emises):
                vus += 1
                if e and e != d0:
                    err('date de départ autre que la facture de l’écran', m.group(0),
                        'Facture du %s (« Émise le %s » sur l’écran)' % (o.jj(e), o.jj(e)))
        for ligne, dp in lignes_preuves(page):
            for e in set(emises):
                vus += 1
                if e and dp and dp < e:
                    err('preuve de sortie datée avant sa facture', ligne,
                        'une date au plus tôt le %s (« Émise le %s »)' % (o.jj(e), o.jj(e)))
        for m in re.finditer(D + r'(?: à \d{2}:\d{2})?\s*(?:,|·)\s*(?:expire |reste )?(?:dans )?(\d+) jours?\b', t):
            avant = t[max(0, m.start() - 14):m.start()]
            if 'reste' not in m.group(0) and 'dans' not in m.group(0):
                continue
            if re.search(r'(envoyée|reçue|saisie?|créée?) le\s*$', avant):
                continue
            if re.search(r'(^|/)(images-module-1d/images-module-\d+[a-z]?-)?EM\d', page):
                continue
            vus += 1
            d1, n = o.date(m.group(1)), int(m.group(2))
            heure = re.search(r' à \d{2}:\d{2}', m.group(0))
            permis = {(d1 - J).days, (d1 - J).days - 1} if heure else {(d1 - J).days}
            if d1 and n not in permis:
                err('jours restants jusqu’à une date', m.group(0),
                    '%s, dans %d jours (jour de l’écran %s)' % (m.group(1), (d1 - J).days, o.jj(J)))
        for m in re.finditer(D + r'(?: est passée de| : )(\d+) jours?(?: aujourd’hui|\b)', t):
            if 'passée' not in m.group(0) and 'aujourd’hui' not in m.group(0):
                continue
            vus += 1
            d1, n = o.date(m.group(1)), int(m.group(2))
            if d1 and (J - d1).days != n:
                err('jours écoulés depuis une date', m.group(0),
                    '%d jours (jour de l’écran %s)' % ((J - d1).days, o.jj(J)))
    c.finir('dates-calculees', erreurs, ['%d pages lues, %d dates ou nombres de jours calculés comparés' % (lues, vus)], commit)


if __name__ == '__main__':
    main()
