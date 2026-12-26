p='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/images-module-1d/images-module-05-E5.4-liste-achats.html'
s=open(p,encoding='utf-8').read()
css='<style>@media (min-width:641px){.cx-t.lx-t th,.cx-t.lx-t td{padding-left:8px;padding-right:8px}.cx-t.lx-t th{letter-spacing:0;white-space:normal}}</style>'
if css not in s:
    assert s.count('</head>')==1
    s=s.replace('</head>',css+'</head>')
    open(p,'w',encoding='utf-8').write(s)
