# drift.py – neue Formulare: jede Ziffer steht eine Spalte weiter rechts
import numpy as np

daten = np.load("pruefzettel.npz")
bilder = daten["X"].reshape(-1, 8, 8)

verschoben = np.roll(bilder, 1, axis=2)
verschoben[:, :, 0] = 0

np.savez("pruefzettel-neu.npz", X=verschoben.reshape(-1, 64), y=daten["y"])
print("geschrieben: pruefzettel-neu.npz")
