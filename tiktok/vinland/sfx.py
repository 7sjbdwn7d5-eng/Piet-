# Soundeffekte "Vinland" – nur klar erkennbare Effekte
import sys, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from sfxlib import *
from sfxlib import T as T_
T = dict(groen=0, ragna=2.15, schiff=3.43, meer=6.08, land=8.47, haus=11.59, baum=13.54, karte=16.25, vinland=19.78,
         fremde=22.34, tausch=26.07, streit=27.58, leer=29.14, end=31.88, out=37.0)
tr = Track(T['out'])
for i in range(3): tr.add(T['meer'] + 0.2 + i * 0.8, fade(filt(noise(0.7), 200, 1500), 0.25, 0.35), 0.06)   # Wellen gegen den Rumpf
for i in range(3): bird(tr, T['land'] + 0.4 + i * 0.5, 0.3 + i * 0.2, 0.05)                               # Möwen über der Küste
for i in range(4): tr.add(T['baum'] + 0.25 + i * 0.9, filt(noise(0.07), 600, 4000) * np.exp(-T_(0.07) * 45), 0.12)  # Axthiebe
ding(tr, T['karte'] + 1.4, 0.07)
sub_drop(tr, T['fremde'] + 0.1, 0.08)
heartbeat(tr, T['streit'], T['leer'], 105, 0.09)
sub_drop(tr, T['end'] + 0.1, 0.1)
for k2 in [k2 for k2 in T if k2 not in ('groen', 'out')]: whoosh_in(tr, T[k2] + 0.03, 0.28, 0.05)
tr.save(sys.argv[1] if len(sys.argv) > 1 else 'sfx.wav')
