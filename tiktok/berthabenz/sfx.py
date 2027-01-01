# Soundeffekte "Bertha Benz" – nur klar erkennbare Effekte
import sys, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from sfxlib import *
from sfxlib import T as T_
T = dict(titel=0, bertha=3.08, schieben=5.3, soehne=7.71, karte=10.97, niemand=12.46, georg=14.02, kutsche=17.33, leer=18.85,
         apotheke=20.88, nadel=23.61, pforzheim=26.6, bremsen=28.52, end=30.98, out=36.5)
tr = Track(T['out'])
bird(tr, 0.8, 0.4, 0.04); bird(tr, 1.6, 0.6, 0.04)                                       # Vögel am Morgen
def putt(t0, t1, rate, g):                                                                # Motor knattert (sichtbarer Rauch, drehende Räder)
    t = t0
    while t < t1: tr.add(t, filt(noise(0.03), 80, 900) * np.exp(-T_(0.03) * 90), g); t += 1 / rate
putt(T['soehne'] + 0.05, T['karte'], 10, 0.06); putt(T['niemand'] + 0.05, T['georg'], 10, 0.06); putt(T['kutsche'] + 0.05, T['leer'], 10, 0.06)
putt(T['pforzheim'] + 0.05, T['end'], 10, 0.05)
for i in range(3): tr.add(T['leer'] + 0.3 + i * 0.35, filt(noise(0.03), 80, 900) * np.exp(-T_(0.03) * 90), 0.06 - i * 0.015)  # Motor stirbt ab
ding(tr, T['apotheke'] + 0.3, 0.05)                                                        # Ladenglocke
pop(tr, T['nadel'] + 0.6, 0.05)
tr.add(T['bremsen'] + 0.2, fade(np.sin(2 * np.pi * 2400 * T_(0.9)) * 0.3 + filt(noise(0.9), 2000, 6000), 0.05, 0.4), 0.04)  # Bremsen quietschen
sub_drop(tr, T['end'] + 0.1, 0.1)
for k2 in [k2 for k2 in T if k2 not in ('titel', 'out')]: whoosh_in(tr, T[k2] + 0.03, 0.28, 0.05)
tr.save(sys.argv[1] if len(sys.argv) > 1 else 'sfx.wav')
