// Les choix en lignes des trois fenêtres qui emploient `choix-motif` (section 32 de app-m1.css) : « Fermer l'établissement »
// (le motif), « Redonner l'accès » (la personne est présente ou absente) et « Créer un administrateur » (l'accès, puis les
// établissements d'une sélection). À 1 280 et à 390 px, en clair et en sombre, pour chaque option :
//  - le rond ou la case et son libellé sont sur la même ligne (leurs boîtes se chevauchent en hauteur, le rond à gauche) ;
//  - le rond ou la case mesure entre 14 et 24 px ;
//  - l'option fait moins de 64 px de haut ;
//  - un clic sur le libellé choisit l'option (coche la case) ;
//  - les flèches du clavier passent d'un rond à l'autre (ronds seulement) ;
//  - rien ne déborde de la fenêtre ; l'option choisie prend la couleur d'accent ; le focus clavier se voit.
// Le style général des champs ne s'applique plus aux ronds ni aux cases : un rond ou une case de la page, hors de ces
// fenêtres, garde sa taille native. Usage : node tests/choix-en-lignes.js piliqi-demo.html
const { ouvrir } = require('./m1-outils');
(async () => {
  const fichier = process.argv[2];
  const erreurs = [], reussis = [];
  for (const [largeur, schema] of [[1280, 'light'], [1280, 'dark'], [390, 'light'], [390, 'dark']]) {
    const t = await ouvrir(fichier, largeur, schema);
    const { page } = t;
    const e = largeur + ' px, ' + (schema === 'light' ? 'clair' : 'sombre') + ' : ';
    /** Les mesures de chaque option visible du groupe `sel` de la fenêtre ouverte. */
    const options = sel => page.evaluate(s => [...document.querySelectorAll('#modal ' + s + ' .choix-motif__option, #modal ' + s + '.choix-motif__option')]
      .filter(o => o.offsetParent !== null).map(o => {
        const i = o.querySelector('input'), texte = o.querySelector(':scope > span'), r = x => { const b = x.getBoundingClientRect(); return { h: b.height, l: b.width, haut: b.top, bas: b.bottom, gauche: b.left, droite: b.right }; };
        return { type: i.type, nom: i.name, valeur: i.value, option: r(o), rond: r(i), texte: r(texte), etiquette: o.tagName };
      }), sel);
    const verifier = async (fenetre, sel) => {
      const liste = await options(sel);
      t.expect(liste.length >= 2, e + fenetre + ' : au moins deux options visibles (' + liste.length + ')');
      for (const [n, o] of liste.entries()) {
        const p = e + fenetre + ', option ' + (n + 1) + ' (' + o.type + ') : ';
        t.expect(o.rond.haut < o.texte.bas - 0.5 && o.texte.haut < o.rond.bas - 0.5 && o.rond.droite <= o.texte.gauche + 0.5, p + (o.type === 'radio' ? 'le rond' : 'la case') + ' et son libellé sont sur la même ligne');
        t.expect(o.rond.l >= 14 && o.rond.l <= 24 && o.rond.h >= 14 && o.rond.h <= 24, p + 'taille entre 14 et 24 px (' + Math.round(o.rond.l) + ' × ' + Math.round(o.rond.h) + ')');
        t.expect(o.option.h < 64, p + 'moins de 64 px de haut (' + Math.round(o.option.h) + ')');
        t.expect(o.etiquette === 'LABEL', p + 'l’option est une étiquette');
      }
      const debord = await page.evaluate(() => { const f = document.querySelector('#modal .fenetre'); return [f.scrollWidth, f.clientWidth, document.documentElement.scrollWidth, document.documentElement.clientWidth]; });
      t.expect(debord[0] <= debord[1] && debord[2] <= debord[3], e + fenetre + ' : rien ne déborde (' + debord + ')');
      return liste;
    };
    /** Un clic sur le libellé de la `n`-ième option (au milieu du texte) la choisit ; renvoie son état. */
    const cliquerLeLibelle = async (sel, n) => {
      const pos = await page.evaluate(([s, k]) => { const o = [...document.querySelectorAll('#modal ' + s + ' .choix-motif__option, #modal ' + s + '.choix-motif__option')].filter(x => x.offsetParent !== null)[k]; const b = o.querySelector(':scope > span').getBoundingClientRect(); return [b.left + Math.min(b.width / 2, 40), b.top + b.height / 2]; }, [sel, n]);
      await page.mouse.click(pos[0], pos[1]); await t.attendre(); await page.waitForTimeout(80);
      return page.evaluate(([s, k]) => [...document.querySelectorAll('#modal ' + s + ' .choix-motif__option, #modal ' + s + '.choix-motif__option')].filter(x => x.offsetParent !== null).map(x => x.querySelector('input').checked), [sel, n]);
    };
    /** Les flèches : d'un rond au suivant, puis retour. */
    const flechesDesRonds = async (fenetre, sel) => {
      const noms = () => page.evaluate(s => [...document.querySelectorAll('#modal ' + s + ' input[type=radio]')].map(i => i.checked), sel);
      const avant = await noms();
      t.expect(avant.filter(Boolean).length === 1, e + fenetre + ' : un seul rond choisi au départ (' + avant + ')');
      const choisi = avant.indexOf(true), suivant = (choisi + 1) % avant.length;
      await page.focus('#modal ' + sel + ' input[type=radio]:checked');
      await page.keyboard.press('ArrowDown'); await t.attendre();
      const apres = await noms();
      t.expect(apres[suivant] === true && apres.filter(Boolean).length === 1, e + fenetre + ' : la flèche du bas passe au rond suivant (' + apres + ')');
      const accent = await page.evaluate(sel => { const coche = document.querySelector('#modal ' + sel + ' input[type=radio]:checked').closest('.choix-motif__option'), autre = document.querySelector('#modal ' + sel + ' input[type=radio]:not(:checked)').closest('.choix-motif__option'); return [getComputedStyle(coche).backgroundColor, getComputedStyle(autre).backgroundColor, getComputedStyle(coche).boxShadow, getComputedStyle(autre).boxShadow]; }, sel);
      t.expect(accent[0] !== accent[1] && accent[2] !== accent[3] && /inset/.test(accent[2]), e + fenetre + ' : l’option choisie a le fond et le trait d’accent (' + accent + ')');
      const focus = await page.evaluate(s => { const o = document.querySelector('#modal ' + s + ' input[type=radio]:checked').closest('.choix-motif__option'), c = getComputedStyle(o); return [c.outlineStyle, c.outlineWidth, document.activeElement.type]; }, sel);
      t.expect(focus[0] === 'solid' && parseFloat(focus[1]) >= 2 && focus[2] === 'radio', e + fenetre + ' : le focus clavier se voit (' + focus + ')');
      await page.keyboard.press('ArrowUp'); await t.attendre();
      t.expect((await noms()).join() === avant.join(), e + fenetre + ' : la flèche du haut revient au rond de départ');
    };
    const legende = fenetre => page.evaluate(() => { const l = document.querySelector('#modal .choix-motif > legend'); const c = getComputedStyle(l.parentElement); return [c.borderTopWidth, c.paddingTop, getComputedStyle(l).fontWeight]; });

    await t.step(e + 'fermer l’établissement', async () => {
      await t.aller('cferrand', { v: 'soc', t: 'etabs' });
      await t.clic('.carte-etab .menu-gestes__bouton'); await t.clic('[data-a="m1fermer"]');
      const l = await verifier('fermer', '');
      t.expect(JSON.stringify(l.map(o => o.valeur)) === JSON.stringify(['temporaire', 'cessation']), e + 'fermer : deux ronds, temporaire et cessation');
      const lg = await legende();
      t.expect(lg[0] === '0px' && lg[1] === '0px', e + 'fermer : la légende « Motif » n’a pas le cadre du fieldset (' + lg + ')');
      t.expect((await cliquerLeLibelle('', 1)).join() === 'false,true', e + 'fermer : un clic sur « Cessation d’activité » la choisit');
      t.expect((await cliquerLeLibelle('', 0)).join() === 'true,false', e + 'fermer : un clic sur « Fermeture temporaire » la choisit');
      await flechesDesRonds('fermer', '');
      await t.clic('#modal [data-a="m1fermerfenetre"]');
    });

    await t.step(e + 'redonner l’accès', async () => {
      await t.aller('cferrand', { v: 'm', g: 'LYO', t: 'equipe' });
      const carte = '.carte-membre[aria-label="A. Vidal"]';
      await t.clic(carte + ' .menu-gestes__bouton'); await t.clic(carte + ' [data-a="m1acces"]');
      const l = await verifier('redonner l’accès', '');
      t.expect(JSON.stringify(l.map(o => o.valeur)) === JSON.stringify(['1', '0']), e + 'redonner l’accès : deux ronds, présente et absente');
      t.expect((await cliquerLeLibelle('', 1)).join() === 'false,true', e + 'redonner l’accès : un clic sur « Absente » la choisit');
      t.expect(await page.evaluate(() => document.getElementById('bloc-nouveau-mdp').hidden), e + 'redonner l’accès : « Absente » cache le nouveau mot de passe');
      t.expect((await cliquerLeLibelle('', 0)).join() === 'true,false', e + 'redonner l’accès : un clic sur « Présente » la choisit');
      await flechesDesRonds('redonner l’accès', '');
      await t.clic('#modal [data-a="m1fermerfenetre"]');
    });

    await t.step(e + 'créer un administrateur', async () => {
      await t.aller('cferrand', { v: 'soc', t: 'roles' });
      await t.clic('[data-a="m1adminnew"]');
      const l = await verifier('administrateur, accès', '.choix-motif');
      t.expect(JSON.stringify(l.map(o => o.valeur)) === JSON.stringify(['tous', 'selection']), e + 'administrateur : deux ronds, tous et sélection');
      t.expect(await page.evaluate(() => document.getElementById('bloc-selection').hidden), e + 'administrateur : les établissements sont cachés tant que « Tous » est choisi');
      t.expect((await cliquerLeLibelle('.choix-motif', 1)).join() === 'false,true', e + 'administrateur : un clic sur « Une sélection d’établissements » la choisit');
      t.expect(await page.evaluate(() => !document.getElementById('bloc-selection').hidden), e + 'administrateur : la sélection montre les établissements');
      const cases = await verifier('administrateur, établissements', '#bloc-selection');
      t.expect(cases.length === 5 && cases.every(o => o.type === 'checkbox'), e + 'administrateur : cinq cases, une par établissement (' + cases.length + ')');
      for (let n = 0; n < 2; n++) {
        const etat = await cliquerLeLibelle('#bloc-selection', n);
        t.expect(etat[n] === true, e + 'administrateur : un clic sur le libellé de l’établissement ' + (n + 1) + ' coche sa case');
      }
      const coche = await page.evaluate(() => { const o = document.querySelector('#modal #bloc-selection input:checked').closest('.choix-motif__option'), c = getComputedStyle(o); return c.boxShadow; });
      t.expect(/inset/.test(coche), e + 'administrateur : l’établissement coché prend le trait d’accent');
      await page.focus('#modal input[name="acces"][value="selection"]');
      await page.keyboard.press('ArrowUp'); await t.attendre();
      t.expect(await page.evaluate(() => document.querySelector('#modal input[name="acces"][value="tous"]').checked && document.getElementById('bloc-selection').hidden), e + 'administrateur : la flèche du haut revient à « Tous » et cache les établissements');
      await page.keyboard.press('ArrowDown'); await t.attendre();
      t.expect(await page.evaluate(() => document.querySelector('#modal input[name="acces"][value="selection"]').checked), e + 'administrateur : la flèche du bas repasse à « Une sélection »');
      await t.clic('#modal [data-a="m1fermerfenetre"]');
    });

    await t.step(e + 'ronds et cases de la page', async () => {
      // le style général des champs ne s'applique pas aux ronds ni aux cases : un rond de la page garde sa taille
      await t.aller('cferrand', { v: 'm', g: 'LYO', t: 'equipe' });
      await page.evaluate(() => { const r = document.createElement('input'); r.type = 'radio'; r.id = 'rond-essai'; const c = document.createElement('input'); c.type = 'checkbox'; c.id = 'case-essai'; document.querySelector('main').append(r, c); });
      const mesures = await page.evaluate(() => ['rond-essai', 'case-essai'].map(i => { const b = document.getElementById(i).getBoundingClientRect(); return [Math.round(b.width), Math.round(b.height)]; }));
      t.expect(mesures.every(([w, h]) => w >= 10 && w <= 24 && h >= 10 && h <= 24), e + 'un rond et une case de la page gardent leur taille (' + JSON.stringify(mesures) + ')');
      await page.evaluate(() => { document.getElementById('rond-essai').remove(); document.getElementById('case-essai').remove(); });
    });
    erreurs.push(...t.erreurs); reussis.push(...t.reussis);
    await t.fermer();
  }
  console.log(reussis.join('\n'));
  console.log(erreurs.length ? 'ERREURS\n' + erreurs.join('\n') : 'aucune erreur');
  process.exit(erreurs.length ? 1 : 0);
})();
