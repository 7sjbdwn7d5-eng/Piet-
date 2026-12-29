# Soundeffekte "Mondlandung" – nur klar erkennbare Effekte
import sys, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from sfxlib import *
from sfxlib import T as T_
T = dict(titel=0, ray=3.94, erde=7.89, eagle=10.0, alarm=12.86, computer=15.36, frage=17.56, weiter=19.03, tank=21.39,
         dreissig=23.04, landung=25.35, gelandet=26.99, jubel=28.35, end=30.07, out=37.0)
tr = Track(T['out'])
def beep(t0, f=1200, d=0.12, g=0.05): x = T_(d); tr.add(t0, np.sin(2 * np.pi * f * x) * fade(np.ones_like(x), 0.005, 0.02), g)
for i in range(4): beep(T['ray'] + 0.5 + i * 0.9, 1500, 0.06, 0.03)                     # Funk-Piepser (Quindar)
for i in range(8): beep(T['alarm'] + 0.2 + i * 0.25, 900 if i % 2 else 700, 0.15, 0.05)  # Alarmton (blinkt sichtbar)
for i in range(4): beep(T['computer'] + 0.2 + i * 0.5, 2000, 0.05, 0.03)                # Tastendrücke
ding(tr, T['weiter'] + 0.2, 0.06)
tick_fast(tr, T['dreissig'] + 0.05, T['landung'] - 0.1, 3, 3, 0.05)  # Countdown-Ticks
pop(tr, T['landung'] + 0.15, 0.06)                                                       # Aufsetzen
for i in range(14): tr.add(T['jubel'] + 0.05 + i * 0.1, filt(noise(0.03), 1000, 4000) * np.exp(-T_(0.03) * 120), 0.05)  # Klatschen
sub_drop(tr, T['end'] + 0.1, 0.1)
for k2 in [k2 for k2 in T if k2 not in ('titel', 'out')]: whoosh_in(tr, T[k2] + 0.03, 0.28, 0.05)
tr.save(sys.argv[1] if len(sys.argv) > 1 else 'sfx.wav')
