# Soundeffekte "Leuchtturmwärter" – nur klar erkennbare Effekte
import sys, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from sfxlib import *
from sfxlib import T as T_
T = dict(sea=0, hinrich=2.3, tower=4.6, sunset=5.83, stairs=7.0, lamp=8.53, lens=10.13, beam=11.5, night=13.12, wick=14.94, clock=15.98, spin=17.37,
         morning=18.82, curtain=20.3, sun=21.64, fire=23.55, storm=24.79, noboat=25.9, alone=27.01, scotland=29.43, island=31.2, empty=32.8, end=34.57, out=38.0)
tr = Track(T['out'])


def wave(t0, d=2.0, g=0.05):
    tr.add(t0, fade(stereo(filt(noise(d), 200, 1500), 0.03), 0.6, 1.0), g)


def step(t0, g=0.06):
    tr.add(t0, filt(noise(0.07), 200, 1500) * np.hanning(int(0.07 * SR)), g)


def tick(t0, g=0.05):
    tt = T_(0.03); tr.add(t0, np.sin(2 * np.pi * 2500 * tt) * np.exp(-tt * 200), g)


for x in (0.2, 2.6, 4.8): wave(x, 2.2, 0.05)              # Meeresrauschen in Wellen (klar erkennbar, kein Teppich)
for i in range(8): step(T['stairs'] + 0.1 + i * 0.17)
tr.add(T['lamp'] + 0.4, fade(filt(noise(0.35), 1500, 6000), 0.01, 0.25), 0.06)   # Streichholz
tr.add(T['lamp'] + 0.8, fade(filt(noise(0.6), 80, 600), 0.05, 0.4), 0.06)       # Flamme "wuff"
ding(tr, T['lens'] + 0.15, 0.07)
for i in range(4): tick(T['night'] + 0.2 + i * 0.5, 0.05)
tr.add(T['wick'] + 0.85, np.sin(2 * np.pi * 3200 * T_(0.05)) * np.exp(-T_(0.05) * 80), 0.07)  # Schere
for i in range(12): tick(T['clock'] + 0.05 + i * 0.11, 0.06)
whoosh_in(tr, T['curtain'] + 0.1, 0.8, 0.07)
tr.add(T['fire'] + 0.5, fade(filt(noise(1.0), 300, 3000), 0.1, 0.4), 0.06)        # Knistern
for x in (T['storm'], T['storm'] + 1.2): boom(tr, x + 0.2, 0.12, 0.8); wave(x, 1.2, 0.08)
wave(T['noboat'], 1.0, 0.06)
heartbeat(tr, T['alone'], T['scotland'], 70, 0.09)
sub_drop(tr, T['empty'] + 0.3, 0.12)
sub_drop(tr, T['end'] + 0.1, 0.1)
for k2 in [k2 for k2 in T if k2 not in ('sea', 'out')]: whoosh_in(tr, T[k2] + 0.03, 0.28, 0.05)
tr.save(sys.argv[1] if len(sys.argv) > 1 else 'sfx.wav')
