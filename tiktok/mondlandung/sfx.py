# Soundeffekte "Mondlandung 1969" – nur klar erkennbare Effekte
import sys, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from sfxlib import *
from sfxlib import T as T_
T = dict(date=0, room=3.5, lukas=4.9, eagle=6.34, alarm=8.1, code=9.54, computer=10.38, abort=12.72, houston=13.96,
         window=15.63, boulders=17.0, steer=18.87, flyover=20.1, fuel=21.63, nervous=23.4, sixty=24.4, thirty=26.0,
         dust=27.4, landed=29.55, jump=31.05, end=33.1, out=38.4)
tr = Track(T['out'])


def beep(t0, f=1200, d=0.15, g=0.08):
    tt = T_(d); tr.add(t0, np.sign(np.sin(2 * np.pi * f * tt)) * 0.4 * np.hanning(int(d * SR)) ** 0.2, g)


def quindar(t0, g=0.06):   # typischer NASA-Funkpiep
    tt = T_(0.25); tr.add(t0, np.sin(2 * np.pi * 2525 * tt) * np.hanning(int(0.25 * SR)) ** 0.3, g)


def rumble(t0, t1, g=0.06):
    d = t1 - t0; tr.add(t0, fade(stereo(filt(noise(d), 40, 300), 0.02), 0.3, 0.3), g)


rumble(T['eagle'], T['alarm'] + 1.5, 0.07)
for i in range(8): beep(T['alarm'] + i * 0.4, 1000, 0.18, 0.09)
for i in range(4): beep(T['code'] + i * 0.25, 1500, 0.08, 0.05)
crack(tr, T['abort'] + 0.1, 0.1)
quindar(T['houston'] + 0.05); quindar(T['houston'] + 1.0)
rumble(T['window'], T['fuel'], 0.06)
ding(tr, T['boulders'] + 0.1, 0.07)
heartbeat(tr, T['nervous'], T['dust'], 110, 0.12)
quindar(T['sixty'] + 0.05); quindar(T['thirty'] + 0.05)
rumble(T['dust'], T['dust'] + 1.6, 0.09)
tr.add(T['dust'] + 1.6, np.sin(2 * np.pi * 60 * T_(0.3)) * np.exp(-T_(0.3) * 12), 0.18)   # Aufsetzen
quindar(T['landed'] + 0.05)
for i in range(18): tr.add(T['jump'] + 0.1 + i * 0.06, filt(noise(0.05), 1000, 6000) * np.hanning(int(0.05 * SR)), 0.05)   # Jubel/Applaus
pop(tr, T['jump'] + 0.2, 0.1)
sub_drop(tr, T['end'] + 0.1, 0.1)
for k2 in [k2 for k2 in T if k2 not in ('date', 'out')]: whoosh_in(tr, T[k2] + 0.03, 0.28, 0.06)
tr.save(sys.argv[1] if len(sys.argv) > 1 else 'sfx.wav')
