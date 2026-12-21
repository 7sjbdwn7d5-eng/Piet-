# Soundeffekte "Everest" – nur klar erkennbare Effekte
import sys, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from sfxlib import *
from sfxlib import T as T_
T = dict(nepal=0, pemba=3.1, ziel=5.93, schlepp=8.29, spalte=11.51, todes=12.73, qual=14.83, gipfel=16.6, namen=19.93,
         hoehe=22.2, viertel=25.4, foto=27.33, kein=29.33, end=32.2, out=38.0)
tr = Track(T['out'])
for i in range(10): tr.add(T['schlepp'] + 0.1 + i * 0.32, filt(noise(0.08), 1500, 6000) * np.hanning(int(0.08 * SR)), 0.05)  # Schritte im Schnee
for i in range(4): tr.add(T['spalte'] + 0.1 + i * 0.3, np.sin(2 * np.pi * 1400 * T_(0.05)) * np.exp(-T_(0.05) * 60), 0.04)   # Leiter klappert
heartbeat(tr, T['todes'], T['gipfel'], 115, 0.09)
for i in range(4): tr.add(T['qual'] + 0.3 + i * 0.45, fade(filt(noise(0.35), 300, 2500), 0.1, 0.2), 0.04)               # Atmen in die Maske
ding(tr, T['gipfel'] + 0.2, 0.09)
tick_fast(tr, T['viertel'] + 0.1, T['foto'] - 0.1, 6, 10, 0.05)
tr.add(T['foto'] + 0.02, np.concatenate([filt(noise(0.03), 2000, 9000), np.zeros(int(0.04 * SR)), filt(noise(0.05), 1000, 6000)]), 0.12)  # Kamera-Auslöser
sub_drop(tr, T['kein'] + 0.1, 0.09)
sub_drop(tr, T['end'] + 0.1, 0.1)
for k2 in [k2 for k2 in T if k2 not in ('nepal', 'out')]: whoosh_in(tr, T[k2] + 0.03, 0.28, 0.05)
tr.save(sys.argv[1] if len(sys.argv) > 1 else 'sfx.wav')
