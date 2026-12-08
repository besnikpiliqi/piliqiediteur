import json, re, pathlib, sys
here = pathlib.Path(__file__).parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(here.parent / 'outils'))
import generer_schema
echec_c1 = generer_schema.controle_c1(here.parent.parent / 'cahier' / '2-base-de-donnees.md', here / 'base' / 'schema.js')
if echec_c1:
    print('C1 :', echec_c1, file=sys.stderr)
    sys.exit(1)
seed = json.loads((here / 'seed.json').read_text(encoding='utf-8'))
seed_js = json.dumps(seed, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
css = '\n'.join((here / f).read_text(encoding='utf-8') for f in ['app.css', 'app2.css', 'app3.css', 'app4.css', 'app5.css', 'app6.css'])
js = '\n'.join((here / f).read_text(encoding='utf-8') for f in ['app-core.js', 'app-ui.js', 'app-cab.js', 'app-cab2.js', 'app-soc.js', 'app-fin.js', 'app-fin2.js', 'app-fin3.js', 'app-fin4.js', 'app-real.js', 'app-real2.js', 'app-real3.js', 'app-auts.js', 'app-real4.js', 'app-etab.js', 'app-etab2.js', 'app-vente.js', 'app-clients.js', 'app-listes.js', 'app-cabr.js', 'app-cabr2.js', 'app-cabcli.js', 'app-livre.js', 'app-dash.js', 'app-refonte.js', 'app-compta.js', 'app-zip.js', 'app-occasion.js', 'app-init.js'])
assert '</script' not in js.lower(), 'closing script tag inside JS'
fonts = 'https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap'
html = f'''<title>Piliqi Maquette unique</title>
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="description" content="Maquette unique de Piliqi : l’espace du cabinet et l’espace de la société, sept clients dont quatre commerces, création de clients de tout type, rôles, charges, TVA et registres, aux règles 2027.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{fonts}">
<style>
{css}
</style>
<div id="app"><noscript><p style="padding:24px">Cette démonstration a besoin de JavaScript.</p></noscript></div>
<aside id="tour" aria-label="Parcours guidé"></aside>
<div id="pop"></div>
<div id="modal"></div>
<div id="toasts" role="status" aria-live="polite"></div>
<script>
const SEED = {seed_js};
</script>
<script>
{js}
</script>
'''
out = here.parent / 'piliqi-demo.html'
out.write_text(html, encoding='utf-8')
print('written', out, len(html.encode('utf-8')), 'bytes')
