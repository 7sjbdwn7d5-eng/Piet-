# Soundeffekte "Ein Tag als Steinzeitmensch" – nur klar erkennbare Effekte
import sys, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from sfxlib import *
from sfxlib import T as T_
T = dict(ice=0, mammoth=1.76, tamo=3.0, group=4.32, cave=6.84, nope=7.4, myth=8.49, tents=11.41,
         hunt=13.26, atlatl=14.94, flight=16.6, dusk=18.59, flint=20.18, fire=21.9, paint=23.61, bison=25.2, today=26.81,
         end=29.06, out=35.0)
tr = Track(T['out'])


def trumpet(t0, g=0.09):   # Mammut-Tröten
    d = 0.9; tt = T_(d); f = 420 + 120 * np.sin(np.pi * tt / d); x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.5
    tr.add(t0, filt(x, 200, 2500) * np.hanning(int(d * SR)), g)


def crackle(t0, t1, g=0.05):
    r = np.random.default_rng(int(t0 * 10))
    for tc in np.arange(t0, t1, 0.09): tr.add(tc + r.uniform(0, 0.08), filt(noise(0.02), 1500, 8000) * np.hanning(int(0.02 * SR)), g * r.uniform(0.4, 1))


def clack(t0, g=0.12):
    d = 0.12; tt = T_(d); tr.add(t0, (filt(noise(d), 1200, 6000) + 0.5 * np.sin(2 * np.pi * 1800 * tt)) * np.exp(-tt * 40), g)


trumpet(T['mammoth'] + 0.3)
pop(tr, T['tamo'] + 0.2, 0.1)
ding(tr, T['cave'] + 0.15, 0.08)
crack(tr, T['nope'] + 0.05, 0.15)
crackle(T['myth'], T['tents'] + 1.0, 0.04)
tr.add(T['hunt'] + 0.2, filt(noise(0.5), 200, 1500) * np.hanning(int(0.5 * SR)), 0.06)
tr.add(T['atlatl'] + 0.75, fade(filt(noise(0.6), 800, 5000), 0.05, 0.4), 0.12)   # Speer zischt
tr.add(T['flight'] + 0.6, fade(filt(noise(0.8), 500, 4000), 0.1, 0.4), 0.08)
for i in range(4): clack(T['flint'] + i / 2.2, 0.13)
crackle(T['fire'], T['paint'], 0.07); tr.add(T['fire'] + 0.1, fade(filt(noise(1.2), 80, 600), 0.1, 0.8), 0.15)   # Wusch
crackle(T['paint'], T['end'], 0.025)
ding(tr, T['today'] + 0.35, 0.08)
crackle(T['end'], T['out'], 0.04); sub_drop(tr, T['end'] + 0.1, 0.12)
for k2 in [k2 for k2 in T if k2 not in ('ice', 'out')]: whoosh_in(tr, T[k2] + 0.03, 0.28, 0.06)
tr.save(sys.argv[1] if len(sys.argv) > 1 else 'sfx.wav')
