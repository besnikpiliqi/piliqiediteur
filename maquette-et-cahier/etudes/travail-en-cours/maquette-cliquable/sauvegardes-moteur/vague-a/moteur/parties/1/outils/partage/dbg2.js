const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:900}});
const base='file:///tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/1/sortie/';
await p.goto(base+'B-autorisations-vendeur.html');
await p.locator('a[aria-label="Fermer"]').click();console.log(p.url().split('/').pop());
const sw=p.locator('a[role=switch]');console.log('switch liens',await sw.count());
await sw.first().click();console.log(p.url().split('/').pop());
await p.locator('a',{hasText:/^\s*Cocher\s*$/}).first().click();console.log(p.url().split('/').pop());
await b.close()})();
