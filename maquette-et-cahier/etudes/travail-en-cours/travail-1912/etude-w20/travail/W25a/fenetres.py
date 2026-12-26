import sys; sys.path.insert(0, "/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W25a")
import re
from lib import *

TYPES_NOMS = {
    'loyer': 'Loyer', 'electricite': 'Électricité', 'telephone_internet': 'Téléphone et internet', 'assurances': 'Assurances',
    'honoraires': 'Honoraires', 'fournitures': 'Fournitures', 'frais_bancaires': 'Frais bancaires', 'publicite': 'Publicité',
    'transport_marchandises': 'Transport de marchandises', 'abonnements_logiciels': 'Abonnements et logiciels', 'autres': 'Autres',
}


def gabarit_ajout():
    s = rd(D14 + 'E14.1-fenetre-ajouter-une-charge-expert-comptable-declare.html')
    i = s.find('<div class="mod fi-mod w4 " role="dialog" aria-modal="true" aria-label="Ajouter une charge">')
    fin = 'Annuler</button></div></div></div></div></div></body></html>'
    j = s.rfind(fin)
    if i < 0 or j < 0:
        raise SystemExit('gabarit ajout introuvable')
    return s[i:j + len('Annuler</button></div></div>')]


def fenetre_ajout(p):
    """p : dict des valeurs de la fenêtre « Ajouter une charge »."""
    t = gabarit_ajout()
    t = once(t, '<div class="mod fi-mod w4 "', '<div class="mod fi-mod w4"', 'mod')
    t = once(t, '<input type="hidden" name="m" value="soc">', '<input type="hidden" name="m" value="cab">', 'm')
    t = once(t, '<input type="hidden" name="d" value="0655">', '<input type="hidden" name="d" value="%s">' % p['dossier'], 'd')
    t = once(t, '<input type="hidden" name="val" value="1">', '<input type="hidden" name="val" value="%d">' % (1 if p['valide'] else 0), 'val')
    # pièce : un fichier déposé, jusqu'à dix
    t = once(t, 'accept=".pdf,.jpg,.jpeg,.png" data-c="fifile">', 'accept=".pdf,.jpg,.jpeg,.png,.heic" data-c="fifile">', 'input fichier')
    t = once(t, '<span>Glissez-déposez vos fichiers ou <b>Parcourir</b></span>',
             '<span><span class="fn">%s</span>Glissez-déposez vos fichiers ou <b>Parcourir</b></span>' % p['piece'], 'fichier')
    t = once(t, 'Facultative pour l’enregistrer, obligatoire pour la valider : une TVA ne se déduit pas sans pièce. Elle remplace la pièce d’avant.',
             'Facultative pour l’enregistrer, obligatoire pour la valider : une TVA ne se déduit pas sans pièce. Jusqu’à dix fichiers, gardés dans leur ordre.', 'hp piece')
    # type
    t = once(t, '<option value="loyer" selected="">Loyer</option>', '<option value="loyer">Loyer</option>', 'type loyer')
    t = once(t, '<option value="%s">%s</option>' % (p['ty'], p['nom']), '<option value="%s" selected="">%s</option>' % (p['ty'], p['nom']), 'type choisi')
    # fournisseur
    t = once(t, '<input name="four" type="text" value="" maxlength="120"', '<input name="four" type="text" value="%s" maxlength="120"' % p['four'], 'four')
    t = sub1(t, r'<datalist id="dl-four">.*?</datalist>',
             '<datalist id="dl-four">%s</datalist>' % ''.join('<option value="%s"></option>' % x for x in p['fournisseurs']), 'datalist')
    t = once(t, 'Texte libre, ou un fournisseur de vos établissements ou de vos charges ; aucune fiche de fournisseur n’est créée.',
             'Texte libre, ou un fournisseur de la société ou de ses charges ; aucune fiche de fournisseur n’est créée.', 'hp four')
    t = once(t, '<input name="num" type="text" value="" maxlength="60"', '<input name="num" type="text" value="%s" maxlength="60"' % p['num'], 'num')
    # dates en français
    t = once(t, '<input name="dt" type="date" value="2027-12-01" autocomplete="off" data-c="chgty" required="">',
             '<input name="dt" type="text" value="%s" inputmode="numeric" autocomplete="off" data-c="chgty" required="">' % p['date'], 'dt')
    t = once(t, '<input name="dp" type="date" value="" autocomplete="off" data-c="chgty">',
             '<input name="dp" type="text" value="" placeholder="jj/mm/aaaa" inputmode="numeric" autocomplete="off" data-c="chgty">', 'dp')
    # mois de TVA
    if p['valide']:
        t = once(t, '<input name="mtva" type="month" value="2027-12" autocomplete="off" data-i="chgmtva">',
                 '<input name="mtva" type="text" value="%s" autocomplete="off" data-i="chgmtva">' % p['mois'], 'mtva')
    else:
        t = once(t, '<span class="lb">Mois de TVA</span><span class="fi-in "><input name="mtva" type="month" value="2027-12" autocomplete="off" data-i="chgmtva"></span>'
                 '<span class="hp"><span class="mtva-h">Proposé depuis les dates, à confirmer au paiement ; vous fixez le mois définitif.</span></span>',
                 '<span class="lb">Mois de TVA</span><span class="fi-in dis"><input name="mtva" type="text" value="%s" autocomplete="off" data-i="chgmtva" disabled=""></span>'
                 '<span class="hp"><span class="mtva-h">Proposé depuis les dates, à confirmer au paiement ; le mois définitif est fixé par qui valide la charge.</span></span>' % p['mois'], 'mtva nv')
    # établissement
    opts = ''.join('<option value="%s"%s>%s</option>' % (v, ' selected=""' if n == p['etab'] else '', n) for v, n in p['etabs'])
    t = sub1(t, r'<select name="mg">.*?</select>', '<select name="mg">%s</select>' % opts, 'etab')
    # ligne
    t = once(t, '<option value="20" selected="">20 %</option>', '<option value="20" selected="">20 %</option>', 'taux')
    t = once(t, '<input name="ht0" type="text" value=""', '<input name="ht0" type="text" value="%s"' % p['ht'], 'ht0')
    t = once(t, '<input name="tva0" type="text" value=""', '<input name="tva0" type="text" value="%s"' % p['tva'], 'tva0')
    t = once(t, '<input name="ttc0" type="text" value=""', '<input name="ttc0" type="text" value="%s"' % p['ttc'], 'ttc0')
    if p['valide']:
        t = once(t, '<input name="ded0" type="text" value=""', '<input name="ded0" type="text" value="%s"' % p['ded'], 'ded0')
    else:
        t = once(t, '<span class="lb">TVA déductible</span><span class="fi-in "><input name="ded0" type="text" value="" inputmode="decimal" autocomplete="off" data-i="chgl"></span>',
                 '<span class="lb">TVA déductible proposée</span><span class="fi-in dis"><input name="ded0" type="text" value="%s" inputmode="decimal" autocomplete="off" data-i="chgl" disabled=""></span>' % p['ded'], 'ded nv')
    t = once(t, 'Proposée selon la nature de la ligne : toute la TVA d’un loyer.', 'Proposée selon la nature de la ligne : %s' % p['pourquoi'], 'why')
    # note
    t = once(t, '<textarea name="note" rows="2" maxlength="1000"></textarea>', '<textarea name="note" rows="2" maxlength="1000">%s</textarea>' % p['note'], 'note')
    # phrase grise et bouton principal
    t = once(t, '<p class="hp full">Avec ses chiffres et sa pièce, la charge que vous ajoutez est validée aussitôt.</p>', '<p class="hp full">%s</p>' % p['phrase'], 'phrase')
    t = once(t, '<button type="submit" class="fi-btn " form="f-chadd">Ajouter la charge</button>',
             '<button type="submit" class="fi-btn " form="f-chadd">%s</button>' % p['bouton'], 'bouton')
    return t


def fenetre_corriger(p):
    s = rd(D17 + 'N17.12-correction-charge-validee-formulaire-charge-edit.html')
    i = s.find('<div aria-label="Corriger avec un motif"')
    j = s.rfind('</div></div></div></body></html>')
    t = s[i:j + len('</div>')]
    t = once(t, 'La charge « Loyer » de SCI Talensac (pièce N° LOY-11 du 01/11/2027, 2\u202f520,00 € TTC) est validée',
             'La charge « %s » de %s (pièce N° %s du %s, %s TTC) est validée' % (p['nom'], p['four'], p['num'], p['date'], eur(p['ttc0'])), 'desc')
    t = once(t, 'au mois de TVA de la charge (novembre 2027).', 'au mois de TVA de la charge (novembre 2027), ou au mois en cours si celui de la charge est déjà déclaré.', 'desc2')
    t = once(t, 'Le loyer de novembre est de 2\u202f000,00 € HT : la pièce portait une régularisation de charges de 2026 déjà passée.', p['motif'], 'motif')
    t = once(t, '<input autocomplete="off" name="four" type="text" value="SCI Talensac"/>', '<input autocomplete="off" name="four" type="text" value="%s"/>' % p['four'], 'four')
    t = once(t, '<input autocomplete="off" name="num" type="text" value="LOY-11"/>', '<input autocomplete="off" name="num" type="text" value="%s"/>' % p['num'], 'num')
    t = once(t, '<input autocomplete="off" name="dt" type="text" value="01/11/2027"/>', '<input autocomplete="off" name="dt" type="text" value="%s"/>' % p['date'], 'dt')
    t = once(t, '<option>Toute la société</option><option selected="">Nantes · Talensac</option>',
             '<option>Toute la société</option><option selected="">%s</option>' % p['etab'], 'etab')
    t = once(t, '<option selected="">Loyer</option><option>Électricité</option><option>Assurances</option>',
             '<option selected="">Loyer</option><option>Électricité</option><option>Assurances</option>', 'types')
    t = once(t, 'value="2\u202f000,00"/>', 'value="%s"/>' % p['ht'], 'ht')
    t = once(t, 'value="400,00"/></span></label><label class="fi-fld"><span class="lb">TTC', 'value="%s"/></span></label><label class="fi-fld"><span class="lb">TTC' % p['tva'], 'tva')
    t = once(t, 'value="2\u202f400,00"/>', 'value="%s"/>' % p['ttc'], 'ttc')
    t = once(t, '<input disabled="" type="text" value="400,00"/>', '<input disabled="" type="text" value="%s"/>' % p['ded'], 'ded')
    return t


def fenetre_apercu(p):
    s = rd(D17 + 'N17.12-apercu-piece-charge.html')
    i = s.find('<div aria-label="La pièce"')
    j = s.rfind('</div></div></div></body></html>')
    return s[i:j + len('</div>')]


def fenetre_suppression(p):
    s = rd(D17 + 'N17.12-suppression-charge-confirmation.html')
    i = s.find('<div aria-label="Supprimer la charge"')
    j = s.rfind('</div></div></div></body></html>')
    t = s[i:j + len('</div>')]
    t = once(t, 'La charge « Entretien d’un véhicule de tourisme » de Garage du Port (pièce N° GP-27-3310 du 25/11/2027, 426,00 € TTC)',
             'La charge « %s » de %s (pièce N° %s du %s, %s TTC)' % (p['nom'], p['four'], p['num'], p['date'], eur(p['ttc'])), 'desc')
    return t
