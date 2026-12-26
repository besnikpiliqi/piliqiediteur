// empreinte de disposition d'un écran (exécutée dans la page)
module.exports = `(() => {
  const root = document.querySelector('main') || document.querySelector('#app') || document.body;
  const txt = e => (e.innerText || e.textContent || '').replace(/\\s+/g, ' ').trim();
  const vis = e => !!(e.offsetParent || e.getClientRects().length);
  const uniq = a => [...new Set(a)];
  const cl = e => (typeof e.className === 'string' ? e.className : '').split(/\\s+/).filter(Boolean);
  const hasCl = (e, re) => cl(e).some(c => re.test(c));
  const out = {};
  out.h1 = [...root.querySelectorAll('h1')].filter(vis).map(txt);
  out.actif = [...root.querySelectorAll('.tab.on, [aria-current=page]')].filter(vis).map(txt);
  out.h2 = uniq([...root.querySelectorAll('h2,h3,h4')].filter(vis).map(txt)).slice(0, 40);
  out.onglets = [...root.querySelectorAll('.tabs .tab, [role=tab], .tabs button, .tabs a')].filter(vis).map(txt);
  out.puces = [...root.querySelectorAll('.fcs .fc, .fcs button, .fcs a, [class*=chips] button, .fc')].filter(vis).map(txt);
  out.tuiles = [...root.querySelectorAll('[class*=kpi], [class*=tile], [class*=tuile], [class*=stat], .cs span, [class*=cnt], [class*=compteur]')].filter(vis).filter(e => txt(e).length < 90).map(txt);
  out.th = uniq([...root.querySelectorAll('th')].filter(vis).map(txt));
  out.boutons = uniq([...root.querySelectorAll('button, a.btn, [role=button], .btn')].filter(vis).map(txt).filter(Boolean)).slice(0, 60);
  out.cartes = [...root.querySelectorAll('.card, [class*=carte], section')].filter(vis).length;
  out.tableaux = [...root.querySelectorAll('table')].filter(vis).length;
  out.listes = [...root.querySelectorAll('ul,ol')].filter(vis).length;
  out.callouts = [...root.querySelectorAll('.co, [class*=callout], [class*=bandeau], [role=alert], [role=status]')].filter(vis).map(e => txt(e).slice(0, 110));
  out.recherche = [...root.querySelectorAll('input[type=search], input[type=text], select')].filter(vis).map(e => (e.placeholder || e.getAttribute('aria-label') || e.tagName));
  const sk = (e, d) => d < 0 ? '' : [...e.children].filter(vis).slice(0, 14).map(c => { const k = c.tagName.toLowerCase() + (cl(c).length ? '.' + cl(c).slice(0, 2).join('.') : ''); const s = sk(c, d - 1); return s ? k + '(' + s + ')' : k; }).join(' ');
  out.squelette = sk(root, 2);
  out.texte = txt(root).slice(0, 4000);
  out.hauteur = Math.round(root.getBoundingClientRect().height);
  return out;
})()`;
