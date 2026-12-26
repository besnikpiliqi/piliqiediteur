import sys; sys.path.insert(0, "/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W25a")
import re, json
from lib import *
from fenetres import *

LIENS = []


def lien(page, libelle, cible):
    LIENS.append({'page': page, 'libelle': libelle, 'cible': cible})


MOIS = 'novembre 2027'

PAGES = [
    dict(
        n=1, depart='R14.2-charges-collaboratrice', nouvelle='R14.2-fenetre-ajouter-une-charge', dossier='0633',
        compte='Inès B., collaboratrice comptable', court='collaboratrice comptable', valide=True,
        ty='publicite', nom='Publicité', four='Régie Pub Rhône', num='RPR-2027-1187', date='22/11/2027', piece='facture-rpr-2027-1187.pdf',
        ht='480,00', tva='96,00', ttc='576,00', ded='96,00', c_ht=48000, c_tva=9600, c_ttc=57600,
        etabs=[('', 'Toute la société'), ('LYN', 'Lyon 3e · Guillotière')], etab='Lyon 3e · Guillotière',
        note='Campagne d’affichage de novembre, centre-ville de Lyon.', pourquoi='toute la TVA d’une publicité.',
        phrase='Avec ses chiffres et sa pièce, la charge que vous ajoutez est validée aussitôt.', bouton='Ajouter la charge',
        ref='e286', new_id='e296', etab_liste=None,
    ),
    dict(
        n=2, depart='R14.2-charges-assistante', nouvelle='R14.2-fenetre-ajouter-une-charge-assistante', dossier='0427',
        compte='Sarah V., assistante', court='assistante', valide=False,
        ty='frais_bancaires', nom='Frais bancaires', four='Crédit du Jura', num='CDJ-2711-0427', date='25/11/2027', piece='cdj-2711-0427.pdf',
        ht='28,00', tva='5,60', ttc='33,60', ded='5,60', c_ht=2800, c_tva=560, c_ttc=3360,
        etabs=[('', 'Toute la société'), ('ATM', 'Atelier Morel · Grands Champs')], etab='Atelier Morel · Grands Champs',
        note='Location du terminal de paiement, novembre.', pourquoi='toute la TVA d’un service bancaire.',
        phrase='Vous saisissez cette charge sans la valider : elle est « à valider » par le cabinet.', bouton='Enregistrer (à valider par le cabinet)',
        ref='pc31', new_id='pc36', etab_liste=None,
    ),
    dict(
        n=3, depart='R14.2-charges-sans-signataire', nouvelle='R14.2-fenetre-ajouter-une-charge-sans-signataire', dossier='0702',
        compte='Paul R., chef de mission', court='dossier sans signataire', valide=False,
        ty='publicite', nom='Publicité', four='Presse du Rhône', num='PR-2711-318', date='23/11/2027', piece='pr-2711-318.pdf',
        ht='350,00', tva='70,00', ttc='420,00', ded='70,00', c_ht=35000, c_tva=7000, c_ttc=42000,
        etabs=[('', 'Toute la société'), ('LYO', 'Lyon · Les Halles'), ('FDF', 'Fort-de-France · Martinique')], etab='Lyon · Les Halles',
        note='Encart publicitaire de novembre.', pourquoi='toute la TVA d’une publicité.',
        phrase='Aucune charge de ce dossier ne se valide sans signataire : la charge que vous ajoutez est « à valider ».', bouton='Enregistrer (à valider par le cabinet)',
        ref='pc34', new_id='pc37', etab_liste='Lyon · Les Halles',
    ),
    dict(
        n=4, depart='R14.2-charges-sans-report-du-credit', nouvelle='R14.2-fenetre-ajouter-une-charge-signataire', dossier='0641',
        compte='Paul R., signataire', court='signataire', valide=True,
        ty='transport_marchandises', nom='Transport de marchandises', four='Fret Express', num='FE-27-4502', date='22/11/2027', piece='fe-27-4502.pdf',
        ht='240,00', tva='48,00', ttc='288,00', ded='48,00', c_ht=24000, c_tva=4800, c_ttc=28800,
        etabs=[('', 'Toute la société'), ('PAR', 'Paris 11e · Oberkampf'), ('MTR', 'Montreuil · Croix-de-Chavaux')], etab='Paris 11e · Oberkampf',
        note='Livraison de marchandises du 22 novembre.', pourquoi='toute la TVA d’un transport de marchandises.',
        phrase='Avec ses chiffres et sa pièce, la charge que vous ajoutez est validée aussitôt.', bouton='Ajouter la charge',
        ref='e611', new_id='e613', etab_liste='Paris 11e · Oberkampf',
    ),
]

DEP = {}


def base(p):
    d = rd(D14 + p['depart'] + '.html')
    d, n = strip_etiquettes(d)
    return d


def fournisseurs(d):
    i, j, rows = lignes_liste(d)
    noms = []
    for r in rows:
        x = re.search(r'<td class="chx-four"[^>]*><b>([^<]*)</b>', r).group(1)
        if x not in noms:
            noms.append(x)
    return noms


def regle(p):
    # lignes citées de la règle
    return 'charges-et-tva.md'


def annotation_fenetre(p, nom_case):
    t = [
        nouvel('Ajouter une charge, vu par %s' % p['compte'],
               'la fenêtre que le clic sur la case vide « %s, %s » ouvre au-dessus de « Charges » du dossier %s, type et mois déjà choisis, pièce déposée et chiffres saisis (charges-et-tva.md l. 25).' % (p['nom'], MOIS, p['dossier'])),
        ajout('Les champs de la fenêtre du propriétaire : pièce (jusqu’à dix fichiers, HEIC compris), type, fournisseur, n° et date de la pièce, date de paiement, établissement, autoliquidation, une ligne par taux, note (charges-et-tva.md l. 29 à 35, 37).'),
    ]
    if p['valide']:
        t.append(ajout('« Mois de TVA » et « TVA déductible » se saisissent : le mois est fixé par qui valide les charges, et le comptable corrige toujours les propositions (charges-et-tva.md l. 36 et 60).'))
        t.append(ajout('Phrase grise : avec ses chiffres et sa pièce, la charge qu’ajoute le cabinet lié, quand le compte peut la valider, naît validée (charges-et-tva.md l. 19 et l. 20).'))
        t.append(ajout('« Ajouter la charge » remplace « Enregistrer (à valider par le comptable) » du propriétaire (charges-et-tva.md l. 19).'))
    else:
        t.append(ajout('« Mois de TVA » et « TVA déductible proposée » se lisent sans s’écrire : le mois est fixé par qui valide les charges, ce que ce compte ne fait pas (charges-et-tva.md l. 36 et l. 60).'))
        if p['n'] == 2:
            t.append(ajout('Phrase grise et bouton « Enregistrer (à valider par le cabinet) » : l’assistant saisit sans valider, sa charge est « à valider » (charges-et-tva.md l. 20).'))
        else:
            t.append(ajout('Phrase grise et bouton « Enregistrer (à valider par le cabinet) » : sans signataire valable, aucune charge du dossier ne se valide, celle qui s’ajoute est « à valider » (charges-et-tva.md l. 20).'))
    t.append(ajout('Les rubriques propres à la fenêtre d’un dossier : « Établissement concerné » propose « Toute la société » et les établissements que le lien ouvre (charges-et-tva.md l. 19).'))
    return t


def annotation_apres(p, etat):
    t = [nouvel('Charge ajoutée, vue par %s' % p['compte'],
                'après « %s », la case « %s, %s » passe à %s, la charge entre dans la liste de novembre 2027 et les totaux suivent (charges-et-tva.md l. 25 et l. 44).' % (
                    p['bouton'], p['nom'], MOIS, '✓ (validée)' if p['valide'] else '! (à valider)'))]
    if p['valide']:
        t.append(ajout('La charge naît validée : ni « à valider » ni « renvoyée » ; elle compte dans les charges validées, la TVA récupérée et la TVA déductible du mois (charges-et-tva.md l. 19 et l. 20).'))
    else:
        t.append(ajout('La charge naît « à valider » : le compteur « À valider » monte de 1 et l’estimation de la TVA du mois la compte, sa TVA réelle reste la même (charges-et-tva.md l. 20 et l. 44).'))
        if p['n'] == 3:
            t.append(ajout('Aucun bouton « Valider » sur la ligne : sans signataire valable, aucune charge du dossier ne se valide (charges-et-tva.md l. 20).'))
    return t


def construire(p):
    d = base(p)
    DEP[p['n']] = d
    tys = {k: v for k, v in grille_types(d)}
    nom = tys[p['ty']]
    assert nom == p['nom'], (nom, p['nom'])
    # ---------- la fenêtre
    f = fenetre_ajout(dict(
        dossier=p['dossier'], valide=p['valide'], piece=p['piece'], ty=p['ty'], nom=p['nom'], four=p['four'], fournisseurs=fournisseurs(d),
        num=p['num'], date=p['date'], mois='Novembre 2027', etabs=p['etabs'], etab=p['etab'], ht=p['ht'], tva=p['tva'], ttc=p['ttc'], ded=p['ded'],
        pourquoi=p['pourquoi'], note=p['note'], phrase=p['phrase'], bouton=p['bouton']))
    w = set_title(d, 'Ajouter une charge · %s' % p['court'])
    w = set_annotation(w, annotation_fenetre(p, nom))
    w = add_style(w, CSS_MAQUETTE)
    w = insert_voile(w, f)
    wr(D14 + p['nouvelle'] + '.html', w)
    # liens de la fenêtre
    N = p['nouvelle']
    lien(N, 'Fermer', 'depart')
    lien(N, 'Annuler', 'depart')
    lien(N, p['bouton'], '14:' + N + '-apres')
    for lib in ['Parcourir', 'Type de charge', 'Fournisseur', 'N° de la pièce', 'Date de la pièce', 'Date de paiement', 'Mois de TVA', 'Établissement concerné',
                'Fournisseur établi hors de France', 'Taux', 'HT', 'TVA', 'TTC', 'Note', 'Ajouter un autre taux', 'Retirer cette ligne']:
        lien(N, lib, 'affichage')
    if p['valide']:
        lien(N, 'TVA déductible', 'affichage')
    else:
        lien(N, 'TVA déductible proposée', 'affichage')
    # ---------- la page d'après
    a = d
    a = set_title(a, 'Charge ajoutée · %s' % p['court'])
    a = set_annotation(a, annotation_apres(p, 'validee' if p['valide'] else 'a_valider'))
    ym = '2027-11'
    a = remplir_case(a, p['ty'], ym, p['nom'], 'novembre 2027', 'validee' if p['valide'] else 'a_valider')
    new = dict(id=p['new_id'], ty=p['ty'], nom=p['nom'], date=p['date'], four=p['four'], num=p['num'], ttc=p['c_ttc'], ded=p['c_tva'])
    if p['etab_liste']:
        new['etab'] = p['etab_liste']
    row = cloner_ligne(a, p['ref'], new)
    a = inserer_ligne(a, row, p['nom'])
    a = pied_du_mois(a, p['c_ttc'], p['c_tva'])
    if p['valide']:
        a = tuile_an(a, 'validees', dv=p['c_ht'], dn=1)
        a = tuile_an(a, 'tva', dv=p['c_tva'])
        a = tva_mois(a, p['c_tva'], p['c_tva'])
        titre = 'Charge ajoutée et validée'
    else:
        a = tuile_compte(a, 'a_valider', 1)
        a = tva_mois(a, 0, p['c_tva'], a_valider_texte=lambda s: re.sub(r'les (\d+) charges à valider', lambda m: 'les %d charges à valider' % (int(m.group(1)) + 1), s))
        titre = 'Charge ajoutée, à valider'
    a = once(a, '<div class="fi-stack"><dl class="piliqi-charges__tuiles pc-totaux"',
             '<div class="fi-stack">' + bandeau_ok(titre, '%s, %s.' % (p['nom'], MOIS)) + '<dl class="piliqi-charges__tuiles pc-totaux"', 'bandeau')
    wr(D14 + N + '-apres.html', a)


if __name__ == '__main__':
    for p in PAGES:
        construire(p)
    json.dump(LIENS, open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W25a/liens-ajout.json', 'w'), ensure_ascii=False, indent=1)
    print('ok')
