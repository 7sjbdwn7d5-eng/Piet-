# Soundeffekte "Gustloff" – nur klar erkennbare Effekte
import sys, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from sfxlib import *
from sfxlib import T as T_
T = dict(ostsee=0, greta=2.95, hafen=7.08, schiff=10.13, voll=11.79, nacht=14.34, torpedo=17.64, kalt=21.07, boot=23.63,
         sinkt=25.75, tote=28.36, titanic=32.62, warum=34.95, end=36.95, out=39.8)
tr = Track(T['out'])
for i in range(8): tr.add(T['greta'] + 0.1 + i * 0.5, filt(noise(0.08), 300, 3000) * np.hanning(int(0.08 * SR)), 0.05)  # Schritte im Schnee
x = T_(1.6); tr.add(T['hafen'] + 0.4, fade((np.sin(2 * np.pi * 110 * x) + 0.5 * np.sin(2 * np.pi * 165 * x)) * 0.5, 0.15, 0.4), 0.06)  # Schiffshorn
boom(tr, T['torpedo'] + 2.2, 0.3, 2.5)                                                 # Torpedo-Einschlag
heartbeat(tr, T['kalt'], T['sinkt'], 110, 0.08)
sub_drop(tr, T['sinkt'] + 0.2, 0.08)
sub_drop(tr, T['end'] + 0.1, 0.1)
for k2 in [k2 for k2 in T if k2 not in ('ostsee', 'out')]: whoosh_in(tr, T[k2] + 0.03, 0.28, 0.05)
tr.save(sys.argv[1] if len(sys.argv) > 1 else 'sfx.wav')
