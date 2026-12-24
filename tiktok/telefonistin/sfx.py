# Soundeffekte "Telefonistin" – nur klar erkennbare Effekte
import sys, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from sfxlib import *
from sfxlib import T as T_
T = dict(berlin=0, elsa=2.39, wand=5.65, klappe=8.46, stoepsel=11.59, frage=13.87, verbind=15.41, verbot=17.45, heirat=19.29,
         hildesheim=22.24, leer=25.75, gefahr=27.14, end=28.77, out=35.5)
tr = Track(T['out'])
ding(tr, 0.9, 0.05)                                                                    # Straßenbahn-Klingel
tr.add(T['klappe'] + 0.55, np.sin(2 * np.pi * 700 * T_(0.06)) * np.exp(-T_(0.06) * 60) + filt(noise(0.06), 1000, 5000) * np.exp(-T_(0.06) * 90), 0.12)  # Klappe fällt
tr.add(T['stoepsel'] + 0.75, filt(noise(0.05), 800, 5000) * np.exp(-T_(0.05) * 70), 0.14)  # Stöpsel rastet ein
def ring(t0):
    for j in range(2): tr.add(t0 + j * 0.45, np.sign(np.sin(2 * np.pi * 24 * T_(0.35))) * np.sin(2 * np.pi * 1100 * T_(0.35)) * 0.6, 0.03)
ring(T['verbind'] + 1.0)                                                               # Telefonklingel beim Verbinden
pop(tr, T['heirat'] + 0.3, 0.05)
sub_drop(tr, T['leer'] + 0.1, 0.08)
heartbeat(tr, T['gefahr'], T['end'] + 1.0, 100, 0.08)
sub_drop(tr, T['end'] + 0.1, 0.1)
for k2 in [k2 for k2 in T if k2 not in ('berlin', 'out')]: whoosh_in(tr, T[k2] + 0.03, 0.28, 0.05)
tr.save(sys.argv[1] if len(sys.argv) > 1 else 'sfx.wav')
