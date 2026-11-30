# Soundeffekte Klausur-Video – dezent: Wisch bei Szenenwechsel, Pop bei Ergebnissen
import sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from sfxlib import *
L = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lines.json')))
d = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else None
tr = Track(float(sys.argv[2]))
for i, l in enumerate(L):
    if i: whoosh_in(tr, l[0] + 0.03, 0.3, 0.07)
    if d: ding(tr, l[0] + d['dur'][i] * 0.8, 0.08)
tr.save(sys.argv[1])
