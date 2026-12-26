import json,html,re,collections
O='/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/partie-23-moyen/'
g=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/partie-23-moyen-outils/graph.json'))
info=g['info']
T={'E23.1':'Fiche d’une facture : lien de paiement, paiement en ligne, refus','E23.2':'Modèles d’e-mail « Envoi » et « Relance » avec « Payer en ligne »','E23.3':'Fenêtres « Envoyer par e-mail » et « Relancer » avec le lien','E23.6':'Menu d’un établissement : « Paiement en ligne »','E23.7':'« Banque » de la société et « Affecter une opération » (versements de Stripe)','E23.8':'Fenêtre « Rembourser » : mode « Paiement en ligne »','E23.9':'Tableaux de bord : « À faire »','E23.10':'Menu de la société : « Intégrations »','E23.11':'Journal d’audit : paiement en ligne',
'EM23.1':'E-mail : paiement en ligne contesté','EM23.2':'E-mail : compte à reconnecter','EM23.3':'E-mails : alerte de sécurité (connecté, coupé, débranché)','F23.1':'Liste des paiements (filtre) et clôture du jour',
'N23.1':'Page « Paiement en ligne » d’un établissement (états du compte)','N23.2':'Notifications de l’établissement (retiré)','N23.3':'Page publique du lien de paiement (client)','N23.4':'Pages de retour de Stripe','N23.5':'Page « Intégrations » de la société','N23.6':'Fenêtres de l’établissement (retirées)','N23.7':'Pages refusées (introuvable, non ouverte à ce compte)','N23.8':'Compte Stripe de la société','N23.9':'Paiement en ligne avec le compte de la société','N23.10':'« Banque » : versement du compte de la société','N23.11':'Retour de Stripe : confirmer le compte, refus, échec','N23.12':'Compte Stripe d’un établissement','N23.13':'Contre-passer un paiement en ligne','R23.1':'Cabinet : « Ventes et achats » du dossier','R23.2':'Cabinet : « Banque » du dossier'}
def key(c):
    m=re.match(r'([A-Z]+)(\d+)\.(\d+)',c); return (m.group(1),int(m.group(2)),int(m.group(3)))
groups=collections.OrderedDict()
for p in sorted(info,key=lambda p:(key(p.split('-')[0]),p)):
    groups.setdefault(p.split('-')[0],[]).append(p)
def ttl(p):
    t=info[p]['title']; t=re.split(r'Janv\.',t)[0].strip(); return t
rows=[]
for code in sorted(groups,key=key):
    ps=groups[code]
    live=[p for p in ps if not info[p]['retired']]; ret=[p for p in ps if info[p]['retired']]
    li=''.join('<li><a href="%s.html">%s</a>%s</li>'%(p,html.escape(ttl(p)),' <span class="v">variante de compte</span>' if ('responsable' in p or 'administrateur' in p) else '') for p in live)
    li+=''.join('<li class="ret"><a href="%s.html">%s</a> <span class="v">page retirée (lot W7), ne se suit plus</span></li>'%(p,html.escape(ttl(p))) for p in ret)
    rows.append('<section><h2><span class="code">%s</span> %s</h2><ul>%s</ul></section>'%(code,html.escape(T.get(code,'')),li))
doc='''<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Maquette cliquable · partie 23 · essai</title>
<style>:root{--bg:#fafafa;--fg:#18181b;--mut:#52525b;--card:#fff;--bd:#e4e4e7;--ac:#1d4ed8}
@media (prefers-color-scheme:dark){:root{--bg:#18181b;--fg:#f4f4f5;--mut:#a1a1aa;--card:#27272a;--bd:#3f3f46;--ac:#93c5fd}}
body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.5 system-ui,sans-serif}main{max-width:960px;margin:0 auto;padding:24px 16px}
h1{font-size:1.5rem;margin:0 0 4px}p.mut{color:var(--mut);margin:.25rem 0 1rem}a{color:var(--ac)}
.start{display:flex;flex-wrap:wrap;gap:8px;margin:16px 0 24px}.start a{background:var(--ac);color:var(--bg);padding:10px 16px;border-radius:8px;text-decoration:none;font-weight:600}.start a.sec{background:transparent;color:var(--ac);border:1px solid var(--ac)}
section{background:var(--card);border:1px solid var(--bd);border-radius:10px;padding:12px 16px;margin:0 0 12px}h2{font-size:1rem;margin:0 0 6px}.code{font-family:ui-monospace,monospace;background:var(--bd);padding:1px 6px;border-radius:4px;margin-right:6px}
ul{margin:0;padding-left:20px}li{margin:2px 0}.v{color:var(--mut);font-size:.8rem}.ret a{color:var(--mut)}</style></head><body><main>
<h1>Maquette cliquable · partie 23 · essai</h1>
<p class="mut">Paiement d’une facture par un lien Stripe. Les boutons dont l’écran existe mènent à cet écran ; un contour en tirets (« Écran à dessiner ») marque un écran pas encore dessiné ; le menu et l’en-tête, hors de la partie 23, sont grisés (« Hors de l’essai »). Liens simples : aucune donnée, aucun calcul.</p>
<div class="start"><a href="N23.8-compte-de-la-societe-non-branche.html">Commencer</a><a class="sec" href="N23.5-integrations-proprietaire.html">Intégrations (propriétaire)</a><a class="sec" href="E23.1-fiche-facture-paiement-en-attente.html">Facture avec lien</a><a class="sec" href="N23.3-page-publique-a-payer.html">Côté client : page à payer</a></div>
<p class="mut">« Commencer » : le propriétaire connecte le compte Stripe de sa société (fenêtre, double authentification, confirmation du compte au retour de Stripe), puis envoie une facture avec le lien, que le client paie.</p>
'''+'\n'.join(rows)+'</main></body></html>'
open(O+'index.html','w',encoding='utf8').write(doc)
print(len(groups),'écrans',sum(len(v) for v in groups.values()),'pages')
