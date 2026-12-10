# ofenplan.py – wie viele Öfen braucht ein Rezept? GPU-Speicher grob planen
import math
import sys

if len(sys.argv) != 5:
    sys.exit("Aufruf: ofenplan.py <Milliarden Parameter> <Byte je Parameter> <GB je GPU> <GPUs je Server>")

milliarden = float(sys.argv[1])
byte_je_parameter = float(sys.argv[2])
gb_je_gpu = float(sys.argv[3])
gpus_je_server = int(sys.argv[4])

if min(milliarden, byte_je_parameter, gb_je_gpu, gpus_je_server) <= 0:
    sys.exit("Fehler: Alle vier Werte müssen größer als 0 sein.")

bedarf_gb = milliarden * byte_je_parameter  # 1 Milliarde Parameter x 1 Byte = 1 GB
gpus = math.ceil(bedarf_gb / gb_je_gpu)
server = math.ceil(gpus / gpus_je_server)
auslastung = bedarf_gb / (gpus * gb_je_gpu)

print(f"Speicherbedarf ohne Aktivierungen: {bedarf_gb:.0f} GB")
print(f"GPUs mit je {gb_je_gpu:.0f} GB: mindestens {gpus} (Speicher zu {auslastung:.0%} belegt)")
print(f"Server mit je {gpus_je_server} GPUs: mindestens {server}")
