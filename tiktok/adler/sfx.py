# Soundeffekte "Adler" – nur klar erkennbare Effekte
import sys, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from sfxlib import *
from sfxlib import T as T_
T = dict(titel=0, johann=3.63, adler=6.42, wilson=8.32, geld=11.71, jubel=14.02, dampf=15.54, fahrt=16.75, tempo=18.6,
         staun=21.1, alltag=23.16, anders=25.48, end=28.57, out=34.0)
tr = Track(T['out'])
for i in range(5): tr.add(T['johann'] + 0.2 + i * 0.7, filt(noise(0.15), 300, 3000) * np.exp(-T_(0.15) * 25), 0.07)   # Kohle schaufeln
for i in range(6): tr.add(T['geld'] + 0.9 + i * 0.08, np.sin(2 * np.pi * (2600 + i * 150) * T_(0.15)) * np.exp(-T_(0.15) * 30), 0.04)  # Münzen
for i in range(10): tr.add(T['jubel'] + 0.1 + i * 0.14, filt(noise(0.03), 1000, 4000) * np.exp(-T_(0.03) * 120), 0.05)  # Klatschen
tr.add(T['dampf'] + 0.05, fade(filt(noise(1.1), 2000, 9000), 0.03, 0.6), 0.09)                   # Dampf zischt
x = T_(0.9); tr.add(T['fahrt'] + 0.1, fade(np.sin(2 * np.pi * 880 * x) * 0.6 + np.sin(2 * np.pi * 1320 * x) * 0.3, 0.05, 0.3), 0.04)  # Pfeife
for i in range(12): tr.add(T['fahrt'] + 0.3 + i * 0.3, filt(noise(0.05), 200, 1500) * np.exp(-T_(0.05) * 60), 0.06)  # Schienenstöße
ding(tr, T['tempo'] + 2.0, 0.06)
sub_drop(tr, T['alltag'] + 0.1, 0.08)
sub_drop(tr, T['end'] + 0.1, 0.1)
for k2 in [k2 for k2 in T if k2 not in ('titel', 'out')]: whoosh_in(tr, T[k2] + 0.03, 0.28, 0.05)
tr.save(sys.argv[1] if len(sys.argv) > 1 else 'sfx.wav')
