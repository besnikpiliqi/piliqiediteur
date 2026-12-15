"""Contrôle « documents » : un numéro (FAC-, AV-, TK-, DEV-, RAC-, Z-, ACH-…) a partout un seul type, une seule date, un seul
client, les mêmes montants et un état possible ; sa forme suit la règle des séries ; il n'existe que s'il est dans sa série.

Usage : python3 -I c-documents.py [--commit 4f55a495] [--sortie resultats/<date>/documents.json]

Erreurs :
 - forme : numéro qui ne suit pas la forme des séries (documents-de-vente.md l. 29 et l. 33 ; données fixes l. 88, 100, 105, 120, 122) ;
 - hors série : numéro au-delà du dernier de sa série écrit par les données fixes (« Rien après … ») ;
 - type : mot du type (colonne « Type », titre de la fiche) qui ne suit pas le préfixe du numéro ;
 - date, client, TTC : valeur différente de celle du registre (données fixes, sinon pages concordantes) ; pour un numéro dont les
   pages se contredisent sans source (conflit du registre), chaque page hors du groupe le plus nombreux ;
 - état impossible : état qu'un document de ce type ne peut pas avoir (documents-de-vente.md l. 25 et l. 34 : un document
   numéroté n'est jamais un brouillon ; un devis ne se paie pas, un ticket ne s'envoie pas…), ou état contraire à un état
   définitif écrit par les données fixes (« Remplacé »).
"""
import collections
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import commun as c
import docs

IMPOSSIBLES = {
    'FAC': r'^(Brouillon|Accepté|Ouvert|Rétracté|Remplacé|Transformé en facture)\b',
    'AV': r'^(Brouillon|Accepté|Payée?|Due|Échue|En retard)\b',
    'TK': r'^(Brouillon|Envoyée?|Accepté|Refusée?|Due|Échue|En retard)\b',
    'DEV': r'^(Brouillon|Payée?|Partiellement payée?|Due|Échue|Encaissée?)\b',
    'RAC': r'^(Brouillon|Accepté|Due|Échue)\b',
}
SOURCE_IMPOSSIBLES = {
    'FAC': 'documents-de-vente.md l. 25 (une facture numérotée n’est pas un brouillon) ; états d’un devis (devis.md) qu’une facture n’a pas',
    'AV': 'documents-de-vente.md l. 25 et l. 34 ; paiements-et-avoirs.md (un avoir se laisse en crédit ou se rembourse, il ne se paie pas)',
    'TK': 'documents-de-vente.md l. 29 (ticket payé à la caisse : ni envoi, ni échéance) et l. 34',
    'DEV': 'documents-de-vente.md l. 34 (le devis prend son numéro à l’émission) ; devis.md (un devis s’accepte, se refuse, se transforme : il ne se paie pas)',
    'RAC': 'documents-de-vente.md l. 31 et l. 34',
}


def norm_client(s):
    s = c.sans_accents(c.ns(s)).lower()
    s = re.sub(r'^(sas|sarl|sa|sci|ei|eurl|sasu|m\.|mme|m\. et mme)\s+', '', s)
    s = re.sub(r'\s+(sas|sarl|sa|srl|ltd|gmbh|bv|pty)$', '', s)
    s = re.sub(r'[^a-z0-9]+', ' ', s).strip()
    return s


def main():
    commit, S, V, reg = c.charger()
    D = reg['documents']
    series = reg['series']
    err = []
    notes = []
    # 1. forme et numéros hors série (texte de l'écran, bande ôtée)
    for p, v in V.items():
        t = c.ns(v.get('ecran', ''))
        vus = set()
        for rx, attendu, src in docs.MAUVAISES_FORMES:
            for m in rx.finditer(t):
                if (m.group(0), attendu) in vus:
                    continue
                vus.add((m.group(0), attendu))
                err.append(c.erreur(p, c.extrait(t, m.start(), m.end()), attendu, src, numero=m.group(0), genre='forme'))
        for x in reg.get('numeros_interdits', []):
            if not x.get('genre'):
                continue  # formes de docs.MAUVAISES_FORMES, déjà lues ci-dessus
            for m in re.finditer(x['motif'], t):
                if (m.group(0), x['attendu']) in vus:
                    continue
                vus.add((m.group(0), x['attendu']))
                err.append(c.erreur(p, c.extrait(t, m.start(), m.end()), x['attendu'], x['source'], numero=m.group(0), genre=x['genre']))
        for m in docs.NUM.finditer(t):
            serie = '%s-%s-%s' % (m.group(1), m.group(2), m.group(3))
            s = series.get(serie)
            if s and s.get('dernier') and int(m.group(4)) > s['dernier'] and m.group(0) not in vus:
                vus.add(m.group(0))
                err.append(c.erreur(p, c.extrait(t, m.start(), m.end()), 'dernier numéro de la série : %s-%06d' % (serie, s['dernier']), s['source'],
                                    numero=m.group(0), genre='hors série'))
    # 2. observations structurées
    obs = collections.defaultdict(list)
    for p, v in V.items():
        for o in docs.observations(p, v):
            o['page'] = p
            obs[o['num']].append(o)
    for num, os_ in obs.items():
        d = D.get(num, {})
        src = ', '.join(d.get('sources', [])) or 'registre'
        for o in os_:
            if o.get('type_prefixe_ecran') and o['type_prefixe_ecran'] != o['prefixe'] and not (o['prefixe'] == 'Z' and o['type_prefixe_ecran'] == 'Z'):
                err.append(c.erreur(o['page'], o.get('type_ecran', ''), '%s (préfixe %s)' % (docs.TYPES.get(o['prefixe']), o['prefixe']),
                                    'documents-de-vente.md l. 28 à 33 (chaque nature a sa série)', numero=num, genre='type', ou=o['ou']))
            if o.get('etat') and o['prefixe'] in IMPOSSIBLES and re.match(IMPOSSIBLES[o['prefixe']], o['etat']):
                err.append(c.erreur(o['page'], '%s : %s' % (num, o['etat']), 'un état possible pour un document « %s »' % docs.TYPES[o['prefixe']],
                                    SOURCE_IMPOSSIBLES[o['prefixe']], numero=num, genre='état impossible', ou=o['ou']))
            if d.get('etat') == 'Remplacé' and o.get('etat') and not o['etat'].startswith('Remplacé'):
                err.append(c.erreur(o['page'], '%s : %s' % (num, o['etat']), 'Remplacé (par %s)' % d.get('remplace_par', ''), src, numero=num,
                                    genre='état', ou=o['ou']))
            if o.get('evenement'):
                continue
            if o.get('date') and d.get('date') and o['date'] != d['date'] and 'conflits' not in d:
                err.append(c.erreur(o['page'], o.get('date_texte', o['date']), d['date'], src, numero=num, genre='date', ou=o['ou']))
            if o.get('ttc') is not None and d.get('ttc') is not None and abs(o['ttc']) != abs(d['ttc']):
                err.append(c.erreur(o['page'], '%s : %s' % (num, o.get('ttc_texte', c.euros(o['ttc']))), c.euros(d['ttc']), src, numero=num, genre='montant TTC', ou=o['ou']))
            cl = d.get('client') or d.get('fournisseur')
            oc = o.get('client') or (o.get('fournisseur') if o['prefixe'] in ('ACH', 'AVF') else None)
            if oc and cl and norm_client(oc) != norm_client(cl) and not norm_client(oc).startswith(norm_client(cl)) and not norm_client(cl).startswith(norm_client(oc)):
                err.append(c.erreur(o['page'], '%s : %s' % (num, oc), cl, src, numero=num, genre='client', ou=o['ou']))
        # numéros en conflit dans le registre : pages hors du groupe le plus nombreux
        for champ, idc in d.get('conflits', {}).items():
            groupes = collections.defaultdict(list)
            for o in os_:
                if o.get(champ) is not None and not o.get('evenement'):
                    groupes[o[champ]].append(o)
            if len(groupes) < 2:
                continue
            ordre = sorted(groupes.items(), key=lambda x: (-len({y['page'] for y in x[1]}), str(x[0])))
            for val, ys in ordre[1:]:
                for o in ys:
                    err.append(c.erreur(o['page'], '%s : %s' % (num, c.euros(val) if champ == 'ttc' else val),
                                        'une seule valeur partout ; autres pages : %s' % ', '.join('%s (%d pages)' % (c.euros(k) if champ == 'ttc' else k, len({y['page'] for y in g})) for k, g in ordre if k != val),
                                        'conflit %s de conflits.md (aucune source ne tranche)' % idc, numero=num, genre={'ttc': 'montant TTC'}.get(champ, champ) + ' (conflit)', ou=o['ou']))
    # une même page ne compte qu'une fois la même erreur
    uniq, vus = [], set()
    for e in err:
        k = (e['page'], e.get('numero'), e.get('genre'), e['ecran'])
        if k not in vus:
            vus.add(k)
            uniq.append(e)
    notes.append('%d numéros lus dans des tableaux, titres de fiches ou phrases « <numéro> du <date> » ; %d au registre' % (len(obs), len(D)))
    c.finir('documents', uniq, notes, commit)


if __name__ == '__main__':
    main()
