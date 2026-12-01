# Soundeffekte "Ein Tag als Wikinger" – nur klar erkennbare Effekte
import sys, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from sfxlib import *
from sfxlib import T as T_
T = dict(fjord=0, sigrid=2.3, farm=3.8, farmers=6.94, fish=8.45, summer=10.9, ulf=13.54, ship=15.3, river=16.95,
         horns=19.15, never=20.4, opera=21.5, bath=25.29, comb=26.6, sigrid2=29.2, end=31.2, out=37.2)
tr = Track(T['out'])


def waves(t0, t1, g=0.08):
    d = t1 - t0; tt = T_(d); tr.add(t0, fade(stereo(filt(noise(d), 150, 1500) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.25 * tt) ** 2), 0.03), 0.5, 0.5), g)


def baa(t0, g=0.08):
    d = 0.45; tt = T_(d); f = 380 + 40 * np.sin(2 * np.pi * 7 * tt); tr.add(t0, np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.6 + 0.4 * np.sin(2 * np.pi * 9 * tt)) * np.hanning(int(d * SR)), g, 0.6)


def horn(t0, d=1.4, g=0.12):
    tt = T_(d); tr.add(t0, fade(np.sin(2 * np.pi * 140 * tt) + 0.5 * np.sin(2 * np.pi * 280 * tt) + 0.2 * np.sin(2 * np.pi * 420 * tt), 0.2, 0.4), g)


waves(0, T['farmers'], 0.08); for_ = [bird(tr, x, 0.6, 0.05) for x in (0.5, 1.4, 3.0)]
baa(T['farm'] + 0.5); baa(T['farm'] + 1.8, 0.06)
for i in range(4): tr.add(T['farmers'] + 0.3 + i * 0.35, filt(noise(0.12), 1500, 7000) * np.hanning(int(0.12 * SR)), 0.1)   # Sichel
waves(T['fish'], T['ulf'], 0.08); pop(tr, T['fish'] + 1.0, 0.12)
horn(T['ulf'] + 0.2)
waves(T['ship'], T['horns'], 0.1)
for i in range(6): tr.add(T['ship'] + 0.3 + i * 0.5, filt(noise(0.18), 300, 2000) * np.hanning(int(0.18 * SR)), 0.1)   # Ruderschläge
crack(tr, T['never'] + 0.1, 0.2)
for i, f in enumerate([523, 659, 784, 1047]): tr.add(T['opera'] + 0.3 + i * 0.35, np.sin(2 * np.pi * f * T_(0.6)) * np.exp(-T_(0.6) * 3) * np.hanning(int(0.6 * SR)) ** 0.3, 0.08)
tr.add(T['bath'] + 0.2, fade(filt(noise(1.0), 400, 3000), 0.2, 0.4), 0.1)   # Plätschern
for i in range(8): tr.add(T['sigrid2'] + 0.3 + i * 0.2, filt(noise(0.08), 3000, 9000) * np.hanning(int(0.08 * SR)), 0.05)   # Kämmen
waves(T['end'], T['out'], 0.07); horn(T['end'] + 0.3, 1.6, 0.08)
for k2 in [k2 for k2 in T if k2 not in ('fjord', 'out')]: whoosh_in(tr, T[k2] + 0.03, 0.28, 0.06)
tr.save(sys.argv[1] if len(sys.argv) > 1 else 'sfx.wav')
