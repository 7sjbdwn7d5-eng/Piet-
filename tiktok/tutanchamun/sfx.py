# Soundeffekte "Tutanchamuns Grab" – nur klar erkennbare Effekte
import sys, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from sfxlib import *
from sfxlib import T as T_
T = dict(desert=0, ali=3.1, dig=4.8, carter=6.8, years=8.4, last=10.2, step=11.75, stairs=13.46, door=15.0, candle=16.6,
         ask=18.9, wonder=20.25, treasure=21.95, count=24.05, sarc=25.92, mask=27.5, gold=29.1, end=31.13, out=36.6)
tr = Track(T['out'])


def shovel(t0, g=0.07):
    d = 0.25; tt = T_(d); tr.add(t0, filt(noise(d), 400, 3000) * np.exp(-tt * 12) + 0.3 * np.sin(2 * np.pi * 900 * tt) * np.exp(-tt * 30), g)


def shimmer(t0, d=1.5, g=0.05):
    for i, f in enumerate([1568, 2093, 2637, 3136, 2349]): tr.add(t0 + i * 0.12, np.sin(2 * np.pi * f * T_(0.5)) * np.exp(-T_(0.5) * 5), g)


def stone(t0, g=0.12):
    d = 1.2; tr.add(t0, fade(filt(noise(d), 60, 500), 0.1, 0.4), g)


tr.add(0, fade(stereo(filt(noise(T['ali']), 150, 900), 0.02), 0.5, 0.8), 0.04)   # Wüstenwind
for i in range(6): shovel(T['dig'] + 0.1 + i * 0.32, 0.07)
for i in range(5): shovel(T['years'] + i * 0.35, 0.04)
heartbeat(tr, T['last'], T['step'], 100, 0.09)
ding(tr, T['step'] + 0.2, 0.1)
for i in range(8): tr.add(T['stairs'] + i * 0.18, filt(noise(0.06), 300, 2000) * np.hanning(int(0.06 * SR)), 0.06)   # Schritte
tr.add(T['candle'] + 0.2, fade(filt(noise(0.4), 1500, 6000), 0.02, 0.3), 0.05)   # Streichholz
shimmer(T['wonder'] + 0.1, g=0.06); shimmer(T['treasure'] + 0.2, g=0.05)
for i in range(10): pop(tr, T['count'] + i * 0.12, 0.03)
stone(T['sarc'] + 0.4, 0.14)
shimmer(T['mask'] + 0.2, g=0.06)
ding(tr, T['gold'] + 0.2, 0.08)
sub_drop(tr, T['end'] + 0.1, 0.12)
for k2 in [k2 for k2 in T if k2 not in ('desert', 'out')]: whoosh_in(tr, T[k2] + 0.03, 0.28, 0.06)
tr.save(sys.argv[1] if len(sys.argv) > 1 else 'sfx.wav')
