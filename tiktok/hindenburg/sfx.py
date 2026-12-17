# Soundeffekte "Hindenburg" – nur klar erkennbare Effekte
import sys, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from sfxlib import *
from sfxlib import T as T_
T = dict(mai=0, marg=2.3, titanic=5.0, atlantic=7.69, gas=9.82, brennbar=11.95, storm=13.39, lake=14.9, winkt=16.31,
         flacker=18.04, feuer=19.81, crash=22.26, jump=24.99, survive=27.45, end=31.42, out=36.5)
tr = Track(T['out'])
sub_drop(tr, T['brennbar'] + 0.05, 0.1)
for k in (0.0, 0.9): boom(tr, T['storm'] + k + 0.05, 0.12, 1.2)                    # Donner zu den Blitzen
for i in range(3): pop(tr, T['flacker'] + 0.3 + i * 0.35, 0.04)                       # Knistern der ersten Flamme
boom(tr, T['feuer'] + 0.05, 0.22, 2.5)                                                # Feuerball
boom(tr, T['crash'] + 2.2, 0.18, 2.0)                                                 # Aufprall
heartbeat(tr, T['jump'], T['survive'], 110, 0.09)
for i in range(10): pop(tr, T['survive'] + 0.1 + i * 0.14, 0.025)                    # Punkte leuchten auf
ding(tr, T['survive'] + 1.6, 0.07)
sub_drop(tr, T['end'] + 0.1, 0.1)
for k2 in [k2 for k2 in T if k2 not in ('mai', 'out')]: whoosh_in(tr, T[k2] + 0.03, 0.28, 0.05)
tr.save(sys.argv[1] if len(sys.argv) > 1 else 'sfx.wav')
