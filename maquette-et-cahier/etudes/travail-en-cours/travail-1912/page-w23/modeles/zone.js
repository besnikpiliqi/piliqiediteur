// Zone à montrer : de la barre « Journaux · Mois par mois · Suivi des pièces » (ou d'un sélecteur donné) au bas de <main>.
module.exports = async function zone(p, debut) {
  return p.evaluate((debut) => {
    const m = document.querySelector('main');
    const rm = m.getBoundingClientRect();
    let top = rm.top + window.scrollY;
    const els = Array.from(m.querySelectorAll('*'));
    let best = null;
    for (const el of els) {
      const t = el.textContent || '';
      const ok = debut ? t.includes(debut) : (t.includes('Journaux') && t.includes('Mois par mois') && t.includes('Suivi des pièces'));
      if (!ok) continue;
      const r = el.getBoundingClientRect();
      if (r.height < 10 || r.height > 140) continue;
      if (!best || r.height * r.width < best.height * best.width) best = r;
    }
    if (best) top = best.top + window.scrollY - 12;
    return { x: Math.floor(rm.left), y: Math.floor(top), width: Math.ceil(rm.width), height: Math.ceil(rm.bottom + window.scrollY - top) };
  }, debut || null);
};
