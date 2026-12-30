# Soundeffekte "Brüder Wright" – nur klar erkennbare Effekte
import sys, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from sfxlib import *
from sfxlib import T as T_
T = dict(titel=0, sam=3.69, brueder=6.47, wilbur=9.34, flyer=11.36, wind=14.06, orville=16.42, motor=18.38, abheben=19.91,
         zwoelf=21.75, meter=23.44, erste=25.38, wilbur2=27.37, frage=30.54, end=32.99, out=39.5)
tr = Track(T['out'])
for i in range(3): bird(tr, 0.5 + i * 0.8, 0.3 + i * 0.2, 0.04)                         # Möwen am Strand
def putt(t0, t1, rate, g):                                                               # Motor knattert (sichtbar laufende Propeller)
    t = t0
    while t < t1: tr.add(t, filt(noise(0.03), 80, 900) * np.exp(-T_(0.03) * 90), g); t += 1 / rate
putt(T['motor'] + 0.1, T['zwoelf'], 14, 0.07)
putt(T['wilbur2'] + 0.05, T['frage'], 14, 0.04)
for i in range(12): tr.add(T['zwoelf'] + 0.02 + i * (1 / 7), np.sin(2 * np.pi * 3000 * T_(0.02)) * np.exp(-T_(0.02) * 200), 0.05)  # Uhrticken
ding(tr, T['meter'] + 1.4, 0.06)
for i in range(8): tr.add(T['erste'] + 0.1 + i * 0.12, filt(noise(0.03), 1000, 4000) * np.exp(-T_(0.03) * 120), 0.04)  # Klatschen
sub_drop(tr, T['end'] + 0.1, 0.1)
for k2 in [k2 for k2 in T if k2 not in ('titel', 'out')]: whoosh_in(tr, T[k2] + 0.03, 0.28, 0.05)
tr.save(sys.argv[1] if len(sys.argv) > 1 else 'sfx.wav')
