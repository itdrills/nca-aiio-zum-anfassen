# inhalt.py – was steckt in der Werkstattmappe?
import sys

import joblib

netz = joblib.load(sys.argv[1])
adam = netz._optimizer

teile = {
    "Gewichte": netz.coefs_ + netz.intercepts_,
    "beste Gewichte (Kopie)": netz._best_coefs + netz._best_intercepts,
    "Adam-Zwischenstand ms": adam.ms,
    "Adam-Zwischenstand vs": adam.vs,
}
for name, felder in teile.items():
    mb = sum(f.nbytes for f in felder) / 1e6
    print(f"{name:<24}{mb:8.1f} MB")
