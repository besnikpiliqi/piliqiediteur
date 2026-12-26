"""Page des sites regardés, images comprises. Usage : python3 page-sites.py SORTIE"""
import sys,io,base64,html
from PIL import Image
L=[('stripe','Stripe','États-Unis','Un bleu-violet franc et de grandes cartes de tailles différentes, chacune avec un vrai morceau de logiciel dedans. C’est le plus proche de la couleur que vous voulez.',1),
('mercury','Mercury','États-Unis','Un haut de page très sombre, bleu-violet, avec un titre très grand au milieu et presque rien d’autre.',1),
('holded','Holded','Espagne','Le logiciel montré en grand juste sous le titre, posé sur un fond de couleur, et des bandes sombres qui coupent la page.',1),
('pennylane','Pennylane','France','La mosaïque de six fonctions avec des morceaux d’écran, et les grandes tuiles de confiance.',1),
('qonto','Qonto','France','Une bande noire pleine largeur avec des cartes, et des titres courts et forts.',1),
('shopify','Shopify, la caisse','Canada','La caisse montrée en très grand, et des sections aux coins arrondis qui se posent les unes sur les autres.',1),
('sumup','SumUp','Royaume-Uni','La caisse et le paiement montrés en grand, une carte par usage : encaisser, piloter, tenir ses finances.',1),
('indy','Indy','France','Des onglets : on choisit un sujet et l’écran change sans quitter la page.',0),
('toast','Toast, la caisse','États-Unis','Une grille de tuiles pleines de couleur, une par fonction.',0),
('xero','Xero','Nouvelle-Zélande','De petites cartes qui flottent sur l’image : « facture payée », un montant.',0),
('ramp','Ramp','États-Unis','Des cartes qui montrent le geste lui-même, pas une icône.',0),
('lexware','Lexware','Allemagne','Une ligne de chiffres sûrs juste sous le haut de page.',0)]
def img(n):
    i=Image.open(f'sites/{n}-tout.png').convert('RGB'); i=i.crop((0,0,i.width,min(i.height,3600))); i=i.resize((820,round(i.height*820/i.width)),Image.LANCZOS)
    b=io.BytesIO(); i.save(b,'JPEG',quality=74,optimize=True); return base64.b64encode(b.getvalue()).decode()
C=''.join(f'<section><div class="t"><h2>{html.escape(t)}</h2><span>{p}</span></div><p><b>Ce que je prends :</b> {html.escape(d)}</p><div class="v" tabindex="0"><img alt="Page d’accueil de {html.escape(t)}" src="data:image/jpeg;base64,{img(n)}"></div></section>' for n,t,p,d,_ in L)
open(sys.argv[1],'w',encoding='utf-8').write(f'''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Les sites que je regarde</title><style>
*{{box-sizing:border-box;min-width:0}}body{{margin:0;background:#eef0ff;color:#14123a;font:16px/1.5 system-ui,"Segoe UI",Roboto,sans-serif}}
header{{background:#312e81;color:#fff;padding:36px max(4vw,16px)}}h1{{margin:0 0 8px;font-size:clamp(28px,5vw,42px);line-height:1.08}}header p{{margin:0;max-width:62ch;color:#dfe2ff}}
main{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,380px),1fr));gap:20px;padding:24px max(4vw,16px)}}
section{{background:#fff;border-radius:18px;padding:18px;display:flex;flex-direction:column}}.t{{display:flex;justify-content:space-between;align-items:baseline;gap:12px}}h2{{margin:0;font-size:21px}}.t span{{color:#55527a;font-size:14px}}
section p{{margin:8px 0 14px;flex:1}}.v{{height:560px;overflow-y:auto;border-radius:12px;border:1px solid #d6d8f5}}.v img{{display:block;width:100%}}footer{{padding:0 max(4vw,16px) 40px;color:#3b3868;max-width:80ch}}
</style></head><body><header><h1>Les sites que je regarde</h1><p>Douze logiciels de caisse, de facturation et de comptabilité, en France et ailleurs. Faites défiler chaque image pour voir la page. Sous chaque nom : l’idée que j’adapte à PILIQI, avec nos propres dessins et nos propres textes.</p></header><main>{C}</main><footer>Photographiés le 24 décembre 2026. Certaines parties apparaissent vides, car ces sites ne les affichent qu’au défilement. Abby, Square et FreshBooks refusent les visites automatiques ; Axonaut et QuickBooks n’ont pas répondu à temps ; Lightspeed était caché par une fenêtre.</footer></body></html>''')
