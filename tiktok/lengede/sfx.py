# Soundeffekte "Lengede" – nur klar erkennbare Effekte
import sys, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from sfxlib import *
from sfxlib import T as T_
T = dict(lengede=0, heinz=3.17, teich=6.51, flut=8.77, renn=10.6, hohl=12.64, dunkel=15.98, oben=17.73, bohr=19.45,
         treffer=21.51, klopf=24.12, loch=26.23, end=29.54, out=35.0)
tr = Track(T['out'])
boom(tr, T['teich'] + 0.3, 0.2, 2.0)                                                  # Dammbruch
tr.add(T['flut'] + 0.05, fade(filt(noise(1.8), 150, 2500), 0.3, 0.6), 0.10)          # Wasser strömt ein (sichtbar)
for i in range(8): tr.add(T['renn'] + 0.1 + i * 0.25, filt(noise(0.06), 200, 1200) * np.hanning(int(0.06 * SR)), 0.05)  # Schritte
for i in range(16): tr.add(T['bohr'] + 0.05 + i * 0.12, np.sin(2 * np.pi * 180 * T_(0.08)) * np.exp(-T_(0.08) * 25), 0.05)  # Bohrer
boom(tr, T['treffer'] + 0.5, 0.12, 1.0)                                                # Durchbruch
for i in range(3):
    for j in range(3): tr.add(T['klopf'] + 0.2 + i * 0.75 + j * 0.17, np.sin(2 * np.pi * 900 * T_(0.05)) * np.exp(-T_(0.05) * 70) + filt(noise(0.05), 600, 4000) * np.exp(-T_(0.05) * 80), 0.12)  # Klopfzeichen
ding(tr, T['klopf'] + 1.4, 0.08)
heartbeat(tr, T['loch'], T['end'] + 1.0, 95, 0.09)
sub_drop(tr, T['end'] + 0.1, 0.1)
for k2 in [k2 for k2 in T if k2 not in ('lengede', 'out')]: whoosh_in(tr, T[k2] + 0.03, 0.28, 0.05)
tr.save(sys.argv[1] if len(sys.argv) > 1 else 'sfx.wav')
