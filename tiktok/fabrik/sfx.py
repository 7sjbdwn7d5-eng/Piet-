# Soundeffekte "Kind in der Fabrik" – nur klar erkennbare Effekte
import sys, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from sfxlib import *
from sfxlib import T as T_
T = dict(city=0, emily=2.76, clock=4.0, mill=5.6, hours=7.7, week=9.0, late=10.8, fine=11.95, under=13.28, danger=15.0,
         fluff=16.6, piecer=18.25, knot=19.6, clock2=20.95, tired=22.8, law=23.75, nine=25.6, free=27.5, end=29.39, out=36.0)
tr = Track(T['out'])


def bell(t0, g=0.1):
    d = 1.8; tt = T_(d); tr.add(t0, sum(np.sin(2 * np.pi * f * tt) * np.exp(-tt * k) for f, k in ((660, 2), (1320, 3), (1980, 4))), g)


def clack(t0, g=0.05):
    d = 0.06; tt = T_(d); tr.add(t0, filt(noise(d), 800, 4000) * np.exp(-tt * 60), g)


def tick(t0, t1, step=0.5, g=0.05):
    for tc in np.arange(t0, t1, step): tr.add(tc, filt(noise(0.02), 3000, 9000) * np.hanning(int(0.02 * SR)), g)


def machines(t0, t1, g=0.04, rate=0.21):
    for tc in np.arange(t0, t1, rate): clack(tc, g)


bell(T['clock'] + 0.8, 0.12); bell(T['clock'] + 1.1, 0.1)
machines(T['mill'], T['hours'], 0.04)
tick(T['hours'], T['week'], 0.08, 0.05)
for i in range(6): tr.add(T['week'] + 0.05 + i * 0.15, filt(noise(0.07), 1500, 6000) * np.hanning(int(0.07 * SR)), 0.07)   # Kreuze
for i in range(6): tr.add(T['late'] + i * 0.18, filt(noise(0.06), 300, 2000) * np.hanning(int(0.06 * SR)), 0.07)   # Schritte
crack(tr, T['fine'] + 0.3, 0.1)
machines(T['under'], T['piecer'], 0.06, 0.18)
heartbeat(tr, T['danger'], T['fluff'], 120, 0.12)
machines(T['piecer'], T['clock2'], 0.04)
pop(tr, T['knot'] + 0.9, 0.1)
tick(T['clock2'], T['tired'], 0.06, 0.04)
ding(tr, T['law'] + 0.3, 0.08)
ding(tr, T['nine'] + 0.1, 0.1)
sub_drop(tr, T['end'] + 0.1, 0.1)
for k2 in [k2 for k2 in T if k2 not in ('city', 'out')]: whoosh_in(tr, T[k2] + 0.03, 0.28, 0.06)
tr.save(sys.argv[1] if len(sys.argv) > 1 else 'sfx.wav')
