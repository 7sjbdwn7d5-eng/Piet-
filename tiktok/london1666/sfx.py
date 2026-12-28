# Soundeffekte "London 1666" – nur klar erkennbare Effekte
import sys, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from sfxlib import *
from sfxlib import T as T_
T = dict(titel=0, mary=4.41, baeckerei=6.53, gassen=10.12, wind=12.33, themse=15.2, brennt=17.3, pauls=19.13, karte=21.3,
         spreng=23.71, leer=26.73, obdach=29.01, end=31.41, out=38.5)
tr = Track(T['out'])
ding(tr, 0.6, 0.04)                                                                    # Kirchenglocke (Uhr schlägt eins)
sub_drop(tr, T['mary'] + 0.1, 0.06)
for t0 in (T['baeckerei'] + 0.4, T['wind'] + 0.2, T['brennt'] + 0.1, T['pauls'] + 0.2):   # sichtbares Feuer auflodern
    tr.add(t0, fade(filt(noise(0.9), 200, 3000), 0.05, 0.6), 0.07)
for i in range(4): tr.add(T['themse'] + 0.2 + i * 0.5, fade(filt(noise(0.3), 150, 900), 0.05, 0.2), 0.05)  # Ruderschläge
boom(tr, T['spreng'] + 1.2, 0.3, 2.0)                                                  # Sprengung
heartbeat(tr, T['obdach'], T['end'], 80, 0.06)
sub_drop(tr, T['end'] + 0.1, 0.1)
for k2 in [k2 for k2 in T if k2 not in ('titel', 'out')]: whoosh_in(tr, T[k2] + 0.03, 0.28, 0.05)
tr.save(sys.argv[1] if len(sys.argv) > 1 else 'sfx.wav')
