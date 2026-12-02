# Soundeffekte "Ein Tag als Samurai" – nur klar erkennbare Effekte
import sys, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from sfxlib import *
from sfxlib import T as T_
T = dict(edo=0, hiroshi=1.75, peace=3.28, office=6.81, lord=9.10, rice=12.62, koku=14.93, swords=18.35,
         hair=21.95, callig=24.19, tea=25.6, both=26.58, end=30.14, out=36.0)
tr = Track(T['out'])


def gong(t0, f=110, d=2.5, g=0.12):
    tt = T_(d); x = sum(np.sin(2 * np.pi * f * m * tt) * np.exp(-tt * (1.2 + m)) / m for m in (1, 2.4, 3.9, 5.4)); tr.add(t0, x, g)


def shing(t0, g=0.12):   # Schwert ziehen
    d = 0.7; tt = T_(d); tr.add(t0, filt(noise(d), 3000, 12000) * np.exp(-tt * 4) + 0.3 * np.sin(2 * np.pi * 2400 * tt) * np.exp(-tt * 6), g)


def thud(t0, g=0.12):
    d = 0.25; tt = T_(d); tr.add(t0, np.sin(2 * np.pi * 70 * tt) * np.exp(-tt * 18), g)


gong(0.05)
ding(tr, T['hiroshi'] + 0.2, 0.08)
for i in range(4): bird(tr, T['peace'] + 0.4 + i * 0.7, 0.04)
for i in range(10): tr.add(T['office'] + 0.4 + i * 0.22, filt(noise(0.06), 2500, 8000) * np.hanning(int(0.06 * SR)), 0.04)   # Pinsel
gong(T['lord'] + 0.2, 220, 1.2, 0.06)
for i in range(6): thud(T['rice'] + i * 0.3, 0.14)
pop(tr, T['koku'] + 0.3, 0.1)
shing(T['swords'] + 1.5)
ding(tr, T['hair'] + 0.4, 0.07)
for i in range(6): tr.add(T['callig'] + 0.2 + i * 0.2, filt(noise(0.1), 2000, 7000) * np.hanning(int(0.1 * SR)), 0.04)
for i in range(14): tr.add(T['tea'] + 0.1 + i * 0.07, filt(noise(0.05), 1500, 6000) * np.hanning(int(0.05 * SR)), 0.04)   # Bambusbesen
gong(T['end'] + 0.1, 98, 3.0, 0.13)
for k2 in [k2 for k2 in T if k2 not in ('edo', 'out')]: whoosh_in(tr, T[k2] + 0.03, 0.28, 0.06)
tr.save(sys.argv[1] if len(sys.argv) > 1 else 'sfx.wav')
