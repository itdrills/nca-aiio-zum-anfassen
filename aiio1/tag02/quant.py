# quant.py – das Rezept mit der Küchenwaage: Gewichte als INT8
import sys

from onnxruntime.quantization import QuantType, quantize_dynamic

neuronen = sys.argv[1]
quantize_dynamic(f"rezept-{neuronen}.onnx", f"rezept-{neuronen}-int8.onnx",
                 weight_type=QuantType.QInt8)
print(f"geschrieben: rezept-{neuronen}-int8.onnx")
