# band.py – wie schnell kommt der Teig? Vektoraddition messen
import sys
import time

import numpy as np

n = int(sys.argv[1])

rng = np.random.default_rng(0)
a = rng.random(n)
b = rng.random(n)
c = np.empty(n)

np.add(a, b, out=c)  # Aufwärmen: Speicher wirklich anlegen
zeiten = []
for _ in range(5):
    start = time.perf_counter()
    np.add(a, b, out=c)
    zeiten.append(time.perf_counter() - start)
dauer = min(zeiten)

flop = n
byte = 3 * n * a.itemsize
print(f"Vektoren mit {n} Zahlen ({byte / 1e6:.1f} MB bewegt): beste von 5 Läufen {dauer * 1000:.2f} ms")
print(f"Speicherbandbreite: {byte / dauer / 1e9:.1f} GB/s")
print(f"Rechenleistung: {flop / dauer / 1e9:.2f} GFLOP/s")
print(f"Rechenintensität: {flop / byte:.3f} FLOP je Byte")
