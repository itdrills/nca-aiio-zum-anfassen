# netz.py – ein kleines neuronales Netz liest die Bestellzettel
import sys

from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier

zettel = load_digits()
X_lern, X_test, y_lern, y_test = train_test_split(
    zettel.data / 16, zettel.target, test_size=0.25, random_state=0
)
epochen = int(sys.argv[1])

netz = MLPClassifier(hidden_layer_sizes=(64,), max_iter=epochen,
                     verbose=True, random_state=0)
netz.fit(X_lern, y_lern)

gewichte = sum(w.size for w in netz.coefs_) + sum(b.size for b in netz.intercepts_)
print("Parameter im Netz:", gewichte)
print(f"Treffer auf den Lernzetteln: {netz.score(X_lern, y_lern):.1%}")
print(f"Treffer auf den Prüfzetteln: {netz.score(X_test, y_test):.1%}")
