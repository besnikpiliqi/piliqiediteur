exec(open('planches.py',encoding='utf-8').read().split('for k in range')[0])
sel=[e for e in es if e['id'] in ('W29d-C1','W29d-C2','W29d-C3','W29d-C19','W29d-C20','W29d-C21','W29d-C22','W29d-C23')]
planche(sel,'-clair-1280.webp',500,700,4,'f-clair.png')
planche(sel,'-sombre-390.webp',300,2000,8,'f-sombre.png')
