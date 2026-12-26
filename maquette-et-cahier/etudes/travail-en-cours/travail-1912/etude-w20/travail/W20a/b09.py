import sys
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20a')
from lib import *
DOS='images-module-04'
CAT='catalogue.md'
def coupe_voile(s,garder=''):
    i=s.find('</main></div>')+len('</main></div>')
    return s[:i]+garder+'</div></body></html>'

# ---------- E005 : modifier un fournisseur de la société
N1='N4.1-modification-fournisseur-societe-formulaire-remp'
def e005():
    s=nouvelle('images-module-04/N4.1-fournisseurs-de-la-societe.html','Fournisseurs · modifier un fournisseur')
    w=lire('images-module-04/N4.1-nouveau-fournisseur.html')
    v=w[w.find('<div class="voile voile--centre">'):w.rfind('</div></body>')]
    v=v.replace('Nouveau fournisseur</h2><p class="fenetre__sous-titre">La fiche sert à toute la société : chaque établissement la propose à ses achats.</p>','Modifier le fournisseur</h2><p class="fenetre__sous-titre">La modification vaut pour toute la société : chaque établissement voit la fiche à jour.</p>')
    for a,b in [('value="Papeterie du Marais SARL"','value="Accessoires Pro Distribution"'),('value="001116979"','value="003357225"'),
                ('id="f-siret" name="f-siret" type="text" value=""','id="f-siret" name="f-siret" type="text" value="00335722558426"'),
                ('value="FR84001116979"','value="FR80003357225"'),
                ('name="f-adresse" type="text" value=""','name="f-adresse" type="text" value="14 rue des Ormes"'),
                ('name="f-ville" type="text" value=""','name="f-ville" type="text" value="93100 Montreuil"'),
                ('name="f-tel" type="text" value=""','name="f-tel" type="text" value="01 43 00 12 34"'),
                ('name="f-mail" type="text" value=""','name="f-mail" type="text" value="factures@accessoirespro.example"')]:
        assert v.count(a)==1,a
        v=v.replace(a,b)
    v=v.replace('<a class="bouton bouton--secondaire" href="#">Annuler</a>','<button class="bouton bouton--secondaire" type="button">Annuler</button>')
    v=re.sub(r'<a class="bouton bouton--principal" href="#">(<svg.*?</svg>)Enregistrer</a>',r'<button class="bouton bouton--principal" type="button">\1Enregistrer</button>',v,flags=re.S)
    s=nettoie(s); s=marques(s)
    assert s.count('<details class="menu-gestes" open>')==1
    s=s.replace('<details class="menu-gestes" open>','<details class="menu-gestes">')
    s=coupe_voile(s,v)
    bl=[nouveau('Modifier un fournisseur de la société','la fenêtre qui s’ouvre depuis « Modifier » dans le menu d’un fournisseur de la page « Fournisseurs » de l’espace de la société, remplie avec sa fiche (%s l. 85 et l. 89)'%CAT)+'.',
     '<b>Ajout</b> · la fiche se modifie pour toute la société : la même fiche sert à tous les établissements (%s l. 85).'%CAT,
     '<b>Ajout</b> · le SIREN, exigé pour un fournisseur établi en France, et le SIRET, facultatif, qui commence par lui (%s l. 92).'%CAT]
    ecrire(DOS,N1,bande(s,bl))
    liens(N1,('Fermer','depart'),('Annuler','depart'),('Enregistrer','04:N4.1-fournisseurs-de-la-societe'))

# ---------- E026 : modifier un service
N2='N4.7-modification-service-formulaire-nouveau-service'
def e026():
    s=nouvelle('images-module-04/N4.7-importer-des-services-apercu.html','Services · modifier un service')
    f=lire('images-module-1d/images-module-04-E4.6-nouveau-service-ou-taxe.html')
    m=main_de(f)
    # liste de choix ouverte retirée
    a=m.find('<ul aria-label="Où ce service est-il taxé ?" class="liste-choix"'); b=m.find('</ul>',a)+5
    assert a>0
    m=m[:a]+m[b:]
    for x,y in [('<span>Créer</span>','<span>Diagnostic</span>'),('<h1>Nouveau service</h1>','<h1>Modifier le service</h1>'),
        ('<input name="id" type="hidden" value=""/>','<input name="id" type="hidden" value="s2"/>'),
        ('name="nom" required="" type="text" value=""','name="nom" required="" type="text" value="Diagnostic"'),
        ('placeholder="Non fixé" type="text" value=""','placeholder="Non fixé" type="text" value="25,00"'),
        ('<input name="unite" type="text" value="l’heure"/>','<input name="unite" type="text" value="l’intervention"/>'),
        ('type="submit">Créer</button>','type="submit">Enregistrer</button>')]:
        assert m.count(x)==1,x
        m=m.replace(x,y)
    m=m.replace('data-a="go" data-r=\'{"v":"m","g":"MTR","t":"services"}\'','data-a="go"')
    s=remplace_main(s,m)
    s=nettoie(s); s=marques(s)
    s=coupe_voile(s)
    bl=[nouveau('Modifier un service','le formulaire d’un service, rempli avec la fiche de « Diagnostic », qui s’ouvre depuis « Modifier Diagnostic » dans la liste des services (%s l. 55 à l. 58)'%CAT)+'.',
     '<b>Ajout</b> · le service se retire de la caisse en décochant « Proposé à la caisse » ; il ne s’archive pas et reste sur ses documents (%s l. 35).'%CAT,
     '<b>Ajout</b> · « Où ce service est-il taxé ? » et l’« Unité de vente », imprimée sur chaque ligne qui le vend (%s l. 56 à l. 58).'%CAT]
    ecrire(DOS,N2,bande(s,bl))
    liens(N2,('Services','04:E4.5-services-exporter-importer-et-categories'),('Enregistrer','04:E4.5-services-exporter-importer-et-categories'),('Annuler','04:E4.5-services-exporter-importer-et-categories'))

# ---------- E185 : modifier un fournisseur de l'établissement
N3='N4.8-modification-fournisseur-etablissement-formulair'
def e185():
    s=nouvelle('images-module-1d/images-module-04-E4.8-fiche-fournisseur-de-l-etablissement.html','Fournisseurs · modifier un fournisseur')
    f=lire('images-module-1d/images-module-04-E4.8-nouveau-fournisseur-siren-et-pays.html')
    m=main_de(f)
    # fournisseur hors de France : ni SIREN ni SIRET
    for cls in ('SIREN<sup','SIRET</span>'):
        k=m.find(cls); a=m.rfind('<div class="ajout ajout--bas" data-etiquette="Ajout">',0,k); b=m.find('</label></div>',k)+14
        assert a>0 and b>a
        m=m[:a]+m[b:]
    for x,y in [('<span>Créer</span>','<span>Mobilteile Großhandel GmbH</span>'),('<h1>Nouveau fournisseur</h1>','<h1>Modifier le fournisseur</h1>'),
        ('<input name="id" type="hidden" value=""/>','<input name="id" type="hidden" value="fo2"/>'),
        ('value="Papeterie du Marais SARL"','value="Mobilteile Großhandel GmbH"'),
        ('maxlength="20" name="tva" type="text" value=""','maxlength="20" name="tva" type="text" value="DE812345674"'),
        ('name="adr" type="text" value=""','name="adr" type="text" value="Sendlinger Straße 12"'),
        ('name="cp" type="text" value=""','name="cp" type="text" value="80331"'),
        ('name="ville" type="text" value=""','name="ville" type="text" value="Munich"'),
        ('name="tel" type="text" value=""','name="tel" type="text" value="+49 89 5550 1234"'),
        ('name="email" type="email" value=""','name="email" type="email" value="factures@mobilteilegros.example"'),
        ('<option selected="">France métropolitaine</option>','<option>France métropolitaine</option>'),
        ('<option>Allemagne (DE)</option>','<option selected="">Allemagne (DE)</option>'),
        ('type="submit">Créer</button>','type="submit">Enregistrer</button>')]:
        assert m.count(x)==1,x
        m=m.replace(x,y)
    m=m.replace('data-a="go" data-r=\'{"v":"m","g":"MTR","t":"fournisseurs"}\'','data-a="go"')
    s=remplace_main(s,m)
    s=nettoie(s); s=marques(s)
    bl=[nouveau('Modifier un fournisseur','le formulaire d’un fournisseur de l’établissement, rempli avec la fiche de Mobilteile Großhandel GmbH, qui s’ouvre depuis « Modifier » de sa fiche (%s l. 85 et l. 86)'%CAT)+'.',
     '<b>Ajout</b> · un fournisseur établi hors de France a son n° de TVA, sans SIREN ni SIRET (%s l. 92).'%CAT,
     '<b>Ajout</b> · la modification vaut pour toute la société, et l’archivage n’est pas dans ce formulaire : aucune autorisation d’établissement n’archive ni ne restaure une fiche (%s l. 85 et l. 88).'%CAT]
    ecrire(DOS,N3,bande(s,bl))
    liens(N3,('Fournisseurs','04:E4.7-fournisseurs-colonne-siren-et-pays'),('Enregistrer','04:E4.8-fiche-fournisseur-de-l-etablissement'),('Annuler','depart'))

if __name__=='__main__':
    e005();e026();e185()
