import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20j')
from lib import *
DEP = 'images-module-1d/images-module-22-F21b.2-F15.7-098-administrateur-bande.html'
NOM = 'N21b.2-onglet-controles-dossier-vu-cabinet-lecture-seul'
s = nettoie(lire(DEP))
s = bande(s, [
 NOUV + 'Onglet « Contrôles » du dossier 0427 vu par R. Lambert, administrateur de tous les établissements de SAS Atelier Morel : les contrôles du dossier du cabinet, en lecture seule, avec la date de leur calcul (comptabilite-cloture-banque-et-tresorerie.md l. 47 ; cabinets.md l. 59).',
 '<b>Ajout</b> · « Contrôles calculés le 03/12/2027 à 08:40, sur les soldes au 03/12/2027. » ; ni « Relancer les contrôles » ni « Corriger » : l’administrateur lit, il n’écrit pas au cabinet (comptabilite-cloture-banque-et-tresorerie.md l. 47 ; cabinets.md l. 59).',
 '<b>Données fixes</b> · les chiffres (4 satisfaisants, 4 à surveiller, 3 anomalies) comptent les contrôles listés, ceux de l’écran « Contrôles » du cabinet (17:R17.2-controles) ; l’onglet affiche 3 anomalies au lieu de 2 (comptabilite-cloture-banque-et-tresorerie.md l. 47).',
 '<b>Ajout</b> · les mêmes contrôles que ceux du cabinet, par groupes ; seul le compte d’attente 4711 porte « Bloque la clôture » ; le rapprochement sans état justifié « Ne bloque pas : confirmation écrite à la clôture » (comptabilite-cloture-banque-et-tresorerie.md l. 47).',
])
ICO = {
 'ok': '<svg aria-hidden="true" class="i" height="14" viewbox="0 0 24 24" width="14"><path d="m5 12.5 4.5 4.5L19 7"></path></svg>',
 'warn': '<svg aria-hidden="true" class="i" height="14" viewbox="0 0 24 24" width="14"><circle cx="12" cy="12" r="9"></circle><path d="M12 11v6M12 7.5v.5"></path></svg>',
 'bad': '<svg aria-hidden="true" class="i" height="14" viewbox="0 0 24 24" width="14"><path d="M12 4 2.5 20h19z"></path><path d="M12 10v4.5M12 17.5v.5"></path></svg>',
}
groupes = [
 ('Achats et fournisseurs', [
   ('bad', 'Pièces reçues non comptabilisées', '', '8 pièces en attente de validation'),
   ('bad', 'Factures en double', '', 'Scierie Durand SD-27-1184 : déjà comptabilisée (même numéro, même montant)'),
   ('warn', 'Fournisseurs en solde débiteur', '', 'Quincaillerie Martel : 223,80 € payés sans facture comptabilisée')]),
 ('Trésorerie', [
   ('warn', 'Rapprochement bancaire au 30/11', ' <small class="muted">· Ne bloque pas : confirmation écrite à la clôture</small>', '9 opérations à affecter · écart du rapprochement : aucun état justifié à cette date'),
   ('bad', 'Compte d’attente 4711', ' <small class="muted">· Bloque la clôture</small>', '2 opérations bancaires d’octobre ou d’avant attendent encore leur compte')]),
 ('Ventes et clients', [
   ('warn', 'Créances échues depuis plus de 30 jours', '', 'Studio Nord FAC-ATM-2027-000176 : 3 576,00 € (42 j)')]),
 ('Immobilisations, personnel et écritures', [
   ('ok', 'Achats de plus de 500 € HT passés en charges', '', 'Aucun : la plaqueuse de chants est proposée en immobilisation'),
   ('ok', 'Cohérence charges sociales / salaires', '', 'Taux moyen 33,24 % (stable sur 11 mois)'),
   ('warn', 'Écritures en brouillard', '', '3 écritures en brouillard ; elles se valident avant la clôture'),
   ('ok', 'Balance équilibrée', '', 'Débits et crédits égaux dans les trois paires')]),
 ('État : TVA et IS', [
   ('ok', 'Chiffre d’affaires déclaré et comptabilisé', '', 'Janvier à octobre : CA3 déposées = chiffre d’affaires comptabilisé (écart 0 €)')]),
]
tot = {'ok': 0, 'warn': 0, 'bad': 0}
cartes = ''
for titre_, items in groupes:
    lis = ''
    for st, t, tag, d in items:
        tot[st] += 1
        lis += '<li class="%s"><span class="sti %s">%s</span><div><b>%s</b>%s<p>%s</p></div></li>' % (st if st != 'ok' else 'ok', st, ICO[st], t, tag, d)
    cartes += '<section class="card"><div class="ch"><h3>%s</h3></div><ul class="ctl">%s</ul></section>' % (titre_, lis)
assert tot == {'ok': 4, 'warn': 4, 'bad': 3}, tot
tete = ('<section class="card"><div class="ch"><h3>Contrôles en continu</h3><div class="cx"><span class="muted small">Exercice 2027 (en cours)</span></div></div>'
        '<p class="muted small">Contrôles calculés le 03/12/2027 à 08:40, sur les soldes au 03/12/2027.</p>'
        '<div class="cs"><span><span class="sti ok">%s</span> 4 satisfaisants</span><span><span class="sti warn">%s</span> 4 à surveiller</span><span><span class="sti bad">%s</span> 3 anomalies</span></div></section>'
        % (ICO['ok'], ICO['warn'], ICO['bad']))
panneau = '<div class="tabp mir">' + tete + cartes
a = s.find('<div class="tabp mir">'); b = s.find('</main>')
assert 0 < a < b
s = s[:a] + panneau + '</div>' + s[b:]
# onglets : Contrôles ouvert
s = rep(s, '<button aria-current="page" class="tab on" data-a="go" data-r=\'{"v":"mir","t":"syn"}\'>Synthèse</button>', '<button class="tab" data-a="go" data-r=\'{"v":"mir","t":"syn"}\'>Synthèse</button>')
s = rep(s, '<button class="tab" data-a="go" data-r=\'{"v":"mir","t":"ctrl"}\'>Contrôles<span class="tn bad">2</span></button>', '<button aria-current="page" class="tab on" data-a="go" data-r=\'{"v":"mir","t":"ctrl"}\'>Contrôles<span class="tn bad">3</span></button>')
s = titre(s, 'Contrôles du dossier vu par le cabinet · lecture seule'); s = marques_css(s)
ecrire('images-module-22', NOM, s)
liens('E339', [])
