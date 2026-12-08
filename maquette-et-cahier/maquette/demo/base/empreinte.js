/* Empreintes de la maquette (plan, 1.2) : SHA-256 et HMAC-SHA256 synchrones, écrits ici sans aucune interface du
   navigateur (ils se chargent aussi dans Node par vm), JSON canonique (clés triées à toute profondeur), identifiants
   déterministes (uuid tirés d'une graine) et mots de passe de la démonstration.

   Le JSON canonique sert à l'empreinte d'une demande (jeton, plan 1.9) et au contenu signé du journal d'audit :
   deux objets qui ne diffèrent que par l'ordre de leurs clés ont le même texte. Il refuse ce que JSON ne sait pas dire
   (fonction, symbole, grand entier, nombre infini ou NaN, valeur indéfinie hors d'un objet), au lieu de le taire.

   Les mots de passe de la démonstration se gardent sous la forme « demo$sha256$<64 chiffres hexadécimaux> » : la
   maquette n'a ni sel ni coût, et un vrai hachage (bcrypt de PILIQI) ne se prouve pas dans un navigateur (étape 15). */
const Empreinte = (() => {
  'use strict';

  const K = Object.freeze([
    0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5,
    0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3, 0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174,
    0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da,
    0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7, 0xc6e00bf3, 0xd5a79147, 0x06ca6351, 0x14292967,
    0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13, 0x650a7354, 0x766a0abb, 0x81c2c92e, 0x92722c85,
    0xa2bfe8a1, 0xa81a664b, 0xc24b8b70, 0xc76c51a3, 0xd192e819, 0xd6990624, 0xf40e3585, 0x106aa070,
    0x19a4c116, 0x1e376c08, 0x2748774c, 0x34b0bcb5, 0x391c0cb3, 0x4ed8aa4a, 0x5b9cca4f, 0x682e6ff3,
    0x748f82ee, 0x78a5636f, 0x84c87814, 0x8cc70208, 0x90befffa, 0xa4506ceb, 0xbef9a3f7, 0xc67178f2,
  ]);
  const DEPART = Object.freeze([0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19]);
  const TAILLE_DU_BLOC = 64;
  const PREFIXE_DU_MOT_DE_PASSE = 'demo$sha256$';
  const SEL_DU_MOT_DE_PASSE = 'piliqi-demonstration:';

  function erreur(texte) {
    return new ErreurTechnique(texte, { motif: 'empreinte' });
  }

  /** Les octets UTF-8 d'un texte ; une moitié de paire de substitution seule est refusée (texte mal formé). */
  function octetsUtf8(texte) {
    if (typeof texte !== 'string') {
      throw erreur('Empreinte : un texte est attendu');
    }
    const octets = [];
    for (let rang = 0; rang < texte.length; rang += 1) {
      let point = texte.charCodeAt(rang);
      if (point >= 0xd800 && point <= 0xdbff) {
        const suivant = rang + 1 < texte.length ? texte.charCodeAt(rang + 1) : 0;
        if (suivant < 0xdc00 || suivant > 0xdfff) {
          throw erreur('Empreinte : texte mal formé (substitution seule)');
        }
        point = 0x10000 + ((point - 0xd800) << 10) + (suivant - 0xdc00);
        rang += 1;
      } else if (point >= 0xdc00 && point <= 0xdfff) {
        throw erreur('Empreinte : texte mal formé (substitution seule)');
      }
      if (point < 0x80) {
        octets.push(point);
      } else if (point < 0x800) {
        octets.push(0xc0 | (point >> 6), 0x80 | (point & 0x3f));
      } else if (point < 0x10000) {
        octets.push(0xe0 | (point >> 12), 0x80 | ((point >> 6) & 0x3f), 0x80 | (point & 0x3f));
      } else {
        octets.push(0xf0 | (point >> 18), 0x80 | ((point >> 12) & 0x3f), 0x80 | ((point >> 6) & 0x3f), 0x80 | (point & 0x3f));
      }
    }
    return octets;
  }

  function rotationDroite(valeur, decalage) {
    return (valeur >>> decalage) | (valeur << (32 - decalage));
  }

  /** SHA-256 (FIPS 180-4) d'une liste d'octets : rend les 32 octets de l'empreinte. */
  function sha256Octets(octets) {
    const longueurEnBits = octets.length * 8;
    const message = octets.slice();
    message.push(0x80);
    while (message.length % TAILLE_DU_BLOC !== 56) {
      message.push(0);
    }
    const haut = Math.floor(longueurEnBits / 0x100000000);
    const bas = longueurEnBits >>> 0;
    message.push((haut >>> 24) & 0xff, (haut >>> 16) & 0xff, (haut >>> 8) & 0xff, haut & 0xff);
    message.push((bas >>> 24) & 0xff, (bas >>> 16) & 0xff, (bas >>> 8) & 0xff, bas & 0xff);

    const h = DEPART.slice();
    const w = new Array(64);
    for (let debut = 0; debut < message.length; debut += TAILLE_DU_BLOC) {
      for (let t = 0; t < 16; t += 1) {
        const i = debut + t * 4;
        w[t] = ((message[i] << 24) | (message[i + 1] << 16) | (message[i + 2] << 8) | message[i + 3]) >>> 0;
      }
      for (let t = 16; t < 64; t += 1) {
        const s0 = rotationDroite(w[t - 15], 7) ^ rotationDroite(w[t - 15], 18) ^ (w[t - 15] >>> 3);
        const s1 = rotationDroite(w[t - 2], 17) ^ rotationDroite(w[t - 2], 19) ^ (w[t - 2] >>> 10);
        w[t] = (w[t - 16] + s0 + w[t - 7] + s1) >>> 0;
      }
      let [a, b, c, d, e, f, g, hh] = h;
      for (let t = 0; t < 64; t += 1) {
        const S1 = rotationDroite(e, 6) ^ rotationDroite(e, 11) ^ rotationDroite(e, 25);
        const ch = (e & f) ^ (~e & g);
        const temp1 = (hh + S1 + ch + K[t] + w[t]) >>> 0;
        const S0 = rotationDroite(a, 2) ^ rotationDroite(a, 13) ^ rotationDroite(a, 22);
        const maj = (a & b) ^ (a & c) ^ (b & c);
        const temp2 = (S0 + maj) >>> 0;
        hh = g;
        g = f;
        f = e;
        e = (d + temp1) >>> 0;
        d = c;
        c = b;
        b = a;
        a = (temp1 + temp2) >>> 0;
      }
      h[0] = (h[0] + a) >>> 0;
      h[1] = (h[1] + b) >>> 0;
      h[2] = (h[2] + c) >>> 0;
      h[3] = (h[3] + d) >>> 0;
      h[4] = (h[4] + e) >>> 0;
      h[5] = (h[5] + f) >>> 0;
      h[6] = (h[6] + g) >>> 0;
      h[7] = (h[7] + hh) >>> 0;
    }
    const resultat = [];
    h.forEach((mot) => resultat.push((mot >>> 24) & 0xff, (mot >>> 16) & 0xff, (mot >>> 8) & 0xff, mot & 0xff));
    return resultat;
  }

  function hexadecimal(octets) {
    return octets.map((octet) => octet.toString(16).padStart(2, '0')).join('');
  }

  /** L'empreinte SHA-256 d'un texte (encodé en UTF-8), en 64 chiffres hexadécimaux minuscules. */
  function sha256(texte) {
    return hexadecimal(sha256Octets(octetsUtf8(texte)));
  }

  /** HMAC-SHA256 (RFC 2104) d'un texte avec une clé, en 64 chiffres hexadécimaux minuscules. */
  function hmac(cle, texte) {
    let octetsDeLaCle = octetsUtf8(cle);
    if (octetsDeLaCle.length > TAILLE_DU_BLOC) {
      octetsDeLaCle = sha256Octets(octetsDeLaCle);
    }
    while (octetsDeLaCle.length < TAILLE_DU_BLOC) {
      octetsDeLaCle.push(0);
    }
    const interieur = octetsDeLaCle.map((octet) => octet ^ 0x36).concat(octetsUtf8(texte));
    const exterieur = octetsDeLaCle.map((octet) => octet ^ 0x5c).concat(sha256Octets(interieur));
    return hexadecimal(sha256Octets(exterieur));
  }

  function estObjetSimple(valeur) {
    if (valeur === null || typeof valeur !== 'object' || Array.isArray(valeur)) {
      return false;
    }
    const prototype = Object.getPrototypeOf(valeur);
    return prototype === null || (Object.getPrototypeOf(prototype) === null && Object.prototype.toString.call(valeur) === '[object Object]');
  }

  function canonique(valeur, chemin) {
    if (valeur === null) {
      return 'null';
    }
    switch (typeof valeur) {
      case 'string':
        return JSON.stringify(valeur);
      case 'boolean':
        return valeur ? 'true' : 'false';
      case 'number':
        if (!Number.isFinite(valeur)) {
          throw erreur(`Empreinte.json : nombre non fini en ${chemin}`);
        }
        return JSON.stringify(valeur);
      case 'object':
        if (Array.isArray(valeur)) {
          return `[${valeur.map((element, rang) => (element === undefined ? 'null' : canonique(element, `${chemin}[${rang}]`))).join(',')}]`;
        }
        if (!estObjetSimple(valeur)) {
          throw erreur(`Empreinte.json : objet qui n'est pas un objet simple en ${chemin}`);
        }
        return `{${Object.keys(valeur).sort().filter((cle) => valeur[cle] !== undefined)
          .map((cle) => `${JSON.stringify(cle)}:${canonique(valeur[cle], `${chemin}.${cle}`)}`).join(',')}}`;
      default:
        throw erreur(`Empreinte.json : valeur que JSON ne dit pas (${typeof valeur}) en ${chemin}`);
    }
  }

  /** Le JSON canonique d'une valeur : clés triées à toute profondeur, sans espace ; une clé de valeur indéfinie est omise. */
  function json(valeur) {
    if (valeur === undefined) {
      throw erreur('Empreinte.json : valeur indéfinie');
    }
    return canonique(valeur, '$');
  }

  /**
   * Le tirage numéro n d'un espace de tirages (64 chiffres hexadécimaux), tiré du secret du jeu de données par
   * HMAC-SHA256 : sans le secret, rien ne le prédit, et il ne dit rien de l'id ni de la demande.
   */
  function tirage(secret, espace, n) {
    if (typeof secret !== 'string' || !/^[0-9a-f]{64}$/u.test(secret)) {
      throw erreur('Empreinte.tirage : le secret est 64 chiffres hexadécimaux');
    }
    if (typeof espace !== 'string' || espace === '' || !Number.isSafeInteger(n) || n < 1) {
      throw erreur('Empreinte.tirage : un espace nommé et un numéro entier positif');
    }
    return hmac(secret, `${espace}:${n}`);
  }

  /** L'uuid (version 4, variante RFC 4122) d'un tirage de 64 chiffres hexadécimaux. */
  function uuidDuTirage(hex) {
    if (typeof hex !== 'string' || !/^[0-9a-f]{64}$/u.test(hex)) {
      throw erreur('Empreinte.uuidDuTirage : 64 chiffres hexadécimaux');
    }
    const variante = ((parseInt(hex[16], 16) & 0x3) | 0x8).toString(16);
    return `${hex.slice(0, 8)}-${hex.slice(8, 12)}-4${hex.slice(13, 16)}-${variante}${hex.slice(17, 20)}-${hex.slice(20, 32)}`;
  }

  /** Le hachage d'un mot de passe de la démonstration. */
  function motDePasse(texte) {
    if (typeof texte !== 'string' || texte === '') {
      throw erreur('Empreinte.motDePasse : un mot de passe non vide est attendu');
    }
    return `${PREFIXE_DU_MOT_DE_PASSE}${sha256(`${SEL_DU_MOT_DE_PASSE}${texte}`)}`;
  }

  /** Vrai quand `texte` est le mot de passe dont `hachage` est le hachage de la démonstration. */
  function verifierMotDePasse(texte, hachage) {
    if (typeof texte !== 'string' || texte === '' || typeof hachage !== 'string' || !hachage.startsWith(PREFIXE_DU_MOT_DE_PASSE)) {
      return false;
    }
    return motDePasse(texte) === hachage;
  }

  return Object.freeze({ sha256, hmac, json, tirage, uuidDuTirage, motDePasse, verifierMotDePasse });
})();
