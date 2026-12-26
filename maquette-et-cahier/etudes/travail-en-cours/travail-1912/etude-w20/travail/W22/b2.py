import sys; sys.path.insert(0,"/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W22")
from lib import *
M='methodes-du-cabinet.md'
BOUT_ICO='<svg class="i" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13.5 4.5 21 12m0 0-7.5 7.5M21 12H3"/></svg>'
def past(c,t): return '<span class="pastille pastille--%s"><span class="pastille__point"></span>%s</span>'%(c,t)
# ---------- R16.4
p='images-module-16/R16.4-banque-tenue-par-mon-cabinet'; sauve(p); s=lire(p)
s=rep(s,'Frais bancaires (règle habituelle) → 627000 Services bancaires','Règle « Frais bancaires » → 627000 Services bancaires')
s=rep(s,'Loyer mensuel (bail, quittance de décembre) → 613200 Loyers immobiliers','Règle du dossier « Loyer SCI Les Charpentiers » → 613200 Loyers immobiliers')
s=rep(s,'<span class="petit13">Dernier relevé : 30/11/2027</span>','<span class="petit13">Dernier relevé : 30/11/2027</span><a class="bouton bouton--secondaire" href="#">Règles de ce dossier</a>')
s=li_en_tete(s,'<li><b>Corrigé le 20/12/2026</b> · la proposition d’une règle dit « Règle « [nom] » → [compte] [intitulé] » et, pour une règle du dossier, « Règle du dossier « [nom] » → … » ; le lien « Règles de ce dossier » ouvre les règles du dossier, que toute l’équipe lit ; « Créer une règle » n’est pas offert à la collaboratrice comptable, seuls le chef de mission et le signataire règlent une règle du dossier (%s l. 29 et l. 31).</li>'%M)
ecrire(p,s)
# ---------- R17.2
p='images-module-17/R17.2-revision-cycles-et-visas'; sauve(p); s=lire(p)
def carte_cycle(nom,code,etat,visas,sol,var,note):
    return ('<div class="cycle17"><div class="cycle17__tete"><span><b>%s</b> <span class="code13">%s</span></span><span class="cycle17__visas">%s%s</span></div>'%(nom,code,etat,visas)
      +('<div class="dd16"><span>Solde de l’exercice · du précédent</span><b>%s</b></div><div class="dd16"><span>Variation</span><b>%s</b></div>'%(sol,var) if sol else '')
      +'<p class="petit13">%s</p><div class="barre17" style="margin-top:0"><a class="bouton bouton--secondaire bouton--petit" href="#">Ouvrir la feuille</a></div></div>'%note)
V1='<span class="visa17 visa17--ok">Niveau 1 · Inès B.</span>'; V2='<span class="visa17 visa17--ok">Niveau 2 · Paul R.</span>'
N2=past('ok','Visée niveau 2'); N1=past('info','Visée niveau 1')
i=s.index('<div class="pile-cartes13"><div class="cycle17">'); j=s.index('</div><div class="barre17">',i)
bloc=('<div class="pile-cartes13"><div class="ligne17"><span>Révision de l’exercice : niveau 3<small>Le signataire la vise une fois chaque feuille visée au niveau 2.</small></span><span class="ligne17__droite">'+past('attention','À faire')+'</span></div>'
 +carte_cycle('Trésorerie','512',N2,V1+V2,'142 318,40 € · 96 870,15 €','+45 448,25 € (+46 %)','Rapprochement au 30/11 ; 9 opérations à affecter · 3 pièces jointes')
 +carte_cycle('Clients','411',N2,V1+V2,'103 662,00 € · 91 240,00 €','+12 422,00 € (+13 %)','Balance âgée du 03/12 justifiée ; Studio Nord à relancer · 2 pièces jointes')
 +carte_cycle('Fournisseurs','401 · 404',N1,V1,'32 148,00 € · 33 400,00 €','−1 252,00 € (-4 %)','Factures reçues de novembre en cours de validation · 2 pièces jointes')
 +carte_cycle('Immobilisations','21 · 28',N2,V1+V2,'184 200,00 € · 169 800,00 €','+14 400,00 € (+8 %)','Plaqueuse de chants proposée en immobilisation · 1 pièce jointe')
 +carte_cycle('Personnel','42 · 43 · 64',past('attention','À revoir'),'<span class="visa17">Niveau 1 · Inès B. · ne compte plus</span><span class="visa17">Niveau 2 · Paul R. · ne compte plus</span>','243 750,00 € · 236 650,00 €','+7 100,00 € (+3 %)','À revoir : les soldes ont changé depuis le visa du 03/12/2027 (645000 : 96 420,00 € → 97 210,00 €).')
 +carte_cycle('Stocks et en-cours','3 · 71',past('neutre','Sans objet'),'','','','Aucun compte de ce cycle n’a de solde : cette feuille ne se vise pas.')
 +'<p class="petit13">Autres cycles : État (TVA, IS), capitaux propres et emprunt (164000), liste complète en tableur.</p>')
s=s[:i]+bloc+s[j:]
# retire le bouton global de visa : un visa se fait sur la feuille de son cycle
a=s.index('</div><div class="barre17"><a class="bouton bouton--principal"',i); b=s.index('</div>',s.index('</a>',a))+6
s=s[:a]+'</div>'+s[b:]
# revue analytique
s=rep(s,'<small>+ 22 % sur 2026, au-delà du seuil du cabinet de 15 % : hausse du carnet de commandes (explication du client, 02/12/2027).</small>','<small>+ 22 % sur 2026 (+ 8 800,00 €), au-delà de 15 % (réglage du cabinet) et du seuil de signification de 4 500,00 € : hausse du carnet de commandes (explication du client, 02/12/2027).</small>')
s=rep(s,'<small>+ 3 % sur 2026, sous le seuil du cabinet.</small>','<small>+ 3 % sur 2026 (+ 7 100,00 €), sous les 15 % du réglage du cabinet.</small>')
s=rep(s,'<small>+ 18 % sur 2026 : une facture de régularisation 2026 reçue en 2027.</small>','<small>+ 18 % sur 2026 (+ 5 400,00 €), au-delà de 15 % (réglage du cabinet) et du seuil de signification de 4 500,00 € : une facture de régularisation 2026 reçue en 2027.</small>')
for pst in ['Justifiée','Sous le seuil','À justifier']:
    pat='<span class="pastille__point"></span>%s</span></span></div>'%pst
    assert s.count(pat)==1,(pst,s.count(pat))
    s=s.replace(pat,'<span class="pastille__point"></span>%s</span><a class="bouton bouton--secondaire bouton--petit" href="#">Ouvrir la feuille</a></span></div>'%pst)
k=s.index('Revue analytique</h2></div>')+len('Revue analytique</h2></div>')
s=s[:k]+'<div class="ligne17"><span>Seuil de signification<small>4 500,00 €, fixé le 28/11/2027 par Paul R.</small></span><span class="ligne17__droite"><a class="bouton bouton--secondaire" href="#">Fixer le seuil</a></span></div>'+s[k:]
s=repl_li(s,'les cycles de l’exercice, chacun avec ses visas','<li><b>Ajout</b> · les cycles de l’exercice, chacun avec son état et ses visas de niveau 1 (collaborateur comptable) et 2 (chef de mission) ; le niveau 3, que seul le signataire donne, est une ligne au-dessus des cartes ; le visa se donne sur la feuille du cycle (%s l. 42 à 51 ; equipe-du-cabinet.md l. 45).</li>'%M)
s=repl_li(s,'la revue analytique (variations au-delà','<li><b>Ajout</b> · la revue analytique (variations au-delà du pourcentage du cabinet et du seuil de signification), chaque ligne menant à sa feuille, les points en suspens, chacun avec sa question au client (partie 15), et la supervision du chef de mission (%s l. 44 et l. 45).</li>'%M)
s=li_en_tete(s,'<li><b>Corrigé le 20/12/2026</b> · chaque cycle a son état (en cours, visée niveau 1, visée niveau 2, à revoir, sans objet) et le lien « Ouvrir la feuille » ; le niveau 3 devient la ligne « Révision de l’exercice : niveau 3 » ; la revue analytique cite le pourcentage du cabinet et le seuil de signification, chaque ligne menant à sa feuille ; le seuil se montre, avec « Fixer le seuil » ; le bouton « Viser au niveau 2 » de la page s’efface, un visa se donnant sur la feuille de son cycle (%s l. 36 et l. 39 à 52).</li>'%M)
ecrire(p,s)
# ---------- N17.1 étape 4
p='images-module-17/N17.1-cloture-etape-4-revision-visee'; sauve(p); s=lire(p)
s=rep(s,'<small>Le signataire vise la révision une fois les cycles visés au niveau 2.</small>','<small>Le signataire vise la révision une fois les cycles visés au niveau 2, et les comptes arrêtés.</small>')
k=s.index('<li><span class="liste13__icone liste13__icone--attention">') if '<li><span class="liste13__icone liste13__icone--attention">' in s else -1
print('k',k)
ecrire(p,s)
