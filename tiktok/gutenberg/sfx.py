# Soundeffekte "Gutenberg" – nur klar erkennbare Effekte
import sys, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from sfxlib import *
from sfxlib import T as T_
T = dict(mainz=0, konrad=2.84, monk=6.12, idee=9.04, guss=10.78, setzen=13.96, farbe=16.47, presse=19.3, bibeln=20.75,
         seite=23.01, brille=24.87, verliert=27.76, end=30.69, out=36.0)
tr = Track(T['out'])
for i in range(6): tr.add(T['monk'] + 0.2 + i * 0.4, fade(filt(noise(0.2), 2500, 8000), 0.02, 0.1), 0.03)   # Feder kratzt
ding(tr, T['idee'] + 0.35, 0.08)
for i in range(9): tr.add(T['guss'] + 0.3 + i * 0.1, np.sin(2 * np.pi * 2400 * T_(0.06)) * np.exp(-T_(0.06) * 60), 0.04)  # Lettern klimpern
for i in range(11): tr.add(T['setzen'] + 0.1 + i * 0.2, np.sin(2 * np.pi * 1800 * T_(0.04)) * np.exp(-T_(0.04) * 80), 0.04)  # Setzen
for i in range(5): tr.add(T['farbe'] + 0.25 + i * 0.52, filt(noise(0.08), 200, 1500) * np.exp(-T_(0.08) * 40), 0.08)  # Farbballen
tr.add(T['presse'] + 0.9, filt(noise(0.25), 80, 600) * np.exp(-T_(0.25) * 12), 0.25)                                  # Presse drückt
for i in range(14): pop(tr, T['bibeln'] + 0.1 + i * 0.13, 0.03)
sub_drop(tr, T['verliert'] + 0.1, 0.1)
sub_drop(tr, T['end'] + 0.1, 0.1)
for k2 in [k2 for k2 in T if k2 not in ('mainz', 'out')]: whoosh_in(tr, T[k2] + 0.03, 0.28, 0.05)
tr.save(sys.argv[1] if len(sys.argv) > 1 else 'sfx.wav')
