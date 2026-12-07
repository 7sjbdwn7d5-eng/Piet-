# Soundeffekte "Mönch im Mittelalter" – nur klar erkennbare Effekte
import sys, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from sfxlib import *
from sfxlib import T as T_
T = dict(abbey=0, night=2.1, bell=3.3, anselm=4.75, scrip=6.97, write=8.95, letters=10.55, quill=11.75, galls=13.14, ink=14.8,
         parch=16.85, psst=19.21, signs=20.8, bread=22.2, margin=23.86, back=26.0, real=28.7, end=30.63, out=36.5)
tr = Track(T['out'])


def bell(t0, f=330, g=0.14):
    d = 2.2; tt = T_(d); tr.add(t0, sum(np.sin(2 * np.pi * f * m * tt) * np.exp(-tt * k) / m for m, k in ((1, 1.5), (2.0, 2.5), (2.76, 3.5), (5.4, 5))), g)


def scratch(t0, t1, g=0.04):
    r = np.random.default_rng(int(t0 * 10))
    for tc in np.arange(t0, t1, 0.16): d = r.uniform(0.06, 0.13); tr.add(tc, filt(noise(d), 2500, 9000) * np.hanning(int(d * SR)), g * r.uniform(0.5, 1))


def grind(t0, t1, g=0.05):
    for tc in np.arange(t0, t1, 0.45): tr.add(tc, filt(noise(0.3), 200, 1500) * np.hanning(int(0.3 * SR)), g)


for i, f in enumerate([1, 1, 1]): bell(T['bell'] + 0.2 + i * 0.5, 330, 0.12)
ding(tr, T['anselm'] + 0.2, 0.05)
scratch(T['write'], T['galls'], 0.05)
grind(T['ink'], T['parch'], 0.07)
tr.add(T['psst'] + 0.15, fade(filt(noise(0.6), 2500, 9000), 0.05, 0.3), 0.09)   # Psst
pop(tr, T['bread'] + 0.4, 0.1)
scratch(T['margin'] + 0.1, T['margin'] + 1.5, 0.06)
crack(tr, T['back'] + 0.2, 0.06)
ding(tr, T['real'] + 0.2, 0.08)
bell(T['end'] + 0.1, 220, 0.1)
for k2 in [k2 for k2 in T if k2 not in ('abbey', 'out')]: whoosh_in(tr, T[k2] + 0.03, 0.28, 0.06)
tr.save(sys.argv[1] if len(sys.argv) > 1 else 'sfx.wav')
