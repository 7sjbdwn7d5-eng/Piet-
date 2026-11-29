# Soundeffekte "Titanic" – ruhig und respektvoll, nur klar erkennbare Effekte
import sys, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from sfxlib import *
from sfxlib import T as T_
T = dict(night=0, anna=3.75, rumble=5.7, iceberg=7.81, flood=10.2, sink=11.6, clock=14.39, boats=15.3, half=18.7,
         empty=20.73, stay=22.6, clock2=25.72, breakup=27.0, cold=29.7, boat15=31.91, end=33.86, out=39.4)
tr = Track(T['out'])


def waves(t0, t1, g=0.08):
    d = t1 - t0; tt = T_(d); tr.add(t0, fade(stereo(filt(noise(d), 120, 1200) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.2 * tt) ** 2), 0.03), 0.5, 0.5), g)


def tick(t0, t1, g=0.12):
    k = t0
    while k < t1: tr.add(k, filt(noise(0.02), 2000, 8000) * np.exp(-T_(0.02) * 150), g); k += 0.5


def scrape(t0, d, g=0.25):
    tt = T_(d); tr.add(t0, fade(filt(noise(d), 80, 900) * (0.6 + 0.4 * np.abs(np.sin(2 * np.pi * 7 * tt))), 0.1, 0.4), g)


waves(0, T['anna'], 0.1); waves(T['iceberg'], T['flood'], 0.08); waves(T['empty'], T['clock2'], 0.08); waves(T['breakup'], T['out'], 0.07)
tr.add(0.3, (np.sin(2 * np.pi * 110 * T_(1.6)) + 0.5 * np.sin(2 * np.pi * 165 * T_(1.6))) * np.hanning(int(1.6 * SR)), 0.08)   # Schiffshorn, leise
boom(tr, T['rumble'] + 0.05, 0.4, 1.4); scrape(T['iceberg'], 2.2, 0.25)
d = T['sink'] - T['flood']; tr.add(T['flood'], fade(filt(noise(d), 150, 2500), 0.2, 0.3), 0.18)   # Wasser strömt
heartbeat(tr, T['sink'], T['clock'], 80, 0.3)
tick(T['clock'], T['boats']); tick(T['clock2'], T['breakup'])
for i in range(6): tr.add(T['boats'] + 0.3 + i * 0.5, filt(noise(0.05), 1500, 6000) * np.exp(-T_(0.05) * 60), 0.08)   # Seilwinde
for i in range(20): pop(tr, T['half'] + i * 0.075, 0.03)
crack(tr, T['breakup'] + 0.6, 0.3); boom(tr, T['breakup'] + 0.7, 0.4, 2.0); sub_drop(tr, T['breakup'] + 0.7, 0.3, 1.6)
wind(tr, T['cold'], T['end'], 0.08, 300, 1500)
ding(tr, T['end'] + 0.2, 0.12)
for k2 in [k2 for k2 in T if k2 not in ('night', 'out', 'rumble')]: whoosh_in(tr, T[k2] + 0.03, 0.28, 0.06)
tr.save(sys.argv[1] if len(sys.argv) > 1 else 'sfx.wav')
