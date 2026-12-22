# Soundeffekte "Römerstadt Köln" – nur klar erkennbare Effekte
import sys, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from sfxlib import *
from sfxlib import T as T_
T = dict(koeln=0, colonia=1.83, agrippina=3.24, marcus=6.5, mauer=7.91, tempel=9.97, palast=11.54, kanal=13.4, therme=16.47,
         brunnen=18.37, krug=21.96, eifel=24.03, leitung=25.27, pumpe=27.28, end=28.79, out=35.5)
tr = Track(T['out'])
for i in range(8): tr.add(T['mauer'] + 0.1 + i * 0.25, filt(noise(0.06), 200, 1200) * np.hanning(int(0.06 * SR)), 0.05)   # Schritte
tr.add(T['kanal'] + 0.2, fade(filt(noise(2.6), 300, 2500), 0.4, 0.6), 0.04)                                              # Wasser im Kanal (sichtbar)
for i in range(3): tr.add(T['therme'] + 0.3 + i * 0.6, fade(filt(noise(0.25), 500, 5000), 0.01, 0.2), 0.07)            # Plätschern im Becken
tr.add(T['brunnen'] + 0.2, fade(filt(noise(3.4), 800, 6000), 0.3, 0.4), 0.05)                                            # Brunnen sprudelt (sichtbar)
tr.add(T['krug'] + 0.2, fade(filt(chirp(300, 900, 1.2) + 0.5 * noise(1.2), 400, 5000), 0.1, 0.3), 0.04)                 # Krug füllt sich
tr.add(T['leitung'] + 0.1, fade(filt(noise(1.9), 300, 3000), 0.3, 0.4), 0.05)                                            # Wasser in der Leitung
pop(tr, T['pumpe'] + 0.4, 0.06); sub_drop(tr, T['pumpe'] + 0.7, 0.08)
sub_drop(tr, T['end'] + 0.1, 0.1)
for k2 in [k2 for k2 in T if k2 not in ('koeln', 'out')]: whoosh_in(tr, T[k2] + 0.03, 0.28, 0.05)
tr.save(sys.argv[1] if len(sys.argv) > 1 else 'sfx.wav')
