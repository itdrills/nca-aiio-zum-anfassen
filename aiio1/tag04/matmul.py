# matmul.py – wie schnell rechnen die Bäcker? Matrixmultiplikation messen
import sys
import time

import numpy as np

n = int(sys.argv[1])
zahlentyp = sys.argv[2]

rng = np.random.default_rng(0)
a = rng.random((n, n)).astype(zahlentyp)
b = rng.random((n, n)).astype(zahlentyp)

a @ b  # Aufwärmen: Bibliothek laden, Threads starten
zeiten = []
for _ in range(3):
    start = time.perf_counter()
    a @ b
    zeiten.append(time.perf_counter() - start)
dauer = min(zeiten)

flop = 2 * n**3
byte = 3 * n * n * a.itemsize
print(f"Matrix {n} x {n} ({zahlentyp}): beste von 3 Läufen {dauer:.3f} s")
print(f"Rechenleistung: {flop / dauer / 1e9:.1f} GFLOP/s")
print(f"Rechenintensität: {flop / byte:.0f} FLOP je Byte")
