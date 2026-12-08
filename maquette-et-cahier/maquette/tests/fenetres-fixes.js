// Une fenêtre ou un panneau ouvert reste fixe à l'écran, et la page derrière ne défile pas (ecrans.md ; section 26 de
// app-m1.css : `.voile` fixé, `html:has(#modal .voile, #modal .ov)` sans défilement, `scrollbar-gutter:stable`).
// À 1 280 px et à 390 px, en clair et en sombre, avec de vraies barres de défilement (la page de test les cache d'habitude) :
//  1. « Rôle et autorisations » de D. Roux, ouvert par C. Ferrand dans l'équipe de Lyon (le panneau latéral) ;
//  2. la fenêtre centrée « Nommer responsable » de la même équipe (`.voile--centre`, écrite par app-m1.js) ;
//  3. la fenêtre « Décocher … » du retrait d'une activité (`.voile--centre`, plus haute que l'écran) ;
//  4. une fenêtre `.ov` ouverte par `openModal` (haute de plusieurs écrans).
// Pour chacune : la page est descendue avant l'ouverture (`window.scrollY` non nul, noté) ; molette sur la fenêtre
// jusqu'en bas et au-delà, molette sur le voile hors de la fenêtre, touches « Fin » et « Page suivante », geste du doigt :
// `window.scrollY` ne bouge jamais et le contenu de la fenêtre défile quand il dépasse ; la tête et le pied du panneau
// restent dans l'écran ; la page ne se décale pas quand la barre de défilement disparaît ; la fermeture rend le défilement
// de la page, à la position exacte. Le guide `#tour` n'est pas une fenêtre : il ne bloque pas la page.
// Usage : node tests/fenetres-fixes.js piliqi-demo.html
const { chromium } = require('playwright');
const CAPTURES = process.env.CAPTURES_FENETRES_FIXES || '';
(async () => {
  const navigateur = await chromium.launch({ ignoreDefaultArgs: ['--hide-scrollbars'] });
  const erreurs = [], reussis = [];
  const expect = (cond, msg) => { if (cond) reussis.push(msg); else erreurs.push('ÉCHEC : ' + msg); };
  const EQUIPE = { v: 'm', g: 'LYO', t: 'equipe' };

  for (const largeur of [1280, 390]) {
    for (const schema of ['light', 'dark']) {
      const etiquette = largeur + ' px, ' + (schema === 'light' ? 'clair' : 'sombre') + ' : ';
      const contexte = await navigateur.newContext({ viewport: { width: largeur, height: 700 }, colorScheme: schema, hasTouch: largeur < 600 });
      const page = await contexte.newPage();
      page.on('pageerror', e => erreurs.push(etiquette + 'pageerror : ' + e.message));
      page.on('console', m => { if (m.type() === 'error') erreurs.push(etiquette + 'console : ' + m.text()); });
      await page.goto('file://' + process.argv[2] + '?test=1');
      await page.evaluate(() => Demonstration.prete());
      const attendre = () => page.waitForFunction(() => !document.body.hasAttribute('data-occupe'), null, { timeout: 8000 });
      const afficher = async () => {
        await page.evaluate(async route => { await Pont.regarder('cferrand'); S.route.cferrand = route; S.tourOpen = false; closeModal(); render(); }, EQUIPE);
        await attendre();
      };
      const clic = async sel => { const el = await page.$(sel); if (!el) throw new Error('absent : ' + sel); await el.click(); await attendre(); await page.waitForTimeout(80); };
      const etat = () => page.evaluate(() => {
        const r = s => { const e = document.querySelector(s); if (!e) return null; const b = e.getBoundingClientRect(); return { haut: b.top, bas: b.bottom, gauche: b.left, droite: b.right }; };
        const centre = document.querySelector('#modal .voile--centre, #modal .ov');
        return {
          y: window.scrollY, largeurUtile: document.documentElement.clientWidth, hauteurUtile: window.innerHeight,
          debordementHtml: getComputedStyle(document.documentElement).overflowY,
          tete: r('.panneau-lateral__tete'), pied: r('.panneau-lateral__pied'), panneau: r('.panneau-lateral'), voile: r('.voile'),
          corps: (() => { const c = document.querySelector('.panneau-lateral__corps'); return c ? { haut: c.scrollTop, hauteur: c.scrollHeight, visible: c.clientHeight } : null; })(),
          centre: centre ? { haut: centre.scrollTop, hauteur: centre.scrollHeight, visible: centre.clientHeight } : null,
          page: r('#app .shell') || r('#app'),
        };
      });
      /** Descend la page jusqu'à l'élément qui ouvrira la fenêtre (le clic ne la déplace plus) et note sa position. */
      const descendre = async sel => {
        await page.evaluate(s => { const el = document.querySelector(s); const b = el.getBoundingClientRect(); window.scrollTo(0, Math.max(1, window.scrollY + b.top - 200)); }, sel);
        await page.waitForTimeout(80);
        const y = await page.evaluate(() => window.scrollY);
        expect(y > 0, etiquette + 'la page est descendue avant l’ouverture (' + y + ')');
        return y;
      };
      const molette = async (x, y, fois = 6, pas = 700) => {
        await page.mouse.move(x, y);
        for (let i = 0; i < fois; i++) { await page.mouse.wheel(0, pas); await page.waitForTimeout(40); }
        await page.waitForTimeout(120);
      };
      /** Les gestes qui ne doivent jamais faire défiler la page derrière une fenêtre ouverte. */
      const gestesSurLaPage = async (nom, y0) => {
        await page.evaluate(() => { if (document.activeElement && document.activeElement.blur) document.activeElement.blur(); });
        await page.keyboard.press('End');
        await page.keyboard.press('PageDown');
        await page.keyboard.press('Space');
        await page.waitForTimeout(150);
        expect((await etat()).y === y0, etiquette + nom + ' : Fin, Page suivante et Espace ne font pas défiler la page (' + (await etat()).y + ' / ' + y0 + ')');
      };
      /** Un geste du doigt sur l'élément `sel` (téléphone seulement) : la page ne bouge pas. */
      const doigt = async (sel, y0, nom) => {
        if (largeur >= 600) return;
        const client = await contexte.newCDPSession(page);
        const centre = await page.evaluate(s => { const b = document.querySelector(s).getBoundingClientRect(); return { x: b.left + b.width / 2, y: Math.min(b.bottom, window.innerHeight) - 60 }; }, sel);
        await client.send('Input.synthesizeScrollGesture', { x: centre.x, y: centre.y, yDistance: -500, gestureSourceType: 'touch', speed: 1200 });
        await page.waitForTimeout(250);
        expect((await etat()).y === y0, etiquette + nom + ' : le doigt ne fait pas défiler la page (' + (await etat()).y + ' / ' + y0 + ')');
        await client.detach();
      };
      const sansDecalage = async (avant, nom) => {
        const pendant = await etat();
        expect(pendant.largeurUtile === avant.largeurUtile, etiquette + nom + ' : la largeur utile ne change pas à l’ouverture (' + avant.largeurUtile + ' / ' + pendant.largeurUtile + ')');
        expect(Math.abs(pendant.page.gauche - avant.page.gauche) < 0.5 && Math.abs(pendant.page.droite - avant.page.droite) < 0.5, etiquette + nom + ' : la page ne se décale pas d’un côté à l’autre');
      };
      const fermeture = async (nom, y0, avant) => {
        const apres = await etat();
        expect(apres.y === y0, etiquette + nom + ' : à la fermeture, la page reprend sa position exacte (' + apres.y + ' / ' + y0 + ')');
        expect(apres.debordementHtml !== 'hidden', etiquette + nom + ' : la page défile de nouveau (overflow ' + apres.debordementHtml + ')');
        expect(apres.largeurUtile === avant.largeurUtile && Math.abs(apres.page.gauche - avant.page.gauche) < 0.5, etiquette + nom + ' : la page ne se décale pas à la fermeture');
        await page.mouse.move(Math.round(largeur / 2), 300);
        await page.mouse.wheel(0, 120);
        await page.waitForTimeout(250);
        expect((await etat()).y !== y0 || (await page.evaluate(() => document.documentElement.scrollHeight - innerHeight)) <= y0, etiquette + nom + ' : la molette fait de nouveau défiler la page');
      };

      await (async () => { try {
        /* 1. le panneau latéral */
        await afficher();
        const y0 = await descendre('.carte-membre[aria-label="D. Roux"] [data-a="m1droits"]');
        const avant = await etat();
        await clic('.carte-membre[aria-label="D. Roux"] [data-a="m1droits"]');
        expect(await page.evaluate(() => !!document.querySelector('#modal .voile--droite .panneau-lateral')), etiquette + 'le panneau « Rôle et autorisations » est ouvert');
        let e = await etat();
        expect(e.y === y0, etiquette + 'panneau : l’ouverture ne déplace pas la page (' + e.y + ' / ' + y0 + ')');
        expect(e.debordementHtml === 'hidden', etiquette + 'panneau : la page derrière est bloquée (overflow ' + e.debordementHtml + ')');
        expect(e.voile.haut === 0 && e.voile.bas === e.hauteurUtile, etiquette + 'panneau : le voile couvre l’écran, du haut au bas (' + Math.round(e.voile.haut) + ' à ' + Math.round(e.voile.bas) + ')');
        expect(e.panneau.haut === 0 && Math.round(e.panneau.bas) === e.hauteurUtile, etiquette + 'panneau : il occupe toute la hauteur de l’écran (' + Math.round(e.panneau.haut) + ' à ' + Math.round(e.panneau.bas) + ')');
        if (largeur < 600) expect(Math.abs(e.panneau.gauche) < 0.5 && Math.abs(e.panneau.droite - e.largeurUtile) < 0.5, etiquette + 'panneau : il prend toute la largeur');
        await sansDecalage(avant, 'panneau');
        expect(e.corps.hauteur > e.corps.visible + 200, etiquette + 'panneau : le corps déborde et défile (' + e.corps.hauteur + ' pour ' + e.corps.visible + ')');
        const centreCorps = await page.evaluate(() => { const b = document.querySelector('.panneau-lateral__corps').getBoundingClientRect(); return [b.left + b.width / 2, b.top + b.height / 2]; });
        await molette(centreCorps[0], centreCorps[1], 3);
        e = await etat();
        expect(e.y === y0, etiquette + 'panneau : la molette sur le corps ne fait pas défiler la page (' + e.y + ' / ' + y0 + ')');
        expect(e.corps.haut > 0, etiquette + 'panneau : le corps défile (' + Math.round(e.corps.haut) + ')');
        await molette(centreCorps[0], centreCorps[1], 14);
        e = await etat();
        expect(e.y === y0, etiquette + 'panneau : jusqu’en bas et au-delà, la page ne bouge toujours pas (' + e.y + ' / ' + y0 + ')');
        expect(Math.abs(e.corps.haut + e.corps.visible - e.corps.hauteur) < 2, etiquette + 'panneau : le corps est défilé jusqu’en bas (' + Math.round(e.corps.haut) + ' + ' + e.corps.visible + ' / ' + e.corps.hauteur + ')');
        expect(e.tete.haut >= 0 && e.tete.bas <= e.hauteurUtile, etiquette + 'panneau : la tête reste dans l’écran (' + Math.round(e.tete.haut) + ' à ' + Math.round(e.tete.bas) + ')');
        expect(e.pied.haut >= 0 && e.pied.bas <= e.hauteurUtile + 0.5, etiquette + 'panneau : le pied reste dans l’écran (' + Math.round(e.pied.haut) + ' à ' + Math.round(e.pied.bas) + ')');
        expect(await page.evaluate(() => { const b = document.querySelector('#modal [data-a="m1fermerpanneau"].bouton, #modal .panneau-lateral__pied [data-a="m1fermerpanneau"]').getBoundingClientRect(); return b.top >= 0 && b.bottom <= innerHeight; }), etiquette + 'panneau : « Annuler » est visible tout en bas du défilement');
        if (CAPTURES && schema === 'light') await page.screenshot({ path: CAPTURES + '/panneau-defile-' + largeur + '.png' });
        if (largeur >= 600) {
          await molette(100, 400, 6);
          expect((await etat()).y === y0, etiquette + 'panneau : la molette sur le voile, hors du panneau, ne fait pas défiler la page');
        }
        await gestesSurLaPage('panneau', y0);
        await doigt('.panneau-lateral__corps', y0, 'panneau');
        await clic('#modal .panneau-lateral__pied [data-a="m1fermerpanneau"]');
        expect(!(await page.evaluate(() => !!document.querySelector('#modal .voile'))), etiquette + 'panneau : « Annuler » le ferme');
        await fermeture('panneau', y0, avant);

        /* 2. la fenêtre centrée « Nommer responsable » */
        await afficher();
        const y1 = await descendre('.carte-membre[aria-label="D. Roux"] .menu-gestes__bouton');
        const avant1 = await etat();
        await clic('.carte-membre[aria-label="D. Roux"] .menu-gestes__bouton');
        await clic('.carte-membre[aria-label="D. Roux"] [data-a="m1nommer"]');
        expect(await page.evaluate(() => !!document.querySelector('#modal .voile--centre .fenetre')), etiquette + 'la fenêtre « Nommer responsable » est ouverte');
        e = await etat();
        expect(e.y === y1 && e.debordementHtml === 'hidden', etiquette + 'fenêtre centrée : la page ne bouge pas et est bloquée (' + e.y + ' / ' + y1 + ', overflow ' + e.debordementHtml + ')');
        expect(e.voile.haut === 0 && e.voile.bas === e.hauteurUtile, etiquette + 'fenêtre centrée : le voile couvre l’écran');
        await sansDecalage(avant1, 'fenêtre centrée');
        await molette(Math.round(largeur / 2), 300, 8);
        expect((await etat()).y === y1, etiquette + 'fenêtre centrée : la molette sur la fenêtre ne fait pas défiler la page');
        await molette(12, 650, 8);
        expect((await etat()).y === y1, etiquette + 'fenêtre centrée : la molette sur le voile ne fait pas défiler la page');
        await gestesSurLaPage('fenêtre centrée', y1);
        await doigt('#modal .voile--centre', y1, 'fenêtre centrée');
        await clic('#modal .fenetre__pied [data-a="m1fermerfenetre"]');
        expect(!(await page.evaluate(() => !!document.querySelector('#modal .voile'))), etiquette + 'fenêtre centrée : « Annuler » la ferme');
        await fermeture('fenêtre centrée', y1, avant1);

        /* 3. la fenêtre du retrait d'une activité, plus haute que l'écran */
        const lyo = await page.evaluate(() => Lire.ici('etablissements').find(x => x.code === 'LYO').uuid);
        await page.evaluate(async fiche => { await Pont.regarder('cferrand'); S.route.cferrand = fiche; S.tourOpen = false; closeModal(); render(); }, { v: 'soc', t: 'etabs', x: lyo });
        await attendre();
        await clic('label.tuile-activite:has(input[value="revente_articles"])');
        const y2b = await descendre('#f-m1activites button[type=submit]');
        const avant2 = await etat();
        await clic('#f-m1activites button[type=submit]');
        expect(await page.evaluate(() => !!document.querySelector('#modal .voile--centre .fenetre--retrait')), etiquette + 'la fenêtre de retrait d’une activité est ouverte');
        e = await etat();
        expect(e.y === y2b && e.debordementHtml === 'hidden', etiquette + 'retrait : la page ne bouge pas et est bloquée (' + e.y + ' / ' + y2b + ')');
        expect(e.centre.hauteur > e.centre.visible, etiquette + 'retrait : la fenêtre est plus haute que l’écran, le voile défile en lui-même (' + e.centre.hauteur + ' pour ' + e.centre.visible + ')');
        await molette(Math.round(largeur / 2), 350, 14);
        e = await etat();
        expect(e.y === y2b, etiquette + 'retrait : jusqu’en bas et au-delà, la page ne bouge pas (' + e.y + ' / ' + y2b + ')');
        expect(e.centre.haut > 0 && Math.abs(e.centre.haut + e.centre.visible - e.centre.hauteur) < 2, etiquette + 'retrait : le voile défile jusqu’au bas de la fenêtre (' + Math.round(e.centre.haut) + ')');
        expect(await page.evaluate(() => { const b = document.querySelector('#modal [data-a="m1activitesok"]').getBoundingClientRect(); return b.bottom <= innerHeight && b.top >= 0; }), etiquette + 'retrait : le bouton de confirmation est atteignable au bas du défilement');
        await gestesSurLaPage('retrait', y2b);
        await clic('#modal .fenetre__pied [data-a="m1fermerfenetre"]');
        e = await etat();
        expect(e.y === y2b && e.debordementHtml !== 'hidden', etiquette + 'retrait : à la fermeture, la page reprend sa position exacte (' + e.y + ' / ' + y2b + ')');
        expect(Math.abs((await etat()).page.gauche - avant2.page.gauche) < 0.5, etiquette + 'retrait : la page ne se décale pas à la fermeture');

        /* 4. une fenêtre .ov ouverte par openModal */
        await afficher();
        await page.evaluate(() => window.scrollTo(0, 260));
        const y3 = await descendre('.carte-membre');
        const avant3 = await etat();
        await page.evaluate(() => openModal('Fenêtre d’essai', Array.from({ length: 40 }, (_, i) => `<p>Ligne ${i + 1} de la fenêtre d’essai, assez longue pour que la fenêtre dépasse l’écran.</p>`).join(''), '<button class="btn" data-a="mclose" id="fin-essai">Fermer</button>'));
        e = await etat();
        expect(await page.evaluate(() => !!document.querySelector('#modal .ov .mod')), etiquette + 'la fenêtre .ov d’openModal est ouverte');
        expect(e.y === y3 && e.debordementHtml === 'hidden', etiquette + 'openModal : la page ne bouge pas et est bloquée (' + e.y + ' / ' + y3 + ')');
        await sansDecalage(avant3, 'openModal');
        expect(e.centre.hauteur > e.centre.visible, etiquette + 'openModal : la fenêtre dépasse l’écran et défile en elle-même');
        await molette(Math.round(largeur / 2), 350, 20);
        e = await etat();
        expect(e.y === y3, etiquette + 'openModal : jusqu’en bas et au-delà, la page ne bouge pas (' + e.y + ' / ' + y3 + ')');
        expect(e.centre.haut > 0 && Math.abs(e.centre.haut + e.centre.visible - e.centre.hauteur) < 2, etiquette + 'openModal : la fenêtre défile jusqu’en bas (' + Math.round(e.centre.haut) + ')');
        expect(await page.evaluate(() => getComputedStyle(document.querySelector('#modal .ov')).overscrollBehaviorY === 'contain'), etiquette + 'openModal : le défilement ne passe pas à la page (overscroll-behavior: contain)');
        await gestesSurLaPage('openModal', y3);
        await doigt('#modal .ov', y3, 'openModal');
        await clic('#fin-essai');
        await fermeture('openModal', y3, avant3);

        /* 5. le guide n'est pas une fenêtre */
        await afficher();
        await page.evaluate(() => { S.tourOpen = true; render(); });
        await attendre();
        e = await etat();
        expect(e.debordementHtml !== 'hidden', etiquette + 'le guide #tour ouvert ne bloque pas la page (overflow ' + e.debordementHtml + ')');
        await page.evaluate(() => { S.tourOpen = false; render(); });
      } catch (err) { erreurs.push(etiquette + err.message); } })();
      await contexte.close();
    }
  }

  console.log(reussis.join('\n'));
  console.log(erreurs.length ? 'ERREURS\n' + erreurs.join('\n') : 'aucune erreur');
  await navigateur.close();
  process.exit(erreurs.length ? 1 : 0);
})();
