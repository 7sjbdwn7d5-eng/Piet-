# Soundeffekte "Rettung aus der Höhle" – nur klar erkennbare Effekte
import sys, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from sfxlib import *
from sfxlib import T as T_
T = dict(jungle=0, team=2.57, cave=4.9, rain=7.03, water=8.67, dark=11.45, camp=13.16, mali=14.83, pot=16.3,
         divers=17.94, map=20.2, alive=22.8, tunnel=23.73, tanks=26.15, boys=28.96, end=30.98, out=35.0)
tr = Track(T['out'])
def kick(t0, g=0.08):
    tt = T_(0.15); tr.add(t0, np.sin(2 * np.pi * 110 * tt * (1 - tt * 2)) * np.exp(-tt * 30), g)
def bubbles(t0, n=8, g=0.04):
    for i in range(n): f = 500 + (i * 137) % 600; tt = T_(0.06); tr.add(t0 + i * 0.13, np.sin(2 * np.pi * f * tt * (1 + tt * 8)) * np.exp(-tt * 40), g)
kick(T['team'] + 0.3); kick(T['team'] + 1.1)
tr.add(T['rain'], fade(stereo(filt(noise(T['camp'] - T['rain']), 800, 6000), 0.03), 0.3, 0.5), 0.05)   # Regen
boom(tr, T['rain'] + 0.4, 0.08, 1.0)                                                                     # Donner
tr.add(T['water'] + 0.2, fade(filt(noise(2.5), 100, 900), 0.4, 0.8), 0.07)                             # Wasser rauscht
for i in range(4): tr.add(T['dark'] + 0.3 + i * 0.6, filt(noise(0.05), 2000, 6000) * np.hanning(int(0.05 * SR)), 0.04)  # Tropfen
tr.add(T['pot'] + 0.1, fade(filt(noise(1.6), 2000, 7000), 0.2, 0.4), 0.04)                             # Brutzeln
bubbles(T['divers'] + 0.1, 12, 0.05)
ding(tr, T['alive'] + 0.1, 0.1)
bubbles(T['tunnel'] + 0.2, 8, 0.04)
sub_drop(tr, T['tanks'] + 0.1, 0.1)
heartbeat(tr, T['boys'], T['end'], 95, 0.09)
bubbles(T['end'] + 0.5, 10, 0.04)
for k2 in [k2 for k2 in T if k2 not in ('jungle', 'out', 'tanks')]: whoosh_in(tr, T[k2] + 0.03, 0.28, 0.05)
tr.save(sys.argv[1] if len(sys.argv) > 1 else 'sfx.wav')
