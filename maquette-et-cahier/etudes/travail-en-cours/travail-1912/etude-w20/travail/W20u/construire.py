import re, json
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
D=EC+'images-module-14/'
dep=open(D+'E14.1-charges-expert-comptable.html',encoding='utf-8').read()
mod=open(EC+'images-module-04/E4.12-charges-fournisseur-de-la-societe.html',encoding='utf-8').read()
paul=open(EC+'images-module-26/N26.2-menu-compte-ouvert-vu-paul-r-membre-cabinet.html',encoding='utf-8').read()

FIN='</main></div></div></body></html>'
assert dep.count(FIN)==1

def nettoyer(s):
    # retire les marques de travail : jeton « ajout » entier dans class, et tout data-etiquette
    def cl(m):
        toks=[t for t in m.group(1).split() if t!='ajout']
        return 'class="%s"'%' '.join(toks) if toks else ''
    s=re.sub(r'class="([^"]*)"',cl,s)
    s=re.sub(r'\s*data-etiquette="[^"]*"','',s)
    s=re.sub(r'<(div|span)\s*>(?=<)',lambda m:m.group(0),s)
    return s

def bande(s,items):
    li=''.join('<li>%s</li>'%x for x in items)
    n=re.subn(r'(<aside class="annotation"[^>]*>.*?<ul class="annotation__liste">).*?(</ul></aside>)',lambda m:m.group(1)+li+m.group(2),s,count=1,flags=re.S)
    assert n[1]==1
    return n[0]

def titre(s,t):
    n=re.subn(r'<title>.*?</title>','<title>%s</title>'%t,s,count=1,flags=re.S); assert n[1]==1
    return n[0]

def css(s,c):
    i=s.rfind('</style>'); assert i>0
    return s[:i]+c+s[i:]

NOUV='<b class="marque marque--nouveau">Nouvel écran</b>'

base=nettoyer(dep)
base=css(base,"\n/* lisibilité des boutons pleins et des cases vides */\n.fi-btn:not(.gray):not(.danger):not(.success):not(.warning){background:var(--m1-bouton,var(--p700))}\n.fi-btn:not(.gray):not(.danger):not(.success):not(.warning):hover{background:var(--m1-bouton,var(--p700));filter:brightness(1.08)}\n:root:root:root body .piliqi-charges__rien{color:var(--tx3)}\n:root:root:root body .piliqi-charges__legende{color:var(--tx2)}\n")

# ---------------------------------------------------------------- E908 fenêtre
w=base
sv=re.search(r'<button aria-label="Fermer".*?</button>',mod[mod.find('role="dialog"'):],re.S)
croix=re.search(r'<button class="ib" data-a="mclose" aria-label="Fermer"[^>]*>(<svg.*?</svg>)</button>',mod,re.S).group(1)
def sel(opts,cur):
    return ''.join('<option value="%s"%s>%s</option>'%(v,' selected=""' if v==cur else '',l) for v,l in opts)
types=re.search(r'<optgroup label="Liste de PILIQI">(.*?)</optgroup>',mod,re.S).group(1)
types=types.replace(' selected=""','').replace('<option value="loyer">','<option value="loyer" selected="">')
assert 'value="loyer" selected' in types
taux=re.search(r'<select name="r0".*?</select>',mod,re.S).group(0)
svg_rm=re.search(r'data-a="chgldel"[^>]*>(<svg.*?</svg>)</button>',mod,re.S).group(1)
svg_lk=re.search(r'data-a="chgladd">(<svg.*?</svg>)Ajouter un autre taux',mod,re.S).group(1)
fourn=['SCI Talensac','Cabinet Exemple','Garage du Port','Régie Pub Ouest','Place de marché en ligne (Irlande)']
dl=''.join('<option value="%s"></option>'%f for f in fourn)
fen=('<div id="modal" class="modal-fige"><div class="ov" data-a="mclose-bg"><div class="mod fi-mod w4 " role="dialog" aria-modal="true" aria-label="Ajouter une charge">'
 '<div class="mh"><h2>Ajouter une charge</h2><button class="ib" data-a="mclose" aria-label="Fermer">'+croix+'</button></div>'
 '<div class="mb"><form data-f="chadd" id="f-chadd" class="fi-form" novalidate=""><input type="hidden" name="m" value="soc">'
 '<div class="fi-fld full"><span class="lb">La pièce (PDF, JPEG ou PNG)</span><label class="fi-file"><input type="file" name="piece" accept=".pdf,.jpg,.jpeg,.png" data-c="fifile"><span>Glissez-déposez vos fichiers ou <b>Parcourir</b></span></label><span class="hp">Facultative pour l’enregistrer, obligatoire pour la valider : une TVA ne se déduit pas sans pièce. Elle remplace la pièce d’avant.</span></div>'
 '<div class="fi-grid full" style="--cols:3">'
 '<label class="fi-fld "><span class="lb">Type de charge<sup aria-hidden="true">*</sup></span><span class="fi-in "><select name="ty" data-c="chgty" required=""><optgroup label="Liste de PILIQI">'+types+'</optgroup></select></span></label>'
 '<label class="fi-fld "><span class="lb">Fournisseur</span><span class="fi-in "><input name="four" type="text" value="" maxlength="120" list="dl-four" autocomplete="off"></span><span class="hp">Texte libre, ou un fournisseur de vos établissements ou de vos charges ; aucune fiche de fournisseur n’est créée.</span><datalist id="dl-four">'+dl+'</datalist></label>'
 '<label class="fi-fld "><span class="lb">N° de la pièce</span><span class="fi-in "><input name="num" type="text" value="" maxlength="60" autocomplete="off"></span><span class="hp">Facultatif pour un ticket.</span></label>'
 '<label class="fi-fld "><span class="lb">Date de la pièce<sup aria-hidden="true">*</sup></span><span class="fi-in "><input name="dt" type="date" value="2027-12-01" autocomplete="off" data-c="chgty" required=""></span></label>'
 '<label class="fi-fld "><span class="lb">Date de paiement</span><span class="fi-in "><input name="dp" type="date" value="" autocomplete="off" data-c="chgty"></span></label>'
 '<label class="fi-fld "><span class="lb">Mois de TVA</span><span class="fi-in "><input name="mtva" type="month" value="2027-12" autocomplete="off" data-i="chgmtva"></span><span class="hp"><span class="mtva-h">Proposé depuis les dates, à confirmer au paiement ; vous fixez le mois définitif.</span></span></label>'
 '<label class="fi-fld "><span class="lb">Établissement concerné</span><span class="fi-in "><select name="mg"><option value="" selected="">Toute la société</option><option value="NTE">Nantes · Talensac</option></select></span></label>'
 '<div class="fi-fld "><label class="fi-chk"><input type="checkbox" name="hf" value="1" data-c="chgty"><span>Fournisseur établi hors de France</span></label><span class="hp">Autoliquidation : la ligne se saisit HT, sa TVA est à la fois due et déductible, sans effet sur la TVA à payer.</span></div>'
 '</div><div class="chg-doublons full"></div>'
 '<div class="fi-fld full"><span class="lb">Une ligne par taux</span><div class="fi-rep" data-n="1"><div class="fi-rep-i" data-ligne="0">'
 '<label class="fi-fld "><span class="lb">Taux<sup aria-hidden="true">*</sup></span><span class="fi-in ">'+taux+'</span></label>'
 '<label class="fi-fld "><span class="lb">HT</span><span class="fi-in "><input name="ht0" type="text" value="" inputmode="decimal" autocomplete="off" data-i="chgl"></span></label>'
 '<label class="fi-fld "><span class="lb">TVA</span><span class="fi-in "><input name="tva0" type="text" value="" inputmode="decimal" autocomplete="off" data-i="chgl"></span></label>'
 '<label class="fi-fld "><span class="lb">TTC</span><span class="fi-in "><input name="ttc0" type="text" value="" inputmode="decimal" autocomplete="off" data-i="chgl"></span></label>'
 '<label class="fi-fld "><span class="lb">TVA déductible</span><span class="fi-in "><input name="ded0" type="text" value="" inputmode="decimal" autocomplete="off" data-i="chgl"></span><span class="hp"><span class="why">Proposée selon la nature de la ligne : toute la TVA d’un loyer.</span></span></label>'
 '<button type="button" class="ib rm" data-a="chgldel" aria-label="Retirer cette ligne" title="Retirer cette ligne">'+svg_rm+'</button></div></div>'
 '<button type="button" class="fi-lk" data-a="chgladd">'+svg_lk+'Ajouter un autre taux</button></div>'
 '<input type="hidden" name="n" value="1"><input type="hidden" name="val" value="1"><input type="hidden" name="d" value="0655"><input type="hidden" name="mtva_touche" value="0">'
 '<label class="fi-fld full"><span class="lb">Note</span><span class="fi-in"><textarea name="note" rows="2" maxlength="1000"></textarea></span></label>'
 '<p class="hp full">Avec ses chiffres et sa pièce, la charge que vous ajoutez est validée aussitôt.</p>'
 '<div class="chg-conf full" hidden=""></div></form></div>'
 '<div class="mf"><button type="submit" class="fi-btn " form="f-chadd">Ajouter la charge</button><button type="button" class="fi-btn gray" data-a="mclose">Annuler</button></div>'
 '</div></div></div>')
w=w.replace(FIN,'</main></div>'+fen+'</div></body></html>')
cssw=("\n/* fenêtre posée sur la page de départ, figée pour la capture */\n"
 ".modal-fige{position:absolute;inset:0;z-index:70}\n.modal-fige .ov{position:absolute;min-height:100%}\nbody:has(.modal-fige) #app{position:relative}\n"
 "@media (max-width:700px){body:has(.modal-fige) #app{max-height:3600px;overflow:hidden}}\n"
 ":root:root:root body .fi-file b,:root:root:root body .fi-lk{color:var(--m1-accent-texte)}\n")
w=css(w,cssw)
w=titre(w,'Ajouter une charge · expert-comptable déclaré · PILIQI')
w=bande(w,[
 NOUV+' · Ajouter une charge, vu par Jean P., expert-comptable déclaré : la fenêtre que le clic sur la case vide « Loyer, décembre 2027 » ouvre au-dessus de « Charges » de Troc Multimédia, type et mois déjà choisis (charges-et-tva.md l. 25).',
 '<b>Ajout</b> · Les champs de la fenêtre du propriétaire : pièce, type, fournisseur, n° et date de la pièce, date de paiement, établissement, autoliquidation, une ligne par taux, note (charges-et-tva.md l. 29 à 35, 37).',
 '<b>Ajout</b> · « Mois de TVA » et « TVA déductible » se saisissent : le mois est fixé par qui valide les charges, et le comptable corrige toujours les propositions, alors que le client les voit sans les écrire (charges-et-tva.md l. 36 et 60).',
 '<b>Ajout</b> · Phrase grise : avec ses chiffres et sa pièce, la charge qu’ajoute l’expert-comptable déclaré, qui peut la valider, naît validée (charges-et-tva.md l. 19).',
 '<b>Ajout</b> · « Ajouter la charge » remplace « Enregistrer (à valider par le comptable) » du propriétaire (charges-et-tva.md l. 19).',
])
open(D+'E14.1-fenetre-ajouter-une-charge-expert-comptable-declare.html','w',encoding='utf-8').write(w)

# ---------------------------------------------------------------- E908 après
a=base
old=re.search(r'<button aria-label="Loyer, décembre 2027 : rien de saisi, ajouter une charge"[^>]*>·</button>',a).group(0)
new='<button aria-label="Loyer, décembre 2027 : Validée" class="piliqi-charges__case piliqi-charges__case--validee" data-a="chcase" data-case="validee" data-d="0655" data-m="soc" data-ty="loyer" data-ym="2027-12" title="Validée" type="button">✓</button>'
assert a.count(old)==1
a=a.replace(old,new)
ok=('<div class="co ok" role="status"><svg aria-hidden="true" class="i" height="20" viewBox="0 0 24 24" width="20" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5"><circle cx="12" cy="12" r="9"/><path d="m8.5 12.5 2.5 2.5 4.5-5" stroke-width="2"/></svg>'
    '<div class="cot"><b>Charge ajoutée et validée</b><p>Loyer, décembre 2027.</p></div></div>')
k='<div class="fi-stack">'
assert a.count(k)==1
a=a.replace(k,k+ok)
a=titre(a,'Charge ajoutée · expert-comptable déclaré · PILIQI')
a=bande(a,[
 NOUV+' · Charge ajoutée, vue par Jean P., expert-comptable déclaré : après « Ajouter la charge », la case « Loyer, décembre 2027 » passe à ✓ (validée) et un bandeau le dit (charges-et-tva.md l. 19 et 25).',
 '<b>Ajout</b> · La charge qu’ajoute l’expert-comptable déclaré, avec ses chiffres et sa pièce, naît validée : ni « à valider » ni « renvoyée » (charges-et-tva.md l. 19).',
])
open(D+'E14.1-fenetre-ajouter-une-charge-expert-comptable-declare-apres.html','w',encoding='utf-8').write(a)

# ---------------------------------------------------------------- E909 menu
pi=paul.find('<div class="pop wide" id="pop"')
pop=paul[pi:paul.rfind('</div></body>')]
pop=pop.replace('Paul R.<small','Jean P.<small').replace('>Membre du cabinet<','>Expert-comptable · Cabinet Voisin<')
pop=pop.replace('Question de Cabinet Exemple','Question de Troc Multimédia')
assert 'Jean P.' in pop and 'Troc Multimédia' in pop and 'Cabinet Voisin' in pop
assert 'ajout' not in pop and 'p26-sous' not in pop and 'aria-expanded="false"' in pop
m=base.replace(FIN,'</main></div>'+pop+'</div></div></body></html>'.replace('</div></div>','</div>',1))
assert m.count('id="pop"')==1
cssm=("\n/* menu du compte posé sur la page */\n"
 ".p26-ext{margin-left:auto;color:var(--tx3)}\n.p26-ext .i{width:16px;height:16px}\n"
 "#pop .fi-ddl button .p26-chev{margin-left:auto;width:16px;height:16px;color:var(--tx3)}\n"
 "#app:has(>#pop){position:relative}\n#app>#pop.pop{position:absolute}\n#pop .pop-h{flex-wrap:wrap}\n")
m=css(m,cssm)
m=titre(m,'Menu du compte · expert-comptable déclaré · PILIQI')
m=bande(m,[
 NOUV+' · Menu du compte, vu par Jean P., expert-comptable déclaré : le menu du bouton du compte de l’en-tête, au-dessus de « Charges » de Troc Multimédia (ecrans.md l. 74 à 79).',
 '<b>Ajout</b> · « Votre profil », « Thème clair ou sombre », « Aide et contact », « Écrire à l’éditeur » et « Informations légales » (replié), puis « Déconnexion » : les entrées du menu des trois espaces, dans leur ordre (ecrans.md l. 74 à 79).',
 '<b>Ajout</b> · Pas de « Mes établissements » : l’expert-comptable déclaré n’ouvre aucun établissement du client (cabinets.md l. 15).',
 '<b>Ajout</b> · Pas d’« Espace du cabinet » ni d’« Administration de la société » : ces passages sont réservés au propriétaire du cabinet, et l’expert-comptable déclaré n’a pas d’espace du cabinet dans PILIQI (ecrans.md l. 103 ; cabinets.md l. 16).',
])
open(D+'E14.1-menu-du-compte-expert-comptable-declare.html','w',encoding='utf-8').write(m)
print('ok')
