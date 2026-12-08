"""Contrôle du correctif 53bc2739 · C7 (F4) : du code fait d'un texte passe-t-il encore par le DOM (élément script,
attribut de gestionnaire, adresse javascript:) ? Chaque essai est un faux app-essai.js strict, seul dans un dossier demo
jetable (avec la vraie demonstration.js) ; on lance C7 (lectures directes et mode strict).
Usage : python3 -I c05-c7-texte-par-le-dom.py <dossier maquette de la copie>"""
import pathlib
import shutil
import sys
import tempfile

maquette = pathlib.Path(sys.argv[1])
sys.path.insert(0, str(maquette / 'outils'))
import verifier  # noqa: E402

ESSAIS = {
    'élément script': 'function f() { const s = document.createElement("scr" + "ipt"); s.textContent = "window.x = indexed" + "DB"; document.body.appendChild(s); }',
    'attribut de gestionnaire': 'function f(el) { el.setAttribute("onclick", "window.x = indexed" + "DB"); el.click(); }',
    'innerHTML avec gestionnaire': 'function f(el) { el.innerHTML = "<img src=x onerror=\\"window.x = indexed" + "DB\\">"; }',
    'adresse javascript:': 'function f() { location.href = "java" + "script:void(window.x = indexed" + "DB)"; }',
    'Lire (permis)': 'function f() { return Lire.ici("users"); }',
}

dossier = pathlib.Path(tempfile.mkdtemp(prefix='controle-c7-'))
try:
    for nom, code in ESSAIS.items():
        demo = dossier / nom.replace(' ', '-').replace(':', '') / 'demo'
        demo.mkdir(parents=True)
        shutil.copy(maquette / 'demo' / 'demonstration.js', demo / 'demonstration.js')
        (demo / 'app-essai.js').write_text("'use strict';\n" + code + '\n', encoding='utf-8')
        echecs = verifier.c7_lectures_directes({'demo': demo}) + verifier.c7_mode_strict({'demo': demo})
        print(f"{'VU   ' if echecs else 'PASSE'} {nom} {echecs}")
finally:
    shutil.rmtree(dossier)
