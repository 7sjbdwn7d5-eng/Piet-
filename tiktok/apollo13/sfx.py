# Soundeffekte "Apollo 13" – nur klar erkennbare Effekte
import sys, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from sfxlib import *
from sfxlib import T as T_
T = dict(houston=0, tom=3.1, fly=4.95, radio=6.98, shock=8.9, boom=10.2, cancel=12.49, crew=14.3, stack=15.7, lifeboat=17.05,
         co2=18.13, team=19.6, square=21.3, filter=22.5, reentry=23.85, silence=25.5, chutes=27.4, cheer=28.6, end=29.79, out=35.2)
tr = Track(T['out'])


def quindar(t0, g=0.06):
    tt = T_(0.25); tr.add(t0, np.sin(2 * np.pi * 2525 * tt) * np.hanning(int(0.25 * SR)) ** 0.3, g)


def beep(t0, f=1000, d=0.15, g=0.08):
    tt = T_(d); tr.add(t0, np.sign(np.sin(2 * np.pi * f * tt)) * 0.4 * np.hanning(int(d * SR)) ** 0.2, g)


def rumble(t0, t1, g=0.06):
    d = t1 - t0; tr.add(t0, fade(stereo(filt(noise(d), 40, 400), 0.02), 0.3, 0.4), g)


for i in range(6): beep(T['houston'] + 0.4 + i * 0.9, 1800, 0.05, 0.03)   # Konsolen-Piepen
quindar(T['radio'] + 0.05); tr.add(T['radio'] + 0.3, fade(filt(noise(1.2), 300, 3000), 0.1, 0.3), 0.04)   # Funkrauschen
quindar(T['radio'] + 1.6)
boom(tr, T['boom'] + 0.02, 0.35) if 'boom' in globals() else sub_drop(tr, T['boom'], 0.4)
for i in range(5): beep(T['boom'] + 0.4 + i * 0.35, 900, 0.18, 0.07)   # Master Alarm
crack(tr, T['cancel'] + 0.05, 0.12)
ding(tr, T['stack'] + 0.4, 0.07)
for i in range(6): beep(T['co2'] + 0.2 + i * 0.3, 700, 0.12, 0.06)
for i in range(4): tr.add(T['team'] + 0.4 + i * 0.35, filt(noise(0.25), 1500, 7000) * np.hanning(int(0.25 * SR)), 0.06)   # Klebeband
tr.add(T['square'] + 0.8, np.sin(2 * np.pi * 120 * T_(0.25)) * np.exp(-T_(0.25) * 15), 0.15)   # passt nicht
pop(tr, T['filter'] + 0.4, 0.1)
rumble(T['reentry'], T['silence'] + 0.2, 0.1)
tr.add(T['silence'] + 0.1, fade(filt(noise(1.6), 500, 5000), 0.1, 0.6), 0.03)   # Rauschen
quindar(T['chutes'] + 0.05, 0.08); ding(tr, T['chutes'] + 0.2, 0.08)
for i in range(20): tr.add(T['cheer'] + 0.05 + i * 0.05, filt(noise(0.05), 1000, 6000) * np.hanning(int(0.05 * SR)), 0.05)   # Applaus
sub_drop(tr, T['end'] + 0.1, 0.1)
for k2 in [k2 for k2 in T if k2 not in ('houston', 'out')]: whoosh_in(tr, T[k2] + 0.03, 0.28, 0.06)
tr.save(sys.argv[1] if len(sys.argv) > 1 else 'sfx.wav')
