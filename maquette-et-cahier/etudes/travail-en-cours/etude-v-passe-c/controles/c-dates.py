"""Contrôle « dates » : les dates existent, le jour de la semaine est juste, l'ordre est possible.

Usage : python3 -I c-dates.py [--commit 4f55a495] [--sortie resultats/<date>/dates.json]

Erreurs :
 - date impossible : « 31/11/2027 », « 29/02/2027 »… ;
 - jour de la semaine : « lundi 3 décembre 2027 », « ven. 03/12/2027 » dont le jour ne suit pas la date ;
 - échéance avant l'émission : dans une ligne de liste (colonne de date et colonne « Échéance », « Validité », « Valable jusqu’au »),
   ou dans une phrase « du <date> … échéance (le) <date> » d'un même document ;
 - fait passé daté après le jour des images (03/12/2027) : « payée le », « validée le », « émise le »… suivi d'une date plus tardive ;
 - jour de référence : « Texte à jour au <date> » autre que le jour de l'écran (jour des images ou jour illustratif) ;
 - document daté avant la validation de sa société (m01.js l. 50 ; données fixes l. 111, 113, 114) ou, pour Mobile Express, avant ses
   premières ventes du 20/03/2027 (données fixes l. 112).
"""
import datetime
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import commun as c
import docs

ANCRE = datetime.date(2027, 12, 3)
JOURS = ['lundi', 'mardi', 'mercredi', 'jeudi', 'vendredi', 'samedi', 'dimanche']
JOURS_COURTS = {'lun': 0, 'mar': 1, 'mer': 2, 'jeu': 3, 'ven': 4, 'sam': 5, 'dim': 6}
MOIS = {'janvier': 1, 'février': 2, 'mars': 3, 'avril': 4, 'mai': 5, 'juin': 6, 'juillet': 7, 'août': 8, 'septembre': 9, 'octobre': 10,
        'novembre': 11, 'décembre': 12, 'janv.': 1, 'févr.': 2, 'avr.': 4, 'juil.': 7, 'sept.': 9, 'oct.': 10, 'nov.': 11, 'déc.': 12}
PASSE = re.compile(r'\b(payée?s?|réglée?s?|émise?s?|validée?s?|reçue?s?|déposée?s?|créée?s?|signée?s?|envoyée?s?|clôturée?s?|encaissée?s?|'
                   r'remboursée?s?|rejetée?s?|acceptée?s?|refusée?s?|transmise?s?|notée?s?|enregistrée?s?|ouverte?s?|fermée?s?|vérifiée?s?|'
                   r'importée?s?|inscrite?s?|retirée?s?|lettrée?s?|contre-passée?s?|annulée?s?|soldée?s?|résiliée?s?)\s+le\s+(\d{2})/(\d{2})/(\d{4})', re.I)
H_EMISSION = re.compile(r'^(Date|Émise? le|Émis le|Créée? le|Date facture|Date d.émission)\s*[↓↑]?$', re.I)
H_ECHEANCE = re.compile(r'^(Échéance|Validité|Valable jusqu.au|Date d.échéance|Échue le)\s*[↓↑]?$', re.I)


def d(j, m, a):
    try:
        return datetime.date(int(a), int(m), int(j))
    except ValueError:
        return None


def main():
    commit, S, V, reg = c.charger()
    err, notes = [], []
    soc_de_code = {k.split('@')[0]: e.get('societe') for k, e in reg['etablissements'].items() if not k.endswith('@exemple')}
    val = {k: s.get('validee_le') for k, s in reg['societes'].items() if s.get('validee_le')}
    jours = reg.get('jours_illustratifs') or []
    for p, v in V.items():
        t = c.ns(v.get('ecran', ''))
        vus = set()
        # dates impossibles
        for m in re.finditer(r'(?<![\d/])(\d{2})/(\d{2})/(\d{4})(?![\d/])', t):
            if d(*m.groups()) is None and 1 <= int(m.group(2)) <= 12 and m.group(0) not in vus:
                vus.add(m.group(0))
                err.append(c.erreur(p, c.extrait(t, m.start(), m.end()), 'une date du calendrier', 'calendrier', genre='date impossible'))
        # jour de la semaine
        for m in re.finditer(r'\b(lundi|mardi|mercredi|jeudi|vendredi|samedi|dimanche|lun\.|mar\.|mer\.|jeu\.|ven\.|sam\.|dim\.)\s+(\d{1,2})(?:er)?\s*(?:/(\d{2})/(\d{4})|\s+(janvier|février|mars|avril|mai|juin|juillet|août|septembre|octobre|novembre|décembre|janv\.|févr\.|avr\.|juil\.|sept\.|oct\.|nov\.|déc\.)(?:\s+(\d{4}))?)', t, re.I):
            j = m.group(1).lower().rstrip('.')
            wd = JOURS.index(j) if j in JOURS else JOURS_COURTS.get(j[:3])
            if m.group(3):
                dt = d(m.group(2), m.group(3), m.group(4))
            else:
                an = m.group(6) or '2027'
                dt = d(m.group(2), MOIS[m.group(5).lower()], an)
                if not m.group(6):
                    # sans année : l'année des images, sinon la suivante pour janvier à mars (échéances)
                    if dt and dt.weekday() != wd:
                        dt2 = d(m.group(2), MOIS[m.group(5).lower()], '2028')
                        if dt2 and dt2.weekday() == wd:
                            continue
            if dt and dt.weekday() != wd and m.group(0) not in vus:
                vus.add(m.group(0))
                err.append(c.erreur(p, c.extrait(t, m.start(), m.end()), '%s %s' % (JOURS[dt.weekday()], dt.strftime('%d/%m/%Y')), 'calendrier', genre='jour de la semaine'))
        # faits passés datés après le jour des images (texte sans la valeur des champs de saisie : une saisie n'est pas un fait),
        # ou après le jour illustratif que les données fixes donnent à l'écran
        ts = c.ns(v.get('ecran_sans_saisie', t))
        ancre, src_ancre = ANCRE, None
        for ji in jours:
            if re.search(ji['page'], p):
                j, mo, a = ji['jour'].split('/')
                ancre, src_ancre = datetime.date(int(a), int(mo), int(j)), ji['source']
                break
        for m in PASSE.finditer(ts):
            dt = d(m.group(2), m.group(3), m.group(4))
            if dt and dt > ancre and m.group(0) not in vus:
                t = ts
                avant = t[max(0, m.start() - 40):m.start()].lower()
                if re.search(r'(sera|seront|prévue?|à partir du|dès|si |quand|jusqu|avant le|au plus tard|serait)', avant):
                    continue
                if re.search(r'ne peut pas être (à venir|dans le futur|postérieure?)|pas encore arrivée?', t[m.end():m.end() + 120]):
                    continue  # date à venir refusée par l'écran : l'écran montre son refus, pas un fait passé
                vus.add(m.group(0))
                err.append(c.erreur(p, c.extrait(ts, m.start(), m.end()), 'une date au plus tard le %s (%s)' % (ancre.strftime('%d/%m/%Y'), 'jour illustratif de l’écran' if src_ancre else 'jour des images'),
                                    src_ancre or 'données fixes l. 103 et l. 121 (« au 03/12/2027 ») ; m01.js (jourAncre)', genre='fait passé après le jour des images'))
        t = c.ns(v.get('ecran', ''))
        # jour de référence : « Texte à jour au <date> » est le jour de l'écran (jour des images, ou jour illustratif des données
        # fixes) ; un autre jour mêle deux temps sur une même page (exemple de SP12 : « Texte à jour au 14/12/2026 » à côté de
        # « État au 03/12/2027 »)
        for m in re.finditer(r'Texte à jour au (\d{2})/(\d{2})/(\d{4})', t):
            dt = d(*m.groups())
            if dt and dt != ancre and m.group(0) not in vus:
                vus.add(m.group(0))
                err.append(c.erreur(p, c.extrait(t, m.start(), m.end()), 'Texte à jour au %s (jour de l’écran)' % ancre.strftime('%d/%m/%Y'),
                                    src_ancre or 'm01.js (jourAncre : 03/12/2027) ; SP12 (« État au 03/12/2027 »)', genre='jour de référence'))
        # échéance avant l'émission, ligne par ligne
        for ti, tb in enumerate(v.get('tableaux', [])):
            for l in tb['lignes']:
                hs = docs.en_tetes(tb, l)
                ie = next((i for i, h in enumerate(hs) if H_EMISSION.match(h)), None)
                ic = next((i for i, h in enumerate(hs) if H_ECHEANCE.match(h)), None)
                if ie is None or ic is None or ie >= len(l['c']) or ic >= len(l['c']):
                    continue
                me, mc = c.DATE.search(c.ns(l['c'][ie])), c.DATE.search(c.ns(l['c'][ic]))
                if me and mc:
                    de, dc = d(*me.groups()), d(*mc.groups())
                    if de and dc and dc < de:
                        err.append(c.erreur(p, '%s : %s, %s : %s (%s)' % (hs[ie], l['c'][ie], hs[ic], l['c'][ic], ' | '.join(l['c'])[:120]),
                                            'échéance ou validité au plus tôt le jour de l’émission', 'documents-de-vente.md (échéance d’une facture) ; devis.md (validité d’un devis)',
                                            genre='échéance avant l’émission'))
        # document daté avant la validation de sa société ou avant ses premières ventes
        for o in docs.observations(p, v):
            if not o.get('date') or o.get('evenement') or o['prefixe'] in ('ACH', 'AVF'):
                continue
            soc = soc_de_code.get(o['code'])
            dv = val.get(soc)
            do = c.date_valeur(o['date'])
            if not dv or not do:
                continue
            dvv = c.date_valeur(dv)
            if do < dvv and (p, o['num']) not in vus:
                vus.add((p, o['num']))
                err.append(c.erreur(p, '%s du %s' % (o['num'], o['date']), 'après la validation de %s, le %s' % (reg['societes'][soc]['nom'], dv),
                                    ', '.join(reg['societes'][soc]['sources'][:2]) + ' ; societe-et-etablissements.md (aucune opération réelle avant la validation)',
                                    genre='avant la validation', numero=o['num']))
            elif soc == '0641' and o['prefixe'] in ('TK', 'FAC', 'Z', 'AV') and do < (2027, 3, 20) and o['annee'] == '2027' and (p, o['num']) not in vus:
                vus.add((p, o['num']))
                err.append(c.erreur(p, '%s du %s' % (o['num'], o['date']), 'au plus tôt le 20/03/2027, premières ventes de SAS Mobile Express',
                                    'données fixes l. 112', genre='avant les premières ventes', numero=o['num']))
    c.finir('dates', err, notes, commit)


if __name__ == '__main__':
    main()
