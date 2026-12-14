# Soundeffekte "Pest in Florenz" – nur klar erkennbare Effekte
import sys, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from sfxlib import *
from sfxlib import T as T_
T = dict(florence=0, lucia=3.3, dye=4.75, sick=7.46, bed=9.73, days=12.06, doctor=14.21, air=15.79, stars=17.1,
         flee=18.7, graves=20.64, half=24.05, europe=26.82, lucia2=29.57, end=32.03, out=36.5)
tr = Track(T['out'])
def bell(t0, g=0.08, f=330):
    tt = T_(2.5); tr.add(t0, (np.sin(2 * np.pi * f * tt) + 0.6 * np.sin(2 * np.pi * f * 2.4 * tt) + 0.3 * np.sin(2 * np.pi * f * 3.9 * tt)) * np.exp(-tt * 1.8), g)
bell(0.3, 0.06, 392); bell(1.6, 0.05, 330)
tr.add(T['dye'] + 0.3, fade(filt(noise(1.2), 300, 1500), 0.2, 0.5), 0.04)      # Wasser im Bottich
sub_drop(tr, T['sick'] + 0.1, 0.1)
heartbeat(tr, T['bed'], T['doctor'], 110, 0.09)
for i in range(3): pop(tr, T['days'] + 0.1 + i * 0.35, 0.06)
tr.add(T['air'], fade(stereo(filt(noise(1.3), 200, 1200), 0.03), 0.3, 0.6), 0.05)  # Windhauch
for i in range(3): ding(tr, T['stars'] + 0.1 + i * 0.25, 0.04)
for i in range(6): tr.add(T['flee'] + 0.1 + i * 0.3, filt(noise(0.08), 100, 800) * np.hanning(int(0.08 * SR)), 0.06)  # Räder/Hufe
bell(T['graves'] + 0.2, 0.08, 220); bell(T['graves'] + 2.0, 0.06, 220)
sub_drop(tr, T['half'] + 0.1, 0.1)
for i in range(10): pop(tr, T['europe'] + 0.1 + i * 0.12, 0.025)
bell(T['end'] + 0.2, 0.07, 196)
for k2 in [k2 for k2 in T if k2 not in ('florence', 'out')]: whoosh_in(tr, T[k2] + 0.03, 0.28, 0.05)
tr.save(sys.argv[1] if len(sys.argv) > 1 else 'sfx.wav')
