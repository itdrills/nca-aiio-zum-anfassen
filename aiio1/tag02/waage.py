# waage.py – wie fein wiegen die Zahlenformate?
import ml_dtypes
import numpy as np

formate = {
    "FP64": np.float64,
    "FP32": np.float32,
    "BF16": ml_dtypes.bfloat16,
    "FP16": np.float16,
    "FP8-E4M3": ml_dtypes.float8_e4m3fn,
}

print(f"{'Format':<10}{'Bit':>4}{'größte Zahl':>14}{'0,1 wird zu':>15}{'1000,3 wird zu':>16}")
for name, typ in formate.items():
    info = ml_dtypes.finfo(typ)
    klein = float(np.array(0.1).astype(typ))
    gross = float(np.array(1000.3).astype(typ))
    print(f"{name:<10}{info.bits:>4}{float(info.max):>14.4g}{klein:>15.9f}{gross:>16.3f}")
