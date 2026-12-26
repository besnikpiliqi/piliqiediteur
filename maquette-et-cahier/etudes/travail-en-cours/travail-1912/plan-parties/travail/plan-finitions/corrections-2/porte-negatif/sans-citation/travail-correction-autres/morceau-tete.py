"""Construit decoupage/autres.json : acces, editeur, site public et fichiers communs.

Lit les relevés (lignes-regles.tsv, ecrans-par-partie.tsv), applique les décisions
de découpage écrites ci-dessous, liste chaque écran et chaque ligne des anciennes
parties coupées, puis écrit le fichier.
"""
import csv
import json
import re
from collections import Counter, defaultdict

P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
H = '/tmp/claude-0/s/776445562285/scratchpad/historique/parties'
SORTIE = f'{P}/decoupage/autres.json'

lignes = list(csv.DictReader(open(f'{P}/donnees/lignes-regles.tsv', encoding='utf-8'), delimiter='\t'))
ecrans = list(csv.DictReader(open(f'{H}/ecrans-par-partie.tsv', encoding='utf-8'), delimiter='\t'))
texte = {l['id']: l['texte'] for l in lignes}
ancienne_r = {l['id']: l['partie_etude'] for l in lignes}
ancienne_e = {e['chemin']: e['partie proposée'] for e in ecrans}

MES_ANCIENNES = sorted({p for p in list(ancienne_r.values()) + list(ancienne_e.values())
                        if p.startswith(('acces/', 'editeur/', 'site-public/', 'commun:', 'commun/'))})

