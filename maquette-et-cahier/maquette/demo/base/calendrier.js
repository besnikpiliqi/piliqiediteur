/* Le calendrier de chaque territoire (outillage.md, « Heures et fuseaux », décision de l'éditeur du 08/12/2026) : le
   seul endroit de la base qui connaît un fuseau, comme la classe Calendrier de PILIQI. Chaque établissement suit l'heure
   locale de son territoire : la métropole et la Corse celle de Paris, chaque territoire d'outre-mer la sienne,
   Saint-Pierre-et-Miquelon seul à changer d'heure, aux dates de l'Amérique du Nord (tables du fuseau IANA).

   Un instant s'enregistre et se compare en UTC ; seul le jour qu'il donne dans un territoire passe par ce fichier, par
   Intl.DateTimeFormat avec le fuseau du territoire, jamais avec celui du poste. Le jour se rend « AAAA-MM-JJ », sans
   fuseau ni heure.

   Ce fichier n'utilise ni le DOM ni window. */
const Calendrier = (() => {
  'use strict';

  /** Le fuseau IANA de chaque territoire de etablissements.territoire (cahier/2, etablissements_territoire_connu). */
  const FUSEAUX = Object.freeze({
    metropole: 'Europe/Paris',
    corse: 'Europe/Paris',
    guadeloupe: 'America/Guadeloupe',
    martinique: 'America/Martinique',
    guyane: 'America/Cayenne',
    reunion: 'Indian/Reunion',
    mayotte: 'Indian/Mayotte',
    saint_martin: 'America/Marigot',
    saint_barthelemy: 'America/St_Barthelemy',
    saint_pierre_et_miquelon: 'America/Miquelon',
  });
  const INSTANT = /^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}(?:\.[0-9]{1,6})?Z$/u;
  const formats = new Map();

  function erreur(texte) {
    return new ErreurTechnique(`Calendrier : ${texte}`, { motif: 'calendrier' });
  }

  /** Le fuseau IANA d'un territoire ; un territoire inconnu est une erreur du code, jamais un fuseau par défaut. */
  function fuseau(territoire) {
    if (typeof territoire !== 'string' || !Object.prototype.hasOwnProperty.call(FUSEAUX, territoire)) {
      throw erreur(`territoire inconnu : ${String(territoire)}`);
    }
    return FUSEAUX[territoire];
  }

  /** Le format des jours d'un fuseau, construit une fois. */
  function formatDuFuseau(zone) {
    if (!formats.has(zone)) {
      formats.set(zone, new Intl.DateTimeFormat('en-CA', { timeZone: zone, year: 'numeric', month: '2-digit', day: '2-digit', calendar: 'gregory', numberingSystem: 'latn' }));
    }
    return formats.get(zone);
  }

  /**
   * Le jour « AAAA-MM-JJ » qu'un instant UTC (« AAAA-MM-JJThh:mm:ss[.fraction]Z ») donne au calendrier d'un établissement,
   * celui de son territoire (plan, « Calendrier ») ; un établissement sans territoire n'a pas de calendrier.
   */
  function jour(etablissement, instant) {
    const zone = fuseau(etablissement !== null && typeof etablissement === 'object' ? etablissement.territoire : undefined);
    if (typeof instant !== 'string' || !INSTANT.test(instant) || Number.isNaN(new Date(instant).getTime())) {
      throw erreur(`instant illisible : ${String(instant)}`);
    }
    const parties = Object.fromEntries(formatDuFuseau(zone).formatToParts(new Date(instant)).map((partie) => [partie.type, partie.value]));
    return `${parties.year}-${parties.month}-${parties.day}`;
  }

  return Object.freeze({ FUSEAUX, fuseau, jour });
})();
