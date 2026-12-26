import re, html, sys
EC="/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/images-module-1d/"
def norm(s): return re.sub(r'\s+',' ',html.unescape(s)).strip()
def ecran(t):
    t=re.sub(r'<aside class="annotation".*?</aside>','',t,flags=re.S)
    t=re.sub(r'<style.*?</style>','',t,flags=re.S)
    # valeurs de champs et options comptées comme texte
    t=re.sub(r'<input[^>]*value="([^"]*)"[^>]*>',lambda m:' '+m.group(1)+' ',t)
    t=re.sub(r'<[^>]+>',' ',t)
    return norm(t)
def bandeTxt(t):
    a=re.search(r'<ul class="annotation__liste">(.*?)</ul></aside>',t,flags=re.S).group(1)
    return [norm(re.sub(r'<[^>]+>',' ',x)) for x in re.findall(r'<li>(.*?)</li>',a,flags=re.S)]
def lignes_consignes(nom_section):
    c=open('/tmp/claude-0/s/776445562285/scratchpad/etude-w13/consignes-w13.md',encoding='utf-8').read()
    i=c.index(nom_section); j=c.index('\n### ',i+5) if '\n### ' in c[i+5:] else len(c)
    j=min(x for x in [c.find('\n### ',i+5),c.find('\n---',i+5)] if x>0)
    sec=c[i:j]
    b=sec[sec.index('- Bande'):]
    return [norm(re.sub(r'<[^>]+>',' ',m)) for m in re.findall(r'`(<li>.*?</li>)`',b)]
pages={
 'images-module-06-E6.15-creer-facture-debours':('### W13a-1',
   ['SAS Nettoyage Pro Est','Service MO-REP · Main-d’œuvre de réparation','Référence de la pièce *','Reçu n° 2027-118734','Montant *','29,76','Débours','Payé au nom et pour le compte du client, refacturé au centime près sur justificatif : sans TVA ni remise, hors chiffre d’affaires.','Ajouter un produit','Ajouter un service','Ajouter un débours','Répartie sur les lignes de vente au centime près, jamais sur les débours ; la remise ne dépasse jamais le total.','Total HT 100,00 € · TVA 20,00 € · Total TTC 120,00 € · Débours 29,76 € (hors TVA) · Net à payer 149,76 €','H. Perrin','Responsable de l’établissement Montreuil · Croix-de-Chavaux'],
   ['Sélectionnez une option','Répartie sur les lignes au centime près ;','Total HT 0,00 €'],'Créer Facture · débours'),
 'images-module-06-E6.15-creer-facture-ligne-exoneree':('### W13a-2',
   ['YB','Y. Bernard','Responsable de l’établissement Lyon 3e · Guillotière','Lyon 3e · Guillotière','LEBRUN MOBILE · LYN','M. Paul Girard','COQ-IP15 · Coque silicone iPhone 15','Service SOIN-1 · Séance de soins','Exonérée','Motif d’exonération *','Soins à finalité thérapeutique des professions de santé · Exonération de TVA, article L. 213-98 du CIBS','Imprimée sur la facture : « Exonération de TVA, article L. 213-98 du CIBS ». Une ligne exonérée n’a pas de TVA : son HT est son TTC.','Total HT 76,58 € · TVA 3,32 € · Total TTC 79,90 €'],
   ['Charges de l’établissement','Télécharger les documents','Occasions','Livre de police','Sélectionnez une option','Total HT 0,00 €','H. Perrin','Montreuil'],'Créer Facture · ligne exonérée'),
 'images-module-04-E4.13-101-comptes-portee-et-autorisations-de-societe':('### W13a-3',
   ['Modifier la portée et les autorisations de société','L. Fontaine · Administrateur','Accès aux établissements','Tous les établissements, présents et futurs','Une sélection d’établissements','Autorisations de société','Établissements : créer (avec tous les établissements), modifier, fermer et rouvrir','Responsables : nommer et retirer les responsables de ses établissements, créer leur compte et leur redonner l’accès (un responsable a tous les droits de son établissement)','Paramètres de la société : identité légale, siège, TVA et fin d’exercice (avec tous les établissements)','Accès : redonner l’accès aux vendeurs et aux observateurs de ses établissements (la personne présente choisit son mot de passe ; absente, il redevient son identifiant)','Gérer les fournisseurs de la société','Créer, modifier, archiver et restaurer les fiches des fournisseurs, avec leur compte bancaire et leurs documents ; voir les achats et les avoirs des établissements de sa portée.','Annuler','Enregistrer','S. Haddad'],
   ['Ses 2 jetons de l’API seront révoqués','ses 1 adresses de webhook désactivées','Les outils qui s’en servent s’arrêteront'],'Comptes · portée et autorisations de société'),
}
ok=True
for nom,(sec,doit,pas,titre) in pages.items():
    t=open(EC+nom+'.html',encoding='utf-8').read()
    e=ecran(t)
    for x in doit:
        if norm(x) not in e: print(nom,'MANQUE à l’écran:',x); ok=False
    for x in pas:
        if norm(x) in e: print(nom,'ENCORE à l’écran:',x); ok=False
    if f'<title>{titre}</title>' not in t: print(nom,'titre',titre); ok=False
    b=bandeTxt(t); att=lignes_consignes(sec)
    pos=-1
    for l in att:
        if l not in b: print(nom,'LIGNE de bande absente:',l[:80]); ok=False
        else:
            p=b.index(l)
            if p<pos: print(nom,'ordre',l[:60]); ok=False
            pos=p
    print(nom,'bande',len(b),'lignes dont',len(att),'données ; dernière :',b[-1][:30])
    print('  images:',[f for f in ['clair-1280','clair-390','sombre-1280','sombre-390'] if __import__('os').path.exists(EC+nom+'-'+f+'.webp')])
print('TOUT OK' if ok else 'PROBLEMES')
