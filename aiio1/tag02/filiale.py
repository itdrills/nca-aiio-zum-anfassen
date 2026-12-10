# filiale.py – nach dem Rezept backen: Inferenz mit ONNX Runtime
import sys
import time

import numpy as np
import onnxruntime as ort

modell = sys.argv[1]
blech = int(sys.argv[2])

daten = np.load(sys.argv[3])
X, y = daten["X"].astype(np.float32), daten["y"]

sitzung = ort.InferenceSession(modell, providers=["CPUExecutionProvider"])
eingang = sitzung.get_inputs()[0].name

sitzung.run(None, {eingang: X[:blech]})  # Aufwärmen

zeiten = []
richtig = 0
start = time.perf_counter()
for runde in range(10):
    for anfang in range(0, len(X), blech):
        t = time.perf_counter()
        ziffern, _ = sitzung.run(None, {eingang: X[anfang:anfang + blech]})
        zeiten.append(time.perf_counter() - t)
        richtig += int((ziffern == y[anfang:anfang + blech]).sum())
gesamt = time.perf_counter() - start

print(f"Blech: {blech} Zettel · Bleche: {len(zeiten)}")
print(f"Latenz je Blech (Median): {np.median(zeiten) * 1000:.3f} ms")
print(f"Durchsatz: {10 * len(X) / gesamt:.0f} Zettel/s")
print(f"Treffer: {richtig / (10 * len(X)):.1%}")
