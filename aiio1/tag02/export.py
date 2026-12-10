# export.py – das Rezept für die Filialen aufschreiben (ONNX)
import sys

import joblib
import numpy as np
from skl2onnx import to_onnx

neuronen = sys.argv[1]
netz = joblib.load(f"rezept-{neuronen}.joblib")

muster = np.zeros((1, 64), dtype=np.float32)
onnx_modell = to_onnx(netz, muster, options={"zipmap": False})

with open(f"rezept-{neuronen}.onnx", "wb") as datei:
    datei.write(onnx_modell.SerializeToString())
print(f"geschrieben: rezept-{neuronen}.onnx")
