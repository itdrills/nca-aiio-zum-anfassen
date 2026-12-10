# backen.py – nach dem Rezept backen, noch mit dem Werkzeug der Versuchsbackstube
import sys
import time

import joblib
import numpy as np

netz = joblib.load(sys.argv[1])
daten = np.load("pruefzettel.npz")

start = time.perf_counter()
treffer = netz.score(daten["X"], daten["y"])
dauer = time.perf_counter() - start

print(f"{len(daten['y'])} Zettel gelesen in {dauer * 1000:.1f} ms")
print(f"Treffer: {treffer:.1%}")
