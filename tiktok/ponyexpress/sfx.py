# Soundeffekte "Pony-Express" – nur klar erkennbare Effekte
import sys, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from sfxlib import *
from sfxlib import T as T_
T = dict(prairie=0, billy=2.6, ride=4.0, letters=5.6, map=7.55, coach=10.3, fast=12.0, trick=14.14, station=14.95, swap=18.0,
         mochila=20.04, paper=21.6, dollar=23.0, lincoln=25.87, rush=27.9, record=30.2, over=32.38, end=34.75, out=38.4)
tr = Track(T['out'])


def hoof(t0, g=0.08):
    d = 0.09; tt = T_(d); tr.add(t0, (np.sin(2 * np.pi * 180 * tt) + filt(noise(d), 300, 2500) * 0.6) * np.exp(-tt * 45), g)


def gallop(t0, t1, g=0.08, rate=0.42):
    for tc in np.arange(t0, t1, rate):
        for k, off in enumerate((0, 0.07, 0.15)): hoof(tc + off, g * (1 - 0.2 * k))


def whinny(t0, g=0.06):
    d = 0.9; tt = T_(d); f = 900 + 400 * np.sin(2 * np.pi * 9 * tt) * np.exp(-tt * 2) - 300 * tt; tr.add(t0, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.hanning(int(d * SR)) * 0.6, g)


gallop(T['ride'], T['letters'], 0.08)
tr.add(T['letters'] + 0.2, filt(noise(0.4), 1500, 7000) * np.hanning(int(0.4 * SR)), 0.06)   # Papier
gallop(T['coach'], T['fast'], 0.04, 0.8)
gallop(T['fast'], T['trick'], 0.1, 0.32)
whinny(T['station'] + 0.6, 0.06)
gallop(T['swap'], T['swap'] + 0.9, 0.06); pop(tr, T['swap'] + 1.0, 0.1)
for i in range(2): tr.add(T['mochila'] + 0.4 + i * 0.25, filt(noise(0.05), 1000, 6000) * np.exp(-T_(0.05) * 60), 0.12)   # Schloss-Klick
tr.add(T['paper'] + 0.2, filt(noise(0.4), 1500, 7000) * np.hanning(int(0.4 * SR)), 0.06)
for i in range(10): tr.add(T['dollar'] + i * 0.12, np.sin(2 * np.pi * 3200 * T_(0.08)) * np.exp(-T_(0.08) * 40), 0.04)   # Münzen
ding(tr, T['lincoln'] + 0.3, 0.07)
gallop(T['rush'], T['record'], 0.1, 0.32)
ding(tr, T['record'] + 0.1, 0.1)
tr.add(T['over'] + 0.2, fade(filt(noise(2.0), 200, 1500), 0.4, 0.8), 0.05)   # Wind
sub_drop(tr, T['end'] + 0.1, 0.1)
for k2 in [k2 for k2 in T if k2 not in ('prairie', 'out')]: whoosh_in(tr, T[k2] + 0.03, 0.28, 0.06)
tr.save(sys.argv[1] if len(sys.argv) > 1 else 'sfx.wav')
