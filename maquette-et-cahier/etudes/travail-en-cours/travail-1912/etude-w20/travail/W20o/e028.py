import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20o')
from lib import *

D = 'images-module-1d/images-module-09-E9.7-charges-a-valider-d-une-facture-recue.html'
p = Page(D)
p.titre('Pièce de la charge · lecture')
p.nettoyer().css_marque()
copier_css(p, 'images-module-20/E20.6-charges-lecture-d-une-piece-en-plusieurs-fichiers.html', ['.p20-'], 'w20-p20')
ic_f = icone('M19.5 14.25v-2.625a3.375 3.375 0 0 0-3.375-3.375h-1.5A1.125 1.125 0 0 1 13.5 7.125v-1.5a3.375 3.375 0 0 0-3.375-3.375H8.25m2.25 0H5.625c-.621 0-1.125.504-1.125 1.125v17.25c0 .621.504 1.125 1.125 1.125h12.75c.621 0 1.125-.504 1.125-1.125V11.25a9 9 0 0 0-9-9Z')
corps = ('<div class="p20-ligne2"><div><span>Charge</span><b>Boutique en ligne · 23/11/2027</b></div><div><span>Montant</span><b>129,90 € TTC</b></div>'
         '<div><span>État</span><b>Renvoyée au client</b></div><div><span>Saisie par</span><b>L. Fontaine · Vincennes · Château</b></div></div>'
         '<ul class="p20-liste"><li class="p20-f"><span class="p20-f__ic">%s</span><p class="p20-f__nom">1 · facture-casque-audio.pdf</p>'
         '<div class="p20-f__etat"><span class="pastille pastille--ok"><span class="pastille__point"></span>Accepté</span></div>'
         '<p class="p20-f__meta">PDF · déposé par L. Fontaine · gardé tel quel avec son empreinte</p>'
         '<div class="p20-f__act"><a class="p20-btn" href="#">%s Télécharger</a></div></li></ul>'
         '<p class="p20-gris">Une pièce compte jusqu’à dix fichiers, dans leur ordre. Avant la validation de la charge, ses fichiers se retirent ou se remplacent, gardés et marqués ; une fois validée, la charge ne change plus.</p>'
         % (ic_f, icone(I_DL, 16)))
p.voile(fenetre_lecture('Pièce de la charge', 'Boutique en ligne · 23/11/2027 · Vincennes · Château', corps, large=True))
p.bande([
    li_nouveau('Lecture de la pièce d’une charge', 'la fenêtre « Pièce de la charge » ouverte par « Voir la pièce : facture-casque-audio.pdf » : la charge, son état et les fichiers de la pièce dans leur ordre, chacun avec « Télécharger »', 'charges-et-tva.md l. 30 ; emails-audit-fichiers.md l. 99'),
    li_ajout('une pièce compte jusqu’à dix fichiers, dans leur ordre ; ses fichiers ne se retirent ou ne se remplacent qu’avant la validation', 'charges-et-tva.md l. 30'),
    li_ajout('le fichier reçu se garde tel quel, avec son empreinte, et le propriétaire peut le télécharger', 'emails-audit-fichiers.md l. 95 et l. 96'),
])
print(p.ecrire('images-module-09', 'N9.7-lecture-piece-charge-ecran-lecture-pieces'))
