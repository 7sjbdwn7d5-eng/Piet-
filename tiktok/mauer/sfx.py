# Soundeffekte "Chinesische Mauer" – nur klar erkennbare Effekte
import sys, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from sfxlib import *
from sfxlib import T as T_
T = dict(hills=0, wei=2.94, carry=4.17, climb=5.3, tourists=6.83, snake=8.9, ming=11.2, mortar=12.51, rice=14.75,
         cook=15.6, centuries=17.45, stamp=18.78, bad=20.8, who=22.2, myth=23.78, space=25.3, nope=26.8, end=28.39, out=34.0)
tr = Track(T['out'])


def gong(t0, f=110, d=2.5, g=0.12):
    tt = T_(d); x = sum(np.sin(2 * np.pi * f * m * tt) * np.exp(-tt * (1.2 + m)) / m for m in (1, 2.4, 3.9, 5.4)); tr.add(t0, x, g)


def thud(t0, g=0.12):
    d = 0.25; tt = T_(d); tr.add(t0, np.sin(2 * np.pi * 70 * tt) * np.exp(-tt * 18) + filt(noise(d), 200, 1200) * np.exp(-tt * 25) * 0.4, g)


def step(t0, g=0.05):
    tr.add(t0, filt(noise(0.08), 300, 2500) * np.hanning(int(0.08 * SR)), g)


gong(0.05)
for i in range(5): step(T['carry'] + 0.1 + i * 0.4, 0.07)
tr.add(T['tourists'] + 0.6, filt(noise(0.06), 2000, 8000) * np.exp(-T_(0.06) * 50), 0.15)   # Handy-Klick
gong(T['ming'] + 0.05, 160, 1.4, 0.08)
for i in range(6): tr.add(T['mortar'] + 0.2 + i * 0.32, filt(noise(0.15), 600, 3000) * np.hanning(int(0.15 * SR)), 0.06)   # Kelle
ding(tr, T['rice'] + 0.1, 0.09)
tr.add(T['cook'] + 0.1, fade(filt(noise(1.6), 2000, 7000), 0.2, 0.6), 0.04)   # Zischen
pop(tr, T['centuries'] + 0.9, 0.1)
thud(T['stamp'] + 0.65, 0.2)
crack(tr, T['bad'] + 0.3, 0.15)
heartbeat(tr, T['who'], T['myth'], 110, 0.1)
sub_drop(tr, T['space'] + 0.05, 0.1)
crack(tr, T['nope'] + 0.25, 0.08)
gong(T['end'] + 0.1, 98, 3.0, 0.12)
for k2 in [k2 for k2 in T if k2 not in ('hills', 'out')]: whoosh_in(tr, T[k2] + 0.03, 0.28, 0.06)
tr.save(sys.argv[1] if len(sys.argv) > 1 else 'sfx.wav')
