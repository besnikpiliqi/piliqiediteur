(function () {
  "use strict";
  // Tout le calcul reste dans la page : aucun appel au serveur, aucun envoi. Montants en centimes entiers.
  var NB = "\u00a0", FIN = "\u202f";
  var MEMBRES_COMPRIS = 3, MEMBRE = 500, BUREAU = 2000;
  var FACT_COMPRISES = 20, SUPPLEMENT = 20, DEPASSEMENT = 30, OPTION_MIN = 30, OPTION_MAX = 480, PAS_FACT = 10, SEUIL_DEVIS = 500;
  var GO_COMPRIS = 20, TRANCHE_GO = 100, TRANCHE = 500;
  var REMISE = 15, MOIS_ANNEE = 12;
  var FORFAIT = 1300, PLAFOND = 7900, COMPTE = 500, ETAB = 2000;
  var FONCTIONS = [["tva", "TVA en temps réel", 800], ["charges", "Charges", 800], ["graph", "Chiffres clés", 500], ["treso", "Trésorerie", 500], ["stock", "Stockage", 500], ["signature", "Devis en ligne", 800], ["compta", "Comptabilité", 1500], ["comptable", "Votre comptable", 1500], ["stripe", "Paiement par lien", 2000]];
  var EXEMPLES = {
    petit: { "cab-membres": 1, "cab-bureaux": 1, "cab-factures": 15, "cab-place": 5 },
    moyen: { "cab-membres": 4, "cab-bureaux": 1, "cab-factures": 50, "cab-place": 30 },
    grand: { "cab-membres": 12, "cab-bureaux": 2, "cab-factures": 210, "cab-place": 150 }
  };
  var LIEN_DEVIS = "SP10-aide-et-contact.html?sujet=Devis%20pour%20plus%20de%20500%20factures%20par%20mois#coordonnees";

  function id(x) { return document.getElementById(x); }
  function milliers(n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, FIN); }
  function eur(c) { var s = Math.floor(c / 100), r = c % 100; return milliers(s) + "," + (r < 10 ? "0" : "") + r + NB + "€"; }
  function ht(c) { return eur(c) + NB + "HT"; }
  function nombre(n) { var p = String(n).split("."); return milliers(p[0]) + (p[1] ? "," + p[1] : ""); }
  function pluriel(n, mot) { return nombre(n) + NB + mot + (n >= 2 ? "s" : ""); }
  function remise(c) { return Math.floor((c * (100 - REMISE) + 50) / 100); }

  // La valeur d'un champ, ramenée dans ses bornes ; vide ou illisible : la plus petite.
  function lire(champ) {
    var el = id(champ), min = Number(el.min), max = Number(el.max), n = el.value === "" ? min : Number(el.value);
    if (!isFinite(n)) { n = min; }
    if (el.step !== "any") { n = Math.floor(n); }
    return Math.min(Math.max(n, min), max);
  }

  // Les factures : sans option (0,30 € au-delà de 20) ou avec l'option par 10, de 30 à 480 (0,20 €).
  // L'option est arrondie à la dizaine du dessus, comme la règle : la dizaine du dessous n'est pas essayée.
  // Le moins cher de ces deux-là ; à égalité, l'option. À l'année, les 0,30 € n'ont pas de remise.
  // À l'année, les factures se comptent sur l'année : 12 fois le nombre du mois. Au même rythme chaque mois,
  // le prix « sans option » par mois est alors une moyenne, et non ce qui se paie un mois donné.
  function factures(n, annee) {
    var au = Math.max(0, n - FACT_COMPRISES), option, sans, avec;
    if (n > SEUIL_DEVIS) { return { mode: "devis", n: n, prix: null, paye: null }; }
    if (au === 0) { return { mode: "compris", n: n, prix: 0, paye: 0 }; }
    option = Math.min(OPTION_MAX, Math.max(OPTION_MIN, Math.ceil(au / PAS_FACT) * PAS_FACT));
    sans = au * DEPASSEMENT;
    avec = option * SUPPLEMENT;
    if ((annee ? remise(avec) : avec) <= sans) { return { mode: "option", n: n, option: option, prix: avec, paye: annee ? remise(avec) : avec }; }
    return { mode: "sans", n: n, au: au, prix: sans, paye: sans };
  }

  function ligne(titre, comment, valeur, cle) {
    return '<div data-ligne="' + cle + '"><dt>' + titre + (comment ? ' <span class="comment">' + comment + "</span>" : "") + "</dt><dd>" + valeur + "</dd></div>";
  }
  function nombreAnnee(f) { return MOIS_ANNEE * (FACT_COMPRISES + (f.mode === "option" ? f.option : 0)); }
  function ligneFactures(f, annee) {
    var titre = pluriel(f.n, "facture") + " par mois";
    if (f.mode === "devis") { return ligne(titre, "plus de 500 par mois", "sur devis", "factures"); }
    if (f.mode === "compris") { return ligne(titre, annee ? "20 comprises, soit " + nombreAnnee(f) + " sur l’année" : "20 comprises", "compris", "factures"); }
    if (f.mode === "option") { return ligne(titre, "avec l’option de " + f.option + " en plus, à 0,20" + NB + "€" + (annee ? ", soit " + nombre(nombreAnnee(f)) + " sur l’année" : ""), ht(f.prix), "factures"); }
    if (annee) { return ligne(titre, "sans option : " + nombre(MOIS_ANNEE * f.au) + " <span class=\"nw\">au-delà</span> des " + nombreAnnee(f) + " de l’année, à 0,30" + NB + "€ ; en moyenne par mois", ht(f.prix), "factures"); }
    return ligne(titre, "sans option : " + f.au + " au-delà de 20, à 0,30" + NB + "€", ht(f.prix), "factures");
  }
  function total(titre, valeur, sous) {
    return '<p class="recap-total"><span>' + titre + '</span><b data-total>' + valeur + "</b></p>" + (sous ? '<p class="recap-auto" data-sous>' + sous + "</p>" : "");
  }
  function boutonDevis() { return '<a class="btn p" href="' + LIEN_DEVIS + '">Demander un devis</a>'; }

  function cabinet() {
    var annee = id("cab-annee").checked;
    var membres = lire("cab-membres"), bureaux = lire("cab-bureaux"), n = lire("cab-factures"), go = lire("cab-place");
    var enPlus = Math.max(0, membres - MEMBRES_COMPRIS), autres = bureaux - 1;
    var tranches = Math.ceil(Math.max(0, go - GO_COMPRIS) / TRANCHE_GO);
    var f = factures(n, annee);
    var plein = enPlus * MEMBRE + autres * BUREAU + tranches * TRANCHE;
    var remisables = plein, paye, sansRemise = 0, h, sous, auDela;
    if (f.mode === "option") { remisables += f.prix; }
    if (f.mode === "sans") { sansRemise = f.prix; }
    paye = (annee ? remise(remisables) : remisables) + sansRemise;

    h = '<p class="recap-titre">Le prix de votre cabinet</p><dl class="recap-lignes">';
    h += ligne("Offre cabinet", "", ht(0), "offre");
    h += ligne(pluriel(membres, "membre"), enPlus ? enPlus + " au-delà de 3, à 5" + NB + "€" : "3 compris", enPlus ? ht(enPlus * MEMBRE) : "compris", "membres");
    h += ligne(pluriel(bureaux, "bureau").replace("bureaus", "bureaux"), autres ? pluriel(autres, "autre") + ", à 20" + NB + "€" : "le siège", autres ? ht(autres * BUREAU) : "compris", "bureaux");
    h += ligneFactures(f, annee);
    h += ligne(nombre(go) + NB + "Go de place", tranches ? pluriel(tranches, "tranche") + " de 100" + NB + "Go au-delà de 20" + NB + "Go" : "20" + NB + "Go compris", tranches ? ht(tranches * TRANCHE) : "compris", "place");
    if (annee && remisables > 0 && f.mode !== "devis") {
      h += ligne("Payé à l’année : 15" + NB + "% de moins", sansRemise ? "sauf les factures à 0,30" + NB + "€" : "", "−" + ht(remisables - remise(remisables)), "remise");
    }
    h += "</dl>";
    if (f.mode === "devis") {
      h += total("Votre prix par mois", "Sur devis", "Plus de 500 factures par mois : nous vous faisons un devis.") + boutonDevis();
    } else if (paye === 0) {
      h += total("Votre prix par mois", "Rien à payer", ht(0) + " par mois.");
    } else {
      sous = "";
      if (annee && remisables > 0) {
        sous = "Payé d’avance pour 12 mois : " + ht(remise(remisables) * MOIS_ANNEE) + ".";
      }
      if (annee && sansRemise) {
        auDela = "<span class=\"nw\">Au-delà</span> de " + nombreAnnee(f) + " factures sur l’année : 0,30" + NB + "€" + NB + "HT la facture, sans remise, facturée le 1er du mois suivant. Au même rythme chaque mois : " + ht(sansRemise * MOIS_ANNEE) + " sur l’année.";
        sous = sous ? sous + " " + auDela : auDela;
      }
      h += total(!annee ? "Votre prix par mois" : sansRemise ? "Votre prix en moyenne par mois, à l’année" : "Votre prix par mois, à l’année", ht(paye), sous);
    }
    id("cab-recap").innerHTML = h;

    Array.prototype.forEach.call(document.querySelectorAll("[data-exemple]"), function (b) {
      var e = EXEMPLES[b.getAttribute("data-exemple")];
      var meme = !annee && Object.keys(e).every(function (k) { return lire(k) === e[k]; });
      b.setAttribute("aria-pressed", meme ? "true" : "false");
    });
  }

  // « Charges » s'ajoute d'elle-même avec « TVA en temps réel » ou « Comptabilité », et se retire avec elles
  // quand le client ne l'avait pas cochée lui-même.
  var chargesVoulue = false;
  function chargesImposee() { return id("f-tva").checked || id("f-compta").checked; }
  function accorder() {
    var imp = chargesImposee(), c = id("f-charges");
    c.checked = imp || chargesVoulue;
    if (imp) { c.setAttribute("aria-disabled", "true"); } else { c.removeAttribute("aria-disabled"); }
    id("f-comptable").checked = true;
  }

  function client() {
    var etab = lire("cli-etab"), comptes = lire("cli-comptes"), n = lire("cli-factures"), f = factures(n, false);
    var somme = FORFAIT, prises = 0, h, base, extras, devis = f.mode === "devis";
    h = '<p class="recap-titre">Le prix de ce client</p><dl class="recap-lignes">';
    h += ligne("Forfait", "", ht(FORFAIT), "forfait");
    FONCTIONS.forEach(function (x) {
      if (id("f-" + x[0]).checked) { somme += x[2]; prises += 1; h += ligne(x[1], "", ht(x[2]), x[0]); }
    });
    base = Math.min(somme, PLAFOND);
    if (somme > PLAFOND) {
      h += ligne("Plafond du forfait et des fonctions : 79" + NB + "€", "", "−" + ht(somme - PLAFOND), "plafond");
    }
    if (etab > 1) { h += ligne(pluriel(etab - 1, "établissement") + " en plus", "à 20" + NB + "€", ht((etab - 1) * ETAB), "etab"); }
    if (comptes > 1) { h += ligne(pluriel(comptes - 1, "compte") + " en plus", "à 5" + NB + "€", ht((comptes - 1) * COMPTE), "comptes"); }
    h += ligneFactures(f);
    h += "</dl>";
    extras = (etab - 1) * ETAB + Math.max(0, comptes - 1) * COMPTE + (devis ? 0 : f.prix);
    if (devis) {
      h += total("Son prix par mois", "Sur devis", "Plus de 500 factures par mois : nous lui faisons un devis.");
      h += '<p class="offert"><span>Les 3 premiers mois :</span> <b data-offert>Sur devis</b><small>Le forfait et les fonctions sont offerts ; le prix des factures se fixe par devis.</small></p>' + boutonDevis();
    } else {
      h += total("Son prix par mois", ht(base + extras), somme > PLAFOND ? "Le plafond de 79" + NB + "€ vaut pour le forfait et les " + prises + " fonctions." : "");
      h += '<p class="offert"><span>Les 3 premiers mois :</span> <b data-offert>' + (extras ? ht(extras) + " par mois" : "Rien à payer") + "</b><small>Forfait et fonctions offerts, s’il crée sa société par votre invitation, une seule fois par SIREN en trois ans.</small></p>";
    }
    id("cli-recap").innerHTML = h;
  }

  // Un bouton − ou + arrivé à sa limite se dit inactif, comme sur la carte.
  function bornes() {
    Array.prototype.forEach.call(document.querySelectorAll("[data-pas]"), function (b) {
      var champ = b.getAttribute("data-cible"), v = lire(champ), monte = Number(b.getAttribute("data-pas")) > 0;
      var bout = monte ? v >= Number(id(champ).max) : v <= Number(id(champ).min);
      b.setAttribute("aria-disabled", bout ? "true" : "false");
    });
  }

  function rendre() { accorder(); cabinet(); client(); bornes(); }

  document.addEventListener("input", function (ev) {
    if (ev.target.type === "number") { rendre(); }
  });
  document.addEventListener("change", function (ev) {
    var el = ev.target;
    if (el.type === "number") { el.value = lire(el.id); }
    if (el.id === "f-charges" && !chargesImposee()) { chargesVoulue = el.checked; }
    rendre();
  });
  document.addEventListener("click", function (ev) {
    var b = ev.target.closest ? ev.target.closest("button") : null, e, champ, pas, v, min, max;
    if (!b) { return; }
    if (b.hasAttribute("data-exemple")) {
      e = EXEMPLES[b.getAttribute("data-exemple")];
      Object.keys(e).forEach(function (k) { id(k).value = e[k]; });
      id("cab-mois").checked = true;
      rendre();
      return;
    }
    if (b.hasAttribute("data-pas")) {
      champ = b.getAttribute("data-cible");
      pas = Number(b.getAttribute("data-pas"));
      min = Number(id(champ).min);
      max = Number(id(champ).max);
      v = Math.round((lire(champ) + pas) * 1000) / 1000;
      id(champ).value = Math.min(Math.max(v, min), max);
      rendre();
    }
  });

  // La page reprise par le navigateur peut garder des cases cochées : on les lit avant le premier calcul.
  chargesVoulue = id("f-charges").checked && !chargesImposee();
  rendre();
})();
