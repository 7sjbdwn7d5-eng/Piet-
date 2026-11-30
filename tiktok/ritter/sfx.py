# Soundeffekte "Ritter 1450" – nur klar erkennbare Effekte; Bibliotheks-Geräusche haben Vorrang (snd)
import sys, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from sfxlib import *
from sfxlib import T as T_
T = dict(castle=0, konrad=1.7, albrecht=3.1, page=4.6, tourney=7.43, dress=8.5, help=10.65, scale=12.81, run=15.2, mount=17.0,
         lance=19.4, charge=20.4, crash=22.55, saddle=23.55, konrad2=24.9, dub=25.85, end=29.34, out=36.0)
tr = Track(T['out'])


def clank(t0, g=0.14, pan=0.5):
    f = rng.uniform(900, 1600); tr.add(t0, (np.sin(2 * np.pi * f * T_(0.25)) + 0.6 * np.sin(2 * np.pi * f * 2.3 * T_(0.25))) * np.exp(-T_(0.25) * 22) + 0.3 * filt(noise(0.25), 2000, 8000) * np.exp(-T_(0.25) * 40), g, pan)


def hooves(t0, t1, g=0.14):
    k = t0
    while k < t1:
        for o in (0, 0.08, 0.2): tr.add(k + o, filt(noise(0.04), 300, 2500) * np.exp(-T_(0.04) * 80), g, 0.5)
        k += 0.42


def cheer(t0, d, g=0.2):
    tt = T_(d); s = filt(noise(d), 500, 3500) * (0.6 + 0.4 * np.sin(2 * np.pi * 1.3 * tt) ** 2); tr.add(t0, fade(stereo(s, 0.03), 0.2, 0.5), g)


for _ in range(3): bird(tr, rng.uniform(0.2, 1.6), rng.uniform(0.2, 0.8), 0.05)
tr.add(T['tourney'] + 0.05, (np.sin(2 * np.pi * 523 * T_(0.5)) + 0.6 * np.sin(2 * np.pi * 784 * T_(0.5))) * np.hanning(int(0.5 * SR)), 0.12)   # Fanfare
tr.add(T['tourney'] + 0.55, (np.sin(2 * np.pi * 659 * T_(0.7)) + 0.6 * np.sin(2 * np.pi * 988 * T_(0.7))) * np.hanning(int(0.7 * SR)), 0.12)
cheer(T['tourney'], 1.0, 0.15)
for i in range(4): clank(T['dress'] + 0.5 + i * 0.5, 0.15, 0.4 + 0.05 * i)
for i in range(3): clank(T['help'] + 0.3 + i * 0.6, 0.08)
tr.add(T['scale'] + 0.1, filt(noise(0.3), 200, 1500) * np.exp(-T_(0.3) * 10), 0.3)
k = T['run'] + 0.1
while k < T['mount']: clank(k, 0.08); k += 0.25
hooves(T['mount'] + 1.0, T['lance'], 0.08)
hooves(T['charge'], T['crash'], 0.18)
crack(tr, T['crash'] + 0.02, 0.6); boom(tr, T['crash'] + 0.02, 0.4, 1.0)
cheer(T['saddle'], 1.5, 0.25)
clank(T['dub'] + 0.8, 0.12); ding(tr, T['dub'] + 0.9, 0.15)
ding(tr, T['end'] + 0.2, 0.15)
for k2 in [k2 for k2 in T if k2 not in ('castle', 'out', 'crash')]: whoosh_in(tr, T[k2] + 0.03, 0.28, 0.07)
tr.save(sys.argv[1] if len(sys.argv) > 1 else 'sfx.wav')
