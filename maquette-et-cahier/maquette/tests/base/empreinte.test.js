/* Les empreintes et les clés des numéros de la page (plan, 1.2 et 1.15 ; étape 1c) : SHA-256 et HMAC-SHA256 de
   empreinte.js comparés à node:crypto (vecteurs publiés, et textes aux limites des blocs de 64 octets), JSON canonique,
   uuid déterministes, mots de passe de la démonstration ; SIREN, SIRET (La Poste comprise), IBAN et numéro de TVA de
   numeros.js, comparés à une clé de Luhn écrite à part et à des numéros publiés. */
'use strict';

const test = require('node:test');
const assert = require('node:assert/strict');
const crypto = require('node:crypto');
const { chargerLaPage } = require('./charger.js');
const { passeLuhn } = require('./contexte.js');

const { Empreinte, Numeros } = chargerLaPage();

function sha256(texte) {
  return crypto.createHash('sha256').update(texte, 'utf8').digest('hex');
}

function hmac(cle, texte) {
  return crypto.createHmac('sha256', Buffer.from(cle, 'utf8')).update(texte, 'utf8').digest('hex');
}

const TEXTES = Object.freeze([
  '', 'abc', 'abcdbcdecdefdefgefghfghighijhijkijkljklmklmnlmnomnopnopq', 'Établissement « Café des Arts » — 12 €',
  'a'.repeat(55), 'a'.repeat(56), 'a'.repeat(63), 'a'.repeat(64), 'a'.repeat(65), 'é'.repeat(32), '😀 emoji', 'x'.repeat(1000),
]);

test('SHA-256 : les vecteurs publiés, et node:crypto pour chaque texte', () => {
  assert.equal(Empreinte.sha256(''), 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855');
  assert.equal(Empreinte.sha256('abc'), 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad');
  TEXTES.forEach((texte) => assert.equal(Empreinte.sha256(texte), sha256(texte), texte.slice(0, 20)));
});

test('HMAC-SHA256 : RFC 4231, et node:crypto, clé courte ou plus longue qu\'un bloc', () => {
  assert.equal(Empreinte.hmac('Jefe', 'what do ya want for nothing?'), '5bdcc146bf60754e6a042426089575c75a003f089d2739839dec58b964ec3843');
  ['', 'piliqi-demonstration', 'k'.repeat(64), 'k'.repeat(65), 'clé-é'.repeat(30)].forEach((cle) => {
    TEXTES.forEach((texte) => assert.equal(Empreinte.hmac(cle, texte), hmac(cle, texte)));
  });
});

test('un texte mal formé (moitié de paire de substitution) ou qui n\'est pas un texte est refusé', () => {
  [String.fromCharCode(0xd83d), `a${String.fromCharCode(0xde00)}b`, 42, null, undefined].forEach((valeur) => {
    assert.throws(() => Empreinte.sha256(valeur), (erreur) => erreur.detail.motif === 'empreinte');
  });
});

test('JSON canonique : clés triées à toute profondeur, valeurs indéfinies omises, refus de ce que JSON ne dit pas', () => {
  assert.equal(Empreinte.json({ b: 1, a: { d: [1, { z: true, y: null }], c: 'é' } }), '{"a":{"c":"é","d":[1,{"y":null,"z":true}]},"b":1}');
  assert.equal(Empreinte.json({ a: undefined, b: [undefined, 2] }), '{"b":[null,2]}');
  assert.equal(Empreinte.json('texte « x »'), JSON.stringify('texte « x »'));
  assert.equal(Empreinte.json(Object.create(null)), '{}');
  assert.equal(Empreinte.json({ x: -0, y: 1.5, z: 1e21 }), '{"x":0,"y":1.5,"z":1e+21}');
  [undefined, Number.NaN, Infinity, () => 1, Symbol('s'), 10n, new Date(0), new Map(), { a: Number.NaN }, [() => 1]].forEach((valeur) => {
    assert.throws(() => Empreinte.json(valeur), (erreur) => erreur.detail.motif === 'empreinte');
  });
});

test('uuid : déterministe, version 5, variante RFC 4122, distinct par graine', () => {
  const vus = new Set();
  for (let rang = 0; rang < 200; rang += 1) {
    const valeur = Empreinte.uuid(`graine:${rang}`);
    assert.match(valeur, /^[0-9a-f]{8}-[0-9a-f]{4}-5[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/u);
    assert.equal(Empreinte.uuid(`graine:${rang}`), valeur);
    vus.add(valeur);
  }
  assert.equal(vus.size, 200);
  assert.equal(Empreinte.uuid('a'), chargerLaPage().Empreinte.uuid('a'), 'la même graine dans une autre page');
  ['', null, 3].forEach((graine) => assert.throws(() => Empreinte.uuid(graine), (erreur) => erreur.detail.motif === 'empreinte'));
});

test('mots de passe de la démonstration : demo$sha256$, vérifiés au caractère près', () => {
  const hachage = Empreinte.motDePasse('Secret-123');
  assert.equal(hachage, `demo$sha256$${sha256('piliqi-demonstration:Secret-123')}`);
  assert.equal(Empreinte.verifierMotDePasse('Secret-123', hachage), true);
  ['secret-123', 'Secret-1234', '', null].forEach((autre) => assert.equal(Empreinte.verifierMotDePasse(autre, hachage), false));
  assert.equal(Empreinte.verifierMotDePasse('Secret-123', `$2y$12$${'a'.repeat(53)}`), false, 'un hachage qui n\'est pas celui de la démonstration');
  assert.equal(Empreinte.verifierMotDePasse('Secret-123', null), false);
  ['', 5].forEach((texte) => assert.throws(() => Empreinte.motDePasse(texte), (erreur) => erreur.detail.motif === 'empreinte'));
});

test('SIREN et SIRET : la clé de Luhn, comparée à une clé écrite à part sur mille numéros', () => {
  for (let numero = 100000000; numero < 100001000; numero += 1) {
    const siren = String(numero);
    assert.equal(Numeros.sirenValide(siren), passeLuhn(siren), siren);
    const siret = `${siren}00012`;
    assert.equal(Numeros.siretValide(siret), passeLuhn(siret), siret);
  }
  assert.equal(Numeros.sirenValide('404833048'), true);
  assert.equal(Numeros.sirenValide('404833047'), false);
  ['40483304', '4048330480', '40483304a', 404833048, null].forEach((valeur) => assert.equal(Numeros.sirenValide(valeur), false, String(valeur)));
  ['1000000010003', '100000001000300', '1000000010003a', 10000000100030, null].forEach((valeur) => assert.equal(Numeros.siretValide(valeur), false, String(valeur)));
});

test('SIRET de La Poste : la somme des chiffres, multiple de 5, à la place de la clé de Luhn', () => {
  assert.equal(passeLuhn('35600000000001'), false);
  assert.equal(Numeros.siretValide('35600000000001'), true, 'somme 15');
  assert.equal(passeLuhn('35600000000048'), true);
  assert.equal(Numeros.siretValide('35600000000048'), false, 'somme 26');
  assert.equal(Numeros.siretValide('35600000000005'), false, 'somme 19');
  assert.equal(Numeros.siretValide('35600000000006'), true, 'somme 20');
});

test('IBAN : les exemples publiés, et une erreur d\'un chiffre', () => {
  ['FR76 3000 6000 0112 3456 7890 189', 'FR7630006000011234567890189', 'GB82 WEST 1234 5698 7654 32', 'de89 3704 0044 0532 0130 00'].forEach((iban) => {
    assert.equal(Numeros.ibanValide(iban), true, iban);
  });
  ['FR76 3000 6000 0112 3456 7890 188', 'FR7630006000', 'XX00 0000 0000 0000', '', null, 76].forEach((iban) => {
    assert.equal(Numeros.ibanValide(iban), false, String(iban));
  });
});

test('numéro de TVA intracommunautaire tiré du SIREN', () => {
  assert.equal(Numeros.tvaDuSiren('404833048'), 'FR83404833048');
  assert.equal(Numeros.tvaDuSiren('303265045'), 'FR40303265045');
  assert.throws(() => Numeros.tvaDuSiren('404833047'), (erreur) => erreur.detail.motif === 'siren');
});
