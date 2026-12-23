# Soundeffekte "Krakatau" – nur klar erkennbare Effekte
import sys, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from sfxlib import *
from sfxlib import T as T_
T = dict(java=0, siti=2.91, rauch=5.43, explo=7.77, knall=11.34, meer=14.63, welle=15.78, renn=19.92, opfer=22.75,
         insel=25.47, himmel=27.62, auftauch=30.77, end=34.89, out=39.5)
tr = Track(T['out'])
for i in range(3): bird(tr, 0.6 + i * 0.7, 0.3 + i * 0.2, 0.04)                       # Vögel am Strand
boom(tr, T['explo'] + 0.02, 0.35, 3.0)                                               # Explosion
for i in range(4): boom(tr, T['knall'] + 0.1 + i * 0.75, 0.05, 0.6)                  # Schallwellen (Ringe)
tr.add(T['welle'] + 0.2, fade(filt(noise(3.6), 80, 1800), 1.2, 0.6), 0.14)           # anrollende Welle (sichtbar)
for i in range(10): tr.add(T['renn'] + 0.1 + i * 0.25, filt(noise(0.06), 200, 1200) * np.hanning(int(0.06 * SR)), 0.05)  # Schritte
heartbeat(tr, T['renn'], T['opfer'], 120, 0.08)
sub_drop(tr, T['insel'] + 0.4, 0.09)
for i in range(6): tr.add(T['auftauch'] + 0.3 + i * 0.5, fade(filt(noise(0.12), 300, 2000), 0.01, 0.08), 0.05)  # Blubbern
sub_drop(tr, T['end'] + 0.1, 0.1)
for k2 in [k2 for k2 in T if k2 not in ('java', 'out')]: whoosh_in(tr, T[k2] + 0.03, 0.28, 0.05)
tr.save(sys.argv[1] if len(sys.argv) > 1 else 'sfx.wav')
