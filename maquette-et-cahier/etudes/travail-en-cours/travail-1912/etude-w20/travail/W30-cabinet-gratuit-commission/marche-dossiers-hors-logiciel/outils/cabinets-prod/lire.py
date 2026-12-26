import sys, re, html, subprocess, os
B = sys.argv[1]
pat = re.compile(r"(cabinets?|dossiers?)\b", re.I)
num = re.compile(r"(\d[\d\s.,\u00a0\u202f]{0,12}\d|\d)\s*(000|\+)?")
for arg in sys.argv[2:]:
    name, url = arg.split("|", 1)
    path = os.path.join(B, name + ".html")
    r = subprocess.run(["curl","-sSL","--max-time","60","--retry","2","-A","Mozilla/5.0 (research-client)","-o",path,"-w","%{http_code}",url],capture_output=True,text=True)
    print("=====", name, r.stdout, url)
    if not os.path.exists(path): print(r.stderr[:300]); continue
    raw = open(path, "rb").read()
    if raw[:4] == b"%PDF":
        subprocess.run(["pdftotext","-layout",path,path+".txt"])
        t = open(path+".txt",errors="replace").read()
    else:
        t = raw.decode("utf-8", "replace")
        t = re.sub(r"(?is)<(script|style|svg|noscript)\b.*?</\1>", " ", t)
        t = re.sub(r"(?i)</(p|div|li|h[1-6]|tr|section|article)>|<br\s*/?>", "\n", t)
        t = re.sub(r"<[^>]+>", " ", t)
        t = html.unescape(t)
    t = re.sub(r"[ \t\u00a0\u202f]+", " ", t)
    t = re.sub(r"\n\s*\n+", "\n", t)
    open(os.path.join(B, name + ".texte"), "w").write(t)
    lines = [l.strip() for l in t.split("\n")]
    seen = set(); n = 0
    for i, l in enumerate(lines):
        ctx = " ".join(lines[max(0,i-1):i+2])
        if pat.search(ctx) and re.search(r"\d\s?000|\b\d{3,4}\b\s*\+?\s*(cabinets|experts|dossiers)|\+\s?\d|\d\s*%", l) and l not in seen:
            seen.add(l); print(" -", ctx[:350]); n += 1
            if n >= 14: break
