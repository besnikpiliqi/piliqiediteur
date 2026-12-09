// Une fenêtre ouverte reste fixe à l'écran, et la page derrière ne défile pas (ecrans.md ; section 26 de
// app-m1.css : `.voile` fixé, `html:has(#modal .voile, #modal .ov)` sans défilement, `scrollbar-gutter:stable`).
// À 1 280 px et à 390 px, en clair et en sombre, avec de vraies barres de défilement (la page de test les cache d'habitude) :
//  1. « Rôle et autorisations » de D. Roux, ouvert par C. Ferrand dans l'équipe de Lyon (la grande fenêtre centrée,
//     `.fenetre--grande` dans `.voile--grande`) ;
//  2. la fenêtre centrée « Nommer responsable » de la même équipe (`.voile--centre`, écrite par app-m1.js) ;
//  3. la fenêtre « Décocher … » du retrait d'une activité (`.voile--centre`, plus haute que l'écran) ;
//  4. une fenêtre `.ov` ouverte par `openModal` (haute de plusieurs écrans).
// Pour chacune : la page est descendue avant l'ouverture (`window.scrollY` non nul, noté) ; molette sur la fenêtre
// jusqu'en bas et au-delà, molette sur le voile hors de la fenêtre, touches « Fin » et « Page suivante », geste du doigt :
// `window.scrollY` ne bouge jamais et le contenu de la fenêtre défile quand il dépasse ; la tête et le pied de la grande fenêtre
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
          tete: r('.fenetre--grande .fenetre__tete'), pied: r('.fenetre--grande .fenetre__pied'), panneau: r('.fenetre--grande'), voile: r('.voile'),
          corps: (() => { const c = document.querySelector('.fenetre--grande .fenetre__corps'); return c ? { haut: c.scrollTop, hauteur: c.scrollHeight, visible: c.clientHeight } : null; })(),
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
        /* 1. la grande fenêtre « Rôle et autorisations » */
        await afficher();
        const y0 = await descendre('.carte-membre[aria-label="D. Roux"] [data-a="m1droits"]');
        const avant = await etat();
        await clic('.carte-membre[aria-label="D. Roux"] [data-a="m1droits"]');
        expect(await page.evaluate(() => !!document.querySelector('#modal .voile--grande .fenetre--grande')), etiquette + 'la fenêtre « Rôle et autorisations » est ouverte');
        let e = await etat();
        expect(e.y === y0, etiquette + 'fenêtre : l’ouverture ne déplace pas la page (' + e.y + ' / ' + y0 + ')');
        expect(e.debordementHtml === 'hidden', etiquette + 'fenêtre : la page derrière est bloquée (overflow ' + e.debordementHtml + ')');
        expect(e.voile.haut === 0 && e.voile.bas === e.hauteurUtile, etiquette + 'fenêtre : le voile couvre l’écran, du haut au bas (' + Math.round(e.voile.haut) + ' à ' + Math.round(e.voile.bas) + ')');
        expect(e.panneau.haut >= 0 && e.panneau.bas <= e.hauteurUtile + 0.5, etiquette + 'fenêtre : elle reste entière dans l’écran (' + Math.round(e.panneau.haut) + ' à ' + Math.round(e.panneau.bas) + ')');
        await sansDecalage(avant, 'fenêtre');
        expect(e.corps.hauteur > e.corps.visible + 200, etiquette + 'fenêtre : le corps déborde et défile (' + e.corps.hauteur + ' pour ' + e.corps.visible + ')');
        const teteAvant = e.tete, piedAvant = e.pied;
        const centreCorps = await page.evaluate(() => { const b = document.querySelector('.fenetre--grande .fenetre__corps').getBoundingClientRect(); return [b.left + b.width / 2, b.top + b.height / 2]; });
        await molette(centreCorps[0], centreCorps[1], 3);
        e = await etat();
        expect(e.y === y0, etiquette + 'fenêtre : la molette sur le corps ne fait pas défiler la page (' + e.y + ' / ' + y0 + ')');
        expect(e.corps.haut > 0, etiquette + 'fenêtre : le corps défile (' + Math.round(e.corps.haut) + ')');
        await molette(centreCorps[0], centreCorps[1], 14);
        e = await etat();
        expect(e.y === y0, etiquette + 'fenêtre : jusqu’en bas et au-delà, la page ne bouge toujours pas (' + e.y + ' / ' + y0 + ')');
        expect(Math.abs(e.corps.haut + e.corps.visible - e.corps.hauteur) < 2, etiquette + 'fenêtre : le corps est défilé jusqu’en bas (' + Math.round(e.corps.haut) + ' + ' + e.corps.visible + ' / ' + e.corps.hauteur + ')');
        expect(e.tete.haut >= 0 && e.tete.bas <= e.hauteurUtile, etiquette + 'fenêtre : la tête reste dans l’écran (' + Math.round(e.tete.haut) + ' à ' + Math.round(e.tete.bas) + ')');
        expect(e.pied.haut >= 0 && e.pied.bas <= e.hauteurUtile + 0.5, etiquette + 'fenêtre : le pied reste dans l’écran (' + Math.round(e.pied.haut) + ' à ' + Math.round(e.pied.bas) + ')');
        expect(Math.abs(e.tete.haut - teteAvant.haut) < 0.5 && Math.abs(e.pied.haut - piedAvant.haut) < 0.5 && Math.abs(e.pied.bas - piedAvant.bas) < 0.5, etiquette + 'fenêtre : après le défilement du corps, la tête et le pied sont à la même place');
        expect(await page.evaluate(() => { const b = document.querySelector('#modal .fenetre--grande .fenetre__pied [data-a="m1fermerfenetre"]').getBoundingClientRect(); return b.top >= 0 && b.bottom <= innerHeight; }), etiquette + 'fenêtre : « Annuler » est visible et atteignable après le défilement');
        if (CAPTURES && schema === 'light') await page.screenshot({ path: CAPTURES + '/fenetre-defilee-' + largeur + '.png' });
        if (largeur >= 600) {
          await molette(60, 400, 6);
          expect((await etat()).y === y0, etiquette + 'fenêtre : la molette sur le voile, hors de la fenêtre, ne fait pas défiler la page');
        }
        await gestesSurLaPage('fenêtre', y0);
        await doigt('.fenetre--grande .fenetre__corps', y0, 'fenêtre');
        await clic('#modal .fenetre--grande .fenetre__pied [data-a="m1fermerfenetre"]');
        expect(!(await page.evaluate(() => !!document.querySelector('#modal .voile'))), etiquette + 'fenêtre : « Annuler » la ferme');
        await fermeture('fenêtre', y0, avant);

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

  /* 6. la place de la grande fenêtre « Rôle et autorisations » : au milieu de l'écran sur un ordinateur ou une tablette, tout l'écran
        sur un téléphone ; tête et pied fixes ; aucune barre de défilement horizontale. */
  for (const [largeur, hauteur] of [[1280, 800], [800, 900], [390, 844]]) {
    for (const schema of ['light', 'dark']) {
      const etiquette = largeur + ' × ' + hauteur + ' px, ' + (schema === 'light' ? 'clair' : 'sombre') + ' : place de la fenêtre : ';
      const contexte = await navigateur.newContext({ viewport: { width: largeur, height: hauteur }, colorScheme: schema, hasTouch: largeur < 600 });
      const page = await contexte.newPage();
      page.on('pageerror', e => erreurs.push(etiquette + 'pageerror : ' + e.message));
      try {
        await page.goto('file://' + process.argv[2] + '?test=1');
        await page.evaluate(() => Demonstration.prete());
        const attendre = () => page.waitForFunction(() => !document.body.hasAttribute('data-occupe'), null, { timeout: 8000 });
        const ouvrir = async () => {
          await page.evaluate(async route => { await Pont.regarder('cferrand'); S.route.cferrand = route; S.tourOpen = false; closeModal(); render(); }, EQUIPE);
          await attendre();
          const bouton = await page.$('.carte-membre[aria-label="D. Roux"] [data-a="m1droits"]');
          await bouton.scrollIntoViewIfNeeded();
          await bouton.focus();
          await bouton.click(); await attendre(); await page.waitForTimeout(80);
        };
        const mesure = () => page.evaluate(() => {
          const r = s => { const e = document.querySelector(s); if (!e) return null; const b = e.getBoundingClientRect(); return { haut: b.top, bas: b.bottom, gauche: b.left, droite: b.right, l: b.width, h: b.height }; };
          const f = document.querySelector('#modal .fenetre--grande'), corps = document.querySelector('#modal .fenetre__corps');
          return {
            L: document.documentElement.clientWidth, H: window.innerHeight, y: window.scrollY,
            f: r('#modal .fenetre--grande'), tete: r('#modal .fenetre--grande .fenetre__tete'), pied: r('#modal .fenetre--grande .fenetre__pied'), corps: r('#modal .fenetre__corps'),
            rayon: f ? getComputedStyle(f).borderTopLeftRadius : null, ombre: f ? getComputedStyle(f).boxShadow : null,
            defile: corps ? { haut: corps.scrollTop, hauteur: corps.scrollHeight, visible: corps.clientHeight } : null,
            largeurFenetre: f ? [f.scrollWidth, f.clientWidth] : null, largeurCorps: corps ? [corps.scrollWidth, corps.clientWidth] : null,
            largeurPage: [document.documentElement.scrollWidth, document.documentElement.clientWidth],
          };
        });
        await ouvrir();
        let m = await mesure();
        expect(m.f !== null, etiquette + 'la fenêtre est ouverte');
        const gauche = m.f.gauche, droite = m.L - m.f.droite, haut = m.f.haut, bas = m.H - m.f.bas;
        expect(m.f.haut >= -0.5 && m.f.bas <= m.H + 0.5 && m.f.gauche >= -0.5 && m.f.droite <= m.L + 0.5, etiquette + 'elle reste entière dans l’écran');
        if (largeur >= 641) {
          const voulue = Math.min(960, m.L - 64);
          expect(Math.abs(m.f.l - voulue) <= 1, etiquette + 'sa largeur est ' + voulue + ' px (' + Math.round(m.f.l) + ')');
          expect(Math.abs(gauche - droite) <= 1, etiquette + 'marges gauche et droite égales (' + Math.round(gauche) + ' / ' + Math.round(droite) + ')');
          expect(Math.abs(haut - bas) <= 1, etiquette + 'marges haute et basse égales (' + Math.round(haut) + ' / ' + Math.round(bas) + ')');
          expect(haut >= 31 && bas >= 31, etiquette + 'au moins 32 px de marge en haut et en bas (' + Math.round(haut) + ' / ' + Math.round(bas) + ')');
          expect(gauche >= 31 && droite >= 31, etiquette + 'au moins 32 px de marge à gauche et à droite (' + Math.round(gauche) + ' / ' + Math.round(droite) + ')');
          expect(parseFloat(m.rayon) > 0, etiquette + 'les coins sont arrondis (' + m.rayon + ')');
          expect(m.ombre !== 'none', etiquette + 'elle porte une ombre');
        } else {
          expect(gauche <= 1 && droite <= 1 && haut <= 1 && bas <= 1, etiquette + 'elle prend tout l’écran (marges ' + [gauche, droite, haut, bas].map(Math.round).join(', ') + ')');
          expect(parseFloat(m.rayon) === 0, etiquette + 'sans coins arrondis (' + m.rayon + ')');
        }
        expect(m.tete.haut >= -0.5 && m.pied.bas <= m.H + 0.5 && m.tete.bas <= m.pied.haut + 0.5, etiquette + 'la tête et le pied sont visibles');
        expect(Math.abs(m.tete.haut - m.f.haut) <= 1 && Math.abs(m.pied.bas - m.f.bas) <= 1, etiquette + 'la tête colle au haut et le pied au bas de la fenêtre');
        expect(m.defile.hauteur > m.defile.visible, etiquette + 'le corps dépasse et défile (' + m.defile.hauteur + ' pour ' + m.defile.visible + ')');
        const x = Math.round((m.corps.gauche + m.corps.droite) / 2), y = Math.round((m.corps.haut + m.corps.bas) / 2);
        await page.mouse.move(x, y);
        for (let i = 0; i < 25; i++) { await page.mouse.wheel(0, 800); await page.waitForTimeout(30); }
        await page.waitForTimeout(150);
        const apres = await mesure();
        expect(apres.defile.haut > 0 && Math.abs(apres.defile.haut + apres.defile.visible - apres.defile.hauteur) < 2, etiquette + 'le corps défile jusqu’en bas');
        expect(Math.abs(apres.tete.haut - m.tete.haut) < 0.5 && Math.abs(apres.tete.bas - m.tete.bas) < 0.5, etiquette + 'après le défilement, l’en-tête est à la même place');
        expect(Math.abs(apres.pied.haut - m.pied.haut) < 0.5 && Math.abs(apres.pied.bas - m.pied.bas) < 0.5, etiquette + 'après le défilement, le pied est à la même place');
        expect(Math.abs(apres.f.haut - m.f.haut) < 0.5 && Math.abs(apres.f.bas - m.f.bas) < 0.5 && Math.abs(apres.f.gauche - m.f.gauche) < 0.5, etiquette + 'après le défilement, la fenêtre est à la même place');
        expect(apres.y === m.y, etiquette + 'la page derrière ne défile pas (' + apres.y + ' / ' + m.y + ')');
        expect(apres.largeurFenetre[0] <= apres.largeurFenetre[1] && apres.largeurCorps[0] <= apres.largeurCorps[1], etiquette + 'aucune barre de défilement horizontale dans la fenêtre (' + apres.largeurFenetre + ' ; ' + apres.largeurCorps + ')');
        expect(apres.largeurPage[0] <= apres.largeurPage[1], etiquette + 'aucune barre de défilement horizontale dans la page (' + apres.largeurPage + ')');
        // les trois façons de fermer, au clavier ou au clic
        await page.keyboard.press('Escape'); await attendre();
        expect(!(await page.evaluate(() => !!document.querySelector('#modal .voile'))), etiquette + 'la touche Échap ferme la fenêtre');
        await ouvrir();
        await page.click('#modal .fenetre--grande .bouton-fermer'); await attendre();
        expect(!(await page.evaluate(() => !!document.querySelector('#modal .voile'))), etiquette + 'la croix ferme la fenêtre');
        if (largeur >= 641) {
          await ouvrir();
          await page.mouse.click(10, 10); await attendre();
          expect(!(await page.evaluate(() => !!document.querySelector('#modal .voile'))), etiquette + 'un clic sur le voile, hors de la fenêtre, la ferme');
          await ouvrir();
          const c = await mesure();
          await page.mouse.click(Math.round((c.f.gauche + c.f.droite) / 2), Math.round(c.f.haut + 30)); await page.waitForTimeout(150);
          expect(await page.evaluate(() => !!document.querySelector('#modal .fenetre--grande')), etiquette + 'un clic dans la fenêtre ne la ferme pas');
        }
      } catch (err) { erreurs.push(etiquette + err.message); }
      await contexte.close();
    }
  }

  console.log(reussis.join('\n'));
  console.log(erreurs.length ? 'ERREURS\n' + erreurs.join('\n') : 'aucune erreur');
  await navigateur.close();
  process.exit(erreurs.length ? 1 : 0);
})();
