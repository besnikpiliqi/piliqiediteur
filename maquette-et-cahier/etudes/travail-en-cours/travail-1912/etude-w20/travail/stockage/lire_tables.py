import json,re,sys
d=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/plan-parties/donnees/tables.json'))
for t in d['tables']:
    cols=t.get('colonnes') or []
    noms=[c['nom'] for c in cols]
    hit=[c for c in cols if re.search(r'taille|octets|cle_fichier|chemin|cle_objet|sha256|empreinte_(fichier|sha)|nom_fichier|type_mime|fichier_id',c['nom'])]
    if any(re.search(r'taille|octets|cle_fichier|chemin|cle_objet|nom_fichier|type_mime|fichier',c['nom']) for c in cols) or re.search(r'fichier|piece|pièce|document|logo|photo',t['table']):
        print('##',t['table'],'|',t.get('fichier'),'|',t.get('niveau'),'|',t.get('etat_texte'),'|',t.get('partie','')[:40])
        print('   cols:',', '.join(noms))
        for c in hit: print('     -',c['nom'],c['type'],c.get('nul'),'|',c.get('role','')[:110])
