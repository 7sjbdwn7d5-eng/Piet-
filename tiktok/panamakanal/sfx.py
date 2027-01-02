# Soundeffekte "Panamakanal" – nur klar erkennbare Effekte
import sys, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from sfxlib import *
from sfxlib import T as T_
T = dict(titel=0, winston=2.43, projekt=4.6, karte=6.95, ozeane=11.07, dynamit=13.09, bagger=16.24, rutsch=18.86, monate=21.19,
         schiff=23.3, schleuse=27.1, franzosen=29.95, end=33.73, out=38.5)
tr = Track(T['out'])
x = T_(0.8); tr.add(0.6, fade(np.sin(2 * np.pi * 880 * x) * 0.6 + np.sin(2 * np.pi * 1320 * x) * 0.3, 0.05, 0.3), 0.03)  # Zugpfeife (Zug im Bild)
tr.add(T['dynamit'] + 0.1, fade(filt(noise(0.9), 3000, 8000), 0.02, 0.2), 0.03)              # Zündschnur zischt
boom(tr, T['dynamit'] + 1.0, 0.35, 2.2)                                                      # Sprengung
for i in range(4): tr.add(T['bagger'] + 0.3 + i * 0.7, filt(noise(0.2), 100, 1200) * np.exp(-T_(0.2) * 15), 0.07)  # Schaufel kippt Gestein
tr.add(T['rutsch'] + 0.1, fade(filt(noise(1.8), 60, 700), 0.2, 0.8), 0.12)                   # Hang rutscht
x = T_(1.5); tr.add(T['schiff'] + 0.5, fade((np.sin(2 * np.pi * 110 * x) + 0.5 * np.sin(2 * np.pi * 165 * x)) * 0.5, 0.15, 0.4), 0.06)  # Schiffshorn
tr.add(T['schleuse'] + 0.1, fade(filt(noise(2.2), 100, 1000), 0.3, 0.8), 0.05)               # Wasser strömt in die Schleuse
sub_drop(tr, T['franzosen'] + 0.1, 0.08)
def buzz(t0, d, g): x = T_(d); tr.add(t0, np.sin(2 * np.pi * (600 + 40 * np.sin(2 * np.pi * 7 * x)) * x) * fade(np.ones_like(x), 0.1, 0.3), g)
buzz(T['end'] + 0.3, 2.0, 0.02)                                                              # Mückensurren (Mücken im Bild)
sub_drop(tr, T['end'] + 0.1, 0.1)
for k2 in [k2 for k2 in T if k2 not in ('titel', 'out')]: whoosh_in(tr, T[k2] + 0.03, 0.28, 0.05)
tr.save(sys.argv[1] if len(sys.argv) > 1 else 'sfx.wav')
