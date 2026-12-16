# Soundeffekte "Bergmann" – nur klar erkennbare Effekte
import sys, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from sfxlib import *
from sfxlib import T as T_
T = dict(zeche=0, fried=1.13, walk=2.42, tor=4.09, glueck=6.42, korb=7.36, dark=10.5, hack=12.72, pferd=15.1, ponyc=17.58,
         wagen=19.86, nullen=21.71, lampe=24.49, starr=27.45, end=28.73, out=34.0)
tr = Track(T['out'])
for i in range(8): tr.add(T['walk'] + 0.15 + i * 0.4, filt(noise(0.06), 200, 1200) * np.hanning(int(0.06 * SR)), 0.05)   # Schritte
for i in range(3): tr.add(T['korb'] + 0.05 + i * 0.12, np.sin(2 * np.pi * 300 * T_(0.08)) * np.exp(-T_(0.08) * 50), 0.06)  # Glockensignal
sub_drop(tr, T['korb'] + 0.4, 0.12)
for i in range(4): tr.add(T['hack'] + 0.2 + i * 0.9, filt(noise(0.09), 800, 5000) * np.exp(-T_(0.09) * 40), 0.12)  # Hackenschlag
for i in range(8): tr.add(T['pferd'] + 0.1 + i * 0.3, np.sin(2 * np.pi * 900 * T_(0.05)) * np.exp(-T_(0.05) * 70) + filt(noise(0.05), 300, 2000) * np.exp(-T_(0.05) * 60), 0.05)  # Hufe
ding(tr, T['nullen'] + 0.5, 0.06)
sub_drop(tr, T['lampe'] + 1.0, 0.1)
heartbeat(tr, T['starr'], T['end'] + 1.5, 100, 0.1)
sub_drop(tr, T['end'] + 0.1, 0.1)
for k2 in [k2 for k2 in T if k2 not in ('zeche', 'out')]: whoosh_in(tr, T[k2] + 0.03, 0.28, 0.05)
tr.save(sys.argv[1] if len(sys.argv) > 1 else 'sfx.wav')
