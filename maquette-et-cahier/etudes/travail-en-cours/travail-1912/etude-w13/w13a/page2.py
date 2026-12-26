import sys; sys.path.insert(0, "/tmp/claude-0/s/776445562285/scratchpad/etude-w13/w13a")
from lib import *

SRC = "images-module-1d/images-module-06-E6.9-facture-remise-sur-le-total.html"
E31 = "images-module-1d/images-module-03-E3.1-parametres-fiscaux-page-fermee.html"
DST = "images-module-1d/images-module-06-E6.15-creer-facture-ligne-exoneree.html"

t = lire(SRC)
e = lire(E31)
t = titre(t, "Créer Facture · ligne exonérée")

# En-tête et menu de E3.1, « Factures » en cours
def segment(x):
    i = x.index('</aside><div id="app">')
    j = x.index("<main")
    return i, j
i, j = segment(t)
ei, ej = segment(e)
seg = e[ei:ej]
une_fois(seg, '<button class="ni" data-a="go" data-r=\'{"v":"m","g":"LYN","t":"factures"}\'>', "")
seg = seg.replace('<button class="ni" data-a="go" data-r=\'{"v":"m","g":"LYN","t":"factures"}\'>', '<button class="ni on" data-a="go" data-r=\'{"v":"m","g":"LYN","t":"factures"}\'>')
t = t[:i] + seg + t[j:]

# Le reste de l'écran : Lyon au lieu de Montreuil
a = t.index("<main")
reste = t[a:]
assert "MTR" in reste
reste = reste.replace('"g":"MTR"', '"g":"LYN"')
assert "MTR" not in reste and "Montreuil" not in reste, [m for m in ("MTR", "Montreuil") if m in reste]
t = t[:a] + reste

t = une_fois(t, '<span class="ph">Sélectionnez une option</span>', '<span class="">M. Paul Girard</span>')

def case(coche):
    c = ' checked=""' if coche else ""
    return ('<div class="fi-fld pv-c ajout ajout--sans-marge" data-etiquette="Ajout" style="--span:1;margin-top:26px"><span class="lb">Exonérée</span>'
            '<label class="fi-chk" style="min-height:32px;align-items:center"><input aria-label="Exonérée" type="checkbox"%s/></label></div>' % c)

def ligne(n, lab, nom, qte, puht, puttc, tva, rem, coche):
    return ('<li class="pv-item" data-ligne="%d"><div class="pv-item-h"><span class="pv-lab">%s</span><span class="pv-sp"></span></div>'
            '<div class="pv-grid">' % (n, lab)
            + champ(lab, desactive("text", nom), 3)
            + champ("Quantité", saisie("Quantité", "number", qte), 1, True)
            + champ("PU HT", desactive("number", puht), 1)
            + champ("PU TTC", saisie("PU TTC", "number", puttc), 1, True)
            + champ("TVA %", tva, 1)
            + champ("Remise %", '<span class="fi-in"><input type="number" value=""/></span>', 1)
            + case(coche)
            + "</div>")

l1 = ligne(0, "Produit", "COQ-IP15 · Coque silicone iPhone 15", "1", "16.58", "19.90", desactive("number", "20"), "", False) + "</li>"
motif = ('<div class="ajout ajout--sans-marge" data-etiquette="Ajout" style="margin:34px 16px 16px">'
         '<label class="fi-fld full"><span class="lb">Motif d’exonération<sup aria-hidden="true">*</sup></span>'
         '<span class="fi-in"><select aria-label="Motif d’exonération" name="motif0"><option selected="" value="L213-98">'
         'Soins à finalité thérapeutique des professions de santé · Exonération de TVA, article L. 213-98 du CIBS</option></select></span>'
         '<span class="hp">Imprimée sur la facture : « Exonération de TVA, article L. 213-98 du CIBS ». Une ligne exonérée n’a pas de TVA : son HT est son TTC.</span></label></div>')
l2 = ligne(1, "Service", "SOIN-1 · Séance de soins", "1", "60.00", "60.00", desactive("text", "—"), "", True) + motif + "</li>"
t = une_fois(t, '<ul class="pv-rep" data-repeteur="fact:new"></ul>', '<ul class="pv-rep" data-repeteur="fact:new">' + l1 + l2 + "</ul>")

t = une_fois(t, '<input autocomplete="off" name="rem" placeholder="" value="10"/>', '<input autocomplete="off" name="rem" placeholder="" value=""/>')
t = une_fois(t, '<div class="fi-ro">Total HT 0,00 € · TVA 0,00 € · Total TTC 0,00 €</div>',
             '<div class="fi-ro">Total HT 76,58 € · TVA 3,32 € · Total TTC 79,90 €</div>')

LIGNES = [
 '<li><b class="marque marque--ajout">Ajout</b> · 067 « Créer Facture » et 066 « Créer Devis », même éditeur de lignes : la case « Exonérée » de chaque ligne et la liste « Motif d’exonération », ouverte aux seuls motifs que la société a déclarés, avec la mention imprimée (prix-et-tva.md l. 131 ; prix-et-tva.md l. 132 ; documents-de-vente.md l. 87).</li>',
 '<li><b>Ajout</b> · ligne exonérée sans TVA : son HT est son TTC ; elle entre au total HT et au total TTC, pas au total TVA (prix-et-tva.md l. 135 ; documents-de-vente.md l. 69).</li>',
 '<li><b>Ajout</b> · une société qui n’a déclaré aucun motif ne voit jamais la case (prix-et-tva.md l. 132).</li>',
 '<li><b>Changé</b> · compte montré : H. Perrin, Montreuil · Croix-de-Chavaux → Y. Bernard, Responsable de l’établissement Lyon 3e · Guillotière (SAS Lebrun Mobile), dont la société a déclaré le motif des soins (N3.4) ; menu de son rôle, comme E3.1.</li>',
 '<li><b>Données fixes</b> · M. Paul Girard et la séance de soins sont inventés ; 16,58 € + 3,32 € = 19,90 € ; 16,58 € + 60,00 € = 76,58 € HT ; 19,90 € + 60,00 € = 79,90 € TTC.</li>',
 '<li><b>Changé</b> · « Remise sur le total » de 10 % à vide : les totaux montrés sont ceux des deux lignes seules, sans remise (prix-et-tva.md l. 77).</li>',
 '<li><b>Repris</b> · l’en-tête, le menu et les couleurs de images-module-06-E6.9-facture-remise-sur-le-total, avec les corrections que dit sa bande, l’en-tête et le menu changés comme dit plus haut.</li>',
]
t = bande(t, LIGNES)
ecrire(DST, t)
print("ok")
