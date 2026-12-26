const { chromium } = require('playwright');
(async () => {
  const f = 'file:///tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/images-module-14/E14.1-fenetre-ajouter-une-charge-expert-comptable-declare.html';
  const out = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W26/relecture-finale/navigateur/locale/';
  const essais = [
    ['env-lang', { env: { ...process.env, LANG: 'fr_FR.UTF-8', LANGUAGE: 'fr_FR:fr', LC_ALL: 'fr_FR.UTF-8' }, args: ['--lang=fr-FR'] }],
    ['headless-new', { headless: true, args: ['--lang=fr-FR', '--headless=new'], env: { ...process.env, LANG: 'fr_FR.UTF-8', LANGUAGE: 'fr' } }],
  ];
  for (const [nom, lo] of essais) {
    try {
      const b = await chromium.launch(lo);
      const ctx = await b.newContext({ viewport: {width:1280, height:900}, locale: 'fr-FR' });
      const p = await ctx.newPage(); await p.goto(f); await p.waitForTimeout(500);
      const els = await p.$$('input[type=date], input[type=month]'); let i = 0;
      for (const e of els) if (await e.isVisible()) await e.screenshot({ path: out + nom + '-' + (i++) + '.png' });
      console.log(nom, 'ok', i);
      await b.close();
    } catch (e) { console.log(nom, 'erreur', String(e).slice(0, 200)); }
  }
})();
