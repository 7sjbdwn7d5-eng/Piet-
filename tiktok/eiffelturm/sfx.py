# Soundeffekte "Bau des Eiffelturms" – nur klar erkennbare Effekte
import sys, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from sfxlib import *
from sfxlib import T as T_
T = dict(paris=0, jules=2.66, build=5.85, factory=6.93, holes=9.1, kit=10.58, forge=13.75, team=16.2, count=18.25,
         height=20.01, wind=21.3, artists=22.78, done=25.98, m300=29.09, years=30.48, demolish=32.49, end=36.53, out=40.0)
tr = Track(T['out'])
def clang(t0, f=420, g=0.06):
    tt = T_(0.5); tr.add(t0, (np.sin(2 * np.pi * f * tt) + 0.5 * np.sin(2 * np.pi * f * 2.76 * tt)) * np.exp(-tt * 9), g)
def hammer(t0, g=0.07):
    tt = T_(0.12); tr.add(t0, filt(noise(0.12), 800, 5000) * np.exp(-tt * 40) + 0.6 * np.sin(2 * np.pi * 900 * tt) * np.exp(-tt * 50), g)
for i in range(3): hammer(T['build'] + 0.1 + i * 0.3, 0.04)
clang(T['factory'] + 0.3, 380, 0.06); clang(T['holes'] + 0.2, 520, 0.05)
for i in range(6): clang(T['kit'] + 0.2 + i * 0.25, 300 + i * 60, 0.03)
tr.add(T['forge'], fade(filt(noise(2.3), 100, 800), 0.3, 0.5), 0.07)          # Esse fauchen
for i in range(9): hammer(T['team'] + 0.12 + i * 0.22, 0.07)
for i in range(10): pop(tr, T['count'] + i * 0.12, 0.03)
tr.add(T['wind'], fade(stereo(filt(noise(1.5), 300, 2000), 0.03), 0.3, 0.5), 0.07)  # Windböe
ding(tr, T['done'] + 0.2, 0.1)
sub_drop(tr, T['demolish'] + 0.65, 0.12)
for k2 in [k2 for k2 in T if k2 not in ('paris', 'out')]: whoosh_in(tr, T[k2] + 0.03, 0.28, 0.05)
tr.save(sys.argv[1] if len(sys.argv) > 1 else 'sfx.wav')
