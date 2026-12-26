# Banque d'un dossier « Tenue par mon cabinet » vue par Inès B. : fenêtre « Affecter une opération », pages d'après.
import re, sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20f')
from lib import *
D16 = 'images-module-16'
DEP = D16 + '/R16.4-banque-tenue-par-mon-cabinet.html'
REG_BANQUE = 'comptabilite-cloture-banque-et-tresorerie.md'

def segment_liste(m):
    """Retourne (debut, fin) de la première liste (À traiter) après « Opérations bancaires »."""
    i = m.index('Opérations bancaires</h2>')
    d = m.index('<ul class="liste13">', i)
    f = m.index('</ul>', d) + len('</ul>')
    return d, f

def retire_ligne(m, titre, dans_attente=False):
    if dans_attente:
        i = m.index('Compte d’attente 4711')
        d = m.index('<ul class="liste13">', i)
    else:
        d, _ = segment_liste(m)
    f = m.index('</ul>', d)
    seg = m[d:f]
    lis = re.findall(r'<li>.*?</li>', seg, re.S)
    cibles = [l for l in lis if '<b>%s</b>' % titre in l]
    assert len(cibles) == 1, (titre, len(cibles))
    return m[:d] + seg.replace(cibles[0], '', 1) + m[f:], cibles[0]

def compteurs(m, a_traiter, affectees, valider=None):
    assert 'À traiter<span class="filtre__nombre">10</span>' in m
    m = m.replace('À traiter<span class="filtre__nombre">10</span>', 'À traiter<span class="filtre__nombre">%d</span>' % a_traiter, 1)
    m = m.replace('Affectées<span class="filtre__nombre">24</span>', 'Affectées<span class="filtre__nombre">%d</span>' % affectees, 1)
    assert 'Toutes<span class="filtre__nombre">34</span>' in m
    m = m.replace('Affichage de 1 à 10 sur 10 opérations à traiter', 'Affichage de 1 à %d sur %d opérations à traiter' % (a_traiter, a_traiter), 1)
    if valider is not None:
        m = m.replace('Valider les 4 propositions prêtes', 'Valider les %d propositions prêtes' % valider, 1)
    return m

def bandeau(p, m, texte):
    a = alerte_ok(p, texte)
    return re.sub(r'(<section class="carte"><div class="carte__tete"><h2 class="carte__titre"><svg.*?</svg>Opérations bancaires)', lambda mm: a + mm.group(1), m, count=1, flags=re.S)

def etat_rapprochement(m, nb, net, solde):
    m = m.replace('Opérations du relevé pas encore comptabilisées (9)', 'Opérations du relevé pas encore comptabilisées (%d)' % nb, 1)
    a, b = fr('−19 302,51 €'), fr('72 925,66 €')
    assert a in m and b in m
    m = m.replace(a, fr(net), 1).replace(b, fr(solde), 1)
    return m

LUMEN = 'VIR SEPA AGENCE LUMEN FAC-ATM-2027-000201'

def fenetre_affecter(p):
    lig = lectures([('Date', '26/11/2027'), ('Libellé', LUMEN), ('Montant', fr('+ 14 880,00 €'))])
    table = ('<div class="apercu apercu--defile saisie-lignes"><table class="apercu__table"><thead><tr><th>Vers</th><th>Document</th><th class="num">Montant</th></tr></thead><tbody><tr>'
             '<td><input autocomplete="off" class="champ__saisie champ__saisie--petit" value="Facture"/></td>'
             '<td><input autocomplete="off" class="champ__saisie champ__saisie--petit" value="FAC-ATM-2027-000201 · Agence Lumen"/></td>'
             '<td class="num"><input autocomplete="off" class="champ__saisie champ__saisie--petit" value="14 880,00"/></td></tr></tbody></table></div>'
             + fr('<div class="totaux-saisie"><span>Parts <b>14 880,00 €</b></span><span>Opération <b>14 880,00 €</b></span><span>Reste <b>0,00 €</b></span></div>'))
    prop = alerte('Proposition de PILIQI : facture FAC-ATM-2027-000201 · Agence Lumen, lettrage automatique. Affectez l’opération à ce document, ou mettez-la en attente avec un motif.')
    motif = ('<div class="champ"><label class="champ__libelle" for="motif">Motif de la mise en attente</label>'
             '<textarea class="champ__saisie" id="motif" name="motif" rows="2">Avis de virement du client attendu.</textarea>'
             '<p class="champ__aide">Obligatoire pour mettre l’opération en attente.</p></div>')
    jt = '<p class="phrase-grise">Chaque geste de ce formulaire porte un jeton unique, lié à son contenu : un envoi répété ne crée jamais deux fois la même écriture.</p>'
    pi = ('<a class="bouton bouton--secondaire" href="#">Annuler</a><a class="bouton bouton--secondaire" href="#">Mettre en attente</a>'
          '<a class="bouton bouton--principal" href="#">%s Affecter</a>' % ICO['ok'])
    return fenetre('Affecter une opération', 'Banque Exemple · compte courant · 512000', lig + table + prop + motif + jt, pi,
                   'M7.5 21 3 16.5m0 0L7.5 12M3 16.5h13.5m0-13.5L21 7.5m0 0L16.5 12M21 7.5H7.5')

def E038():
    nom = 'N16.4-fenetre-affecter-operation-cote-cabinet'
    p = Page(DEP)
    p.voile(fenetre_affecter(p)).titre('Affecter une opération · Inès B. · PILIQI')
    p.nettoie()
    assert completer_css(p, D16 + '/F16.12-affecter-mettre-en-attente.html') == []
    p.bande([
        li(None, 'fenêtre « Affecter une opération » ouverte depuis la banque du dossier 0427 Atelier Morel, vue par Inès B., collaboratrice comptable : le virement d’Agence Lumen (+14 880,00 €) s’affecte à la facture que PILIQI propose, ou se met en attente avec un motif écrit (%s l. 36 et l. 40).' % REG_BANQUE, True),
        '<b>Ajout</b> · « Mettre en attente » demande un motif écrit ; PILIQI ne propose jamais le compte d’attente par défaut (%s l. 40).' % REG_BANQUE,
        '<b>Ajout</b> · l’affectation et la mise en attente portent chacune leur jeton unique et s’inscrivent au journal d’audit (demandes-repetees.md l. 20).',
    ])
    p.ecrire(D16, nom)
    lien(nom, 'Fermer', 'depart'); lien(nom, 'Annuler', 'depart')
    lien(nom, 'Affecter', '16:' + nom + '-apres'); lien(nom, 'Mettre en attente', '16:' + nom + '-apres-2')
    return nom, p

def apres_lumen(attente):
    nom = 'N16.4-fenetre-affecter-operation-cote-cabinet-apres' + ('-2' if attente else '')
    p = Page(DEP)
    m = p.main_html()
    m, ligne = retire_ligne(m, LUMEN)
    m = compteurs(m, 9, 24 if attente else 25, valider=3)
    m = etat_rapprochement(m, 8, '−4 422,51 €', '87 805,66 €')
    if attente:
        motif = '<li><span class="liste13__icone liste13__icone--attention">' + re.search(r'<span class="liste13__icone[^"]*"[^>]*>(<svg.*?</svg>)</span>', m[m.index('Compte d’attente 4711'):], re.S).group(1) + '</span><span class="liste13__texte"><span><span class="mono16">26/11</span> · <b>VIR SEPA AGENCE LUMEN FAC-ATM-2027-000201</b> · +14 880,00 €</span><small>Motif : avis de virement du client attendu.</small></span><span class="liste13__gestes"><a class="bouton bouton--secondaire" href="#">Classer</a></span></li>'
        i = m.index('Compte d’attente 4711'); d = m.index('<ul class="liste13">', i)
        m = m[:d] + '<ul class="liste13">' + motif + m[d + len('<ul class="liste13">'):]
        m = m.replace('2 opérations bancaires d’octobre ou d’avant attendent encore leur compte : elles se soldent avant la clôture.', '3 opérations bancaires attendent encore leur compte : elles se soldent avant la clôture.', 1)
        texte = fr('Opération du 26/11/2027 mise en attente : VIR SEPA AGENCE LUMEN (+14 880,00 €) est au compte d’attente 4711, avec son motif.')
    else:
        texte = fr('Opération du 26/11/2027 affectée : VIR SEPA AGENCE LUMEN (+14 880,00 €) est lettrée avec la facture FAC-ATM-2027-000201 · Agence Lumen.')
    m = bandeau(p, m, texte)
    p.main(m).titre(('Opération mise en attente' if attente else 'Opération affectée') + ' · Inès B. · PILIQI')
    p.nettoie()
    p.bande([
        li(None, ('banque du dossier 0427 après « Mettre en attente » : l’opération passe de « À traiter » au compte d’attente 4711, avec son motif (%s l. 40).' if attente else 'banque du dossier 0427 après « Affecter » : l’opération passe de « À traiter » à « Affectées », lettrée avec sa facture (%s l. 36).') % REG_BANQUE, True),
        '<b>Ajout</b> · compteurs « À traiter 9 » et « Affectées %d », « Valider les 3 propositions prêtes », et état de rapprochement au 30/11 : écart toujours de 0,00 € (%s l. 42).' % (24 if attente else 25, REG_BANQUE),
    ])
    p.ecrire(D16, nom)
    return nom, p

def E038_apres(): return apres_lumen(False)
def E038_apres2(): return apres_lumen(True)

def E046():
    nom = 'N16.4-banque-apres-validation-proposition-affectation'
    p = Page(DEP)
    m = p.main_html()
    m, _ = retire_ligne(m, 'PRLV SEPA SCI LES CHARPENTIERS LOYER DEC')
    m = compteurs(m, 9, 25, valider=3)
    m = bandeau(p, m, fr('Opération du 01/12/2027 validée : PRLV SEPA SCI LES CHARPENTIERS (−3 120,00 €) est affectée au compte 613200 Loyers immobiliers.'))
    p.main(m).titre('Banque après validation · Inès B. · PILIQI').nettoie()
    p.bande([
        li(None, 'banque du dossier 0427 après « Valider » une proposition d’affectation : l’opération du 01/12 passe de « À traiter » à « Affectées », son écriture est validée (%s l. 36 ; production-comptable-du-cabinet.md l. 24).' % REG_BANQUE, True),
        '<b>Ajout</b> · compteurs « À traiter 9 » et « Affectées 25 », « Valider les 3 propositions prêtes » ; l’état de rapprochement au 30/11 ne change pas : l’opération est du 01/12, après le dernier relevé (%s l. 42).' % REG_BANQUE,
    ])
    p.ecrire(D16, nom)
    return nom, p

def E203():
    nom = 'N16.4-operation-classee-attente-compte-4711-cote-cabin'
    p = Page(DEP)
    m = p.main_html()
    m, _ = retire_ligne(m, 'CB MARKETPLACE PRO 25/11')
    m, _ = retire_ligne(m, 'CB MARKETPLACE PRO 25/11', dans_attente=True)
    m = compteurs(m, 9, 25)
    m = etat_rapprochement(m, 8, '−19 945,01 €', '72 283,16 €')
    m = m.replace('2 opérations bancaires d’octobre ou d’avant attendent encore leur compte : elles se soldent avant la clôture.', '1 opération bancaire d’octobre ou d’avant attend encore son compte : elle se solde avant la clôture.', 1)
    m = bandeau(p, m, fr('Opération du 26/11/2027 classée : CB MARKETPLACE PRO (−642,50 €) sort du compte d’attente 4711, par son affectation.'))
    p.main(m).titre('Opération classée · Inès B. · PILIQI').nettoie()
    p.bande([
        li(None, 'banque du dossier 0427 après « Classer » une opération du compte d’attente 4711 : l’opération en sort par son affectation et passe à « Affectées » (%s l. 40).' % REG_BANQUE, True),
        '<b>Ajout</b> · compteurs « À traiter 9 » et « Affectées 25 », une seule opération encore au compte d’attente, et état de rapprochement au 30/11 recalculé : 8 opérations non comptabilisées, écart toujours de 0,00 € (%s l. 42).' % REG_BANQUE,
    ])
    p.ecrire(D16, nom)
    return nom, p

REG = [E038, E038_apres, E038_apres2, E046, E203]
