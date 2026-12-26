import sys; sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20p')
from lib import *
DOS = 'images-module-19'
AS = 'achats-et-stock.md'
IC = 'isolation-cabinets.md'
REF_DON = 'images-module-19/N19.4-don-valide-attestation-attendue.html'

def lv(items):
    return '<ul class="lv">' + ''.join('<li><span>%s</span><b>%s</b></li>' % (a, b) for a, b in items) + '</ul>'

def carte(titre_, corps, ic=''):
    return '<section class="carte"><div class="carte__tete"><h2 class="carte__titre">%s%s</h2></div>%s</section>' % (ic, titre_, corps)

def table(cols, rows):
    th = ''.join('<th class="%s">%s</th>' % ('num' if n else '', t) for t, n in cols)
    tr = ''
    for r in rows:
        tr += '<tr class="">' + ''.join('<td class="%s" data-l="%s">%s</td>' % ('num' if n else '', t, v) for (t, n), v in zip(cols, r)) + '</tr>'
    return '<div style="overflow-x:auto;max-width:100%%"><div class="apercu"><table class="apercu__table"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div></div>' % (th, tr)

def prod(nom, ref): return '<b>%s</b><span class="note-l">%s</span>' % (nom, ref)

def qte(n): return '<span class="qte qte--sans"><b>%s</b></span>' % n

def pastille(ton, t): return '<span class="pastille pastille--%s"><span class="pastille__point"></span>%s</span>' % (ton, t)

def fil(*etapes):
    parts = []
    for i, e in enumerate(etapes):
        parts.append('<span>%s</span>' % e if i == len(etapes) - 1 else '<button type="button">%s</button>' % e)
    return '<nav aria-label="Fil d’Ariane" class="fi-bc">' + CHEVRON.join(parts) + '</nav>'

def main_fiche(h1, sous, fil_html, blocs):
    return ('<div class="page-m1 nouveau-ecran"><header class="fi-hd"><div class="tt">%s<h1>%s</h1><p class="sous-titre-page">%s</p></div><div class="acts"></div></header>'
            '<div class="fi-stack"><div class="pile-m5">%s</div></div></div>') % (fil_html, h1, sous, ''.join(blocs))

def prep(s):
    s = emprunter_bloc(s, REF_DON, '.apercu{overflow-x:auto', '.apercu__ligne--grise td{')
    s = emprunter(s, REF_DON, ['.phrase-grise{', '.pile-m5{', '.pile-m5>*{', '.lv{', '.lv>li', '.qte', '.note-l{'])
    return s

# ------------------------------------------------------------------ données
LIGNES_0002 = [(prod('Coque silicone iPhone 15', 'COQ-IP15'), qte(3), '28', '8,6200 €', '25,86 €'),
               (prod('Carte microSD 128 Go', 'SD-128'), qte(1), '1', '9,7800 €', '9,78 €'),
               (prod('Câble USB-C 1 m', 'CAB-UC1'), qte(2), '17', '7,0700 €', '14,14 €')]
COLS_CASSE = [('Produit', 0), ('Quantité sortie', 1), ('En stock', 1), ('Coût moyen', 1), ('Valeur HT', 1)]

def e043():
    s = lire('images-module-1d/images-module-19-E19.2-fiche-produit-mouvements.html')
    s = prep(nettoyer(s))
    s = titre(s, 'Casse validée : destruction', 'PILIQI · module 19 · image proposée de la fiche de casse CAS-MTR-2027-0002 (destruction accidentelle), validée, en lecture seule.')
    blocs = [
        carte('Fiche de casse', lv([('Numéro', 'CAS-MTR-2027-0002'), ('Motif', 'Destruction'), ('Raison', 'Accident'), ('Date', '14/11/2027'),
            ('Pièce', 'constat-sinistre-14-11-2027.pdf'), ('État', pastille('ok', 'Validée'))]), icone('document', 20)),
        carte('Lignes', table(COLS_CASSE, LIGNES_0002)
            + '<p class="phrase-grise">Aucune TVA à reverser : destruction justifiée par sa pièce.</p><p class="phrase-grise">Valeur au coût moyen : 49,78 €</p>'
            + '<p class="phrase-grise">Une fiche validée ne se change plus : elle se corrige par une nouvelle fiche.</p>', icone('document', 20))]
    s = main_remplace(s, main_fiche('Casse CAS-MTR-2027-0002', 'Validée le 14/11/2027 par H. Perrin', fil('Produits', 'Comptages et casses', 'Casse · destruction'), blocs))
    s = bande(s, [
        nouvel('Fiche de casse validée', 'la fiche CAS-MTR-2027-0002, destruction accidentelle validée, lue sans aucun bouton qui écrit', AS + ' l. 74'),
        ajout('une fiche validée ne se change plus et se corrige par une nouvelle fiche', AS + ' l. 75'),
        ajout('casse : motif « Destruction » avec sa raison ; une destruction accidentelle exige sa pièce (constat, déclaration de sinistre, photographies)', AS + ' l. 78'),
        ajout('TVA à reverser : aucune pour une destruction justifiée ; ligne : unités sorties au coût moyen', AS + ' l. 79'),
        donnees('Montreuil · Croix-de-Chavaux, fiche du 14/11/2027 comme la liste N19.1 : 3 produits, −6, 49,78 € HT ; les noms de produits, le stock et la pièce sont des exemples.')])
    ecrire(DOS, 'N19.2-fiche-casse-validee-perte-vol-ou-destruction-acc', s)
    liens('N19.2-fiche-casse-validee-perte-vol-ou-destruction-acc', [('Produits', '19:E19.1-produits'), ('Comptages et casses', '19:N19.1-comptages-et-casses')])

LIGNES_0005 = [(prod('Écouteurs filaires USB-C', 'ECO-UC1'), qte(2), '14,6200 €', '29,24 €', '5,85 €'),
               (prod('Chargeur USB-C 20 W', 'CHG-20W'), qte(1), '9,6200 €', '9,62 €', '1,92 €')]
COLS_PERTE = [('Produit', 0), ('Quantité sortie', 1), ('Coût moyen', 1), ('Valeur HT', 1), ('TVA à reverser', 1)]

def blocs_0005(note):
    return [carte('Fiche de casse', lv([('Numéro', 'CAS-MTR-2027-0005'), ('Motif', 'Perte'), ('Date', '02/12/2027'), ('Validée par', 'H. Perrin'), ('État', pastille('ok', 'Validée'))]), icone('document', 20)),
            carte('Lignes', table(COLS_PERTE, LIGNES_0005) + '<p class="phrase-grise">Total : 38,86 € HT au coût moyen · TVA à reverser : 7,77 €</p><p class="phrase-grise">%s</p>' % note, icone('document', 20))]

NOTE_LECTURE = 'Fiche validée, en lecture seule : ni le cabinet ni l’expert-comptable ne saisissent rien dans un établissement.'

# ------------------------------------------------------------------ E053
def e053():
    s = lire('images-module-1d/images-module-19-E19.2-fiche-produit-sans-valeur.html')
    s = prep(nettoyer(s))
    s = titre(s, 'Comptage validé sans valeur', 'PILIQI · module 19 · image proposée de la fiche de comptage CMP-MTR-2027-0002 validée, lue par un compte qui ne voit pas la valeur du stock.')
    cols = [('Produit', 0), ('Quantité du livre', 1), ('Quantité comptée', 1), ('Écart', 1)]
    rows = [(prod('Carte microSD 128 Go', 'SD-128'), '2', '1', '−1'), (prod('Coque silicone iPhone 15', 'COQ-IP15'), '31', '31', '0'), (prod('Film verre trempé iPhone 15', 'FIL-IP15'), '9', '9', '0')]
    blocs = [carte('Fiche de comptage', lv([('Numéro', 'CMP-MTR-2027-0002'), ('Nature', 'Comptage partiel'), ('Zone', 'Vitrine'), ('Date', '20/11/2027'), ('Validée par', 'H. Perrin'), ('État', pastille('ok', 'Validée'))]), icone('document', 20)),
             carte('Lignes', table(cols, rows) + '<p class="phrase-grise">Note de la ligne « Carte microSD 128 Go » : une carte manque en vitrine, une seule est comptée.</p>', icone('document', 20))]
    s = main_remplace(s, main_fiche('Comptage CMP-MTR-2027-0002', 'Validé le 20/11/2027 par H. Perrin', fil('Produits', 'Comptages et casses', 'Comptage partiel'), blocs))
    s = bande(s, [
        nouvel('Comptage validé, sans la valeur du stock', 'la fiche CMP-MTR-2027-0002 vue par R. Diallo : seulement ses quantités', AS + ' l. 81'),
        ajout('qui ne voit pas la valeur du stock ne voit ni le coût ni la TVA d’une fiche, seulement ses quantités', AS + ' l. 81'),
        ajout('un écart de plus de 10 % de la quantité du livre exige une note sur sa ligne, que la fiche garde ; validée, elle ne change plus', AS + ' l. 75 ; ' + AS + ' l. 77'),
        donnees('Montreuil · Croix-de-Chavaux, comptage partiel « Vitrine » du 20/11/2027 comme la liste N19.1 (3 produits, écart −1) ; les quantités des produits et la note sont des exemples.')])
    ecrire(DOS, 'N19.2-fiche-validee-comptage-ou-casse-vue-compte-sans', s)
    liens('N19.2-fiche-validee-comptage-ou-casse-vue-compte-sans', [('Produits', '19:E19.1-produits-sans-valeur'), ('Comptages et casses', '19:N19.1-comptages-et-casses-sans-valeur')])

# ------------------------------------------------------------------ E086 fenêtre du cabinet
def e086():
    s = lire('images-module-19/N19.1-comptages-et-casses-cabinet.html')
    ic = re.search(r'<span class="fenetre__icone">(<svg.*?</svg>)</span>', s, re.S).group(1)
    s = nettoyer(s); s = sans_voile(s); s = prep(s)
    s = titre(s, 'Casse validée lue par le cabinet', 'PILIQI · module 19 · image proposée de la fiche de casse validée CAS-MTR-2027-0005, lue en lecture seule par le cabinet lié.')
    corps = '<div class="pile-m5">%s</div>' % ''.join(blocs_0005(NOTE_LECTURE))
    v = ('<div class="voile voile--centre"><section aria-labelledby="titre-fenetre" aria-modal="true" class="fenetre fenetre--large" role="dialog"><div class="fenetre__tete"><span class="fenetre__icone">%s</span>'
         '<div class="fenetre__titres"><h2 class="fenetre__titre" id="titre-fenetre">Casse CAS-MTR-2027-0005</h2><p class="fenetre__sous-titre">SAS Lebrun Mobile · fiche du cabinet</p></div>'
         '<button aria-label="Fermer" class="bouton-fermer" type="button">%s</button></div>%s<div class="fenetre__pied"><a class="bouton bouton--secondaire" href="#">Fermer</a></div></section></div>') % (ic, icone('fermer', 20), corps)
    s = avant_fin_app(s, v)
    s = bande(s, [
        nouvel('Fiche de casse validée lue par le cabinet', 'la fiche CAS-MTR-2027-0005, vue par Inès B. du cabinet, sans aucun bouton qui écrit', IC + ' l. 26'),
        ajout('le cabinet lit les fiches de comptage, de casse et de transfert validées : numéro, date, nature, motif, lignes, quantités, coût, TVA à reverser, pièces jointes, jamais un brouillon', IC + ' l. 26'),
        ajout('un compte d’un cabinet ne saisit ni ne valide aucune fiche', AS + ' l. 72'),
        donnees('la fiche est celle de Montreuil, reprise pour l’exemple comme la liste ; produits, coûts et TVA sont des exemples (perte de 3 unités, 38,86 € HT, 7,77 € de TVA à reverser).')])
    ecrire(DOS, 'N19.1-fiche-comptage-ou-casse-validee-lue-lecture-seul', s)
    liens('N19.1-fiche-comptage-ou-casse-validee-lue-lecture-seul', [('Fermer', 'depart')])

# ------------------------------------------------------------------ E087 expert-comptable déclaré
def e087():
    s = lire('images-module-1d/images-module-19-N19.1-comptages-et-casses-expert-comptable.html')
    s = prep(nettoyer(s))
    s = titre(s, 'Casse validée lue par l’expert-comptable', 'PILIQI · module 19 · image proposée de la fiche de casse validée CAS-MTR-2027-0005, lue en lecture seule par l’expert-comptable déclaré.')
    contenu = ('<div class="page-m1 nouveau-ecran"><header class="ph"><div class="pht"><h1>Casse CAS-MTR-2027-0005</h1><p class="sub">Troc Multimédia · fiche validée le 02/12/2027</p></div></header>'
               '<div class="fi-stack"><p class="petit13" style="margin:0"><a class="lien-discret" href="#">Comptages et casses de l’exercice</a></p><div class="pile-m5">%s</div></div></div>') % ''.join(blocs_0005(NOTE_LECTURE))
    s = main_remplace(s, contenu)
    s = bande(s, [
        nouvel('Fiche de casse validée lue par l’expert-comptable', 'la fiche CAS-MTR-2027-0005, vue par Jean P. expert-comptable déclaré, sans aucun bouton qui écrit', IC + ' l. 26'),
        ajout('l’expert-comptable déclaré lit les fiches de comptage, de casse et de transfert validées : numéro, date, nature, motif, lignes, quantités, coût, TVA à reverser, pièces jointes, jamais un brouillon', IC + ' l. 26'),
        ajout('un expert-comptable ne saisit ni ne valide aucune fiche', AS + ' l. 72'),
        donnees('la fiche est celle de Montreuil, reprise pour l’exemple comme la liste ; produits, coûts et TVA sont des exemples.')])
    ecrire(DOS, 'N19.1-fiche-comptage-ou-casse-validee-lue-lecture-seul-2', s)
    liens('N19.1-fiche-comptage-ou-casse-validee-lue-lecture-seul-2', [('Comptages et casses de l’exercice', '19:N19.1-comptages-et-casses-expert-comptable')])

# ------------------------------------------------------------------ E324 don avec attestation
def e324():
    s = lire('images-module-19/N19.4-don-valide-attestation-attendue.html')
    s = css_si_absent(prep(nettoyer(s)), '.alerte--ok{', CSS_ALERTE_OK)
    s = titre(s, 'Don validé, attestation jointe', 'PILIQI · module 19 · image proposée de la fiche du don CAS-MTR-2027-0003 dont l’attestation du bénéficiaire est jointe.')
    s = rep_re(s, r'<div class="alerte alerte--attention" role="alert">.*?</p></div></div>', alerte('ok', 'L’attestation du bénéficiaire est jointe : Association Solidarité 93, don n° CAS-MTR-2027-0003.'))
    s = rep(s, pastille('attention', 'Attestation attendue'), pastille('ok', 'Attestation jointe'))
    s = rep(s, '<li><span>État</span>', '<li><span>Attestation</span><b>attestation-solidarite-93-2027.pdf</b></li><li><span>État</span>')
    s = rep_re(s, r'<div class="barre-boutons">.*?</a></div>', '')
    s = bande(s, [
        nouvel('Don validé, attestation jointe', 'la fiche du don CAS-MTR-2027-0003 après « Joindre l’attestation » : la puce « Attestation attendue » devient « Attestation jointe » et le bouton disparaît', AS + ' l. 80'),
        ajout('le don attend l’attestation du bénéficiaire ; une attestation annuelle peut couvrir plusieurs fiches ; PILIQI ne reverse rien de lui-même', AS + ' l. 80'),
        ajout('chaque pièce jointe s’inscrit au journal d’audit de la société', AS + ' l. 81'),
        donnees('le nom du fichier de l’attestation est un exemple ; le reste est celui de la fiche d’avant.')])
    ecrire(DOS, 'N19.4-don-valide-dont-attestation-beneficiaire-est-joi', s)

if __name__ == '__main__':
    for f in [e043, e053, e086, e087, e324]:
        f(); print('ok', f.__name__)
