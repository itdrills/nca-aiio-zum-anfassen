# rezept.py – ein Rezept entwickeln: Training in der Versuchsbackstube
import sys
import time

import joblib
import numpy as np
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier

neuronen = int(sys.argv[1])

zettel = load_digits()
X_lern, X_test, y_lern, y_test = train_test_split(
    zettel.data / 16, zettel.target, test_size=0.25, random_state=0
)
np.savez("pruefzettel.npz", X=X_test, y=y_test)

netz = MLPClassifier(hidden_layer_sizes=(neuronen, neuronen),
                     max_iter=200, random_state=0)
start = time.perf_counter()
netz.fit(X_lern, y_lern)
dauer = time.perf_counter() - start

parameter = sum(w.size for w in netz.coefs_) + sum(b.size for b in netz.intercepts_)
print("Parameter im Netz:", parameter)
print("Datentyp der Gewichte:", netz.coefs_[0].dtype)
print(f"Training: {netz.n_iter_} Epochen in {dauer:.1f} s")
print(f"Treffer auf den Prüfzetteln: {netz.score(X_test, y_test):.1%}")
joblib.dump(netz, f"rezept-{neuronen}.joblib")
print(f"gespeichert: rezept-{neuronen}.joblib")
