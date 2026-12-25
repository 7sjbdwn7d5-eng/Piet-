# Soundeffekte "Penicillin" – nur klar erkennbare Effekte
import sys, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from sfxlib import *
from sfxlib import T as T_
T = dict(london=0, tom=3.36, fleming=7.54, tisch=9.84, schale=12.9, tot=15.89, name=18.73, schimmel=20.93, leben=23.09,
         nichts=25.84, zehn=28.08, end=30.8, out=36.0)
tr = Track(T['out'])
for i in range(2): tr.add(0.8 + i * 0.5, np.sin(2 * np.pi * 420 * T_(0.25)) * np.exp(-T_(0.25) * 8), 0.04)  # Bus-Hupe
for i in range(6): tr.add(T['tom'] + 0.1 + i * 0.5, filt(noise(0.06), 200, 1200) * np.hanning(int(0.06 * SR)), 0.05)  # Schritte
def clink(t0, f=2400): tr.add(t0, np.sin(2 * np.pi * f * T_(0.4)) * np.exp(-T_(0.4) * 12), 0.05)
clink(T['tisch'] + 0.4); clink(T['tisch'] + 0.9, 2900)                                # Glasschalen klirren
ding(tr, T['schale'] + 0.7, 0.06)                                                      # Schimmel taucht auf
pop(tr, T['tot'] + 0.3, 0.06)
ding(tr, T['name'] + 0.3, 0.06)
heartbeat(tr, T['leben'] + 0.2, T['nichts'], 72, 0.06)
sub_drop(tr, T['nichts'] + 0.1, 0.08)
tick_fast(tr, T['zehn'] + 0.1, T['zehn'] + 2.3, 4, 10, 0.05)  # Kalenderblätter
sub_drop(tr, T['end'] + 0.1, 0.1)
for k2 in [k2 for k2 in T if k2 not in ('london', 'out')]: whoosh_in(tr, T[k2] + 0.03, 0.28, 0.05)
tr.save(sys.argv[1] if len(sys.argv) > 1 else 'sfx.wav')
