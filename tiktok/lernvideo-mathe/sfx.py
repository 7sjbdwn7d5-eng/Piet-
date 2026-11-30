# Soundeffekte Lernvideo Mathe – dezent: Wisch bei Szenenwechsel, Pop bei Einblendungen
import sys, os, json, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from sfxlib import *
L = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lines.json')))
S = {l[3]: l[0] for l in L}; END = float(sys.argv[2])
tr = Track(END)
for k, t0 in S.items():
    if k != 'intro': whoosh_in(tr, t0 + 0.03, 0.3, 0.07)
pops = {'intro': [3.4, 5.4, 7.0], 'i1': [5.5, 8.0], 'i2': [2.6, 6.0], 'i3': [0.4, 2.0, 2.6], 'i4': [0.4, 2.6, 5.2], 'i5': [1.6, 2.4], 'i6': [3.4, 6.0], 'i7': [3.6, 5.0, 6.6],
        'i8': [0.3, 2.6, 5.8], 'i9': [0.8, 3.4], 's1': [2.4, 4.2, 6.6], 's2': [1.6, 3.4, 5.0], 's3': [6.0], 's4': [1.8, 3.6], 's5': [0.8, 1.6], 's6': [3.6],
        's7': [2.4, 5.2], 't1': [1.6, 6.0, 6.5, 7.0, 7.5], 't3': [2.8], 't4': [4.8], 't6': [5.3, 6.8, 8.2], 'outro': [1.0, 2.4, 3.6, 5.2, 7.0]}
for k, offs in pops.items():
    for o in offs: pop(tr, S[k] + o, 0.1)
for k in ['i6', 'i7', 'i8', 's3', 's4']: ding(tr, S[k] + {'i6': 6.0, 'i7': 6.6, 'i8': 5.8, 's3': 6.0, 's4': 3.6}[k], 0.12)
ding(tr, S['outro'] + 10.0, 0.18)
tr.save(sys.argv[1])
