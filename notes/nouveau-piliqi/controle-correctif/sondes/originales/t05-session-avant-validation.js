/* N2, suite · La session s'écrit dans la transaction, avant sa validation, et se remet quand la validation échoue
   (IndexedDB plein : la transaction avorte après la préparation). Faux IndexedDB des tests (faux-navigateur.js). */
'use strict';
const path = require('node:path');
const { ouvrirUnePage, montrer, verifier, bilan, simple, racine } = require('./commun.js');
const { fauxIndexedDB } = require(path.join(racine, 'tests/base/faux-navigateur.js'));
const CLE = 'piliqi-session';
(async () => {
  /* a · connexion sur IndexedDB plein : refus, session d'avant remise, base inchangée ; ce que lit Session.courante()
     pendant l'écriture */
  {
    const disque = fauxIndexedDB();
    const p = await ouvrirUnePage({ session: 'P@societe', indexedDB: disque.indexedDB, IDBKeyRange: disque.IDBKeyRange });
    const avant = p.stockage.getItem(CLE);
    const photo = p.photo();
    disque.regler({ quota: 0 });
    const vues = [];
    let fini = false;
    const promesse = p.page.serveur('connexion.demonstration', { compte: p.uuids.vendA2 }).then((r) => { fini = true; return r; });
    while (!fini) {
      vues.push(simple(p.page.Session.courante()).compte);
      await new Promise((r) => setImmediate(r));
    }
    const reponse = simple(await promesse);
    const pendant = [...new Set(vues)];
    montrer('a · réponse', reponse);
    montrer('a · comptes lus par Session.courante() pendant l\'écriture (par uuid)', pendant.map((u) => (u === p.uuids.pA ? 'pA' : u === p.uuids.vendA2 ? 'vendA2' : u)));
    verifier('a · refus, session d\'avant remise, base inchangée', !reponse.ok && p.stockage.getItem(CLE) === avant && p.photo() === photo);
    verifier('a · pendant l\'écriture, la session de l\'onglet reste celle d\'avant (aucune lecture sous une session non validée)', pendant.every((u) => u === p.uuids.pA), pendant);
  }
  /* b · déconnexion sur IndexedDB plein : la session d'avant revient */
  {
    const disque = fauxIndexedDB();
    const p = await ouvrirUnePage({ session: 'R@A1', indexedDB: disque.indexedDB, IDBKeyRange: disque.IDBKeyRange });
    const avant = p.stockage.getItem(CLE);
    const photo = p.photo();
    disque.regler({ quota: 0 });
    const r = await p.appeler('deconnexion', {});
    montrer('b · déconnexion, IndexedDB plein', r.ok ? { ok: true } : r.refus);
    verifier('b · la session d\'avant revient si la déconnexion écrit et échoue (ou la déconnexion n\'écrit rien et réussit)',
      (r.ok && p.stockage.getItem(CLE) === null) || (!r.ok && p.stockage.getItem(CLE) === avant && p.photo() === photo));
  }
  /* c · stockage qui laisse écrire la nouvelle session puis refuse toute écriture (remise impossible) */
  {
    const disque = fauxIndexedDB();
    const valeurs = new Map();
    let ecritures = 0;
    const stockage = {
      getItem: (c) => (valeurs.has(c) ? valeurs.get(c) : null),
      setItem: (c, v) => { ecritures += 1; if (ecritures > 2) { throw new Error('QuotaExceededError'); } valeurs.set(c, v); },
      removeItem: (c) => { if (ecritures > 2) { throw new Error('SecurityError'); } valeurs.delete(c); },
    };
    const p = await ouvrirUnePage({ session: 'P@societe', indexedDB: disque.indexedDB, IDBKeyRange: disque.IDBKeyRange, stockage });
    const avant = stockage.getItem(CLE);
    const photo = p.photo();
    disque.regler({ quota: 0 });
    const r = await p.appeler('connexion.demonstration', { compte: p.uuids.vendA2 });
    const apres = stockage.getItem(CLE);
    const qui = apres === null ? null : (JSON.parse(apres).user_id === p.ids.vendA2 ? 'vendA2' : JSON.parse(apres).user_id === p.ids.pA ? 'pA' : '?');
    montrer('c · réponse, session laissée dans l\'onglet', [r.ok ? 'ok' : r.refus.cle_message, qui, simple(p.page.Session.courante()).compte === p.uuids.vendA2 ? 'Session.courante = vendA2' : 'autre']);
    verifier('c · refus : aucune session d\'un geste annulé ne reste ouverte', r.ok || apres === avant || apres === null, { qui, photoInchangee: p.photo() === photo });
  }
  bilan();
})();
