const { chromium } = require('playwright');
(async () => {
  const f = 'file:///tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/images-module-14/E14.1-fenetre-ajouter-une-charge-expert-comptable-declare.html';
  const out = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W26/relecture-finale/navigateur/locale/';
  for (const [nom, opts, args] of [['sans', {}, []], ['locale-fr', {locale:'fr-FR'}, []], ['lang-fr', {locale:'fr-FR'}, ['--lang=fr-FR']]]) {
    const b = await chromium.launch({ args });
    const ctx = await b.newContext({ viewport: {width:1280, height:900}, ...opts });
    const p = await ctx.newPage(); await p.goto(f); await p.waitForTimeout(500);
    const els = await p.$$('input[type=date], input[type=month]');
    let i = 0;
    for (const e of els) { if (await e.isVisible()) { await e.screenshot({ path: out + nom + '-' + (i++) + '.png' }); } }
    console.log(nom, 'champs', els.length, 'visibles', i, 'navigator.language', await p.evaluate(() => navigator.language));
    await b.close();
  }
})();
