'use strict';
/* ------------------------------------------------------------------ démarrage */
/* le cabinet lit, trie et filtre la liste des clients d'un établissement, sans rien y changer */
for (const t of ['A', 'CH', 'I']) GESTES_CLIENTS_LECTURE[t].forEach(k => GESTES_CAB[t].add(k));
/* un tableau plus large que son cadre garde sa colonne de gestes visible à droite (voir .deb-a dans app4.css) :
   repéré après chaque affichage, dans la page comme dans une fenêtre, et quand la fenêtre du navigateur change de taille */
function marquerDebordements() {
  document.querySelectorAll('.tw, .cx-tw, .pg-tw').forEach(w => {
    const deb = w.scrollWidth > w.clientWidth + 1, th = w.querySelector(':scope > table > thead > tr > th:last-child');
    const gestes = !!th && !!th.querySelector('.sr') && !th.textContent.replace(th.querySelector('.sr').textContent, '').trim();
    w.classList.toggle('deb-a', deb && gestes);
  });
}
let debPrevu = false;
const prevoirDebordements = affichage(() => { if (debPrevu) return; debPrevu = true; requestAnimationFrame(() => { debPrevu = false; marquerDebordements(); }); });
new MutationObserver(prevoirDebordements).observe(document.body, { childList: true, subtree: true });
ecouter('fenetre', 'resize', prevoirDebordements);
(async function init() {
  try { const t = localStorage.getItem(TKEY); if (t === 'dark' || t === 'light') document.documentElement.dataset.theme = t; } catch (e) { /* ignoré */ }
  /* la base s'ouvre avant le premier affichage : l'écran lit le compte connecté dans ses tables */
  await Demonstration.prete();
  S = load() || initState();
  if (window.innerWidth < 1100 && !S.tourIntro) S.tourOpen = false;
  render();
  /* une télétransmission interrompue par un rechargement se termine ; son message ne s'affiche qu'à la session de l'écran du rechargement */
  const numero = numeroDeSessionDeLEcran();
  setTimeout(() => { try { for (const d of Object.keys(S.tva || {})) { const T = S.tva[d][curPer(d)]; if (T && T.st === 'edi') finishEdi(d, numero); } } catch (e) { console.error(e); } }, 800);
})();
