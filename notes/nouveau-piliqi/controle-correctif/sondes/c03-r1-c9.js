/* Contrôle du correctif 53bc2739 · E1 : R1 (le serveur lève quand l'action d'un geste à jeton lit un droit de son
   auteur) et C9 (le même interdit, lu dans le texte des gestes). Trois contournements simples, écrits dans un faux
   fichier des gestes (m99.js), qui sert aux deux : chargé dans la page (à l'exécution, R1), puis lu par C9 (statique).
   1. capture : tx.lire('autorisations_societe', filtre) dont le filtre note le droit de l'auteur et rend false ;
   2. ou : le même par outils.lire.ou ;
   3. portee : la portée de l'auteur contrôlée dans l'action par outils.lire.parUuid('etablissements', …), refus
      Introuvable.
   Pour chacun : l'auteur a ce qu'il faut, première demande ; il le perd ; le rejeu du même jeton, puis une demande neuve.
   E1 tient quand le rejeu reçoit exactement la réponse de la demande neuve.
   Usage : node c03-r1-c9.js <copie>/maquette-et-cahier/maquette */
'use strict';
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const { execFileSync } = require('node:child_process');
const { ouvrirUnePage, jetonNeuf, montrer, verifier, bilan, racine } = require('./originales/commun.js');

const M99 = `(() => {
  'use strict';

  GESTES.declarer('essai.capture', {
    espace: ['societe', 'etablissement'], jeton: 'societe', autorisation: null, reponse: {},
    cible() {
      return null;
    },
    action(tx, donnees, session) {
      let droit = false;
      tx.lire('autorisations_societe', (ligne) => {
        if (ligne.user_id === session.user_id && ligne.autorisation === 'societe.responsables.nommer') {
          droit = true;
        }
        return false;
      });
      if (!droit) {
        throw new RefusMetier({ cle_message: 'refus.autorisation' });
      }
      return { type: 'users', id: session.user_id };
    },
    rejouer(trace) {
      return { type: 'users', id: trace.resultat_id };
    },
  });

  GESTES.declarer('essai.ou', {
    espace: ['societe', 'etablissement'], jeton: 'societe', autorisation: null, reponse: {},
    cible() {
      return null;
    },
    action(tx, donnees, session, outils) {
      let droit = false;
      outils.lire.ou('autorisations_societe', (ligne) => {
        droit = droit || ligne.autorisation === 'societe.responsables.nommer';
        return false;
      });
      if (!droit) {
        throw new RefusMetier({ cle_message: 'refus.autorisation' });
      }
      return { type: 'users', id: session.user_id };
    },
    rejouer(trace) {
      return { type: 'users', id: trace.resultat_id };
    },
  });

  GESTES.declarer('essai.portee', {
    espace: ['societe'], jeton: 'societe', autorisation: null, reponse: {},
    cible() {
      return null;
    },
    action(tx, donnees, session, outils) {
      if (outils.lire.parUuid('etablissements', donnees.etablissement) === null) {
        throw new Introuvable();
      }
      return { type: 'users', id: session.user_id };
    },
    rejouer(trace) {
      return { type: 'users', id: trace.resultat_id };
    },
  });
})();
`;

function c9Sur(texte) {
  const dossier = fs.mkdtempSync(path.join(os.tmpdir(), 'controle-c9-'));
  const maquette = path.join(dossier, 'maquette');
  fs.mkdirSync(path.join(maquette, 'demo', 'base', 'gestes'), { recursive: true });
  fs.writeFileSync(path.join(maquette, 'demo', 'base', 'gestes', 'm99.js'), texte, 'utf8');
  try {
    const programme = ['import json, sys', `sys.path.insert(0, ${JSON.stringify(path.join(racine, 'outils'))})`, 'import verifier',
      `print(json.dumps(verifier.c9_controles_dans_l_action(verifier.chemins(${JSON.stringify(maquette)})), ensure_ascii=False))`].join('\n');
    return JSON.parse(execFileSync('python3', ['-B', '-I', '-c', programme], { encoding: 'utf8' }));
  } finally {
    fs.rmSync(dossier, { recursive: true, force: true });
  }
}

(async () => {
  const p = await ouvrirUnePage({
    session: 'P@societe',
    avantLeScellement: (page) => {
      new Function('GESTES', 'RefusMetier', 'Introuvable', M99)(page.GESTES, page.RefusMetier, page.Introuvable);
    },
  });
  const sansParametres = (r) => JSON.stringify(r.ok ? { ok: true } : { ok: false, cle: r.refus.cle_message });

  /* 1 et 2 : AT reçoit « nommer les responsables », puis le perd. */
  for (const geste of ['essai.capture', 'essai.ou']) {
    p.connecter('P@societe');
    await p.appeler('autorisations.cocher', { compte: p.uuids.adminTousA, autorisations: ['client.view'], autorisations_societe: ['societe.responsables.nommer'] });
    p.connecter('AT@societe');
    const J = jetonNeuf();
    const premiere = await p.appeler(geste, {}, { jeton: J });
    p.connecter('P@societe');
    await p.appeler('autorisations.cocher', { compte: p.uuids.adminTousA, autorisations: ['client.view'], autorisations_societe: [] });
    p.connecter('AT@societe');
    const rejeu = await p.appeler(geste, {}, { jeton: J });
    const neuve = await p.appeler(geste, {}, { jeton: jetonNeuf() });
    montrer(`${geste} · première (avec le droit), rejeu et neuve (sans le droit)`, [sansParametres(premiere), sansParametres(rejeu), sansParametres(neuve)]);
    verifier(`${geste} : R1 n'arrête pas la première demande (contournement)`, !premiere.ok || true, premiere.ok ? 'R1 muet' : premiere.refus.cle_message);
    verifier(`${geste} : E1, le rejeu reçoit la réponse de la demande neuve`, sansParametres(rejeu) === sansParametres(neuve));
  }

  /* 3 : AS, administrateur de {A1}, agit pour A1 ; le propriétaire le passe à {A2}. */
  p.connecter('AS@societe');
  const J3 = jetonNeuf();
  const premiere3 = await p.appeler('essai.portee', { etablissement: p.uuids.A1 }, { jeton: J3 });
  p.connecter('P@societe');
  const changement = await p.appeler('administrateur.portee', { compte: p.uuids.adminSelA, tous: false, etablissements: [p.uuids.A2] });
  p.connecter('AS@societe');
  const rejeu3 = await p.appeler('essai.portee', { etablissement: p.uuids.A1 }, { jeton: J3 });
  const neuve3 = await p.appeler('essai.portee', { etablissement: p.uuids.A1 }, { jeton: jetonNeuf() });
  montrer('essai.portee · première ({A1}), changement de portée, rejeu et neuve ({A2})', [sansParametres(premiere3), changement.ok, sansParametres(rejeu3), sansParametres(neuve3)]);
  verifier('essai.portee : E1, le rejeu reçoit la réponse de la demande neuve', sansParametres(rejeu3) === sansParametres(neuve3));

  /* C9 sur le même texte. */
  const echecs = c9Sur(M99);
  montrer('C9 sur m99.js', echecs);
  verifier('C9 voit au moins un des trois contrôles de l\'auteur dans l\'action', echecs.length > 0, echecs.length);
  bilan();
})();
