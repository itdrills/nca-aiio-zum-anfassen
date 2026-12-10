# matmul.py – wie viele Rechenschritte pro Sekunde schafft die CPU?
import sys
import time

import numpy as np

n = int(sys.argv[1])
a = np.random.default_rng(0).random((n, n))
b = np.random.default_rng(1).random((n, n))

a @ b  # Aufwärmen: Bibliothek laden, Speicher anlegen
start = time.perf_counter()
a @ b
dauer = time.perf_counter() - start

flops = 2 * n**3  # je Ergebniszelle n Multiplikationen und n Additionen
print(f"Matrix {n} x {n}: {dauer:.3f} s")
print(f"Rechenleistung: {flops / dauer / 1e9:.1f} GFLOP/s")
