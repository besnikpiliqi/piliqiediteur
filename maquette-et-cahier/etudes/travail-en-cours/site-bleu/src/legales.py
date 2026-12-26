"""Fait src/pages/N9 à N12 depuis les pages légales de la maquette. python3 -I src/legales.py DOSSIER-N SORTIE"""
import re,sys,glob,os
src,out=sys.argv[1:3]
CSS='''<style>.legal .corps section{display:grid;gap:14px;scroll-margin-top:100px}.legal .corps section+section{border-top:1px solid var(--bord);padding-top:30px;margin-top:12px}.legal .corps section h2{margin-top:0}.legal{grid-template-columns:minmax(0,1fr) 240px}.legal .corps{max-width:none}.legal .corps>section>*:not(.table){max-width:74ch}.legal .table{margin-top:6px}.legal .table td{font-size:15.5px}.version{display:inline-flex;align-items:center;gap:10px;margin-top:18px;border-radius:99px;background:#4338ca;color:#fff;padding:9px 16px;font-size:15px;font-weight:600}.version i{width:9px;height:9px;border-radius:50%;background:var(--soleil)}.versions{display:grid;gap:0}.versions li{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;padding:14px 0;border-top:1px solid var(--bord)}.versions li:first-child{border-top:0}.pdf{font:640 15.5px/1.2 "PILIQI Inter","PILIQI repli",sans-serif;color:var(--lien);background:var(--pale-2);border:0;border-radius:99px;padding:10px 18px;align-self:center;cursor:pointer}.versions b{color:var(--encre);display:block}
@media (max-width:1000px){.legal{grid-template-columns:minmax(0,1fr)}}
@media (max-width:760px){.legal .table{box-shadow:none;background:none;overflow:visible}.legal .table table,.legal .table tbody,.legal .table tr,.legal .table td{display:block}.legal .table thead{display:none}.legal .table tr{background:var(--surface);box-shadow:inset 0 0 0 1.5px var(--bord);border-radius:18px;padding:16px 18px;margin-bottom:12px}.legal .table td{border:0;padding:5px 0}.legal .table td::before{content:attr(data-t);display:block;font-size:14px;font-weight:640;color:var(--lien)}.legal .table td:first-child{color:var(--encre);font-weight:640}}</style>
'''
DESC={'N9':'Qui édite PILIQI, comment nous joindre, qui l’héberge.','N10':'Vos données dans PILIQI : pourquoi, combien de temps, qui les reçoit, et vos droits.','N11':'Le contrat entre votre société et l’éditeur de PILIQI.','N12':'Les seuls témoins que PILIQI pose, et pourquoi il n’a pas de bandeau.'}

LIENS={'conditions générales d’utilisation':'../images-module-2b/N11-conditions-generales.html','politique de confidentialité':'../images-module-2b/N10-politique-de-confidentialite.html','Cookies et traceurs':'../images-module-2b/N12-cookies-et-traceurs.html','Aide et contact':'SP10-aide-et-contact.html','La politique de confidentialité de Stripe':'https://stripe.com/fr/privacy','Les réglages des témoins de Stripe':'https://stripe.com/cookie-settings','Ce que Stripe en fait et vos droits : la politique de confidentialité':'../images-module-2b/N10-politique-de-confidentialite.html#traceurs-de-stripe'}
R='<span class="vide-a-remplir">'
L=lambda *x:'<ul>'+''.join(f'<li>{y}</li>' for y in x)+'</ul>'
FN=(('TVA en temps réel','8 €'),('Charges','8 €'),('Devis en ligne','8 €'),('Chiffres clés','5 €'),('Trésorerie','5 €'),('Stockage','5 €'),('Comptabilité','15 €'),('Votre comptable','15 €'))
ABO='<section id="abonnement"><h2>L’abonnement</h2><p>PILIQI ne s’adresse qu’à des professionnels, pour leur activité. Tous les prix sont hors taxes, sauf la commission de chaque paiement en ligne, dite TTC.</p><h3>Le forfait et les fonctions</h3><p>Le forfait coûte 13 € HT par mois. Il comprend un établissement, un compte en plus de celui du propriétaire et 50 factures par mois. Votre société y ajoute, une à une, les fonctions qu’elle veut. Le forfait et les fonctions ne coûtent jamais plus de 79 € HT par mois.</p><div class="table"><table><thead><tr><th>Fonction</th><th>Prix HT par mois</th></tr></thead><tbody>'+''.join(f'<tr><td data-t="Fonction">{a}</td><td data-t="Prix HT par mois">{b}</td></tr>' for a,b in FN)+'</tbody></table></div><p>« Charges » vient avec « TVA en temps réel » ou avec « Comptabilité », à son prix.</p><h3>Les options, hors du plafond</h3>'+L('un établissement de plus : 20 € HT par mois ;','un compte de plus : 5 € HT par mois, membres du cabinet que votre société déclare compris ;','des factures de plus, par cinquante, sans maximum : 0,05 € HT chacune ; au-delà du nombre choisi, 0,10 € HT chacune.')+'<h3>La place des documents déposés</h3><p>1 Go est compris. Au-delà, sans « Stockage », un dépôt de votre société est refusé, jamais celui de son cabinet lié ou de son expert-comptable déclaré. Rien ne s’efface.</p><h3>Payer, ajouter, retirer, résilier</h3>'+L('l’abonnement se paie chaque mois, ou à l’année, d’avance, 15 % de moins : une année payée ne se rembourse pas ;','une fonction ajoutée s’ouvre le jour même ; retirée, elle s’arrête le 1er du mois suivant ou, à l’année, à la fin de l’année payée ;','la résiliation se fait en ligne, sans frais ni préavis ;','les prix ne montent pas pendant douze mois après la validation ; ensuite, un changement s’annonce trois mois avant.')+'<h3>La commission de chaque paiement en ligne</h3><p>Chaque paiement réussi par un lien porte une commission de 0,20 € TTC, TVA comprise, la même dans tous les territoires. Stripe la retient sur le paiement, en plus de ses propres frais. PILIQI en fait une facture par mois, déjà payée. Elle reste due quand le paiement est remboursé ou contesté.</p><h3>Les cabinets d’expertise comptable</h3><p>PILIQI est gratuit pour un cabinet, sans condition ni limite de membres ni de place, hors la commission de ses propres paiements en ligne. Ce qu’il dépose chez un client compte dans la place de ce client, sans jamais s’y refuser.</p></section>'
def faits(k,a):
    a=re.sub(r'<a href="#">([^<]+)</a>',lambda m:f'<a href="{LIENS[m[1]]}">{m[1]}</a>' if m[1] in LIENS else f'<strong>{m[1]}</strong>',a)
    def ch(x,y):
        nonlocal a
        assert x in a,(k,x[:60]); a=a.replace(x,y,1)
    if k=='N9': ch(f'PILIQI est hébergé par {R}[dénomination de l’hébergeur]</span>, {R}[adresse]</span>, {R}[numéro de téléphone]</span>, en {R}[France, ou pays de l’Union européenne]</span>.',f'PILIQI est hébergé en France par Scaleway SAS, 8 rue de la Ville-l’Évêque, 75008 Paris, RCS Paris 433 115 904, {R}[numéro de téléphone]</span>.')
    if k=='N10':
        ch(f'l’hébergeur de PILIQI, {R}[dénomination]</span> ;','l’hébergeur de PILIQI, Scaleway SAS, en France ;')
        ch('PILIQI et ses sauvegardes sont hébergés en France ou dans un autre pays de l’Union européenne.','PILIQI et ses sauvegardes sont hébergés en France, chez Scaleway.')
        ch('obligatoire pour le propriétaire et les administrateurs, proposée aux autres comptes','obligatoire pour le propriétaire, les administrateurs, les comptes d’un cabinet et l’expert-comptable déclaré, et proposée aux autres comptes')
        ch('Le temps du compte, puis 5 ans après son retrait ; une demande','Le temps du compte ; après son retrait, l’adresse 5 ans, le mot de passe effacé aussitôt ; une demande')
        a=re.sub('et le nom et l’adresse professionnelle de son expert-comptable\\.','et le nom et l’adresse professionnelle de son expert-comptable, qui nous donne ceux des membres de son cabinet.',a)
        ch('</p><h3>Les deux rôles',f'</p><p>Délégué à la protection des données : {R}[nom et adresse e-mail]</span>.</p><h3>Les deux rôles')
    if k=='N12':
        ch(f'{R}[témoin de l’appareil de confiance]</span>','appareil_de_confiance')
        ch('Garde votre connexion ouverte pendant votre visite</td><td data-t="Durée">2 heures d’inactivité, 12 heures au plus','Garde votre connexion ouverte pendant votre visite</td><td data-t="Durée">2 heures d’inactivité, 12 heures au plus ; sur un poste reconnu, 12 heures d’inactivité, 16 heures au plus')
        ch('Jusqu’au retrait du poste','13 mois après la dernière connexion sur ce poste')
        ligne=lambda *x:'<tr>'+''.join(f'<td data-t="{t}">{v}</td>' for t,v in zip(('Nom','À quoi il sert','Durée','Posé quand'),x))+'</tr>'
        ch('</tbody></table></div></section>',ligne('Saisie d’un formulaire','Garde dans le navigateur ce que vous écriviez quand la session a pris fin, jamais un mot de passe ni un code','Jusqu’à l’envoi ou l’abandon du formulaire','À la fin d’une session')+'</tbody></table></div></section>')
    if k=='N11':
        ch(f'PILIQI agit pour elle, en sous-traitant : {R}[clauses de l’article 28, § 3, du RGPD]</span>.</p>','PILIQI agit pour elle, en sous-traitant, et s’engage à :</p>'+L('n’utiliser ces données que pour faire marcher votre espace, sur les instructions de votre société ;','les garder confidentielles et les protéger : connexions chiffrées, établissements isolés, sauvegardes chiffrées en France ;','ne faire appel qu’à des prestataires tenus aux mêmes engagements, dont la liste est publique ; un ajout ou un remplacement s’annonce trente jours avant, et votre société peut s’y opposer et résilier sans frais ;','aider votre société à répondre aux personnes qui veulent voir, corriger ou effacer leurs données ;','prévenir votre société dans les 24 heures s’il apprend que la sécurité de ses données est touchée, avec tout ce qu’il lui faut pour agir ;','à la fin du contrat, vous laisser télécharger toutes vos données, puis les effacer ou les garder jusqu’aux délais de la loi, à votre choix ;','vous donner de quoi vérifier que ces engagements sont tenus.')+'<p>Ces engagements suivent les clauses types de la Commission européenne (RGPD, article 28). Leur texte complet est une annexe de ces conditions, acceptée avec elles.</p>')
        ch(f' {R}[ce que devient un refus : à écrire par l’éditeur]</span>','')
        ch('valide la société.</li></ol>','valide la société.</li></ol><p>Un cabinet d’expertise comptable ne paie rien : dans les quatorze jours, il clique « Demander le courrier », et le code du courrier le valide. Une société que son cabinet invite est validée dès qu’elle accepte et s’abonne, sans essai ni courrier.</p>')
        ch('le type d’activité de la société','le type de votre société (« Entreprise » ou « Cabinet d’expertise comptable »)')
        i=a.index('<section',a.index('id="etapes"')); a=a[:i]+ABO+a[i:]
        i=a.rindex('<section',0,a.index('id="versions"')); a=a[:i]+('<section id="panne"><h2>Après une panne</h2><p>PILIQI s’engage à reprendre en quatre heures au plus, avec une heure de données perdues au plus.</p></section><section id="stripe"><h2>Votre compte Stripe</h2><p>Si vous connectez votre compte Stripe, vous autorisez PILIQI à agir dessus pour votre société : créer les paiements de vos factures, avec la commission que Stripe retient pour PILIQI, et lire les paiements, les remboursements, les contestations, les versements et l’état du compte. Votre contrat avec Stripe reste le vôtre.</p></section>')+a[i:]
    return a
for p in glob.glob(src+'/N9-*.html')+glob.glob(src+'/N1[0-2]-*.html'):
    n=os.path.basename(p); q=src+'/../images-module-1d/images-module-2b-'+n; p=q if os.path.exists(q) else p; k=n.split('-')[0]; s=open(p).read(); a=s[s.find('<article'):s.find('</article>')]
    a=re.sub(r'<svg[\s\S]*?</svg>','',a); titre=re.search(r'<h1[^>]*>(.*?)</h1>',a)[1]
    intro=re.search(r'<div class="alerte__texte">([\s\S]*?)</div>',a)
    a=a[a.find('<section'):]
    a=re.sub(r'<span class="a-remplir">',r'<span class="vide-a-remplir">',a)
    def table(m):
        rows=[re.findall(r'<span class="legal__etiq">(.*?)</span>((?:(?!<span class="legal__etiq">|</li>)[\s\S])*)',li) for li in re.findall(r'<li>([\s\S]*?</li>)',m[0])]
        if not rows or not rows[0]: return m[0]
        net=lambda x:re.sub(r'</?span(?: class="(?:legal__donnees-nom)?")?>','',x.replace('<span class="vide-a-remplir">','\x01').replace('</span>','\x02',x.count('vide-a-remplir'))).replace('\x01','<span class="vide-a-remplir">').replace('\x02','</span>') if 'vide-a-remplir' in x else re.sub(r'</?span[^>]*>','',x)
        return '<div class="table"><table><thead><tr>'+''.join(f'<th>{t}</th>' for t,_ in rows[0])+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td data-t="{t}">{net(v)}</td>' for t,v in r)+'</tr>' for r in rows)+'</tbody></table></div>'
    a=re.sub(r'<ul class="legal__donnees">[\s\S]*?</ul>',table,a)
    a=re.sub(r'<details[^>]*><summary>Voir le tableau des données</summary>','',a)
    a=re.sub(r'<summary>(.*?)</summary>',r'<h3>\1</h3>',a); a=re.sub(r'</?details[^>]*>','',a); a=re.sub(r'<div class="legal__corps">([\s\S]*?)</div>(?=\s*(?:<h3|</section|<p|$))',r'\1',a)
    a=a.replace('de 8 chiffres','de 8\u00a0chiffres'); a=re.sub(r'<h2 class="[^"]*">',"<h2>",a)
    def vers(m):
        r=''
        for li in re.findall(r'<li[^>]*>([\s\S]*?)</li>',m[0]):
            g=lambda c:re.sub('<[^>]+>','',(re.search(rf"<span class=\"{c}\">([^<]*)",li) or ['',''])[1]).strip()
            e=re.search(r'pastille__point"></span>([^<]+)',li); d=' · '.join(x for x in (e[1].strip() if e else '',g('versions__detail')) if x)
            r+=f'<li><span><b>{g("versions__nom")}</b>{d}</span><button type="button" class="pdf">Télécharger (PDF)</button></li>'
        return '<ul class="versions">'+r+'</ul>'
    a=re.sub(r'<ul class="versions">[\s\S]*?</ul>',vers,a)
    a=faits(k,a); c=[0]; toc=[]
    def sec(m):
        i=re.search(r'id="([^"]*)"',m[1]); t=re.sub('<[^>]+>','',re.search(r'<h2>(.*?)</h2>',a[m.start():])[1]); c[0]+=1; i=i[1] if i else f'p{c[0]}'; toc.append((i,t)); return f'<section id="{i}">'
    a=re.sub(r'<section([^>]*)>',sec,a)
    aide=''.join(f'<a href="#{i}">{t}</a>' for i,t in toc) if len(toc)>1 else ''
    autres=''.join(f'<a href="../images-module-2b/{f}.html">{t}</a>' for f,t in (('N9-mentions-legales','Mentions légales'),('N10-politique-de-confidentialite','Politique de confidentialité'),('N11-conditions-generales','Conditions générales'),('N12-cookies-et-traceurs','Cookies et traceurs')) if f!=n[:-5])
    it=re.sub(r'</?p[^>]*>','',intro[1]).strip() if intro else DESC[k]
    open(f'{out}/{n}','w').write(f'{titre} | {DESC[k]}\n{CSS}<section class="haut page"><div class="cadre"><h1 style="max-width:22ch">{titre}</h1><p style="max-width:70ch">{it}</p><span class="version"><i></i>En vigueur, version du 03/12/2027</span></div></section>\n<section class="bande"><div class="cadre article legal"><div class="corps">{a}</div><aside>'+(f'<h2>Dans cette page</h2><nav style="margin-bottom:22px">{aide}</nav>' if aide else '')+f'<h2>Pages légales</h2><nav>{autres}</nav></aside></div></section>\n')
    print(n,len(a),len(toc))
