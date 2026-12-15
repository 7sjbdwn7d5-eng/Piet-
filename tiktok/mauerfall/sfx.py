# Soundeffekte "Mauerfall" – nur klar erkennbare Effekte
import sys, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from sfxlib import *
from sfxlib import T as T_
T = dict(berlin=0, katrin=3.6, wall=5.05, tv=7.7, pk=9.09, ask=11.8, papers=13.75, sofort=15.8,
         crowd=17.6, guards=20.96, gate=22.85, hug=25.43, katrin2=26.67, mistake=28.11, end=29.51, out=34.0)
tr = Track(T['out'])
tr.add(T['tv'] + 0.1, fade(filt(noise(0.4), 2000, 8000), 0.02, 0.2), 0.04)        # TV einschalten (Rauschen)
for i in range(4): tr.add(T['pk'] + 0.2 + i * 0.25, np.sin(2 * np.pi * 1200 * T_(0.05)) * np.exp(-T_(0.05) * 60), 0.03)  # Kamera-Klicks
for i in range(5): tr.add(T['papers'] + 0.1 + i * 0.3, fade(filt(noise(0.18), 1500, 7000), 0.01, 0.1), 0.05)   # Papierrascheln
sub_drop(tr, T['sofort'] + 0.1, 0.1)
for i in range(6): tr.add(T['crowd'] + 0.2 + i * 0.25, filt(noise(0.06), 200, 1200) * np.hanning(int(0.06 * SR)), 0.05)  # Schritte
heartbeat(tr, T['guards'], T['gate'], 105, 0.09)
tr.add(T['gate'] + 0.5, fade(filt(noise(0.8), 200, 1500), 0.05, 0.3), 0.07)       # Schlagbaum
ding(tr, T['gate'] + 1.2, 0.08)
for i in range(10): pop(tr, T['hug'] + 0.1 + i * 0.13, 0.03)                        # Sektkorken/Freude
sub_drop(tr, T['end'] + 0.1, 0.1)
for k2 in [k2 for k2 in T if k2 not in ('berlin', 'out')]: whoosh_in(tr, T[k2] + 0.03, 0.28, 0.05)
tr.save(sys.argv[1] if len(sys.argv) > 1 else 'sfx.wav')
