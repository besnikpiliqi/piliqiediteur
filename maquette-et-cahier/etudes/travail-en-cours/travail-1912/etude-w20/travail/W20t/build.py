import re, json
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/images-module-11/'
d=open(EC+'C11.1-fec-de-l-expert-comptable-declare.html',encoding='utf-8').read()
mod=open(EC+'N11.12-production-nouveau-fec-confirmation-avec-double.html',encoding='utf-8').read()
def once(s,old,new):
    assert s.count(old)==1,(s.count(old),old[:80]); return s.replace(old,new)
def bande(s,items):
    i=s.find('<ul class="annotation__liste">'); j=s.find('</ul>',i)
    li=''.join('<li>%s</li>'%x for x in items)
    return s[:i]+'<ul class="annotation__liste">'+li+s[j:]
# fenêtre du modèle
vi=mod.find('<div class="voile voile--centre">'); fen=mod[vi:mod.rfind('</div></body></html>')]
fen=once(fen,'<p class="fenetre__sous-titre">Exercice 2027 · clos le 15/04/2028 · 005569900FEC20271231.txt</p>','<p class="fenetre__sous-titre">SAS Mobile Express · exercice 2027 · 005569900FEC20271231.txt</p>')
fen=once(fen,'<p>Un nouveau fichier du FEC de l’exercice 2027 sera produit et gardé à côté du précédent, avec sa date, son empreinte et son auteur. Seuls EcritureLet et DateLet peuvent différer : le lettrage est celui en vigueur ce jour-là.</p>','<p>Un nouveau fichier du FEC de l’exercice 2027 de SAS Mobile Express sera produit par C. Martin et gardé à côté du précédent, avec sa date, son empreinte et son auteur. Seuls EcritureLet et DateLet peuvent différer : le lettrage est celui en vigueur ce jour-là.</p>')
assert fen.count('href="#"')==2
# page fenêtre
p=once(d,'<title>Fichier des écritures</title>','<title>Produire à nouveau le FEC · PILIQI</title>')
p=bande(p,[
 '<b class="marque marque--nouveau">Nouvel écran</b> · Fichier des écritures · produire à nouveau le FEC : la confirmation vue par C. Martin, expert-comptable déclaré, avec le code à 6 chiffres de la double authentification (comptabilite.md l. 76).',
 '<b>Ajout</b> · l’expert-comptable de la société, déclaré ou cabinet lié, produit le FEC avec la double authentification exigée (comptabilite.md l. 14 et l. 19).',
 '<b>Ajout</b> · le nouveau fichier se garde à côté du précédent avec sa date, son empreinte et son auteur ; seuls EcritureLet et DateLet peuvent différer, le lettrage étant celui en vigueur ce jour-là (comptabilite.md l. 76).',
 '<b>Ajout</b> · la production porte son jeton unique et s’inscrit au journal d’audit avec son auteur (demandes-repetees.md l. 20 ; comptabilite.md l. 14).'])
p=p.rstrip()
assert p.endswith('</main></div></div></body></html>'), p[-60:]
p=p[:-len('</div></body></html>')]+fen+'</div></body></html>'
open(EC+'C11.1-fenetre-produire-a-nouveau-fec-expert-comptable-declare.html','w',encoding='utf-8').write(p)
# page d'après
a=once(d,'<title>Fichier des écritures</title>','<title>FEC produit à nouveau · PILIQI</title>')
a=bande(a,[
 '<b class="marque marque--nouveau">Nouvel écran</b> · Fichier des écritures · FEC produit à nouveau : la page après la confirmation vue par C. Martin ; le nouveau fichier du FEC 2027 est gardé à côté du précédent et figure en tête de « Productions de ce FEC » (comptabilite.md l. 76).',
 '<b>Ajout</b> · le nouveau fichier garde sa date, son empreinte et son auteur ; seuls EcritureLet et DateLet peuvent différer du fichier précédent, qui reste dans la liste (comptabilite.md l. 76).',
 '<b>Ajout</b> · la production s’inscrit au journal d’audit de la société avec son auteur (comptabilite.md l. 14).'])
bd='<div class="alerte alerte--info" role="status"><svg class="i" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m4.5 12.75 6 6 9-13.5"/></svg><div class="alerte__texte"><p>FEC de l’exercice 2027 produit à nouveau : tous les contrôles ont réussi.</p></div></div>'
a=once(a,'<div class="pile-m5"><section class="carte">','<div class="pile-m5">'+bd+'<section class="carte">')
a=once(a,'15/04/2028 · C. Martin, expert-comptable déclaré</span>','12/05/2028 · C. Martin, expert-comptable déclaré</span>')
a=once(a,'b577607bddedc77524c1ad8b5a39bc53b989894d0db1baa132cc5f001bd159ce','3f9a1c7e5b2d84606c1e9f73a2d5b8014e6c7a90d3b1f2584a6e0c97d1b3a5e2')
def row(date,emp):
    return ('<tr class=""><td class="" data-l="Produit le">%s</td><td class="" data-l="Par">C. Martin · expert-comptable déclaré</td><td class="" data-l="Fichier"><span class="nombre-fixe">005569900FEC20271231.txt</span></td><td class="" data-l="Empreinte"><span class="nombre-fixe empreinte">%s</span></td><td class="" data-l="Contrôle"><span class="pastille pastille--ok pastille--petite"><span class="pastille__point"></span>Contrôlé</span></td></tr>'%(date,emp))
mi=mod.find('apercu--hist',mod.find('<main')); sj=mod.rfind('<section',0,mi); sk=mod.find('</section>',mi)+10
card=mod[sj:sk]
tb=card.find('<tbody>')+7; te=card.find('</tbody>')
card=card[:tb]+row('12/05/2028','3f9a1c7e5b2d8460…')+row('15/04/2028','b577607bddedc775…')+card[te:]
assert 'Une nouvelle production' in card
card=re.sub(r'<p class="phrase-grise">.*?</p>','<p class="phrase-grise">Chaque production est gardée à côté de la précédente : seuls EcritureLet et DateLet peuvent différer d’un fichier à l’autre.</p>',card)
anchor='<section class="carte"><div class="carte__tete"><h2 class="carte__titre"><svg class="i" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19.5 14.25v-2.625a3.375 3.375 0 0 0-3.375-3.375h-1.5A1.125 1.125 0 0 1 13.5 7.125v-1.5a3.375 3.375 0 0 0-3.375-3.375H8.25m0 12.75h7.5m-7.5 3H12M10.5 2.25H5.625c-.621 0-1.125.504-1.125 1.125v17.25c0 .621.504 1.125 1.125 1.125h12.75c.621 0 1.125-.504 1.125-1.125V11.25a9 9 0 0 0-9-9Z"/></svg>Description du FEC</h2>'
a=once(a,anchor,card+anchor)
open(EC+'C11.1-fenetre-produire-a-nouveau-fec-expert-comptable-declare-apres.html','w',encoding='utf-8').write(a)
P='C11.1-fenetre-produire-a-nouveau-fec-expert-comptable-declare'
json.dump([
 {"page":P,"libelle":"Annuler","cible":"depart"},
 {"page":P,"libelle":"Fermer","cible":"depart"},
 {"page":P,"libelle":"Produire à nouveau le FEC","cible":"11:"+P+"-apres"},
 {"page":P,"libelle":"Code de votre application d’authentification","cible":"affichage"},
],open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/lots/W20t-liens.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
