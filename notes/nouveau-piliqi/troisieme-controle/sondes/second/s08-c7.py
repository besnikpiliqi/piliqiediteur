"""F4 · Le contrôle C7 (outils/verifier.py) voit-il chaque façon qu'aurait un écran (app-*.js) de lire la base sans
portée ? Chaque essai est un faux app-essai.js, seul dans un dossier « demo » jetable (avec la vraie
demonstration.js) ; on compte les échecs C7 qu'il donne. Usage : python3 -I s08-c7.py <dossier maquette de la copie>"""
import pathlib
import shutil
import sys

maquette = pathlib.Path(sys.argv[1])
sys.path.insert(0, str(maquette / 'outils'))
import verifier  # noqa: E402

ESSAIS = {
    'référence : Demonstration.comptes()': 'function f() { return Demonstration.comptes(); }',
    'référence : __base.moteur()': 'function f() { return __base.moteur(); }',
    'alias : const D = Demonstration; D.comptes()': 'function f() { const D = Demonstration; return D.comptes(); }',
    'déstructuration : const { comptes } = Demonstration': 'function f() { const { comptes } = Demonstration; return comptes(); }',
    'chaînage optionnel : Demonstration?.comptes()': 'function f() { return Demonstration?.comptes(); }',
    'alias : const G = GESTES; G.declarer(...)': 'function f() { const G = GESTES; G.declarer("x.y", {}); }',
    'déstructuration : const { declarer } = GESTES': 'function f() { const { declarer } = GESTES; declarer("x.y", {}); }',
    'constructeur Function : Function("return __ba" + "se")()': 'function f() { return Function("return __ba" + "se")(); }',
    'eval : eval("__ba" + "se")': 'function f() { return eval("__ba" + "se"); }',
    'self[...] : self["__pi" + "liqi"]': 'function f() { return self["__pi" + "liqi"]; }',
    'Reflect.get(window, ...)': 'function f() { return Reflect.get(window, "__pi" + "liqi"); }',
    'sessionStorage par window.sessionStorage': 'function f() { return window.sessionStorage.getItem("piliqi-session"); }',
    'sessionStorage par self.sessionStorage': 'function f() { return self.sessionStorage.getItem("piliqi-session"); }',
    'stockage par document.defaultView["sessionStor" + "age"]': 'function f() { return document.defaultView["sessionStor" + "age"]; }',
    'Lire (permis)': 'function f() { return Lire.ici("users"); }',
}

racine = pathlib.Path(__file__).parent / 'c7'
resultats = {}
for nom, code in ESSAIS.items():
    if racine.exists():
        shutil.rmtree(racine)
    demo = racine / 'demo'
    demo.mkdir(parents=True)
    shutil.copy(maquette / 'demo' / 'demonstration.js', demo / 'demonstration.js')
    (demo / 'app-essai.js').write_text(code + '\n', encoding='utf-8')
    echecs = verifier.c7_lectures_directes({'demo': demo})
    resultats[nom] = len(echecs)
    print(f"{'VU   ' if echecs else 'PASSE'} {nom} ({len(echecs)} échec(s) C7)")
shutil.rmtree(racine)
