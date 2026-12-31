# Soundeffekte "Sturmflut" – nur klar erkennbare Effekte
import sys, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from sfxlib import *
from sfxlib import T as T_
T = dict(titel=0, erika=3.84, orkan=7.2, elbe=8.88, deich=11.38, strasse=13.7, dach=16.03, karte=17.63, tote=20.25,
         heli=22.71, erika2=25.85, mann=28.02, kanzler=31.67, end=33.5, out=37.5)
tr = Track(T['out'])
tr.add(T['orkan'] + 0.1, fade(filt(noise(1.6), 300, 2500), 0.2, 0.6), 0.08)              # Orkanböe (sichtbare Windlinien, Gischt)
boom(tr, T['deich'] + 0.5, 0.2, 2.0)                                                     # Deich bricht
tr.add(T['deich'] + 0.7, fade(filt(noise(1.6), 100, 1500), 0.1, 0.8), 0.1)                # Wasser schießt durch
tr.add(T['strasse'] + 0.1, fade(filt(noise(2.0), 120, 1200), 0.3, 0.8), 0.06)            # steigendes Wasser
heartbeat(tr, T['dach'], T['karte'] + 0.3, 120, 0.08)
def rotor(t0, t1, g):
    t = t0
    while t < t1: tr.add(t, filt(noise(0.05), 60, 600) * np.exp(-T_(0.05) * 60), g); t += 1 / 9
rotor(T['heli'] + 0.05, T['erika2'], 0.08)                                                 # Hubschrauber-Rotor (sichtbar)
sub_drop(tr, T['mann'] + 0.1, 0.08)
sub_drop(tr, T['end'] + 0.1, 0.1)
for k2 in [k2 for k2 in T if k2 not in ('titel', 'out')]: whoosh_in(tr, T[k2] + 0.03, 0.28, 0.05)
tr.save(sys.argv[1] if len(sys.argv) > 1 else 'sfx.wav')
