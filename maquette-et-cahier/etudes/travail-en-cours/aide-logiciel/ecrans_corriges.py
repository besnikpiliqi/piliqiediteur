"""Écrans mis d'accord avec leurs règles (textes et champ seulement). python3 -I ecrans_corriges.py [--ecrit]"""
import csv,re,sys
R='/tmp/claude-0/s/776445562285/scratchpad/'; E=R+'maquette/maquette-et-cahier/en-cours/'; W='--ecrit' in sys.argv
L=[r['chemin'] for r in csv.DictReader(open(R+'plan-parties/donnees/dossiers-ecrans.tsv',encoding='utf-8'),delimiter='\t')]
f=[]
def ch(p,paires):
    t=s=open(E+p,encoding='utf8',newline='').read()
    for a,b in paires:
        assert s.count(a)>=1,(p,a[:60]); s=s.replace(a,b)
    if s!=t: f.append(p); W and open(E+p,'w',encoding='utf8',newline='').write(s)
B=re.compile(r'\n?<div class="lp-bon-pj lp-pidpj"><span class="lb">Copie de la pièce .*?Parcourir</b></span></label></div>',re.S)
for p in L:
    if '-12-E12.1' in p or '26-E26.10' in p or '/F12.' in p:
        t=open(E+p,encoding='utf8',newline='').read(); s,n=B.subn('',t)
        if n: assert n==1 and len(t)-len(s)<2600,(p,n); f.append(p); W and open(E+p,'w',encoding='utf8',newline='').write(s)
    if p.endswith('C8.1-garder-une-part-remise-en-etat.html'): ch(p,[('Une facture « Frais de remise en état » de 80,00 € TTC à 20 % (HT 66,67 €, TVA 13,33 €), que le dépôt règle aussitôt : paiement du mode « Dépôt de garantie », TVA exigible ce jour.','Une indemnité de 80,00 € qui paie la remise en état du bien, hors du champ de la TVA, avec son reçu d’indemnité numéroté dans la série « IND ».')])
    if p.endswith(('N4.7-importer-des-clients-fichier.html','N4.7-importer-des-clients-fichier-refuse.html')): ch(p,[('CSV, 1 000 lignes au plus','CSV, 20 000 lignes au plus')])
    if p.endswith('E24.5-fermer-un-etablissement-fenetre.html'): ch(p,[('L’établissement ferme pour toujours.','L’établissement arrête son activité : ses clôtures finales sont faites.'),('>Code de votre application d’authentification</label>','>Votre mot de passe</label>'),('class="champ__saisie champ__saisie--chiffres" id="confirmation" inputmode="numeric" name="confirmation" placeholder="000 000" type="text"','autocomplete="current-password" class="champ__saisie" id="confirmation" name="confirmation" type="password"'),('Confirmez l’enregistrement avec le code à 6 chiffres.','Confirmez la fermeture avec votre mot de passe.')])
print(len(f),*f,sep='\n')
